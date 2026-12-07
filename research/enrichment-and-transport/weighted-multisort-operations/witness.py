#!/usr/bin/env python3
"""Exhaustive finite witness for library/laws/weighted-multisort-operations.md.

Weighted k-sort species with explicit structures, transports and weights in
Z[a, r, s, t]; the operations +, ., substitution, Cartesian product,
functorial composition, partial derivative and pointing built generically;
every law checked by an explicit forward map for bijectivity, exact weight
preservation and naturality (all automorphisms of the k-set and one
relabelling to fresh labels).  Run: python3 witness.py
"""
from itertools import permutations, product, combinations
import sys

# ---------------------------------------------------------------- weights
VARS = ('a', 'r', 's', 't')


def mono(**e):
    return {tuple(e.get(v, 0) for v in VARS): 1}


ONE = {(0, 0, 0, 0): 1}


def pmul(p, q):
    out = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            out[m] = out.get(m, 0) + c1 * c2
    return {m: c for m, c in out.items() if c}


def padd(p, q):
    out = dict(p)
    for m, c in q.items():
        out[m] = out.get(m, 0) + c
    return {m: c for m, c in out.items() if c}


def ppow(p, n):
    out = ONE
    for _ in range(n):
        out = pmul(out, p)
    return out


def pkey(p):
    return tuple(sorted(p.items()))


# ---------------------------------------------------------------- k-sets
# A k-set is a tuple of frozensets; a multibijection a tuple of dicts.

def total(U):
    return [(i, u) for i, Ui in enumerate(U) for u in Ui]


def kset_of_tagged(block, k):
    return tuple(frozenset(u for (i, u) in block if i == j) for j in range(k))


def restrict(sig, V):
    return tuple({u: s[u] for u in Vi} for s, Vi in zip(sig, V))


def apply_kset(sig, V):
    return tuple(frozenset(s[u] for u in Vi) for s, Vi in zip(sig, V))


def tagged_map(sig):
    return {(i, u): (i, v) for i, s in enumerate(sig) for u, v in s.items()}


def set_partitions(elems):
    elems = list(elems)
    if not elems:
        yield []
        return
    first, rest = elems[0], elems[1:]
    for p in set_partitions(rest):
        for j in range(len(p)):
            yield p[:j] + [p[j] | {first}] + p[j + 1:]
        yield p + [frozenset([first])]


def subsets(S):
    S = list(S)
    for r in range(len(S) + 1):
        for c in combinations(S, r):
            yield frozenset(c)


def dissections(U):
    for V in product(*[list(subsets(Ui)) for Ui in U]):
        yield tuple(V), tuple(Ui - Vi for Ui, Vi in zip(U, V))


def automorphisms(U):
    per = []
    for Ui in U:
        L = sorted(Ui, key=repr)
        per.append([dict(zip(L, p)) for p in permutations(L)])
    for combo in product(*per):
        yield tuple(combo)


def fresh(U):
    return tuple({u: ('f', u) for u in Ui} for Ui in U)


def canon(sizes):
    return tuple(frozenset('xyzw'[i] + str(j) for j in range(n)) for i, n in enumerate(sizes))


def boxes(k, maxtot):
    for sizes in product(range(maxtot + 1), repeat=k):
        if sum(sizes) <= maxtot:
            yield sizes


# ---------------------------------------------------------------- species
class Species:
    k = 1
    weighted = True

    def structs(self, U):
        raise NotImplementedError

    def transport(self, sig, s):
        raise NotImplementedError

    def weight(self, s):
        return ONE


class Zero(Species):
    def __init__(self, k):
        self.k = k
        self.weighted = False

    def structs(self, U):
        return []


class Const(Species):
    """n structures on the empty k-set, weights ws."""

    def __init__(self, k, ws):
        self.k, self.ws = k, ws
        self.weighted = any(w != ONE for w in ws)

    def structs(self, U):
        return [('c', j) for j in range(len(self.ws))] if all(not Ui for Ui in U) else []

    def transport(self, sig, s):
        return s

    def weight(self, s):
        return self.ws[s[1]]


class Sing(Species):
    """X_i: one structure on a k-set whose only element has sort i; weight w."""

    def __init__(self, k, i, w=ONE):
        self.k, self.i, self.w = k, i, w
        self.weighted = w != ONE

    def structs(self, U):
        if len(U[self.i]) == 1 and all(not Uj for j, Uj in enumerate(U) if j != self.i):
            return [('x', next(iter(U[self.i])))]
        return []

    def transport(self, sig, s):
        return ('x', sig[self.i][s[1]])

    def weight(self, s):
        return self.w


class Eset(Species):
    """E(X_1 + ... + X_k) with weight prod ws[i]^{|U_i|}."""

    def __init__(self, k, ws=None):
        self.k = k
        self.ws = ws or [ONE] * k
        self.weighted = any(w != ONE for w in self.ws)

    def structs(self, U):
        return [('E', U)]

    def transport(self, sig, s):
        return ('E', apply_kset(sig, s[1]))

    def weight(self, s):
        out = ONE
        for w, Ui in zip(self.ws, s[1]):
            out = pmul(out, ppow(w, len(Ui)))
        return out


class EsetSort(Species):
    """E(X_i) as a k-sort species: one structure when only sort i is inhabited; weight w^{|U_i|}."""

    def __init__(self, k, i, w=ONE):
        self.k, self.i, self.w = k, i, w

    def structs(self, U):
        return [('E', U)] if all(not Uj for j, Uj in enumerate(U) if j != self.i) else []

    def transport(self, sig, s):
        return ('E', apply_kset(sig, s[1]))

    def weight(self, s):
        return ppow(self.w, len(s[1][self.i]))


