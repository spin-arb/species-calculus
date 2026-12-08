#!/usr/bin/env python3
"""Witness for library/laws/group-action-quotients.md (Gamma-species and quotients F/Gamma).

Every series value is computed from explicit structure sets: fixed points of
s -> gamma . F[sigma] s are counted on structures, orbits of F/Gamma are explicit
frozensets of structures, and isomorphism types are counted by union-find.  The
formulas under test are evaluated separately, from component data only.
Run: python3 -I witness.py   (about a minute)
"""
import itertools
import math
import sys
from collections import Counter
from fractions import Fraction

CHECKS = 0
FAILS = []


def check(cond, what):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(what)
        if len(FAILS) < 30:
            print("FAIL:", what)


# ---------------------------------------------------------------- groups
class Group:
    def __init__(self, name, elements, mul, identity):
        self.name, self.elements, self.mul, self.identity = name, list(elements), mul, identity

    def power(self, g, k):
        r = self.identity
        for _ in range(k):
            r = self.mul(g, r)
        return r


def cyclic(m):
    return Group("C%d" % m, range(m), lambda a, b: (a + b) % m, 0)


TRIV = cyclic(1)


def compose(p, q):  # (p q)(i) = p(q(i)), permutations as tuples
    return tuple(p[q[i]] for i in range(len(q)))


def perm_group(name, gens, k):
    ident = tuple(range(k))
    elts = {ident}
    frontier = [ident]
    while frontier:
        new = []
        for e in frontier:
            for g in gens:
                h = compose(g, e)
                if h not in elts:
                    elts.add(h)
                    new.append(h)
        frontier = new
    return Group(name, sorted(elts), compose, ident)


# ---------------------------------------------------------------- set utilities
def subsets(labels):
    for r in range(len(labels) + 1):
        for c in itertools.combinations(labels, r):
            yield frozenset(c)


def set_partitions(labels):
    labels = list(labels)
    if not labels:
        yield []
        return
    first, rest = labels[0], labels[1:]
    for p in set_partitions(rest):
        yield [frozenset([first])] + p
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]


def ordered_splits(labels, k):  # (U_1, ..., U_k), possibly empty, union = labels
    labels = list(labels)
    for assign in itertools.product(range(k), repeat=len(labels)):
        yield tuple(frozenset(l for l, a in zip(labels, assign) if a == i) for i in range(k))


# ---------------------------------------------------------------- species
class Sp:
    """A Gamma-species given by explicit structures on arbitrary hashable labels."""
    group = TRIV

    def structures(self, labels):
        raise NotImplementedError

    def transport(self, s, m):
        raise NotImplementedError

    def act(self, g, s, labels):
        return s


class Xs(Sp):
    name = "X"

    def structures(self, labels):
        return [()] if len(labels) == 1 else []

    def transport(self, s, m):
        return s


class Es(Sp):
    name = "E"

    def structures(self, labels):
        return [()]

    def transport(self, s, m):
        return s


class Ek(Sp):
    def __init__(self, k):
        self.k, self.name = k, "E%d" % k

    def structures(self, labels):
        return [()] if len(labels) == self.k else []

    def transport(self, s, m):
        return s


class Ls(Sp):
    """Linear orders; C2 acts by reversal (rev=True)."""

    def __init__(self, rev=True, plus=False):
        self.rev, self.plus = rev, plus
        self.group = cyclic(2) if rev else TRIV
        self.name = ("L+" if plus else "L") + ("/rev" if rev else "")

    def structures(self, labels):
        if self.plus and not labels:
            return []
        return [tuple(p) for p in itertools.permutations(labels)]

    def transport(self, s, m):
        return tuple(m[x] for x in s)

    def act(self, g, s, labels):
        return s[::-1] if g == 1 else s


class Cs(Sp):
    """Cyclic orders as successor sets; C2 acts by reversal."""

    def __init__(self, rev=True):
        self.rev = rev
        self.group = cyclic(2) if rev else TRIV
        self.name = "C" + ("/rev" if rev else "")

    def structures(self, labels):
        labels = list(labels)
        if not labels:
            return []
        out = []
        for p in itertools.permutations(labels[1:]):
            cyc = [labels[0]] + list(p)
            out.append(frozenset((cyc[i], cyc[(i + 1) % len(cyc)]) for i in range(len(cyc))))
        return out

    def transport(self, s, m):
        return frozenset((m[a], m[b]) for a, b in s)

    def act(self, g, s, labels):
        return frozenset((b, a) for a, b in s) if g == 1 else s


class Graphs(Sp):
    """Simple graphs; C2 acts by complementation."""

    def __init__(self, comp=True):
        self.group = cyclic(2) if comp else TRIV
        self.name = "G" + ("/comp" if comp else "")

    def structures(self, labels):
        pairs = [frozenset(c) for c in itertools.combinations(labels, 2)]
        return [frozenset(c) for r in range(len(pairs) + 1) for c in itertools.combinations(pairs, r)]

    def transport(self, s, m):
        return frozenset(frozenset(m[x] for x in e) for e in s)

    def act(self, g, s, labels):
        if g == 0:
            return s
        allp = frozenset(frozenset(c) for c in itertools.combinations(labels, 2))
        return allp - s


