#!/usr/bin/env python3
"""Exact witness for enrichment-and-transport--survivor-ten-slope-obstruction-and-rome.

Verifies all exact identities, structural classifications, universal vertex lower
bounds, the explicit 3x3 rome F(z, t), the strongly connected 7x7 certificate A7*
of x^3 P_10(x)(x^2 + t), the 9x9 unsigned certificate A9 = A7* (+) C of
x^3 P_10(x)(x^4 - t^2), and five named negative controls / mutations (M1-M5).

Pure Python standard library; exact integer polynomial arithmetic only.
"""

from itertools import permutations
from math import comb


# ---------------------------------------------------------------------------
# Exact polynomial arithmetic over Z[t] and Z[t][x] / Z[t][z]
# ---------------------------------------------------------------------------

def p_trim(a):
    res = list(a)
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res or [0]


def p_add(a, b):
    n = max(len(a), len(b))
    return p_trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])


def p_sub(a, b):
    n = max(len(a), len(b))
    return p_trim([(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)])


def p_neg(a):
    return p_trim([-c for c in a])


def p_mul(a, b):
    if a == [0] or b == [0]:
        return [0]
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            if y == 0:
                continue
            res[i + j] += x * y
    return p_trim(res)


def p_scale(a, k):
    return p_trim([c * k for c in a])


