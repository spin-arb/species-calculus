#!/usr/bin/env python3
"""Exact witness for library/laws/weighted-multiplicative-shifted-removable-factors.md.

Standard library only; exact integer arithmetic over Z[t], Z[t][x], and Z[u, v].
Characteristic polynomials are computed by direct Leibniz permutation expansion.
"""

from itertools import permutations, product
from math import comb
import random
import time

checks = 0
failures = 0


def check(cond, msg):
    global checks, failures
    checks += 1
    if not cond:
        failures += 1
        print(f"FAIL: {msg}")


# --- Exact univariate polynomials over Z: list of coeffs [c_0, c_1, ...] ---

def p_trim(a):
    res = list(a)
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res if res else [0]


def p_add(a, b):
    n = max(len(a), len(b))
    return p_trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])


def p_sub(a, b):
    n = max(len(a), len(b))
    return p_trim([(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)])


def p_neg(a):
    return p_trim([-x for x in a])


def p_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    res[i + j] += x * y
    return p_trim(res)


def p_pow(a, e):
    res = [1]
    base = list(a)
    while e > 0:
        if e & 1:
            res = p_mul(res, base)
        base = p_mul(base, base)
        e >>= 1
    return res


def p_nonneg(a):
    return all(x >= 0 for x in a)


def p_ge(a, b):
    return p_nonneg(p_sub(a, b))


def p_coeff(a, e):
    return a[e] if e < len(a) else 0


def p_scale_t(a, s):
    if s == 1:
        return p_trim(a)
    res = [0] * ((len(a) - 1) * s + 1)
    for i, c in enumerate(a):
        res[i * s] = c
    return p_trim(res)


# --- Polynomials in x over Z[t]: list of Z[t] coeffs [c_0(t), c_1(t), ...] ---

def px_trim(f):
    res = [p_trim(c) for c in f]
    while len(res) > 1 and res[-1] == [0]:
        res.pop()
    return res if res else [[0]]


def px_add(f, g):
    n = max(len(f), len(g))
    return px_trim([p_add(f[i] if i < len(f) else [0], g[i] if i < len(g) else [0]) for i in range(n)])


def px_sub(f, g):
    n = max(len(f), len(g))
    return px_trim([p_sub(f[i] if i < len(f) else [0], g[i] if i < len(g) else [0]) for i in range(n)])


def px_mul(f, g):
    res = [[0] for _ in range(len(f) + len(g) - 1)]
    for i, a in enumerate(f):
        if a != [0]:
            for j, b in enumerate(g):
                if b != [0]:
                    res[i + j] = p_add(res[i + j], p_mul(a, b))
    return px_trim(res)


def perm_sign(perm):
    inv = 0
    n = len(perm)
    for i in range(n):
        for j in range(i + 1, n):
            if perm[i] > perm[j]:
                inv += 1
    return -1 if inv % 2 else 1


def charpoly_leibniz(M):
    """Exact det(xI - M) in Z[t][x] by direct permutation expansion."""
    n = len(M)
    # Build matrix xI - M whose entries are polynomials in x over Z[t]
    X = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                row.append([p_neg(M[i][j]), [1]])  # -M[i][j] + x
            else:
                row.append([p_neg(M[i][j])])
        X.append(row)
    acc = [[0]]
    for perm in permutations(range(n)):
        sgn = perm_sign(perm)
        prod = [[1]]
        for i in range(n):
            entry = X[i][perm[i]]
            if entry == [[0]]:
                prod = [[0]]
                break
            prod = px_mul(prod, entry)
        if prod != [[0]]:
            if sgn == 1:
                acc = px_add(acc, prod)
            else:
                acc = px_sub(acc, prod)
    return px_trim(acc)


# --- Matrices over Z[t] ---

def mat_id(n):
    return [[[1] if i == j else [0] for j in range(n)] for i in range(n)]


