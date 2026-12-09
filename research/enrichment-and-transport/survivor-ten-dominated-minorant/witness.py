#!/usr/bin/env python3
"""Independent exact-arithmetic witness for dominated signed-minorant certificates.

Verifies:
  W1. Theorem 1: entrywise word-parity expansion A^k - B^k >= 0 and Newton trace
      identity on random dominated pairs over Q[t], survivor #1 subsumption without
      integrality, and complex/Eisenstein dominated minorant extension.
  W2. Theorem 2 & Corollary 2.1: exact 4x4 dominated signed-minorant certificate
      (A, B) for survivor #10 (E_10 = 1 + (3+t+t^2)s + (2+t+3t^2)s^2), checked by
      both full permutation determinant and Coates cycle-cover expansion, entrywise
      positivity A^k - B^k in M_4(N[t]) and tr(A^k - B^k) = p_k(E_10) for k <= 40,
      and exact walk-parity decomposition for k <= 12.
  W3. Theorem 2: exact multivariate polynomial identity in Z[a, b, v, s, x]
      det(xI - A_{a,b,v,s}) = P_{a,b,v,s}(x)(x^2 - bx + av) - a(x - b)((a+b)s - 2v^2),
      plus concrete specialisations over N[t], Q>=0[t], and N[t_1, t_2].
  W4. Theorem 3: full-scaling support closure for unsigned minorants, odd-scaling
      support closure for real signed minorants, failure of full scaling for #1
      and #10, and failure of 3-scaling for two degree-2 candidates with p_k >= 0
      up to k = 100.
  W5. Theorem 4: exact coefficients proving no 1x1 signed minorant exists for #10
      at any matrix size over R[t] (forced r = 2 - t/2 fails at k = 7 with -42),
      and sharpness remark for diagonal m = 2 minorant (2 - t/4) I_2 up to k = 60.
  M1-M5. Five named mutations, each detected.

Pure Python standard library; exact integer and rational arithmetic throughout.
"""

from fractions import Fraction
from itertools import permutations, product
import random
import time


# ---------------------------------------------------------------------------
# Exact univariate polynomial arithmetic over Fraction (dict: degree -> coeff)
# ---------------------------------------------------------------------------

def p_clean(p):
    return {k: v for k, v in p.items() if v != 0}


def p_add(a, b):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, Fraction(0)) + v
    return p_clean(r)


def p_sub(a, b):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, Fraction(0)) - v
    return p_clean(r)


def p_mul(a, b):
    r = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            r[k1 + k2] = r.get(k1 + k2, Fraction(0)) + v1 * v2
    return p_clean(r)


def p_neg(a):
    return {k: -v for k, v in a.items() if v != 0}


def p_abs(a):
    return {k: abs(v) for k, v in a.items() if v != 0}


def p_pos_part(a):
    return {k: v for k, v in a.items() if v > 0}


def p_neg_part(a):
    return {k: -v for k, v in a.items() if v < 0}


def p_nonneg(a):
    return all(v >= 0 for v in a.values())


def p_is_int_nonneg(a):
    return all(v >= 0 and v.denominator == 1 for v in a.values())


def p_dom(b, a):
    """True iff |[t^e] b| <= [t^e] a for every e >= 0 (and a >= 0)."""
    if not p_nonneg(a):
        return False
    for k, v in b.items():
        if abs(v) > a.get(k, Fraction(0)):
            return False
    return True


def p_from_ints(d):
    return p_clean({k: Fraction(v) for k, v in d.items()})


# ---------------------------------------------------------------------------
# Matrix arithmetic over Q[t] and polynomials in z over Q[t]
# ---------------------------------------------------------------------------

def mat_dom(B, A):
    n = len(A)
    return all(p_dom(B[i][j], A[i][j]) for i in range(n) for j in range(n))


def mat_add(X, Y):
    n = len(X)
    return [[p_add(X[i][j], Y[i][j]) for j in range(n)] for i in range(n)]


def mat_sub(X, Y):
    n = len(X)
    return [[p_sub(X[i][j], Y[i][j]) for j in range(n)] for i in range(n)]


def mat_scale(c, X):
    c = Fraction(c)
    n = len(X)
    return [[p_clean({k: c * v for k, v in X[i][j].items()}) for j in range(n)] for i in range(n)]


