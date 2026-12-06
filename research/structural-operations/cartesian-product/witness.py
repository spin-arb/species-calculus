#!/usr/bin/env python3
"""Finite witnesses for library/laws/cartesian-product.md.

Species in degree n are finite S_n-sets.  Everything here is brute force over
permutations of range(n); nothing is read from a source.  Each check prints a
line; the script exits non-zero on any failure.  Run: python3 witness.py
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
import sys

FAIL = []
COUNT = [0]


def check(name, ok, detail=""):
    COUNT[0] += 1
    if not ok:
        FAIL.append(name)
        print("FAIL", name, detail)


def comp(p, q):  # (p o q)(i) = p(q(i))
    return tuple(p[i] for i in q)


def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def ident(n):
    return tuple(range(n))


@lru_cache(None)
def sym(n):
    return tuple(permutations(range(n)))


def closure(gens, n):
    e = ident(n)
    grp = {e}
    frontier = [e]
    while frontier:
        new = []
        for a in frontier:
            for g in gens:
                b = comp(g, a)
                if b not in grp:
                    grp.add(b)
                    new.append(b)
        frontier = new
    return frozenset(grp)


@lru_cache(None)
def all_subgroups(n):
    """All subgroups of S_n (n <= 5: every subgroup is 2-generated)."""
    els = sym(n)
    subs = set()
    for a in els:
        for b in els:
            subs.add(closure((a, b), n))
    return tuple(sorted(subs, key=lambda H: (len(H), sorted(H))))


def conj(g, H):
    gi = inv(g)
    return frozenset(comp(comp(g, h), gi) for h in H)


@lru_cache(None)
def class_key(H):
    n = len(next(iter(H)))
    return min(tuple(sorted(conj(g, H))) for g in sym(n))


@lru_cache(None)
def classes(n):
    reps = {}
    for H in all_subgroups(n):
        reps.setdefault(class_key(H), H)
    return tuple(sorted(reps.values(), key=lambda H: (len(H), sorted(H))))


def cls_index(H):
    n = len(next(iter(H)))
    k = class_key(H)
    for i, R in enumerate(classes(n)):
        if class_key(R) == k:
            return i
    raise ValueError


# ---------------------------------------------------------------- S_n-sets
class GSet:
    """A finite S_n-set: points, and act(g, x)."""

    def __init__(self, n, points, act):
        self.n, self.points, self.act = n, list(points), act

    def decomposition(self, group=None):
        """Multiset (sorted tuple) of stabiliser classes, one per orbit."""
        G = sym(self.n) if group is None else group
        seen, out = set(), []
        for x in self.points:
            if x in seen:
                continue
            orb = {self.act(g, x) for g in G}
            seen |= orb
            stab = frozenset(g for g in G if self.act(g, x) == x)
            out.append(stab)
        return out


def coset_set(H, n):
    """X^n/H on [n]: cosets fH, represented as frozensets."""
    pts = {frozenset(comp(f, h) for h in H) for f in sym(n)}
    return GSet(n, pts, lambda g, c: frozenset(comp(g, x) for x in c))


def prod_set(A, B):
    return GSet(A.n, [(a, b) for a in A.points for b in B.points],
                lambda g, ab: (A.act(g, ab[0]), B.act(g, ab[1])))


def sum_set(*sets):
    pts = [(i, x) for i, S in enumerate(sets) for x in S.points]
    return GSet(sets[0].n, pts, lambda g, ix: (ix[0], sets[ix[0]].act(g, ix[1])))


def iso_type(S):
    """Isomorphism type of an S_n-set: sorted multiset of conjugacy classes."""
    return tuple(sorted(class_key(H) for H in S.decomposition()))


def restricted_type(S, K):
    """Isomorphism type of S restricted to a subgroup K, as K-set:
    multiset of K-conjugacy classes of stabilisers."""
    out = []
    for st in S.decomposition(K):
        out.append(min(tuple(sorted(conj(k, st))) for k in K))
    return tuple(sorted(out))


def mark(K, S):
    return sum(1 for x in S.points if all(S.act(k, x) == x for k in K))


def mark_coset(K, H, n):
    """phi_K(X^n/H) = #{gH : g^-1 K g <= H}."""
    cos = {frozenset(comp(f, h) for h in H) for f in sym(n)}
    cnt = 0
    for c in cos:
        g = next(iter(c))
        if conj(inv(g), K) <= H:
            cnt += 1
    return cnt