class Eps(Species):
    """epsilon_i = X_i . E: an element of sort i (the k-sort projection)."""

    def __init__(self, k, i):
        self.k, self.i = k, i
        self.weighted = False

    def structs(self, U):
        return [('e', u) for u in sorted(U[self.i], key=repr)]

    def transport(self, sig, s):
        return ('e', sig[self.i][s[1]])


class Colourings(Species):
    """functions c_i : U_i -> [m_i] for each sort, weight prod ws[i]^{|U_i|}."""

    def __init__(self, ms, ws):
        self.k, self.ms, self.ws = len(ms), ms, ws

    def structs(self, U):
        out = []
        lists = [sorted(Ui, key=repr) for Ui in U]
        for cols in product(*[list(product(range(m), repeat=len(L))) for m, L in zip(self.ms, lists)]):
            out.append(('col', tuple(frozenset(zip(L, c)) for L, c in zip(lists, cols))))
        return out

    def transport(self, sig, s):
        return ('col', tuple(frozenset((si[u], c) for u, c in ci) for si, ci in zip(sig, s[1])))

    def weight(self, s):
        out = ONE
        for w, ci in zip(self.ws, s[1]):
            out = pmul(out, ppow(w, len(ci)))
        return out


# ---- unisort species on the total set, with sort-sensitive weights
class Graphs(Species):
    """simple graphs on U_1 + ... + U_k, weight r^{edges} (r^{edges} * a^{mixed edges})."""

    def __init__(self, k):
        self.k = k

    def structs(self, U):
        T = sorted(total(U), key=repr)
        pairs = [frozenset(p) for p in combinations(T, 2)]
        return [('G', frozenset(c)) for c in subsets(pairs)]

    def transport(self, sig, s):
        tm = tagged_map(sig)
        return ('G', frozenset(frozenset(tm[x] for x in e) for e in s[1]))

    def weight(self, s):
        mixed = sum(1 for e in s[1] if len({i for (i, _) in e}) > 1)
        return pmul(ppow(mono(r=1), len(s[1])), ppow(mono(a=1), mixed))


class Cycles(Species):
    """oriented cycles on U_1 + ... + U_k, weight t^{#successor pairs (sort 0 -> sort 1)}."""

    def __init__(self, k):
        self.k = k

    def structs(self, U):
        T = sorted(total(U), key=repr)
        if not T:
            return []
        first, rest = T[0], T[1:]
        out = []
        for p in permutations(rest):
            seq = (first,) + p
            out.append(('C', frozenset((seq[j], seq[(j + 1) % len(seq)]) for j in range(len(seq)))))
        return out

    def transport(self, sig, s):
        tm = tagged_map(sig)
        return ('C', frozenset((tm[x], tm[y]) for x, y in s[1]))

    def weight(self, s):
        n = sum(1 for (x, y) in s[1] if x[0] == 0 and y[0] == 1)
        return ppow(mono(t=1), n)


class Lists(Species):
    """linear orders of U_1 + ... + U_k, weight s^{#sort changes}."""

    def __init__(self, k):
        self.k = k

    def structs(self, U):
        return [('L', p) for p in permutations(sorted(total(U), key=repr))]

    def transport(self, sig, s):
        tm = tagged_map(sig)
        return ('L', tuple(tm[x] for x in s[1]))

    def weight(self, s):
        ch = sum(1 for x, y in zip(s[1], s[1][1:]) if x[0] != y[0])
        return ppow(mono(s=1), ch)


class Phi(Species):
    """two sorts: functions U_0 -> U_1, weight s^{|image|}."""
    k = 2

    def structs(self, U):
        A, B = sorted(U[0], key=repr), sorted(U[1], key=repr)
        return [('F', frozenset(zip(A, im))) for im in product(B, repeat=len(A))]

    def transport(self, sig, s):
        return ('F', frozenset((sig[0][u], sig[1][v]) for u, v in s[1]))

    def weight(self, s):
        return ppow(mono(s=1), len({v for _, v in s[1]}))


class Subsets(Species):
    """subsets of the total set, weight t^{|subset|}; unweighted if w is None."""

    def __init__(self, k, weighted=True):
        self.k, self.weighted = k, weighted

    def structs(self, U):
        return [('S', A) for A in subsets(total(U))]

    def transport(self, sig, s):
        tm = tagged_map(sig)
        return ('S', frozenset(tm[x] for x in s[1]))

    def weight(self, s):
        return ppow(mono(t=1), len(s[1])) if self.weighted else ONE


class Unweight(Species):
    def __init__(self, F):
        self.F, self.k, self.weighted = F, F.k, False

    def structs(self, U):
        return self.F.structs(U)

    def transport(self, sig, s):
        return self.F.transport(sig, s)


class Scale(Species):
    def __init__(self, F, alpha):
        self.F, self.k, self.alpha = F, F.k, alpha

    def structs(self, U):
        return self.F.structs(U)

    def transport(self, sig, s):
        return self.F.transport(sig, s)

    def weight(self, s):
        return pmul(self.alpha, self.F.weight(s))


