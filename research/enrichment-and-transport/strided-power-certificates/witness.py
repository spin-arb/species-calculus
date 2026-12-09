#!/usr/bin/env python3
"""Exact witness for weighted-multiplicative-strided-certificates.

Pure Python standard library; exact integer and rational arithmetic throughout.
Verifies:
  W1: Universal strided recurrence identities and Cayley-Hamilton trace propagation
  W2: Survivor #10 certificates (m=5 symmetric & parity-rounded integral; m=4 minimal integral 2x2)
      and exact obstructions for m=1, 2, 3 (and symmetric m=4)
  W3: Direct combinatorial walk model for survivor #10 on [n], n <= 8
  W4: All 10 WMS §7 census survivors + full 3,969-pair (895 passing) census classification
  W5: Three-way strict separation witness E_sep = 1 + (3+t+2t^2+t^3)s + (2+2t+3t^4)s^2
  W6: Perron-Frobenius root-crossing witness E_irr = 1 + (4+4t)s + (2+12t+2t^2)s^2
      (real alphabet in Z[sqrt(2)][t], Delta = 8(t-1)^2, necklaces a_n in N[t] for n <= 40,
      proof inequalities for all n <= 40)
  W7: Necessary spectral conditions (Delta >= 0 on t > 0 and circle dominance)
  M1-M5: Named negative controls / mutations (all must be rejected)
"""

import cmath
import itertools
import math
import random
import sys
from fractions import Fraction


# --- Exact polynomial arithmetic over Z[t] (lists of ints, low to high) ---

def ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a

def padd(a, b):
    n = max(len(a), len(b))
    return ptrim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])

def psub(a, b):
    n = max(len(a), len(b))
    return ptrim([(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)])

def pmul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            res[i + j] += x * y
    return ptrim(res)

def pscale(k, a):
    return ptrim([k * x for x in a])

def ppow(a, n):
    res = [1]
    base = list(a)
    e = n
    while e > 0:
        if e & 1:
            res = pmul(res, base)
        base = pmul(base, base)
        e >>= 1
    return res

def pnonneg(a):
    return all(x >= 0 for x in a)

def peval(a, x):
    v = 0
    for c in reversed(a):
        v = v * x + c
    return v

def pcoeff(a, i):
    return a[i] if i < len(a) else 0

def power_sums(c1, c2, max_k):
    p = [[2], ptrim(c1)]
    for _ in range(2, max_k + 1):
        p.append(psub(pmul(c1, p[-1]), pmul(c2, p[-2])))
    return p

def mat2_mul(A, B):
    return [
        [padd(pmul(A[0][0], B[0][0]), pmul(A[0][1], B[1][0])),
         padd(pmul(A[0][0], B[0][1]), pmul(A[0][1], B[1][1]))],
        [padd(pmul(A[1][0], B[0][0]), pmul(A[1][1], B[1][0])),
         padd(pmul(A[1][0], B[0][1]), pmul(A[1][1], B[1][1]))],
    ]

def mat2_tr(A):
    return padd(A[0][0], A[1][1])

def mat2_det(A):
    return psub(pmul(A[0][0], A[1][1]), pmul(A[0][1], A[1][0]))

def mat2_nonneg(A):
    return all(pnonneg(A[i][j]) for i in range(2) for j in range(2))