class Subsets(Sp):
    """The species of subsets; C2 acts by complementation."""

    def __init__(self, comp=True):
        self.group = cyclic(2) if comp else TRIV
        self.name = "P" + ("/comp" if comp else "")

    def structures(self, labels):
        return list(subsets(labels))

    def transport(self, s, m):
        return frozenset(m[x] for x in s)

    def act(self, g, s, labels):
        return frozenset(labels) - s if g == 1 else s


class Colourings(Sp):
    """E^k as functions U -> [k]; C_k rotates the colours.  plus: U non-empty."""

    def __init__(self, k, plus=False):
        self.k, self.plus = k, plus
        self.group = cyclic(k)
        self.name = "E^%d%s/rot" % (k, "+" if plus else "")

    def structures(self, labels):
        if self.plus and not labels:
            return []
        return [frozenset(zip(labels, c)) for c in itertools.product(range(self.k), repeat=len(labels))]

    def transport(self, s, m):
        return frozenset((m[x], c) for x, c in s)

    def act(self, g, s, labels):
        return frozenset((x, (c + g) % self.k) for x, c in s)


class Trivial(Sp):
    """F with the trivial action of a given group."""

    def __init__(self, F, group):
        self.F, self.group, self.name = F, group, F.name

    def structures(self, labels):
        return self.F.structures(labels)

    def transport(self, s, m):
        return self.F.transport(s, m)


class Plus(Sp):
    def __init__(self, F):
        self.F, self.group, self.name = F, F.group, F.name + "_+"

    def structures(self, labels):
        return self.F.structures(labels) if labels else []

    def transport(self, s, m):
        return self.F.transport(s, m)

    def act(self, g, s, labels):
        return self.F.act(g, s, labels)


class Sum(Sp):
    def __init__(self, F, G):
        assert F.group is G.group
        self.F, self.G, self.group, self.name = F, G, F.group, "(%s+%s)" % (F.name, G.name)

    def structures(self, labels):
        return [(0, f) for f in self.F.structures(labels)] + [(1, g) for g in self.G.structures(labels)]

    def transport(self, s, m):
        return (s[0], (self.F if s[0] == 0 else self.G).transport(s[1], m))

    def act(self, g, s, labels):
        return (s[0], (self.F if s[0] == 0 else self.G).act(g, s[1], labels))


class Prod(Sp):
    def __init__(self, F, G):
        assert F.group is G.group
        self.F, self.G, self.group, self.name = F, G, F.group, "(%s.%s)" % (F.name, G.name)

    def structures(self, labels):
        out = []
        for U1 in subsets(labels):
            l1 = tuple(x for x in labels if x in U1)
            l2 = tuple(x for x in labels if x not in U1)
            for f in self.F.structures(l1):
                for g in self.G.structures(l2):
                    out.append((U1, f, g))
        return out

    def transport(self, s, m):
        U1, f, g = s
        return (frozenset(m[x] for x in U1), self.F.transport(f, m), self.G.transport(g, m))

    def act(self, gam, s, labels):
        U1, f, g = s
        l1 = tuple(x for x in labels if x in U1)
        l2 = tuple(x for x in labels if x not in U1)
        return (U1, self.F.act(gam, f, l1), self.G.act(gam, g, l2))


class Cart(Sp):
    def __init__(self, F, G):
        assert F.group is G.group
        self.F, self.G, self.group, self.name = F, G, F.group, "(%sx%s)" % (F.name, G.name)

    def structures(self, labels):
        return [(f, g) for f in self.F.structures(labels) for g in self.G.structures(labels)]

    def transport(self, s, m):
        return (self.F.transport(s[0], m), self.G.transport(s[1], m))

    def act(self, gam, s, labels):
        return (self.F.act(gam, s[0], labels), self.G.act(gam, s[1], labels))


STAR = ("*",)


class Deriv(Sp):
    def __init__(self, F):
        self.F, self.group, self.name = F, F.group, F.name + "'"

    def structures(self, labels):
        return self.F.structures(tuple(labels) + (STAR,))

    def transport(self, s, m):
        m2 = dict(m)
        m2[STAR] = STAR
        return self.F.transport(s, m2)

    def act(self, g, s, labels):
        return self.F.act(g, s, tuple(labels) + (STAR,))


class Point(Sp):
    def __init__(self, F):
        self.F, self.group, self.name = F, F.group, F.name + "*"

    def structures(self, labels):
        return [(f, u) for f in self.F.structures(labels) for u in labels]

    def transport(self, s, m):
        return (self.F.transport(s[0], m), m[s[1]])

    def act(self, g, s, labels):
        return (self.F.act(g, s[0], labels), s[1])


def block_order(blocks):
    return tuple(sorted(blocks, key=lambda b: sorted(map(repr, b))))