class Restrict0(Species):
    """F restricted to the empty k-set (the constant part F_0)."""

    def __init__(self, F):
        self.F, self.k = F, F.k

    def structs(self, U):
        return self.F.structs(U) if all(not Ui for Ui in U) else []

    def transport(self, sig, s):
        return self.F.transport(sig, s)

    def weight(self, s):
        return self.F.weight(s)


# ---------------------------------------------------------------- operations
class Sum(Species):
    def __init__(self, F, G):
        assert F.k == G.k
        self.F, self.G, self.k = F, G, F.k

    def structs(self, U):
        return [('L', f) for f in self.F.structs(U)] + [('R', g) for g in self.G.structs(U)]

    def transport(self, sig, s):
        return (s[0], (self.F if s[0] == 'L' else self.G).transport(sig, s[1]))

    def weight(self, s):
        return (self.F if s[0] == 'L' else self.G).weight(s[1])


class Prod(Species):
    """(F.G)[U] = sum over k-set dissections (V, W) of F[V] x G[W]; weight w(f)v(g)."""

    def __init__(self, F, G):
        assert F.k == G.k
        self.F, self.G, self.k = F, G, F.k

    def structs(self, U):
        out = []
        for V, W in dissections(U):
            for f in self.F.structs(V):
                for g in self.G.structs(W):
                    out.append(('P', V, f, g))
        return out

    def transport(self, sig, s):
        _, V, f, g = s
        W = tuple(frozenset(si) - Vi for si, Vi in zip(sig, V))
        return ('P', apply_kset(sig, V), self.F.transport(restrict(sig, V), f),
                self.G.transport(restrict(sig, W), g))

    def weight(self, s):
        return pmul(self.F.weight(s[2]), self.G.weight(s[3]))


class Cart(Species):
    def __init__(self, F, G):
        assert F.k == G.k
        self.F, self.G, self.k = F, G, F.k
        self.weighted = F.weighted or G.weighted

    def structs(self, U):
        return [('X', f, g) for f in self.F.structs(U) for g in self.G.structs(U)]

    def transport(self, sig, s):
        return ('X', self.F.transport(sig, s[1]), self.G.transport(sig, s[2]))

    def weight(self, s):
        return pmul(self.F.weight(s[1]), self.G.weight(s[2]))


class Subst(Species):
    """F(G_1, ..., G_m): F m-sort, G_j k-sort (Definition 3.25).

    A structure is ('S', blocks, f): blocks a frozenset of (C, j, g) with C a
    class of a partition of the tagged total set, j its colour, g in G_j[C];
    f an F-structure on the m-set whose j-th part is the classes coloured j
    (classes are the labels)."""

    def __init__(self, F, Gs):
        assert F.k == len(Gs) and len({G.k for G in Gs}) == 1
        self.F, self.Gs, self.k = F, Gs, Gs[0].k

    def structs(self, U):
        out = []
        m = len(self.Gs)
        for part in set_partitions(total(U)):
            for chi in product(range(m), repeat=len(part)):
                opts = [[(C, j, g) for g in self.Gs[j].structs(kset_of_tagged(C, self.k))]
                        for C, j in zip(part, chi)]
                if any(not o for o in opts):
                    continue
                mset = tuple(frozenset(C for C, j in zip(part, chi) if j == jj) for jj in range(m))
                fs = self.F.structs(mset)
                for choice in product(*opts):
                    for f in fs:
                        out.append(('S', frozenset(choice), f))
        return out

    def transport(self, sig, s):
        tm = tagged_map(sig)
        newblocks, bmap = [], {}
        for C, j, g in s[1]:
            C2 = frozenset(tm[x] for x in C)
            bmap[C] = C2
            g2 = self.Gs[j].transport(restrict(sig, kset_of_tagged(C, self.k)), g)
            newblocks.append((C2, j, g2))
        m = len(self.Gs)
        fsig = tuple({C: bmap[C] for C, j, _ in s[1] if j == jj} for jj in range(m))
        return ('S', frozenset(newblocks), self.F.transport(fsig, s[2]))

    def weight(self, s):
        out = self.F.weight(s[2])
        for C, j, g in s[1]:
            out = pmul(out, self.Gs[j].weight(g))
        return out


class FComp(Species):
    """F box (G_1, ..., G_m): F weighted m-sort, G_j unweighted k-sort."""

    def __init__(self, F, Gs):
        assert F.k == len(Gs) and all(not G.weighted for G in Gs), "inner species must be unweighted"
        self.F, self.Gs, self.k = F, Gs, Gs[0].k
        self.weighted = F.weighted

    def structs(self, U):
        return self.F.structs(tuple(frozenset(G.structs(U)) for G in self.Gs))

    def transport(self, sig, s):
        dom = None
        gsig = []
        for G in self.Gs:
            U = tuple(frozenset(si) for si in sig)
            gsig.append({g: G.transport(sig, g) for g in G.structs(U)})
        return self.F.transport(tuple(gsig), s)

    def weight(self, s):
        return self.F.weight(s)


STAR = {}


def star(i):
    return ('*', i)


class Deriv(Species):
    """partial derivative in sort i: F on U with a fixed added point * of sort i."""

    def __init__(self, F, i):
        self.F, self.i, self.k = F, i, F.k
        self.weighted = F.weighted

    def plus(self, U):
        return tuple(Uj | {star(self.i)} if j == self.i else Uj for j, Uj in enumerate(U))

    def structs(self, U):
        return self.F.structs(self.plus(U))

    def transport(self, sig, s):
        sig2 = tuple({**sj, star(self.i): star(self.i)} if j == self.i else sj
                     for j, sj in enumerate(sig))
        return self.F.transport(sig2, s)

    def weight(self, s):
        return self.F.weight(s)


