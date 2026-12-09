#!/usr/bin/env python3
"""Exact witness for enrichment-and-transport--survivor-ten-positivity.

Verifies every finite identity, inequality, and structural check of
library/laws/weighted-multiplicative-survivor-ten-positivity.md using exact
integer and rational (fractions.Fraction) arithmetic over pure Python stdlib.

Checks:
  W1  Corollary 3: Doubling-minorant certificate for survivor #10
      (B = (19 + 4t + 11t^2)/12, gamma = 5/2, K0 = 25), plus doubling
      identities and continuation checks up to k = 100.
  W2  Proposition 4: Uniform doubling-minorant certificates for all ten
      census survivors #1-#10 of WMS §7.
  W3  Proposition 2: Discriminant identity p_k p_{k+2} - p_{k+1}^2 = c_2^k Delta
      and limitation witness E(s) = (1 + s)(1 + t s).
  W4  Theorem 5: Target traces/coefficients of P_10(x)(x^2 + t) and exact
      deleted-v_T minor identity [t^1] e_4(B) = [t^1] e_4(B^{(-v_T)})
      + e_3(B_0^{(-v_T)}) - m_{4,t}^{(v_T)} on 30 random matrices (n = 4, 5, 6),
      including nontrivial m_{3,0}^{(v_T)} > 0 and m_{4,t}^{(v_T)} > 0.
  W5  Proposition 6: High-t deficit generating function mod u^4, exact high-t
      coefficients [t^{2k-j}] N_k (j = 0,1,2,3; k <= 30) for both
      P_10(x)(x^2 + t) and P_10(x)(x^4 - t^2), and the 2x2 splitting block
      [[t^2, 1], [t^3, t]].
  M1-M5  Five named negative controls / mutations, each verified to fail.
"""

from fractions import Fraction
from itertools import combinations, permutations
import math
import random
import sys
import time


# --- Exact polynomial arithmetic over Z or Q ---

def poly_trim(a):
    res = list(a)
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_add(a, b):
    n = max(len(a), len(b))
    zero = 0 if (not a or isinstance(a[0], int)) and (not b or isinstance(b[0], int)) else Fraction(0)
    return poly_trim([
        (a[i] if i < len(a) else zero) + (b[i] if i < len(b) else zero)
        for i in range(n)
    ])


def poly_sub(a, b):
    n = max(len(a), len(b))
    zero = 0 if (not a or isinstance(a[0], int)) and (not b or isinstance(b[0], int)) else Fraction(0)
    return poly_trim([
        (a[i] if i < len(a) else zero) - (b[i] if i < len(b) else zero)
        for i in range(n)
    ])


def poly_mul(a, b):
    zero = 0 if (not a or isinstance(a[0], int)) and (not b or isinstance(b[0], int)) else Fraction(0)
    res = [zero] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    res[i + j] += x * y
    return poly_trim(res)


def poly_scale(c, a):
    return poly_trim([c * x for x in a])


def poly_pow(a, k):
    res = [1 if isinstance(a[0], int) else Fraction(1)]
    base = list(a)
    e = k
    while e > 0:
        if e & 1:
            res = poly_mul(res, base)
        base = poly_mul(base, base)
        e >>= 1
    return res


def poly_ge(a, b):
    """Coefficientwise a >= b."""
    n = max(len(a), len(b))
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        if va < vb:
            return False
    return True


def poly_nonneg(a):
    return all(x >= 0 for x in a)


def coeff(a, deg):
    return a[deg] if 0 <= deg < len(a) else 0


def power_sums(c1, c2, max_k):
    """Return [p_0, p_1, ..., p_{max_k}] for P(x) = x^2 - c1 x + c2."""
    p = [[2], list(c1)]
    for _ in range(2, max_k + 1):
        pk = poly_sub(poly_mul(c1, p[-1]), poly_mul(c2, p[-2]))
        p.append(pk)
    return p