class Comp(Sp):
    """F o G (G[empty] = empty), Gamma acting diagonally on F and on every G-structure.
    outer_only: Gamma acts on F only (G trivial)."""

    def __init__(self, F, G, outer_only=False):
        assert F.group is G.group
        self.F, self.G, self.group, self.outer_only = F, G, F.group, outer_only
        self.name = "(%s o %s)" % (F.name, G.name)

    def structures(self, labels):
        out = []
        for p in set_partitions(labels):
            blocks = block_order(p)
            gl = [self.G.structures(tuple(x for x in labels if x in B)) for B in blocks]
            if any(len(x) == 0 for x in gl):
                continue
            for f in self.F.structures(blocks):
                for gs in itertools.product(*gl):
                    out.append((f, frozenset(zip(blocks, gs))))
        return out

    def transport(self, s, m):
        f, bg = s
        bm = {B: frozenset(m[x] for x in B) for B, _ in bg}
        return (self.F.transport(f, bm), frozenset((bm[B], self.G.transport(g, m)) for B, g in bg))

    def act(self, gam, s, labels):
        f, bg = s
        blocks = block_order([B for B, _ in bg])
        f2 = self.F.act(gam, f, blocks)
        if self.outer_only:
            return (f2, bg)
        return (f2, frozenset((B, self.G.act(gam, g, tuple(x for x in labels if x in B))) for B, g in bg))


class Power(Sp):
    """F^k with H <= S_k permuting the factors: tau sends factor i to factor tau(i)."""

    def __init__(self, F, k, H):
        self.F, self.k, self.group = F, k, H
        self.name = "%s^%d/%s" % (F.name, k, H.name)

    def structures(self, labels):
        out = []
        for split in ordered_splits(labels, self.k):
            ls = [tuple(x for x in labels if x in U) for U in split]
            for fs in itertools.product(*[self.F.structures(l) for l in ls]):
                out.append(tuple(zip(split, fs)))
        return out

    def transport(self, s, m):
        return tuple((frozenset(m[x] for x in U), self.F.transport(f, m)) for U, f in s)

    def act(self, tau, s, labels):
        out = [None] * self.k
        for i in range(self.k):
            out[tau[i]] = s[i]
        return tuple(out)


class Quotient(Sp):
    """F/Gamma: structures are Gamma-orbits (frozensets of F-structures)."""

    def __init__(self, F):
        self.F, self.name = F, F.name + "/" + F.group.name

    def structures(self, labels):
        seen, out = set(), []
        for s in self.F.structures(labels):
            if s in seen:
                continue
            orb = frozenset(self.F.act(g, s, labels) for g in self.F.group.elements)
            seen |= orb
            out.append(orb)
        return out

    def transport(self, O, m):
        return frozenset(self.F.transport(s, m) for s in O)


# ---------------------------------------------------------------- permutations and series
def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def z(lam):
    c = Counter(lam)
    r = 1
    for k, m in c.items():
        r *= k ** m * math.factorial(m)
    return r


def perm_of_type(lam, labels):
    m, i = {}, 0
    for k in lam:
        cyc = labels[i:i + k]
        for j in range(k):
            m[cyc[j]] = cyc[(j + 1) % k]
        i += k
    return m


def cycle_type(m):
    seen, lam = set(), []
    for x in m:
        if x in seen:
            continue
        L, y = 0, x
        while y not in seen:
            seen.add(y)
            y = m[y]
            L += 1
        lam.append(L)
    return tuple(sorted(lam, reverse=True))


def fix_gs(F, g, m, labels):
    return sum(1 for s in F.structures(labels) if F.act(g, F.transport(s, m), labels) == s)


def Zgamma(F, g, N):
    """Brute-force Gamma-cycle index, by class representatives, degrees <= N: {lam: coeff}."""
    Z = {}
    for n in range(N + 1):
        labels = tuple(range(n))
        for lam in partitions(n):
            f = fix_gs(F, g, perm_of_type(lam, labels), labels)
            if f:
                Z[lam] = Fraction(f, z(lam))
    return Z


def Zplain(F, N):
    return Zgamma(F, F.group.identity, N)


def Zquot_brute(F, N):
    """Cycle index of F/Gamma by counting sigma-stable orbits explicitly."""
    Q = Quotient(F)
    Z = {}
    for n in range(N + 1):
        labels = tuple(range(n))
        orbs = Q.structures(labels)
        for lam in partitions(n):
            m = perm_of_type(lam, labels)
            f = sum(1 for O in orbs if Q.transport(O, m) == O)
            if f:
                Z[lam] = Fraction(f, z(lam))
    return Z


def zclean(Z, N=None):
    return {k: v for k, v in Z.items() if v != 0 and (N is None or sum(k) <= N)}


def zadd(A, B):
    R = dict(A)
    for k, v in B.items():
        R[k] = R.get(k, 0) + v
    return zclean(R)


def zscale(A, c):
    return zclean({k: v * c for k, v in A.items()})


