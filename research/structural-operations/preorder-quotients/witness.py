#!/usr/bin/env python3
"""Witness for library/laws/preorder-quotients.md (bll-2013 Example 2.21, p. 42).

Preorders and orders are enumerated by one-point extension, independently of the
isomorphism Preo = Ord(E+); Ord(E+)-structures are built independently as
(set partition, order on its blocks). Cycle indices are fixed-point counts by
cycle type. All series arithmetic is exact (Fraction), truncated at degree N.
Run: python3 witness.py  (about a minute).
"""
import itertools, math, sys
from fractions import Fraction as Fr
from collections import Counter

N = 6
CHECKS = 0
FAIL = 0


def check(cond, msg):
    global CHECKS, FAIL
    CHECKS += 1
    if not cond:
        FAIL += 1
        print("FAIL:", msg)


# ---------------------------------------------------------------- relations
# A preorder on [n] is a tuple up with up[i] = bitmask {j : i <= j} (i included).

def le(R, i, j):
    return (R[i] >> j) & 1


def down_closed(R, n, S):
    return all(not (S >> x) & 1 or all((S >> y) & 1 for y in range(n) if le(R, y, x)) for x in range(n))


def up_closed(R, n, S):
    return all(not (S >> x) & 1 or (R[x] & ~S) == 0 for x in range(n))


def extend(rels, n, antisym):
    """All preorders (orders if antisym) on [n+1] from those on [n]."""
    out = []
    for R in rels:
        downs = [S for S in range(1 << n) if down_closed(R, n, S)]
        ups = [S for S in range(1 << n) if up_closed(R, n, S)]
        for D in downs:
            need = (1 << n) - 1
            for d in range(n):
                if (D >> d) & 1:
                    need &= R[d]
            for U in ups:
                if U & ~need:
                    continue  # D x U must lie in R
                if antisym and D & U:
                    continue
                new = [R[i] | ((1 << n) | U if (D >> i) & 1 else 0) for i in range(n)]
                new.append((1 << n) | U)
                out.append(tuple(new))
    return out


def enumerate_all(antisym):
    levels = [[()]]
    for n in range(N):
        levels.append(extend(levels[-1], n, antisym))
    return levels


def brute(n, antisym):
    pairs = [(i, j) for i in range(n) for j in range(n) if i != j]
    res = []
    for bits in range(1 << len(pairs)):
        R = [1 << i for i in range(n)]
        for k, (i, j) in enumerate(pairs):
            if (bits >> k) & 1:
                R[i] |= 1 << j
        ok = all(not le(R, i, j) or (R[j] & ~R[i]) == 0 for i in range(n) for j in range(n))
        if ok and antisym:
            ok = all(not (le(R, i, j) and le(R, j, i)) for i, j in pairs)
        if ok:
            res.append(tuple(R))
    return res


def act(sigma, R):
    n = len(R)
    new = [0] * n
    for i in range(n):
        for j in range(n):
            if le(R, i, j):
                new[sigma[i]] |= 1 << sigma[j]
    return tuple(new)


# ---------------------------------------------------------------- the isomorphism
def phi(R):
    """Preorder -> (partition into classes, order on the classes)."""
    n = len(R)
    blocks = frozenset(frozenset(j for j in range(n) if le(R, i, j) and le(R, j, i)) for i in range(n))
    order = frozenset((B, C) for B in blocks for C in blocks if le(R, min(B), min(C)))
    return (blocks, order)


def psi(s, n):
    blocks, order = s
    blk = {x: B for B in blocks for x in B}
    return tuple(sum(1 << y for y in range(n) if (blk[x], blk[y]) in order) for x in range(n))


def act_struct(sigma, s):
    blocks, order = s
    f = lambda B: frozenset(sigma[x] for x in B)
    return (frozenset(map(f, blocks)), frozenset((f(B), f(C)) for B, C in order))


