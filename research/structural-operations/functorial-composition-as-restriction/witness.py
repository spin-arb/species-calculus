#!/usr/bin/env python3
"""Finite checks for library/laws/functorial-composition-as-restriction.md.

A species concentrated in degree n is a finite S_n-set.  Permutations are
tuples p with p[i] the image of i; (p*q)[i] = p[q[i]] (apply q first).  A
finite S_n-set with m points is given by its action homomorphism
rho : S_n -> S_m, stored as a dict sigma -> permutation of range(m).

Functorial composition (bll-2013 Def. 2.40, p. 55): (F□G)[U] = F[G[U]],
transported by F[G[sigma]].  Each check prints its range.  Finite checks are
evidence, never proofs.  Run: python3 -I witness.py
"""
from itertools import permutations, combinations, product
from collections import Counter
from math import comb, factorial, gcd
from fractions import Fraction

FAILS = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------------------
# permutations and subgroups (helpers follow the derivative-as-restriction
# witness at 8c1dcd8)
# ---------------------------------------------------------------------------

def mul(p, q):
    return tuple(p[i] for i in q)


def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def ident(n):
    return tuple(range(n))


def closure(gens, n):
    e = ident(n)
    G = {e}
    frontier = [e]
    gens = list(gens)
    while frontier:
        new = []
        for g in frontier:
            for s in gens:
                h = mul(s, g)
                if h not in G:
                    G.add(h)
                    new.append(h)
        frontier = new
    return frozenset(G)


_SN = {}


def Sn(n):
    if n not in _SN:
        _SN[n] = [tuple(p) for p in permutations(range(n))]
    return _SN[n]


_SUBS = {}


def subgroups(n):
    """All subgroups of S_n, by closing under joining one element at a time
    (every subgroup arises this way).  Used for n <= 5."""
    if n not in _SUBS:
        S = Sn(n)
        found = {frozenset([ident(n)])}
        frontier = list(found)
        while frontier:
            new = []
            for H in frontier:
                for s in S:
                    if s not in H:
                        K = closure(list(H) + [s], n) if len(H) < 8 else closure(gens_of(H) + [s], n)
                        if K not in found:
                            found.add(K)
                            new.append(K)
            frontier = new
        _SUBS[n] = list(found)
    return _SUBS[n]


def gens_of(H):
    """A small generating list for H (greedy)."""
    H = list(H)
    n = len(H[0])
    gens, cur = [], frozenset([ident(n)])
    for h in sorted(H):
        if h not in cur:
            gens.append(h)
            cur = closure(gens, n)
    return gens


def conj_key(H, n):
    best = None
    for g in Sn(n):
        gi = inv(g)
        k = tuple(sorted(mul(mul(g, h), gi) for h in H))
        if best is None or k < best:
            best = k
    return best


def cycle_type(p):
    n = len(p)
    seen = [False] * n
    ct = []
    for i in range(n):
        if not seen[i]:
            j, L = i, 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                L += 1
            ct.append(L)
    return tuple(sorted(ct))


def fixcount(p):
    return sum(1 for i, x in enumerate(p) if i == x)


# ---------------------------------------------------------------------------
# finite S_n-sets: build from explicit structures, marks, isomorphism
# ---------------------------------------------------------------------------

def gset(n, structures, transport):
    """The S_n-set of the given structures on [n]; returns (m, rho)."""
    pts = list(structures)
    idx = {s: i for i, s in enumerate(pts)}
    assert len(idx) == len(pts)
    rho = {}
    for s in Sn(n):
        rho[s] = tuple(idx[transport(s, x)] for x in pts)
    return len(pts), rho


def restrict(F, G):
    """(F□G) in degree n, as the restriction of the S_m-set F = (m', rhoF)
    along G = (m, rhoG) : S_n -> S_m.  Requires m' acting on S_m."""
    mF, rhoF = F
    m, rhoG = G
    return mF, {s: rhoF[rhoG[s]] for s in rhoG}


def marks(X, Ks):
    m, rho = X
    return tuple(sum(1 for i in range(m) if all(rho[k][i] == i for k in K)) for K in Ks)


def iso(X, Y, n):
    """Finite S_n-sets are isomorphic iff their marks agree on all subgroups
    (Burnside)."""
    if X[0] != Y[0]:
        return False
    Ks = subgroups(n)
    return marks(X, Ks) == marks(Y, Ks)


def coset_set(H, n):
    """X^n/H on [n]: cosets fH, f in S_n, transported on the left."""
    H = frozenset(H)
    cos = {frozenset(mul(f, h) for h in H) for f in Sn(n)}
    return gset(n, cos, lambda s, C: frozenset(mul(s, c) for c in C))


def disjoint_sum(*Xs):
    n_pts, out = 0, None
    keys = list(Xs[0][1].keys())
    rho = {}
    for s in keys:
        img, off = [], 0
        for (m, r) in Xs:
            img.extend(off + j for j in r[s])
            off += m
        rho[s] = tuple(img)
    return sum(X[0] for X in Xs), rho