def zmul(A, B, N):
    R = {}
    for a, x in A.items():
        for b, y in B.items():
            if sum(a) + sum(b) <= N:
                k = tuple(sorted(a + b, reverse=True))
                R[k] = R.get(k, 0) + x * y
    return zclean(R)


def zhad(A, B):
    return zclean({k: A[k] * B[k] * z(k) for k in A if k in B})


def zderiv(A):
    R = {}
    for k, v in A.items():
        c = k.count(1)
        if c:
            kk = list(k)
            kk.remove(1)
            kk = tuple(kk)
            R[kk] = R.get(kk, 0) + v * c
    return zclean(R)


def zpoint(A):
    return zclean({k: v * k.count(1) for k, v in A.items()})


def zdilate(A, k, N):
    return zclean({tuple(k * x for x in lam): v for lam, v in A.items() if k * sum(lam) <= N})


def zpow(A, e, N):
    R = {(): Fraction(1)}
    for _ in range(e):
        R = zmul(R, A, N)
    return R


def zsubst(ZF, inner, N):
    """ZF with p_k := inner[k] (a series), truncated at degree N."""
    R = {}
    for lam, v in ZF.items():
        term = {(): v}
        for part, mult in Counter(lam).items():
            term = zmul(term, zpow(inner[part], mult, N), N)
        R = zadd(R, term)
    return zclean(R, N)


def zeval(A, N, x=1):
    """Type-series coefficients: p_k := x^k, as a list by degree."""
    out = [Fraction(0)] * (N + 1)
    for lam, v in A.items():
        out[sum(lam)] += v
    return out


def zlab(A, N):
    """|F[n]| from the cycle index: n! times the coefficient of p_1^n."""
    return [A.get((1,) * n, 0) * math.factorial(n) for n in range(N + 1)]


def type_count(F, labels):
    """Orbits of Gamma x S_n on F[n], by union-find under generators."""
    S = F.structures(labels)
    idx = {s: i for i, s in enumerate(S)}
    par = list(range(len(S)))

    def find(i):
        while par[i] != i:
            par[i] = par[par[i]]
            i = par[i]
        return i
    n = len(labels)
    gens = []
    if n >= 2:
        gens.append({labels[i]: labels[(i + 1) % n] for i in range(n)})
        t = {x: x for x in labels}
        t[labels[0]], t[labels[1]] = labels[1], labels[0]
        gens.append(t)
    for i, s in enumerate(S):
        for m in gens:
            j = idx[F.transport(s, m)]
            par[find(i)] = find(j)
        for g in F.group.elements:
            j = idx[F.act(g, s, labels)]
            par[find(i)] = find(j)
    return len({find(i) for i in range(len(S))})


# ---------------------------------------------------------------- sections
def sec1_species_axioms(F, N):
    """Gamma acts by permutations commuting with transport; F/Gamma is functorial."""
    G = F.group
    for n in range(N + 1):
        labels = tuple(range(n))
        S = F.structures(labels)
        Sset = set(S)
        check(len(Sset) == len(S), "%s distinct structures n=%d" % (F.name, n))
        gens = []
        if n >= 2:
            gens.append({labels[i]: labels[(i + 1) % n] for i in range(n)})
            t = {x: x for x in labels}
            t[0], t[1] = 1, 0
            gens.append(t)
        for g in G.elements:
            img = [F.act(g, s, labels) for s in S]
            check(set(img) == Sset, "%s: gamma=%r permutes F[%d]" % (F.name, g, n))
            for h in G.elements:
                for s in S[:40]:
                    check(F.act(G.mul(g, h), s, labels) == F.act(g, F.act(h, s, labels), labels),
                          "%s action law n=%d" % (F.name, n))
            for m in gens:
                for s in S[:200]:
                    check(F.act(g, F.transport(s, m), labels) == F.transport(F.act(g, s, labels), m),
                          "%s: gamma commutes with transport n=%d" % (F.name, n))
        # F/Gamma: orbits partition F[n]; transport well defined (image is an orbit)
        Q = Quotient(F)
        orbs = Q.structures(labels)
        check(sum(len(O) for O in orbs) == len(S), "%s orbits partition n=%d" % (F.name, n))
        oset = set(orbs)
        for m in gens:
            for O in orbs:
                check(Q.transport(O, m) in oset, "%s/Gamma transport well defined n=%d" % (F.name, n))
        # Burnside count for the labelled series
        check(len(orbs) * len(G.elements) == sum(fix_gs(F, g, {x: x for x in labels}, labels) for g in G.elements),
              "%s: |F/Gamma[n]| = avg fix(gamma), n=%d" % (F.name, n))