def mat_mul(A, B):
    n = len(A)
    R = [[[0] for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            acc = [0]
            for k in range(n):
                if A[i][k] != [0] and B[k][j] != [0]:
                    acc = p_add(acc, p_mul(A[i][k], B[k][j]))
            R[i][j] = acc
    return R


def mat_tr(A):
    acc = [0]
    for i in range(len(A)):
        acc = p_add(acc, A[i][i])
    return acc


def power_sums_r2(c1, c2, K):
    ps = [[2], p_trim(c1)]
    for _ in range(2, K + 1):
        ps.append(p_sub(p_mul(c1, ps[-1]), p_mul(c2, ps[-2])))
    return ps


def mobius(n):
    if n == 1:
        return 1
    p, cnt, x = 2, 0, n
    while p * p <= x:
        if x % p == 0:
            x //= p
            if x % p == 0:
                return 0
            cnt += 1
        p += 1
    if x > 1:
        cnt += 1
    return -1 if cnt % 2 else 1


def necklace_d(ps, d):
    acc = [0]
    for k in range(1, d + 1):
        if d % k == 0:
            mu = mobius(d // k)
            term = p_scale_t(ps[k], d // k)
            if mu == 1:
                acc = p_add(acc, term)
            elif mu == -1:
                acc = p_sub(acc, term)
    assert all(c % d == 0 for c in acc)
    return p_trim([c // d for c in acc])


# --- Bivariate polynomials over Z: dict {(i, j): coeff} ---

def bv_trim(d):
    return {k: v for k, v in d.items() if v != 0}


def bv_add(a, b):
    res = dict(a)
    for k, v in b.items():
        res[k] = res.get(k, 0) + v
    return bv_trim(res)


def bv_sub(a, b):
    res = dict(a)
    for k, v in b.items():
        res[k] = res.get(k, 0) - v
    return bv_trim(res)


def bv_neg(a):
    return {k: -v for k, v in a.items()}


def bv_mul(a, b):
    res = {}
    for (i1, j1), v1 in a.items():
        for (i2, j2), v2 in b.items():
            k = (i1 + i2, j1 + j2)
            res[k] = res.get(k, 0) + v1 * v2
    return bv_trim(res)


def bv_nonneg(a):
    return all(v >= 0 for v in a.values())


def bv_charpoly_3x3(M):
    """Exact det(yI - M) as list of bivariate coeffs [c_0, c_1, c_2, c_3] by Leibniz."""
    one = {(0, 0): 1}
    zero = {}
    # Entries of yI - M as lists of bv polys
    X = []
    for i in range(3):
        row = []
        for j in range(3):
            if i == j:
                row.append([bv_neg(M[i][j]), one])
            else:
                row.append([bv_neg(M[i][j])])
        X.append(row)

    def bpx_mul(f, g):
        res = [{} for _ in range(len(f) + len(g) - 1)]
        for i, a in enumerate(f):
            if a:
                for j, b in enumerate(g):
                    if b:
                        res[i + j] = bv_add(res[i + j], bv_mul(a, b))
        return res

    def bpx_add(f, g):
        n = max(len(f), len(g))
        return [bv_add(f[i] if i < len(f) else zero, g[i] if i < len(g) else zero) for i in range(n)]

    def bpx_sub(f, g):
        n = max(len(f), len(g))
        return [bv_sub(f[i] if i < len(f) else zero, g[i] if i < len(g) else zero) for i in range(n)]

    acc = [zero]
    for perm in permutations(range(3)):
        sgn = perm_sign(perm)
        prod = [one]
        for i in range(3):
            prod = bpx_mul(prod, X[i][perm[i]])
        acc = bpx_add(acc, prod) if sgn == 1 else bpx_sub(acc, prod)
    return acc


# =============================================================================
# W1: Walk-semigroup removable-cycle criterion (Theorem 1)
# =============================================================================

def run_w1():
    rng = random.Random(20261209)
    # 1a. Verify supermultiplicativity c_v(m1+m2) >= c_v(m1)*c_v(m2) on 20 random 3x3 N[t] matrices
    # and arbitrary (not necessarily monomial) w in N[t].
    def max_mult(poly, w):
        """Largest integer c >= 0 such that poly >= c*w coefficientwise."""
        if all(x == 0 for x in w):
            return 0
        c = None
        for i, wi in enumerate(w):
            if wi > 0:
                q = p_coeff(poly, i) // wi
                c = q if c is None else min(c, q)
        return c if c is not None else 0

    for trial in range(20):
        n = 3
        M = [[[rng.randint(0, 2) for _ in range(3)] for _ in range(n)] for _ in range(n)]
        M = [[p_trim(e) for e in row] for row in M]
        w = [1, 1] if trial % 2 == 0 else [0, 1]  # test both non-monomial 1+t and monomial t
        d = 1 if trial < 12 else 2
        pows = [mat_id(n)]
        for _ in range(6 * d):
            pows.append(mat_mul(pows[-1], M))
        w_pows = [p_pow(w, m) for m in range(7)]
        for v in range(n):
            cv = [max_mult(pows[d * m][v][v], w_pows[m]) for m in range(7)]
            for m1 in range(1, 4):
                for m2 in range(1, 7 - m1):
                    check(cv[m1 + m2] >= cv[m1] * cv[m2],
                          f"W1 supermultiplicativity trial={trial} v={v} m1={m1} m2={m2}")
        # Also verify S_v = {m : (M^{dm})_{vv} >= w^m} is closed under addition
        for v in range(n):
            S = {m for m in range(1, 7) if p_ge(pows[d * m][v][v], w_pows[m])}
            for m1 in S:
                for m2 in S:
                    if m1 + m2 <= 6:
                        check((m1 + m2) in S, f"W1 semigroup closure trial={trial} v={v}")

    # 1b. Verify distinct rates separate monomials for multi-factor Theorem 1(b)
    factors = [(1, 1, -1), (2, 1, -1), (3, 2, 1), (4, 3, -1), (3, 1, 1)]  # rates 1, 1/2, 2/3, 3/4, 1/3
    for k in range(1, 49):
        claimed = []
        for d_i, e_i, _ in factors:
            if k % d_i == 0:
                claimed.append(e_i * (k // d_i))
        check(len(claimed) == len(set(claimed)), f"W1 distinct rates collision at k={k}")


# =============================================================================
# W2: Shift closure for all r (Theorem 2a) and binomial identity (Theorem 2b)
# =============================================================================

def symmetric_m_eval_r3(e1, e2, e3, max_weight):
    """Compute phi_E(m_lambda) for all partitions lambda of length <= 3 and |lambda| <= max_weight.
    Uses exact elementary symmetric recurrences via Newton/monomial expansion in 3 variables."""
    # Compute power sums p_k for r = 3
    p = [[3], e1]
    if max_weight >= 2:
        p.append(p_sub(p_mul(e1, p[1]), p_mul([2], e2)))
    if max_weight >= 3:
        p.append(p_add(p_sub(p_mul(e1, p[2]), p_mul(e2, p[1])), p_mul([3], e3)))
    for k in range(4, max_weight + 1):
        val = p_add(p_sub(p_mul(e1, p[k - 1]), p_mul(e2, p[k - 2])), p_mul(e3, p[k - 3]))
        p.append(val)

    # For 3 variables:
    # m_(a) = p_a (a >= 1)
    # m_(a,b) for a > b >= 1: p_a * p_b - p_{a+b}
    # m_(a,a) for a >= 1: (p_a^2 - p_{2a}) / 2
    # m_(a,b,c) = e3^c * m_(a-c, b-c) (with m_() = 1)
    def m_two(a, b):
        if b == 0:
            return [1] if a == 0 else p[a]
        if a > b:
            return p_sub(p_mul(p[a], p[b]), p[a + b])
        # a == b
        diff = p_sub(p_mul(p[a], p[a]), p[2 * a])
        assert all(x % 2 == 0 for x in diff)
        return p_trim([x // 2 for x in diff])

    out = {}
    for n in range(1, max_weight + 1):
        for a in range(n, 0, -1):
            for b in range(min(a, n - a), -1, -1):
                c = n - a - b
                if c > b:
                    continue
                lam = tuple(x for x in (a, b, c) if x > 0)
                if c == 0:
                    out[lam] = m_two(a, b)
                else:
                    out[lam] = p_mul(p_pow(e3, c), m_two(a - c, b - c))
    return out


def run_w2():
    # 2a. Shift closure for r = 2 (non-alphabet Example 8: c1=2+t, c2=t, shifted by a=1+t)
    # P(x) = x^2 - (2+t)x + t; P(x-a) = x^2 - (2a+c1)x + (a^2 + c1*a + c2)
    c1, c2 = [2, 1], [0, 1]
    for a in ([1], [0, 1], [1, 1], [2, 1]):
        tc1 = p_add(p_mul([2], a), c1)
        tc2 = p_add(p_add(p_mul(a, a), p_mul(c1, a)), c2)
        ps = power_sums_r2(tc1, tc2, 20)
        check(p_nonneg(tc2), f"W2 r=2 shift a={a} c2>=0")
        for k in range(1, 21):
            check(p_nonneg(ps[k]), f"W2 r=2 shift a={a} p_{k}>=0")

    # 2a'. Shift closure for r = 3:
    # Take E = (1 + (2+t)s + t s^2)(1 + (1+t)s), a non-alphabet weight-multiplicative cubic
    # e1 = 3+2t, e2 = 2+4t+t^2, e3 = t+t^2
    e1, e2, e3 = [3, 2], [2, 4, 1], [0, 1, 1]
    # Shift roots by +a: P_tilde(x) = P(x-a) = (x-a)^3 - e1(x-a)^2 + e2(x-a) - e3
    # te1 = 3a + e1
    # te2 = 3a^2 + 2a e1 + e2
    # te3 = a^3 + a^2 e1 + a e2 + e3
    for a in ([1], [0, 1], [1, 1]):
        a2 = p_mul(a, a)
        a3 = p_mul(a2, a)
        te1 = p_add(p_mul([3], a), e1)
        te2 = p_add(p_add(p_mul([3], a2), p_mul(p_mul([2], a), e1)), e2)
        te3 = p_add(p_add(p_add(a3, p_mul(a2, e1)), p_mul(a, e2)), e3)
        ms = symmetric_m_eval_r3(te1, te2, te3, 9)
        for lam, val in ms.items():
            check(p_nonneg(val), f"W2 r=3 shift a={a} m_{lam}>=0")

    # 2b. Exact binomial identity for k = 1..200
    for k in range(1, 201):
        lhs = comb(k, 1) - comb(k, 2) + 2 * comb(k, 4)
        rhs_num = k * (k + 1) * (k - 3) * (k - 4)
        check(rhs_num % 12 == 0 and lhs == rhs_num // 12, f"W2 binomial identity k={k}")
        if k >= 4:
            check(lhs >= 0, f"W2 binomial nonneg k={k}")


# =============================================================================
# W3: Survivor #10 — exact 3x3 shifted certificate, walks, traces, and F_{E_10}
# =============================================================================

def build_B10():
    return [
        [[1], [0], [1]],
        [[0], [0, 0, 1], [0, 1]],
        [[0, 1], [0, 0, 1], [0]],
    ]


def build_A10():
    return [
        [[2], [0], [1]],
        [[0], [1, 0, 1], [0, 1]],
        [[0, 1], [0, 0, 1], [1]],
    ]


def verify_species_marks_n4(c1, c2):
    """Explicitly construct F_E[n] = sum_{lambda |- n} phi_E(m_lambda) E_lambda for n <= 4
    and verify weight-multiplicativity Res_{S_a x S_b} F_n ~= F_a x F_b on Burnside marks
    for EVERY subgroup L <= S_a x S_b (all splits a + b = n <= 4)."""
    ps = power_sums_r2(c1, c2, 4)

    def m_lam_r2(lam):
        if len(lam) > 2:
            return [0]
        if len(lam) == 1:
            return ps[lam[0]]
        a, b = lam
        if a == b:
            return p_pow(c2, b)
        return p_mul(p_pow(c2, b), ps[a - b])

    # Generate all subgroups of S_n via closure of subsets (small n <= 4)
    def compose(p, q):
        return tuple(p[q[i]] for i in range(len(p)))

    def subgroup_closure(gens, n):
        id_p = tuple(range(n))
        grp = {id_p}
        frontier = list(gens)
        while frontier:
            g = frontier.pop()
            if g not in grp:
                grp.add(g)
                for h in list(grp):
                    for prod in (compose(g, h), compose(h, g)):
                        if prod not in grp:
                            frontier.append(prod)
        return frozenset(grp)

    def orbit_sizes(L, elems):
        seen = set()
        sizes = []
        for x in elems:
            if x not in seen:
                orb = {g[x] for g in L}
                seen |= orb
                sizes.append(len(orb))
        return tuple(sorted(sizes, reverse=True))

    # For E_lambda = S_n / S_lambda (ordered set partitions of shape lambda, wait:
    # in WMS, E_lambda = X^n / S_lambda is the set of tuples of disjoint subsets of sizes lambda_i
    # modulo permuting equal-sized blocks? No, S_lambda = S_{lambda_1} x ... x S_{lambda_l}
    # fixes an ordered tuple of disjoint blocks of sizes lambda_1, ..., lambda_l!
    # Wait: by WMS Theorem 4 proof (line 53):
    # "The S_nu-fixed points of S_n/S_lambda number R_{nu, lambda}, the coefficient of x^lambda in p_nu"
    # and "Its mark at L <= S_n is sum_lambda phi_E(m_lambda) * #Fix_L(S_n/S_lambda) = phi_E(p_{nu(L)})"
    # Let's compute #Fix_L(S_n / S_lambda) directly by counting ordered partitions of [n]
    # of block sizes lambda whose blocks are unions of L-orbits!
    def count_fixed_cosets(L, n, lam):
        """Exact #Fix_L(S_n / S_lambda): number of ordered partitions (B_1, ..., B_l) of [n]
        with |B_i| = lam_i such that every B_i is L-invariant (a union of L-orbits)."""
        orbs = orbit_sizes(L, range(n))
        # Count ways to assign each orbit to one of the l blocks so block i gets total size lam[i]
        l = len(lam)
        rem = list(lam)

        def dfs(idx):
            if idx == len(orbs):
                return 1
            sz = orbs[idx]
            tot = 0
            for b in range(l):
                if rem[b] >= sz:
                    rem[b] -= sz
                    tot += dfs(idx + 1)
                    rem[b] += sz
            return tot

        return dfs(0)

    def partitions(n, max_part=None):
        if max_part is None:
            max_part = n
        if n == 0:
            yield ()
            return
        for first in range(min(n, max_part), 0, -1):
            for rest in partitions(n - first, first):
                yield (first,) + rest

    # Mark of F_n = sum_{lam |- n} phi_E(m_lam) E_lam at subgroup L <= S_n
    # Note: for r = 2, only partitions of length <= 2 have non-zero m_lam.
    # For lam = (a, a) with equal parts: in WMS, E_lambda = X^n / S_lambda where
    # S_{(a,a)} = S_a x S_a has index binom(2a, a), and R_{nu, (a,a)} is the coefficient
    # of x_1^a x_2^a in p_nu(x_1, x_2), which counts ordered 2-partitions (B_1, B_2) of sizes (a, a)
    # where each block is a union of orbits! That is exact with count_fixed_cosets!
    # Wait: let's double check! For n=2, lam=(1,1), S_{(1,1)} = {id}, |S_2/S_{(1,1)}| = 2.
    # For L = {id}, orbits=(1,1), count_fixed_cosets = 2 = coeff of x1 x2 in (x1+x2)^2!
    # For L = S_2, orbits=(2,), count_fixed_cosets = 0 = coeff of x1 x2 in x1^2+x2^2!
    # And for lam=(2,), L={id}: count=1, L=S_2: count=1.
    # Total mark at L={id}: m_(2)*1 + m_(1,1)*2 = (c1^2 - 2c2) + 2c2 = c1^2! EXACT!
    def mark_F(n, L):
        acc = [0]
        for lam in partitions(n):
            if len(lam) <= 2:
                mult = m_lam_r2(lam)
                cnt = count_fixed_cosets(L, n, lam)
                if cnt:
                    acc = p_add(acc, p_mul([cnt], mult))
        return acc

    # Check weighted cardinalities |F[n]|_w = c1^n for n = 1..4
    for n in range(1, 5):
        id_grp = frozenset([tuple(range(n))])
        card = mark_F(n, id_grp)
        check(card == p_pow(c1, n), f"W3 |F_E10[{n}]|_w == c1^{n}")
        for lam in partitions(n):
            if len(lam) <= 2:
                check(p_nonneg(m_lam_r2(lam)), f"W3 m_{lam} in N[t]")

    # Check exact Burnside mark factorisation for EVERY subgroup L <= S_a x S_b (a+b = n <= 4)
    for n in range(2, 5):
        for a in range(1, n):
            b = n - a
            # Build all elements of S_a x S_b inside S_n
            Sa = list(permutations(range(a)))
            Sb = list(permutations(range(b)))
            Y_elems = [p + tuple(x + a for x in q) for p in Sa for q in Sb]
            # Generate all subgroups of Y (|Y| <= 6 for n<=4, except 2x2=4 -> tiny!)
            subgroups = {frozenset([tuple(range(n))])}
            changed = True
            while changed:
                changed = False
                for H in list(subgroups):
                    for g in Y_elems:
                        if g not in H:
                            K = subgroup_closure(list(H) + [g], n)
                            if K not in subgroups:
                                subgroups.add(K)
                                changed = True
            for L in subgroups:
                # Project L to S_a and S_b
                La = frozenset(g[:a] for g in L)
                Lb = frozenset(tuple(x - a for x in g[a:]) for g in L)
                lhs = mark_F(n, L)
                rhs = p_mul(mark_F(a, La), mark_F(b, Lb))
                check(lhs == rhs, f"W3 Burnside mark split ({a},{b}) |L|={len(L)}")


def run_w3():
    B = build_B10()
    A = build_A10()
    c1 = [3, 1, 1]
    c2 = [2, 1, 3]
    u1 = [1, 1, 1]
    u2 = [0, 0, 2]

    # 3a. Exact characteristic polynomials by Leibniz permutation expansion
    Y_poly = [u2, p_neg(u1), [1]]          # y^2 - (1+t+t^2)y + 2t^2
    fac_y = [[0, 1], [1]]                  # y + t
    expected_B = px_mul(Y_poly, fac_y)
    actual_B = charpoly_leibniz(B)
    check(actual_B == expected_B, "W3 det(yI - B) == Y(y)(y + t)")

    P10_poly = [c2, p_neg(c1), [1]]        # x^2 - (3+t+t^2)x + (2+t+3t^2)
    fac_x = [[-1, 1], [1]]                 # x - 1 + t
    expected_A = px_mul(P10_poly, fac_x)
    actual_A = charpoly_leibniz(A)
    check(actual_A == expected_A, "W3 det(xI - A) == P_10(x)(x - 1 + t)")

    # Verify A == I + B entrywise
    I3 = mat_id(3)
    for i in range(3):
        for j in range(3):
            check(A[i][j] == p_add(I3[i][j], B[i][j]), f"W3 A == I + B at ({i},{j})")
            check(p_nonneg(B[i][j]) and p_nonneg(A[i][j]), f"W3 nonneg entries at ({i},{j})")

    # 3b. Explicit walks W4, W6 at vertex 2 and the two t^2-walks of length 4
    w4_weight = p_mul(p_mul(p_mul(B[2][0], B[0][2]), B[2][1]), B[1][2])
    check(w4_weight == [0, 0, 0, 0, 1], "W3 walk W4 weight == t^4")
    w6_weight = p_mul(p_mul(p_mul(p_mul(p_mul(B[2][0], B[0][0]), B[0][2]), B[2][1]), B[1][1]), B[1][2])
    check(w6_weight == [0, 0, 0, 0, 0, 0, 1], "W3 walk W6 weight == t^6")
    w4_t2_a = p_mul(p_mul(p_mul(B[2][0], B[0][2]), B[2][0]), B[0][2])
    w4_t2_b = p_mul(p_mul(p_mul(B[0][2], B[2][0]), B[0][2]), B[2][0])
    check(w4_t2_a == [0, 0, 1] and w4_t2_b == [0, 0, 1], "W3 two length-4 weight-t^2 walks")

    # 3c. Exact traces of B^m vs q_m(Y) + (-t)^m for m = 1..60
    qs = power_sums_r2(u1, u2, 60)
    Bpow = mat_id(3)
    for m in range(1, 61):
        Bpow = mat_mul(Bpow, B)
        trB = mat_tr(Bpow)
        corr = [0] * m + [1 if m % 2 == 0 else -1]
        check(trB == p_add(qs[m], corr), f"W3 tr(B^{m}) == q_{m} + (-t)^{m}")
        if m != 2:
            check(p_nonneg(qs[m]), f"W3 q_{m} in N[t]")
        else:
            check(qs[2] == [1, 2, -1, 2, 1], "W3 q_2 exact value")
        if m >= 4 and m % 2 == 0:
            check(p_coeff(Bpow[2][2], m) >= 1, f"W3 [t^{m}](B^{m})_22 >= 1")
    check(p_coeff(qs[1], 2) == 1 and p_coeff(qs[3], 2) == 0 and p_coeff(qs[4], 2) == 2,
          "W3 exact [t^2] of q_1, q_3, q_4")

    # 3d. Exact traces of A^k - (1-t)^k == p_k(E_10) in N[t] for k = 1..100
    ps = power_sums_r2(c1, c2, 100)
    Apow = mat_id(3)
    omt = [1, -1]
    omt_pow = [1]
    for k in range(1, 101):
        Apow = mat_mul(Apow, A)
        omt_pow = p_mul(omt_pow, omt)
        diff = p_sub(mat_tr(Apow), omt_pow)
        check(diff == ps[k], f"W3 tr(A^{k}) - (1-t)^{k} == p_{k}(E_10)")
        check(p_nonneg(ps[k]), f"W3 p_{k}(E_10) in N[t]")

    # 3e. Explicit low-degree weighted S_n-sets F_{E_10}[n] for n <= 4
    verify_species_marks_n4(c1, c2)


# =============================================================================
# W4: Two-parameter family E_{k,m}, sharp threshold, obstructions, monoid lift
# =============================================================================

def run_w4():
    for k in range(1, 5):
        for m in range(max(0, k * k - 2), k * k + 4):
            c1 = [3, k, m]
            c2 = [2, k, 2 * m + k * k]
            u1 = [1, k, m]
            u2 = [0, 0, m + k * k]
            ps = power_sums_r2(c1, c2, 25)

            # Exact closed formulas for [t^2]p_3, [t]p_2, [t^2]p_4, [t^2]a_4
            check(p_coeff(ps[3], 2) == 3 * (m - k * k), f"W4 [t^2]p_3 for ({k},{m})")
            check(p_coeff(ps[2], 1) == 4 * k, f"W4 [t]p_2 for ({k},{m})")
            check(p_coeff(ps[4], 2) == 4 * (m - k * k), f"W4 [t^2]p_4 for ({k},{m})")
            a4 = necklace_d(ps, 4)
            check(p_coeff(a4, 2) == m - k * k - k, f"W4 [t^2]a_4 for ({k},{m})")

            if m < k * k:
                check(p_coeff(ps[3], 2) < 0, f"W4 negative witness at p_3 for ({k},{m})")
            else:
                # Build B_{k,m} and A_{k,m}
                Bkm = [
                    [[1], [0, m - k * k], [1]],
                    [[0], [0, 0, m], [0, 1]],
                    [[0, k], [0, 0, k * m], [0]],
                ]
                Akm = [[p_add([1] if i == j else [0], Bkm[i][j]) for j in range(3)] for i in range(3)]
                for i in range(3):
                    for j in range(3):
                        check(p_nonneg(Bkm[i][j]) and p_nonneg(Akm[i][j]), f"W4 nonneg B/A ({k},{m})")
                Ykm = [u2, p_neg(u1), [1]]
                Pkm = [c2, p_neg(c1), [1]]
                check(charpoly_leibniz(Bkm) == px_mul(Ykm, [[0, k], [1]]),
                      f"W4 det(yI - B_{k},{m})")
                check(charpoly_leibniz(Akm) == px_mul(Pkm, [[-1, k], [1]]),
                      f"W4 det(xI - A_{k},{m})")
                for n in range(1, 26):
                    check(p_nonneg(ps[n]), f"W4 p_{n}(E_{k},{m}) in N[t]")
                # Exhaustive check that no 2x2 N[t] certificate exists
                found2 = False
                for a0 in range(c1[0] + 1):
                    for a1 in range(c1[1] + 1):
                        for a2 in range(c1[2] + 1):
                            a = [a0, a1, a2]
                            d = [c1[0] - a0, c1[1] - a1, c1[2] - a2]
                            if p_nonneg(p_sub(p_mul(a, d), c2)):
                                found2 = True
                                break
                        if found2:
                            break
                    if found2:
                        break
                check(not found2, f"W4 no 2x2 N[t] certificate for ({k},{m})")

    # General monoid family: (a0, w, a1) with a0*a1 = w^2 over Z[u, v]
    # Test both monomial (u^2, uv, v^2) and non-monomial ((1+u), (1+u)v, (1+u)v^2)
    cases = [
        ("monomial (u^2, uv, v^2)", {(2, 0): 1}, {(1, 1): 1}, {(0, 2): 1}),
        ("non-monomial (1+u, (1+u)v, (1+u)v^2)",
         {(0, 0): 1, (1, 0): 1}, {(0, 1): 1, (1, 1): 1}, {(0, 2): 1, (1, 2): 1}),
    ]
    for label, a0, w, a1 in cases:
        check(bv_mul(a0, a1) == bv_mul(w, w), f"W4 monoid relation a0*a1 == w^2 ({label})")
        B_bv = [
            [a0, {}, a0],
            [{}, a1, a1],
            [w, w, {}],
        ]
        # Expected charpoly: (y^2 - (a0+w+a1)y + 2w^2)(y + w)
        u1 = bv_add(bv_add(a0, w), a1)
        w2 = bv_mul(w, w)
        u2 = bv_add(w2, w2)
        one = {(0, 0): 1}
        # Multiply [u2, -u1, 1] by [w, 1]
        exp0 = bv_mul(u2, w)
        exp1 = bv_sub(u2, bv_mul(u1, w))
        exp2 = bv_sub(w, u1)
        exp3 = one
        actual = bv_charpoly_3x3(B_bv)
        check(actual == [exp0, exp1, exp2, exp3], f"W4 bivariate charpoly ({label})")

        # Check power sums p_n(E) in N[u, v] for n = 1..12
        c1_bv = bv_add(bv_add(bv_add(a0, a0), bv_add(a0, w)), a1)
        a0_sq = bv_mul(a0, a0)
        c2_bv = bv_add(bv_add(bv_add(a0_sq, a0_sq), bv_mul(a0, w)), bv_add(u2, w2))
        ps_bv = [{(0, 0): 2}, c1_bv]
        for n in range(2, 13):
            ps_bv.append(bv_sub(bv_mul(c1_bv, ps_bv[-1]), bv_mul(c2_bv, ps_bv[-2])))
        for n in range(1, 13):
            check(bv_nonneg(ps_bv[n]), f"W4 bivariate p_{n} >= 0 ({label})")


# =============================================================================
# Mutations M1-M5: each must be detected
# =============================================================================

def run_mutations():
    detected = 0

    # M1: Perturb entry B[2][0] from t to 2t -> charpoly check must fail
    B_mut = build_B10()
    B_mut[2][0] = [0, 2]
    Y_poly = [[0, 0, 2], [-1, -1, -1], [1]]
    exp_B = px_mul(Y_poly, [[0, 1], [1]])
    m1_caught = (charpoly_leibniz(B_mut) != exp_B)
    check(m1_caught, "M1 perturbed entry in B detected")
    if m1_caught:
        detected += 1

    # M2: Bipartite-semigroup mutant B' (zero the 1-loops B[0][0] and B[1][1])
    # W4 still exists (weight t^4), but W6 is destroyed -> [t^6](B'^6)_22 == 0!
    B_bip = build_B10()
    B_bip[0][0] = [0]
    B_bip[1][1] = [0]
    P = mat_id(3)
    for _ in range(4):
        P = mat_mul(P, B_bip)
    has_w4 = (p_coeff(P[2][2], 4) >= 1)
    for _ in range(2):
        P = mat_mul(P, B_bip)
    missing_w6 = (p_coeff(P[2][2], 6) == 0)
    m2_caught = (has_w4 and missing_w6)
    check(m2_caught, "M2 missing W6 in walk semigroup detected")
    if m2_caught:
        detected += 1

    # M3: Omit the -(1-t)^k shift correction when comparing tr(A^k) to p_k(E_10)
    A = build_A10()
    c1 = [3, 1, 1]
    m3_caught = (mat_tr(A) != c1)
    check(m3_caught, "M3 omitted -(1-t)^k correction detected")
    if m3_caught:
        detected += 1

    # M4: Drop below threshold m = k^2 - 1 (k=2, m=3) -> negative [t^2]p_3 = -3
    ps_bad = power_sums_r2([3, 2, 3], [2, 2, 10], 4)
    m4_caught = (p_coeff(ps_bad[3], 2) == -3 < 0)
    check(m4_caught, "M4 sub-threshold (k=2, m=3) negative p_3 detected")
    if m4_caught:
        detected += 1

    # M5: Perturb orbit multiplicity m_(2,1) of F_{E_10}[3] by +t -> breaks |F[3]|_w = c1^3
    c1_10, c2_10 = [3, 1, 1], [2, 1, 3]
    p10 = power_sums_r2(c1_10, c2_10, 3)
    m3 = p10[3]
    m21_bad = p_add(p_mul(c2_10, c1_10), [0, 1])  # perturbed by +t
    # |F[3]|_w = m_(3)*1 + m_(2,1)*3 (since [S_3 : S_2 x S_1] = 3)
    card_bad = p_add(m3, p_mul([3], m21_bad))
    m5_caught = (card_bad != p_pow(c1_10, 3))
    check(m5_caught, "M5 perturbed orbit multiplicity in F_{E_10}[3] detected")
    if m5_caught:
        detected += 1

    return detected


def main():
    t0 = time.perf_counter()
    run_w1()
    run_w2()
    run_w3()
    run_w4()
    detected = run_mutations()
    dt = time.perf_counter() - t0
    print(f"checks={checks}, failures={failures}, mutations_detected={detected}/5, elapsed={dt:.3f}s")
    if failures > 0 or detected != 5:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