def p_div_int(a, k):
    assert k != 0 and all(c % k == 0 for c in a), f"not divisible by {k}: {a}"
    return p_trim([c // k for c in a])


def p_coeff(a, e):
    return a[e] if 0 <= e < len(a) else 0


def p_is_nonneg(a):
    return all(c >= 0 for c in a)


def p_deg(a):
    a = p_trim(a)
    return -1 if a == [0] else len(a) - 1


# Bivariate polynomials in Z[t][u] (u = x or z), represented as list of Z[t] polys
def u_trim(A):
    res = [p_trim(p) for p in A]
    while len(res) > 1 and res[-1] == [0]:
        res.pop()
    return res or [[0]]


def u_add(A, B):
    n = max(len(A), len(B))
    return u_trim([p_add(A[i] if i < len(A) else [0], B[i] if i < len(B) else [0]) for i in range(n)])


def u_sub(A, B):
    n = max(len(A), len(B))
    return u_trim([p_sub(A[i] if i < len(A) else [0], B[i] if i < len(B) else [0]) for i in range(n)])


def u_mul(A, B):
    if A == [[0]] or B == [[0]]:
        return [[0]]
    res = [[0] for _ in range(len(A) + len(B) - 1)]
    for i, ai in enumerate(A):
        if ai == [0]:
            continue
        for j, bj in enumerate(B):
            if bj == [0]:
                continue
            res[i + j] = p_add(res[i + j], p_mul(ai, bj))
    return u_trim(res)


# Matrix routines over Z[t] and Z[t][u]
def mat_mul(X, Y):
    n = len(X)
    R = [[[0] for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for k in range(n):
            if X[i][k] == [0]:
                continue
            for j in range(n):
                if Y[k][j] == [0]:
                    continue
                R[i][j] = p_add(R[i][j], p_mul(X[i][k], Y[k][j]))
    return R


def mat_trace(X):
    s = [0]
    for i in range(len(X)):
        s = p_add(s, X[i][i])
    return s


def revchar_faddeev(A):
    """Return det(I - zA) as a polynomial in z over Z[t] via Faddeev-LeVerrier."""
    n = len(A)
    M = [[[1] if i == j else [0] for j in range(n)] for i in range(n)]
    coeffs = [[1]]
    for k in range(1, n + 1):
        B = mat_mul(A, M)
        trB = mat_trace(B)
        ck = p_neg(p_div_int(trB, k))
        coeffs.append(ck)
        M = [[p_add(B[i][j], ck) if i == j else B[i][j] for j in range(n)] for i in range(n)]
    return u_trim(coeffs)


def charpoly_leibniz(A):
    """Return (det(xI - A), nonzero_perm_count) by exact Leibniz permutation expansion."""
    n = len(A)
    M = [[([p_neg(A[i][j]), [1]] if i == j else [p_neg(A[i][j])]) for j in range(n)] for i in range(n)]
    det = [[0]]
    nz = 0
    for perm in permutations(range(n)):
        if any(M[i][perm[i]] == [[0]] for i in range(n)):
            continue
        nz += 1
        inv = sum(1 for i in range(n) for j in range(i + 1, n) if perm[i] > perm[j])
        term = [[1]]
        for i in range(n):
            term = u_mul(term, M[i][perm[i]])
        det = u_add(det, term) if inv % 2 == 0 else u_sub(det, term)
    return det, nz


def det_bivariate_leibniz(M):
    """Exact determinant of an r x r matrix over Z[t][z] by Leibniz expansion."""
    r = len(M)
    det = [[0]]
    for perm in permutations(range(r)):
        if any(M[i][perm[i]] == [[0]] for i in range(r)):
            continue
        inv = sum(1 for i in range(r) for j in range(i + 1, r) if perm[i] > perm[j])
        term = [[1]]
        for i in range(r):
            term = u_mul(term, M[i][perm[i]])
        det = u_add(det, term) if inv % 2 == 0 else u_sub(det, term)
    return det


def rome_matrix_from_graph(A, rome_vertices, max_len=12):
    """Compute exact first-return path generating matrix F(z, t) on rome_vertices.

    Assumes vertices outside rome_vertices induce a DAG (verified explicitly).
    """
    n = len(A)
    rome_set = set(rome_vertices)
    non_rome = [v for v in range(n) if v not in rome_set]
    # Verify non-rome induced subgraph is acyclic (nilpotent)
    sub = [[A[u][v] for v in non_rome] for u in non_rome]
    m = len(non_rome)
    cur = [[[1] if i == j else [0] for j in range(m)] for i in range(m)]
    for _ in range(m):
        cur = mat_mul(cur, sub)
    assert all(cur[i][j] == [0] for i in range(m) for j in range(m)), "non-rome subgraph has a cycle!"

    r = len(rome_vertices)
    F = [[[0]] for _ in range(r * r)]
    F = [[[[0]] for _ in range(r)] for _ in range(r)]

    # Dynamic programming over paths of length L = 1..max_len avoiding rome_vertices internally
    # dp[v] = polynomial weight of paths from start to v of current length
    for idx_i, s in enumerate(rome_vertices):
        # length 1 steps from s
        dp_non = {v: A[s][v] for v in non_rome}
        for idx_j, t_v in enumerate(rome_vertices):
            if A[s][t_v] != [0]:
                F[idx_i][idx_j] = u_add(F[idx_i][idx_j], [[0], A[s][t_v]])
        for length in range(2, max_len + 1):
            # step from non_rome to rome
            for idx_j, t_v in enumerate(rome_vertices):
                acc = [0]
                for u in non_rome:
                    if dp_non[u] != [0] and A[u][t_v] != [0]:
                        acc = p_add(acc, p_mul(dp_non[u], A[u][t_v]))
                if acc != [0]:
                    mon = [[0]] * length + [acc]
                    F[idx_i][idx_j] = u_add(F[idx_i][idx_j], mon)
            # advance within non_rome
            nxt = {v: [0] for v in non_rome}
            for u in non_rome:
                if dp_non[u] == [0]:
                    continue
                for v in non_rome:
                    if A[u][v] != [0]:
                        nxt[v] = p_add(nxt[v], p_mul(dp_non[u], A[u][v]))
            dp_non = nxt
        assert all(v == [0] for v in dp_non.values()), "paths longer than max_len remain!"
    return F


def elem_sym_polys(polys):
    res = [[1]]
    for p in polys:
        nxt = [[0] for _ in range(len(res) + 1)]
        for k, cur in enumerate(res):
            nxt[k] = p_add(nxt[k], cur)
            nxt[k + 1] = p_add(nxt[k + 1], p_mul(cur, p))
        res = nxt
    return res


# ---------------------------------------------------------------------------
# Survivor #10 objects
# ---------------------------------------------------------------------------

C1 = [3, 1, 1]
C2 = [2, 1, 3]
P10_Z = [[1], p_neg(C1), C2]              # 1 - c1 z + c2 z^2
Q4_Z = u_mul(P10_Z, [[1], [0], [0, 1]])   # P10(z)(1 + t z^2)
Q6_Z = u_mul(P10_Z, [[1], [0], [0], [0], [0, 0, -1]])  # P10(z)(1 - t^2 z^4)

P10_X = [C2, p_neg(C1), [1]]              # x^2 - c1 x + c2
X2_PLUS_T = [[0, 1], [0], [1]]
X4_MINUS_T2 = [[0, 0, -1], [0], [0], [0], [1]]

# Explicit 3x3 rome F(z, t)
F_ROME = [
    [[[0], [1], [0], [0, 2]], [[0], [0, 2]], [[0], [0, 0, 1]]],
    [[[0], [0], [0], [1]], [[0], [2], [0, 1]], [[0]]],
    [[[0], [0], [0, 2], [0, 2], [0, 2]], [[0], [0, 0, 2], [0, 2], [0, 0, 2]], [[0], [0, 1, 1]]],
]

# Explicit strongly connected 7x7 certificate A7* of x^3 P_10(x)(x^2 + t)
A7 = [
    [[1], [0, 2], [0, 0, 1], [0, 2], [0], [0], [0]],
    [[0], [2], [0], [1], [0], [0, 1], [0]],
    [[0], [0, 0, 2], [0, 1, 1], [0, 2], [0, 2], [0, 2], [0, 2]],
    [[0], [0], [0], [0], [1], [0], [0]],
    [[1], [0], [0], [0], [0], [0], [0]],
    [[0], [1], [0], [0], [0], [0], [0]],
    [[0], [0], [0], [1], [0], [0, 1], [0]],
]

# 9x9 unsigned certificate A9 = A7* (+) [[0, 1], [t, 0]] of x^3 P_10(x)(x^4 - t^2)
A9 = [[A7[i][j] if i < 7 and j < 7 else [0] for j in range(9)] for i in range(9)]
A9[7][8] = [1]
A9[8][7] = [0, 1]


def power_sums_p(K):
    p = [[2], list(C1)]
    for k in range(2, K + 1):
        p.append(p_sub(p_mul(C1, p[k - 1]), p_mul(C2, p[k - 2])))
    return p


def traces_q4(p_list):
    res = [None]
    for k in range(1, len(p_list)):
        arr = list(p_list[k])
        if k % 2 == 0:
            e = k // 2
            while len(arr) <= e:
                arr.append(0)
            arr[e] += 2 if (e % 2 == 0) else -2
        res.append(p_trim(arr))
    return res


def traces_q6(p_list):
    res = [None]
    for k in range(1, len(p_list)):
        arr = list(p_list[k])
        if k % 4 == 0:
            e = k // 2
            while len(arr) <= e:
                arr.append(0)
            arr[e] += 4
        res.append(p_trim(arr))
    return res


# ---------------------------------------------------------------------------
# Witness checks
# ---------------------------------------------------------------------------

checks = 0
failures = 0


def check(cond, msg):
    global checks, failures
    checks += 1
    if not cond:
        failures += 1
        print(f"FAIL: {msg}")


def run_all():
    # W1: Exact trace coefficients and top-slope deficit saturation
    p_list = power_sums_p(40)
    pi = traces_q4(p_list)
    N = traces_q6(p_list)

    check(Q4_Z == [[1], [-3, -1, -1], [2, 2, 3], [0, -3, -1, -1], [0, 2, 1, 3]], "W1: Q4_Z expansion")
    check(p_coeff(p_list[2], 1) == 4, "W1: [t]p_2 = 4")
    check(p_coeff(p_list[4], 2) == 0, "W1: [t^2]p_4 = 0")

    # Key coefficients used in Theorems 1 & 2
    check(pi[1] == [3, 1, 1], "W1: pi_1")
    check(pi[2] == [5, 2, 1, 2, 1], "W1: pi_2")
    check(p_coeff(pi[3], 1) == 12 and p_coeff(pi[3], 2) == 0, "W1: [t]pi_3=12, [t^2]pi_3=0")
    check(p_coeff(pi[4], 2) == 2, "W1: [t^2]pi_4 = 2")
    check(p_coeff(pi[5], 2) == 10, "W1: [t^2]pi_5 = 10")
    check(p_coeff(N[2], 1) == 4 and p_coeff(N[3], 1) == 12, "W1: [t]N_2=4, [t]N_3=12")
    check(p_coeff(N[4], 2) == 4 and p_coeff(N[5], 2) == 10, "W1: [t^2]N_4=4, [t^2]N_5=10")

    # Top-slope deficit identities: for all 2 <= k <= 40, deg_t(pi_k) = 2k and [t^{2k-d}]pi_k = comb(k, d) for d = 0,1,2
    for k in range(2, 41):
        check(p_deg(pi[k]) == 2 * k, f"W1: deg_t(pi_{k}) = {2*k}")
        for d in (0, 1, 2):
            check(p_coeff(pi[k], 2 * k - d) == comb(k, d), f"W1: [t^{2*k-d}]pi_{k} = C({k},{d})")
        # Also verify p_k in N[t] for k <= 40
        check(p_is_nonneg(p_list[k]), f"W1: p_{k} in N[t]")

    # W2: Exhaustive classification of all nonzero diagonal multisets summing to 3 + t + t^2
    # Partition (3, 1, 1) into multisets of nonzero vectors (a0, a1, a2) in N^3
    all_diags = []

    def gen_diags(r0, r1, r2, min_v, cur):
        if r0 == 0 and r1 == 0 and r2 == 0:
            all_diags.append(tuple(cur))
            return
        for a0 in range(r0 + 1):
            for a1 in range(r1 + 1):
                for a2 in range(r2 + 1):
                    if (a0, a1, a2) == (0, 0, 0):
                        continue
                    v = (a0, a1, a2)
                    if v < min_v:
                        continue
                    cur.append(v)
                    gen_diags(r0 - a0, r1 - a1, r2 - a2, v, cur)
                    cur.pop()

    gen_diags(3, 1, 1, (0, 0, 0), [])

    def diagonal_admissible(diag):
        # 1. No weight-1 loop at v_T (a1 > 0 => a0 == 0) and no weight-1 loop at v_U (a2 > 0 => a0 == 0)
        for a0, a1, a2 in diag:
            if (a1 > 0 or a2 > 0) and a0 > 0:
                return False
        # 2. e_2(diag) - (c2 + t) in N[t]
        polys = [p_trim([a0, a1, a2]) for a0, a1, a2 in diag]
        e2d = elem_sym_polys(polys)[2] if len(polys) >= 2 else [0]
        return p_is_nonneg(p_sub(e2d, [2, 2, 3]))

    survivors = [d for d in all_diags if diagonal_admissible(d)]
    expected_four = [
        ((0, 1, 1), (1, 0, 0), (2, 0, 0)),                  # Type I
        ((0, 0, 1), (0, 1, 0), (1, 0, 0), (2, 0, 0)),       # Type II
        ((0, 1, 1), (1, 0, 0), (1, 0, 0), (1, 0, 0)),       # Type III
        ((0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 0, 0), (1, 0, 0)),  # Type IV
    ]
    check(sorted(survivors) == sorted(expected_four), "W2: exactly 4 admissible diagonal types for arbitrary n")

    # Verify exact 2-cycle sums for all 4 types
    expected_c2 = {
        expected_four[0]: [0, 1],
        expected_four[1]: [0, 1, 0, 1],
        expected_four[2]: [1, 1],
        expected_four[3]: [1, 1, 0, 1],
    }
    for diag, want_c2 in expected_c2.items():
        e2d = elem_sym_polys([p_trim(list(v)) for v in diag])[2]
        check(p_sub(e2d, [2, 2, 3]) == want_c2, f"W2: 2-cycle sum for {diag}")

    # Verify exact 3-cycle sums for Type I..IV across all valid loop placements
    target_e3 = [0, 3, 1, 1]
    # Type I: s0 in {0, 1, 2}
    e3_I = elem_sym_polys([[2], [1], [0, 1, 1]])[3]
    for s0 in (0, 1, 2):
        # e3(target) - e3(diag) + t * ((3-s0) + t + t^2)
        c3 = p_add(p_sub(target_e3, e3_I), p_mul([0, 1], [3 - s0, 1, 1]))
        check(c3 == [0, 4 - s0, 0, 2], f"W2: Type I 3-cycle sum for s0={s0}")
    # Type II: s0 in {0,1,2}, delta_U in {0,1}, r0 in {0,1,2,3}, rT in {0,1}, rU in {0,1}
    e3_II = elem_sym_polys([[2], [1], [0, 1], [0, 0, 1]])[3]
    for s0 in (0, 1, 2):
        for dU in (0, 1):
            for r0 in (0, 1, 2):
                for rT in (0, 1):
                    for rU in (0, 1):
                        if dU + r0 > 2:
                            continue
                        c3 = p_sub(target_e3, e3_II)
                        c3 = p_add(c3, p_mul([0, 1], [3 - s0, 1, 1 - dU]))
                        c3 = p_add(c3, p_mul([0, 0, 0, 1], [3 - r0, 1 - rT, 1 - rU]))
                        want = p_trim([0, 4 - s0, 0, 2 - dU - r0, 1 - rT, 1 - rU])
                        check(c3 == want, f"W2: Type II 3-cycle sum ({s0},{dU},{r0},{rT},{rU})")

    # W3: Exact 3-vertex rome F(z, t) and 2-step residual decomposition
    I_minus_F = [[u_sub([[1]] if i == j else [[0]], F_ROME[i][j]) for j in range(3)] for i in range(3)]
    det_F = det_bivariate_leibniz(I_minus_F)
    check(det_F == Q4_Z, "W3: det(I - F_ROME) == Q4(z, t)")
    # Verify all entries of F_ROME lie in z * N[t][z]
    for i in range(3):
        for j in range(3):
            entry = F_ROME[i][j]
            check(entry[0] == [0], f"W3: F_ROME[{i}][{j}] has zero constant term in z")
            for p in entry:
                check(p_is_nonneg(p), f"W3: F_ROME[{i}][{j}] nonneg")
    # Verify the two-step algebra of §3
    det_XY = u_sub(u_mul(I_minus_F[0][0], I_minus_F[1][1]), u_mul(F_ROME[0][1], F_ROME[1][0]))
    D0 = u_mul(det_XY, I_minus_F[2][2])
    E0 = u_sub(D0, Q4_Z)
    expected_E0 = [[0], [0], [0], [0, 0, 0, 2], [0, 0, 0, -2], [0, 0, 0, -2], [0, 0, 0, -2, -2]]
    check(E0 == expected_E0, "W3: exact 5-term residual E0 = D0 - Q4")
    rem_after_XZ = u_sub(E0, u_mul(I_minus_F[1][1], u_mul(F_ROME[0][2], F_ROME[2][0])))
    expected_C3 = [[0], [0], [0], [0], [0], [0, 0, 0, 0, 2], [0, 0, 0, 2], [0, 0, 0, 0, 2]]
    check(rem_after_XZ == expected_C3, "W3: E0 - (1-F_YY)F_XZ F_ZX == C3")
    C3_actual = u_mul(u_mul(F_ROME[0][2], F_ROME[2][1]), F_ROME[1][0])
    check(C3_actual == expected_C3, "W3: F_XZ F_ZY F_YX == C3")

    # Verify path-expansion from 7x7 graph A7 onto rome {0, 1, 2} equals F_ROME
    F_from_A7 = rome_matrix_from_graph(A7, [0, 1, 2])
    check(F_from_A7 == F_ROME, "W3: path reduction of A7 onto {0,1,2} equals F_ROME")

    # W4: Three independent verifications of A7* and verification of A9 = A7* (+) C
    # Non-negativity, bounds, sparsity, strong connectivity
    nz_entries = 0
    for i in range(7):
        for j in range(7):
            check(p_is_nonneg(A7[i][j]), f"W4: A7[{i}][{j}] in N[t]")
            check(p_deg(A7[i][j]) <= 2, f"W4: deg_t(A7[{i}][{j}]) <= 2")
            check(max(A7[i][j]) <= 2, f"W4: max coeff(A7[{i}][{j}]) <= 2")
            if A7[i][j] != [0]:
                nz_entries += 1
                if i != j:
                    # every off-diagonal entry is a single monomial
                    check(sum(1 for c in A7[i][j] if c > 0) == 1, f"W4: A7[{i}][{j}] single monomial")
    check(nz_entries == 18, "W4: A7 has 18 nonzero entries")

    # Strong connectivity
    for s in range(7):
        seen = {s}
        stack = [s]
        while stack:
            u = stack.pop()
            for v in range(7):
                if A7[u][v] != [0] and v not in seen:
                    seen.add(v)
                    stack.append(v)
        check(len(seen) == 7, f"W4: all 7 vertices reachable from {s}")

    # Verification 1: Direct Leibniz expansion of det(xI - A7)
    char_A7, nz_perms = charpoly_leibniz(A7)
    target_char_A7 = u_mul(u_mul([[0], [0], [0], [1]], P10_X), X2_PLUS_T)
    check(char_A7 == target_char_A7, "W4: Leibniz det(xI - A7) == x^3 P_10(x)(x^2 + t)")
    check(nz_perms == 14, "W4: Leibniz expansion has exactly 14 nonzero permutations")

    # Verification 2: Faddeev-LeVerrier of det(I - z A7)
    rev_A7 = revchar_faddeev(A7)
    check(rev_A7 == Q4_Z, "W4: Faddeev-LeVerrier det(I - z A7) == Q4(z, t)")

    # Verification 3: Exact traces tr(A7^k) == pi_k for k = 1..40, plus mark reading
    Ak = [[[1] if i == j else [0] for j in range(7)] for i in range(7)]
    for k in range(1, 41):
        Ak = mat_mul(Ak, A7)
        tr = mat_trace(Ak)
        check(tr == pi[k], f"W4: tr(A7^{k}) == pi_{k}")
        if k % 4 == 0:
            # Verify (A7^k)_{1,1} + (A7^k)_{5,5} >= 2 t^{k/2} (the two rotations of C_{2,1}^{k/2})
            c2_diag = p_add(Ak[1][1], Ak[5][5])
            check(p_coeff(c2_diag, k // 2) >= 2, f"W4: C_{{2,1}}^{k//2} covers 2 t^{k//2} at k={k}")

    # Verify all simple cycles of A7 satisfy top-slope deficit bound deg_t(C) <= 2*len(C) - 3
    # Enumerate all simple cycles of length >= 2 in A7
    simple_cycles = []

    def dfs_cycles(start, cur, path, wt):
        for nxt in range(7):
            if A7[cur][nxt] == [0]:
                continue
            if nxt == start and len(path) >= 2:
                simple_cycles.append((tuple(path), p_mul(wt, A7[cur][nxt])))
            elif nxt > start and nxt not in path:
                dfs_cycles(start, nxt, path + [nxt], p_mul(wt, A7[cur][nxt]))

    for s in range(7):
        dfs_cycles(s, s, [s], [1])
    check(len(simple_cycles) > 0, "W4: simple cycles enumerated")
    for cyc, wt in simple_cycles:
        L = len(cyc)
        check(p_deg(wt) <= 2 * L - 3, f"W4: cycle {cyc} satisfies deg_t={p_deg(wt)} <= {2*L-3}")

    # Verify A9 = A7* (+) [[0, 1], [t, 0]] against Q6(z, t) = P_10(z)(1 - t^2 z^4)
    rev_A9 = revchar_faddeev(A9)
    check(rev_A9 == Q6_Z, "W4: Faddeev-LeVerrier det(I - z A9) == P_10(z)(1 - t^2 z^4)")
    A9k = [[[1] if i == j else [0] for j in range(9)] for i in range(9)]
    for k in range(1, 25):
        A9k = mat_mul(A9k, A9)
        check(mat_trace(A9k) == N[k], f"W4: tr(A9^{k}) == N_{k}")

    # W5: Verify the 17-entry variant A7' from p=(2,2,1), q=(0,0,0)
    A7_alt = [[list(x) for x in row] for row in A7]
    A7_alt[2][1] = [0, 1, 2]   # t + 2t^2
    A7_alt[2][5] = [0]         # 0 (edge removed!)
    A7_alt[2][6] = [0, 1]      # t (halved!)
    check(revchar_faddeev(A7_alt) == Q4_Z, "W5: 17-entry variant A7' also satisfies det(I - z A7') == Q4")
    check(charpoly_leibniz(A7_alt)[0] == target_char_A7, "W5: Leibniz check on 17-entry variant A7'")

    # -----------------------------------------------------------------------
    # Named negative controls / mutations (M1-M5)
    # -----------------------------------------------------------------------
    mutations_detected = 0

    # M1: Perturb one entry of A7* (A7[6][5]: t -> 2t)
    A7_m1 = [[list(x) for x in row] for row in A7]
    A7_m1[6][5] = [0, 2]
    if revchar_faddeev(A7_m1) != Q4_Z and charpoly_leibniz(A7_m1)[0] != target_char_A7:
        mutations_detected += 1
        check(True, "M1 detected: perturbed A7[6][5] rejected by both Faddeev and Leibniz")
    else:
        check(False, "M1 NOT detected!")

    # M2: Omit the removable-cycle correction 2(-t)^{k/2} when comparing tr(A7^k) to p_k
    A7_sq = mat_mul(A7, A7)
    if mat_trace(A7_sq) != p_list[2]:
        mutations_detected += 1
        check(True, "M2 detected: omitting x^2+t correction fails at k=2")
    else:
        check(False, "M2 NOT detected!")

    # M3: Drop X-Y coupling in rome (F_XY = 0)
    F_m3 = [[list(x) for x in row] for row in F_ROME]
    F_m3[0][1] = [[0]]
    I_m3 = [[u_sub([[1]] if i == j else [[0]], F_m3[i][j]) for j in range(3)] for i in range(3)]
    if det_bivariate_leibniz(I_m3) != Q4_Z:
        mutations_detected += 1
        check(True, "M3 detected: uncoupled rome (F_XY=0) rejected")
    else:
        check(False, "M3 NOT detected!")

    # M4: Candidate diagonal putting a weight-1 loop on v_T: (2, 1+t, t^2)
    diag_m4 = ((0, 0, 1), (1, 1, 0), (2, 0, 0))
    if not diagonal_admissible(diag_m4):
        mutations_detected += 1
        check(True, "M4 detected: diagonal (2, 1+t, t^2) rejected by no-weight-1-loop-at-v_T")
    else:
        check(False, "M4 NOT detected!")

    # M5: Attempt s_0 = 3 (placing C_{2,1} between X(loop 1) and Y(loop 2)) violates 5*s_0 <= [t^2]pi_5 = 10
    s0_m5 = 3
    if 5 * s0_m5 > p_coeff(pi[5], 2):
        mutations_detected += 1
        check(True, "M5 detected: s_0 = 3 violates 5*s_0 <= [t^2]pi_5 = 10")
    else:
        check(False, "M5 NOT detected!")

    print(f"Checks: {checks}, Failures: {failures}, Mutations detected: {mutations_detected}/5")
    assert failures == 0 and mutations_detected == 5


if __name__ == "__main__":
    run_all()