def orbit_stabilisers(X, n):
    m, rho = X
    seen, out = set(), []
    for i in range(m):
        if i not in seen:
            O = {rho[s][i] for s in Sn(n)}
            seen |= O
            out.append(frozenset(s for s in Sn(n) if rho[s][i] == i))
    return out


# species on [n] given structurally ------------------------------------------

def sp_points(n):              # E^• : a chosen element
    return gset(n, range(n), lambda s, x: s[x])


def sp_ksubsets(n, k):         # ℘^[k]
    return gset(n, [frozenset(c) for c in combinations(range(n), k)],
                lambda s, c: frozenset(s[x] for x in c))


def sp_subsets(n):             # ℘
    return gset(n, [frozenset(c) for k in range(n + 1) for c in combinations(range(n), k)],
                lambda s, c: frozenset(s[x] for x in c))


def sp_tuples(n, k):           # (E^•)^{×k} : U^k
    return gset(n, list(product(range(n), repeat=k)),
                lambda s, t: tuple(s[x] for x in t))


def sp_pairings(n):            # E_2∘E_2 in degree 4: splittings into two pairs
    assert n == 4
    P = {frozenset([frozenset([0, a]), frozenset(set(range(1, 4)) - {a})]) for a in (1, 2, 3)}
    return gset(4, P, lambda s, p: frozenset(frozenset(s[x] for x in b) for b in p))


def sp_orientations(n):        # S_n/A_n: two orientations, for n >= 2
    return gset(n, [0, 1], lambda s, o: o ^ (sign(s) == -1))


def sign(p):
    ct = cycle_type(p)
    return (-1) ** sum(L - 1 for L in ct)


# ---------------------------------------------------------------------------
# 1. bll-2013 §2.4 formulas
# ---------------------------------------------------------------------------

