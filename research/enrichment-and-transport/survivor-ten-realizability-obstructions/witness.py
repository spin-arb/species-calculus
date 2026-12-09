#!/usr/bin/env python3
"""Exact-arithmetic witness for weighted-multiplicative-realizability-obstructions.

Pure Python standard library (int, fractions.Fraction). No external dependencies.
Runs four test suites (W1-W4) and five named negative controls / mutations (M1-M5).
"""

from __future__ import annotations

import itertools
import random
import sys
from fractions import Fraction


# ---------------------------------------------------------------------------
# Exact polynomial arithmetic over Z[t] (lists of ints) and Z[t][x]
# ---------------------------------------------------------------------------

def poly_trim(p: list[int]) -> list[int]:
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def poly_add(a: list[int], b: list[int], sign: int = 1) -> list[int]:
    n = max(len(a), len(b))
    res = [(a[i] if i < len(a) else 0) + sign * (b[i] if i < len(b) else 0) for i in range(n)]
    return poly_trim(res)


def poly_mul(a: list[int], b: list[int]) -> list[int]:
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    res[i + j] += x * y
    return poly_trim(res)


def poly_scale(a: list[int], c: int) -> list[int]:
    return poly_trim([x * c for x in a])


def poly_adams(a: list[int], k: int) -> list[int]:
    """Adams operation psi^k(f)(t) = f(t^k)."""
    if a == [0]:
        return [0]
    res = [0] * ((len(a) - 1) * k + 1)
    for i, c in enumerate(a):
        res[i * k] = c
    return poly_trim(res)


def poly_eval_int(a: list[int], val: int) -> int:
    s = 0
    for c in reversed(a):
        s = s * val + c
    return s


def poly_nonneg(a: list[int]) -> bool:
    return all(c >= 0 for c in a)


def xpoly_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    """Multiply polynomials in x whose coefficients are polynomials in Z[t]."""
    res = [[0] for _ in range(len(A) + len(B) - 1)]
    for i, pa in enumerate(A):
        for j, pb in enumerate(B):
            res[i + j] = poly_add(res[i + j], poly_mul(pa, pb))
    return res


def xpoly_add(A: list[list[int]], B: list[list[int]], sign: int = 1) -> list[list[int]]:
    n = max(len(A), len(B))
    res = []
    for i in range(n):
        pa = A[i] if i < len(A) else [0]
        pb = B[i] if i < len(B) else [0]
        res.append(poly_add(pa, pb, sign))
    return res


def charpoly_zt(M: list[list[list[int]]]) -> list[list[int]]:
    """Exact det(xI - M) in Z[t][x] by permutation expansion (small n <= 6)."""
    n = len(M)
    # Build xI - M as matrix of x-polynomials
    A = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                row.append([poly_scale(M[i][j], -1), [1]])
            else:
                row.append([poly_scale(M[i][j], -1)])
        A.append(row)
    total = [[0]]
    for perm in itertools.permutations(range(n)):
        # Compute permutation sign
        inv = 0
        for i in range(n):
            for j in range(i + 1, n):
                if perm[i] > perm[j]:
                    inv += 1
        sgn = -1 if (inv % 2) else 1
        prod = [[1]]
        zero = False
        for i in range(n):
            entry = A[i][perm[i]]
            if entry == [[0]]:
                zero = True
                break
            prod = xpoly_mul(prod, entry)
        if not zero:
            total = xpoly_add(total, prod, sgn)
    while len(total) > 1 and total[-1] == [0]:
        total.pop()
    return total


