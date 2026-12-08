"""Witness for library/laws/asymmetry-index.md.

Species are explicit structure sets with transport on arbitrary label sets.
Gamma_F is computed by Moebius inversion over the subgroup lattice of S_n and,
independently, by counting coloured structures with trivial stabiliser.
Run: python3 witness.py [--mutate NAME]
"""
import sys
from fractions import Fraction
from itertools import permutations, combinations, product
from math import factorial

N = 5  # maximal degree for series checks
MUT = sys.argv[sys.argv.index("--mutate") + 1] if "--mutate" in sys.argv else None
CHECKS = {"n": 0, "fail": 0}


def check(cond, label):
    CHECKS["n"] += 1
    if not cond:
        CHECKS["fail"] += 1
        if CHECKS["fail"] <= 12:
            print("FAIL", label)


# ---------------------------------------------------------------- species
STAR = ("*",)


class Species:
    def structs(self, labels):  # labels: tuple of distinct hashables
        raise NotImplementedError

    def move(self, s, m):  # m: dict label -> label (a bijection)
        raise NotImplementedError


class One(Species):
    def structs(self, L):
        return [()] if len(L) == 0 else []

    def move(self, s, m):
        return s


class Xs(Species):
    def structs(self, L):
        return [L[0]] if len(L) == 1 else []

    def move(self, s, m):
        return m[s]


class E(Species):
    def __init__(self, sizes=None):
        self.sizes = sizes

    def structs(self, L):
        if self.sizes is not None and len(L) not in self.sizes:
            return []
        return [frozenset(L)]

    def move(self, s, m):
        return frozenset(m[x] for x in s)


class Lst(Species):
    def __init__(self, sizes=None):
        self.sizes = sizes

    def structs(self, L):
        if self.sizes is not None and len(L) not in self.sizes:
            return []
        return [tuple(p) for p in permutations(L)]

    def move(self, s, m):
        return tuple(m[x] for x in s)


class Cyc(Species):
    """Oriented cycles, as frozensets of (x, successor)."""

    def __init__(self, sizes=None):
        self.sizes = sizes

    def structs(self, L):
        if len(L) == 0 or (self.sizes is not None and len(L) not in self.sizes):
            return []
        out = []
        for rest in permutations(L[1:]):
            seq = (L[0],) + rest
            out.append(frozenset((seq[i], seq[(i + 1) % len(seq)]) for i in range(len(seq))))
        return out

    def move(self, s, m):
        return frozenset((m[a], m[b]) for a, b in s)


class Perm(Species):
    """Permutations as frozensets of (x, image); transport by conjugation."""

    def structs(self, L):
        return [frozenset(zip(L, p)) for p in permutations(L)]

    def move(self, s, m):
        return frozenset((m[a], m[b]) for a, b in s)


class Mol(Species):
    """X^n / H: orbits of bijections [n] -> U under right action of H <= S_n."""

    def __init__(self, n, H):
        self.n, self.H = n, H

    def structs(self, L):
        if len(L) != self.n:
            return []
        seen, out = set(), []
        for f in permutations(L):
            if f in seen:
                continue
            orb = frozenset(tuple(f[h[i]] for i in range(self.n)) for h in self.H)
            seen |= orb
            out.append(orb)
        return out

    def move(self, s, m):
        return frozenset(tuple(m[x] for x in f) for f in s)


class Sum(Species):
    def __init__(self, *Fs):
        self.Fs = Fs

    def structs(self, L):
        return [(i, s) for i, F in enumerate(self.Fs) for s in F.structs(L)]

    def move(self, s, m):
        return (s[0], self.Fs[s[0]].move(s[1], m))


def subsets(L):
    for r in range(len(L) + 1):
        for c in combinations(L, r):
            yield c


class Prod(Species):
    def __init__(self, F, G):
        self.F, self.G = F, G

    def structs(self, L):
        out = []
        for A in subsets(L):
            B = tuple(x for x in L if x not in A)
            for f in self.F.structs(A):
                for g in self.G.structs(B):
                    out.append((frozenset(A), f, g))
        return out

    def move(self, s, m):
        A, f, g = s
        return (frozenset(m[x] for x in A), self.F.move(f, m), self.G.move(g, m))


def set_partitions(L):
    if not L:
        yield []
        return
    first, rest = L[0], L[1:]
    for sub in subsets(rest):
        block = (first,) + sub
        remaining = tuple(x for x in rest if x not in sub)
        for p in set_partitions(remaining):
            yield [block] + p


class Comp(Species):
    """F(G): a partition, a G-structure on each block, an F-structure on the blocks."""

    def __init__(self, F, G):
        self.F, self.G = F, G

    def structs(self, L):
        out = []
        for part in set_partitions(L):
            blocks = [frozenset(b) for b in part]
            inner = [self.G.structs(b) for b in part]
            if any(len(i) == 0 for i in inner):
                continue
            for fs in self.F.structs(tuple(blocks)):
                for gs in product(*inner):
                    out.append((fs, frozenset(zip(blocks, gs))))
        return out

    def move(self, s, m):
        fs, inner = s
        bm = {B: frozenset(m[x] for x in B) for B, _ in inner}
        return (self.F.move(fs, bm), frozenset((bm[B], self.G.move(g, m)) for B, g in inner))