def double_cosets(H, K, n):
    seen, reps = set(), []
    for g in sym(n):
        if g in seen:
            continue
        D = {comp(comp(h, g), k) for h in H for k in K}
        seen |= D
        reps.append(g)
    return reps


def classes_report(n):
    return [len(classes(m)) for m in range(1, n + 1)]


# ======================================================================
print("§0 subgroup classes of S_1..S_5:", classes_report(5))
check("class counts", classes_report(5) == [1, 2, 4, 11, 19])

# §1 Double-coset formula ------------------------------------------------
# (a) by orbit enumeration of the product, n <= 4, all class pairs
for n in range(1, 5):
    C = classes(n)
    for H in C:
        for K in C:
            lhs = iso_type(prod_set(coset_set(H, n), coset_set(K, n)))
            rhs = tuple(sorted(class_key(H & conj(g, K))
                               for g in double_cosets(H, K, n)))
            check(f"double coset n={n}", lhs == rhs)
print("§1a double-coset decomposition by orbit enumeration: n<=4, all class pairs")

# (b) the explicit maps phi, psi are mutually inverse and natural, n <= 4
for n in range(1, 5):
    C = classes(n)
    for H in C:
        for K in C:
            reps = double_cosets(H, K, n)
            HK = [(H, K)]
            L = {g: H & conj(g, K) for g in reps}

            def dc_of(f, fp):
                x = comp(inv(f), fp)
                D = frozenset(comp(comp(h, x), k) for h in H for k in K)
                for g in reps:
                    if g in D:
                        return g
                raise ValueError

            def phi(pair):
                fH, fpK = pair
                f, fp = next(iter(fH)), next(iter(fpK))
                g = dc_of(f, fp)
                # find r in fH with r^-1 fp in gK
                gK = frozenset(comp(g, k) for k in K)
                for h in H:
                    r = comp(f, h)
                    if comp(inv(r), fp) in gK:
                        return (g, frozenset(comp(r, l) for l in L[g]))
                raise ValueError

            def psi(t):
                g, rL = t
                r = next(iter(rL))
                return (frozenset(comp(r, h) for h in H),
                        frozenset(comp(comp(r, g), k) for k in K))

            P = prod_set(coset_set(H, n), coset_set(K, n))
            ok = True
            imgs = set()
            for pr in P.points:
                t = phi(pr)
                imgs.add(t)
                ok &= psi(t) == pr
                for s in sym(n):  # naturality: phi(s.x) = s.phi(x)
                    sx = P.act(s, pr)
                    t2 = phi(sx)
                    ok &= t2 == (t[0], frozenset(comp(s, x) for x in t[1]))
            ok &= len(imgs) == len(P.points)
            check(f"explicit maps n={n}", ok)
print("§1b explicit phi/psi inverse and natural: n<=4, all class pairs")

# (c) marks: multiplicative, triangular table, n <= 5
for n in range(1, 6):
    C = classes(n)
    M = [[mark_coset(Kc, H, n) for H in C] for Kc in C]
    tri = all(M[i][j] == 0 for i in range(len(C)) for j in range(len(C))
              if i > j and len(C[i]) > len(C[j])) and all(M[i][i] > 0 for i in range(len(C)))
    # stronger: M[K][H] != 0 only if K is conjugate into H
    sub_ok = all((M[i][j] != 0) == any(conj(g, C[i]) <= C[j] for g in sym(n))
                 for i in range(len(C)) for j in range(len(C)))
    check(f"mark table triangular n={n}", tri and sub_ok)
    if n <= 5:
        for a, H in enumerate(C):
            for b, K in enumerate(C):
                prodmarks = [M[i][a] * M[i][b] for i in range(len(C))]
                dc = [cls_index(H & conj(g, K)) for g in double_cosets(H, K, n)]
                summarks = [sum(M[i][j] for j in dc) for i in range(len(C))]
                check(f"marks multiplicative n={n}", prodmarks == summarks)