class Point(Species):
    """pointing in sort i: (f, u) with u in U_i."""

    def __init__(self, F, i):
        self.F, self.i, self.k = F, i, F.k
        self.weighted = F.weighted

    def structs(self, U):
        return [('pt', f, u) for f in self.F.structs(U) for u in sorted(U[self.i], key=repr)]

    def transport(self, sig, s):
        return ('pt', self.F.transport(sig, s[1]), sig[self.i][s[2]])

    def weight(self, s):
        return self.F.weight(s[1])


# ---------------------------------------------------------------- harness
CHECKS = 0
FAILS = []


def ok(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(msg)
    return cond


def check_functorial(name, F, maxtot):
    for sizes in boxes(F.k, maxtot):
        U = canon(sizes)
        S = F.structs(U)
        Sset = set(S)
        ok(len(S) == len(Sset), f'{name}: duplicate structures at {sizes}')
        auts = list(automorphisms(U))
        ident = tuple({u: u for u in Ui} for Ui in U)
        for s in S:
            ok(F.transport(ident, s) == s, f'{name}: identity at {sizes}')
        for s1 in auts:
            for s in S:
                t = F.transport(s1, s)
                ok(t in Sset, f'{name}: transport leaves F[U] at {sizes}')
                ok(pkey(F.weight(t)) == pkey(F.weight(s)), f'{name}: transport changes weight at {sizes}')
            for s2 in auts[:6]:
                comp = tuple({u: s2[i][s1[i][u]] for u in U[i]} for i in range(len(U)))
                for s in S:
                    ok(F.transport(comp, s) == F.transport(s2, F.transport(s1, s)),
                       f'{name}: composition at {sizes}')


def check_iso(name, F, G, phi, maxtot, expect=True, quiet=False):
    """phi(U, s) -> G-structure.  Checks bijection, weights, naturality."""
    global CHECKS
    good = True
    nonempty = 0
    for sizes in boxes(F.k, maxtot):
        U = canon(sizes)
        SF, SG = F.structs(U), G.structs(U)
        nonempty += bool(SF)
        img = {}
        for s in SF:
            img[s] = phi(U, s)
        good &= (len(SF) == len(SG) and set(img.values()) == set(SG) and len(set(img.values())) == len(SF))
        for s in SF:
            good &= pkey(F.weight(s)) == pkey(G.weight(img[s]))
            CHECKS += 1
        sigs = list(automorphisms(U)) + [fresh(U)]
        for sig in sigs:
            V = apply_kset(sig, U)
            for s in SF:
                good &= phi(V, F.transport(sig, s)) == G.transport(sig, img[s])
                CHECKS += 1
        if not good:
            break
    CHECKS += 1
    if expect:
        if not good:
            FAILS.append(f'{name}: iso check failed at {sizes}')
        elif not quiet:
            print(f'  ok   {name}  (boxes with structures: {nonempty})')
    else:
        if good:
            FAILS.append(f'{name}: negative control NOT rejected')
        else:
            print(f'  ok   {name}  (negative control rejected at {sizes})')
    return good


def check_equal(name, F, G, maxtot):
    return check_iso(name + ' [equality]', F, G, lambda U, s: s, maxtot)


def inventory(F, U):
    out = {}
    for s in F.structs(U):
        out = padd(out, F.weight(s))
    return out


# ---------------------------------------------------------------- the laws
def main():
    k = 2
    a, r, s_, t = mono(a=1), mono(r=1), mono(s=1), mono(t=1)
    Gr, Cy, Li, Ph = Graphs(2), Cycles(2), Lists(2), Phi()
    Xs, Yt = Sing(2, 0, s_), Sing(2, 1, t)
    sample = [('Graphs_r(X+Y)', Gr), ('C_t(X+Y)', Cy), ('Phi_s', Ph), ('L_s(X+Y)', Li),
              ('X_s', Xs), ('Y_t', Yt), ('E', Eset(2)), ('2_{a,1}', Const(2, [a, ONE]))]
    small = dict(sample)
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    M3 = min(M, 3)

    print('§1 functoriality of every operation (Ex. 3.20 a)')
    F, G, H = Cy, Ph, Prod(Xs, Eset(2, [ONE, t]))
    built = [('F+G', Sum(F, G)), ('F.G', Prod(F, G)), ('FxG', Cart(Gr, Ph)),
             ('F(G1,G2)', Subst(Ph, [Prod(Xs, Eset(2)), Sum(Yt, Prod(Xs, Yt))])),
             ('d_X F', Deriv(Cy, 0)), ('d_Y F', Deriv(Ph, 1)), ('F^{.X}', Point(Gr, 0)),
             ('Subsets_t box (eps_X, P^[2]-ish)', FComp(Subsets(2), [Eps(2, 0), Unweight(Ph)])),
             ('C_t(X+Y) box (eps_X, eps_Y)', FComp(Cy, [Eps(2, 0), Eps(2, 1)]))]
    for name, Sp in built:
        check_functorial(name, Sp, M3)
        print(f'  ok   functorial: {name}')

    print('§2 sum (Ex. 2.1 analogue)')
    for (n1, F), (n2, G), (n3, H) in [(sample[0], sample[1], sample[2]), (sample[2], sample[4], sample[7])]:
        check_iso(f'({n1}+{n2})+{n3} -> {n1}+({n2}+{n3})', Sum(Sum(F, G), H), Sum(F, Sum(G, H)),
                  lambda U, s: s[1] if False else (('L', s[1][1]) if s[0] == 'L' and s[1][0] == 'L' else
                                                  ('R', ('L', s[1][1])) if s[0] == 'L' else ('R', ('R', s[1]))), M)
        check_iso(f'{n1}+{n2} -> {n2}+{n1}', Sum(F, G), Sum(G, F),
                  lambda U, s: ('R' if s[0] == 'L' else 'L', s[1]), M)
        check_iso(f'{n1}+0 -> {n1}', Sum(F, Zero(2)), F, lambda U, s: s[1], M)

    print('§3 product (Ex. 2.4 analogue)')

    def assoc(U, s):
        _, V, fg, h = s
        _, V1, f, g = fg
        return ('P', V1, f, ('P', tuple(Vi - V1i for Vi, V1i in zip(V, V1)), g, h))

    def comm(U, s):
        _, V, f, g = s
        return ('P', tuple(Ui - Vi for Ui, Vi in zip(U, V)), g, f)

    def distr(U, s):
        _, V, f, gh = s
        return (gh[0], ('P', V, f, gh[1]))

    trip = [(Cy, Ph, Xs), (Gr, Yt, Const(2, [a, ONE])), (Li, Ph, Eset(2, [s_, t]))]
    for F, G, H in trip:
        check_iso('(F.G).H -> F.(G.H)', Prod(Prod(F, G), H), Prod(F, Prod(G, H)), assoc, M)
        check_iso('F.G -> G.F', Prod(F, G), Prod(G, F), comm, M)
        check_iso('F.1 -> F', Prod(F, Const(2, [ONE])), F, lambda U, s: s[2], M)
        check_iso('F.(G+H) -> F.G + F.H', Prod(F, Sum(G, H)), Sum(Prod(F, G), Prod(F, H)), distr, M)
        ok(all(not Prod(F, Zero(2)).structs(canon(sz)) for sz in boxes(2, M)), 'F.0 nonempty')

    def three(U, s):
        idx = 2 if s[0] == 'R' else (1 if s[1][0] == 'R' else 0)
        f = s[1] if s[0] == 'R' else s[1][1]
        return ('P', tuple(frozenset() for _ in U), ('c', idx), f)

    check_iso('F+F+F -> 3.F', Sum(Sum(Cy, Cy), Cy), Prod(Const(2, [ONE] * 3), Cy), three, M)
    # weighted version of n.F: a_1 + a_2 + a_3 structures on the empty set give sum of scaled copies
    check_iso('aF + F -> (a + 1).F', Sum(Scale(Ph, a), Ph), Prod(Const(2, [a, ONE]), Ph),
              lambda U, s: ('P', (frozenset(), frozenset()), ('c', 0 if s[0] == 'L' else 1), s[1]), M)

    print('§4 substitution (Ex. 2.14 analogue, multisort)')
    # F 2-sort, G = (G1, G2) 2-sort (p = 2), H = (H1, H2) 2-sort
    FS = Ph
    G1, G2 = Sum(Xs, Prod(Xs, Yt)), Prod(Yt, Eset(2, [ONE, a]))
    H1, H2 = Sum(Sing(2, 0), Prod(Sing(2, 0), Sing(2, 0, r))), Sing(2, 1, t)

    def subst_assoc(U, s):
        # LHS (F o G) o H : ('S', hblocks, ('S', gblocks, f)) ; hblocks (B, l, h) ;
        # gblocks (C, j, g) with C a set of tagged (l, B)
        _, hblocks, fg = s
        _, gblocks, f = fg
        hb = {B: (l, h) for B, l, h in hblocks}
        newblocks, cmap = [], {}
        for C, j, g in gblocks:
            D = frozenset().union(*[B for (_, B) in C])
            cmap[C] = D
            inner = ('S', frozenset((B, hb[B][0], hb[B][1]) for (_, B) in C), g)
            newblocks.append((D, j, inner))
        fsig = tuple({C: cmap[C] for C, j, _ in gblocks if j == jj} for jj in range(2))
        return ('S', frozenset(newblocks), FS.transport(fsig, f))

    LHS = Subst(Subst(FS, [G1, G2]), [H1, H2])
    RHS = Subst(FS, [Subst(G1, [H1, H2]), Subst(G2, [H1, H2])])
    check_iso('(F o G) o H -> F o (G o H)', LHS, RHS, subst_assoc, M)

    def neutral_right(U, s):
        _, blocks, f = s
        fsig = tuple({C: next(iter(C))[1] for C, j, _ in blocks if j == jj} for jj in range(2))
        return FS.transport(fsig, f)

    check_iso('F(X, Y) -> F', Subst(FS, [Sing(2, 0), Sing(2, 1)]), FS, neutral_right, M)
    check_iso('Y(G1, G2) -> G2', Subst(Sing(2, 1), [G1, G2]), G2, lambda U, s: next(iter(s[1]))[2], M)
    K = Cy
    check_iso('(F+K)(G) -> F(G)+K(G)', Subst(Sum(FS, K), [G1, G2]), Sum(Subst(FS, [G1, G2]), Subst(K, [G1, G2])),
              lambda U, s: (s[2][0], ('S', s[1], s[2][1])), M)

    def prod_subst(U, s):
        _, blocks, (_, V, f, kk) = s
        inF = [b for b in blocks if b[0] in V[b[1]]]
        inK = [b for b in blocks if b[0] not in V[b[1]]]
        UF = tuple(frozenset(u for b in inF for (i, u) in b[0] if i == j) for j in range(2))
        return ('P', UF, ('S', frozenset(inF), f), ('S', frozenset(inK), kk))

    check_iso('(F.K)(G) -> F(G).K(G)', Subst(Prod(FS, K), [G1, G2]),
              Prod(Subst(FS, [G1, G2]), Subst(K, [G1, G2])), prod_subst, M)
    check_iso('F(0, 0) -> F_0', Subst(Sum(Const(2, [a]), FS), [Zero(2), Zero(2)]),
              Restrict0(Sum(Const(2, [a]), FS)), lambda U, s: s[2], M)

    # G(0) != 0: Definition 3.25 uses classes that are non-empty, so G[empty] never enters.
    G0 = Sum(Const(2, [a]), G1)   # a structure on the empty 2-set
    check_iso('G(0) != 0: (F o G) o H -> F o (G o H) still natural',
              Subst(Subst(FS, [G0, G2]), [H1, Sum(Const(2, [ONE]), H2)]),
              Subst(FS, [Subst(G0, [H1, Sum(Const(2, [ONE]), H2)]), Subst(G2, [H1, Sum(Const(2, [ONE]), H2)])]),
              subst_assoc, M)
    check_iso('G(0) != 0: F(G) = F(G - G(0)) (equality)', Subst(FS, [G0, G2]), Subst(FS, [G1, G2]),
              lambda U, s: ('S', frozenset((C, j, g[1] if j == 0 else g) for C, j, g in s[1]), s[2]), M)
    # series: E o (1 + X) has one structure on every set (only singleton classes), so its
    # generating series is e^x, not E(1 + x) = e * e^x
    EplusX = Subst(Eset(1), [Sum(Const(1, [ONE]), Sing(1, 0))])
    ok([len(EplusX.structs(canon((n,)))) for n in range(5)] == [1, 1, 1, 1, 1], 'E o (1+X) counts')

    print('§5 Cartesian product (Ex. 2.44 analogue)')
    for F, G, H in [(Gr, Ph, Cy), (Cy, Li, Eset(2, [s_, t])), (Ph, Gr, Scale(Eset(2), a))]:
        check_iso('(FxG)xH -> Fx(GxH)', Cart(Cart(F, G), H), Cart(F, Cart(G, H)),
                  lambda U, s: ('X', s[1][1], ('X', s[1][2], s[2])), M)
        check_iso('FxG -> GxF', Cart(F, G), Cart(G, F), lambda U, s: ('X', s[2], s[1]), M)
        check_iso('FxE -> F', Cart(F, Eset(2)), F, lambda U, s: s[1], M)
        check_iso('Fx(G+H) -> FxG + FxH', Cart(F, Sum(G, H)), Sum(Cart(F, G), Cart(F, H)),
                  lambda U, s: (s[2][0], ('X', s[1], s[2][1])), M)
        for i in range(2):
            check_iso(f'(FxG)^.{i} -> F^.{i} x G', Point(Cart(F, G), i), Cart(Point(F, i), G),
                      lambda U, s, i=i: ('X', ('pt', s[1][1], s[2]), s[1][2]), M)
            check_iso(f'(FxG)^.{i} -> F x G^.{i}', Point(Cart(F, G), i), Cart(F, Point(G, i)),
                      lambda U, s, i=i: ('X', s[1][1], ('pt', s[1][2], s[2])), M)
            check_equal(f'd_{i}(FxG) = d_{i}F x d_{i}G', Deriv(Cart(F, G), i),
                        Cart(Deriv(F, i), Deriv(G, i)), M)
        check_iso('F x E_a -> a.F (weighted neutral element scales)', Cart(F, Const(2, [a]) if False else Scale(Eset(2), a)),
                  Scale(F, a), lambda U, s: s[1], M)

    # Ex. 2.44 b iii, iv: the diagonal comparisons are natural injections that multiply weight
    def check_embedding(name, F, G, phi, factor, maxtot):
        global CHECKS
        good = True
        for sizes in boxes(F.k, maxtot):
            U = canon(sizes)
            SF, SG = F.structs(U), set(G.structs(U))
            img = {x: phi(U, x) for x in SF}
            good &= set(img.values()) <= SG and len(set(img.values())) == len(SF)
            for x in SF:
                good &= pkey(G.weight(img[x])) == pkey(pmul(F.weight(x), factor(x)))
                CHECKS += 1
            for sig in list(automorphisms(U)) + [fresh(U)]:
                V = apply_kset(sig, U)
                for x in SF:
                    good &= phi(V, F.transport(sig, x)) == G.transport(sig, img[x])
                    CHECKS += 1
        ok(good, name)
        print(f'  ok   {name}' if good else f'  FAIL {name}')

    Hw = Sum(Xs, Prod(Yt, Eset(2, [ONE, a])))
    for F, G in [(Cy, Gr), (Ph, Li)]:
        check_embedding('(FxG).H -> (F.H)x(G.H) natural injective, weight times u(h)', Prod(Cart(F, G), Hw),
                        Cart(Prod(F, Hw), Prod(G, Hw)),
                        lambda U, x: ('X', ('P', x[1], x[2][1], x[3]), ('P', x[1], x[2][2], x[3])),
                        lambda x: Hw.weight(x[3]), M3)

    Hs = Sum(Xs, Prod(Xs, Sing(2, 1, t)))

    def blocks_weight(x):
        out = ONE
        for C, j, g in x[1]:
            out = pmul(out, Hs.weight(g))
        return out
    check_embedding('(FxG)(H) -> F(H)xG(H) natural injective, weight times prod u(h_p)',
                    Subst(Cart(Cycles(1), Lists(1)), [Hs]), Cart(Subst(Cycles(1), [Hs]), Subst(Lists(1), [Hs])),
                    lambda U, x: ('X', ('S', x[1], x[2][1]), ('S', x[1], x[2][2])), blocks_weight, M3)

    print('§6 functorial composition (Ex. 2.53 analogue, multisort)')
    # F weighted 2-sort; G = (G1, G2) unweighted 2-sort (p = 2); H = (H1, H2) unweighted 2-sort
    Fw = Subsets(2)                              # weighted t^{|A|}
    Fw2 = Cy                                     # weighted t^{#X->Y}
    Gu1, Gu2 = Eps(2, 0), Unweight(Prod(Sing(2, 0), Sing(2, 1)))
    Hu1, Hu2 = Eps(2, 1), Eps(2, 0)
    check_equal('F box (G box H) = (F box G) box H', FComp(Fw, [FComp(Gu1, [Hu1, Hu2]), FComp(Gu2, [Hu1, Hu2])]),
                FComp(FComp(Fw, [Gu1, Gu2]), [Hu1, Hu2]), M3)
    for FF in (Fw, Fw2):
        check_iso('F box (eps_X, eps_Y) -> F', FComp(FF, [Eps(2, 0), Eps(2, 1)]), FF,
                  lambda U, s, FF=FF: FF.transport(tuple({('e', u): u for u in Ui} for Ui in U), s), M3)
    check_iso('eps_Y box (G1, G2) -> G2', FComp(Eps(2, 1), [Gu1, Gu2]), Gu2, lambda U, s: s[1], M3)
    check_equal('(F x K) box G = (F box G) x (K box G)', FComp(Cart(Fw, Fw2), [Gu1, Gu2]),
                Cart(FComp(Fw, [Gu1, Gu2]), FComp(Fw2, [Gu1, Gu2])), M3)
    for i in range(2):
        check_equal(f'd_{i}(F box G) = F box d_{i}G', Deriv(FComp(Fw, [Gu1, Gu2]), i),
                    FComp(Fw, [Deriv(Gu1, i), Deriv(Gu2, i)]), M3)
    # left distributivity fails: P_t box (G x H) versus (P_t box G) x (P_t box H), one sort
    P1 = Subsets(1)
    E1 = Eps(1, 0)
    lhs = [len(FComp(P1, [Cart(E1, E1)]).structs(canon((n,)))) for n in range(4)]
    rhs = [len(Cart(FComp(P1, [E1]), FComp(P1, [E1])).structs(canon((n,)))) for n in range(4)]
    print(f'       P box (eps x eps): {lhs};  (P box eps) x (P box eps): {rhs}')
    ok(lhs == [1, 2, 16, 512] and rhs == [1, 4, 16, 64], 'left distributivity counts')
    # F x F = ((X + X^2) . E) box F for unweighted multisort F
    Q = Prod(Sum(Sing(1, 0), Prod(Sing(1, 0), Sing(1, 0))), Eset(1))
    for FF in (Unweight(Ph), Unweight(Gr), Unweight(Cy)):
        def sq(U, s, FF=FF):
            f, g = s[1], s[2]
            A = frozenset(FF.structs(U))
            if f == g:
                return ('P', (frozenset([f]),), ('L', ('x', f)), ('E', (A - {f},)))
            inner = ('P', (frozenset([f]),), ('x', f), ('x', g))
            return ('P', (frozenset([f, g]),), ('R', inner), ('E', (A - {f, g},)))
        check_iso('F x F -> ((X + X^2).E) box F (unweighted)', Cart(FF, FF), FComp(Q, [FF]), sq, M3)
    # weighted obstruction: F_w = 1 + X_t; |F_w x F_w [n]| = 1, t^2 at n = 0, 1 while |F[0]| = |F[1]| = 1
    Fo = Sum(Const(1, [ONE]), Sing(1, 0, t))
    inv = [pkey(inventory(Cart(Fo, Fo), canon((n,)))) for n in range(2)]
    ok(inv[0] != inv[1] and all(len(Fo.structs(canon((n,)))) == 1 for n in range(2)),
       'weighted F x F obstruction')
    print('       1 + X_t: |F[0]| = |F[1]| = 1 but inventories of F x F are 1 and t^2')

    print('§7 Example 3.28: F_w(m X_s, n Y_t) = F_w x E(m X_s + n Y_t) = F_w x E(X_s)^m E(Y_t)^n')
    m, n = 2, 1
    mXs = Sum(Xs, Xs)
    to_col_maps = []
    for FF in (Ph, Cy, Gr):
        def to_col(U, s, FF=FF):
            _, blocks, f = s
            cols = [set(), set()]
            fsig = [{}, {}]
            for C, j, g in blocks:
                (i, u), = C
                c = (0 if g[0] == 'L' else 1) if j == 0 else 0
                cols[i].add((u, c))
                fsig[j][C] = u
            return ('X', FF.transport(tuple(fsig), f), ('col', tuple(frozenset(c) for c in cols)))
        to_col_maps.append(to_col)
        check_iso('F(2X_s, Y_t) -> F x Col_{(2,1)}', Subst(FF, [mXs, Yt]), Cart(FF, Colourings([m, n], [s_, t])),
                  to_col, M)
    # Col_{(2,1)} -> E(X_s) . E(X_s) . E(Y_t) by fibres
    E3 = Prod(Prod(EsetSort(2, 0, s_), EsetSort(2, 0, s_)), EsetSort(2, 1, t))

    def col_to_E(U, s):
        c0, c1 = s[1]
        A0 = frozenset(u for u, c in c0 if c == 0)
        A1 = frozenset(u for u, c in c0 if c == 1)
        B = U[1]
        V = (A0 | A1, frozenset())
        return ('P', V, ('P', (A0, frozenset()), ('E', (A0, frozenset())), ('E', (A1, frozenset()))),
                ('E', (frozenset(), B)))
    check_iso('Col_{(2,1)} -> E(X_s)^2 E(Y_t)', Colourings([m, n], [s_, t]), E3, col_to_E, M)

    print('§8 one-sort species of the total set: F = H(X+Y) iff F = F(X,0)(X+Y)')
    for name, FF, expect in [('C(X+Y)', Cy, True), ('Graphs(X+Y)', Gr, True), ('Phi', Ph, False),
                             ('X.Y', Prod(Sing(2, 0), Sing(2, 1)), False)]:
        counts = {sz: len(FF.structs(canon(sz))) for sz in boxes(2, M)}
        by_total = {}
        for sz, c in counts.items():
            by_total.setdefault(sum(sz), set()).add(c)
        symmetric = all(len(v) == 1 for v in by_total.values())
        ok(symmetric == expect, f'H(X+Y) count test {name}')
        print(f'       {name}: counts depend only on n+k: {symmetric}')

    print('§9 series: fixed-point inventories of x and box (Ex. 3.20 c for the new operations)')
    for F, G in [(Gr, Ph), (Cy, Li)]:
        for sz in boxes(2, M3):
            U = canon(sz)
            for sig in automorphisms(U):
                fx = [x for x in Cart(F, G).structs(U) if Cart(F, G).transport(sig, x) == x]
                a1 = {}
                for x in fx:
                    a1 = padd(a1, Cart(F, G).weight(x))
                f1 = {}
                for x in F.structs(U):
                    if F.transport(sig, x) == x:
                        f1 = padd(f1, F.weight(x))
                g1 = {}
                for x in G.structs(U):
                    if G.transport(sig, x) == x:
                        g1 = padd(g1, G.weight(x))
                ok(pkey(a1) == pkey(pmul(f1, g1)), 'Fix(FxG) = Fix F . Fix G')
    # box: the weighted fixed-point inventory of F box G at sigma depends only on the cycle types
    # of G_j[sigma]; recompute it on canonical sets with permutations of those cycle types.
    from collections import Counter

    def cycle_type(perm):
        seen, ct = set(), []
        for x in perm:
            if x in seen:
                continue
            L, y = 0, x
            while y not in seen:
                seen.add(y)
                y = perm[y]
                L += 1
            ct.append(L)
        return tuple(sorted(ct))

    def canon_perm(ct, tag):
        elems, perm, c = [], {}, 0
        for L in ct:
            cyc = [(tag, c + j) for j in range(L)]
            for j in range(L):
                perm[cyc[j]] = cyc[(j + 1) % L]
            elems += cyc
            c += L
        return frozenset(elems), perm

    BOX = FComp(Fw2, [Gu1, Unweight(Ph)])
    for sz in boxes(2, M3):
        U = canon(sz)
        for sig in automorphisms(U):
            direct = {}
            for x in BOX.structs(U):
                if BOX.transport(sig, x) == x:
                    direct = padd(direct, BOX.weight(x))
            perms = []
            for G in (Gu1, Unweight(Ph)):
                SG = G.structs(U)
                perms.append({g: G.transport(sig, g) for g in SG})
            V0, p0 = canon_perm(cycle_type(perms[0]), 0)
            V1, p1 = canon_perm(cycle_type(perms[1]), 1)
            pred = {}
            for x in Fw2.structs((V0, V1)):
                if Fw2.transport((p0, p1), x) == x:
                    pred = padd(pred, Fw2.weight(x))
            ok(pkey(direct) == pkey(pred), 'Fix(F box G)[sigma] from cycle types of G[sigma]')

    print('§10 negative controls')
    # a bijection on each Phi.Phi[U] that is not natural: transport by the fixed swap x0 <-> x1
    def bad(U, s):
        sw = tuple({u: ({'x0': 'x1', 'x1': 'x0'}.get(u, u) if {'x0', 'x1'} <= Ui else u) for u in Ui}
                   for Ui in U)
        return Prod(Gr, Gr).transport(sw, s)
    check_iso('non-natural: G.G -> G.G by a fixed label swap', Prod(Gr, Gr), Prod(Gr, Gr), bad, M,
              expect=False)
    check_iso('not weight-preserving: identity C_t -> C_t with weights forgotten', Cy, Unweight(Cy),
              lambda U, s: s, M, expect=False)
    to_col_ph = to_col_maps[0]
    check_iso('outer weight raised: F(2X_s,Y_t) -> F x Col with s replaced by s^2', Subst(Ph, [mXs, Yt]),
              Cart(Ph, Colourings([m, n], [pmul(s_, s_), t])), to_col_ph, M, expect=False)

    print(f'\n{CHECKS} checks, {len(FAILS)} failures')
    for f in FAILS[:20]:
        print('FAIL', f)
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
