#!/usr/bin/env python3
"""Finite witness for library/laws/ordered-label-calculus.md.

An ordered label set is a tuple of distinct labels; its order is tuple position.
Labels are ints (ordinary labels) or negative ints (the added points of
derivatives, one fresh negative int per derivative node). Structures are nested
tuples whose tags are strings, so transport along a map of labels is a
recursive relabelling of ints. Every construction is computed by its rule on
arbitrary ordered sets, so transport along the unique increasing bijection
between two different ordered sets is a non-vacuous naturality test.
Checks are finite; they do not prove the general statements.
"""
import itertools
import random
from fractions import Fraction
from math import comb, factorial

random.seed(20261208)
CHECKS = 0
FAILS = []


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(msg)


def relabel(s, f):
    if isinstance(s, bool):
        return s
    if isinstance(s, int):
        return f.get(s, s)
    if isinstance(s, tuple):
        return tuple(relabel(t, f) for t in s)
    return s


# ---------------------------------------------------------------- species
class Sp:
    def __init__(self, fn, name):
        self.fn, self.name, self.memo = fn, name, {}

    def __call__(self, U):
        U = tuple(U)
        if U not in self.memo:
            self.memo[U] = self.fn(U)
        return self.memo[U]

    def count(self, n):
        return len(self(tuple(range(n))))


_star = [0]


def fresh():
    _star[0] -= 1
    return _star[0]


ZERO = Sp(lambda U: [], "0")
ONE = Sp(lambda U: [("1",)] if not U else [], "1")
X = Sp(lambda U: [("x", U[0])] if len(U) == 1 else [], "X")
E = Sp(lambda U: [("E", tuple(sorted(U)))], "E")  # a set: order of U ignored
EPLUS = Sp(lambda U: [("E", tuple(sorted(U)))] if U else [], "E+")


def En(k):
    return Sp(lambda U: [("E", tuple(sorted(U)))] if len(U) == k else [], f"E{k}")


def Xn(k):  # X^k: linear orders on k-sets (ignores the order of U)
    return Sp(lambda U: [("Lk", p) for p in itertools.permutations(U)] if len(U) == k else [], f"X^{k}")


L = Sp(lambda U: [("L", p) for p in itertools.permutations(U)], "L")


def cycles(U):
    if not U:
        return []
    m = min(U)
    rest = [u for u in U if u != m]
    return [("C", (m,) + p) for p in itertools.permutations(rest)]  # canonical: start at min


C = Sp(cycles, "C")


def C3():
    return Sp(lambda U: cycles(U) if len(U) == 3 else [], "C3")


def Sum(F, G):
    return Sp(lambda U: [("l", s) for s in F(U)] + [("r", t) for t in G(U)], f"({F.name}+{G.name})")


def scal(k, F):
    out = ZERO
    for _ in range(k):
        out = Sum(out, F)
    return out


def subsets(U):
    n = len(U)
    for mask in range(1 << n):
        A = tuple(U[i] for i in range(n) if mask >> i & 1)
        B = tuple(U[i] for i in range(n) if not mask >> i & 1)
        yield A, B


def Prod(F, G):
    return Sp(lambda U: [("p", A, B, s, t) for A, B in subsets(U) for s in F(A) for t in G(B)],
              f"({F.name}.{G.name})")


def Ord(F, G):  # ordinal product: initial segment carries F, final segment G
    return Sp(lambda U: [("o", U[:k], U[k:], s, t) for k in range(len(U) + 1)
                         for s in F(U[:k]) for t in G(U[k:])], f"({F.name}(.){G.name})")


def Der(F):  # new least element
    z = fresh()
    sp = Sp(lambda U: [("d", z, s) for s in F((z,) + U)], f"{F.name}'")
    sp.star = z
    return sp


def DerMax(F):  # new greatest element
    z = fresh()
    sp = Sp(lambda U: [("D", z, s) for s in F(U + (z,))], f"{F.name}'max")
    sp.star = z
    return sp


def Int(F):  # (int F)[U] = F[U minus its least element], empty on the empty set
    return Sp(lambda U: [("i", U[0], s) for s in F(U[1:])] if U else [], f"int{F.name}")