def sec2_burnside(F, N, full_sum_upto=4):
    """Z_{F/Gamma} = (1/|Gamma|) sum_gamma Z^gamma_F; class-function property of fix(gamma sigma)."""
    G = F.group
    avg = {}
    for g in G.elements:
        avg = zadd(avg, Zgamma(F, g, N))
    avg = zscale(avg, Fraction(1, len(G.elements)))
    brute = Zquot_brute(F, N)
    check(avg == brute, "%s: Z_{F/Gamma} = Gamma-average" % F.name)
    # mutation M2: Z_F in place of the average
    mut = Zplain(F, N)
    if len(G.elements) > 1 and any(True for g in G.elements):
        global MUT
        MUT["M2 Z_F for Z_{F/Gamma}"].append(mut != brute)
    # type counts by union-find agree with Z_{F/Gamma}(x, x^2, ...)
    tc = zeval(brute, N)
    for n in range(N + 1):
        check(tc[n] == type_count(F, tuple(range(n))), "%s: types of F/Gamma n=%d" % (F.name, n))
    # fix(gamma sigma) depends only on the type of sigma (sum over all sigma, n small)
    for n in range(min(N, full_sum_upto) + 1):
        labels = tuple(range(n))
        for g in G.elements:
            per = {}
            for p in itertools.permutations(labels):
                m = dict(zip(labels, p))
                per.setdefault(cycle_type(m), set()).add(fix_gs(F, g, m, labels))
            check(all(len(v) == 1 for v in per.values()), "%s fix(gamma sigma) class function n=%d" % (F.name, n))
    # conjugate gammas give equal Z^gamma (abelian groups trivially; S_3 powers below)
    return brute


MUT = {"M1 gamma for gamma^k in substitution": [], "M2 Z_F for Z_{F/Gamma}": [],
       "M3 'sigma of even order' for the complement criterion": []}


def sec3_operation_rules(N=5):
    C2 = None
    Lr, Cr, Pc = Ls(True), Cs(True), Subsets(True)
    C2 = Lr.group
    Cr.group = C2
    Pc.group = C2
    Lplus = Ls(True, plus=True)
    Lplus.group = C2
    Lplus.group = C2
    Xg = Trivial(Xs(), C2)
    Eg = Trivial(Es(), C2)
    E3 = Colourings(3)
    E3p = Colourings(3, plus=True)
    E3p.group = E3.group
    C3 = E3.group
    pairs = [(Lr, Cr), (Lr, Pc), (Pc, Cr), (Xg, Lr), (Eg, Pc)]
    for F, G in pairs:
        for g in C2.elements:
            ZF, ZG = Zgamma(F, g, N), Zgamma(G, g, N)
            check(Zgamma(Sum(F, G), g, N) == zadd(ZF, ZG), "Z^g(F+G) %s %s" % (F.name, G.name))
            check(Zgamma(Prod(F, G), g, N) == zmul(ZF, ZG, N), "Z^g(F.G) %s %s" % (F.name, G.name))
            check(Zgamma(Cart(F, G), g, N) == zhad(ZF, ZG), "Z^g(FxG) %s %s" % (F.name, G.name))
    for F in [Lr, Cr, Pc, Graphs(True), E3]:
        if F.name.startswith("G"):
            F.group = C2
            M = 4
        else:
            M = N
        for g in F.group.elements:
            ZF = Zgamma(F, g, M + 1)
            check(Zgamma(Deriv(F), g, M) == zclean(zderiv(ZF), M), "Z^g(F') %s g=%r" % (F.name, g))
            check(Zgamma(Point(F), g, M) == zclean(zpoint(ZF), M), "Z^g(F*) %s g=%r" % (F.name, g))
    for g in C3.elements:
        ZF, ZG = Zgamma(E3, g, N), Zgamma(E3p, g, N)
        check(Zgamma(Prod(E3, E3p), g, N) == zmul(ZF, ZG, N), "Z^g(E3.E3+) C3")
        check(Zgamma(Cart(E3, E3p), g, N) == zhad(ZF, ZG), "Z^g(E3xE3+) C3")
    # substitution with diagonal action
    subs = [(Lr, Cr, C2, 5), (Pc, Lplus, C2, 5), (Cr, Lplus, C2, 5), (E3, E3p, C3, 4), (Trivial(Es(), C3), E3p, C3, 4)]
    for F, G, Gam, M in subs:
        for g in Gam.elements:
            ZFg = Zgamma(F, g, M)
            inner = {k: zdilate(Zgamma(G, Gam.power(g, k), M), k, M) for k in range(1, M + 1)}
            pred = zsubst(ZFg, inner, M)
            brute = Zgamma(Comp(F, G), g, M)
            check(brute == pred, "Z^g(F o G) %s %s g=%r" % (F.name, G.name, g))
            wrong = {k: zdilate(Zgamma(G, g, M), k, M) for k in range(1, M + 1)}
            MUT["M1 gamma for gamma^k in substitution"].append(zsubst(ZFg, wrong, M) != brute)