def verify_doubling_minorant(c1_int, c2_int, B_frac, gamma_frac, K0):
    """Check all hypotheses of Theorem 1 exactly. Returns (ok, reason)."""
    c1 = [Fraction(x) for x in c1_int]
    c2 = [Fraction(x) for x in c2_int]
    if not poly_nonneg(c1) or not poly_nonneg(c2):
        return False, "c1 or c2 not in N[t]"
    if not poly_nonneg(B_frac):
        return False, "B not in Q>=0[t]"
    if gamma_frac < 2:
        return False, f"gamma={gamma_frac} < 2"
    if not poly_ge(poly_mul(B_frac, B_frac), c2):
        return False, "B^2 < c2 at some coefficient"
    if not poly_ge(poly_scale(gamma_frac * gamma_frac - gamma_frac, B_frac), c1):
        return False, "(gamma^2 - gamma)B < c1 at some coefficient"

    p_int = power_sums(c1_int, c2_int, 2 * K0 - 1)
    for k in range(1, K0):
        if not poly_nonneg(p_int[k]):
            return False, f"p_{k} has negative coefficient"

    Bk = [Fraction(1)]
    for k in range(1, 2 * K0):
        Bk = poly_mul(Bk, B_frac)
        if k >= K0:
            pk_f = [Fraction(x) for x in p_int[k]]
            rhs = poly_scale(gamma_frac, Bk)
            if not poly_ge(pk_f, rhs):
                return False, f"p_{k} < gamma * B^{k} at some coefficient"
    return True, "ok"


# --- Matrix determinant and elementary symmetric coefficients over Z[t] ---

def det_poly(M):
    n = len(M)
    if n == 0:
        return [1]
    res = [0]
    for perm in permutations(range(n)):
        inv = 0
        for i in range(n):
            for j in range(i + 1, n):
                if perm[i] > perm[j]:
                    inv += 1
        prod = [1]
        for i in range(n):
            if M[i][perm[i]] == [0]:
                prod = [0]
                break
            prod = poly_mul(prod, M[i][perm[i]])
        if prod != [0]:
            res = poly_add(res, prod) if inv % 2 == 0 else poly_sub(res, prod)
    return res


def ek_poly(B, k):
    n = len(B)
    res = [0]
    for sub in combinations(range(n), k):
        subM = [[B[i][j] for j in sub] for i in sub]
        res = poly_add(res, det_poly(subM))
    return res


# --- Main witness runner ---

checks = 0
failures = 0


def check(cond, msg):
    global checks, failures
    checks += 1
    if not cond:
        failures += 1
        print(f"FAIL: {msg}")