def necklace_components(p_seq, max_n):
    """Compute a_1, ..., a_{max_n} from p_n = sum_{d|n} d * psi^{n/d}(a_d)."""
    a = {}
    for n in range(1, max_n + 1):
        rem = list(p_seq[n])
        for d in range(1, n):
            if n % d == 0:
                q = n // d
                for e, v in enumerate(a[d]):
                    if v != 0:
                        idx = e * q
                        while len(rem) <= idx:
                            rem.append(0)
                        rem[idx] -= d * v
        assert all(x % n == 0 for x in rem), f"Non-integer necklace at n={n}"
        a[n] = ptrim([x // n for x in rem])
    return a

def verify_symmetric_strided(c1, c2, m, k0):
    """Check all hypotheses of Theorem 1 for (c1, c2, m, k0)."""
    p = power_sums(c1, c2, k0 + 2 * m)
    if not pnonneg(c2):
        return False, "c2 negative"
    if not pnonneg(p[m]):
        return False, "p_m negative"
    Dm = psub(pmul(p[m], p[m]), pscale(4, ppow(c2, m)))
    if not pnonneg(Dm):
        return False, "D_m negative"
    for k in range(1, k0 + m):
        if not pnonneg(p[k]):
            return False, f"p_{k} negative"
    for s in range(k0, k0 + m):
        b = psub(pscale(2, p[s + m]), pmul(p[m], p[s]))
        if not pnonneg(b):
            return False, f"b_{m},{s} negative"
    return True, "ok"

def build_parity_rounded_cert(c1, c2, m, k0):
    """Build integral 2x2 matrices A and {W_s} via Theorem 2(b) parity rounding."""
    p = power_sums(c1, c2, k0 + 2 * m)
    pm = p[m]
    a = ptrim([x // 2 for x in pm])
    d = ptrim([x - x // 2 for x in pm])
    c = psub(pmul(a, d), ppow(c2, m))
    A = [[a, [1]], [c, d]]
    Ws = {}
    for s in range(k0, k0 + m):
        w11 = ptrim([x // 2 for x in p[s]])
        w22 = ptrim([x - x // 2 for x in p[s]])
        w21 = psub(p[s + m], padd(pmul(w11, a), pmul(w22, d)))
        Ws[s] = [[w11, [0]], [w21, w22]]
    return A, Ws

def verify_matrix_strided(c1, c2, m, k0, A, Ws, check_q=15):
    """Verify Theorem 2(a) integral 2x2 strided certificate and propagate to q <= check_q."""
    max_k = max(k0 + (check_q + 1) * m, k0 + 2 * m)
    p = power_sums(c1, c2, max_k)
    if not pnonneg(c2):
        return False, "c2 negative"
    if not mat2_nonneg(A):
        return False, "A negative"
    if mat2_tr(A) != p[m]:
        return False, "tr(A) != p_m"
    if mat2_det(A) != ppow(c2, m):
        return False, "det(A) != c2^m"
    for k in range(1, k0):
        if not pnonneg(p[k]):
            return False, f"p_{k} negative"
    for s in range(k0, k0 + m):
        W = Ws[s]
        if not mat2_nonneg(W):
            return False, f"W_{s} negative"
        if mat2_tr(W) != p[s]:
            return False, f"tr(W_{s}) != p_{s}"
        if mat2_tr(mat2_mul(W, A)) != p[s + m]:
            return False, f"tr(W_{s} A) != p_{s+m}"
        # Also explicitly check propagation for q <= check_q
        Aq = [[[1], [0]], [[0], [1]]]
        for q in range(check_q + 1):
            if mat2_tr(mat2_mul(W, Aq)) != p[s + q * m]:
                return False, f"tr(W_{s} A^{q}) != p_{s + q*m}"
            Aq = mat2_mul(Aq, A)
    return True, "ok"


# --- Rational polynomial gcd for exact root-crossing checks ---

def pderiv(p):
    return ptrim([i * p[i] for i in range(1, len(p))]) if len(p) > 1 else [0]

def pdivmod_q(a, b):
    a = [Fraction(x) for x in a]
    b = [Fraction(x) for x in b]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    while len(b) > 1 and b[-1] == 0:
        b.pop()
    if len(a) < len(b):
        return [Fraction(0)], a
    q = [Fraction(0)] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1] / b[-1]
        q[i] = c
        for j in range(len(b)):
            a[i + j] -= c * b[j]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return q, a

def pgcd_q(a, b):
    a = [Fraction(x) for x in a]
    b = [Fraction(x) for x in b]
    while len(b) > 1 or b[0] != 0:
        _, r = pdivmod_q(a, b)
        a, b = b, r
    if a[-1] != 0:
        a = [x / a[-1] for x in a]
    return a


def main():
    checks = 0
    failures = 0

    def check(cond, label):
        nonlocal checks, failures
        checks += 1
        if not cond:
            failures += 1
            print(f"FAIL: {label}")

    # =========================================================================
    # W1: Universal strided identities over Z[t]
    # =========================================================================
    rng = random.Random(20261209)
    test_pairs = [
        ([3, 1, 1], [2, 1, 3]),      # #10
        ([1, 2, 1], [0, 0, 3]),      # #1
        ([3, 1, 2, 1], [2, 2, 0, 0, 3]),  # E_sep
        ([4, 4], [2, 12, 2]),        # E_irr
    ]
    for _ in range(15):
        c1 = ptrim([rng.randint(0, 4) for _ in range(3)])
        c2 = ptrim([rng.randint(0, 4) for _ in range(3)])
        if c1 == [0]:
            c1 = [1]
        if c2 == [0]:
            c2 = [1]
        test_pairs.append((c1, c2))

    for idx, (c1, c2) in enumerate(test_pairs):
        p = power_sums(c1, c2, 25)
        for m in range(1, 7):
            Dm = psub(pmul(p[m], p[m]), pscale(4, ppow(c2, m)))
            for k in range(0, 12):
                bmk = psub(pscale(2, p[k + m]), pmul(p[m], p[k]))
                bmk_next = psub(pscale(2, p[k + 2 * m]), pmul(p[m], p[k + m]))
                # Identity 1: 2 p_{k+m} = p_m p_k + b_{m,k}
                check(pscale(2, p[k + m]) == padd(pmul(p[m], p[k]), bmk),
                      f"W1 id1 pair={idx} m={m} k={k}")
                # Identity 2: 2 b_{m,k+m} = D_m p_k + p_m b_{m,k}
                check(pscale(2, bmk_next) == padd(pmul(Dm, p[k]), pmul(p[m], bmk)),
                      f"W1 id2 pair={idx} m={m} k={k}")
                # Strided 2-term recurrence: p_{k+2m} = p_m p_{k+m} - c2^m p_k
                check(p[k + 2 * m] == psub(pmul(p[m], p[k + m]), pmul(ppow(c2, m), p[k])),
                      f"W1 rec pair={idx} m={m} k={k}")

    # =========================================================================
    # W2: Survivor #10 (m=5 symmetric & parity-rounded; m=4 minimal integral 2x2;
    #     and exact obstructions at m=1, 2, 3 and symmetric m=4)
    # =========================================================================
    c1_10, c2_10 = [3, 1, 1], [2, 1, 3]
    p10 = power_sums(c1_10, c2_10, 110)

    # m=5 symmetric Theorem 1
    ok, msg = verify_symmetric_strided(c1_10, c2_10, 5, 4)
    check(ok, f"W2 #10 Thm 1 (m=5, k0=4): {msg}")

    # m=5 parity-rounded integral 2x2 Theorem 2(b)
    A5, Ws5 = build_parity_rounded_cert(c1_10, c2_10, 5, 4)
    # Also check parity-rounding exact identities 4(ad - c2^m) = D_m - eps_m^2 and 2 w21 = b - eps_m eps_s
    eps5 = ptrim([x % 2 for x in p10[5]])
    D5 = psub(pmul(p10[5], p10[5]), pscale(4, ppow(c2_10, 5)))
    check(pscale(4, A5[1][0]) == psub(D5, pmul(eps5, eps5)), "W2 #10 parity identity for A5")
    for s in range(4, 9):
        eps_s = ptrim([x % 2 for x in p10[s]])
        b5s = psub(pscale(2, p10[s + 5]), pmul(p10[5], p10[s]))
        check(pscale(2, Ws5[s][1][0]) == psub(b5s, pmul(eps5, eps_s)), f"W2 #10 parity identity W_{s}")
    ok, msg = verify_matrix_strided(c1_10, c2_10, 5, 4, A5, Ws5, check_q=20)
    check(ok, f"W2 #10 Thm 2(b) integral (m=5, k0=4): {msg}")

    # m=4 minimal asymmetric integral 2x2 certificate (k0=3, W_4 = A4)
    a4 = [2, 16, 0, 16, 2, 12, 6, 1, 1]
    d4 = [15, 16, 0, 0, 7, 0, 0, 3]
    c4 = psub(pmul(a4, d4), ppow(c2_10, 4))
    A4 = [[a4, [1]], [c4, d4]]
    Ws4 = {
        3: [[[2, 5, 0, 4, 1, 1], [0]],
            [[20, 189, 46, 13, 3, 19, 53, 83, 81, 76, 53, 32, 13, 3, 1], [7, 7, 0, 3, 2, 2, 1]]],
        4: A4,  # canonical W_m = A
        5: [[[16, 40, 5, 15, 15, 15, 12, 10, 5, 2], [0]],
            [[226, 1096, 957, 79, 382, 256, 242, 488, 562, 682, 618, 513, 367, 221, 121, 60, 20, 4, 1],
             [17, 40, 5, 15, 15, 16, 13, 10, 5, 3, 1]]],
        6: [[[32, 96, 30, 26, 48, 36, 42, 33, 25, 16, 7, 3], [0]],
            [[466, 2448, 2838, 626, 1221, 1168, 929, 1410, 1548, 1848, 1828, 1684, 1346, 1003, 636, 369, 176, 75, 26, 4, 1],
             [33, 96, 30, 26, 48, 36, 43, 33, 26, 16, 8, 3, 1]]],
    }
    ok, msg = verify_matrix_strided(c1_10, c2_10, 4, 3, A4, Ws4, check_q=25)
    check(ok, f"W2 #10 Thm 2(a) minimal integral (m=4, k0=3): {msg}")

    # Exact stride obstructions for #10
    check(pcoeff(p10[2], 1) == 4 and pcoeff(p10[4], 2) == 0,
          "W2 #10 m=1,2 support closure obstruction ([t]p2=4, [t^2]p4=0)")
    check(pcoeff(p10[3], 2) == 0 and pcoeff(p10[3], 1) == 12 and pcoeff(ppow(c2_10, 3), 2) == 42,
          "W2 #10 m=3 2x2 obstruction ([t^2]p3=0, [t]p3=12, [t^2]c2^3=42 > 36)")
    D4_10 = psub(pmul(p10[4], p10[4]), pscale(4, ppow(c2_10, 4)))
    check(pcoeff(D4_10, 3) == -64, "W2 #10 symmetric m=4 fails ([t^3]D4 = -64)")
    for m_small in range(1, 5):
        Dm_s = psub(pmul(p10[m_small], p10[m_small]), pscale(4, ppow(c2_10, m_small)))
        check(not pnonneg(Dm_s), f"W2 #10 D_{m_small} not non-negative")

    # =========================================================================
    # W3: Direct combinatorial walk model for survivor #10 on [n], n <= 8
    # =========================================================================
    # Using m=4, k0=3 model: for k=0 empty (weight [1]), k=1,2 finite set of inventory p_k,
    # k = s + 4q (s in 3..6, q >= 0) boundary edge from W_s followed by q-step walk in G_{A4}.
    def model_decoration_inventory(k):
        if k == 0:
            return [1]
        if k < 3:
            return p10[k]
        q = (k - 3) // 4
        s = k - 4 * q
        assert 3 <= s <= 6
        # Explicitly enumerate directed walks of length q in 2-vertex graph G_{A4},
        # closed by one boundary edge from W_s
        W = Ws4[s]
        total = [0]
        for path in itertools.product((0, 1), repeat=q + 1):
            # boundary edge path[0] -> path[1] from W (if q=0, path[0] -> path[0])
            if q == 0:
                wt = W[path[0]][path[0]]
            else:
                wt = W[path[0]][path[1]]
                for step in range(1, q):
                    wt = pmul(wt, A4[path[step]][path[step + 1]])
                wt = pmul(wt, A4[path[q]][path[0]])
            total = padd(total, wt)
        return total

    for n in range(0, 9):
        total_n = [0]
        for a_sz in range((n + 1) // 2, n + 1):
            b_sz = n - a_sz
            binom = math.comb(n, a_sz)
            dec_wt = model_decoration_inventory(a_sz - b_sz)
            stratum_wt = pscale(binom, pmul(ppow(c2_10, b_sz), dec_wt))
            # Check stratum equals binom * phi_E(m_{(a,b)})
            expected_m = ppow(c2_10, b_sz) if a_sz == b_sz else pmul(ppow(c2_10, b_sz), p10[a_sz - b_sz])
            check(stratum_wt == pscale(binom, expected_m),
                  f"W3 walk model stratum n={n}, ({a_sz},{b_sz})")
            total_n = padd(total_n, stratum_wt)
        check(total_n == ppow(c1_10, n), f"W3 walk model total weight on [{n}] == c1^{n}")

    # =========================================================================
    # W4: All 10 census survivors + full 3,969-pair (895 passing) WMS §7 census
    # =========================================================================
    survivors = [
        ("#1", [1, 2, 1], [0, 0, 3], 3, 2),
        ("#2", [2, 1, 1], [1, 0, 2], 2, 2),
        ("#3", [2, 1, 2], [1, 0, 3], 2, 2),
        ("#4", [2, 2, 1], [0, 3, 3], 7, 4),
        ("#5", [2, 2, 1], [1, 0, 3], 2, 0),
        ("#6", [2, 2, 1], [1, 1, 3], 2, 0),
        ("#7", [3, 1, 1], [1, 0, 3], 2, 2),
        ("#8", [3, 1, 1], [1, 1, 3], 3, 2),
        ("#9", [3, 1, 1], [2, 0, 3], 3, 0),
        ("#10", [3, 1, 1], [2, 1, 3], 5, 4),
    ]
    for name, c1, c2, exp_m, exp_k0 in survivors:
        # Check minimality of exp_m for D_m >= 0
        ps = power_sums(c1, c2, exp_k0 + 2 * exp_m)
        for m_lt in range(1, exp_m):
            Dm_lt = psub(pmul(ps[m_lt], ps[m_lt]), pscale(4, ppow(c2, m_lt)))
            check(not pnonneg(Dm_lt), f"W4 {name} minimality m={m_lt} < {exp_m}")
        ok1, msg1 = verify_symmetric_strided(c1, c2, exp_m, exp_k0)
        check(ok1, f"W4 {name} Thm 1 ({exp_m},{exp_k0}): {msg1}")
        Am, Wsm = build_parity_rounded_cert(c1, c2, exp_m, exp_k0)
        ok2, msg2 = verify_matrix_strided(c1, c2, exp_m, exp_k0, Am, Wsm, check_q=8)
        check(ok2, f"W4 {name} Thm 2(b) integral ({exp_m},{exp_k0}): {msg2}")

    # Full 3,969-pair WMS §7 census
    total_pairs = 0
    census_pass = 0
    sym_pass = 0
    m1_asym_among_fail = 0
    rc_only = 0
    slope_only = 0
    both_obs = 0
    unexplained = 0
    max_sym_m = 0
    for c1_tup in itertools.product(range(4), repeat=3):
        if not any(c1_tup):
            continue
        for c2_tup in itertools.product(range(4), repeat=3):
            if not any(c2_tup):
                continue
            total_pairs += 1
            c1l, c2l = ptrim(list(c1_tup)), ptrim(list(c2_tup))
            ps = [[2], c1l]
            ok = True
            for _ in range(2, 41):
                pk = psub(pmul(c1l, ps[-1]), pmul(c2l, ps[-2]))
                if not pnonneg(pk):
                    ok = False
                    break
                ps.append(pk)
            if not ok:
                continue
            census_pass += 1
            # Test symmetric Thm 1 for m <= 7
            found = None
            for m in range(1, 8):
                Dm = psub(pmul(ps[m], ps[m]), pscale(4, ppow(c2l, m)))
                if pnonneg(Dm):
                    for k0 in range(0, 15):
                        if k0 + 2 * m <= 40 and all(
                            pnonneg(psub(pscale(2, ps[s + m]), pmul(ps[m], ps[s])))
                            for s in range(k0, k0 + m)
                        ):
                            found = (m, k0)
                            break
                    if found is not None:
                        break
            if found is not None:
                sym_pass += 1
                max_sym_m = max(max_sym_m, found[0])
                continue
            # Check m=1 integral 2x2 certificate
            has_m1 = False
            for a0 in range(c1_tup[0] + 1):
                for a1 in range(c1_tup[1] + 1):
                    for a2 in range(c1_tup[2] + 1):
                        a_cand = ptrim([a0, a1, a2])
                        d_cand = ptrim([c1_tup[0] - a0, c1_tup[1] - a1, c1_tup[2] - a2])
                        if pnonneg(psub(pmul(a_cand, d_cand), c2l)):
                            has_m1 = True
                            break
                    if has_m1:
                        break
                if has_m1:
                    break
            if has_m1:
                m1_asym_among_fail += 1
            # Exact algebraic classification of symmetric failure
            delta = psub(pmul(c1l, c1l), pscale(4, c2l))
            g = pgcd_q(delta, pderiv(delta))
            has_rc = False
            if len(g) == 2 and -g[0] > 0:
                has_rc = True
            elif len(g) == 3:
                disc = g[1] * g[1] - 4 * g[0]
                if disc >= 0 and (g[0] < 0 or (g[0] > 0 and g[1] < 0)):
                    has_rc = True
            has_slope = False
            d0 = pcoeff(delta, 0)
            s0 = math.isqrt(d0) if d0 >= 0 else -1
            if d0 > 0 and s0 * s0 == d0:
                a0 = Fraction(pcoeff(c1l, 0) + s0, 2)
                b0 = Fraction(pcoeff(c1l, 0) - s0, 2)
                c1_1 = pcoeff(c1l, 1)
                c2_1 = pcoeff(c2l, 1)
                a1 = (c1_1 * a0 - c2_1) / (2 * a0 - pcoeff(c1l, 0))
                b1 = (c1_1 * b0 - c2_1) / (2 * b0 - pcoeff(c1l, 0))
                if a1 == 0 and b0 > 0 and b1 > 0:
                    has_slope = True
            if has_rc and has_slope:
                both_obs += 1
            elif has_rc:
                rc_only += 1
            elif has_slope:
                slope_only += 1
            else:
                unexplained += 1

    check(total_pairs == 3969, f"W4 census total pairs == 3969 (got {total_pairs})")
    check(census_pass == 895, f"W4 census passing pairs == 895 (got {census_pass})")
    check(sym_pass == 860 and max_sym_m == 7, f"W4 sym_pass == 860, max_m == 7 (got {sym_pass}, {max_sym_m})")
    check(m1_asym_among_fail == 35, f"W4 all 35 sym_fail have m=1 2x2 cert (got {m1_asym_among_fail})")
    check(rc_only == 23 and slope_only == 10 and both_obs == 2 and unexplained == 0,
          f"W4 exact obstruction breakdown 23/10/2/0 (got {rc_only}/{slope_only}/{both_obs}/{unexplained})")

    # =========================================================================
    # W5: Three-way strict separation witness E_sep
    # =========================================================================
    c1_sep = [3, 1, 2, 1]
    c2_sep = [2, 2, 0, 0, 3]
    p_sep = power_sums(c1_sep, c2_sep, 60)
    # 1. Support closure failure (and negative necklace a_2)
    check(pcoeff(p_sep[1], 2) == 2 and pcoeff(p_sep[2], 4) == 0,
          "W5 E_sep support closure fails ([t^2]p1=2, [t^4]p2=0)")
    necks_sep = necklace_components(p_sep, 4)
    check(pcoeff(necks_sep[2], 4) == -1, "W5 E_sep negative necklace [t^4]a_2 = -1")
    # 2. Boundary slope obstruction at t=0: [t^1]D_m = -2m(2^m - 1)
    for m in range(1, 13):
        Dm = psub(pmul(p_sep[m], p_sep[m]), pscale(4, ppow(c2_sep, m)))
        check(pcoeff(Dm, 1) == -2 * m * (2**m - 1) and pcoeff(Dm, 1) < 0,
              f"W5 E_sep [t^1]D_{m} == -2m(2^m - 1)")
    # 3. Asymmetric m=2, k0=0 integral 2x2 certificate
    a_sep = [4, 0, 6, 5, 0, 2]
    d_sep = [1, 2, 7, 5, 0, 2, 1]
    c_sep = psub(pmul(a_sep, d_sep), ppow(c2_sep, 2))
    A_sep = [[a_sep, [1]], [c_sep, d_sep]]
    W0_sep = [[[1], [0]], [[0], [1]]]
    W1_sep = [[[2, 0, 1], [0]],
              [[0, 0, 19, 21, 7, 19, 3, 1, 3], [1, 1, 1, 1]]]
    ok, msg = verify_matrix_strided(c1_sep, c2_sep, 2, 0, A_sep, {0: W0_sep, 1: W1_sep}, check_q=25)
    check(ok, f"W5 E_sep asymmetric m=2, k0=0 integral 2x2 cert: {msg}")

    # =========================================================================
    # W6: Perron-Frobenius root-crossing witness E_irr
    # =========================================================================
    c1_irr = [4, 4]
    c2_irr = [2, 12, 2]
    delta_irr = psub(pmul(c1_irr, c1_irr), pscale(4, c2_irr))
    check(delta_irr == [8, -16, 8], "W6 E_irr Delta(t) == 8(t - 1)^2")
    check(peval(delta_irr, 1) == 0, "W6 E_irr Delta(1) == 0")
    # Exact arithmetic in Z[sqrt(2)]: represent a + b*sqrt(2) as (a, b)
    def q2_add(x, y): return (x[0] + y[0], x[1] + y[1])
    def q2_mul(x, y): return (x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0])
    u = (2, -1)  # 2 - sqrt(2) > 0 since 2^2 > 2*1^2
    v = (2, 1)   # 2 + sqrt(2) > 0
    check(u[0] > 0 and u[0]**2 > 2 * u[1]**2, "W6 u = 2 - sqrt(2) > 0")
    check(q2_add(u, v) == (4, 0) and q2_mul(u, v) == (2, 0), "W6 u+v=4, uv=2")
    # alpha(t) = u + v*t, beta(t) = v + u*t
    # alpha + beta = (4 + 4t), alpha*beta = uv + (u^2+v^2)t + uv*t^2 = 2 + 12t + 2t^2
    u2_v2 = q2_add(q2_mul(u, u), q2_mul(v, v))
    check(u2_v2 == (12, 0), "W6 alpha*beta == 2 + 12t + 2t^2 in Z[sqrt(2)][t]")
    # Check h_{m-1}(1) = m * 4^{m-1} != 0 and P^{(m)}(x)|_{t=1} = (x - 4^m)^2
    p_irr = power_sums(c1_irr, c2_irr, 42)
    h_irr = [[1], c1_irr]
    for _ in range(2, 22):
        h_irr.append(psub(pmul(c1_irr, h_irr[-1]), pmul(c2_irr, h_irr[-2])))
    for m in range(1, 21):
        check(peval(h_irr[m - 1], 1) == m * (4**(m - 1)), f"W6 h_{m-1}(1) == m*4^(m-1)")
        check(peval(p_irr[m], 1) == 2 * (4**m) and peval(ppow(c2_irr, m), 1) == 16**m,
              f"W6 P_irr^({m})(x)|_{{t=1}} == (x - 4^{m})^2")
    # Check necklaces a_1..a_40 in N[t], palindromicity, and the exact proof inequalities
    necks_irr = necklace_components(p_irr, 40)
    for n in range(1, 41):
        check(pnonneg(necks_irr[n]), f"W6 a_{n}(E_irr) in N[t]")
        check(necks_irr[n] == list(reversed(necks_irr[n])), f"W6 a_{n}(E_irr) palindromic")
    # Check L_k = u^k + v^k strictly increasing for k <= 40, and W(n,e) > sum_{q|g, q>=2} W(n/q, e/q)
    L = [2, 4]
    for _ in range(2, 41):
        L.append(4 * L[-1] - 2 * L[-2])
    for k in range(1, 41):
        check(L[k] > L[k - 1] > 0, f"W6 L_{k} > L_{k-1} > 0")
    for n in range(4, 41):
        for e in range(2, n // 2 + 1):
            g = math.gcd(n, e)
            W_main = math.comb(n, e) * (2**e)
            W_sub = sum(math.comb(n // q, e // q) * (2**(e // q))
                        for q in range(2, g + 1) if g % q == 0)
            check(W_main > W_sub, f"W6 word bound n={n}, e={e}")

    # =========================================================================
    # W7: Necessary spectral conditions (Proposition 4)
    # =========================================================================
    # Circle dominance numerical check on #10 and E_irr, plus explicit negative k witness for Delta(t0) < 0
    for name, c1, c2 in [("#10", c1_10, c2_10), ("E_irr", c1_irr, c2_irr)]:
        for r in [0.25, 0.5, 1.0, 2.0, 4.0]:
            c1r = peval(c1, r)
            c2r = peval(c2, r)
            alpha_r = (c1r + math.sqrt(max(0.0, c1r*c1r - 4*c2r))) / 2.0
            for j in range(1, 24):
                theta = 2 * math.pi * j / 24
                t = r * cmath.exp(1j * theta)
                c1t = peval(c1, t)
                c2t = peval(c2, t)
                sq = cmath.sqrt(c1t * c1t - 4 * c2t)
                rho = max(abs((c1t + sq) / 2), abs((c1t - sq) / 2))
                check(rho <= alpha_r + 1e-11, f"W7 circle dominance {name} r={r} j={j}")

    # Explicit negative-k witness k = floor(pi/(2*phi)) + 1 when Delta(t0) < 0
    bad_disc_cases = [
        ([2, 1], [2, 1, 1], 1.0),
        ([1, 1], [1, 1, 1], 1.0),
        ([3, 1], [3, 2, 1], 2.0),
        ([2, 0, 1], [2, 0, 1], 1.0),
    ]
    for idx, (c1, c2, t0) in enumerate(bad_disc_cases):
        c1v, c2v = peval(c1, t0), peval(c2, t0)
        assert c1v * c1v < 4 * c2v
        R = math.sqrt(c2v)
        phi = math.acos(c1v / (2 * R))
        k_neg = int(math.floor(math.pi / (2 * phi))) + 1
        ps = power_sums(c1, c2, k_neg)
        check(peval(ps[k_neg], t0) < 0 and not pnonneg(ps[k_neg]),
              f"W7 Delta(t0)<0 witness idx={idx} k={k_neg}")

    # =========================================================================
    # M1-M5: Named negative controls / mutations (every one MUST be rejected)
    # =========================================================================
    # M1: Perturb A4[0][0][0] by +1
    A4_mut = [[list(A4[0][0]), list(A4[0][1])], [list(A4[1][0]), list(A4[1][1])]]
    A4_mut[0][0][0] += 1
    ok_m1, _ = verify_matrix_strided(c1_10, c2_10, 4, 3, A4_mut, Ws4, check_q=5)
    check(not ok_m1, "M1 perturbed A4 must be rejected")

    # M2: WMS Prop 9(b) non-weight-multiplicative pair (Delta > 0 on t > 0, p_2 not in N[t])
    ok_m2, _ = verify_symmetric_strided([1, 0, 2], [0, 1], 3, 2)
    check(not ok_m2, "M2 non-WM pair 1+(1+2t^2)s+ts^2 must be rejected")

    # M3: Survivor #10 at m=4 under symmetric Theorem 1 must be rejected ([t^3]D_4 = -64)
    ok_m3, _ = verify_symmetric_strided(c1_10, c2_10, 4, 3)
    check(not ok_m3, "M3 #10 symmetric at m=4 must be rejected")

    # M4: Parity-slack boundary example c1 = 1+t+t^2+t^3, c2 = t^3:
    #     passes Theorem 1 at m=1, k0=0, YET parity-rounded A has ad - c2 = -t^3 (rejected!)
    c1_par, c2_par = [1, 1, 1, 1], [0, 0, 0, 1]
    ok_m4_sym, _ = verify_symmetric_strided(c1_par, c2_par, 1, 0)
    check(ok_m4_sym, "M4 parity-slack example passes Theorem 1 at m=1, k0=0")
    A_par, Ws_par = build_parity_rounded_cert(c1_par, c2_par, 1, 0)
    ok_m4_int, _ = verify_matrix_strided(c1_par, c2_par, 1, 0, A_par, Ws_par, check_q=4)
    check(not ok_m4_int and A_par[1][0] == [0, 0, 0, -1],
          "M4 parity-rounded A fails when D_m - eps_m^2 < 0 (ad - c2 == -t^3)")

    # M5: E_sep at m=2 under symmetric Theorem 1 must be rejected ([t^1]D_2 = -12)
    ok_m5, _ = verify_symmetric_strided(c1_sep, c2_sep, 2, 0)
    check(not ok_m5, "M5 E_sep symmetric at m=2 must be rejected")

    print(f"Summary: {checks} checks, {failures} failures, 5 named mutations (M1-M5) detected.")
    sys.exit(0 if failures == 0 else 1)


if __name__ == "__main__":
    main()