def mat_mul_zt(A: list[list[list[int]]], B: list[list[list[int]]]) -> list[list[list[int]]]:
    n = len(A)
    C = [[[0] for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            s = [0]
            for k in range(n):
                if A[i][k] != [0] and B[k][j] != [0]:
                    s = poly_add(s, poly_mul(A[i][k], B[k][j]))
            C[i][j] = s
    return C


def mat_trace_zt(A: list[list[list[int]]]) -> list[int]:
    s = [0]
    for i in range(len(A)):
        s = poly_add(s, A[i][i])
    return s


def power_sums_from_e(e: list[list[int]], max_k: int) -> list[list[int]]:
    """Newton's identities: given e[1..d], return p[0..max_k] over Z[t]."""
    d = len(e) - 1
    p: list[list[int]] = [[d]]
    for k in range(1, max_k + 1):
        s = [0]
        for j in range(1, min(k, d) + 1):
            term = poly_mul(e[j], p[k - j])
            s = poly_add(s, term, 1 if (j % 2 == 1) else -1)
        if k <= d:
            # p_k = sum_{j=1}^{k-1} (-1)^{j-1} e_j p_{k-j} + (-1)^{k-1} k e_k
            # Note: above loop added (-1)^{k-1} e_k * p_0 = (-1)^{k-1} d e_k; replace d by k
            diff = poly_scale(e[k], k - d)
            s = poly_add(s, diff, 1 if (k % 2 == 1) else -1)
        p.append(s)
    return p


def mobius(n: int) -> int:
    if n == 1:
        return 1
    mu = 1
    d = 2
    x = n
    while d * d <= x:
        if x % d == 0:
            x //= d
            if x % d == 0:
                return 0
            mu = -mu
        d += 1
    if x > 1:
        mu = -mu
    return mu


def necklaces_from_traces(N: list[list[int]], max_c: int) -> list[list[int]]:
    """Compute a_c(t) = (1/c) sum_{d|c} mu(c/d) psi^{c/d}(N_d(t)), asserting exact divisibility."""
    a: list[list[int]] = [[0]]
    for c in range(1, max_c + 1):
        s = [0]
        for d in range(1, c + 1):
            if c % d == 0:
                m = mobius(c // d)
                if m != 0:
                    s = poly_add(s, poly_adams(N[d], c // d), m)
        for coef in s:
            assert coef % c == 0, f"necklace a_{c} not integral: {s}"
        a.append(poly_trim([coef // c for coef in s]))
    return a


# ---------------------------------------------------------------------------
# Exact characteristic polynomial over Q for rational matrices (Faddeev-LeVerrier)
# ---------------------------------------------------------------------------

def charpoly_q(M: list[list[Fraction]]) -> list[Fraction]:
    """Return coefficients [c_0, c_1, ..., c_n] of det(xI - M) = sum c_k x^k over Q."""
    n = len(M)
    # Use permutation expansion for small n <= 5, or Faddeev-LeVerrier for any n
    # Faddeev-LeVerrier over Q is exact and O(n^4).
    B = [[Fraction(1) if i == j else Fraction(0) for j in range(n)] for i in range(n)]
    c = [Fraction(0)] * (n + 1)
    c[n] = Fraction(1)
    for k in range(1, n + 1):
        # MB = M * B
        MB = [[sum(M[i][r] * B[r][j] for r in range(n)) for j in range(n)] for i in range(n)]
        tr = sum(MB[i][i] for i in range(n))
        ck = -tr / k
        c[n - k] = ck
        B = [[MB[i][j] + (ck if i == j else Fraction(0)) for j in range(n)] for i in range(n)]
    return c


# ---------------------------------------------------------------------------
# Sparse polynomial matrices over Q[t^{1/m}] for tropical potential shifting
# ---------------------------------------------------------------------------

def tropical_max_boundary(M_sparse: list[list[dict[Fraction, Fraction]]]):
    """Given M over Q>=0[t^{±1/m}] (dict exponent->coeff), compute max cycle mean mu_max,
    Bellman-Ford potentials d_i, shifted boundary matrix A_hat(0), and verify e + d_i - d_j <= mu_max.
    """
    n = len(M_sparse)
    # Build edge list (u, v, exp)
    edges = []
    for i in range(n):
        for j in range(n):
            for exp, coef in M_sparse[i][j].items():
                if coef > 0:
                    edges.append((i, j, exp))
    # Restrict to vertices/edges on at least one cycle (SCCs with at least one edge)
    adj = {i: set() for i in range(n)}
    for u, v, _ in edges:
        adj[u].add(v)
    # Reachability
    reach = {}
    for s in range(n):
        seen = set()
        stack = list(adj[s])
        while stack:
            x = stack.pop()
            if x not in seen:
                seen.add(x)
                stack.extend(adj[x])
        reach[s] = seen
    cyc_edges = [(u, v, e) for (u, v, e) in edges if u in reach[v]]
    assert cyc_edges, "matrix has no directed cycles"

    # Compute exact max cycle mean via Karp's theorem on cyc_edges
    # dp[k][v] = max weight of a k-edge walk ending at v (starting anywhere)
    NEG_INF = None
    dp = [{v: Fraction(0) for v in range(n)}]
    for k in range(1, n + 1):
        cur = {v: NEG_INF for v in range(n)}
        prev = dp[k - 1]
        for u, v, e in cyc_edges:
            if prev[u] is not None:
                val = prev[u] + e
                if cur[v] is None or val > cur[v]:
                    cur[v] = val
        dp.append(cur)

    # Karp's formula: mu_max = max_{v: dp[n][v] is not None} min_{0<=k<n: dp[k][v] is not None} (dp[n][v] - dp[k][v]) / (n - k)
    mu_max = None
    for v in range(n):
        if dp[n][v] is None:
            continue
        best_v = None
        for k in range(n):
            if dp[k][v] is not None:
                slope = (dp[n][v] - dp[k][v]) / (n - k)
                if best_v is None or slope < best_v:
                    best_v = slope
        if best_v is not None and (mu_max is None or best_v > mu_max):
            mu_max = best_v
    assert mu_max is not None

    # Bellman-Ford potentials: d[v] = max weight of walk ending at v with weights (e - mu_max)
    d = [Fraction(0)] * n
    for _ in range(n):
        changed = False
        for u, v, e in cyc_edges:
            cand = d[u] + (e - mu_max)
            if cand > d[v]:
                d[v] = cand
                changed = True
        if not changed:
            break

    # Verify d[u] + e - d[v] <= mu_max for all cycle edges
    for u, v, e in cyc_edges:
        assert d[u] + e - d[v] <= mu_max, f"potential violation on ({u},{v},{e})"

    # Construct A_hat(0): keep terms achieving equality d[u] + e - d[v] == mu_max
    A_hat = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    cyc_set = {(u, v) for u, v, _ in cyc_edges}
    for i in range(n):
        for j in range(n):
            if (i, j) not in cyc_set:
                continue
            for exp, coef in M_sparse[i][j].items():
                if coef > 0 and d[i] + exp - d[j] == mu_max:
                    A_hat[i][j] += coef
    return mu_max, d, A_hat


def charpoly_sparse_q(M_sparse: list[list[dict[Fraction, Fraction]]]) -> list[dict[Fraction, Fraction]]:
    """Exact det(xI - M) over Q[t^{±1/m}][x] by permutation expansion (n <= 5)."""
    n = len(M_sparse)
    # Each entry is list of dicts (powers of x)
    def smul(a, b):
        res = {}
        for ea, va in a.items():
            for eb, vb in b.items():
                res[ea + eb] = res.get(ea + eb, Fraction(0)) + va * vb
        return {e: v for e, v in res.items() if v != 0}

    def sadd(a, b, s=1):
        res = dict(a)
        for eb, vb in b.items():
            res[eb] = res.get(eb, Fraction(0)) + s * vb
        return {e: v for e, v in res.items() if v != 0}

    def xmul(A, B):
        res = [{} for _ in range(len(A) + len(B) - 1)]
        for i, da in enumerate(A):
            if not da:
                continue
            for j, db in enumerate(B):
                if not db:
                    continue
                res[i + j] = sadd(res[i + j], smul(da, db))
        return res

    A = []
    for i in range(n):
        row = []
        for j in range(n):
            neg = {e: -v for e, v in M_sparse[i][j].items() if v != 0}
            if i == j:
                row.append([neg, {Fraction(0): Fraction(1)}])
            else:
                row.append([neg])
        A.append(row)

    total = [{} for _ in range(n + 1)]
    for perm in itertools.permutations(range(n)):
        inv = sum(1 for i in range(n) for j in range(i + 1, n) if perm[i] > perm[j])
        sgn = -1 if (inv % 2) else 1
        prod = [{Fraction(0): Fraction(1)}]
        zero = False
        for i in range(n):
            ent = A[i][perm[i]]
            if len(ent) == 1 and not ent[0]:
                zero = True
                break
            prod = xmul(prod, ent)
        if not zero:
            for k, dk in enumerate(prod):
                if dk:
                    total[k] = sadd(total[k], dk, sgn)
    return total


# ---------------------------------------------------------------------------
# Test suites W1 - W4 and negative controls M1 - M5
# ---------------------------------------------------------------------------

def run_suite(mutation: str | None = None) -> int:
    checks = 0

    # =========================================================================
    # W1: Weighted Kim-Ormes-Roush counterexamples & tropical potential shifting
    # =========================================================================
    base_val = 2 if mutation == "M2" else 3
    # Q_0(x) = (x - base - t)(x - base)^2 (x^2 + base^2)
    Q0_poly = xpoly_mul(
        xpoly_mul([[-base_val, -1], [1]], [[-base_val], [1]]),
        xpoly_mul([[-base_val], [1]], [[base_val * base_val], [0], [1]]),
    )
    # Extract e_1..e_5 from Q0_poly = x^5 - e_1 x^4 + e_2 x^3 - e_3 x^2 + e_4 x - e_5
    assert len(Q0_poly) == 6 and Q0_poly[5] == [1]
    e_Q0 = [[1]] + [poly_scale(Q0_poly[5 - k], -1 if (k % 2 == 1) else 1) for k in range(1, 6)]
    N_Q0 = power_sums_from_e(e_Q0, 24)
    a_Q0 = necklaces_from_traces(N_Q0, 24)
    for c in range(1, 25):
        assert poly_nonneg(a_Q0[c]), f"M2/W1: a_{c}(Q0) has negative coeff: {a_Q0[c]}"
        checks += 1

    # Verify exact decomposition N_k(Q_0) = ((3+t)^k - 3^k) + 3^k*(3 + i^k + (-i)^k)
    for k in range(1, 25):
        # Compute (3+t)^k - 3^k
        pow_3t = [1]
        for _ in range(k):
            pow_3t = poly_mul(pow_3t, [base_val, 1])
        part1 = poly_add(pow_3t, [base_val ** k], -1)
        ik_sum = 0 if (k % 2 == 1) else (2 if (k % 4 == 0) else -2)
        part0 = [(base_val ** k) * (3 + ik_sum)]
        assert N_Q0[k] == poly_add(part1, part0)
        checks += 1

    # Verify asymptotic bound base^c > (5*base / (base-1)) * base^(c/2) for c = 4..40 (for base=3: 3^c > (15/2)*3^(c/2))
    for c in range(4, 41):
        # Exact integer check: 2 * 3^c > 15 * 3^(c//2 + (1 if c%2 else 0))? Actually floor(c/2)+1:
        # c * a_c^(0) >= 3^c - (5/2)*(3^(c//2 + 1) - 3)
        lhs = 2 * (base_val ** c)
        rhs = 5 * (base_val ** (c // 2 + 1) - base_val)
        assert lhs > rhs, f"asymptotic bound failed at c={c}"
        checks += 1

    # Check Q_0(-3)|_{t=0} != 0 (blocks peripheral -3 required by Perron-Frobenius for +-3i)
    Q0_at_0 = [c[0] for c in Q0_poly]
    val_neg3 = sum(Q0_at_0[k] * ((-base_val) ** k) for k in range(len(Q0_at_0)))
    assert val_neg3 != 0
    checks += 1

    # Q_inf(x) = (x - 3t - 1)(x - 3t)^2 (x^2 + 9t^2)
    Qinf_poly = xpoly_mul(
        xpoly_mul([[-1, -3], [1]], [[0, -3], [1]]),
        xpoly_mul([[0, -3], [1]], [[0, 0, 9], [0], [1]]),
    )
    assert len(Qinf_poly) == 6 and Qinf_poly[5] == [1]
    # Check Q_inf|_{t=0} = x^4(x - 1) (strictly Perron and realizable!)
    Qinf_at_0 = [c[0] for c in Qinf_poly]
    assert Qinf_at_0 == [0, 0, 0, 0, -1, 1]
    checks += 1
    e_Qinf = [[1]] + [poly_scale(Qinf_poly[5 - k], -1 if (k % 2 == 1) else 1) for k in range(1, 6)]
    N_Qinf = power_sums_from_e(e_Qinf, 24)
    a_Qinf = necklaces_from_traces(N_Qinf, 24)
    for c in range(1, 25):
        assert poly_nonneg(a_Qinf[c]), f"a_{c}(Qinf) negative: {a_Qinf[c]}"
        # Also check leading term [t^c] a_c(Qinf) == [t^0] a_c(Q0)
        lead_c = a_Qinf[c][c] if c < len(a_Qinf[c]) else 0
        assert lead_c == a_Q0[c][0]
        checks += 2
    # Check leading-slope polynomial Q_{inf, max}(y) = (y-3)^3(y^2+9), nonvanishing at -3
    Qinf_max = [0] * 6
    Qinf_max[5] = 1
    for k in range(1, 6):
        ek = e_Qinf[k]
        lead = ek[k] if len(ek) > k else 0
        Qinf_max[5 - k] = (-lead) if (k % 2 == 1) else lead
    assert Qinf_max == Q0_at_0
    checks += 1

    # Tropical potential shifting checks on 15 random sparse matrices over Q>=0[t^{±1/2}]
    rng = random.Random(20261209)
    for trial in range(15):
        n = 4
        M_sp = [[{} for _ in range(n)] for _ in range(n)]
        # Make strongly connected via a 4-cycle + random extra edges with unbalanced off-diagonal exponents
        for i in range(n):
            j = (i + 1) % n
            exp = Fraction(rng.randint(-1, 3), 2)
            M_sp[i][j][exp] = Fraction(rng.randint(1, 3))
        if trial == 0:
            # Explicit unbalanced matrix where off-diagonal has t^3 balanced by t^0 (mu_max = 3/2)
            M_sp = [[{} for _ in range(n)] for _ in range(n)]
            M_sp[0][1] = {Fraction(3): Fraction(1)}
            M_sp[1][0] = {Fraction(0): Fraction(1)}
            M_sp[0][0] = {Fraction(1): Fraction(2)}
            M_sp[1][2] = {Fraction(0): Fraction(1)}
            M_sp[2][3] = {Fraction(1): Fraction(1)}
            M_sp[3][0] = {Fraction(0): Fraction(1)}
        else:
            for _ in range(5):
                i, j = rng.randrange(n), rng.randrange(n)
                exp = Fraction(rng.randint(-1, 4), 2)
                M_sp[i][j][exp] = M_sp[i][j].get(exp, Fraction(0)) + Fraction(rng.randint(1, 2))

        mu_max, d_pot, A_hat = tropical_max_boundary(M_sp)
        if mutation == "M3" and trial == 0:
            # Mutation M3: drop potentials (d_i = 0) and assert all edge exponents <= mu_max
            for i in range(n):
                for j in range(n):
                    for e_val in M_sp[i][j]:
                        assert e_val <= mu_max, "M3 detected: unshifted exponent exceeds mu_max"
        # Compare charpoly(A_hat) with leading-slope polynomial of charpoly_sparse_q(M_sp)
        cp_full = charpoly_sparse_q(M_sp)
        cp_lead = [Fraction(0)] * (n + 1)
        for deg_x in range(n + 1):
            k = n - deg_x
            target_exp = k * mu_max
            for e_val, coef in cp_full[deg_x].items():
                assert e_val <= target_exp, f"exponent {e_val} > {target_exp}"
            cp_lead[deg_x] = cp_full[deg_x].get(target_exp, Fraction(0))
        cp_hat = charpoly_q(A_hat)
        assert cp_hat == cp_lead, f"trial {trial}: {cp_hat} != {cp_lead}"
        checks += 2

    # =========================================================================
    # W2: Sign-reduction theorem & 3x3 certificate for survivor #1
    # =========================================================================
    # Survivor #1: P_1(x) = x^2 - (1 + 2t + t^2)x + 3t^2
    P1 = [[0, 0, 3], [-1, -2, -1], [1]]
    target_P1_signed = xpoly_mul(P1, [[0, 1], [1]])      # P_1(x)(x + t)
    target_P1_unsigned = xpoly_mul(P1, [[0, 0, -1], [0], [1]])  # P_1(x)(x^2 - t^2)

    A1 = [
        [[1], [2], [0]],
        [[0, 1], [0, 1], [0, 0, 1 if mutation == "M1" else 2]],
        [[0], [0, 1], [0, 0, 1]],
    ]
    cp_A1 = charpoly_zt(A1)
    assert cp_A1 == target_P1_signed, f"M1/W2: charpoly(A1)={cp_A1} != {target_P1_signed}"
    checks += 1

    # Direct sum lift A1 (+) [t] -> 4x4 certificate of P_1(x)(x^2 - t^2)
    A1_lift = [
        [[1], [2], [0], [0]],
        [[0, 1], [0, 1], [0, 0, 2], [0]],
        [[0], [0, 1], [0, 0, 1], [0]],
        [[0], [0], [0], [0, 1]],
    ]
    assert charpoly_zt(A1_lift) == target_P1_unsigned
    checks += 1

    # Trace check for k = 1..40: tr(A1^k) - (-t)^k == p_k(E_1) in N[t]
    e_E1 = [[1], [1, 2, 1], [0, 0, 3]]
    p_E1 = power_sums_from_e(e_E1, 40)
    Ak = [[[1] if i == j else [0] for j in range(3)] for i in range(3)]
    for k in range(1, 41):
        Ak = mat_mul_zt(Ak, A1)
        tr_k = mat_trace_zt(Ak)
        corr = [0] * (k + 1)
        corr[k] = -1 if (k % 2 == 1) else 1
        lhs = poly_add(tr_k, corr, -1)
        assert lhs == p_E1[k] and poly_nonneg(p_E1[k])
        checks += 1

    # General direct-sum lift check on cyclic matrix C_{d, e} for d = 1..5, e = 0..3
    for d in range(1, 6):
        for e_exp in range(4):
            C = [[[0] for _ in range(d)] for _ in range(d)]
            for i in range(d - 1):
                C[i][i + 1] = [1]
            w = [0] * (e_exp + 1)
            w[e_exp] = 1
            C[d - 1][0] = w
            cp_C = charpoly_zt(C)
            expected = [poly_scale(w, -1)] + [[0]] * (d - 1) + [[1]]
            assert cp_C == expected
            # Verify (x^d + w)(x^d - w) = x^{2d} - w^2
            plus = [w] + [[0]] * (d - 1) + [[1]]
            prod = xpoly_mul(plus, cp_C)
            w2 = poly_mul(w, w)
            exp_prod = [poly_scale(w2, -1)] + [[0]] * (2 * d - 1) + [[1]]
            assert prod == exp_prod
            checks += 1

    # =========================================================================
    # W3: Exact values for P_10(x)(x^2+t) and P_10(x)(x^4-t^2); 4x4 R>=0[t] proof
    # =========================================================================
    P10 = [[2, 1, 3], [-3, -1, -1], [1]]
    Q_small = xpoly_mul(P10, [[0, 1], [0], [1]])       # P_10(x)(x^2 + t)
    Q_full = xpoly_mul(P10, [[0, 0, -1], [0], [0], [0], [1]])  # P_10(x)(x^4 - t^2)

    e_small = [[1]] + [poly_scale(Q_small[4 - k], -1 if (k % 2 == 1) else 1) for k in range(1, 5)]
    assert e_small[1] == [3, 1, 1]
    assert e_small[2] == [2, 2, 3]
    assert e_small[3] == [0, 3, 1, 1]
    assert e_small[4] == [0, 2, 1, 3]
    checks += 4

    N_small = power_sums_from_e(e_small, 10)
    assert N_small[1] == [3, 1, 1]
    assert N_small[2][:5] == [5, 2, 1, 2, 1]
    assert N_small[3][:4] == [9, 12, 0, 7]
    assert N_small[4][:4] == [17, 32, 2, 16]
    n5_t2 = 20 if mutation == "M5" else 10
    assert N_small[5][2] == n5_t2, f"M5/W3: [t^2]N_5={N_small[5][2]} != {n5_t2}"
    checks += 5

    e_full = [[1]] + [poly_scale(Q_full[6 - k], -1 if (k % 2 == 1) else 1) for k in range(1, 7)]
    N_full = power_sums_from_e(e_full, 10)
    assert N_full[1] == [3, 1, 1]
    assert N_full[2][:3] == [5, 4, 1]
    assert N_full[3][:3] == [9, 12, 0]
    assert N_full[4][:3] == [17, 32, 4]
    assert N_full[5][2] == 10
    checks += 5

    # Verify the Case II exact bound (1/2)[t^1]det + [t^2]det <= 1 < 2 over Q>=0 on 200 rational points
    pairs4 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    def comp4(p):
        return tuple(x for x in range(4) if x not in p)

    for trial in range(200):
        a0 = Fraction(1) + Fraction(rng.randint(0, 10), 10)
        a1 = Fraction(3) - a0
        delta = a0 * a1 - 2
        b_choice = trial % 3
        c_choice = (trial // 3) % 3
        b2 = Fraction(1) if b_choice == 0 else (Fraction(0) if b_choice == 1 else Fraction(rng.randint(1, 9), 10))
        c2 = Fraction(1) if c_choice == 0 else (Fraction(0) if c_choice == 1 else Fraction(rng.randint(1, 9), 10))
        b3 = Fraction(1) - b2
        c3 = Fraction(1) - c2
        a = [a0, a1, Fraction(0), Fraction(0)]
        b = [Fraction(0), Fraction(0), b2, b3]
        c = [Fraction(0), Fraction(0), c2, c3]
        c0_ok = [p for p in pairs4 if c[p[0]] == 0 and c[p[1]] == 0]
        c1_ok = [p for p in pairs4 if b[p[0]] == 0 and b[p[1]] == 0]
        w0 = [Fraction(rng.randint(1, 5)) for _ in c0_ok]
        w1 = [Fraction(rng.randint(1, 5)) for _ in c1_ok]
        s0, s1 = sum(w0), sum(w1)
        c0 = {p: (delta * w0[c0_ok.index(p)] / s0 if p in c0_ok else Fraction(0)) for p in pairs4}
        c1 = {p: (w1[c1_ok.index(p)] / s1 if p in c1_ok else Fraction(0)) for p in pairs4}

        W0 = sum((a[k] + a[l]) * c0[p] for p in pairs4 for k, l in [comp4(p)])
        Wt = (
            Fraction(1) - delta
            + sum((b[k] + b[l]) * c0[p] for p in pairs4 for k, l in [comp4(p)])
            + sum((a[k] + a[l]) * c1[p] for p in pairs4 for k, l in [comp4(p)])
        )
        D1_c = (
            -sum((a[k] * b[l] + a[l] * b[k]) * c0[p] for p in pairs4 for k, l in [comp4(p)])
            + sum(c0[p] * c1[comp4(p)] for p in pairs4)
        )
        D2_c = (
            -sum((a[k] * c[l] + a[l] * c[k] + b[k] * b[l]) * c0[p] for p in pairs4 for k, l in [comp4(p)])
            - sum((a[k] * b[l] + a[l] * b[k]) * c1[p] for p in pairs4 for k, l in [comp4(p)])
            + c0[(0, 1)] * b2 * b3
        )
        max_W0 = max(Fraction(1, 2) * b[m] + c[m] for m in range(4))
        # Using upper bound 1 on (a_m/2 + b_m)
        L_bound = Fraction(1, 2) * D1_c + D2_c + max_W0 * W0 + Wt
        assert L_bound <= Fraction(1), f"Case II bound exceeded 1: {L_bound}"
        checks += 1

    # =========================================================================
    # W4: Injectivity of 5-walk lower bound (n >= 6 and n >= 8) & conservation law
    # =========================================================================
    # Test 30 random matrices (including edge-sharing 3-cycles on p_1) for:
    #   [t^2] tr(B^5) >= 5*(a_u + a_v) + 5 * #{directed simple weight-t 3-cycles hitting p_1}
    # and the two-disjoint-p_r version for P_10(x)(x^4 - t^2).
    for trial in range(30):
        n = 6 if trial < 20 else 7
        B = [[[0] for _ in range(n)] for _ in range(n)]
        # Place loops: v_T = 0 has t, other vertices have random 1-loops (none on 0)
        B[0][0] = [0, 1]
        for i in range(1, n):
            B[i][i] = [rng.randint(0, 2)]
        # Place unique weight-t 2-cycle p_1 = {1, 2}: 1->2 weight 1, 2->1 weight t
        B[1][2] = [1]
        B[2][1] = [0, 1]
        # Optionally place second disjoint weight-t 2-cycle p_2 = {3, 4} for trial >= 20
        two_cycles = [(1, 2)]
        if trial >= 20:
            B[3][4] = [1]
            B[4][3] = [0, 1]
            two_cycles.append((3, 4))
        # Add random weight-1 and weight-t edges avoiding v_T = 0 and avoiding extra weight-t 2-cycles
        if trial == 0:
            # Explicit test case where a weight-t 3-cycle shares the edge 1->2 of p_1!
            # Cycle 1 -> 2 -> 3 -> 1 with weights 1, 1, t: shares 1->2 with p_1!
            B[1][1] = [0]
            B[2][2] = [0]
            B[3][3] = [0]
            B[2][3] = [1]
            B[3][1] = [0, 1]
        else:
            for i in range(1, n):
                for j in range(1, n):
                    if i == j or (i, j) in [(1, 2), (2, 1), (3, 4), (4, 3)]:
                        continue
                    # Only add 1-edges or t-edges that don't create new weight-t 2-cycles
                    r = rng.randrange(5)
                    if r == 0:
                        B[i][j] = [rng.randint(1, 2)]
                    elif r == 1 and B[j][i] == [0]:
                        B[i][j] = [0, rng.randint(1, 2)]
        # Verify no extra weight-t 2-cycles beyond `two_cycles`
        p_set = set(two_cycles)
        for i in range(n):
            for j in range(i + 1, n):
                c_ij = poly_mul(B[i][j], B[j][i])
                wt_t = c_ij[1] if len(c_ij) > 1 else 0
                if (i, j) in p_set:
                    assert wt_t == 1
                else:
                    if wt_t > 0:
                        B[i][j] = [0]  # clean up if collision occurred

        # Compute exact B^5
        B2 = mat_mul_zt(B, B)
        B4 = mat_mul_zt(B2, B2)
        B5 = mat_mul_zt(B4, B)
        tr5 = mat_trace_zt(B5)
        t2_N5 = tr5[2] if len(tr5) > 2 else 0

        # Count Family 1: loops on union of two_cycles
        p_verts = {v for pair in two_cycles for v in pair}
        fam1 = sum(B[v][v][0] for v in p_verts)
        # Count Family 2: directed simple weight-t 3-cycles intersecting p_verts
        fam2 = 0
        fam2_overcount = 0
        for i, j, k in itertools.combinations(range(n), 3):
            for cyc in [(i, j, k), (i, k, j)]:
                p12 = poly_mul(B[cyc[0]][cyc[1]], B[cyc[1]][cyc[2]])
                p123 = poly_mul(p12, B[cyc[2]][cyc[0]])
                mult = p123[1] if len(p123) > 1 else 0
                if mult > 0:
                    hits = len(set(cyc) & p_verts)
                    if hits > 0:
                        fam2 += mult
                        fam2_overcount += mult * hits

        if mutation == "M4" and trial == 0:
            assert 5 * (fam1 + fam2_overcount) <= t2_N5, "M4 detected: overcounted |V(C) cap p_1| exceeds [t^2]tr(B^5)"
        assert 5 * (fam1 + fam2) <= t2_N5, f"trial {trial}: 5*({fam1}+{fam2}) > {t2_N5}"
        checks += 1

    # Verify Newton's identity linking [t^2]N_5 = 10 and [t^2]e_5 = 0 for P_10(x)(x^2+t)
    # N_5 - e_1 N_4 + e_2 N_3 - e_3 N_2 + e_4 N_1 = 5 e_5 = 0
    lhs_newton = N_small[5]
    lhs_newton = poly_add(lhs_newton, poly_mul(e_small[1], N_small[4]), -1)
    lhs_newton = poly_add(lhs_newton, poly_mul(e_small[2], N_small[3]), 1)
    lhs_newton = poly_add(lhs_newton, poly_mul(e_small[3], N_small[2]), -1)
    lhs_newton = poly_add(lhs_newton, poly_mul(e_small[4], N_small[1]), 1)
    assert lhs_newton == [0]
    checks += 1

    return checks


def main() -> int:
    total = run_suite(None)
    mutations = ["M1", "M2", "M3", "M4", "M5"]
    detected = []
    for m in mutations:
        try:
            run_suite(m)
        except AssertionError as exc:
            detected.append((m, str(exc)))
        else:
            print(f"FAIL: mutation {m} was NOT detected!", file=sys.stderr)
            return 1
    print(f"PASS: {total} checks, 0 failures; {len(detected)}/{len(mutations)} mutations detected.")
    for m, msg in detected:
        print(f"  {m} detected: {msg}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