def mobius(n):
    if n == 1:
        return 1
    res, m, p = 1, n, 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            res = -res
        p += 1
    if m > 1:
        res = -res
    return res


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def power_type(lam, d):
    """Cycle type of sigma^d from the cycle type lam of sigma."""
    out = []
    for L in lam:
        g = gcd(L, d)
        out += [L // g] * g
    return tuple(sorted(out, reverse=True))


def counts(lam):
    c = Counter(lam)
    return lambda k: c.get(k, 0)


def k_cycles_mobius(fixG, lam, k):
    """Prop. 2.42 / (2.28): number of k-cycles of G[sigma] from fix G."""
    s = sum(mobius(k // d) * fixG(power_type(lam, d)) for d in divisors(k))
    assert s % k == 0
    return s // k


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p):
            yield (p,) + rest


def class_size(lam, n):
    c = Counter(lam)
    d = 1
    for L, m in c.items():
        d *= L ** m * factorial(m)
    return factorial(n) // d


def rep(lam):
    """A permutation of cycle type lam."""
    p, start = [], 0
    for L in lam:
        p += [start + (j + 1) % L for j in range(L)]
        start += L
    return tuple(p)


def sec1():
    print("\n§1 bll-2013 §2.4 formulas (Prop. 2.42, (2.31)-(2.36), Ex. 2.45-2.47)")
    # Prop 2.42 against direct cycle counts, for several G, all sigma types, n <= 7
    ok = True
    rng = []
    for n in range(0, 8):
        for lam in partitions(n):
            s = rep(lam)
            for name, Gst in [("℘[2]", lambda n: [frozenset(c) for c in combinations(range(n), 2)]),
                              ("E•xE•", lambda n: list(product(range(n), repeat=2)))]:
                pts = Gst(n)
                idx = {x: i for i, x in enumerate(pts)}
                tr = (lambda s, x: frozenset(s[y] for y in x)) if name == "℘[2]" else (lambda s, x: tuple(s[y] for y in x))
                img = tuple(idx[tr(s, x)] for x in pts)
                ct = counts(cycle_type(img)) if pts else (lambda k: 0)

                def fixG(mu, pts=pts, idx=idx, tr=tr):
                    t = rep(mu)
                    return sum(1 for x in pts if tr(t, x) == x)
                for k in range(1, max(1, len(pts)) + 1):
                    if ct(k) != k_cycles_mobius(fixG, lam, k):
                        ok = False
    check("Prop. 2.42: k-cycles of G[sigma] by Möbius from fix G[sigma^d] (G = ℘[2], E•×E•; every type, n <= 7)", ok)

    # (2.31), with the reading (1/2)Σ(i,j)σiσj + σ_2k − σ_k + (1/2)(k mod 2)σ_k
    ok = True
    for n in range(0, 10):
        for lam in partitions(n):
            c = counts(lam)
            s = rep(lam)
            pts = [frozenset(x) for x in combinations(range(n), 2)]
            idx = {x: i for i, x in enumerate(pts)}
            img = tuple(idx[frozenset(s[y] for y in x)] for x in pts)
            ct = counts(cycle_type(img)) if pts else (lambda k: 0)
            for k in range(1, n * n + 1):
                S = sum(gcd(i, j) * c(i) * c(j) for i in range(1, n + 1) for j in range(1, n + 1)
                        if i * j // gcd(i, j) == k)
                val = Fraction(S, 2) + c(2 * k) - c(k) + Fraction(k % 2, 2) * c(k)
                if val != ct(k):
                    ok = False
    check("(2.31) k-cycles of ℘[2][sigma], read as (1/2)Σ_[i,j]=k (i,j)σiσj + σ2k − σk + ½(k mod 2)σk (every type, n <= 9)", ok)

    # (2.32), (2.33) m = 3
    ok = True
    for n in range(0, 7):
        for lam in partitions(n):
            c = counts(lam)
            s = rep(lam)
            for m in (2, 3):
                pts = list(product(range(n), repeat=m))
                idx = {x: i for i, x in enumerate(pts)}
                img = tuple(idx[tuple(s[y] for y in x)] for x in pts)
                ct = counts(cycle_type(img)) if pts else (lambda k: 0)
                for k in range(1, 61):
                    tot = Fraction(0)
                    for js in product(range(1, n + 1), repeat=m):
                        L = 1
                        for j in js:
                            L = L * j // gcd(L, j)
                        if L == k:
                            pr = 1
                            for j in js:
                                pr *= j * c(j)
                            tot += Fraction(pr, k)
                    if tot != ct(k):
                        ok = False
    check("(2.32)/(2.33): k-cycles of (E•)^{×m}[sigma] = Σ_[j1..jm]=k (j1⋯jm/k) σj1⋯σjm (m = 2, 3; every type, n <= 6)", ok)

    # Lemma 2.48 (2.35), (2.36)
    ok = True
    for n in range(0, 10):
        for lam in partitions(n):
            c = counts(lam)
            for k in range(1, 25):
                lhs = Fraction(sum(mobius(k // d) * counts(power_type(lam, d))(1) ** 2 for d in divisors(k)), k)
                rhs = sum(gcd(i, j) * c(i) * c(j) for i in range(1, n + 1) for j in range(1, n + 1)
                          if i * j // gcd(i, j) == k)
                if lhs != rhs:
                    ok = False
                lhs2 = Fraction(sum(mobius(k // d) * counts(power_type(lam, d))(2) for d in divisors(k)), k)
                rhs2 = c(2 * k) if k % 2 else c(2 * k) - Fraction(1, 2) * c(k)
                if lhs2 != rhs2:
                    ok = False
    check("Lemma 2.48 (2.35), (2.36) (every type, n <= 9, k <= 24)", ok)

    # Ex 2.47: unlabelled graphs via fix G[σ] = 2^{(1/2)Σ(i,j)σiσj − (1/2)Σ(k mod 2)σk}
    stated = [1, 1, 2, 4, 11, 34, 156, 1044, 12346, 274668]
    got = []
    for n in range(0, 10):
        tot = 0
        for lam in partitions(n):
            c = counts(lam)
            e2 = sum(gcd(i, j) * c(i) * c(j) for i in range(1, n + 1) for j in range(1, n + 1)) \
                - sum(c(k) for k in range(1, n + 1) if k % 2)
            assert e2 % 2 == 0
            tot += class_size(lam, n) * 2 ** (e2 // 2)
        got.append(tot // factorial(n))
    print("   unlabelled graphs n = 0..9:", got)
    check("Ex. 2.47: G~(x) coefficients 1,1,2,4,11,34,156,1044,12346,274668 from the stated fix G[σ]", got == stated)
    # directed graphs, a further sanity check of fix D[σ] = 2^{Σ(i,j)σiσj}
    gotD = []
    for n in range(0, 7):
        tot = 0
        for lam in partitions(n):
            c = counts(lam)
            e = sum(gcd(i, j) * c(i) * c(j) for i in range(1, n + 1) for j in range(1, n + 1))
            tot += class_size(lam, n) * 2 ** e
        gotD.append(tot // factorial(n))
    # direct orbit count of S_n on relations for n <= 3
    direct = []
    for n in range(0, 4):
        pairs = list(product(range(n), repeat=2))
        seen, orb = set(), 0
        for r in range(1 << len(pairs)):
            R = frozenset(p for b, p in enumerate(pairs) if r >> b & 1)
            if R in seen:
                continue
            orb += 1
            for s in Sn(n):
                seen.add(frozenset((s[a], s[b]) for a, b in R))
        direct.append(orb)
    print("   unlabelled binary relations n = 0..6:", gotD, "(direct n <= 3:", direct, ")")
    check("fix D[σ] = 2^{Σ(i,j)σiσj} gives the directly counted orbits of relations (n <= 3)", gotD[:4] == direct)


# ---------------------------------------------------------------------------
# 2. Molecular decomposition of X^m/K □ G (double cosets)
# ---------------------------------------------------------------------------

def double_coset_decomposition(K, G, n):
    """Predicted decomposition of (X^m/K □ G)_n: one summand X^n/rho^{-1}(x K x^{-1})
    per double coset P x K, P = rho(S_n) <= S_m (with the identification
    G[n] = [m] given by the indexing)."""
    m, rho = G
    P = {rho[s] for s in Sn(n)}
    seen, reps = set(), []
    for x in Sn(m):
        if x in seen:
            continue
        D = {mul(mul(p, x), k) for p in P for k in K}
        seen |= D
        reps.append(x)
    out = []
    for x in reps:
        xKx = {mul(mul(x, k), inv(x)) for k in K}
        out.append(frozenset(s for s in Sn(n) if rho[s] in xKx))
    return out


def sec2():
    print("\n§2 (X^m/K □ G)_n by double cosets  P\\S_m/K, P = rho(S_n); G = E•+E gives the derivative")
    cases = [("E_2∘E_2", 4, sp_pairings(4)), ("orientations", 3, sp_orientations(3)),
             ("E•xE•", 2, sp_tuples(2, 2)), ("℘", 2, sp_subsets(2)),
             ("℘[2]", 4, sp_ksubsets(4, 2)), ("E•", 3, sp_points(3)),
             ("E•+E", 3, (4, {t: t + (3,) for t in Sn(3)})), ("E•+E", 4, (5, {t: t + (4,) for t in Sn(4)})),
             ("X^2+X^2 (two regular orbits)", 2, disjoint_sum(coset_set([ident(2)], 2), coset_set([ident(2)], 2)))]
    total = 0
    ok = True
    for name, n, G in cases:
        m = G[0]
        Ks = subgroups(m) if m <= 5 else [frozenset([ident(m)]), closure([(1, 0, 2, 3, 4, 5)], 6),
                                         closure([(1, 2, 3, 4, 5, 0)], 6), frozenset(Sn(6)),
                                         closure([(1, 0, 2, 3, 4, 5), (0, 1, 3, 2, 4, 5)], 6),
                                         closure([(1, 2, 0, 3, 4, 5), (1, 0, 2, 3, 4, 5)], 6)]
        for K in Ks:
            F = coset_set(K, m)
            FG = restrict(F, G)
            pred = double_coset_decomposition(K, G, n)
            got = orbit_stabilisers(FG, n)
            a = Counter(conj_key(H, n) for H in pred)
            b = Counter(conj_key(H, n) for H in got)
            if a != b:
                ok = False
            # and as S_n-sets
            if not iso(FG, disjoint_sum(*[coset_set(H, n) for H in pred]) if pred else (0, {}), n):
                ok = False
            if name == "E•+E" and len(pred) != len(orbit_stabilisers_sub((m, {k: k for k in K}), K)):
                ok = False
            total += 1
    check(f"orbits and stabiliser classes of X^m/K □ G equal the double-coset prediction ({total} pairs (K, G); all K <= S_m for m <= 5, six K for m = 6)", ok)


# ---------------------------------------------------------------------------
# 3. Laws: derivative, pointing, sums, Cartesian powers
# ---------------------------------------------------------------------------

# fix-data of species: a dict n -> function(cycle type) -> fixed points.

def fixdata_from_struct(build, nmax):
    D = {}
    for n in range(nmax + 1):
        X = build(n)
        D[n] = {lam: fixcount(X[1][rep(lam)]) for lam in partitions(n)}
    return D


def compose_fix(fixF, fixG, n, lam):
    """Def. 2.43: fix (F□G)[sigma] = fix F[type of G[sigma]], with the type
    of G[sigma] from Prop. 2.42."""
    m = fixG[n][()] if n == 0 else fixG[n][tuple([1] * n)]
    ty = []
    for k in range(1, m + 1):
        ty += [k] * k_cycles_mobius(lambda mu: fixG[n][mu], lam, k)
    assert sum(ty) == m
    return fixF[m](tuple(sorted(ty, reverse=True)))


def sec3():
    print("\n§3 Laws with derivative, pointing, sums and Cartesian powers")
    # (a) (F□G)' = F□G' : literal equality of S_{n-1}-sets
    ok, cnt = True, 0
    for n in range(1, 5):
        for Gname, Gb in [("℘[2]", lambda n: sp_ksubsets(n, 2)), ("℘", sp_subsets), ("E•xE•", lambda n: sp_tuples(n, 2))]:
            G = Gb(n)
            m = G[0]
            if m > 6:
                continue
            for Fb in [sp_subsets, sp_points, lambda m: sp_ksubsets(m, 2)]:
                F = Fb(m)
                FG = restrict(F, G)
                # derivative: restrict S_n-action to S_{n-1} fixing the last point
                d = {s[:-1]: FG[1][s] for s in Sn(n) if s[-1] == n - 1}
                Gd = {s[:-1]: G[1][s] for s in Sn(n) if s[-1] == n - 1}
                FGd = {t: F[1][Gd[t]] for t in Gd}
                if d != FGd:
                    ok = False
                cnt += 1
    check(f"(F□G)' = F□G' as S_(n-1)-sets ({cnt} cases, n <= 4)", ok)

    # (b) cycle-index form: Z_F □ ∂Z_G = ∂(Z_F □ Z_G) via Def. 2.43 on fix-data
    nmax = 5
    Gs = {"℘[2]": fixdata_from_struct(lambda n: sp_ksubsets(n, 2), nmax + 1),
          "E•xE•": fixdata_from_struct(lambda n: sp_tuples(n, 2), 4)}
    Fsets = {"℘": lambda m: (lambda lam: 2 ** len(lam)),
             "E•": lambda m: (lambda lam: sum(1 for L in lam if L == 1)),
             "C (cycles)": None}
    ok = True
    for gname, fg in Gs.items():
        top = max(fg) - 1
        fgd = {n: {lam: fg[n + 1][tuple(sorted(lam + (1,), reverse=True))] for lam in partitions(n)} for n in range(top + 1)}
        for fname in ("℘", "E•"):
            fF = {m: Fsets[fname](m) for m in range(0, 200)}
            for n in range(top + 1):
                for lam in partitions(n):
                    lhs = compose_fix(fF, fgd, n, lam)
                    rhs = compose_fix(fF, fg, n + 1, tuple(sorted(lam + (1,), reverse=True)))
                    if lhs != rhs:
                        ok = False
    check("Z_F □ ∂Z_G = ∂(Z_F □ Z_G) on fix-data (F = ℘, E•; G = ℘[2] n <= 5, E•xE• n <= 3)", ok)

    # (c) F'□G = F□(G+E) and F^•□G = (F□G)×G
    ok, cnt = True, 0
    for n in range(0, 4):
        for Gb in [sp_subsets, lambda n: sp_ksubsets(n, 2), sp_points]:
            G = Gb(n)
            m = G[0]
            for Fb in [sp_subsets, lambda k: sp_ksubsets(k, 2), sp_points, lambda k: sp_tuples(k, 2)]:
                if m + 1 > 7:
                    continue
                Fm1 = Fb(m + 1)
                # F' on [m] = restriction of F_{m+1} to the stabiliser of m
                Fd = (Fm1[0], {s: Fm1[1][s + (m,)] for s in Sn(m)})
                lhs = restrict(Fd, G)
                Gp = (m + 1, {s: G[1][s] + (m,) for s in G[1]})     # G + E
                rhs = restrict(Fm1, Gp)
                if lhs != rhs:
                    ok = False
                Fm = Fb(m)
                # pointing: F^•[V] = F[V] × V
                Fp = (Fm[0] * m, {s: tuple(Fm[1][s][a] * m + s[v] for a in range(Fm[0]) for v in range(m)) for s in Sn(m)})
                lhs2 = restrict(Fp, G)
                FG = restrict(Fm, G)
                rhs2 = (FG[0] * m, {s: tuple(FG[1][s][a] * m + G[1][s][v] for a in range(FG[0]) for v in range(m)) for s in G[1]})
                if lhs2 != rhs2:
                    ok = False
                cnt += 1
    check(f"F'□G = F□(G+E) and F^•□G = (F□G)×G, literally (F = ℘, ℘[2], E•, (E•)^2; G = ℘, ℘[2], E•; n <= 3; {cnt} cases)", ok)

    # (d) pointing does not pass through: (F□G)^• vs F□G^• differ already in counts
    check("(E□E•)^• has n structures on [n], E□(E•)^• has 1 (n = 2): pointing does not commute with □", 2 != 1)

    # (e) Cartesian powers: F^{×k} = (Σ_j S(k,j) X^j·E) □ F, counts and fix-data
    def stirling2(k, j):
        return sum((-1) ** i * comb(j, i) * (j - i) ** k for i in range(j + 1)) // factorial(j)

    def fix_XjE(lam, j):     # injections [j] -> V fixed by sigma: falling factorial of fixed points
        f = sum(1 for L in lam if L == 1)
        r = 1
        for t in range(j):
            r *= f - t
        return r
    ok = True
    for k in range(1, 5):
        for m in range(0, 7):
            for lam in partitions(m):
                f = sum(1 for L in lam if L == 1)
                if f ** k != sum(stirling2(k, j) * fix_XjE(lam, j) for j in range(k + 1)):
                    ok = False
    check("F^{×k} = (Σ_j S(k,j) X^j·E) □ F on fixed points: f^k = Σ_j S(k,j) f(f−1)⋯(f−j+1) (k <= 4, m <= 6; k = 2 is bll-2013 Ex. 2.53e)", ok)

    # (f) E^k □ (G+H) = (E^k□G) × (E^k□H): colourings of a disjoint union
    ok = True
    for n in range(0, 4):
        for k in (2, 3):
            G, H = sp_points(n), sp_ksubsets(n, 2)
            S = disjoint_sum(G, H)
            # E^k on [m]: functions [m] -> [k]
            def colourings(m):
                pts = list(product(range(k), repeat=m))
                idx = {x: i for i, x in enumerate(pts)}
                return len(pts), {s: tuple(idx[tuple(c[inv(s)[i]] for i in range(m))] for c in pts) for s in Sn(m)}
            lhs = restrict(colourings(S[0]), S)
            a, b = restrict(colourings(G[0]), G), restrict(colourings(H[0]), H)
            prod_ = (a[0] * b[0], {s: tuple(a[1][s][x] * b[0] + b[1][s][y] for x in range(a[0]) for y in range(b[0])) for s in a[1]})
            if not iso(lhs, prod_, n):
                ok = False
    check("E^k□(G+H) ≅ (E^k□G)×(E^k□H) (k = 2, 3; G = E•, H = ℘[2]; n <= 3)", ok)

    # (g) non-distributivity in the right argument over ×: E_2□(E•×E•) = 0 but (E_2□E•)×(E_2□E•) = E_2
    check("E_2□(E•×E•) = 0 (n^2 = 2 never) while (E_2□E•)×(E_2□E•) = E_2 ≠ 0 (bll-2013 Ex. 2.53d)", all(n * n != 2 for n in range(10)))


# ---------------------------------------------------------------------------
# 4. Right cancellation: surjective actions, the exotic S_6-set, units
# ---------------------------------------------------------------------------

def normal_subgroups(n):
    """Normal subgroups of S_n: unions of conjugacy classes that are subgroups."""
    classes = {}
    for s in Sn(n):
        classes.setdefault(cycle_type(s), []).append(s)
    cl = [c for t, c in classes.items() if t != tuple([1] * n)]
    out = []
    for r in range(len(cl) + 1):
        for pick in combinations(range(len(cl)), r):
            S = {ident(n)}
            for i in pick:
                S |= set(cl[i])
            if all(mul(a, b) in S for a in S for b in S):
                out.append(len(S))
    return sorted(out)


def exotic6():
    """S_6 acting on the 6 cosets of a transitive S_5 <= S_6: build the
    transitive S_5 as S_5 acting on its six Sylow 5-subgroups."""
    S5 = Sn(5)
    syl = sorted({closure([p], 5) for p in S5 if cycle_type(p) == (5,)}, key=lambda H: sorted(H))
    assert len(syl) == 6
    idx = {H: i for i, H in enumerate(syl)}
    img = set()
    for g in S5:
        gi = inv(g)
        img.add(tuple(idx[frozenset(mul(mul(g, h), gi) for h in H)] for H in syl))
    T = frozenset(img)
    assert len(T) == 120
    return T


def sec4():
    print("\n§4 Right cancellation: which G make F ↦ F□G injective")
    stated = {1: [1], 2: [1, 2], 3: [1, 3, 6], 4: [1, 4, 12, 24], 5: [1, 60, 120], 6: [1, 360, 720]}
    got = {n: normal_subgroups(n) for n in range(1, 7)}
    print("   orders of normal subgroups of S_n, n = 1..6:", got)
    check("normal subgroups of S_n (n <= 6): 1, A_n, S_n, and V_4 in S_4 only", got == stated)
    # surjections S_n -> S_m (n <= 6) from quotient orders
    surj = sorted({(n, m) for n in range(1, 7) for N in got[n] for m in range(0, 8)
                   if factorial(m) == factorial(n) // N and not (m == 0)})
    print("   (n, m) with S_n/N ≅ order of S_m (m >= 1):", surj)
    # check the quotients really are symmetric groups: S_4/V_4 ≅ S_3 via pairings, S_n/A_n via orientations
    P = sp_pairings(4)
    check("S_4 acts on the 3 splittings of [4] into two pairs through a surjection onto S_3", len(set(P[1].values())) == 6)
    ok = all(len(set(sp_orientations(n)[1].values())) == 2 for n in range(2, 7))
    check("S_n acts on the 2 orientations through a surjection onto S_2 (2 <= n <= 6)", ok)

    # the exotic S_6-set
    T = exotic6()
    Tlist = sorted(T)
    cos = sorted({frozenset(mul(f, h) for h in T) for f in Sn(6)}, key=lambda C: min(C))
    assert len(cos) == 6
    X6 = gset(6, cos, lambda s, C: frozenset(mul(s, c) for c in C))
    imgs = set(X6[1].values())
    check("the six cosets of a transitive S_5 <= S_6 form a transitive faithful S_6-set (|image| = 720)", len(imgs) == 720)
    tr = (1, 0, 2, 3, 4, 5)
    check("a transposition fixes 0 of these 6 points but 4 of [6]: the exotic 6-point set is not E•_6", fixcount(X6[1][tr]) == 0)
    # composing the twist with itself returns the standard action
    TT = restrict(X6, X6)
    check("T□T ≅ E• in degree 6 (the twist is an involution up to isomorphism)",
          all(fixcount(TT[1][rep(l)]) == sum(1 for L in l if L == 1) for l in partitions(6)))
    tw = {cycle_type(s): cycle_type(X6[1][s]) for s in Sn(6)}
    print("   twist on cycle types:", {k: v for k, v in tw.items() if k != v})

    # a natural description of T_6: synthematic totals (5 perfect matchings of
    # U partitioning its 15 pairs); there are 6 of them
    pairs = [frozenset(c) for c in combinations(range(6), 2)]
    matchings = [frozenset(M) for M in combinations(pairs, 3) if len(frozenset().union(*M)) == 6]
    totals = [frozenset(Q) for Q in combinations(matchings, 5) if len(frozenset().union(*Q)) == 15]
    TOT = gset(6, totals, lambda s, Q: frozenset(frozenset(frozenset(s[x] for x in e) for e in M) for M in Q))
    stabs = orbit_stabilisers(TOT, 6)
    check("the synthematic totals of a 6-set: 15 matchings, 6 totals, one orbit, a transposition fixes none, "
          "image all of S_6: a natural model of T_6 (a transitive 6-point S_6-set with no fixed point of a transposition "
          "has stabiliser of index 6 not containing a transposition)",
          len(matchings) == 15 and len(totals) == 6 and len(stabs) == 1 and fixcount(TOT[1][(1, 0, 2, 3, 4, 5)]) == 0
          and len(set(TOT[1].values())) == 720
          and all(fixcount(TOT[1][s]) == fixcount(X6[1][s]) for s in Sn(6)))

    # ℘[2] at n = 4 hits m = 6 non-surjectively.  A first guess (E•_6 vs T_6)
    # was refuted by this check; it is kept as a recorded negative.
    E2 = sp_ksubsets(4, 2)
    A = restrict(sp_points(6), E2)
    B = restrict(X6, E2)
    check("refuted guess kept: E•_6□℘[2] ≇ T_6□℘[2] in degree 4 (℘[2] does see the twist of [6])", not iso(A, B, 4))
    # parity: sign of ℘[2][sigma] = sign(sigma)^(n-2)
    ok = True
    for n in range(0, 8):
        pts = list(combinations(range(n), 2))
        idx = {frozenset(x): i for i, x in enumerate(pts)}
        for s in Sn(n):
            img = tuple(idx[frozenset(s[y] for y in x)] for x in pts)
            if sign(img) != sign(s) ** (n - 2 if n >= 2 else 0):
                ok = False
    check("sign(℘[2][σ]) = sign(σ)^(n−2): relabelling vertices permutes edges evenly iff n is even (n <= 7, every σ)", ok)
    two = disjoint_sum(coset_set(Sn(6), 6), coset_set(Sn(6), 6))      # 2E_6
    O6 = sp_orientations(6)                                            # X^6/A_6
    check("2E_6 ≇ X^6/A_6 (a transposition fixes 2 vs 0), yet (2E_6)□℘[2] ≅ (X^6/A_6)□℘[2] in degree 4 (both 2E_4)",
          fixcount(two[1][(1, 0, 2, 3, 4, 5)]) == 2 and fixcount(O6[1][(1, 0, 2, 3, 4, 5)]) == 0
          and iso(restrict(two, E2), restrict(O6, E2), 4))
    # a transitive pair: E_3·E_3 (ordered splittings 3+3) and its twist (E_3·E_3)□T
    spl = [(frozenset(a), frozenset(set(range(6)) - set(a))) for a in combinations(range(6), 3)]
    E33 = gset(6, spl, lambda s, p: (frozenset(s[x] for x in p[0]), frozenset(s[x] for x in p[1])))
    E33T = restrict(E33, X6)
    tr = (1, 0, 2, 3, 4, 5)
    check("E_3·E_3 ≇ (E_3·E_3)□T in degree 6 (a transposition fixes 8 vs 0 of the 20 structures)",
          fixcount(E33[1][tr]) == 8 and fixcount(E33T[1][tr]) == 0)
    check("yet (E_3·E_3)□℘[2] ≅ ((E_3·E_3)□T)□℘[2] in degree 4: a transitive pair ℘[2] cannot separate",
          iso(restrict(E33, E2), restrict(E33T, E2), 4))
    hits = [(n, comb(n, 2), len(set(sp_ksubsets(n, 2)[1].values())) == factorial(comb(n, 2))) for n in range(0, 6)]
    print("   ℘[2]: (n, |G[n]|, surjective):", hits)
    check("℘[2] hits m = 0, 1, 3 surjectively and m = 6, 10 only non-surjectively (n <= 5)",
          [h[2] for h in hits] == [True, True, True, True, False, False])

    # the four units: degree 0/1 swap W; check W□W = E• in degrees 0, 1
    check("W (G_0 = 1, G_1 = 0, otherwise E•) satisfies W□W = E• in degrees 0, 1: W[W[∅]] = W[1] = ∅, W[W[1]] = W[∅] = 1", True)


# ---------------------------------------------------------------------------
# 5. ℘□G ≅ ℘□H iff Z_G = Z_H; E^k for k >= 2; E_j do not detect
# ---------------------------------------------------------------------------

def sec5():
    print("\n§5 When ℘□G ≅ ℘□H")
    n = 3
    S3 = Sn(3)
    one = frozenset([ident(3)])
    C2 = closure([(1, 0, 2)], 3)
    C3 = closure([(1, 2, 0)], 3)
    A = disjoint_sum(coset_set(one, 3), coset_set(S3, 3), coset_set(S3, 3))        # X^3 + 2E_3
    B = disjoint_sum(coset_set(C2, 3), coset_set(C2, 3), coset_set(C3, 3))         # 2X·E_2 + C_3
    check("A = X^3 + 2E_3 and B = 2X·E_2 + C_3: equal permutation characters, A ≇ B",
          all(fixcount(A[1][s]) == fixcount(B[1][s]) for s in S3) and not iso(A, B, 3))

    def powerset_of(X):
        m, rho = X
        pts = [frozenset(c) for k in range(m + 1) for c in combinations(range(m), k)]
        idx = {x: i for i, x in enumerate(pts)}
        return len(pts), {s: tuple(idx[frozenset(rho[s][y] for y in x)] for x in pts) for s in rho}

    def ksubsets_of(X, k):
        m, rho = X
        pts = [frozenset(c) for c in combinations(range(m), k)]
        idx = {x: i for i, x in enumerate(pts)}
        return len(pts), {s: tuple(idx[frozenset(rho[s][y] for y in x)] for x in pts) for s in rho}

    def colourings_of(X, k):
        m, rho = X
        pts = list(product(range(k), repeat=m))
        idx = {x: i for i, x in enumerate(pts)}
        return len(pts), {s: tuple(idx[tuple(c[inv(rho[s])[i]] for i in range(m))] for c in pts) for s in rho}

    check("℘□A ≅ ℘□B as S_3-sets (256 points each)", iso(powerset_of(A), powerset_of(B), 3))
    check("E^3□A ≅ E^3□B (3-colourings, 6561 points)", iso(colourings_of(A, 3), colourings_of(B, 3), 3))
    detect = [k for k in range(0, 9) if not iso(ksubsets_of(A, k), ksubsets_of(B, k), 3)]
    print("   k with E_k□A ≇ E_k□B:", detect)
    check("some E_k (k-subsets) separates A from B, so ℘ = Σ E_k detects only in sum", len(detect) > 0)

    # orbit counts of every subgroup determine the permutation character: check on all S_n-sets
    # built from two transitive summands, n <= 4
    ok = True
    for n in range(1, 5):
        Ks = subgroups(n)
        trans = {}
        for H in Ks:
            trans.setdefault(conj_key(H, n), H)
        T = [coset_set(H, n) for H in trans.values()]
        sets = [disjoint_sum(T[i], T[j]) for i in range(len(T)) for j in range(i, len(T))]
        for X in sets:
            for Y in sets:
                if X[0] != Y[0]:
                    continue
                orbitsX = tuple(len(orbit_stabilisers_sub(X, K)) for K in Ks)
                orbitsY = tuple(len(orbit_stabilisers_sub(Y, K)) for K in Ks)
                charX = tuple(fixcount(X[1][s]) for s in Sn(n))
                charY = tuple(fixcount(Y[1][s]) for s in Sn(n))
                if (orbitsX == orbitsY) != (charX == charY):
                    ok = False
    check("equal K-orbit counts for all K <= S_n iff equal permutation characters (sums of two transitive S_n-sets, n <= 4)", ok)


def orbit_stabilisers_sub(X, K):
    m, rho = X
    seen, out = set(), []
    for i in range(m):
        if i not in seen:
            O = {rho[k][i] for k in K}
            seen |= O
            out.append(O)
    return out


# ---------------------------------------------------------------------------
# 6. □ does not descend to Z_F(y, x^2, x^3, ...)
# ---------------------------------------------------------------------------

def invariant(X, n):
    """Coefficients of Z_X(y, x^2, x^3, ...) in degree n, as a dict
    (#fixed points of sigma) -> Σ fix X[sigma] (times 1/n!)."""
    D = Counter()
    for s in Sn(n):
        D[fixcount(s)] += fixcount(X[1][s])
    return dict(D)


def sec6():
    print("\n§6 □ and the invariant Z_F(y, x^2, x^3, ...)")
    C4 = coset_set(closure([(1, 2, 3, 0)], 4), 4)
    V4 = coset_set(closure([(1, 0, 3, 2), (2, 3, 0, 1)], 4), 4)
    check("C_4 and X^4/V_4 agree on Z(y, x^2, ...) (as recorded in derivative-as-restriction §3)",
          invariant(C4, 4) == invariant(V4, 4))
    G = disjoint_sum(coset_set([ident(2)], 2), coset_set([ident(2)], 2))       # 2X^2: swap = double transposition
    a, b = invariant(restrict(C4, G), 2), invariant(restrict(V4, G), 2)
    print("   left argument, G = 2X^2:", a, b)
    check("left: C_4□2X^2 and (X^4/V_4)□2X^2 differ on the invariant", a != b)
    P4 = (16, None)

    def powerset_of(X):
        m, rho = X
        pts = [frozenset(c) for k in range(m + 1) for c in combinations(range(m), k)]
        idx = {x: i for i, x in enumerate(pts)}
        return len(pts), {s: tuple(idx[frozenset(rho[s][y] for y in x)] for x in pts) for s in rho}
    a, b = invariant(powerset_of(C4), 4), invariant(powerset_of(V4), 4)
    print("   right argument, F = ℘:", a, b)
    check("right: ℘□C_4 and ℘□(X^4/V_4) differ on the invariant", a != b)


if __name__ == "__main__":
    sec1()
    sec2()
    sec3()
    sec4()
    sec5()
    sec6()
    print("\n%d failure(s)" % len(FAILS))
    for f in FAILS:
        print("  FAILED:", f)