def main():
    t0 = time.time()

    # =========================================================================
    # W1: Corollary 3 — Survivor #10 is weight-multiplicative
    # =========================================================================
    c1_10 = [3, 1, 1]
    c2_10 = [2, 1, 3]
    B10_num = [19, 4, 11]
    B10_den = 12
    B10 = [Fraction(x, B10_den) for x in B10_num]
    gamma10 = Fraction(5, 2)
    K0_10 = 25

    ok, reason = verify_doubling_minorant(c1_10, c2_10, B10, gamma10, K0_10)
    check(ok, f"W1: Theorem 1 hypotheses for survivor #10 ({reason})")

    # Exact integer formulation of Corollary 3:
    # (1) (19 + 4t + 11t^2)^2 >= 144*(2 + t + 3t^2)
    B10_sq = poly_mul(B10_num, B10_num)
    check(B10_sq == [361, 152, 434, 88, 121], "W1: exact (19+4t+11t^2)^2")
    check(poly_ge(B10_sq, poly_scale(144, c2_10)), "W1: 144 B^2 >= 144 c2")
    # (2) 15*(19 + 4t + 11t^2) >= 48*(3 + t + t^2)
    check(poly_ge(poly_scale(15, B10_num), poly_scale(48, c1_10)),
          "W1: (gamma^2 - gamma)B >= c1")

    # Independent integer check up to k = 100 (covers base 1..49 and verifies
    # inductive consequence 50..100 directly)
    p10 = power_sums(c1_10, c2_10, 100)
    for k in range(1, 101):
        check(poly_nonneg(p10[k]), f"W1: p_{k}(#10) in N[t]")
    # Exact doubling identities p_{2k} = p_k^2 - 2 c_2^k and p_{2k+1} = p_k p_{k+1} - c_1 c_2^k
    c2_pow = [1]
    for k in range(1, 50):
        c2_pow = poly_mul(c2_pow, c2_10)
        lhs_even = p10[2 * k]
        rhs_even = poly_sub(poly_mul(p10[k], p10[k]), poly_scale(2, c2_pow))
        check(lhs_even == rhs_even, f"W1: p_{2*k} == p_{k}^2 - 2 c2^{k}")
        lhs_odd = p10[2 * k + 1]
        rhs_odd = poly_sub(poly_mul(p10[k], p10[k + 1]), poly_mul(c1_10, c2_pow))
        check(lhs_odd == rhs_odd, f"W1: p_{2*k+1} == p_{k} p_{k+1} - c1 c2^{k}")

    # Integer minorant check 2 * 12^k * p_k >= 5 * (19 + 4t + 11t^2)^k for 25 <= k <= 100
    B_pow_int = poly_pow(B10_num, 24)
    den_pow = 12 ** 24
    for k in range(25, 101):
        B_pow_int = poly_mul(B_pow_int, B10_num)
        den_pow *= 12
        lhs = poly_scale(2 * den_pow, p10[k])
        rhs = poly_scale(5, B_pow_int)
        check(poly_ge(lhs, rhs), f"W1: 2*12^{k}*p_{k} >= 5*(19+4t+11t^2)^{k}")

    # =========================================================================
    # W2: Proposition 4 — All ten census survivors #1-#10
    # =========================================================================
    census_table = [
        ("#1",  [1, 2, 1], [0, 0, 3], [Fraction(1, 5), Fraction(9, 5), Fraction(1, 5)], Fraction(3), 8),
        ("#2",  [2, 1, 1], [1, 0, 2], [Fraction(1), Fraction(1), Fraction(3, 5)], Fraction(2), 7),
        ("#3",  [2, 1, 2], [1, 0, 3], [Fraction(1), Fraction(3, 5), Fraction(7, 5)], Fraction(2), 4),
        ("#4",  [2, 2, 1], [0, 3, 3], [Fraction(9, 10), Fraction(17, 10), Fraction(1, 10)], Fraction(4), 31),
        ("#5",  [2, 2, 1], [1, 0, 3], [Fraction(1), Fraction(7, 5), Fraction(3, 5)], Fraction(2), 4),
        ("#6",  [2, 2, 1], [1, 1, 3], [Fraction(1), Fraction(6, 5), Fraction(4, 5)], Fraction(2), 5),
        ("#7",  [3, 1, 1], [1, 0, 3], [Fraction(9, 5), Fraction(2, 5), Fraction(4, 5)], Fraction(5, 2), 6),
        ("#8",  [3, 1, 1], [1, 1, 3], [Fraction(9, 5), Fraction(2, 5), Fraction(4, 5)], Fraction(5, 2), 9),
        ("#9",  [3, 1, 1], [2, 0, 3], [Fraction(9, 5), Fraction(2, 5), Fraction(4, 5)], Fraction(5, 2), 9),
        ("#10", [3, 1, 1], [2, 1, 3], [Fraction(19, 12), Fraction(1, 3), Fraction(11, 12)], Fraction(5, 2), 25),
    ]
    for name, c1, c2, B, gamma, K0 in census_table:
        ok, reason = verify_doubling_minorant(c1, c2, B, gamma, K0)
        check(ok, f"W2: doubling-minorant certificate for survivor {name} ({reason})")

    # =========================================================================
    # W3: Proposition 2 — Discriminant identity & limitation witness
    # =========================================================================
    # Identity: p_k p_{k+2} - p_{k+1}^2 == c2^k * (c1^2 - 4 c2)
    delta10 = poly_sub(poly_mul(c1_10, c1_10), poly_scale(4, c2_10))
    check(delta10 == [1, 2, -5, 2, 1], "W3: Delta(#10) == 1 + 2t - 5t^2 + 2t^3 + t^4")
    c2_k = [1]
    for k in range(0, 15):
        lhs = poly_sub(poly_mul(p10[k], p10[k + 2]), poly_mul(p10[k + 1], p10[k + 1]))
        rhs = poly_mul(c2_k, delta10)
        check(lhs == rhs, f"W3: p_{k} p_{k+2} - p_{k+1}^2 == c2^{k} Delta (#10)")
        c2_k = poly_mul(c2_k, c2_10)

    # Limitation witness: E(s) = (1 + s)(1 + ts) = 1 + (1 + t)s + t s^2
    c1_lim = [1, 1]
    c2_lim = [0, 1]
    delta_lim = poly_sub(poly_mul(c1_lim, c1_lim), poly_scale(4, c2_lim))
    check(delta_lim == [1, -2, 1], "W3: Delta((1+s)(1+ts)) == (1-t)^2")
    check(sum(delta_lim) == 0, "W3: Delta((1+s)(1+ts)) vanishes at t = 1")
    p_lim = power_sums(c1_lim, c2_lim, 30)
    for k in range(1, 31):
        expected = [1] + [0] * (k - 1) + [1]
        check(p_lim[k] == expected, f"W3: p_{k}((1+s)(1+ts)) == 1 + t^{k}")

    # =========================================================================
    # W4: Theorem 5 — Deleted-v_T minor identity and 4x4 obstruction
    # =========================================================================
    # Target polynomial P_10(x)(x^2 + t):
    # e1 = 3 + t + t^2, e2 = 2 + 2t + 3t^2, e3 = 3t + t^2 + t^3, e4 = 2t + t^2 + 3t^3
    # Verify N_1..N_4 for P_10(x)(x^2 + t)
    N_small = [None]
    for k in range(1, 31):
        nk = list(p10[k])
        if k % 2 == 0:
            m = k // 2
            while len(nk) <= m:
                nk.append(0)
            nk[m] += 2 * ((-1) ** m)
        N_small.append(poly_trim(nk))

    check(N_small[1] == [3, 1, 1], "W4: N_1 == 3 + t + t^2")
    check(coeff(N_small[2], 1) == 2, "W4: [t] N_2 == 2")
    check(coeff(N_small[2], 2) == 1, "W4: [t^2] N_2 == 1")
    check(coeff(N_small[3], 2) == 0, "W4: [t^2] N_3 == 0")
    check(coeff(N_small[4], 2) == 2, "W4: [t^2] N_4 == 2")
    # Verify coefficients of P_10(x)(x^2 + t):
    # P_10(x) = x^2 - c1 x + c2; times (x^2 + t):
    # x^4 - c1 x^3 + (c2 + t) x^2 - c1*t x + c2*t
    e1_tgt = c1_10
    e2_tgt = poly_add(c2_10, [0, 1])
    e3_tgt = poly_mul(c1_10, [0, 1])
    e4_tgt = poly_mul(c2_10, [0, 1])
    check(e1_tgt == [3, 1, 1], "W4: e_1 target")
    check(e2_tgt == [2, 2, 3], "W4: e_2 target")
    check(e3_tgt == [0, 3, 1, 1], "W4: e_3 target")
    check(e4_tgt == [0, 2, 1, 3], "W4: e_4 target")
    check(coeff(e3_tgt, 0) == 0, "W4: e_3(B_0) == 0")
    check(coeff(e4_tgt, 1) == 2, "W4: [t^1] e_4 == 2")

    # Random matrix verification of the exact identity in Theorem 5
    rng = random.Random(20261209)
    verified_random = 0
    seen_m30_pos = False
    seen_m4t_pos = False
    attempts = 0
    while verified_random < 30 and attempts < 2000:
        attempts += 1
        n = rng.choice([4, 5, 6])
        vT = 0
        B = [[[0, 0] for _ in range(n)] for _ in range(n)]
        B[vT][vT] = [0, 1]  # unique t-loop, no wt-0 loop
        for i in range(1, n):
            B[i][i] = [rng.randint(0, 2), 0]
        for i in range(1, n):
            for j in range(1, n):
                if i != j:
                    B[i][j] = [rng.randint(0, 2), rng.randint(0, 1)]
        # Populate edges touching vT so wt-0 3-cycles and wt-t 4-cycles can occur,
        # while enforcing no wt-0 2-cycle, no wt-t 2-cycle, and no wt-t 3-cycle at vT.
        for j in range(1, n):
            if rng.random() < 0.5:
                B[vT][j] = [rng.randint(0, 2), rng.randint(0, 1)]
            else:
                B[j][vT] = [rng.randint(0, 2), rng.randint(0, 1)]
        # Check hypotheses on vT
        hyp_ok = True
        for j in range(1, n):
            if B[vT][j][0] * B[j][vT][0] > 0:
                hyp_ok = False
            if B[vT][j][0] * B[j][vT][1] + B[vT][j][1] * B[j][vT][0] > 0:
                hyp_ok = False
        for i in range(1, n):
            for j in range(1, n):
                if i != j:
                    p3 = poly_mul(poly_mul(B[vT][i], B[i][j]), B[j][vT])
                    if coeff(p3, 1) > 0:
                        hyp_ok = False
        if not hyp_ok:
            continue

        B0 = [[[B[i][j][0]] for j in range(n)] for i in range(n)]
        B_noT = [[B[i][j] for j in range(1, n)] for i in range(1, n)]
        B0_noT = [[B0[i][j] for j in range(1, n)] for i in range(1, n)]

        lhs = coeff(ek_poly(B, 4), 1)
        e4_noT = coeff(ek_poly(B_noT, 4), 1) if n - 1 >= 4 else 0
        e3_B0 = coeff(ek_poly(B0, 3), 0)
        e3_B0_noT = coeff(ek_poly(B0_noT, 3), 0)

        m30 = 0
        for i in range(1, n):
            for j in range(1, n):
                if i != j:
                    m30 += B[vT][i][0] * B[i][j][0] * B[j][vT][0]

        m4t = 0
        for i in range(1, n):
            for j in range(1, n):
                if j == i:
                    continue
                for k in range(1, n):
                    if k == i or k == j:
                        continue
                    p4 = poly_mul(poly_mul(B[vT][i], B[i][j]), poly_mul(B[j][k], B[k][vT]))
                    m4t += coeff(p4, 1)

        if m30 > 0:
            seen_m30_pos = True
        if m4t > 0:
            seen_m4t_pos = True

        check(e3_B0 == e3_B0_noT + m30, f"W4: e_3(B_0) == e_3(B_0^{{(-v_T)}}) + m30 (trial {verified_random})")
        check(lhs == e4_noT + e3_B0_noT - m4t, f"W4: [t^1]e_4(B) identity (trial {verified_random})")
        verified_random += 1

    check(verified_random == 30, f"W4: tested 30 random matrices (got {verified_random})")
    check(seen_m30_pos and seen_m4t_pos, "W4: random tests exercised both m30 > 0 and m4t > 0")

    # =========================================================================
    # W5: Proposition 6 — High-t deficit formulas & 2x2 splitting block
    # =========================================================================
    # Verify deficit generating function mod u^4:
    # P_tilde(w, u) = (1 - w - u w) + u^2(-3w + 3w^2) + u^3 w^2 + 2 u^4 w^2
    # Check P_tilde(w, u) == (1 - w - u w) * (1 - 3 u^2 w - 2 u^3 w^2 / (1 - w)) mod u^4
    # Equivalently, multiply by (1 - w):
    # (1 - w) * P_tilde(w, u) == (1 - w - u w) * ((1 - w)(1 - 3 u^2 w) - 2 u^3 w^2) mod u^4.
    # Represent bivariate polynomials in u (up to u^3) of polynomials in w:
    def bivar_mul_mod_u4(A, B):
        res = [[0], [0], [0], [0]]
        for i in range(4):
            for j in range(4 - i):
                res[i + j] = poly_add(res[i + j], poly_mul(A[i], B[j]))
        return res

    one_minus_w = [1, -1]
    P_tilde_mod4 = [
        [1, -1],       # u^0: 1 - w
        [0, -1],       # u^1: -w
        [0, -3, 3],    # u^2: -3w + 3w^2
        [0, 0, 1],     # u^3: w^2
    ]
    lhs_gf = [poly_mul(one_minus_w, P_tilde_mod4[i]) for i in range(4)]
    factor1 = [[1, -1], [0, -1], [0], [0]]
    factor2 = [[1, -1], [0], [0, -3, 3], [0, 0, -2]]
    rhs_gf = bivar_mul_mod_u4(factor1, factor2)
    check(lhs_gf == rhs_gf, "W5: exact deficit factorisation mod u^4")

    # Verify exact high-t coefficients for k = 1..30 for BOTH P_10(x)(x^2 + t) and P_10(x)(x^4 - t^2)
    N_full = [None]
    for k in range(1, 31):
        nk = list(p10[k])
        if k % 4 == 0:
            m = k // 2
            while len(nk) <= m:
                nk.append(0)
            nk[m] += 4
        N_full.append(poly_trim(nk))

    for label, N_seq in [("small", N_small), ("full", N_full)]:
        for k in range(1, 31):
            check(len(N_seq[k]) - 1 == 2 * k, f"W5({label}): deg_t N_{k} == 2*{k}")
            check(coeff(N_seq[k], 2 * k) == 1, f"W5({label}): [t^{2*k}] N_{k} == 1")
            check(coeff(N_seq[k], 2 * k - 1) == k, f"W5({label}): [t^{2*k-1}] N_{k} == {k}")
            if k >= 2:
                check(coeff(N_seq[k], 2 * k - 2) == math.comb(k, 2),
                      f"W5({label}): [t^{2*k-2}] N_{k} == C({k},2)")
            if k >= 3:
                check(coeff(N_seq[k], 2 * k - 3) == math.comb(k, 3) + 2 * k,
                      f"W5({label}): [t^{2*k-3}] N_{k} == C({k},3) + 2*{k}")

    # Verify 2x2 block [[t^2, 1], [t^3, t]] has charpoly x(x - t - t^2):
    # tr = t + t^2, det = t^3 - t^3 = 0
    M_split = [[[0, 0, 1], [1]], [[0, 0, 0, 1], [0, 1]]]
    check(poly_add(M_split[0][0], M_split[1][1]) == [0, 1, 1], "W5: tr([[t^2,1],[t^3,t]]) == t + t^2")
    check(det_poly(M_split) == [0], "W5: det([[t^2,1],[t^3,t]]) == 0")

    # =========================================================================
    # M1-M5: Named negative controls / mutations (each MUST fail)
    # =========================================================================
    mutations_detected = 0

    # M1: Perturb B for #10 from (19 + 4t + 11t^2)/12 to (19 + 4t + 10t^2)/12 (breaks B^2 >= c2)
    B10_bad = [Fraction(19, 12), Fraction(4, 12), Fraction(10, 12)]
    ok_m1, _ = verify_doubling_minorant(c1_10, c2_10, B10_bad, gamma10, K0_10)
    check(not ok_m1, "M1: perturbed B (breaks B^2 >= c2) must be rejected")
    if not ok_m1:
        mutations_detected += 1

    # M2: Lower gamma for #10 from 5/2 to 3/2 (breaks gamma >= 2)
    ok_m2, _ = verify_doubling_minorant(c1_10, c2_10, B10, Fraction(3, 2), K0_10)
    check(not ok_m2, "M2: gamma = 3/2 < 2 must be rejected")
    if not ok_m2:
        mutations_detected += 1

    # M3: Too-small base start K0 = 24 for #10 (p_24 < (5/2) B^24 at some coefficient)
    ok_m3, _ = verify_doubling_minorant(c1_10, c2_10, B10, gamma10, 24)
    check(not ok_m3, "M3: K0 = 24 (too small for B10) must be rejected")
    if not ok_m3:
        mutations_detected += 1

    # M4: Perturb c2 of #10 to 2 + t + 4t^2 (not weight-multiplicative; p_k goes negative)
    ok_m4, _ = verify_doubling_minorant(c1_10, [2, 1, 4], B10, gamma10, K0_10)
    check(not ok_m4, "M4: non-weight-multiplicative c2 = 2 + t + 4t^2 must be rejected")
    if not ok_m4:
        mutations_detected += 1

    # M5: Drop "no wt-t 3-cycle through v_T" in Theorem 5 on an explicit 4x4 matrix
    # v_T = 0 has t-loop; 0 -> 1 (wt t), 1 -> 2 (wt 1), 2 -> 0 (wt 1) is a wt-t 3-cycle;
    # vertex 3 has weight-0 loop 1, so (0->1->2->0)(3) gives +t in e_4(B) while
    # B^{(-v_T)} is 3x3 (e_4 = 0), e_3(B_0^{(-v_T)}) = 0, m_{4,t}^{(v_T)} = 0!
    B_m5 = [
        [[0, 1], [0, 1], [0, 0], [0, 0]],
        [[0, 0], [0, 0], [1, 0], [0, 0]],
        [[1, 0], [0, 0], [0, 0], [0, 0]],
        [[0, 0], [0, 0], [0, 0], [1, 0]],
    ]
    lhs_m5 = coeff(ek_poly(B_m5, 4), 1)
    # Without the hypothesis, the Theorem 5 formula would predict 0 + 0 - 0 = 0, but actual is +1
    check(lhs_m5 == 1, "M5: explicit 4x4 matrix violating wt-t 3-cycle hypothesis breaks Theorem 5 identity")
    if lhs_m5 != 0:
        mutations_detected += 1

    elapsed = time.time() - t0
    print(f"checks: {checks}, failures: {failures}, mutations detected: {mutations_detected}/5, elapsed: {elapsed:.2f}s")
    if failures > 0 or mutations_detected != 5:
        sys.exit(1)


if __name__ == "__main__":
    main()