def Plus(F):
    return Sp(lambda U: F(U) if U else [], f"{F.name}+")


def set_partitions(U):
    if not U:
        yield []
        return
    first, rest = U[0], U[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [(first,) + p[i]] + p[i + 1:]
        yield [(first,)] + p


def Comp(F, G):  # F o_min G, G[empty] must be empty; blocks ordered by minima (position)
    def fn(U):
        out = []
        pos = {u: i for i, u in enumerate(U)}
        for p in set_partitions(U):
            p = sorted(p, key=lambda b: pos[b[0]])  # each block keeps U-order; b[0] its least
            gs = [G(b) for b in p]
            for fs in F(tuple(p)):
                for choice in itertools.product(*gs):
                    out.append(("c", tuple(p), fs, choice))
        return out
    return Sp(fn, f"{F.name}o{G.name}")


class Lazy(Sp):
    """Solution of Y' = H(Y), Y(0) = 0, as Y = int H(Y), built by recursion on |U|."""
    def __init__(self, Hof, name):
        super().__init__(None, name)
        self.inner = Int(Hof(self))

    def __call__(self, U):
        U = tuple(U)
        if U not in self.memo:
            self.memo[U] = self.inner(U)
        return self.memo[U]


def random_ordered(n):
    return tuple(sorted(random.sample(range(1, 60), n)))


def incr(U, V):
    return dict(zip(U, V))


def naturality_of_species(F, nmax, trials=3):
    """Closure: transporting F[U] along the increasing bijection gives F[V]."""
    for n in range(nmax + 1):
        for _ in range(trials):
            U, V = random_ordered(n), random_ordered(n)
            f = incr(U, V)
            check(sorted(map(repr, (relabel(s, f) for s in F(U)))) == sorted(map(repr, F(V))),
                  f"transport closure {F.name} n={n}")


def iso_check(F, G, phi, psi, nmax, name, trials=3):
    """phi: F[U] -> G[U], psi inverse; bijective, inverse, natural on random ordered sets."""
    for n in range(nmax + 1):
        for _ in range(trials):
            U, V = random_ordered(n), random_ordered(n)
            f = incr(U, V)
            FU, GU = F(U), G(U)
            img = [phi(s, U) for s in FU]
            check(len(FU) == len(GU), f"{name}: sizes n={n}")
            check(sorted(map(repr, img)) == sorted(map(repr, GU)), f"{name}: onto n={n}")
            check(all(psi(phi(s, U), U) == s for s in FU), f"{name}: inverse n={n}")
            check(all(relabel(phi(s, U), f) == phi(relabel(s, f), V) for s in FU),
                  f"{name}: naturality n={n}")


def counts(F, nmax):
    return [F.count(n) for n in range(nmax + 1)]


N = 6
print("witness: ordered-label-calculus")

# ---------------------------------------------------------------- §1 Lemma 0
# Every functor on L is determined by its values on [n]; two L-species with equal
# counts are isomorphic. Here: a non-vacuous instance, C and recursive trees.
REC = Lazy(lambda Y: Comp(E, Y), "Rec")  # Y' = E(Y)
check(counts(C, N)[1:] == counts(REC, N)[1:], "Lemma 0 instance C vs recursive trees counts")
for F in [C, L, E, Ord(X, L), Int(C), REC, Comp(L, EPLUS)]:
    naturality_of_species(F, 5)
print(f"§1 transport closure on random ordered sets: checks so far {CHECKS}")

# ---------------------------------------------------------------- §2 ordinal product
base = [ONE, X, E, EPLUS, L, C, Prod(X, E), En(2)]
for F in base[:5]:
    for G in base[:5]:
        cf, cg, co = counts(F, N), counts(G, N), counts(Ord(F, G), N)
        check(co == [sum(cf[k] * cg[n - k] for k in range(n + 1)) for n in range(N + 1)],
              f"ordinal count convolution {F.name},{G.name}")
        check(co == counts(Ord(G, F), N), f"ordinal counts symmetric {F.name},{G.name}")
for F, G, H in [(X, L, E), (EPLUS, C, X), (L, L, EPLUS)]:
    A, B = Ord(Ord(F, G), H), Ord(F, Ord(G, H))
    phi = lambda s, U: ("o", s[1][:len(s[3][1])], s[1][len(s[3][1]):] + s[2], s[3][3],
                        ("o", s[3][2], s[2], s[3][4], s[4]))
    psi = lambda s, U: ("o", s[1] + s[4][1], s[4][2], ("o", s[1], s[4][1], s[3], s[4][3]), s[4][4])
    iso_check(A, B, phi, psi, 5, f"assoc {F.name},{G.name},{H.name}")
for F in [X, L, C]:
    iso_check(Ord(ONE, F), F, lambda s, U: s[4], lambda t, U: ("o", (), U, ("1",), t), 5, f"left unit {F.name}")
    iso_check(Ord(F, ONE), F, lambda s, U: s[3], lambda t, U: ("o", U, (), t, ("1",)), 5, f"right unit {F.name}")
    check(counts(Ord(F, ZERO), N) == [0] * (N + 1), f"zero absorbs {F.name}")
# distributivity F(.)(G+H) = F(.)G + F(.)H
for F, G, H in [(X, L, E), (C, EPLUS, X)]:
    A, B = Ord(F, Sum(G, H)), Sum(Ord(F, G), Ord(F, H))
    phi = lambda s, U: (s[4][0], ("o", s[1], s[2], s[3], s[4][1]))
    psi = lambda t, U: ("o", t[1][1], t[1][2], t[1][3], (t[0], t[1][4]))
    iso_check(A, B, phi, psi, 5, f"left distributivity {F.name}")
# ordinal product injects into product (an initial-segment split is a split)
for F, G in [(X, L), (L, C), (EPLUS, EPLUS)]:
    for n in range(N + 1):
        U = tuple(range(n))
        img = {repr(("p", s[1], s[2], s[3], s[4])) for s in Ord(F, G)(U)}
        check(img <= {repr(t) for t in Prod(F, G)(U)}, f"ordinal subset of product {F.name},{G.name} n={n}")
# ordinal powers of X and sequences
XO = ONE
for k in range(1, 5):
    XO = Ord(X, XO)
    check(counts(XO, N) == [1 if n == k else 0 for n in range(N + 1)], f"X^(.){k} is one structure on k-sets")
# compositions: Seq_ordinal(E+) has 2^(n-1) structures on n >= 1
def seq_ord(G, nmax):
    memo = {}
    def S(U):
        U = tuple(U)
        if U not in memo:
            memo[U] = [("nil",)] if not U else [("o", U[:k], U[k:], g, r) for k in range(1, len(U) + 1)
                                                  for g in G(U[:k]) for r in S(U[k:])]
        return memo[U]
    return Sp(S, "Seq(.)" + G.name)
check(counts(seq_ord(EPLUS, N), N) == [1] + [2 ** (n - 1) for n in range(1, N + 1)], "ordinal sequences of E+ = compositions")
# noncommutative weights: weight of F(.)G is w(f)v(g), as words in a free monoid
def inv(Fw, U):
    d = {}
    for w in Fw(U):
        d[w] = d.get(w, 0) + 1
    return d
Fa = lambda U: ["a"] if len(U) == 1 else []      # X with weight a
Gb = lambda U: ["b" * 1] if len(U) == 2 else []  # E2 with weight b
ordFG = lambda U: [Fa(U[:k])[0] + Gb(U[k:])[0] for k in range(len(U) + 1) if Fa(U[:k]) and Gb(U[k:])]
ordGF = lambda U: [Gb(U[:k])[0] + Fa(U[k:])[0] for k in range(len(U) + 1) if Gb(U[:k]) and Fa(U[k:])]
check(inv(ordFG, (1, 2, 3)) == {"ab": 1} and inv(ordGF, (1, 2, 3)) == {"ba": 1}, "weighted ordinal product noncommutative")
print(f"§2 ordinal product: checks so far {CHECKS}")

# ---------------------------------------------------------------- §3 derivative and integral
for F in [X, E, L, C, Prod(X, L), Ord(L, C), En(3)]:
    # int F = X (.) F
    iso_check(Int(F), Ord(X, F), lambda s, U: ("o", U[:1], U[1:], ("x", U[0]), s[2]),
              lambda t, U: ("i", U[0], t[4]), 5, f"int = X(.) {F.name}")
    # (int F)' = F : strip the tags; the added point is the least element removed by int
    D = Der(Int(F))
    iso_check(D, F, lambda s, U: s[2][2], lambda t, U, D=D: ("d", D.star, ("i", D.star, t)), 5, f"(int F)'=F {F.name}")
    # int(F') = F+ : relabel the added point to min U
    DF = Der(F)
    z = DF.star
    iso_check(Int(DF), Plus(F),
              lambda s, U, z=z: relabel(s[2][2], {z: U[0]}),
              lambda t, U, z=z: ("i", U[0], ("d", z, relabel(t, {U[0]: z}))), 5, f"int(F')=F+ {F.name}")
    # egf: int is integration from 0; ogf: int is multiplication by x
    cf, ci = counts(F, N), counts(Int(F), N)
    check(ci == [0] + cf[:N], f"int shifts counts {F.name}")
    # min-derivative and max-derivative have equal counts
    check(counts(Der(F), N - 1) == counts(DerMax(F), N - 1), f"min/max derivative counts {F.name}")
# C' = L by cutting at the added point; int L = C by cutting the cycle at its least element
DC = Der(C)
iso_check(DC, L, lambda s, U: ("L", s[2][1][1:]), lambda t, U, z=DC.star: ("d", z, ("C", (z,) + t[1])), 5, "C' = L")
iso_check(Int(L), Plus(C), lambda s, U: ("C", (U[0],) + s[2][1]), lambda t, U: ("i", U[0], ("L", t[1][1:])), 5, "int L = C")
# Leibniz for product: (F.G)' = F'.G + F.G' (the added point lies in one factor)
for F, G in [(X, L), (C, E), (L, L)]:
    A, DF, DG = Der(Prod(F, G)), Der(F), Der(G)
    B = Sum(Prod(DF, G), Prod(F, DG))
    z = A.star
    def phi(s, U, z=z, zf=DF.star, zg=DG.star):
        _, _, (_, P, Q, f, g) = s
        if z in P:
            return ("l", ("p", tuple(p for p in P if p != z), Q, ("d", zf, relabel(f, {z: zf})), g))
        return ("r", ("p", P, tuple(q for q in Q if q != z), f, ("d", zg, relabel(g, {z: zg}))))
    def psi(t, U, z=z, zf=DF.star, zg=DG.star):
        side, (_, P, Q, f, g) = t
        if side == "l":
            return ("d", z, ("p", (z,) + P, Q, relabel(f[2], {zf: z}), g))
        return ("d", z, ("p", P, (z,) + Q, f, relabel(g[2], {zg: z})))
    iso_check(A, B, phi, psi, 5, f"Leibniz product {F.name},{G.name}")
# Leibniz for ordinal product: (F(.)G)' = F'(.)G + F[0].G'
for F, G in [(X, L), (Sum(ONE, C), E), (Sum(ONE, ONE), L), (L, Sum(X, C))]:
    A, DF, DG = Der(Ord(F, G)), Der(F), Der(G)
    F0 = Sp(lambda U, F=F: F(U) if not U else [], "F(0)")
    B = Sum(Ord(DF, G), Ord(F0, DG))
    z = A.star
    def phi(s, U, z=z, zf=DF.star, zg=DG.star):
        _, _, (_, P, Q, f, g) = s
        if P:
            return ("l", ("o", P[1:], Q, ("d", zf, relabel(f, {z: zf})), g))
        return ("r", ("o", (), Q[1:], f, ("d", zg, relabel(g, {z: zg}))))
    def psi(t, U, z=z, zf=DF.star, zg=DG.star):
        side, (_, P, Q, f, g) = t
        if side == "l":
            return ("d", z, ("o", (z,) + P, Q, relabel(f[2], {zf: z}), g))
        return ("d", z, ("o", (), (z,) + Q, f, relabel(g[2], {zg: z})))
    iso_check(A, B, phi, psi, 5, f"Leibniz ordinal {F.name},{G.name}")
# integration by parts (counts; composite of the isomorphisms above)
for F, G in [(X, L), (C, E), (L, C)]:
    lhs = [a + b for a, b in zip(counts(Int(Prod(Der(F), G)), N), counts(Int(Prod(F, Der(G))), N))]
    check(lhs == counts(Plus(Prod(F, G)), N), f"integration by parts counts {F.name},{G.name}")
# Taylor: |F[U]| = |F^(k)[empty]| for |U| = k
for F in [C, L, Prod(X, E), Ord(L, C)]:
    for k in range(5):
        D = F
        for _ in range(k):
            D = Der(D)
        check(len(D(())) == F.count(k), f"Taylor coefficient {F.name} k={k}")
print(f"§3 derivative and integral: checks so far {CHECKS}")

# ---------------------------------------------------------------- §4 differential equations
def series_solve(hcoef, nmax):
    """y' = h(y), y(0)=0 for a power series h (egf-free: ordinary coefficients h_k of y^k/...).
    hcoef(y) returns the series h(y) truncated; works with exponential-coefficient lists."""
    y = [Fraction(0)] * (nmax + 1)
    for n in range(nmax):
        hy = hcoef(y, nmax)
        y[n + 1] = hy[n] / (n + 1)
    return [y[n] * factorial(n) for n in range(nmax + 1)]


def smul(a, b, nmax):
    return [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(nmax + 1)]


def spow(a, k, nmax):
    r = [Fraction(1)] + [Fraction(0)] * nmax
    for _ in range(k):
        r = smul(r, a, nmax)
    return r


def scompose(coef, y, nmax):  # sum_k coef[k] y^k
    out = [Fraction(0)] * (nmax + 1)
    for k, c in enumerate(coef):
        if c:
            out = [o + c * p for o, p in zip(out, spow(y, k, nmax))]
    return out


M = 7
E_c = [Fraction(1, factorial(k)) for k in range(M + 1)]
L_c = [Fraction(1)] * (M + 1)
xser = [Fraction(0), Fraction(1)] + [Fraction(0)] * (M - 1)
odes = [
    ("Y'=1+Y", lambda Y: Sum(ONE, Y), lambda y, m: scompose([1, 1], y, m), [0] + [1] * M),
    ("Y'=E(Y)", lambda Y: Comp(E, Y), lambda y, m: scompose(E_c, y, m), [0] + [factorial(n - 1) for n in range(1, M + 1)]),
    ("Y'=L(Y)", lambda Y: Comp(L, Y), lambda y, m: scompose(L_c, y, m), None),
    ("Y'=(1+Y)^2", lambda Y: Prod(Sum(ONE, Y), Sum(ONE, Y)), lambda y, m: scompose([1, 2, 1], y, m), [0] + [factorial(n) for n in range(1, M + 1)]),
    ("Y'=1+Y^2", lambda Y: Sum(ONE, Prod(Y, Y)), lambda y, m: scompose([1, 0, 1], y, m), [0, 1, 0, 2, 0, 16, 0, 272]),
    ("Y'=X+Y", lambda Y: Sum(X, Y), lambda y, m: [a + b for a, b in zip(xser, y)], None),
    ("Y'=X.E(Y)", lambda Y: Prod(X, Comp(E, Y)), lambda y, m: smul(xser, scompose(E_c, y, m), m), None),
]
for name, Hof, hser, known in odes:
    Y = Lazy(Hof, name)
    got = counts(Y, M if name not in ("Y'=X.E(Y)", "Y'=L(Y)") else 6)
    want = series_solve(hser, len(got) - 1)
    check(got == want, f"ODE {name}: {got} vs {want}")
    if known:
        check(got == known[:len(got)], f"ODE {name} known counts")
    # FTC: Y' is H(Y) structure-for-structure, and Y on U is int H(Y): root = min U
    for n in range(1, 5):
        U = random_ordered(n)
        check(all(s[1] == U[0] for s in Y(U)), f"ODE {name}: root is the least label")
    naturality_of_species(Y, 5, trials=2)
    print(f"  {name}: counts {got}")
# plane recursive trees: (2n-3)!!
Yl = Lazy(lambda Y: Comp(L, Y), "pl")
dfact = lambda n: 1 if n <= 0 else n * dfact(n - 2)
check(counts(Yl, 6)[1:] == [dfact(2 * n - 3) for n in range(1, 7)], "Y'=L(Y): (2n-3)!!")
# a system: Y1' = 1 + Y2, Y2' = Y1 (cosh/sinh-like split by parity)
class Sys:
    def __init__(self):
        self.Y1 = Sp(lambda U: [("i", U[0], s) for s in Sum(ONE, self.Y2)(U[1:])] if U else [], "Y1")
        self.Y2 = Sp(lambda U: [("i", U[0], s) for s in self.Y1(U[1:])] if U else [], "Y2")
S = Sys()
check(counts(S.Y1, 7) == [0, 1, 0, 1, 0, 1, 0, 1] and counts(S.Y2, 7) == [0, 0, 1, 0, 1, 0, 1, 0], "system Y1'=1+Y2, Y2'=Y1")
print(f"§4 differential equations: checks so far {CHECKS}")

# ---------------------------------------------------------------- §5 restriction from species
# Exercise 2.37 (bll-2013 p. 68): Y' = 3(m-1)X^2 has species solutions 3k C3 + (m-1-k) X^3.
for m in range(1, 6):
    H = scal(3 * (m - 1), Xn(2))
    sol = Int(H)
    for k in range(m):
        Yk = Sum(scal(3 * k, C3()), scal(m - 1 - k, Xn(3)))
        check(counts(Yk, 5) == counts(sol, 5), f"Ex 2.37 m={m} k={k}: rho-solution counts")
        check(counts(Der(Yk), 4) == counts(H, 4), f"Ex 2.37 m={m} k={k}: derivative")
# fixed points of a 3-cycle distinguish the species solutions (k counts 3k C3 vs X^3)
def fix_count(Fstruct_fn, U, sigma):
    f = dict(zip(U, sigma))
    def canon(s):
        if s[0] == "C":
            c = s[1]
            i = c.index(min(c))
            return ("C", c[i:] + c[:i])
        return s
    return sum(1 for s in Fstruct_fn(U) if canon(relabel(s, f)) == s)
for m in range(2, 5):
    fx = []
    for k in range(m):
        Yk = Sum(scal(3 * k, C3()), scal(m - 1 - k, Xn(3)))
        def struct(U, Yk=Yk):
            out = []
            for s in Yk(U):
                while s[0] in ("l", "r"):
                    s = s[1]
                out.append(s)
            return out
        fx.append(fix_count(lambda U, Yk=Yk: [t for t in struct(U)], (0, 1, 2), (1, 2, 0)))
    check(fx == [6 * k for k in range(m)], f"Ex 2.37 m={m}: 3-cycle fixed points {fx}")
# Y' = X.E3 has no species solution (bll-2013 p. 46) but int(X.E3) exists, 4 structures on 5-sets
XE3 = Prod(X, En(3))
check(counts(Int(XE3), 6) == [0, 0, 0, 0, 0, 4, 0], "int(X.E3): 4 structures on 5-sets")
print(f"§5 restriction: checks so far {CHECKS}")

# ---------------------------------------------------------------- §6 series
# ogf (type series of an L-species) turns ordinal product into product; egf turns product into product
for F, G in [(L, C), (E, X), (Prod(X, E), L)]:
    cf, cg = counts(F, N), counts(G, N)
    check(counts(Prod(F, G), N) == [sum(comb(n, k) * cf[k] * cg[n - k] for k in range(n + 1)) for n in range(N + 1)],
          f"egf product {F.name},{G.name}")
print(f"§6 series: checks so far {CHECKS}")

print(f"total checks {CHECKS}, failures {len(FAILS)}")
for f in FAILS[:20]:
    print("FAIL", f)
raise SystemExit(1 if FAILS else 0)