class Deriv(Species):
    def __init__(self, F):
        self.F = F

    def structs(self, L):
        return self.F.structs(L + (STAR,))

    def move(self, s, m):
        mm = dict(m)
        mm[STAR] = STAR
        return self.F.move(s, mm)


class Point(Species):
    def __init__(self, F):
        self.F = F

    def structs(self, L):
        return [(f, u) for f in self.F.structs(L) for u in L]

    def move(self, s, m):
        return (self.F.move(s[0], m), m[s[1]])


class Cart(Species):
    def __init__(self, F, G):
        self.F, self.G = F, G

    def structs(self, L):
        return [(f, g) for f in self.F.structs(L) for g in self.G.structs(L)]

    def move(self, s, m):
        return (self.F.move(s[0], m), self.G.move(s[1], m))


class FComp(Species):
    """F box G: an F-structure on the set G[U]."""

    def __init__(self, F, G):
        self.F, self.G = F, G

    def structs(self, L):
        return self.F.structs(tuple(self.G.structs(L)))

    def move(self, s, m):
        gs = self.G.structs(tuple(m.keys()))
        gm = {g: self.G.move(g, m) for g in gs}
        return self.F.move(s, gm)


class Bar(Species):
    """The asymmetric part: structures with trivial automorphism group."""

    def __init__(self, F):
        self.F = F

    def structs(self, L):
        out = []
        for s in self.F.structs(L):
            ok = True
            for p in permutations(L):
                m = dict(zip(L, p))
                if p != L and self.F.move(s, m) == s:
                    ok = False
                    break
            if ok:
                out.append(s)
        return out

    def move(self, s, m):
        return self.F.move(s, m)


# ---------------------------------------------------------------- groups
def compose(a, b):  # (a*b)(i) = a(b(i))
    return tuple(a[b[i]] for i in range(len(a)))


def closure(gens, n):
    e = tuple(range(n))
    G = {e}
    frontier = [e]
    gens = list(gens)
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in G:
                    G.add(y)
                    new.append(y)
        frontier = new
    return frozenset(G)


SUBGROUPS = {}


def subgroups(n):
    if n in SUBGROUPS:
        return SUBGROUPS[n]
    elems = list(permutations(range(n)))
    cyc = {closure([g], n) for g in elems}
    subs = set(cyc)
    frontier = set(cyc)
    while frontier:
        new = set()
        for H in frontier:
            for C in cyc:
                if not C <= H:
                    K = closure(list(H) + list(C), n)
                    if K not in subs:
                        new.add(K)
        subs |= new
        frontier = new
    subs = sorted(subs, key=len)
    mu = {}
    for H in subs:
        if len(H) == 1:
            mu[H] = 1
        else:
            mu[H] = -sum(mu[K] for K in subs if len(K) < len(H) and K <= H)
    SUBGROUPS[n] = (subs, mu)
    return SUBGROUPS[n]


def orbit_sizes(H, n):
    seen, sizes = set(), []
    for i in range(n):
        if i in seen:
            continue
        orb = {h[i] for h in H}
        seen |= orb
        sizes.append(len(orb))
    return sizes


def cycle_lengths(p):
    return orbit_sizes(closure([p], len(p)), len(p))


# ---------------------------------------------------------------- series in x1..xN
def mono_of(sizes):
    e = [0] * N
    for s in sizes:
        e[s - 1] += 1
    return tuple(e)


def wt(m):
    return sum((i + 1) * k for i, k in enumerate(m))


def padd(a, b, c=1):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + c * v
    return {k: v for k, v in r.items() if v != 0}


def pmul(a, b):
    r = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            if wt(k) <= N:
                r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}


def pscale(a, c):
    return {k: v * c for k, v in a.items() if v * c != 0}


ONE = {tuple([0] * N): Fraction(1)}


def xvar(k):
    e = [0] * N
    e[k - 1] = 1
    return {tuple(e): Fraction(1)}


def ppow(a, k):
    r = ONE
    for _ in range(k):
        r = pmul(r, a)
    return r


def pexp(a):  # a without constant term
    r, term = dict(ONE), dict(ONE)
    for j in range(1, N + 1):
        term = pscale(pmul(term, a), Fraction(1, j))
        r = padd(r, term)
    return r


def adams(a, k):  # x_j -> x_{jk}
    r = {}
    for m, v in a.items():
        e = [0] * N
        ok = True
        for i, c in enumerate(m):
            if c:
                j = (i + 1) * k
                if j > N:
                    ok = False
                    break
                e[j - 1] += c
        if ok:
            r[tuple(e)] = r.get(tuple(e), 0) + v
    return r


def plethysm(f, g, shift=True):
    gk = {k: (adams(g, k) if shift else g) for k in range(1, N + 1)}
    r = {}
    for m, v in f.items():
        t = dict(ONE)
        for i, c in enumerate(m):
            if c:
                t = pmul(t, ppow(gk[i + 1], c))
        r = padd(r, pscale(t, v))
    return r


def d1(a):
    r = {}
    for m, v in a.items():
        if m[0]:
            e = list(m)
            e[0] -= 1
            r[tuple(e)] = r.get(tuple(e), 0) + v * m[0]
    return r