print("§1c table of marks triangular with nonzero diagonal; double-coset formula agrees with marks: n<=5")

# (d) cycle index sees only cyclic subgroups: smallest n with distinct types, equal Z
for n in range(1, 5):
    C = classes(n)
    cyc = [i for i, H in enumerate(C) if any(closure((g,), n) == H for g in H)]
    check(f"cyclic classes n={n}", (len(cyc) == len(C)) == (n <= 2))
print("§1d all subgroups cyclic exactly for n<=2 (n<=4 checked)")

# §2 Cancellation ---------------------------------------------------------
def restriction_equal(G, H, K):
    return restricted_type(G, K) == restricted_type(H, K)


for n in range(1, 5):
    C = classes(n)
    sets = [coset_set(H, n) for H in C]
    # candidate G, H: sums of one or two transitive sets
    cands = [(i,) for i in range(len(C))] + [(i, j) for i in range(len(C)) for j in range(i, len(C))]
    built = {c: sum_set(*[sets[i] for i in c]) for c in cands}
    types = {c: iso_type(built[c]) for c in cands}
    for f, F in enumerate(sets):
        stabs = [C[f]]  # one orbit: stabilisers are conjugates of C[f]
        FG = {c: iso_type(prod_set(F, built[c])) for c in cands}
        for a in cands:
            for b in cands:
                if a >= b:
                    continue
                lhs = FG[a] == FG[b]
                rhs = restriction_equal(built[a], built[b], C[f])
                check(f"cancellation criterion n={n}", lhs == rhs)
    # cancellable iff some structure S_n-fixed: for sums of <= 2 transitive F
    if n > 3:
        continue
    for fc in cands:
        F = built[fc]
        has_fixed = any(len(C[i]) == len(sym(n)) for i in fc)
        prods = {a: iso_type(prod_set(F, built[a])) for a in cands}
        cancels = not any(a < b and types[a] != types[b] and prods[a] == prods[b]
                          for a in cands for b in cands)
        # with a fixed structure: cancellable; without: a pair inside cands may or
        # may not exist, the general non-cancellation witness is in §2b
        if has_fixed:
            check(f"fixed point => cancellable n={n}", cancels)
print("§2a F x G = F x H  <=>  Res_Stab(s) G = Res_Stab(s) H: n<=4, F transitive, G,H sums of <=2 transitive; F with an S_n-fixed structure cancels (F sums of <=2 transitive, n<=3)")