def iso_check(A, B, phi, N, name):
    """phi: A[labels] -> B[labels]; check bijective and natural along generators of S_n."""
    for n in range(N + 1):
        labels = tuple(range(n))
        SA, SB = A.structures(labels), B.structures(labels)
        img = [phi(s, labels) for s in SA]
        check(len(set(img)) == len(SA) and set(img) == set(SB), "%s bijective n=%d" % (name, n))
        if n >= 2:
            gens = [{labels[i]: labels[(i + 1) % n] for i in range(n)}]
            t = {x: x for x in labels}
            t[0], t[1] = 1, 0
            gens.append(t)
            for m in gens:
                for s in SA:
                    check(phi(A.transport(s, m), labels) == B.transport(phi(s, labels), m), "%s natural n=%d" % (name, n))


def sec4_commuting(N=5):
    Lr, Cr, Pc = Ls(True), Cs(True), Subsets(True)
    C2 = Lr.group
    Cr.group = Pc.group = C2
    Lplus = Ls(True, plus=True)
    Lplus.group = C2
    # (F/G)' = F'/G : the structure sets coincide literally
    for F in [Lr, Cr, Pc]:
        iso_check(Deriv(Quotient(F)), Quotient(Deriv(F)), lambda s, l: s, N - 1, "(F/G)'=F'/G %s" % F.name)
        iso_check(Point(Quotient(F)), Quotient(Point(F)),
                  lambda s, l: frozenset((f, s[1]) for f in s[0]), N, "(F/G)*=F*/G %s" % F.name)
    # (F/G).H = (F.H)/G and (F/G)xH = (FxH)/G, H with trivial action
    for F, H in [(Lr, Ls(False)), (Cr, Subsets(False)), (Pc, Cs(False))]:
        Ht = Trivial(H, C2)
        iso_check(Prod(Quotient(F), H), Quotient(Prod(F, Ht)),
                  lambda s, l: frozenset((s[0], f, s[2]) for f in s[1]), N, "(F/G).H %s %s" % (F.name, H.name))
        iso_check(Prod(H, Quotient(F)), Quotient(Prod(Ht, F)),
                  lambda s, l: frozenset((s[0], s[1], f) for f in s[2]), N, "H.(F/G) %s %s" % (F.name, H.name))
        iso_check(Cart(Quotient(F), H), Quotient(Cart(F, Ht)),
                  lambda s, l: frozenset((f, s[1]) for f in s[0]), N, "(F/G)xH %s %s" % (F.name, H.name))
    # (F/G) o H = (F o H)/G, Gamma on the outer F only
    for F, H in [(Lr, Cs(False)), (Pc, Ls(False, plus=True)), (Cr, Ls(False, plus=True))]:
        Ht = Trivial(H, C2)
        iso_check(Comp(Quotient(F), H), Quotient(Comp(F, Ht, outer_only=True)),
                  lambda s, l: frozenset((f, s[1]) for f in s[0]), N, "(F/G)oH %s %s" % (F.name, H.name))
    # Diagonal operations do not commute with the quotient: counts differ
    diag = []
    for n in range(N + 1):
        labels = tuple(range(n))
        a = len(Quotient(Prod(Lr, Lr)).structures(labels))
        b = len(Prod(Quotient(Lr), Quotient(Lr)).structures(labels))
        diag.append((n, a, b))
    check(any(a != b for _, a, b in diag), "(L.L)/C2 differs from (L/C2)^2 somewhere")
    # the natural map (F.G)/Gamma -> (F/G).(G/G) is well defined and onto
    for n in range(N + 1):
        labels = tuple(range(n))

        def orb(f, l):
            return frozenset(Lr.act(g, f, l) for g in (0, 1))

        def proj(t):
            U1, f, g = t
            return (U1, orb(f, tuple(x for x in labels if x in U1)), orb(g, tuple(x for x in labels if x not in U1)))
        img = set()
        for O in Quotient(Prod(Lr, Lr)).structures(labels):
            ims = {proj(t) for t in O}
            check(len(ims) == 1, "(L.L)/C2 -> (L/C2)^2 well defined n=%d" % n)
            img |= ims
        tgt = set(Prod(Quotient(Lr), Quotient(Lr)).structures(labels))
        check(img == tgt, "(L.L)/C2 -> (L/C2)^2 onto n=%d" % n)
    dcomp = []
    for n in range(N + 1):
        labels = tuple(range(n))
        a = len(Quotient(Comp(Lr, Lplus)).structures(labels))
        b = len(Comp(Quotient(Lr), Quotient(Lplus)).structures(labels))
        dcomp.append((n, a, b))
    check(any(a != b for _, a, b in dcomp), "(L o L+)/C2 differs from (L/C2) o (L+/C2)")
    return diag, dcomp