def trunc(a, n=N):
    return {k: v for k, v in a.items() if wt(k) <= n}


def mobius(k):
    res, p, kk = 1, 2, k
    while p * p <= kk:
        if kk % p == 0:
            kk //= p
            if kk % p == 0:
                return 0
            res = -res
        p += 1
    if kk > 1:
        res = -res
    return res


# ---------------------------------------------------------------- Gamma, Z, stabilisers
GAMMA_K = {}


def gamma_of_stab(K, n):
    key = (n, K)
    if key not in GAMMA_K:
        subs, mu = subgroups(n)
        r = {}
        for H in subs:
            if H <= K and mu[H]:
                m = mono_of(orbit_sizes(H, n))
                r[m] = r.get(m, 0) + mu[H]
        GAMMA_K[key] = r
    return GAMMA_K[key]


def stabiliser(F, s, L):
    n = len(L)
    out = []
    for p in permutations(range(n)):
        m = {L[i]: L[p[i]] for i in range(n)}
        if F.move(s, m) == s:
            out.append(p)
    return frozenset(out)


def stabs(F, n):
    L = tuple(range(n))
    return [stabiliser(F, s, L) for s in F.structs(L)]


CACHE = {}


def series(F, nmax=N):
    """Gamma_F and Z_F up to degree nmax, from stabilisers of explicit structures."""
    if id(F) in CACHE:
        return CACHE[id(F)][1], CACHE[id(F)][2]
    G, Z = {}, {}
    for n in range(nmax + 1):
        for K in stabs(F, n):
            for m, v in gamma_of_stab(K, n).items():
                G[m] = G.get(m, 0) + Fraction(v, factorial(n))
            for p in K:
                m = mono_of(cycle_lengths(p)) if n else tuple([0] * N)
                Z[m] = Z.get(m, 0) + Fraction(1, factorial(n))
    G = {k: v for k, v in G.items() if v}
    Z = {k: v for k, v in Z.items() if v}
    CACHE[id(F)] = (F, G, Z)
    return G, Z


def gamma(F):
    return series(F)[0]


def zser(F):
    return series(F)[1]


# ---------------------------------------------------------------- panel
X = Xs()
ONE_S = One()
EE = E()
E2 = E({2})
E3 = E({3})
E1p = E(set(range(1, 20)))  # E_+
LL = Lst()
CC = Cyc()
SS = Perm()
C3 = Cyc({3})
L2 = Lst({2})
XE2 = Prod(X, E2)
PANEL = {
    "1": ONE_S, "X": X, "E": EE, "E2": E2, "E3": E3, "E+": E1p, "L": LL, "C": CC,
    "S": SS, "C3": C3, "X.E2": XE2, "E2(E2)": Comp(E2, E2),
}


def say(*a):
    print(*a)
    sys.stdout.flush()


say("# asymmetry-index witness; degrees <= %d; mutation = %s" % (N, MUT))

# 0. subgroup lattices
counts = {n: len(subgroups(n)[0]) for n in range(N + 1)}
say("subgroups of S_n, n=0..%d:" % N, [counts[n] for n in range(N + 1)])
check([counts[n] for n in range(1, N + 1)] == [1, 2, 6, 30, 156], "subgroup counts 1,2,6,30,156")
for n in range(1, N + 1):
    subs, mu = subgroups(n)
    # defining property: sum over H <= K of mu(1,H) = [K = 1], for every K
    for K in subs:
        check(sum(mu[H] for H in subs if H <= K) == (1 if len(K) == 1 else 0), "Moebius sum S_%d" % n)
say("mu(1,S_n) n=1..5:", [subgroups(n)[1][[H for H in subgroups(n)[0] if len(H) == factorial(n)][0]] for n in range(1, N + 1)])

# 1. F-bar is a subspecies; |Fbar[n]| = n! * abar_n ; abar(x) = Gamma_F(x, x^2, ...)
def spec_x(g):  # x_k -> x^k: coefficient by total weight
    r = [Fraction(0)] * (N + 1)
    for m, v in g.items():
        r[wt(m)] += v
    return r


for name, F in PANEL.items():
    B = Bar(F)
    g = spec_x(gamma(F))
    for n in range(N + 1):
        L = tuple(range(n))
        bs = B.structs(L)
        check(len(bs) == factorial(n) * g[n], "|Fbar[%d]| = n! Gamma_F(x,x^2,..) for %s" % (n, name))
        bset = set(bs)
        if n <= 4:
            for p in permutations(L):
                m = dict(zip(L, p))
                check(all(F.move(s, m) in bset for s in bs), "Fbar closed under transport %s" % name)
    # Fbar is asymmetric and Z_Fbar = sum abar_n x1^n (free S_n-set)
    zb = zser(B)
    check(zb == {mono_of([1] * n): g[n] for n in range(N + 1) if g[n]}, "Z_Fbar = abar(x1) for %s" % name)
    check(gamma(B) == zb, "Gamma_Fbar = Z_Fbar = abar(x1) for %s" % name)

# 2. Gamma_F as inventory of asymmetric coloured types (independent count)
def tpoly_mul(a, b):
    r = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            r[k] = r.get(k, 0) + v1 * v2
    return r