def set_partitions(elems):
    if not elems:
        yield []
        return
    first, rest = elems[0], elems[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for k in range(len(p)):
            yield p[:k] + [[first] + p[k]] + p[k + 1:]


def ord_of_eplus(n, ORD):
    out = []
    for p in set_partitions(list(range(n))):
        blocks = sorted((frozenset(b) for b in p), key=min)
        k = len(blocks)
        for O in ORD[k]:
            order = frozenset((blocks[i], blocks[j]) for i in range(k) for j in range(k) if le(O, i, j))
            out.append((frozenset(blocks), order))
    return out


# ---------------------------------------------------------------- series in power sums
# A series is a dict: exponent tuple (m1..mN) -> Fraction; degree sum k*m_k <= N.

def deg(e):
    return sum((k + 1) * m for k, m in enumerate(e))


ZERO = (0,) * N


def var(k):
    e = [0] * N
    e[k - 1] = 1
    return {tuple(e): Fr(1)}


def add(a, b, c=1):
    r = dict(a)
    for e, v in b.items():
        r[e] = r.get(e, 0) + c * v
    return {e: v for e, v in r.items() if v}


def mul(a, b):
    r = {}
    for e1, v1 in a.items():
        d1 = deg(e1)
        for e2, v2 in b.items():
            if d1 + deg(e2) <= N:
                e = tuple(x + y for x, y in zip(e1, e2))
                r[e] = r.get(e, 0) + v1 * v2
    return {e: v for e, v in r.items() if v}


def scale(a, c):
    return {e: v * c for e, v in a.items() if v * c}


def power(a, m):
    r = {ZERO: Fr(1)}
    for _ in range(m):
        r = mul(r, a)
    return r


def exp_s(a):
    assert a.get(ZERO, 0) == 0
    r, t = {ZERO: Fr(1)}, {ZERO: Fr(1)}
    for j in range(1, N + 1):
        t = scale(mul(t, a), Fr(1, j))
        r = add(r, t)
    return r


def log1p_s(a):
    assert a.get(ZERO, 0) == 0
    r, t = {}, {ZERO: Fr(1)}
    for j in range(1, N + 1):
        t = mul(t, a)
        r = add(r, t, Fr((-1) ** (j + 1), j))
    return r


def adams(a, k):
    """x_i -> x_{ik}, truncated."""
    r = {}
    for e, v in a.items():
        new = [0] * N
        ok = True
        for i, m in enumerate(e):
            if m:
                if (i + 1) * k > N:
                    ok = False
                    break
                new[(i + 1) * k - 1] += m
        if ok and deg(tuple(new)) <= N:
            r[tuple(new)] = r.get(tuple(new), 0) + v
    return r


def plethysm(F, G):
    """F(G): x_k -> G with x_i -> x_{ik}; requires G without constant term."""
    assert G.get(ZERO, 0) == 0
    gs = [adams(G, k) for k in range(1, N + 1)]
    pw = {}
    r = {}
    for e, v in F.items():
        term = {ZERO: v}
        for i, m in enumerate(e):
            if m:
                key = (i, m)
                if key not in pw:
                    pw[key] = power(gs[i], m)
                term = mul(term, pw[key])
        r = add(r, term)
    return r


def eq(a, b):
    return add(a, b, -1) == {}


def partitions(n, maxp=None):
    if maxp is None:
        maxp = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxp), 0, -1):
        for p in partitions(n - k, k):
            yield (k,) + p


def rep_perm(lam):
    sigma, start = [], 0
    for k in lam:
        sigma += [start + (i + 1) % k for i in range(k)]
        start += k
    return sigma


def z_lambda(lam):
    c = Counter(lam)
    return math.prod(k ** m * math.factorial(m) for k, m in c.items())


def cycle_index(levels, pred=None):
    """Z from fixed-point counts of the structures at each degree (filtered by pred)."""
    Z = {}
    for n in range(N + 1):
        structs = [R for R in levels[n] if pred is None or pred(R)]
        for lam in partitions(n):
            sigma = rep_perm(lam)
            fix = sum(1 for R in structs if act(sigma, R) == R)
            e = [0] * N
            for k in lam:
                e[k - 1] += 1
            if fix:
                Z[tuple(e)] = Fr(fix, z_lambda(lam))
    return Z


def eval_types(Z):
    """Type series: x_k -> x^k, as list of coefficients."""
    t = [Fr(0)] * (N + 1)
    for e, v in Z.items():
        t[deg(e)] += v
    return t


def eval_labelled(Z):
    t = [Fr(0)] * (N + 1)
    for e, v in Z.items():
        if all(m == 0 for m in e[1:]):
            t[e[0]] += v * math.factorial(e[0])
    return t


