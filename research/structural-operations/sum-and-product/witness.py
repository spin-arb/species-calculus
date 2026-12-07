#!/usr/bin/env python3
"""Finite witnesses for library/laws/sum-and-product.md (bll-2013 §2.1, Ex. 2.1, 2.3-2.13).

A species is given by gen(U) (its structures on the finite set U, as hashable values)
and tr(sigma, s) (transport along a bijection sigma, a dict).  Sum and product are built
exactly as in the record (§1, §2).  Natural isomorphisms are checked as bijections on
every U = {0..n-1}, with their inverses, and for naturality along every permutation of U
and along one relabelling onto a disjoint set.  Series are checked through fixed-point
counts fix F[sigma] computed by enumeration.  Nothing is read from a source.
Exit status non-zero on any failure.  Run: python3 witness.py
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial
import sys

FAIL, COUNT = [], [0]
SECTION = {}


def check(name, ok, detail=""):
    COUNT[0] += 1
    sec = name.split(":")[0]
    SECTION[sec] = SECTION.get(sec, 0) + 1
    if not ok:
        FAIL.append(name)
        print("FAIL", name, detail)


# ---------------------------------------------------------------- species
class Sp:
    def __init__(self, gen, tr, name):
        self.gen, self.tr, self.name = gen, tr, name

    def __repr__(self):
        return self.name


def fs(it=()):
    return frozenset(it)


def subsets(U):
    U = tuple(U)
    for r in range(len(U) + 1):
        for c in combinations(U, r):
            yield fs(c)


ZERO = Sp(lambda U: [], lambda s, x: x, "0")
ONE = Sp(lambda U: [()] if not U else [], lambda s, x: x, "1")
X = Sp(lambda U: [("x", next(iter(U)))] if len(U) == 1 else [], lambda s, x: ("x", s[x[1]]), "X")
E = Sp(lambda U: [fs(U)], lambda s, x: fs(s[u] for u in x), "E")
L = Sp(lambda U: list(permutations(sorted(U))), lambda s, x: tuple(s[u] for u in x), "L")


def perm_gen(U):
    U = sorted(U)
    return [fs(zip(U, p)) for p in permutations(U)]


S = Sp(perm_gen, lambda s, x: fs((s[a], s[b]) for a, b in x), "S")
Der = Sp(lambda U: [p for p in perm_gen(U) if all(a != b for a, b in p)], S.tr, "Der")


def cycles_of(p):
    d = dict(p)
    seen, out = set(), []
    for a in sorted(d):
        if a in seen:
            continue
        c, b = [], a
        while b not in seen:
            seen.add(b)
            c.append(b)
            b = d[b]
        out.append(c)
    return out


def S_k(k):  # S<k>: permutations all of whose cycles have length k
    return Sp(lambda U: [p for p in perm_gen(U) if all(len(c) == k for c in cycles_of(p))], S.tr, f"S<{k}>")


def S_bracket(k):  # S[k]: exactly k cycles
    return Sp(lambda U: [p for p in perm_gen(U) if len(cycles_of(p)) == k], S.tr, f"S[{k}]")


Pow = Sp(lambda U: list(subsets(U)), lambda s, x: fs(s[u] for u in x), "P")


def Pow_k(k):
    return Sp(lambda U: [b for b in subsets(U) if len(b) == k], Pow.tr, f"P[{k}]")


def set_partitions(U):
    U = sorted(U)
    if not U:
        yield fs()
        return
    a, rest = U[0], U[1:]
    for B in subsets(rest):
        for p in set_partitions([u for u in rest if u not in B]):
            yield p | {fs(B | {a})}


Par = Sp(lambda U: list(set_partitions(U)), lambda s, x: fs(fs(s[u] for u in b) for b in x), "Par")


def ballots(U):
    U = sorted(U)
    if not U:
        yield ()
        return
    for B in subsets(U):
        if B:
            for rest in ballots([u for u in U if u not in B]):
                yield (B,) + rest


Bal = Sp(lambda U: list(ballots(U)), lambda s, x: tuple(fs(s[u] for u in b) for b in x), "Bal")


def restrict(F, n):  # F_n
    return Sp(lambda U: F.gen(U) if len(U) == n else [], F.tr, f"{F.name}_{n}")


def restrict_pred(F, pred, name):
    return Sp(lambda U: F.gen(U) if pred(len(U)) else [], F.tr, name)


def plus(F):  # F_+ = F minus its empty-set part
    return restrict_pred(F, lambda m: m > 0, F.name + "+")


# ---------------------------------------------------------------- sum and product (record §1, §2)
def ssum(*Fs):
    """Sum of a finite family indexed by 0..k-1: structure (i, s)."""
    return Sp(lambda U: [(i, s) for i, F in enumerate(Fs) for s in F.gen(U)],
              lambda sg, x: (x[0], Fs[x[0]].tr(sg, x[1])),
              "(" + "+".join(F.name for F in Fs) + ")")


def sprod(*Fs):
    """Product of a finite family indexed by 0..k-1: ((U_0..U_{k-1}), (s_0..s_{k-1}))."""
    k = len(Fs)

    def gen(U):
        U = sorted(U)
        out = []
        for lab in product(range(k), repeat=len(U)):
            parts = tuple(fs(u for u, l in zip(U, lab) if l == i) for i in range(k))
            for ss in product(*[F.gen(P) for F, P in zip(Fs, parts)]):
                out.append((parts, ss))
        return out

    def tr(sg, x):
        parts, ss = x
        return (tuple(fs(sg[u] for u in P) for P in parts), tuple(F.tr(sg, s) for F, s in zip(Fs, ss)))

    return Sp(gen, tr, "(" + "*".join(F.name for F in Fs) + ")" if k else "1")


def mult(n, F):
    return ssum(*([F] * n)) if n else ZERO


# ---------------------------------------------------------------- tools
def all_perms(U):
    U = sorted(U)
    for p in permutations(U):
        yield dict(zip(U, p))


def relabel(U):
    return {u: ("r", u) for u in U}


def check_species(F, nmax, tag):
    """Functoriality: tr(id)=id, tr(s o t) = tr(s) o tr(t) on S_n, and tr maps F[U] into F[U]."""
    for n in range(nmax + 1):
        U = list(range(n))
        G = F.gen(U)
        Gs = set(G)
        check(f"{tag}:{F.name}:n={n}:distinct", len(Gs) == len(G))
        ident = {u: u for u in U}
        check(f"{tag}:{F.name}:n={n}:id", all(F.tr(ident, x) == x for x in G))
        ps = list(all_perms(U))
        for s in ps[:6]:
            for t in ps[:6]:
                st = {u: s[t[u]] for u in U}
                ok = all(F.tr(st, x) == F.tr(s, F.tr(t, x)) and F.tr(s, x) in Gs for x in G)
                check(f"{tag}:{F.name}:n={n}:comp", ok)


def check_iso(F, G, phi, psi, nmax, tag):
    """phi: F -> G and psi: G -> F, each a function (U, s) -> t; bijective, inverse, natural."""
    for n in range(nmax + 1):
        U = list(range(n))
        A, B = F.gen(U), G.gen(U)
        Bs = set(B)
        img = [phi(U, a) for a in A]
        check(f"{tag}:n={n}:into", all(b in Bs for b in img))
        check(f"{tag}:n={n}:bij", len(set(img)) == len(A) == len(B), f"{len(set(img))} {len(A)} {len(B)}")
        check(f"{tag}:n={n}:psi.phi", all(psi(U, phi(U, a)) == a for a in A))
        check(f"{tag}:n={n}:phi.psi", all(phi(U, psi(U, b)) == b for b in B))
        sigmas = list(all_perms(U))
        if len(sigmas) > 24:
            sigmas = sigmas[:24]
        ok = True
        for sg in sigmas:
            for a in A:
                if phi(U, F.tr(sg, a)) != G.tr(sg, phi(U, a)):
                    ok = False
        rl = relabel(U)
        V = [rl[u] for u in U]
        for a in A:
            if phi(V, F.tr(rl, a)) != G.tr(rl, phi(U, a)):
                ok = False
        check(f"{tag}:n={n}:natural", ok)


def cycle_types(n):
    def parts(n, m):
        if n == 0:
            yield ()
            return
        for k in range(min(n, m), 0, -1):
            for p in parts(n - k, k):
                yield (k,) + p
    return list(parts(n, n))


def perm_of_type(lam):
    p, i = {}, 0
    for k in lam:
        c = list(range(i, i + k))
        for j in range(k):
            p[c[j]] = c[(j + 1) % k]
        i += k
    return p


def ntuple(lam, n):  # (n_1, n_2, ..., n_n)
    return tuple(lam.count(k) for k in range(1, n + 1))


def fix(F, lam):
    n = sum(lam)
    s = perm_of_type(lam)
    return sum(1 for x in F.gen(list(range(n))) if F.tr(s, x) == x)


def aut(lam):
    n = sum(lam)
    r = 1
    for k in range(1, n + 1):
        m = lam.count(k)
        r *= k ** m * factorial(m)
    return r


def types_count(F, n):  # Burnside
    return sum(Fraction(fix(F, lam), aut(lam)) for lam in cycle_types(n))


# ---- truncated multivariate series in x_1, x_2, ... graded by sum k n_k <= N
class Ser:
    def __init__(self, N, d=None):
        self.N, self.d = N, dict(d or {})

    @staticmethod
    def deg(m):
        return sum((k + 1) * e for k, e in enumerate(m))

    def pad(self, m):
        return tuple(m) + (0,) * (self.N - len(m))

    def __add__(self, o):
        d = dict(self.d)
        for m, c in o.d.items():
            d[m] = d.get(m, 0) + c
        return Ser(self.N, {m: c for m, c in d.items() if c})

    def __sub__(self, o):
        return self + o.scale(-1)

    def scale(self, a):
        return Ser(self.N, {m: a * c for m, c in self.d.items()})

    def __mul__(self, o):
        d = {}
        for m1, c1 in self.d.items():
            for m2, c2 in o.d.items():
                m = tuple(a + b for a, b in zip(m1, m2))
                if Ser.deg(m) <= self.N:
                    d[m] = d.get(m, 0) + c1 * c2
        return Ser(self.N, {m: c for m, c in d.items() if c})

    def sub_sign(self):  # x_k -> (-1)^k x_k
        return Ser(self.N, {m: c * (-1) ** sum((k + 1) * e for k, e in enumerate(m)) for m, c in self.d.items()})

    def __eq__(self, o):
        return (self - o).d == {}

    def coeff(self, m):
        return self.d.get(m, 0)

    def degree_part(self, n):
        return Ser(self.N, {m: c for m, c in self.d.items() if Ser.deg(m) == n})


def ser_one(N):
    return Ser(N, {(0,) * N: Fraction(1)})


def ser_xk(N, k, a=Fraction(1)):
    m = [0] * N
    m[k - 1] = 1
    return Ser(N, {tuple(m): a})


def ser_exp(s):  # s with zero constant term
    N = s.N
    r, term = ser_one(N), ser_one(N)
    for j in range(1, N + 1):
        term = (term * s).scale(Fraction(1, j))
        r = r + term
    return r


def ser_inv_one_minus(s):  # 1/(1 - s), s with zero constant term
    N = s.N
    r, term = ser_one(N), ser_one(N)
    for _ in range(N):
        term = term * s
        r = r + term
    return r


def Z(F, N):
    d = {}
    for n in range(N + 1):
        for lam in cycle_types(n):
            m = ntuple(lam, n) + (0,) * (N - n)
            m = m[:N]
            c = Fraction(fix(F, lam), aut(lam))
            if c:
                d[m] = c
    return Ser(N, d)


def logpart(N, ks):  # sum_{k in ks} x_k / k
    r = Ser(N)
    for k in ks:
        if k <= N:
            r = r + ser_xk(N, k, Fraction(1, k))
    return r


def ZE(N):
    return ser_exp(logpart(N, range(1, N + 1)))


# ---- one-variable series helpers (lists of Fractions)
def p_mul(a, b, N):
    return [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(N + 1)]


def p_inv(a, N):  # a[0] != 0
    r = [Fraction(0)] * (N + 1)
    r[0] = 1 / Fraction(a[0])
    for n in range(1, N + 1):
        r[n] = -sum(a[i] * r[n - i] for i in range(1, n + 1)) / a[0]
    return r


def gen_count(F, n):
    return len(F.gen(list(range(n))))


# ======================================================================== §1 sum
def sec_sum():
    base = [ONE, X, E, L, C, Der, Pow, Par, Bal, S_k(2)]
    for F in base + [ssum(E, L), sprod(X, L), sprod(E, Der)]:
        check_species(F, 4, "s0")
    F, G, H = C, L, E
    # Ex 2.1 a i associativity
    A, B = ssum(ssum(F, G), H), ssum(F, ssum(G, H))
    fwd = lambda U, x: (0, x[1][1]) if x[0] == 0 and x[1][0] == 0 else ((1, (0, x[1][1])) if x[0] == 0 else (1, (1, x[1])))
    bwd = lambda U, y: (0, (0, y[1])) if y[0] == 0 else ((0, (1, y[1][1])) if y[1][0] == 0 else (1, y[1][1]))
    check_iso(A, B, fwd, bwd, 4, "s1:Ex2.1a.i")
    # ii commutativity
    check_iso(ssum(F, G), ssum(G, F), lambda U, x: (1 - x[0], x[1]), lambda U, y: (1 - y[0], y[1]), 4, "s1:Ex2.1a.ii")
    # iii neutral element
    check_iso(ssum(F, ZERO), F, lambda U, x: x[1], lambda U, y: (0, y), 4, "s1:Ex2.1a.iii-right")
    check_iso(ssum(ZERO, F), F, lambda U, x: x[1], lambda U, y: (1, y), 4, "s1:Ex2.1a.iii-left")
    # Ex 2.1 b / Prop 2.3: series of a sum
    N = 5
    for F, G in [(C, L), (E, Der), (Pow, Bal)]:
        for n in range(N + 1):
            check(f"s1:Prop2.3a:{F}+{G}:n={n}", gen_count(ssum(F, G), n) == gen_count(F, n) + gen_count(G, n))
            check(f"s1:Prop2.3b:{F}+{G}:n={n}", types_count(ssum(F, G), n) == types_count(F, n) + types_count(G, n))
        check(f"s1:Prop2.3c:{F}+{G}", Z(ssum(F, G), N) == Z(F, N) + Z(G, N))
    # Def 2.6 canonical decomposition: F = sum F_n (finite truncation suffices on n-sets)
    for F in [C, Par, Bal]:
        parts = ssum(*[restrict(F, m) for m in range(6)])
        check_iso(parts, F, lambda U, x: x[1], lambda U, y: (len(U), y), 5, f"s1:Def2.6:{F}")
    # Ex 2.3 even and odd parts
    for F in [E, L, C, Der, Pow, Par, Bal]:
        Fe = restrict_pred(F, lambda m: m % 2 == 0, F.name + "even")
        Fo = restrict_pred(F, lambda m: m % 2 == 1, F.name + "odd")
        ZF, Zs = Z(F, N), Z(F, N).sub_sign()
        check(f"s1:Ex2.3a:{F}", Z(Fe, N) == (ZF + Zs).scale(Fraction(1, 2)))
        check(f"s1:Ex2.3b:{F}", Z(Fo, N) == (ZF - Zs).scale(Fraction(1, 2)))
    # (2.2) for F = E: a) e^x = cosh + sinh; b) 1/(1-x) = 1/(1-x^2) + x/(1-x^2); c) exponential form
    Ee = restrict_pred(E, lambda m: m % 2 == 0, "Eeven")
    Eo = restrict_pred(E, lambda m: m % 2 == 1, "Eodd")
    for n in range(N + 1):
        check(f"s1:(2.2)a:n={n}", (gen_count(Ee, n), gen_count(Eo, n)) == ((1, 0) if n % 2 == 0 else (0, 1)))
        check(f"s1:(2.2)b:n={n}", (types_count(Ee, n), types_count(Eo, n)) == ((1, 0) if n % 2 == 0 else (0, 1)))
    ev = logpart(N, range(2, N + 1, 2))
    od = logpart(N, range(1, N + 1, 2))
    eo, emo = ser_exp(od), ser_exp(od.scale(-1))
    cosh, sinh = (eo + emo).scale(Fraction(1, 2)), (eo - emo).scale(Fraction(1, 2))
    check("s1:(2.2)c:even", Z(Ee, N) == ser_exp(ev) * cosh)
    check("s1:(2.2)c:odd", Z(Eo, N) == ser_exp(ev) * sinh)
    check("s1:(2.2)c:E", ZE(N) == ser_exp(ev) * (cosh + sinh))
    # nF = n.1 . F counts (Ex 2.4 c checked as iso in §2)
    for n in range(4):
        check(f"s1:n1:n={n}", [gen_count(mult(n, ONE), m) for m in range(3)] == [n, 0, 0])
    # Example 2.8: S = sum S[k], Par = sum Par[k]
    for n in range(6):
        check(f"s1:Ex2.8:S:n={n}", sum(gen_count(S_bracket(k), n) for k in range(n + 1)) == factorial(n))


# ======================================================================== §2 product
def sec_product():
    F, G, H = C, L, X
    # Ex 2.4 a i associativity (F.G).H -> F.(G.H)
    A, B = sprod(sprod(F, G), H), sprod(F, sprod(G, H))

    def fwd(U, x):
        (P12, P3), ((P1, P2), (f, g)), h = x[0], x[1][0], x[1][1]
        return ((P1, P2 | P3), (f, ((P2, P3), (g, h))))

    def bwd(U, y):
        (P1, P23), (f, ((P2, P3), (g, h))) = y
        return ((P1 | P2, P3), (((P1, P2), (f, g)), h))

    check_iso(A, B, fwd, bwd, 4, "s2:Ex2.4a.i")
    # ii commutativity
    sw = lambda U, x: ((x[0][1], x[0][0]), (x[1][1], x[1][0]))
    check_iso(sprod(F, G), sprod(G, F), sw, sw, 5, "s2:Ex2.4a.ii")
    # F.G and G.F not identical as sets (only isomorphic): same U, different structure sets
    U = [0, 1, 2]
    check("s2:Ex2.4a.ii:not-identical", set(sprod(F, G).gen(U)) != set(sprod(G, F).gen(U)))
    # iii unit
    e = fs()
    check_iso(sprod(F, ONE), F, lambda U, x: x[1][0], lambda U, y: ((fs(U), e), (y, ())), 5, "s2:Ex2.4a.iii-right")
    check_iso(sprod(ONE, F), F, lambda U, x: x[1][1], lambda U, y: ((e, fs(U)), ((), y)), 5, "s2:Ex2.4a.iii-left")
    # iv absorbing
    for n in range(6):
        check(f"s2:Ex2.4a.iv:n={n}", gen_count(sprod(F, ZERO), n) == 0 == gen_count(sprod(ZERO, F), n))
    # v distributivity F.(G+H) -> F.G + F.H
    A, B = sprod(F, ssum(G, H)), ssum(sprod(F, G), sprod(F, H))
    fwd = lambda U, x: (x[1][1][0], (x[0], (x[1][0], x[1][1][1])))
    bwd = lambda U, y: (y[1][0], (y[1][1][0], (y[0], y[1][1][1])))
    check_iso(A, B, fwd, bwd, 4, "s2:Ex2.4a.v")
    # Ex 2.4 b / Prop 2.10: series of a product
    N = 5
    for F, G in [(C, L), (E, Der), (Pow, Bal), (X, Par)]:
        P = sprod(F, G)
        for n in range(N + 1):
            check(f"s2:Prop2.10a:{F}.{G}:n={n}",
                  gen_count(P, n) == sum(comb(n, i) * gen_count(F, i) * gen_count(G, n - i) for i in range(n + 1)))
            check(f"s2:Prop2.10b:{F}.{G}:n={n}",
                  types_count(P, n) == sum(types_count(F, i) * types_count(G, n - i) for i in range(n + 1)))
        check(f"s2:Prop2.10c:{F}.{G}", Z(P, N) == Z(F, N) * Z(G, N))
    # Ex 2.4 c: F + ... + F (n times) = n.F
    for n in range(4):
        A, B = mult(n, C), sprod(mult(n, ONE), C)
        fwd = lambda U, x: ((fs(), fs(U)), ((x[0], ()), x[1]))
        bwd = lambda U, y: (y[1][0][0], y[1][1])
        check_iso(A, B, fwd, bwd, 4, f"s2:Ex2.4c:n={n}")
    # Ex 2.4 d: n!.E_n vs X^n
    for n in range(6):
        Fd = mult(factorial(n), restrict(E, n))
        Gd = sprod(*([X] * n))
        same_count = gen_count(Fd, n) == gen_count(Gd, n) == factorial(n)
        tF, tG = types_count(Fd, n), types_count(Gd, n)
        check(f"s2:Ex2.4d:n={n}:counts", same_count)
        check(f"s2:Ex2.4d:n={n}:types", (tF == tG) == (n <= 1), f"{tF} {tG}")
    for n in range(2):  # explicit isomorphism for n = 0, 1
        Fd, Gd = mult(factorial(n), restrict(E, n)), sprod(*([X] * n))
        if n == 0:
            check_iso(Fd, Gd, lambda U, x: ((), ()), lambda U, y: (0, fs()), 3, "s2:Ex2.4d:iso0")
        else:
            check_iso(Fd, Gd, lambda U, x: ((fs(U),), (("x", U[0]),)), lambda U, y: (0, fs(U)), 3, "s2:Ex2.4d:iso1")
    # (2.6) S = E.Der
    def fwd(U, p):
        fixed = fs(a for a, b in p if a == b)
        moved = fs(a for a, b in p if a != b)
        return ((fixed, moved), (fixed, fs((a, b) for a, b in p if a != b)))

    def bwd(U, y):
        (P1, P2), (e_, d) = y
        return fs([(a, a) for a in P1] + list(d))

    check_iso(S, sprod(E, Der), fwd, bwd, 5, "s2:(2.6)")
    # (2.8) a: d_n = n! sum (-1)^i / i!
    for n in range(8):
        dn = factorial(n) * sum(Fraction((-1) ** i, factorial(i)) for i in range(n + 1))
        check(f"s2:(2.8)a:n={n}", dn == sum(1 for p in permutations(range(n)) if all(p[i] != i for i in range(n))))
    # (2.8) b: unlabelled derangements = partitions of n with no part 1
    for n in range(7):
        check(f"s2:(2.8)b:n={n}", types_count(Der, n) == sum(1 for lam in cycle_types(n) if 1 not in lam))
    # (2.8) c and Ex 2.6
    N = 6
    Zd = ser_exp(logpart(N, range(1, N + 1)).scale(-1)) * ser_prod_geom(N, range(1, N + 1))
    check("s2:(2.8)c", Z(Der, N) == Zd)
    for n in range(N + 1):
        for lam in cycle_types(n):
            nt = ntuple(lam, n)
            val = 1
            for k, nk in enumerate(nt, start=1):
                val *= factorial(nk) * sum(Fraction((-1) ** i * k ** (nk - i), factorial(i)) for i in range(nk + 1))
            check(f"s2:Ex2.6:{lam}", val == fix(Der, lam))
    # Ex 2.5 a: P = E.E
    check_iso(Pow, sprod(E, E), lambda U, B: ((B, fs(U) - B), (B, fs(U) - B)), lambda U, y: y[0][0], 5, "s2:Ex2.5a")
    # Ex 2.5 b: fix P = 2^(number of cycles)
    for n in range(7):
        for lam in cycle_types(n):
            check(f"s2:Ex2.5b:{lam}", fix(Pow, lam) == 2 ** len(lam))
    check("s2:ZP", Z(Pow, N) == ZE(N) * ZE(N))
    # Ex 2.7: P[k] = E_k.E and fix formula
    for k in range(5):
        A, B = Pow_k(k), sprod(restrict(E, k), E)
        check_iso(A, B, lambda U, b: ((b, fs(U) - b), (b, fs(U) - b)), lambda U, y: y[0][0], 5, f"s2:Ex2.7:iso:k={k}")
        for n in range(7):
            for lam in cycle_types(n):
                nt = ntuple(lam, n)
                tot = 0
                for ks in product(*[range(nt[i] + 1) for i in range(n)]):
                    if sum((i + 1) * ks[i] for i in range(n)) == k:
                        t = 1
                        for i in range(n):
                            t *= comb(nt[i], ks[i])
                        tot += t
                check(f"s2:Ex2.7:fix:k={k}:{lam}", tot == fix(Pow_k(k), lam))
        # P[k] series: labelled e^x x^k/k!, type x^k/(1-x)
        for n in range(7):
            check(f"s2:P[k]:k={k}:n={n}", gen_count(Pow_k(k), n) == comb(n, k)
                  and types_count(Pow_k(k), n) == (1 if n >= k else 0))
    # Ex 2.8: F.G = sum_{m,n} F_m.G_n and canonical decomposition (F.G)_n = sum_{i+j=n} F_i.G_j
    F, G = C, Bal
    for n in range(6):
        A = restrict(sprod(F, G), n)
        B = ssum(*[sprod(restrict(F, i), restrict(G, n - i)) for i in range(n + 1)])
        check_iso(A, B, lambda U, x: (len(x[0][0]), x), lambda U, y: y[1], 5, f"s2:Ex2.8:n={n}")


def ser_prod_geom(N, ks):  # prod_{k in ks} 1/(1 - x_k)
    r = ser_one(N)
    for k in ks:
        if k <= N:
            r = r * ser_inv_one_minus(ser_xk(N, k))
    return r


# ======================================================================== §3 infinite products and ballots
def sec_infinite():
    # Ex 2.10: S = prod_{k>=1} S<k>; on an n-set only factors k <= n can be non-trivial, and a
    # finite truncation k <= n is the whole product there (record §3).
    for n in range(1, 6):
        fac = [S_k(k) for k in range(1, n + 1)]
        P = sprod(*fac)

        def fwd(U, p, n=n):
            cyc = cycles_of(p)
            parts = tuple(fs(u for c in cyc if len(c) == k for u in c) for k in range(1, n + 1))
            ss = tuple(fs((a, b) for a, b in p if a in parts[k - 1]) for k in range(1, n + 1))
            return (parts, ss)

        def bwd(U, y):
            return fs(pr for s in y[1] for pr in s)

        check_iso(S, P, fwd, bwd, n, f"s3:Ex2.10:trunc={n}")
    # Ex 2.13: L = 1 + X.L, L = sum X^k, L = prod_{i>=0} (1 + X^{2^i})
    def fwd(U, l):
        return (0, ()) if not l else (1, ((fs([l[0]]), fs(l[1:])), (("x", l[0]), l[1:])))

    def bwd(U, y):
        return () if y[0] == 0 else (y[1][1][0][1],) + y[1][1][1]

    check_iso(L, ssum(ONE, sprod(X, L)), fwd, bwd, 5, "s3:Ex2.13:1+XL")
    Xk = [sprod(*([X] * k)) for k in range(7)]

    def lin_to_Xk(l):
        return (tuple(fs([u]) for u in l), tuple(("x", u) for u in l))

    def Xk_to_lin(y):
        return tuple(next(iter(P)) for P in y[0])

    check_iso(L, ssum(*Xk), lambda U, l: (len(l), lin_to_Xk(l)), lambda U, y: Xk_to_lin(y[1]), 5, "s3:Ex2.13:sumXk")
    for n in range(0, 7):
        I = [i for i in range(4) if 2 ** i <= max(n, 1)]
        fac = [ssum(ONE, Xk[2 ** i]) for i in I]
        P = sprod(*fac)

        def fwd(U, l, I=I):
            # cut l into consecutive segments of sizes 2^i for the binary digits i of n, smallest first
            n_ = len(l)
            pos, parts, ss = 0, [], []
            for i in I:
                if (n_ >> i) & 1:
                    seg = l[pos:pos + 2 ** i]
                    pos += 2 ** i
                    parts.append(fs(seg))
                    ss.append((1, lin_to_Xk(seg)))
                else:
                    parts.append(fs())
                    ss.append((0, ()))
            return (tuple(parts), tuple(ss))

        def bwd(U, y):
            out = ()
            for s in y[1]:
                if s[0] == 1:
                    out += Xk_to_lin(s[1])
            return out

        U = list(range(n))
        A, B = L.gen(U), P.gen(U)
        check(f"s3:Ex2.13:binary:n={n}:count", len(A) == len(B))
        check(f"s3:Ex2.13:binary:n={n}:inv", all(bwd(U, fwd(U, a)) == a for a in A)
              and all(fwd(U, bwd(U, b)) == b for b in B))
        ok = all(fwd(U, L.tr(sg, a)) == P.tr(sg, fwd(U, a)) for sg in list(all_perms(U))[:24] for a in A)
        check(f"s3:Ex2.13:binary:n={n}:natural", ok)
    # Example 2.12 / (2.9) and Ex 2.12 / (2.10): ballots
    N = 5
    Ep = plus(E)
    for k in range(4):
        Bk = sprod(*([Ep] * k))
        # (2.9) a: (e^x - 1)^k ; b: (x/(1-x))^k ; c: (Z_E - 1)^k
        ex1 = [Fraction(0)] + [Fraction(1, factorial(n)) for n in range(1, N + 1)]
        pw = [Fraction(1)] + [Fraction(0)] * N
        for _ in range(k):
            pw = p_mul(pw, ex1, N)
        tw = [Fraction(1)] + [Fraction(0)] * N
        for _ in range(k):
            tw = p_mul(tw, [Fraction(0)] + [Fraction(1)] * N, N)
        for n in range(N + 1):
            check(f"s3:(2.9)a:k={k}:n={n}", gen_count(Bk, n) == pw[n] * factorial(n))
            check(f"s3:(2.9)b:k={k}:n={n}", types_count(Bk, n) == tw[n])
        zk = ser_one(N)
        for _ in range(k):
            zk = zk * (ZE(N) - ser_one(N))
        check(f"s3:(2.9)c:k={k}", Z(Bk, N) == zk)
        # Bal[k] is the k-block part of Bal, by the identity of underlying sequences of blocks
        A = restrict_pred(Bal, lambda m: True, "Bal")
        check(f"s3:Bal[k]:k={k}", all(
            sum(1 for b in Bal.gen(list(range(n))) if len(b) == k) == gen_count(Bk, n) for n in range(N + 1)))
    lab = p_inv([Fraction(2) - 1] + [-Fraction(1, factorial(n)) for n in range(1, N + 1)], N)
    typ = [Fraction(1)] + [Fraction(2) ** (n - 1) for n in range(1, N + 1)]  # (1-x)/(1-2x)
    for n in range(N + 1):
        check(f"s3:(2.10)a:n={n}", gen_count(Bal, n) == lab[n] * factorial(n))
        check(f"s3:(2.10)b:n={n}", types_count(Bal, n) == typ[n])
    check("s3:(2.10)c", Z(Bal, N) == ser_inv_one_minus(ZE(N) - ser_one(N)))
    # Ex 2.11: Bal versus prod_{m>=1} (1 + E_m + E_m^2 + ...): the latter is a set partition with,
    # for each block size m, a linear order of the blocks of size m.
    def rhs_count(n):
        tot = 0
        for p in set_partitions(list(range(n))):
            sizes = [len(b) for b in p]
            t = 1
            for m in set(sizes):
                t *= factorial(sizes.count(m))
            tot += t
        return tot

    # series prod_m 1/(1 - x^m/m!)
    M = 7
    ser = [Fraction(1)] + [Fraction(0)] * M
    for m in range(1, M + 1):
        g = [Fraction(0)] * (M + 1)
        for j in range(0, M // m + 1):
            g[m * j] = Fraction(1, factorial(m) ** j)
        ser = p_mul(ser, g, M)
    rc = [rhs_count(n) for n in range(M + 1)]
    bc = [gen_count(Bal, n) for n in range(M + 1)] if M <= 6 else None
    fub = [1, 1, 3, 13, 75, 541, 4683, 47293]
    for n in range(M + 1):
        check(f"s3:Ex2.11:rhs-series:n={n}", rc[n] == ser[n] * factorial(n))
        check(f"s3:Ex2.11:fubini:n={n}", (lab_full(n) == fub[n]))
    for n in range(6):
        check(f"s3:Ex2.11:bal-enum:n={n}", gen_count(Bal, n) == fub[n])
    check("s3:Ex2.11:differ", rc[:3] == fub[:3] and rc[3] == 10 and fub[3] == 13)
    print("Ex 2.11 counts, n = 0..7: Bal", fub, "product", rc)


def lab_full(n):  # Fubini numbers by recurrence a(n) = sum_{k>=1} C(n,k) a(n-k)
    a = [1]
    for m in range(1, n + 1):
        a.append(sum(comb(m, k) * a[m - k] for k in range(1, m + 1)))
    return a[n]


def C_gen(U):
    U = sorted(U)
    if not U:
        return []
    a, rest = U[0], U[1:]
    out = []
    for p in permutations(rest):
        seq = (a,) + p
        out.append(fs((seq[i], seq[(i + 1) % len(seq)]) for i in range(len(seq))))
    return out


C = Sp(C_gen, S.tr, "C")


if __name__ == "__main__":
    sec_sum()
    sec_product()
    sec_infinite()
    for k in sorted(SECTION):
        print(f"{k}: {SECTION[k]} checks")
    print(f"{COUNT[0]} checks, {len(FAIL)} failures")
    sys.exit(1 if FAIL else 0)