def gamma_eval_colours(g, mcol, n):
    """Gamma_F(p1, p2, ...) restricted to weight n, p_k = sum_i t_i^k."""
    p = {}
    for k in range(1, N + 1):
        p[k] = {}
        for i in range(mcol):
            e = [0] * mcol
            e[i] = k
            p[k][tuple(e)] = 1
    r = {}
    for m, v in g.items():
        if wt(m) != n:
            continue
        t = {tuple([0] * mcol): Fraction(1)}
        for i, c in enumerate(m):
            for _ in range(c):
                t = tpoly_mul(t, p[i + 1])
        for k, w in t.items():
            r[k] = r.get(k, 0) + v * w
    return {k: v for k, v in r.items() if v}


def asym_coloured_inventory(F, mcol, n):
    L = tuple(range(n))
    r = {}
    perms = list(permutations(L))
    for s in F.structs(L):
        for col in product(range(mcol), repeat=n):
            ok = True
            for p in perms:
                if p == L:
                    continue
                if all(col[p[i]] == col[i] for i in range(n)) and F.move(s, dict(zip(L, p))) == s:
                    ok = False
                    break
            if ok:
                e = [0] * mcol
                for c in col:
                    e[c] += 1
                r[tuple(e)] = r.get(tuple(e), 0) + 1
    return {k: Fraction(v, factorial(n)) for k, v in r.items()}


for name, F in PANEL.items():
    for mcol, nmax in ((2, 5), (3, 4)):
        for n in range(nmax + 1):
            if name in ("S", "E2(E2)", "L") and n == 5:
                continue
            check(asym_coloured_inventory(F, mcol, n) == gamma_eval_colours(gamma(F), mcol, n),
                  "Gamma_%s(p) = asym coloured inventory, %d colours, n=%d" % (name, mcol, n))

# 3. explicit index series
gE = pexp({m: Fraction((-1) ** (k + 1), k) if MUT != "gammaE-mobius" else Fraction(mobius(k), k)
           for k in range(1, N + 1) for m in xvar(k)})