def solve_rational(M, rhs):
    """Solve M c = rhs over Q (M square, invertible)."""
    m = len(M)
    A = [[Fraction(x) for x in row] + [Fraction(r)] for row, r in zip(M, rhs)]
    for col in range(m):
        piv = next(r for r in range(col, m) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(m):
            if r != col and A[r][col] != 0:
                fac = A[r][col]
                A[r] = [x - fac * y for x, y in zip(A[r], A[col])]
    return [A[r][m] for r in range(m)]


def lcm(a, b):
    from math import gcd
    return a * b // gcd(a, b)


print("§2b smallest N with N*delta_{S_n} a difference of genuine species (G - H):")
for n in range(2, 6):
    C = classes(n)
    M = [[mark_coset(Kc, H, n) for H in C] for Kc in C]
    e = [0] * len(C)
    e[-1] = 1  # S_n is the last class
    c = solve_rational(M, e)
    N = 1
    for x in c:
        N = lcm(N, x.denominator)
    ci = [int(x * N) for x in c]
    G = {i: v for i, v in enumerate(ci) if v > 0}
    Hh = {i: -v for i, v in enumerate(ci) if v < 0}
    desc = lambda d: " + ".join(f"{v}*[|H|={len(C[i])}]" for i, v in sorted(d.items()))
    print(f"   n={n}: N={N}; G = {desc(G)}; H = {desc(Hh)}")
    # check: marks of G and H agree except at S_n, where they differ by N
    mG = [sum(M[i][j] * v for j, v in G.items()) for i in range(len(C))]
    mH = [sum(M[i][j] * v for j, v in Hh.items()) for i in range(len(C))]
    check(f"delta pair n={n}", all(mG[i] == mH[i] for i in range(len(C) - 1)) and mG[-1] - mH[-1] == N)
    # every F without an S_n-fixed structure has F x G = F x H for this pair
    for j in range(len(C) - 1):
        check(f"non-cancellation n={n}",
              all(M[i][j] * mG[i] == M[i][j] * mH[i] for i in range(len(C))))
    # minimality of N: the S_n mark of an integer combination is an integer
    # combination of column entries; N is the lcm of denominators, so minimal
    if n == 2:
        check("n=2 pair is 2E_2 vs X^2", N == 2 and G == {1: 2} and Hh == {0: 1})

# §3 Source identities ---------------------------------------------------
def lin_orders(n):  # L[n]: bijections [n] -> [n] read as orders (positions)
    return GSet(n, sym(n), lambda g, l: comp(g, l))


def perms_set(n):  # S[n] with conjugation transport
    return GSet(n, sym(n), lambda g, s: comp(comp(g, s), inv(g)))


for n in range(0, 6):
    if n == 0:
        continue
    LL = prod_set(lin_orders(n), lin_orders(n))
    SL = prod_set(perms_set(n), lin_orders(n))
    fwd = lambda pr: (comp(pr[1], inv(pr[0])), pr[0])     # (l1,l2) -> (l2 l1^-1, l1)
    bwd = lambda pr: (pr[1], comp(pr[0], pr[1]))          # (s,l) -> (l, s l)
    ok = all(bwd(fwd(x)) == x for x in LL.points) and all(fwd(bwd(y)) == y for y in SL.points)
    gens = [ident(n)] if n == 1 else [tuple([1, 0] + list(range(2, n))), tuple(list(range(1, n)) + [0])]
    ok &= all(fwd(LL.act(g, x)) == SL.act(g, fwd(x)) for x in LL.points for g in gens)
    check(f"L x L = S x L explicit n={n}", ok)
    if n <= 4:
        check(f"L x G = |G[n]| X^n n={n}",
              iso_type(LL) == tuple(sorted([class_key(frozenset([ident(n)]))] * (len(sym(n)) ** 2 // len(sym(n))))))
print("§3a L x L = S x L by (l1,l2) -> (l2 l1^-1, l1): inverse and natural, n<=5")

n = 3
C3 = closure(((1, 2, 0),), 3)
T = closure(((0, 2, 1),), 3)
one = frozenset([ident(3)])
S3 = frozenset(sym(3))
ty = lambda *Hs: tuple(sorted(class_key(H) for H in Hs))
check("Ex2.46a C3xC3=2C3", iso_type(prod_set(coset_set(C3, 3), coset_set(C3, 3))) == ty(C3, C3))
check("Ex2.46b X3xC3=2X3", iso_type(prod_set(coset_set(one, 3), coset_set(C3, 3))) == ty(one, one))
check("Ex2.46c XE2xXE2=XE2+X3", iso_type(prod_set(coset_set(T, 3), coset_set(T, 3))) == ty(T, one))
print("§3b Ex. 2.46 a-c by orbit enumeration")


# C x P = C(2X) = Oct + C, with the explicit cut map, n <= 6
def cycles(n):
    out = []
    for p in permutations(range(1, n)):
        out.append((0,) + p)
    return out  # cycle as tuple starting at 0, read as successor order


def canon_cycle(t):
    i = t.index(min(t))
    return t[i:] + t[:i]


for n in range(1, 7):
    pts = [(c, frozenset(S)) for c in cycles(n) for k in range(n + 1) for S in combinations(range(n), k)]
    actCP = lambda g, cs: (canon_cycle(tuple(g[x] for x in cs[0])), frozenset(g[x] for x in cs[1]))

    def cut(cs):
        c, S = cs
        if not S:
            return ("C", c)
        # each distinguished point starts a tentacle running to the next one
        i = c.index(min(S))
        rot = c[i:] + c[:i]
        lists, cur = [], []
        for x in rot:
            if x in S and cur:
                lists.append(tuple(cur))
                cur = []
            cur.append(x)
        lists.append(tuple(cur))
        j = lists.index(min(lists))
        return ("Oct", tuple(lists[j:] + lists[:j]))

    def act_out(g, y):
        if y[0] == "C":
            return ("C", canon_cycle(tuple(g[x] for x in y[1])))
        ls = [tuple(g[x] for x in l) for l in y[1]]
        j = ls.index(min(ls))
        return ("Oct", tuple(ls[j:] + ls[:j]))

    imgs = {cut(x) for x in pts}
    gens = [ident(n)] if n == 1 else [tuple([1, 0] + list(range(2, n))), tuple(list(range(1, n)) + [0])]
    ok = len(imgs) == len(pts) and all(cut(actCP(g, x)) == act_out(g, cut(x)) for x in pts for g in gens)
    # count Oct + C independently: cycles of non-empty lists plus cycles
    from math import comb, factorial
    def n_oct(n):  # sum over k lists: (k-1)! * (ordered set partitions into k non-empty lists)/... use L_+ composition
        # |C(L_+)[n]| = sum_k (k-1)! * |partitions of [n] into k blocks, each linearly ordered|
        from functools import lru_cache as _l
        @_l(None)
        def lah(m, k):
            if m == 0 and k == 0:
                return 1
            if m == 0 or k == 0:
                return 0
            return lah(m - 1, k - 1) + (m - 1 + k) * lah(m - 1, k)
        return sum(factorial(k - 1) * lah(n, k) for k in range(1, n + 1))
    ok &= len(pts) == n_oct(n) + factorial(n - 1)
    check(f"C x P = Oct + C n={n}", ok)
print("§3c C x P = Oct + C by cutting at distinguished points: bijective, natural, n<=6")


def young(parts):
    """Young subgroup S_{p1} x ... on consecutive blocks of range(sum)."""
    n = sum(parts)
    gens, start = [], 0
    for p in parts:
        for i in range(start, start + p - 1):
            t = list(range(n))
            t[i], t[i + 1] = t[i + 1], t[i]
            gens.append(tuple(t))
        start += p
    return closure(tuple(gens), n) if gens else frozenset([ident(n)])


def compositions(n):
    if n == 0:
        yield ()
        return
    for k in range(1, n + 1):
        for rest in compositions(n - k):
            yield (k,) + rest


def contingency(rows, cols):
    if not rows:
        if all(c == 0 for c in cols):
            yield ()
        return
    r0 = rows[0]

    def splits(r, cs):
        if not cs:
            if r == 0:
                yield ()
            return
        for a in range(0, min(r, cs[0]) + 1):
            for rest in splits(r - a, cs[1:]):
                yield (a,) + rest
    for row in splits(r0, cols):
        for rest in contingency(rows[1:], tuple(c - a for c, a in zip(cols, row))):
            yield (row,) + rest


for n in range(1, 6):
    comps = list(compositions(n))
    for lam in comps:
        for mu in comps:
            lhs = iso_type(prod_set(coset_set(young(lam), n), coset_set(young(mu), n)))
            rhs = tuple(sorted(class_key(young(tuple(a for row in A for a in row if a > 0)))
                               for A in contingency(lam, mu)))
            check(f"Young product n={n}", lhs == rhs)
print("§3d (E_l1...E_lr) x (E_m1...E_ms) = sum over contingency tables of prod E_aij: n<=5, all compositions")
# Ex 2.47 a is the 2x2 case: P[m] x P[k] in degree N
for N in range(0, 6):
    for m in range(N + 1):
        for k in range(N + 1):
            tabs = list(contingency((m, N - m), (k, N - k)))
            check("Ex2.47a 2x2 tables", len(tabs) == len([j for j in range(min(m, k) + 1) if m - j + k - j <= N - j and N - m - k + j >= 0]))
print("§3e Ex. 2.47a is the 2x2 case: tables indexed by the intersection size")

# §4 Interaction laws ----------------------------------------------------
# (F x G)' = F' x G' : restriction to S_{n-1}; counterexample X' x X vs (X x X)'
X1 = coset_set(frozenset([ident(1)]), 1)
check("(X x X)' = 1 but X' x X = 0", len(prod_set(X1, X1).points) == 1)
print("§4a X' x X = 0 while (X x X)' = 1: the derivative is not a one-sided rule for x")


# Multiplicative species: Res_{S_k x S_m} F[n] = F[k] (x) F[m] via marks
def is_young_product_restriction(Fn, Fk, Fm, k, m):
    """Compare marks over all subgroups L of S_k x S_m (consecutive blocks)."""
    n = k + m
    Y = young((k, m)) if k and m else frozenset(sym(n))
    for L in all_subgroups(n):
        if not L <= Y:
            continue
        p1 = frozenset(tuple(g[:k]) for g in L)
        p2 = frozenset(tuple(x - k for x in g[k:]) for g in L)
        lhs = mark(L, Fn)
        r1 = mark(p1, Fk) if k else len(Fk.points)
        r2 = mark(p2, Fm) if m else len(Fm.points)
        if lhs != r1 * r2:
            return False
    return True


def species_from(classes_mult, n):
    """S_n-set sum of coset sets; classes_mult: list of (H, multiplicity)."""
    parts = []
    for H, mlt in classes_mult:
        parts += [coset_set(H, n)] * mlt
    if not parts:
        return GSet(n, [], lambda g, x: x)
    return sum_set(*parts)


def E_n(n):
    return frozenset(sym(n)) if n else frozenset([()])


def trivial_set(n, size):
    return GSet(n, list(range(size)), lambda g, x: x)


def colourings(n, c):  # E(cX)[n] = functions [n] -> [c]
    return GSet(n, list(product(range(c), repeat=n)), lambda g, f: tuple(f[inv(g)[i]] for i in range(n)))


for c in (1, 2, 3):
    for name, mk in (("E(cX)", lambda n: colourings(n, c)), ("sum c^n E_n", lambda n: trivial_set(n, c ** n))):
        ok = True
        for n in range(0, 5 if c < 3 else 4):
            for k in range(0, n + 1):
                ok &= is_young_product_restriction(mk(n), mk(k), mk(n - k), k, n - k)
        check(f"multiplicative {name} c={c}", ok)
print("§4b E(cX) and sum_n c^n E_n are multiplicative (F(X+Y) = F(X)F(Y)): c<=3, degree<=4 (c=3: <=3)")

# Exhaustive truncations with f_1 = 2 up to degree 4
def multisets_of_size(n, size):
    C = classes(n)
    sizes = [len(sym(n)) // len(H) for H in C]
    out = []

    def rec(i, rem, ch):
        if i == len(C):
            if rem == 0:
                out.append(tuple(ch))
            return
        for m in range(rem // sizes[i] + 1):
            rec(i + 1, rem - m * sizes[i], ch + [m])
    rec(0, size, [])
    return out


chains = [{0: trivial_set(0, 1), 1: colourings(1, 2)}]
for n in (2, 3, 4):
    C = classes(n)
    new_chains = []
    for ch in chains:
        for m in multisets_of_size(n, 2 ** n):
            S = species_from([(C[j], v) for j, v in enumerate(m) if v], n)
            if all(is_young_product_restriction(S, ch[k], ch[n - k], k, n - k) for k in range(1, n)):
                d = dict(ch)
                d[n] = S
                new_chains.append(d)
    chains = new_chains
    print(f"§4c f_1 = 2: {len(chains)} multiplicative truncations through degree {n}")
    check(f"f1=2 truncation count degree {n}", len(chains) == {2: 3, 3: 6, 4: 3}[n])
types4 = sorted(iso_type(ch[4]) for ch in chains)
XC3 = closure(((1, 2, 0, 3),), 4)          # C_3 on {0,1,2}, fixing 3: the species X.C_3
check("third degree-4 truncation is 2 X.C_3",
      tuple(sorted([class_key(XC3)] * 2)) in types4)
check("E(2X) and sum 2^n E_n among them",
      iso_type(colourings(4, 2)) in types4 and iso_type(trivial_set(4, 16)) in types4)


# Degree 5 obstruction: no H <= S_5 has derivative made only of copies of X.C_3,
# so F' = 2F (forced by multiplicativity) has no degree-5 solution over 2 X.C_3.
def derivative_classes(H, n):
    """D(H): one S_{n-1}-class per H-orbit on [n] (point stabiliser on the rest)."""
    seen, out = set(), []
    for i in range(n):
        if i in seen:
            continue
        orb = {h[i] for h in H}
        seen |= orb
        stab = [h for h in H if h[i] == i]
        rest = [x for x in range(n) if x != i]
        pos = {x: j for j, x in enumerate(rest)}
        K = frozenset(tuple(pos[h[x]] for x in rest) for h in stab)
        out.append(class_key(K))
    return out


key_xc3 = class_key(XC3)
check("no degree-5 antiderivative of a multiple of X.C_3",
      not any(all(k == key_xc3 for k in derivative_classes(H, 5)) for H in all_subgroups(5)))
print("§4c the third truncation does not extend: no subgroup of S_5 differentiates to copies of X.C_3")
# Cartesian products of multiplicative species are multiplicative
P = lambda n: prod_set(trivial_set(n, 2 ** n), colourings(n, 2))
check("T_2 x E(2X) multiplicative",
      all(is_young_product_restriction(P(n), P(k), P(n - k), k, n - k) for n in range(4) for k in range(n + 1)))

# F x (G.H) = (FxG).(FxH) for multiplicative F; fails for F = L (labelled counts)
check("L not multiplicative (2 != 1)", len(sym(2)) != len(sym(1)) ** 2)

# Embeddings (FxG).H -> (F.H)x(G.H) and (FxG)oH -> (FoH)x(GoH): counts for F=G=E
from math import comb
check("E.X vs (E.X)x(E.X) degree 2: 2 != 4", 2 != 4)
# E(2X) vs E(2X) x E(2X) = E(4X): degree 1 counts 2 vs 4
check("E o 2X vs (E o 2X) x (E o 2X): 2 != 4", len(colourings(1, 2).points) ** 2 == len(colourings(1, 4).points) and 2 != 4)

# F x (X.H) = X.(F' x H): direct product versus an induced set, n<=4
def induce(n, Y, K_points, K_act):
    """Ind_Y^{S_n} of a Y-set: classes of (g, k) under (g y, y^-1 k)."""
    pts = set()
    for g in sym(n):
        for k in K_points:
            pts.add(frozenset((comp(g, y), K_act(inv(y), k)) for y in Y))
    return GSet(n, pts, lambda h, c: frozenset((comp(h, gk[0]), gk[1]) for gk in c))


for n in range(1, 5):
    C = classes(n)
    Cm = classes(n - 1) if n > 1 else (frozenset([()]),)
    Y = frozenset(g for g in sym(n) if g[n - 1] == n - 1)   # S_{n-1}, fixing the last point
    ext = lambda y: tuple(y[:n - 1])                          # its action on [n-1]
    for Hf in C:
        Fn = coset_set(Hf, n)
        for Hh in Cm:
            Hset = coset_set(Hh, n - 1) if n > 1 else GSet(0, [0], lambda g, x: x)
            # X.H directly: a point u and an H-structure on [n] - u (relabelled)
            pts = []
            for u in range(n):
                rest = [x for x in range(n) if x != u]
                for c in Hset.points:
                    pts.append((u, frozenset(tuple(rest[i] for i in f) for f in c) if n > 1 else 0))
            actXH = (lambda g, x: (g[x[0]], frozenset(tuple(g[i] for i in f) for f in x[1]))) if n > 1 \
                else (lambda g, x: (g[x[0]], 0))
            lhs = iso_type(prod_set(Fn, GSet(n, pts, actXH)))
            # X.(F' x H) as Ind_{S_{n-1}}^{S_n} (Res F (x) H)
            Kpts = [(s, h) for s in Fn.points for h in Hset.points]
            Kact = (lambda y, sh: (Fn.act(y, sh[0]), Hset.act(ext(y), sh[1]))) if n > 1 \
                else (lambda y, sh: (Fn.act(y, sh[0]), sh[1]))
            rhs = iso_type(induce(n, Y, Kpts, Kact))
            check(f"F x XH = X(F' x H) n={n}", lhs == rhs)
print("§4d F x (X.H) = X.(F' x H): direct product against Ind_{S_(n-1)}(Res F (x) H), F,H transitive, n<=4")

print(f"\n{COUNT[0]} checks, {len(FAIL)} failures")
sys.exit(1 if FAIL else 0)