def sec5_examples():
    out = {}
    N = 7
    # L under reversal: Z^r_L = sum_n p1^{n mod 2} p2^{floor(n/2)}
    Lr = Ls(True)
    zr = Zgamma(Lr, 1, N)
    pred = {tuple([2] * (n // 2) + [1] * (n % 2)): Fraction(1) for n in range(N + 1)}
    check(zr == pred, "Z^r_L closed form")
    # types of L/C2: one per degree
    check(zeval(Zquot_brute(Lr, 6), 6) == [1] * 7, "L/C2 has one type per degree")
    # C under reversal: Z^r_C closed form
    Cr = Cs(True)
    zr = Zgamma(Cr, 1, N)
    pred = {(1,): Fraction(1), (1, 1): Fraction(1, 2), (2,): Fraction(1, 2)}
    for n in range(3, N + 1):
        if n % 2:
            pred[tuple([2] * ((n - 1) // 2) + [1])] = Fraction(1)
        else:
            pred[tuple([2] * (n // 2))] = Fraction(1, 2)
            pred[tuple([2] * ((n - 2) // 2) + [1, 1])] = Fraction(1, 2)
    check(zr == pred, "Z^r_C closed form")
    # C/C2 in degree n >= 3 has cycle index Z(D_n), generated independently
    ZQ = Zquot_brute(Cr, 6)
    for n in range(3, 7):
        rot = [tuple((i + r) % n for i in range(n)) for r in range(n)]
        ref = [tuple((r - i) % n for i in range(n)) for r in range(n)]
        Dn = rot + ref
        check(len(set(Dn)) == 2 * n, "D_%d order" % n)
        zd = {}
        for p in Dn:
            lam = cycle_type(dict(enumerate(p)))
            zd[lam] = zd.get(lam, 0) + Fraction(1, 2 * n)
        check({k: v for k, v in ZQ.items() if sum(k) == n} == zd, "Z_{C/C2} = Z(D_%d)" % n)
    check({k: v for k, v in ZQ.items() if sum(k) <= 2} == {(1,): 1, (1, 1): Fraction(1, 2), (2,): Fraction(1, 2)},
          "C/C2 = X + E2 in degrees <= 2")
    # Graphs under complementation
    Gc = Graphs(True)

    def pair_cycles(lam):
        c = sum(l // 2 for l in lam)
        for i in range(len(lam)):
            for j in range(i + 1, len(lam)):
                c += math.gcd(lam[i], lam[j])
        return c

    def pair_cycle_lengths(lam):
        out = []
        for l in lam:
            out += [l] * ((l - 1) // 2) if l % 2 else [l] * ((l - 2) // 2) + [l // 2]
        for i in range(len(lam)):
            for j in range(i + 1, len(lam)):
                g = math.gcd(lam[i], lam[j])
                out += [lam[i] * lam[j] // g] * g
        return out

    def crit(lam):
        return all(l % 4 == 0 for l in lam if l != 1) and lam.count(1) <= 1

    def zkappa(lam):
        return 2 ** pair_cycles(lam) if crit(lam) else 0

    # criterion = "all cycles on pairs even", for all types to n = 12
    for n in range(13):
        for lam in partitions(n):
            pl = pair_cycle_lengths(lam)
            check(len(pl) == pair_cycles(lam), "pair cycle count %r" % (lam,))
            check(all(x % 2 == 0 for x in pl) == crit(lam), "complement criterion %r" % (lam,))
            if n <= 9:
                wrong = (math.lcm(*lam) % 2 == 0) if lam else False
                MUT["M3 'sigma of even order' for the complement criterion"].append(wrong != crit(lam))
    zk = Zgamma(Gc, 1, 6)
    pred = {lam: Fraction(zkappa(lam), z(lam)) for n in range(7) for lam in partitions(n) if zkappa(lam)}
    check(zk == pred, "Z^kappa_G closed form, n <= 6 (brute force)")
    # self-complementary types (to n = 12) and graphs up to complementation
    sc = []
    for n in range(13):
        sc.append(sum(Fraction(zkappa(lam), z(lam)) for lam in partitions(n)))
    ZG = [sum(Fraction(2 ** pair_cycles(lam), z(lam)) for lam in partitions(n)) for n in range(13)]
    for n in range(13):
        check(sc[n].denominator == 1 and ZG[n].denominator == 1, "integrality n=%d" % n)
        check((sc[n] != 0) == (n % 4 in (0, 1)), "self-complementary types exist iff n = 0,1 mod 4, n=%d" % n)
    upto = [(ZG[n] + sc[n]) / 2 for n in range(13)]
    for n in range(7):
        check(type_count(Gc, tuple(range(n))) == upto[n], "graph types up to complement n=%d (union-find)" % n)
        tg = type_count(Graphs(False), tuple(range(n)))
        check(tg == ZG[n], "graph types n=%d" % n)
    out["selfcomp"] = [int(x) for x in sc]
    out["graphs"] = [int(x) for x in ZG]
    out["upto_comp"] = [int(x) for x in upto]
    # P under complementation: Z^c_P and the quotient
    Pc = Subsets(True)
    zc = Zgamma(Pc, 1, 6)
    # fix(c sigma) on subsets: A with sigma(A) = complement(A): every cycle even, 2^{#cycles}
    pred = {lam: Fraction(2 ** len(lam), z(lam)) for n in range(7) for lam in partitions(n) if all(l % 2 == 0 for l in lam)}
    check(zc == pred, "Z^c_P closed form")
    out["P/C2 labelled"] = [len(Quotient(Pc).structures(tuple(range(n)))) for n in range(7)]
    out["P/C2 types"] = [int(x) for x in zeval(Zquot_brute(Pc, 6), 6)]
    return out


def sec6_powers():
    """F^k/H: Z = Z_H[Z_F] for every H <= S_k, k <= 3; F^k/S_k = E_k o F when F[empty] = empty."""
    N = 4
    groups = {
        2: [perm_group("1", [], 2), perm_group("S2", [(1, 0)], 2)],
        3: [perm_group("1", [], 3), perm_group("C2", [(1, 0, 2)], 3), perm_group("A3", [(1, 2, 0)], 3),
            perm_group("S3", [(1, 0, 2), (1, 2, 0)], 3)],
    }
    Fs = [Es(), Xs(), Sum(Es(), Xs()), Subsets(False), Ls(False), Cs(False), Plus(Es())]
    for k, Hs in groups.items():
        for H in Hs:
            for F in Fs:
                ZF = Zplain(F, N)
                pred = {}
                for tau in H.elements:
                    term = {(): Fraction(1, len(H.elements))}
                    for l in cycle_type(dict(enumerate(tau))):
                        term = zmul(term, zdilate(ZF, l, N), N)
                    pred = zadd(pred, term)
                P = Power(F, k, H)
                check(Zquot_brute(P, N) == pred, "Z_{F^%d/%s} = Z_H[Z_F], F=%s" % (k, H.name, F.name))
                # Gamma-cycle index of the power at tau: product over cycles of tau
                if H.name == "S3":
                    for tau in H.elements:
                        pz = {(): Fraction(1)}
                        for l in cycle_type(dict(enumerate(tau))):
                            pz = zmul(pz, zdilate(ZF, l, N), N)
                        check(Zgamma(P, tau, N) == pz, "Z^tau(F^3) = prod Z_F(p_l,...) F=%s" % F.name)
    # F^k/S_k = E_k o F when F[empty] = empty, explicit map
    for F in [Xs(), Plus(Es()), Ls(False, plus=True), Cs(False)]:
        for k in (2, 3):
            Sk = groups[k][-1]
            Q = Quotient(Power(F, k, Sk))
            T = Trivial(F, TRIV)
            Ekk = Ek(k)
            iso_check(Q, Comp(Ekk, T),
                      lambda O, l: ((), frozenset(next(iter(O)))), 5, "F^%d/S%d = E%d o %s" % (k, k, k, F.name))
    # F[empty] = c points: F^k/S_k = sum_j multichoose(c, k - j) E_j(F_+), counted
    for F in [Es(), Sum(Es(), Xs()), Sum(Es(), Es()), Subsets(False), Sum(Es(), Ls(False))]:
        c = len(F.structures(()))
        for k in (2, 3):
            Sk = groups[k][-1]
            for n in range(5):
                labels = tuple(range(n))
                lhs = len(Quotient(Power(F, k, Sk)).structures(labels))
                rhs = sum(math.comb(c + k - j - 1, k - j) * len(Comp(Ek(j), Trivial(Plus(F), TRIV)).structures(labels))
                          for j in range(k + 1))
                check(lhs == rhs, "F^%d/S%d multiset decomposition F=%s n=%d" % (k, k, F.name, n))
    # P/C2 (complementation) = E^2/S2 (factor swap), via A -> (A, U - A)
    Pc = Subsets(True)
    iso_check(Quotient(Pc), Quotient(Power(Es(), 2, groups[2][-1])),
              lambda O, l: frozenset(((A, ()), (frozenset(l) - A, ())) for A in O), 5, "P/comp = E^2/S2")
    vals = [len(Quotient(Power(Es(), 2, groups[2][-1])).structures(tuple(range(n)))) for n in range(6)]
    return vals


def main():
    for F in [Ls(True), Cs(True), Subsets(True), Graphs(True), Colourings(3)]:
        sec1_species_axioms(F, 4)
    for F, N in [(Ls(True), 5), (Cs(True), 5), (Subsets(True), 5), (Graphs(True), 4), (Colourings(3), 4),
                 (Colourings(2), 5)]:
        sec2_burnside(F, N)
    sec3_operation_rules()
    diag, dcomp = sec4_commuting()
    ex = sec5_examples()
    pw = sec6_powers()
    print("(L.L)/C2 against (L/C2).(L/C2), (n, a, b):", diag)
    print("(L o L+)/C2 against (L/C2) o (L+/C2), (n, a, b):", dcomp)
    for k, v in ex.items():
        print(k, v)
    print("|(E^2/S2)[n]|, n = 0..5:", pw)
    for k, v in MUT.items():
        print("mutation %s: detected in %d of %d cases" % (k, sum(v), len(v)))
        check(any(v), "mutation %s detected" % k)
    print("checks: %d, failures: %d" % (CHECKS, len(FAILS)))
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