check(trunc(gamma(EE)) == gE, "Gamma_E = exp(sum (-1)^{k+1} x_k / k)")
gE2 = padd(pscale(ppow(xvar(1), 2), Fraction(1, 2)), pscale(xvar(2), Fraction(-1, 2)))
check(gamma(E2) == gE2, "Gamma_E2 = (x1^2 - x2)/2")
gC = {}
for k in range(1, N + 1):
    for j in range(1, N // k + 1):
        gC = padd(gC, pscale(ppow(xvar(k), j), Fraction(mobius(k), k * j)))
check(gamma(CC) == gC, "Gamma_C = sum mu(k)/k log 1/(1-x_k)")
gL = {}
for n in range(N + 1):
    gL = padd(gL, ppow(xvar(1), n))
check(gamma(LL) == gL, "Gamma_L = 1/(1-x1)")
check(gamma(X) == xvar(1), "Gamma_X = x1")
check(gamma(ONE_S) == ONE, "Gamma_1 = 1")
check(gamma(SS) == plethysm(gE, gC), "Gamma_S = Gamma_E o Gamma_C")
say("Gamma_E2 =", gamma(E2))
say("Gamma_C3 =", gamma(C3))
say("Gamma_S (abar) by degree:", spec_x(gamma(SS)))

# 4. laws: sum, product, substitution, derivative, pointing
PAIRS = [("E", "C"), ("X.E2", "E2"), ("C3", "X"), ("L", "E+"), ("E2", "E2")]
INNER = ["X", "E+", "C", "E2", "X.E2"]  # G(0) = 0
for a, b in PAIRS:
    F, G = PANEL[a], PANEL[b]
    check(gamma(Sum(F, G)) == padd(gamma(F), gamma(G)), "Gamma(F+G) %s %s" % (a, b))
    check(gamma(Prod(F, G)) == pmul(gamma(F), gamma(G)), "Gamma(F.G) %s %s" % (a, b))
    # Fbar of sum and product
    for n in range(5):
        Lb = tuple(range(n))
        check(set(Bar(Prod(F, G)).structs(Lb)) == set(Prod(Bar(F), Bar(G)).structs(Lb)), "bar(F.G)=Fbar.Gbar %s %s n=%d" % (a, b, n))
for a in ["E", "C", "E2", "L", "X.E2", "S"]:
    for b in INNER:
        F, G = PANEL[a], PANEL[b]
        H = Comp(F, G)
        if a in ("S", "L") and b in ("C", "X.E2"):
            continue
        check(gamma(H) == plethysm(gamma(F), gamma(G), shift=(MUT != "plethysm-noshift")),
              "Gamma(F o G) = Gamma_F o Gamma_G %s o %s" % (a, b))
for a in ["E", "C", "E2", "L", "X.E2", "S", "E2(E2)"]:
    F = PANEL[a]
    if MUT == "deriv-bar":
        check(gamma(Deriv(F)) == gamma(Deriv(Bar(F))), "Gamma(F') mutated %s" % a)
    else:
        check(trunc(gamma(Deriv(F)), N - 1) == trunc(d1(gamma(F)), N - 1), "Gamma(F') = dGamma/dx1 %s" % a)
    check(trunc(gamma(Point(F)), N) == pmul(xvar(1), d1(gamma(F))), "Gamma(F*) = x1 dGamma/dx1 %s" % a)

# 5. automorphisms of F o G: asymmetric iff inner asymmetric and coloured outer asymmetric
def iso_type_key(G, g, B):
    """canonical form of g on block B: min over orderings of B of relabelled structure repr."""
    Bt = tuple(sorted(B, key=repr))
    best = None
    for p in permutations(range(len(Bt))):
        m = {Bt[i]: p[i] for i in range(len(Bt))}
        r = repr(G.move(g, m))
        if best is None or r < best:
            best = r
    return best


for a in ["E", "C", "E2", "L", "X.E2"]:
    for b in ["X", "E+", "C", "E2", "X.E2"]:
        F, G = PANEL[a], PANEL[b]
        H = Comp(F, G)
        for n in range(5):
            Lb = tuple(range(n))
            bar = set(Bar(H).structs(Lb))
            pred = set()
            for s in H.structs(Lb):
                fs, inner = s
                if not all(len(stabiliser(G, g, tuple(sorted(B)))) == 1 for B, g in inner):
                    continue
                blocks = tuple(B for B, _ in inner)
                colour = {B: iso_type_key(G, g, B) for B, g in inner}
                ok = True
                for p in permutations(blocks):
                    if p == blocks:
                        continue
                    m = dict(zip(blocks, p))
                    if all(colour[m[B]] == colour[B] for B in blocks) and F.move(fs, m) == fs:
                        ok = False
                        break
                if ok:
                    pred.add(s)
            check(bar == pred, "bar(F o G) = inner asym + coloured outer asym %s o %s n=%d" % (a, b, n))

# 6. obstructions and boundaries
Lb3 = tuple(range(3))
# bar(E(2X)) vs Ebar(2X) : E(X+X)
TwoX = Sum(X, X)
e2x = [len(Bar(Comp(EE, TwoX)).structs(tuple(range(n)))) for n in range(4)]
ebar2x = [len(Comp(Bar(EE), TwoX).structs(tuple(range(n)))) for n in range(4)]
say("|bar(E(2X))[n]| n<4:", e2x, " |Ebar(2X)[n]|:", ebar2x)
check(e2x == [1, 2, 2, 0] and ebar2x == [1, 2, 0, 0], "bar(F o G) != Fbar o Gbar witness E(2X)")
# derivative: (Cbar)' strictly inside bar(C') = L
cb = [len(Deriv(Bar(CC)).structs(tuple(range(n)))) for n in range(5)]
bc = [len(Bar(Deriv(CC)).structs(tuple(range(n)))) for n in range(5)]
say("|(Cbar)'[n]|:", cb, " |bar(C')[n]|:", bc)
check(cb == [1, 0, 0, 0, 0] and bc == [factorial(n) for n in range(5)], "derivative obstruction C")
for a in ["E", "C", "E2", "L", "X.E2", "S"]:
    F = PANEL[a]
    for n in range(4):
        Lb = tuple(range(n))
        check(set(Deriv(Bar(F)).structs(Lb)) <= set(Bar(Deriv(F)).structs(Lb)), "(Fbar)' <= bar(F') %s" % a)
        check(set((f, u) for f, u in Point(Bar(F)).structs(Lb)) <= set(Bar(Point(F)).structs(Lb)), "(Fbar)* <= bar(F*) %s" % a)
# Cartesian: (f,g) asymmetric with both symmetric, F = G = X.E2 on [3]
ce = [s for s in Bar(Cart(XE2, XE2)).structs(Lb3) if len(stabiliser(XE2, s[0], Lb3)) > 1 and len(stabiliser(XE2, s[1], Lb3)) > 1]
check(len(ce) > 0, "bar(F x G) strictly larger than Fbar x G u F x Gbar")
say("asymmetric (f,g) in (X.E2 x X.E2)[3] with both factors symmetric:", len(ce))
# morphisms: L2 -> E2 (forget order) sends asymmetric to symmetric
check(len(Bar(L2).structs((0, 1))) == 2 and len(Bar(E2).structs((0, 1))) == 0, "bar not functorial on L2 -> E2")
# naive product rule for Cartesian Gamma fails (mutation of record's obstruction)
if MUT == "cart-product":
    check(gamma(Cart(EE, LL)) == pmul(gamma(EE), gamma(LL)), "mutated Cartesian rule")

# 7. Burnside ring: marks, Z and Gamma ranks, separating witnesses
def frac_rank(rows):
    rows = [list(r) for r in rows]
    rank, col = 0, 0
    ncol = len(rows[0]) if rows else 0
    while rank < len(rows) and col < ncol:
        piv = next((i for i in range(rank, len(rows)) if rows[i][col] != 0), None)
        if piv is None:
            col += 1
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i][col] != 0:
                f = Fraction(rows[i][col], rows[rank][col])
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rank])]
        rank += 1
        col += 1
    return rank