def sub_univariate(Gk, k):
    """series in x_1..x_N from a univariate series g(x) placed at x_k: g(x_k)."""
    r = {}
    for d, c in enumerate(Gk):
        if c and d * k <= N:
            e = [0] * N
            if d:
                e[k - 1] = d
            r[tuple(e)] = r.get(tuple(e), 0) + c
    return r


def mobius(n):
    r, m, p = 1, n, 2
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            r = -r
        p += 1
    return -r if m > 1 else r


# ---------------------------------------------------------------- run
def main():
    PRE = enumerate_all(False)
    ORD = enumerate_all(True)
    sizes_pre = [len(x) for x in PRE]
    sizes_ord = [len(x) for x in ORD]
    print("labelled preorders n<=6:", sizes_pre)
    print("labelled orders    n<=6:", sizes_ord)
    for n in range(N + 1):
        check(len(set(PRE[n])) == len(PRE[n]), f"extension duplicates preorders n={n}")
        check(len(set(ORD[n])) == len(ORD[n]), f"extension duplicates orders n={n}")
        check(set(ORD[n]) == {R for R in PRE[n] if all(not (le(R, i, j) and le(R, j, i)) for i in range(n) for j in range(n) if i != j)},
              f"orders = antisymmetric preorders n={n}")
    for n in range(5):
        check(set(brute(n, False)) == set(PRE[n]), f"brute preorders n={n}")
        check(set(brute(n, True)) == set(ORD[n]), f"brute orders n={n}")

    # --- the isomorphism: bijection, inverse, naturality
    for n in range(6):
        S = ord_of_eplus(n, ORD)
        check(len(S) == len(set(S)), f"Ord(E+) duplicates n={n}")
        check(len(S) == len(PRE[n]), f"|Ord(E+)[n]| = |Preo[n]| n={n}")
        imgs = set()
        for R in PRE[n]:
            s = phi(R)
            imgs.add(s)
            check(psi(s, n) == R, f"psi(phi(R)) = R n={n}")
        check(imgs == set(S), f"phi onto Ord(E+)[n] n={n}")
        for s in S:
            check(phi(psi(s, n)) == s, f"phi(psi(s)) = s n={n}")
        perms = list(itertools.permutations(range(n))) if n <= 4 else \
            [tuple([1, 0] + list(range(2, n))), tuple(list(range(1, n)) + [0])]
        for sigma in perms:
            for R in PRE[n]:
                check(phi(act(sigma, R)) == act_struct(sigma, phi(R)), f"naturality n={n}")
    print("isomorphism checked:", CHECKS, "checks so far")

    # --- cycle indices
    ZP = cycle_index(PRE)
    ZO = cycle_index(ORD)
    tP, tO = eval_types(ZP), eval_types(ZO)
    print("preorder types n<=6:", [int(x) for x in tP])
    print("order types    n<=6:", [int(x) for x in tO])
    for n in range(6):  # canonical forms, independent of Burnside
        perms = list(itertools.permutations(range(n)))
        for levels, t, name in ((PRE, tP, "Preo"), (ORD, tO, "Ord")):
            canon = {min(act(s, R) for s in perms) for R in levels[n]}
            check(len(canon) == t[n], f"{name} types by canonical forms n={n}")
    lP, lO = eval_labelled(ZP), eval_labelled(ZO)
    for n in range(N + 1):
        check(lP[n] == sizes_pre[n] and lO[n] == sizes_ord[n], f"Z gives labelled counts n={n}")

    ZE = {}  # Z_{E+} = exp(sum x_k/k) - 1
    s = {}
    for k in range(1, N + 1):
        s = add(s, scale(var(k), Fr(1, k)))
    ZEp = add(exp_s(s), {ZERO: Fr(1)}, -1)
    ZE = add(ZEp, {ZERO: Fr(1)})

    # a) labelled
    ex = [Fr(0)] + [Fr(1, math.factorial(d)) for d in range(1, N + 1)]  # e^x - 1
    Ordx = [Fr(sizes_ord[n], math.factorial(n)) for n in range(N + 1)]
    Prex = [Fr(sizes_pre[n], math.factorial(n)) for n in range(N + 1)]

    def ucomp(f, g):
        r = [Fr(0)] * (N + 1)
        p = [Fr(1)] + [Fr(0)] * N
        for c in f:
            for d in range(N + 1):
                r[d] += c * p[d]
            p = [sum(p[i] * g[d - i] for i in range(d + 1)) for d in range(N + 1)]
        return r
    check(ucomp(Ordx, ex) == Prex, "a) Preo(x) = Ord(e^x - 1)")
    # b) types
    ZOb = {}
    for e, v in ZO.items():
        term = [Fr(1)] + [Fr(0)] * N
        for i, m in enumerate(e):
            k = i + 1
            g = [Fr(0)] * (N + 1)
            for d in range(1, N // k + 1):
                g[d * k] = Fr(1)  # x^k/(1-x^k)
            for _ in range(m):
                term = [sum(term[j] * g[d - j] for j in range(d + 1)) for d in range(N + 1)]
        for d in range(N + 1):
            ZOb[d] = ZOb.get(d, 0) + v * term[d]
    check([ZOb[d] for d in range(N + 1)] == tP, "b) Preo~(x) = Z_Ord(x/(1-x), x^2/(1-x^2), ...)")
    # c) cycle index
    # the naive types rule Ord~(x/(1-x)) (types of E+ substituted into types of Ord) is wrong
    naive = ucomp([Fr(c) for c in tO], [Fr(0)] + [Fr(1)] * N)
    check(naive != tP, "naive Ord~(x/(1-x)) differs from Preo~")
    print("naive Ord~(x/(1-x)):", [int(x) for x in naive], "vs Preo~:", [int(x) for x in tP])
    check(eq(plethysm(ZO, ZEp), ZP), "c) Z_Preo = Z_Ord(e^{x1+x2/2+...} - 1, ...)")
    # mutation: L+ in place of E+ must be detected
    ZLp = {}
    for d in range(1, N + 1):
        ZLp = add(ZLp, power(var(1), d))
    check(not eq(plethysm(ZO, ZLp), ZP), "mutation Z_Ord(x_k/(1-x_k)) detected")
    print("mutation detected: Z_Ord o L+ differs from Z_Preo")

    # --- inverse through the plethystic inverse of E+
    Lam = {}
    for k in range(1, N + 1):
        Lam = add(Lam, scale(log1p_s(var(k)), Fr(mobius(k), k)))
    check(eq(plethysm(ZEp, Lam), var(1)), "E+ o Lambda = X")
    check(eq(plethysm(Lam, ZEp), var(1)), "Lambda o E+ = X")
    check(eq(plethysm(ZP, Lam), ZO), "Z_Ord = Z_Preo o Lambda")
    lx = [Fr(0)] + [Fr((-1) ** (d + 1), d) for d in range(1, N + 1)]  # log(1+x)
    check(ucomp(Prex, lx) == Ordx, "Ord(x) = Preo(log(1+x))")
    for n in range(N + 1):  # Stirling form: Ord_n = sum_k s(n,k) Preo_k
        def s1(n, k):  # signed Stirling numbers of the first kind
            if n == k == 0:
                return 1
            if n == 0 or k == 0:
                return 0
            return s1(n - 1, k - 1) - (n - 1) * s1(n - 1, k)
        check(sum(s1(n, k) * sizes_pre[k] for k in range(n + 1)) == sizes_ord[n], f"Ord_n = sum s(n,k) Preo_k n={n}")
    tO_from = eval_types(plethysm(ZP, Lam))
    check(tO_from == tO, "Ord~ from Z_Preo o Lambda")
    print("Lambda coefficients (x1-only part):", [str(Lam.get(tuple([d] + [0] * (N - 1)), 0)) for d in range(1, N + 1)])

    # --- transport-closed subspecies
    def is_antichain(R):
        n = len(R)
        return all(R[i] == 1 << i for i in range(n))

    def is_chain(R):
        n = len(R)
        return all(le(R, i, j) or le(R, j, i) for i in range(n) for j in range(n))

    def connected(R):
        n = len(R)
        if n == 0:
            return False
        seen, todo = {0}, [0]
        while todo:
            i = todo.pop()
            for j in range(n):
                if (le(R, i, j) or le(R, j, i)) and j not in seen:
                    seen.add(j)
                    todo.append(j)
        return len(seen) == n

    def series_cover_free(R):
        n = len(R)
        down = [sum(1 << y for y in range(n) if le(R, y, x)) for x in range(n)]
        for x in range(n):
            for y in range(n):
                if x != y and down[y] == down[x] | (1 << y) and R[x] == R[y] | (1 << x):
                    return False
        return True

    for name, pred in (("antichain", is_antichain), ("chain", is_chain), ("connected", connected)):
        ZS = cycle_index(ORD, pred)
        ZT = cycle_index(PRE, lambda R, p=pred: p(phi_quot(R)))
        check(eq(plethysm(ZS, ZEp), ZT), f"Z_(S(E+)) = Z_(preorders with quotient in S): {name}")
        print(f"  {name}: labelled preorders with quotient in S:", [int(x) for x in eval_labelled(ZT)])
    # explicit: equivalence relations are Bell numbers, total preorders are Fubini numbers
    bell = [sum(1 for _ in set_partitions(list(range(n)))) for n in range(N + 1)]
    check([sum(1 for R in PRE[n] if all(le(R, j, i) for i in range(n) for j in range(n) if le(R, i, j))) for n in range(N + 1)] == bell,
          "symmetric preorders = equivalence relations (Bell)")
    fub = [sum(math.factorial(len(p)) for p in set_partitions(list(range(n)))) for n in range(N + 1)]
    check([sum(1 for R in PRE[n] if is_chain(R)) for n in range(N + 1)] == fub, "total preorders = L(E+) (Fubini)")
    # connected parts: Preo = E(Preo^c), Ord = E(Ord^c)  (2.15)-(2.17)
    ZPc = cycle_index(PRE, connected)
    ZOc = cycle_index(ORD, connected)
    check(eq(plethysm(ZE, ZPc), ZP), "Preo = E(Preo^c)")
    check(eq(plethysm(ZE, ZOc), ZO), "Ord = E(Ord^c)")
    check(eq(plethysm(ZOc, ZEp), ZPc), "Preo^c = Ord^c(E+)")
    # composite with Ord = Red(L+):  Preo = Red(L+(E+)) and L+(E+) = nonempty total preorders
    ZR = cycle_index(ORD, series_cover_free)
    print("reduced orders, labelled:", [int(x) for x in eval_labelled(ZR)], "types:", [int(x) for x in eval_types(ZR)])
    check(eq(plethysm(ZR, ZLp), ZO), "Ord = Red(L+) (recorded, re-checked)")
    ZTot = cycle_index(PRE, lambda R: len(R) > 0 and is_chain(R))
    check(eq(plethysm(ZLp, ZEp), ZTot), "L+(E+) = nonempty total preorders")
    check(eq(plethysm(ZR, ZTot), ZP), "Preo = Red(L+(E+))")
    # derivative: Preo' = Ord'(E+) . E (chain rule, Prop. 2.25 with E+' = E)
    def d1(Z):
        r = {}
        for e, v in Z.items():
            if e[0]:
                f = list(e)
                f[0] -= 1
                r[tuple(f)] = r.get(tuple(f), 0) + v * e[0]
        return r
    lhs = d1(ZP)
    rhs = mul(plethysm(d1(ZO), ZEp), ZE)
    # truncation: d1 lowers degree by one; compare in degree < N
    trunc = lambda Z: {e: v for e, v in Z.items() if deg(e) < N}
    check(eq(trunc(lhs), trunc(rhs)), "Preo' = Ord'(E+) . E")
    # explicit count of the derivative bijection: Preo[n+1] = sum_S Ord'(E+)[U \ S]
    for n in range(N):
        ordp_e = [sum(sizes_ord[len(p) + 1] for p in set_partitions(list(range(m)))) for m in range(n + 1)]
        check(sizes_pre[n + 1] == sum(math.comb(n, k) * ordp_e[n - k] for k in range(n + 1)), f"|Preo[n+1]| via derivative map n={n}")
    # the order-reversal involution commutes with phi (duality of Preo and of Ord)
    for n in range(5):
        for R in PRE[n]:
            Rop = tuple(sum(1 << j for j in range(n) if le(R, j, i)) for i in range(n))
            b, o = phi(R)
            check(phi(Rop) == (b, frozenset((C, B) for B, C in o)), f"phi commutes with reversal n={n}")

    print(f"{CHECKS} checks, {FAIL} failures")
    return 1 if FAIL else 0


def phi_quot(R):
    """The quotient order of R as a relation on [k], blocks numbered by their minima."""
    blocks, order = phi(R)
    bl = sorted(blocks, key=min)
    k = len(bl)
    return tuple(sum(1 << j for j in range(k) if (bl[i], bl[j]) in order) for i in range(k))


if __name__ == "__main__":
    sys.exit(main())