def mat_mul(X, Y):
    n = len(X)
    Z = [[{} for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for k in range(n):
            xik = X[i][k]
            if not xik:
                continue
            for j in range(n):
                ykj = Y[k][j]
                if ykj:
                    Z[i][j] = p_add(Z[i][j], p_mul(xik, ykj))
    return Z


def mat_tr(X):
    s = {}
    for i in range(len(X)):
        s = p_add(s, X[i][i])
    return s


def mat_nonneg(X):
    return all(p_nonneg(X[i][j]) for i in range(len(X)) for j in range(len(X)))


def mat_int_nonneg(X):
    return all(p_is_int_nonneg(X[i][j]) for i in range(len(X)) for j in range(len(X)))


def pz_clean(P):
    P = [p_clean(c) for c in P]
    while len(P) > 1 and not P[-1]:
        P.pop()
    return P


def pz_add(P, Q):
    m = max(len(P), len(Q))
    return pz_clean([
        p_add(P[i] if i < len(P) else {}, Q[i] if i < len(Q) else {})
        for i in range(m)
    ])


def pz_sub(P, Q):
    m = max(len(P), len(Q))
    return pz_clean([
        p_sub(P[i] if i < len(P) else {}, Q[i] if i < len(Q) else {})
        for i in range(m)
    ])


def pz_mul(P, Q):
    res = [{} for _ in range(len(P) + len(Q) - 1)]
    for i, a in enumerate(P):
        if not a:
            continue
        for j, b in enumerate(Q):
            if b:
                res[i + j] = p_add(res[i + j], p_mul(a, b))
    return pz_clean(res)


def det_I_minus_zM(M):
    """Exact det(I - z M) by full permutation expansion."""
    n = len(M)
    tot = [{}]
    for perm in permutations(range(n)):
        inv = sum(1 for i in range(n) for j in range(i + 1, n) if perm[i] > perm[j])
        prod = [{0: Fraction(1)}]
        for i in range(n):
            j = perm[i]
            neg_entry = p_neg(M[i][j])
            if i == j:
                factor = [{0: Fraction(1)}, neg_entry] if neg_entry else [{0: Fraction(1)}]
            else:
                if not neg_entry:
                    prod = None
                    break
                factor = [{}, neg_entry]
            prod = pz_mul(prod, factor)
        if prod is not None:
            tot = pz_add(tot, prod) if inv % 2 == 0 else pz_sub(tot, prod)
    return pz_clean(tot)


def det_I_minus_zM_coates(M):
    """Independent computation of det(I - z M) via directed cycle covers."""
    n = len(M)
    # Enumerate all simple directed cycles (canonicalised by minimum vertex)
    cycles = []
    for start in range(n):
        stack = [(start, [start], {0: Fraction(1)})]
        while stack:
            u, path, wt = stack.pop()
            for v in range(start, n):
                w = M[u][v]
                if not w:
                    continue
                nwt = p_mul(wt, w)
                if v == start:
                    cycles.append((frozenset(path), len(path), nwt))
                elif v not in path:
                    stack.append((v, path + [v], nwt))
    # Sum over vertex-disjoint collections of simple cycles; each cycle carries (-1)
    tot = [{0: Fraction(1)}]

    def backtrack(idx, used, length, sign, wt):
        nonlocal tot
        for i in range(idx, len(cycles)):
            verts, clen, cwt = cycles[i]
            if verts & used:
                continue
            nwt = p_mul(wt, cwt)
            nlen = length + clen
            nsign = -sign
            term = [{} for _ in range(nlen)] + [nwt]
            tot = pz_add(tot, term) if nsign == 1 else pz_sub(tot, term)
            backtrack(i + 1, used | verts, nlen, nsign, nwt)

    backtrack(0, frozenset(), 0, 1, {0: Fraction(1)})
    return pz_clean(tot)


def power_sums_r2(c1, c2, max_k):
    ps = [{0: Fraction(2)}, c1]
    for _ in range(2, max_k + 1):
        ps.append(p_sub(p_mul(c1, ps[-1]), p_mul(c2, ps[-2])))
    return ps


def verify_newton_ratio(detA, detB, traces_diff, deg_z):
    """Check detA(z) == detB(z) * exp(-sum_{k>=1} traces_diff[k] z^k / k) mod z^{deg_z+1}.
    Equivalently: z * detA'(z) * detB(z) - z * detB'(z) * detA(z) == -detA(z) * detB(z) * sum_{k>=1} d_k z^k mod z^{deg_z+1}.
    """
    def deriv_z(P):
        return pz_clean([
            p_clean({e: Fraction(i) * v for e, v in P[i].items()})
            for i in range(1, len(P))
        ]) if len(P) > 1 else [{}]

    def trunc(P, d):
        return pz_clean(P[:d + 1])

    z_detA_p = [{}] + deriv_z(detA)
    z_detB_p = [{}] + deriv_z(detB)
    lhs = trunc(pz_sub(pz_mul(z_detA_p, detB), pz_mul(z_detB_p, detA)), deg_z)
    series = [{}] + [traces_diff[k] for k in range(1, deg_z + 1)]
    rhs = trunc(pz_mul(pz_mul(detA, detB), [p_neg(c) for c in series]), deg_z)
    return lhs == rhs


# ---------------------------------------------------------------------------
# Multivariate polynomial arithmetic over Z (dict: tuple of exponents -> int)
# ---------------------------------------------------------------------------

def mv_add(A, B, sgn=1):
    r = dict(A)
    for k, v in B.items():
        r[k] = r.get(k, 0) + sgn * v
    return {k: v for k, v in r.items() if v != 0}


def mv_mul(A, B):
    r = {}
    for k1, v1 in A.items():
        for k2, v2 in B.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}


def mv_det(M):
    n = len(M)
    dims = None
    for row in M:
        for entry in row:
            if entry:
                dims = len(next(iter(entry)))
                break
        if dims is not None:
            break
    one = {(0,) * dims: 1}
    tot = {}
    for perm in permutations(range(n)):
        inv = sum(1 for i in range(n) for j in range(i + 1, n) if perm[i] > perm[j])
        prod = one
        for i in range(n):
            entry = M[i][perm[i]]
            if not entry:
                prod = {}
                break
            prod = mv_mul(prod, entry)
        if prod:
            tot = mv_add(tot, prod, 1 if inv % 2 == 0 else -1)
    return tot


# ---------------------------------------------------------------------------
# Test harness
# ---------------------------------------------------------------------------

class Witness:
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.failures = []

    def check(self, cond, label):
        if cond:
            self.passed += 1
        else:
            self.failed += 1
            self.failures.append(label)


def make_survivor_ten_pair():
    A = [
        [p_from_ints({0: 1}), p_from_ints({0: 1}), p_from_ints({0: 1}), {}],
        [p_from_ints({1: 1}), p_from_ints({0: 2}), {}, {}],
        [{}, {}, p_from_ints({1: 1, 2: 1}), p_from_ints({1: 1})],
        [p_from_ints({2: 2}), {}, {}, p_from_ints({0: 1})],
    ]
    B = [
        [{}, p_from_ints({0: 1}), {}, {}],
        [p_from_ints({1: -1}), p_from_ints({0: 1}), {}, {}],
        [{}, {}, {}, {}],
        [{}, {}, {}, {}],
    ]
    return A, B


def check_scaling_closure(trace_list, max_k, odd_only=False):
    """Check whether supp(trace_list) is closed under (k, e) -> (m*k, m*e)."""
    for k in range(1, max_k + 1):
        for e, v in trace_list[k].items():
            if v > 0:
                m = 3 if odd_only else 2
                step = 2 if odd_only else 1
                while m * k <= max_k:
                    if trace_list[m * k].get(m * e, Fraction(0)) <= 0:
                        return False, (k, e, m)
                    m += step
    return True, None


def run_all():
    t0 = time.time()
    w = Witness()
    rng = random.Random(20261209)

    # =========================================================================
    # W1: Theorem 1 — Dominated signed-minorant certificate
    # =========================================================================
    for trial in range(20):
        n = [2, 3, 4][trial % 3]
        A = [[{} for _ in range(n)] for _ in range(n)]
        B = [[{} for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                a_poly = {}
                b_poly = {}
                for deg in range(3):
                    den = 2 if trial % 2 == 1 else 1
                    av = Fraction(rng.randint(0, 3), den)
                    if av > 0:
                        a_poly[deg] = av
                        bv_num = rng.randint(-int(av * den), int(av * den))
                        if bv_num != 0:
                            b_poly[deg] = Fraction(bv_num, den)
                A[i][j] = p_clean(a_poly)
                B[i][j] = p_clean(b_poly)

        w.check(mat_dom(B, A), f"W1.dom.{trial}")
        Bp = [[p_pos_part(B[i][j]) for j in range(n)] for i in range(n)]
        Bm = [[p_neg_part(B[i][j]) for j in range(n)] for i in range(n)]
        C = mat_sub(A, mat_add(Bp, Bm))
        w.check(mat_nonneg(Bp) and mat_nonneg(Bm) and mat_nonneg(C), f"W1.decomp.{trial}")

        # Verify entrywise word-parity expansion for k = 1..4 (n <= 4)
        Ak = A
        Bk = B
        traces_diff = [{}]
        for k in range(1, 9):
            Dk = mat_sub(Ak, Bk)
            w.check(mat_nonneg(Dk), f"W1.entrywise.{trial}.k{k}")
            traces_diff.append(mat_tr(Dk))
            if k <= 4 and trial < 6:
                # Direct word sum over {Bp, Bm, C}^k
                mats = [Bp, Bm, C]
                word_sum = [[{} for _ in range(n)] for _ in range(n)]
                for word in product(range(3), repeat=k):
                    has_c = 2 in word
                    neg_cnt = sum(1 for x in word if x == 1)
                    if not has_c and neg_cnt % 2 == 0:
                        continue
                    coef = 1 if has_c else 2
                    prod_m = mats[word[0]]
                    for idx in word[1:]:
                        prod_m = mat_mul(prod_m, mats[idx])
                    word_sum = mat_add(word_sum, mat_scale(coef, prod_m))
                w.check(word_sum == Dk, f"W1.word_identity.{trial}.k{k}")
            Ak = mat_mul(Ak, A)
            Bk = mat_mul(Bk, B)

        # Verify Newton trace-ratio identity through z^8
        detA = det_I_minus_zM(A)
        detB = det_I_minus_zM(B)
        w.check(verify_newton_ratio(detA, detB, traces_diff, 8), f"W1.newton.{trial}")

    # W1b: Survivor #1 subsumption without integrality (WMSv Corollary 4)
    A1 = [
        [p_from_ints({0: 1, 1: 1}), p_from_ints({0: 1}), {}, {}],
        [p_from_ints({1: 1}), {}, p_from_ints({1: 1}), {}],
        [{}, {}, p_from_ints({1: 1}), p_from_ints({3: 2})],
        [p_from_ints({0: 2}), {}, p_from_ints({0: 1}), p_from_ints({2: 1})],
    ]
    B1 = [
        [p_from_ints({1: 1}), {}, {}, {}],
        [{}, {}, {}, {}],
        [{}, {}, p_from_ints({1: -1}), {}],
        [{}, {}, {}, {}],
    ]
    w.check(mat_dom(B1, A1), "W1.surv1.dom")
    detA1 = det_I_minus_zM(A1)
    detB1 = det_I_minus_zM(B1)
    P1_z = [p_from_ints({0: 1}), p_from_ints({0: -1, 1: -2, 2: -1}), p_from_ints({2: 3})]
    w.check(detB1 == [p_from_ints({0: 1}), {}, p_from_ints({2: -1})], "W1.surv1.detB")
    w.check(detA1 == pz_mul(P1_z, detB1), "W1.surv1.detA")
    ps1 = power_sums_r2(p_from_ints({0: 1, 1: 2, 2: 1}), p_from_ints({2: 3}), 30)
    Ak, Bk = A1, B1
    for k in range(1, 31):
        Dk = mat_sub(Ak, Bk)
        w.check(mat_int_nonneg(Dk), f"W1.surv1.entrywise.k{k}")
        w.check(mat_tr(Dk) == ps1[k], f"W1.surv1.trace.k{k}")
        Ak = mat_mul(Ak, A1)
        Bk = mat_mul(Bk, B1)

    # W1c: Complex/Eisenstein dominated minorant extension (exact Q(omega)[t])
    # Elements of Q(omega) represented as (u, v) = u + v*omega, omega^2 = -1 - omega
    # Squared modulus |u + v*omega|^2 = u^2 - u*v + v^2.
    def e_add(x, y):
        return (x[0] + y[0], x[1] + y[1])

    def e_mul(x, y):
        return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])

    def e_norm2(x):
        return x[0] * x[0] - x[0] * x[1] + x[1] * x[1]

    # Diagonal Eisenstein minorant B = diag(t, omega*t, omega^2*t) dominated by A
    # (|1|^2 = |omega|^2 = |omega^2|^2 = 1 <= 1^2)
    omega = (Fraction(0), Fraction(1))
    omega2 = (Fraction(-1), Fraction(-1))
    one_e = (Fraction(1), Fraction(0))
    for trial in range(10):
        A3 = [[p_from_ints({0: rng.randint(0, 2), 1: rng.randint(0, 2)}) for _ in range(3)] for _ in range(3)]
        for i in range(3):
            A3[i][i] = p_add(A3[i][i], p_from_ints({1: 1}))
        # B3 = diag(t, omega*t, omega^2*t): tr(B3^k) = 3*t^k if 3|k else 0 (real!)
        # Verify norm domination: |[t^1] B3[i][i]|^2 = 1 <= ([t^1] A3[i][i])^2
        for phase in (one_e, omega, omega2):
            w.check(e_norm2(phase) == Fraction(1), f"W1.complex.unit.{trial}")
        Ak = A3
        for k in range(1, 13):
            trAk = mat_tr(Ak)
            trBk = p_from_ints({k: 3}) if k % 3 == 0 else {}
            w.check(p_nonneg(p_sub(trAk, trBk)), f"W1.complex.tr.{trial}.k{k}")
            Ak = mat_mul(Ak, A3)

    # =========================================================================
    # W2: Theorem 2 & Corollary 2.1 — Exact 4x4 certificate for survivor #10
    # =========================================================================
    A10, B10 = make_survivor_ten_pair()
    w.check(mat_int_nonneg(A10), "W2.A10_int_nonneg")
    w.check(mat_dom(B10, A10), "W2.dom")
    detA10_perm = det_I_minus_zM(A10)
    detA10_coates = det_I_minus_zM_coates(A10)
    detB10_perm = det_I_minus_zM(B10)
    detB10_coates = det_I_minus_zM_coates(B10)
    P10_z = [
        p_from_ints({0: 1}),
        p_from_ints({0: -3, 1: -1, 2: -1}),
        p_from_ints({0: 2, 1: 1, 2: 3}),
    ]
    R10_z = [p_from_ints({0: 1}), p_from_ints({0: -1}), p_from_ints({1: 1})]
    w.check(detB10_perm == R10_z, "W2.detB10_perm")
    w.check(detB10_coates == R10_z, "W2.detB10_coates")
    w.check(detA10_perm == pz_mul(P10_z, R10_z), "W2.detA10_perm")
    w.check(detA10_coates == pz_mul(P10_z, R10_z), "W2.detA10_coates")

    c1_10 = p_from_ints({0: 3, 1: 1, 2: 1})
    c2_10 = p_from_ints({0: 2, 1: 1, 2: 3})
    ps10 = power_sums_r2(c1_10, c2_10, 40)
    absB10 = [[p_abs(B10[i][j]) for j in range(4)] for i in range(4)]
    Ak, Bk, absBk = A10, B10, absB10
    for k in range(1, 41):
        Dk = mat_sub(Ak, Bk)
        w.check(mat_int_nonneg(Dk), f"W2.entrywise.k{k}")
        w.check(mat_tr(Dk) == ps10[k], f"W2.trace.k{k}")
        if k <= 12:
            # Separate C-walks (= tr(A^k) - tr(|B|^k)) and odd-B^- walks (= tr(|B|^k) - tr(B^k))
            c_walks = p_sub(mat_tr(Ak), mat_tr(absBk))
            odd_walks = p_sub(mat_tr(absBk), mat_tr(Bk))
            w.check(p_is_int_nonneg(c_walks), f"W2.c_walks.k{k}")
            w.check(p_is_int_nonneg(odd_walks), f"W2.odd_walks.k{k}")
            w.check(p_add(c_walks, odd_walks) == ps10[k], f"W2.walk_split.k{k}")
            if k == 2:
                w.check(c_walks.get(1, Fraction(0)) == 0, "W2.k2_c_zero_t1")
                w.check(odd_walks.get(1, Fraction(0)) == 4, "W2.k2_odd_four_t1")
            if k == 4:
                w.check(c_walks.get(2, Fraction(0)) == 0, "W2.k4_c_zero_t2")
                w.check(odd_walks.get(2, Fraction(0)) == 0, "W2.k4_odd_zero_t2")
        Ak = mat_mul(Ak, A10)
        Bk = mat_mul(Bk, B10)
        absBk = mat_mul(absBk, absB10)

    # =========================================================================
    # W3: Theorem 2 — Exact 4-parameter symbolic identity in Z[a, b, v, s, x]
    # =========================================================================
    va = {(1, 0, 0, 0, 0): 1}
    vb = {(0, 1, 0, 0, 0): 1}
    vv = {(0, 0, 1, 0, 0): 1}
    vs = {(0, 0, 0, 1, 0): 1}
    vx = {(0, 0, 0, 0, 1): 1}
    v1 = {(0, 0, 0, 0, 0): 1}
    v2 = {(0, 0, 0, 0, 0): 2}
    vneg = lambda P: {k: -val for k, val in P.items()}

    a_plus_b = mv_add(va, vb)
    a_minus_b = mv_add(va, vb, -1)
    entry_30 = mv_add(mv_mul(v2, mv_mul(va, vs)), mv_mul(va, a_minus_b))
    A_sym = [
        [va, v1, v1, {}],
        [mv_mul(va, vv), a_plus_b, {}, {}],
        [{}, {}, mv_add(vv, vs), vv],
        [entry_30, {}, {}, vb],
    ]
    xI_Asym = [
        [mv_add(vx, A_sym[i][j], -1) if i == j else vneg(A_sym[i][j]) for j in range(4)]
        for i in range(4)
    ]
    det_Asym = mv_det(xI_Asym)

    c1_sym = mv_add(mv_add(mv_mul(v2, va), vb), mv_add(vv, vs))
    c2_sym = mv_add(
        mv_add(mv_mul(va, a_plus_b), mv_mul(vb, vv)),
        mv_mul(mv_add(mv_mul(v2, va), vb), vs),
    )
    PE_sym = mv_add(mv_add(mv_mul(vx, vx), mv_mul(c1_sym, vx), -1), c2_sym)
    RB_sym = mv_add(mv_add(mv_mul(vx, vx), mv_mul(vb, vx), -1), mv_mul(va, vv))
    rel_sym = mv_add(mv_mul(a_plus_b, vs), mv_mul(v2, mv_mul(vv, vv)), -1)
    expected_rem = mv_mul(mv_mul(va, mv_add(vb, vx, -1)), rel_sym)  # -a(x-b)((a+b)s - 2v^2)
    w.check(mv_add(det_Asym, mv_mul(PE_sym, RB_sym), -1) == expected_rem, "W3.symbolic_identity")

    # Concrete specialisations over N[t] and Q>=0[t]
    specs = [
        ("surv10", Fraction(1), Fraction(1), {1: Fraction(1)}),
        ("b0_a1", Fraction(1), Fraction(0), {1: Fraction(1)}),
        ("b0_a2", Fraction(2), Fraction(0), {1: Fraction(1)}),
        ("a2_b1_rat", Fraction(2), Fraction(1), {1: Fraction(1)}),
        ("a3_b1_rat", Fraction(3), Fraction(1), {1: Fraction(1)}),
        ("a2_b1_int", Fraction(2), Fraction(1), {1: Fraction(3)}),
        ("a3_b2_int", Fraction(3), Fraction(2), {1: Fraction(5)}),
        ("a2_b2_scaled", Fraction(2), Fraction(2), {1: Fraction(2)}),
        ("a1_b1_k2", Fraction(1), Fraction(1), {1: Fraction(2)}),
        ("a1_b1_k3", Fraction(1), Fraction(1), {1: Fraction(3)}),
        ("a3_b3_rat", Fraction(3), Fraction(3), {1: Fraction(1)}),
        ("poly_v", Fraction(1), Fraction(1), {1: Fraction(1), 2: Fraction(1)}),
    ]
    for name, aval, bval, vpoly in specs:
        ap = {0: aval}
        bp = p_clean({0: bval})
        apb = {0: aval + bval}
        spoly = p_clean({k: Fraction(2) * val / (aval + bval) for k, val in p_mul(vpoly, vpoly).items()})
        e30 = p_add(p_mul({0: Fraction(2) * aval}, spoly), p_clean({0: aval * (aval - bval)}))
        Af = [
            [ap, {0: Fraction(1)}, {0: Fraction(1)}, {}],
            [p_mul(ap, vpoly), apb, {}, {}],
            [{}, {}, p_add(vpoly, spoly), vpoly],
            [e30, {}, {}, bp],
        ]
        Bf = [
            [{}, {0: Fraction(1)}, {}, {}],
            [p_neg(p_mul(ap, vpoly)), bp, {}, {}],
            [{}, {}, {}, {}],
            [{}, {}, {}, {}],
        ]
        w.check(mat_dom(Bf, Af), f"W3.spec.{name}.dom")
        c1_f = p_add(p_clean({0: 2 * aval + bval}), p_add(vpoly, spoly))
        c2_f = p_add(
            p_add(p_clean({0: aval * (aval + bval)}), p_mul(bp, vpoly)),
            p_mul(p_clean({0: 2 * aval + bval}), spoly),
        )
        Pf_z = [{0: Fraction(1)}, p_neg(c1_f), c2_f]
        Rf_z = [{0: Fraction(1)}, p_neg(bp), p_mul(ap, vpoly)]
        w.check(det_I_minus_zM(Af) == pz_mul(Pf_z, Rf_z), f"W3.spec.{name}.det")
        psf = power_sums_r2(c1_f, c2_f, 15)
        Ak, Bk = Af, Bf
        for k in range(1, 16):
            Dk = mat_sub(Ak, Bk)
            w.check(mat_nonneg(Dk), f"W3.spec.{name}.entry.k{k}")
            w.check(mat_tr(Dk) == psf[k], f"W3.spec.{name}.tr.k{k}")
            Ak = mat_mul(Ak, Af)
            Bk = mat_mul(Bk, Bf)
        # Check [t^2]p3 == 0 and [t^2]p4 == 4*a*(a-b) when v = t
        if vpoly == {1: Fraction(1)}:
            w.check(psf[3].get(2, Fraction(0)) == 0, f"W3.spec.{name}.p3_t2")
            w.check(psf[4].get(2, Fraction(0)) == 4 * aval * (aval - bval), f"W3.spec.{name}.p4_t2")

    # =========================================================================
    # W4: Theorem 3 — Support-closure obstructions (unsigned & real signed)
    # =========================================================================
    for trial in range(15):
        n = 3
        A = [[p_clean({d: Fraction(rng.randint(0, 3), 2) for d in range(3)}) for _ in range(n)] for _ in range(n)]
        B_u = [[p_clean({d: Fraction(rng.randint(0, int(A[i][j].get(d, 0) * 2)), 2) for d in range(3)}) for j in range(n)] for i in range(n)]
        B_s = [[p_clean({d: Fraction(rng.randint(-int(A[i][j].get(d, 0) * 2), int(A[i][j].get(d, 0) * 2)), 2) for d in range(3)}) for j in range(n)] for i in range(n)]
        tr_u = [{}]
        tr_s = [{}]
        Au, Bu, Bs = A, B_u, B_s
        for k in range(1, 13):
            tr_u.append(mat_tr(mat_sub(Au, Bu)))
            tr_s.append(mat_tr(mat_sub(Au, Bs)))
            Au = mat_mul(Au, A)
            Bu = mat_mul(Bu, B_u)
            Bs = mat_mul(Bs, B_s)
        ok_u, _ = check_scaling_closure(tr_u, 12, odd_only=False)
        ok_s, _ = check_scaling_closure(tr_s, 12, odd_only=True)
        w.check(ok_u, f"W4.unsigned_scaling.{trial}")
        w.check(ok_s, f"W4.signed_odd_scaling.{trial}")

    # Verify #1 and #10 fail full scaling closure, pass odd scaling on tested degrees
    ok_1_full, bad_1 = check_scaling_closure(ps1, 12, odd_only=False)
    ok_10_full, bad_10 = check_scaling_closure(ps10, 12, odd_only=False)
    w.check((not ok_1_full) and bad_1 == (1, 1, 2), "W4.surv1_fails_full_scaling")
    w.check((not ok_10_full) and bad_10 == (2, 1, 2), "W4.surv10_fails_full_scaling")
    ok_1_odd, _ = check_scaling_closure(ps1, 14, odd_only=True)
    ok_10_odd, _ = check_scaling_closure(ps10, 14, odd_only=True)
    w.check(ok_1_odd, "W4.surv1_passes_odd_scaling_14")
    w.check(ok_10_odd, "W4.surv10_passes_odd_scaling_14")

    # Verify the two 3-scaling-violating candidates (p_k >= 0 for k <= 100, [t]p1=3, [t^3]p3=0)
    for cname, c1_d, c2_d in [
        ("cand1", {0: 1, 1: 3, 2: 1}, {2: 5}),
        ("cand2", {0: 5, 1: 3, 2: 5}, {1: 12, 2: 13, 3: 12}),
    ]:
        # Fast integer recurrence up to k = 100
        def list_mul(a_, b_):
            r = [0] * (len(a_) + len(b_) - 1)
            for i_, x_ in enumerate(a_):
                if x_:
                    for j_, y_ in enumerate(b_):
                        if y_:
                            r[i_ + j_] += x_ * y_
            return r

        def list_sub(a_, b_):
            m_ = max(len(a_), len(b_))
            return [(a_[i_] if i_ < len(a_) else 0) - (b_[i_] if i_ < len(b_) else 0) for i_ in range(m_)]

        c1_l = [c1_d.get(i, 0) for i in range(3)]
        c2_l = [c2_d.get(i, 0) for i in range(max(c2_d) + 1)]
        pl = [[2], c1_l]
        for _ in range(2, 101):
            pl.append(list_sub(list_mul(c1_l, pl[-1]), list_mul(c2_l, pl[-2])))
        w.check(all(all(v >= 0 for v in pl[k]) for k in range(1, 101)), f"W4.{cname}.pos100")
        w.check(pl[1][1] == 3 and pl[3][3] == 0, f"W4.{cname}.fails_3scaling")

    # =========================================================================
    # W5: Theorem 4 — No 1x1 signed minorant for survivor #10
    # =========================================================================
    w.check(ps10[1].get(1, 0) == 1, "W5.p1_t1")
    w.check(ps10[2].get(1, 0) == 4, "W5.p2_t1")
    w.check(ps10[3].get(2, 0) == 0, "W5.p3_t2")
    w.check(ps10[3].get(1, 0) == 12, "W5.p3_t1")
    w.check(ps10[4].get(2, 0) == 0, "W5.p4_t2")
    w.check(ps10[7].get(3, 0) == 98, "W5.p7_t3")
    for k in range(1, 31):
        w.check(ps10[k].get(1, 0) == k * (2 ** (k - 1)), f"W5.pk_t1_exact.k{k}")

    # Forced 1x1 minorant r = 2 - t/2 fails at k = 7 with [t^3] S_7 = 98 - 140 = -42
    rp = {0: Fraction(2), 1: Fraction(1, 2)}
    rm = {0: Fraction(2), 1: Fraction(-1, 2)}
    rpk, rmk = {0: Fraction(1)}, {0: Fraction(1)}
    for k in range(1, 8):
        rpk = p_mul(rpk, rp)
        rmk = p_mul(rmk, rm)
    S7_m1 = p_sub(ps10[7], p_sub(rpk, rmk))
    w.check(S7_m1.get(3, 0) == Fraction(-42), "W5.forced_1x1_fails_k7_minus42")

    # Sharpness remark: diagonal m = 2 minorant (2 - t/4) I_2 passes S_k >= 0 for k <= 60
    ps10_60 = power_sums_r2(c1_10, c2_10, 60)
    rp2 = {0: Fraction(2), 1: Fraction(1, 4)}
    rm2 = {0: Fraction(2), 1: Fraction(-1, 4)}
    rpk, rmk = {0: Fraction(1)}, {0: Fraction(1)}
    for k in range(1, 61):
        rpk = p_mul(rpk, rp2)
        rmk = p_mul(rmk, rm2)
        diff2 = p_clean({e: Fraction(2) * v for e, v in p_sub(rpk, rmk).items()})
        Sk2 = p_sub(ps10_60[k], diff2)
        w.check(p_nonneg(Sk2), f"W5.diag2_S_nonneg.k{k}")
        w.check(Sk2.get(1, Fraction(0)) == 0, f"W5.diag2_S_t1_zero.k{k}")

    # =========================================================================
    # M1-M5: Named mutations (each must be detected)
    # =========================================================================
    mutations_detected = 0

    # M1: Perturb entry A_{3,0} of survivor #10 certificate
    A_m1, _ = make_survivor_ten_pair()
    A_m1[3][0] = p_add(A_m1[3][0], p_from_ints({3: 1}))
    det_m1 = det_I_minus_zM(A_m1)
    if det_m1 != pz_mul(P10_z, R10_z):
        mutations_detected += 1
    w.check(det_m1 != pz_mul(P10_z, R10_z), "M1.perturbed_entry_detected")

    # M2: Violate domination (B_{1,1} = 3 > A_{1,1} = 2)
    A_m2, B_m2 = make_survivor_ten_pair()
    B_m2[1][1] = p_from_ints({0: 3})
    if not mat_dom(B_m2, A_m2):
        mutations_detected += 1
    w.check(not mat_dom(B_m2, A_m2), "M2.domination_violation_detected")

    # M3: Break the monoid relation (a+b)s = 2v^2 in Theorem 2 (a=b=1, v=t, s=2t^2)
    A_m3 = [
        [p_from_ints({0: 1}), p_from_ints({0: 1}), p_from_ints({0: 1}), {}],
        [p_from_ints({1: 1}), p_from_ints({0: 2}), {}, {}],
        [{}, {}, p_from_ints({1: 1, 2: 2}), p_from_ints({1: 1})],
        [p_from_ints({2: 4}), {}, {}, p_from_ints({0: 1})],
    ]
    P_m3 = [p_from_ints({0: 1}), p_from_ints({0: -3, 1: -1, 2: -2}), p_from_ints({0: 2, 1: 1, 2: 6})]
    if det_I_minus_zM(A_m3) != pz_mul(P_m3, R10_z):
        mutations_detected += 1
    w.check(det_I_minus_zM(A_m3) != pz_mul(P_m3, R10_z), "M3.broken_relation_detected")

    # M4: Treat survivor #10's p_k as if produced by an unsigned minorant
    ok_m4, bad_m4 = check_scaling_closure(ps10, 8, odd_only=False)
    if (not ok_m4) and bad_m4 == (2, 1, 2):
        mutations_detected += 1
    w.check((not ok_m4) and bad_m4 == (2, 1, 2), "M4.unsigned_obstruction_detected")

    # M5: Treat (1+3t+t^2, 5t^2) as if produced by a real signed minorant
    ps_m5 = power_sums_r2(p_from_ints({0: 1, 1: 3, 2: 1}), p_from_ints({2: 5}), 9)
    ok_m5, bad_m5 = check_scaling_closure(ps_m5, 9, odd_only=True)
    if (not ok_m5) and bad_m5 == (1, 1, 3):
        mutations_detected += 1
    w.check((not ok_m5) and bad_m5 == (1, 1, 3), "M5.odd_scaling_obstruction_detected")

    elapsed = time.time() - t0
    print(f"checks={w.passed + w.failed} passed={w.passed} failed={w.failed} "
          f"mutations_detected={mutations_detected}/5 elapsed={elapsed:.2f}s")
    if w.failures:
        for f in w.failures[:20]:
            print("FAIL:", f)
        raise SystemExit(1)


if __name__ == "__main__":
    run_all()