def kernel(rows_by_obj):
    """rows_by_obj: list of vectors (one per object); returns basis of integer relations sum c_i v_i = 0."""
    m = len(rows_by_obj)
    ncol = len(rows_by_obj[0])
    A = [[Fraction(rows_by_obj[i][j]) for i in range(m)] for j in range(ncol)]
    # row-reduce A (ncol x m) and read off null space
    piv_cols, r = [], 0
    for c in range(m):
        p = next((i for i in range(r, ncol) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        pv = A[r][c]
        A[r] = [x / pv for x in A[r]]
        for i in range(ncol):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv_cols.append(c)
        r += 1
    free = [c for c in range(m) if c not in piv_cols]
    basis = []
    for fc in free:
        v = [Fraction(0)] * m
        v[fc] = Fraction(1)
        for i, pc in enumerate(piv_cols):
            v[pc] = -A[i][fc]
        from math import lcm
        den = 1
        for x in v:
            den = lcm(den, x.denominator)
        basis.append([int(x * den) for x in v])
    return basis


def conj_classes(n):
    subs, _ = subgroups(n)
    elems = list(permutations(range(n)))
    inv = lambda p: tuple(sorted(range(n), key=lambda i: p[i]))
    seen, reps = set(), []
    for H in subs:
        if H in seen:
            continue
        cls = {frozenset(compose(compose(g, h), inv(g)) for h in H) for g in elems}
        seen |= cls
        reps.append(H)
    return reps


def marks_vector(K, n):
    """fix of S_n/K at every subgroup H (as dict H -> count)."""
    subs, _ = subgroups(n)
    elems = list(permutations(range(n)))
    cosets = {frozenset(compose(g, k) for k in K) for g in elems}
    out = {}
    for H in subs:
        out[H] = sum(1 for cs in cosets if all(frozenset(compose(h, x) for x in cs) == cs for h in H))
    return out


def gamma_from_marks(mk, n):
    subs, mu = subgroups(n)
    r = {}
    for H in subs:
        if mu[H] and mk[H]:
            m = mono_of(orbit_sizes(H, n))
            r[m] = r.get(m, 0) + Fraction(mu[H] * mk[H], factorial(n))
    return {k: v for k, v in r.items() if v}


def z_from_marks(mk, n):
    subs, _ = subgroups(n)
    r = {}
    for p in permutations(range(n)):
        H = closure([p], n)
        m = mono_of(cycle_lengths(p))
        r[m] = r.get(m, 0) + Fraction(mk[H], factorial(n))
    return {k: v for k, v in r.items() if v}


def partitions_of(n, maxp=None):
    if maxp is None:
        maxp = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxp), 0, -1):
        for p in partitions_of(n - k, k):
            yield (k,) + p


HIER = {}
say("## Burnside ring: c(n) classes; ranks of Z, Gamma, (Z,Gamma) on B(S_n) (x) Q")
for n in range(1, N + 1):
    reps = conj_classes(n)
    mks = [marks_vector(K, n) for K in reps]
    monos = [mono_of(list(p)) for p in partitions_of(n)]
    Zrows = [[z_from_marks(mk, n).get(m, 0) for m in monos] for mk in mks]
    Grows = [[gamma_from_marks(mk, n).get(m, 0) for m in monos] for mk in mks]
    both = [z + g for z, g in zip(Zrows, Grows)]
    rz, rg, rb = frac_rank(Zrows), frac_rank(Grows), frac_rank(both)
    HIER[n] = (reps, mks, Zrows, Grows, monos)
    say("n=%d c(n)=%d p(n)=%d rank Z=%d rank Gamma=%d rank (Z,Gamma)=%d" % (n, len(reps), len(monos), rz, rg, rb))
    check(rz == len(monos), "Z surjective onto degree-%d monomials" % n)
    check(rg == len(monos), "Gamma surjective onto degree-%d monomials" % n)
    # cross-check molecular Gamma against explicit Mol species
    if n <= 4:
        for K, mk in zip(reps, mks):
            check(gamma_from_marks(mk, n) == {k: v for k, v in gamma(Mol(n, K)).items() if wt(k) == n}, "Gamma via marks = via stabilisers, n=%d |K|=%d" % (n, len(K)))
    if n in (3, 4, 5):
        kz = kernel(Zrows)
        kg = kernel(Grows)
        kb = kernel(both)
        say("  dim ker Z=%d, ker Gamma=%d, ker (Z,Gamma)=%d" % (len(kz), len(kg), len(kb)))
        HIER[n] = HIER[n] + (kz, kg, kb)


def is_cyclic(K, n):
    return any(len(closure([g], n)) == len(K) for g in K)


def describe(vec, reps, n):
    parts = []
    for c, K in zip(vec, reps):
        if c:
            gens = sorted(K)[:]
            parts.append("%+d*X^%d/[|K|=%d %s orbits=%s]" % (c, n, len(K), "cyclic" if is_cyclic(K, n) else "noncyclic", sorted(orbit_sizes(K, n))))
    return " ".join(parts)


# witness pairs in degree 3: Z equal & Gamma differ; Gamma equal & Z differ
for n in (3, 4):
    reps, mks, Zrows, Grows, monos, kz, kg, kb = HIER[n]
    zg = [v for v in kz if any(sum(c * Grows[i][j] for i, c in enumerate(v)) for j in range(len(monos)))]
    gz = [v for v in kg if any(sum(c * Zrows[i][j] for i, c in enumerate(v)) for j in range(len(monos)))]
    say("n=%d: Z-kernel vectors with Gamma != 0: %d; Gamma-kernel vectors with Z != 0: %d" % (n, len(zg), len(gz)))
    for v in kz[:2]:
        say("  ker Z:", describe(v, reps, n), "-> Gamma diff", {k: sum(c * Grows[i][j] for i, c in enumerate(v)) for j, k in enumerate(monos) if sum(c * Grows[i][j] for i, c in enumerate(v))})
    for v in kg[:2]:
        say("  ker Gamma:", describe(v, reps, n), "-> Z diff", {k: sum(c * Zrows[i][j] for i, c in enumerate(v)) for j, k in enumerate(monos) if sum(c * Zrows[i][j] for i, c in enumerate(v))})

# the hierarchy pair of series-invariant-hierarchy: L3 + 2E3 vs 2X.E2 + C3 (Z equal)
A1 = Sum(Lst({3}), E3, E3)
A2 = Sum(XE2, XE2, C3)
check(zser(A1) == zser(A2), "Z(L3+2E3) = Z(2X.E2+C3)")
ga, gb = gamma(A1), gamma(A2)
say("Gamma(L3+2E3) - Gamma(2X.E2+C3) =", padd(ga, gb, -1))
check(ga != gb, "Gamma separates L3+2E3 from 2X.E2+C3")

# Cartesian and functorial composition obstructions: F1, F2 with equal Gamma, G with different Gamma of product
reps4, mks4, Z4, G4, monos4, kz4, kg4, kb4 = HIER[4]
found = None
for v in kg4:
    for gi, mg in enumerate(mks4):
        # Gamma of (F1 - F2) x G via marks product
        prodmk = {H: sum(c * mks4[i][H] for i, c in enumerate(v)) * mg[H] for H in mg}
        diff = gamma_from_marks(prodmk, 4)
        if diff:
            found = (v, gi, diff)
            break
    if found:
        break
check(found is not None, "Gamma(F x G) not determined by Gamma_F (degree 4)")
if found:
    v, gi, diff = found
    say("Cartesian witness: F1 - F2 =", describe(v, reps4, 4), "; G = X^4/[|K|=%d]" % len(reps4[gi]), "; Gamma diff =", diff)
# with Z and Gamma both equal
foundb = None
for v in kb4 + HIER[5][7]:
    n = 4 if v in kb4 else 5
    reps_, mks_ = HIER[n][0], HIER[n][1]
    if len(v) != len(mks_):
        continue
    for gi, mg in enumerate(mks_):
        prodmk = {H: sum(c * mks_[i][H] for i, c in enumerate(v)) * mg[H] for H in mg}
        if gamma_from_marks(prodmk, n) or z_from_marks(prodmk, n):
            foundb = (n, v, gi)
            break
    if foundb:
        break
say("joint (Z,Gamma) kernel nonzero at n=4:", len(kb4) > 0, " n=5:", len(HIER[5][7]) > 0)
if foundb:
    n, v, gi = foundb
    say("Cartesian with equal (Z,Gamma): n=%d F1-F2 = %s; G = X^%d/[|K|=%d orbits=%s]" % (n, describe(v, HIER[n][0], n), n, len(HIER[n][0][gi]), sorted(orbit_sizes(HIER[n][0][gi], n))))
check(foundb is not None, "(Z,Gamma) of F x G not determined by (Z,Gamma) of factors")

# functorial composition: F1, F2 of degree 2 with equal Gamma? degree 2 kernel is zero; use explicit species.
# F1 = E2 + L2... we search degree-3 species pairs with equal Gamma (none: rank full at n<=3 means c(n)=p(n)?)
say("## functorial composition")
# Fix(F box G)[H] = Fix F[G[H]]: with G = E2 . E (2-subsets? no) use G = Lst({2})*: g_2 = 2; G = Mol(3, C3): g_3 = 2
# Take degree-4 Gamma-kernel pair F1, F2 and G with g_n = 4: G = L2 + L2 (g_2 = 4), G = X.E2 + ... search explicit
Gcands = {"2L2": Sum(L2, L2), "L2+E2+E2": Sum(L2, E2, E2), "C3+C3": Sum(C3, C3), "E2(X+X)?": Comp(E2, Sum(X, X))}
foundf = None
for v in kg4:
    P = [Mol(4, reps4[i]) for i, c in enumerate(v) for _ in range(max(c, 0))]
    Q = [Mol(4, reps4[i]) for i, c in enumerate(v) for _ in range(max(-c, 0))]
    F1, F2 = Sum(*P), Sum(*Q)
    for gname, Gs in Gcands.items():
        degs = [n for n in range(N + 1) if len(Gs.structs(tuple(range(n)))) == 4]
        if not degs:
            continue
        g1 = {k: v for k, v in gamma(FComp(F1, Gs)).items() if wt(k) in degs}
        g2 = {k: v for k, v in gamma(FComp(F2, Gs)).items() if wt(k) in degs}
        if g1 != g2:
            foundf = (v, gname, padd(g1, g2, -1))
            break
    if foundf:
        break
check(foundf is not None, "Gamma(F box G) not determined by Gamma_F")
if foundf:
    say("functorial witness: F1 - F2 =", describe(foundf[0], reps4, 4), "; G =", foundf[1], "; Gamma diff =", foundf[2])

# explicit witnesses built as species (not from marks)
say("## explicit witnesses")
def grp(gens, n):
    return closure([tuple(g) for g in gens], n)
K_dbl = grp([(2, 3, 0, 1)], 4)            # <(13)(24)>: E2(X^2)
K_C3 = grp([(0, 2, 3, 1)], 4)             # X.C3
K_C4 = grp([(1, 2, 3, 0)], 4)             # C4
K_V = grp([(1, 0, 3, 2), (2, 3, 0, 1)], 4)  # regular Klein group
K_A4 = grp([(1, 2, 0, 3), (0, 2, 3, 1)], 4)  # A4
check(len(K_A4) == 12 and len(K_V) == 4 and len(K_C4) == 4, "witness groups")
W = {}
for nm, K in (("C4", K_C4), ("V4", K_V)):
    F1 = Sum(Mol(4, K_dbl), Mol(4, K_A4))
    F2 = Sum(Mol(4, K_C3), Mol(4, K))
    eqZ = zser(F1) == zser(F2)
    eqG = gamma(F1) == gamma(F2)
    W[nm] = (eqZ, eqG)
    say("F1 = X^4/<(13)(24)> + X^4/A4 vs F2 = X.C3 + X^4/%s: Z equal %s, Gamma equal %s" % (nm, eqZ, eqG))
    if eqZ and eqG:
        for gnm, Gs in (("C4", Mol(4, K_C4)), ("V4", Mol(4, K_V)), ("E2.E2", Prod(E2, E2)), ("X^4/A4", Mol(4, K_A4))):
            d = padd(gamma(Cart(F1, Gs)), gamma(Cart(F2, Gs)), -1)
            dz = padd(zser(Cart(F1, Gs)), zser(Cart(F2, Gs)), -1)
            say("   x %s: Gamma diff %s, Z diff %s" % (gnm, d, dz))
            W[(nm, gnm)] = (d, dz)
check(any(v[0] and v[1] for k, v in W.items() if isinstance(k, str)), "explicit (Z,Gamma)-equal degree-4 pair")
check(any(isinstance(k, tuple) and v[0] for k, v in W.items()), "explicit Cartesian obstruction with equal (Z,Gamma)")
# Gamma-equal, Z-different pair in degree 3: X.E2 vs C3 + E3
check(gamma(XE2) == padd(gamma(C3), gamma(E3)) and zser(XE2) != padd(zser(C3), zser(E3)), "Gamma(X.E2) = Gamma(C3 + E3), Z differ")
dd = padd(gamma(Cart(XE2, C3)), gamma(Cart(Sum(C3, E3), C3)), -1)
say("Gamma(X.E2 x C3) - Gamma((C3+E3) x C3) =", dd)
check(dd != {}, "Cartesian obstruction in degree 3")
if MUT == "cart-product":
    check(gamma(Cart(XE2, C3)) == pmul(gamma(XE2), gamma(C3)), "mutated: Gamma(FxG) = Gamma_F Gamma_G")
K_d2 = grp([(1, 0, 2, 3), (0, 1, 3, 2)], 4)   # <(12),(34)>: E2.E2
K_t = grp([(1, 0, 2, 3)], 4)                  # <(12)>: X^2.E2
P1 = Sum(Mol(4, K_dbl), Mol(4, K_d2), Mol(4, K_d2))
P2 = Sum(Mol(4, K_t), Mol(4, K_t))
check(gamma(P1) == gamma(P2) and zser(P1) != zser(P2), "Gamma(E2(X^2) + 2 E2^2) = Gamma(2 X^2 E2), Z differ")
check(gamma(P1) == gamma(Sum(Comp(E2, Lst({2})), Prod(E2, E2), Prod(E2, E2))), "E2(X^2) + 2E2.E2 built by operations")
G2 = Sum(L2, L2)
dd = {k: v for k, v in padd(gamma(FComp(P1, G2)), gamma(FComp(P2, G2)), -1).items() if wt(k) == 2}
say("degree-2 part of Gamma(P1 box 2L2) - Gamma(P2 box 2L2) =", dd)
check(dd != {}, "functorial composition obstruction (explicit, degree 4 outer)")

# asymmetric rooted trees from Gamma_A = x1 . Gamma_E o Gamma_A, compared with the library's recorded sequence
M = 13
a = [0] * (M + 1)
a[1] = 1
for n in range(2, M + 1):
    # coefficient of x^{n-1} in exp(sum_k (-1)^{k+1} abar(x^k)/k), with abar known below n
    s_ = [Fraction(0)] * n
    for k in range(1, n):
        for j in range(1, n):
            if j * k < n:
                s_[j * k] += Fraction((-1) ** (k + 1), k) * a[j]
    e_ = [Fraction(0)] * n
    e_[0] = Fraction(1)
    for m in range(1, n):
        e_[m] = sum(Fraction(i, m) * s_[i] * e_[m - i] for i in range(1, m + 1))
    a[n] = e_[n - 1]
say("asymmetric rooted trees from Gamma (n=1..13):", [int(x) for x in a[1:]])
check([int(x) for x in a[1:]] == [1, 1, 1, 2, 3, 6, 12, 25, 52, 113, 247, 548, 1226], "asymmetric rooted trees match type-generation record")

say("checks: %d, failures: %d" % (CHECKS["n"], CHECKS["fail"]))
sys.exit(1 if CHECKS["fail"] else 0)
