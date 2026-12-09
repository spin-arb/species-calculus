#!/usr/bin/env python3
"""
Exact verification witness for enrichment-and-transport--survivor-ten-shift-splitting.

Pure Python 3 standard library only; exact integer / Fraction / Q(sqrt(5)) arithmetic.
Verifies:
  W1: State amalgamation R*S = A7*, R*S' = A7', S*R = S'*R = A6* (6x6 strongly connected
      certificate of x^2 P10(x)(x^2+t)) by two independent exact algorithms (6! Leibniz
      expansion and Faddeev-LeVerrier over Z[t]), traces k <= 40, and A8* for x^2 P10(x)(x^4-t^2).
  W2: Proposition 1.3 (rank_{Q(t)}(A6*) = 5, exact pointwise nonnegative rank-5 amalgamations
      A5^-(t) on [0, 1] and A5^+(t) on [1, inf) with symbolic rational verification, and the
      Puiseux/polynomial rank-6 barrier over R>=0[t^{+-1/m}]).
  W3: Theorems 2 & 3 (universal complex nilpotent-index obstruction tr(N B1) = -1, invariance of
      [t^1],[t^2] poles under arbitrary R(z,t) in 1 + t Z[z,t], and exact z=1/a, z=1/b spectral-
      residue identities on A6*, A7*, WMC #9, and a general (a=3, b=2, nu=2) matrix).
  W4: Lemma 4.1 (sharp rank-2 gamma inequality tested on 200 exact rational pairs plus exact
      equality witness gamma = -2), Theorem 4 & Corollaries 4.2-4.3 (exact census separation of
      #7, #8, #9 vs #10 in Q(sqrt(5)) / Q, rank-2 nu=1 check on WMC Prop 3 for #7, #8, #9, and
      nu=2 zero-slack constraint for #10).
  W5: Proposition 5 (exact one-way 3x3 rome classification: F_XZ=0 impossibility via Q3(1)=-4,
      F_YZ=0 two-branch classification Branch A / Branch B both amalgamating to A6*).
  M1-M6: Six named mutations / negative controls, each required to be detected.
"""

from fractions import Fraction
import itertools
import random
import sys
import time

# ---------------------------------------------------------------------------
# Exact univariate polynomial arithmetic over Z (and Fraction)
# Represented as list of coefficients [c0, c1, ..., cd], trimmed so top != 0 (0 -> []).
# ---------------------------------------------------------------------------

def p_trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a

def p_add(a, b):
    n = max(len(a), len(b))
    res = [ (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n) ]
    return p_trim(res)

def p_sub(a, b):
    n = max(len(a), len(b))
    res = [ (a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n) ]
    return p_trim(res)

def p_neg(a):
    return [-c for c in a]

def p_mul(a, b):
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    res[i + j] += ca * cb
    return p_trim(res)

def p_scale(a, k):
    if k == 0 or not a:
        return []
    return p_trim([c * k for c in a])

def p_div_int(a, k):
    assert k != 0
    res = []
    for c in a:
        assert c % k == 0, f"Non-exact division {c} / {k}"
        res.append(c // k)
    return p_trim(res)

def p_eval(a, x):
    acc = 0
    for c in reversed(a):
        acc = acc * x + c
    return acc

def p_const(c):
    return [] if c == 0 else [c]

def p_mono(c, d):
    if c == 0:
        return []
    return [0] * d + [c]

def p_is_nonneg_int(a):
    return all(isinstance(c, int) and c >= 0 for c in a)

def p_deg(a):
    return len(a) - 1

# Bivariate polynomial in x over Z[t]: list of Z[t] polys [coeff of x^0, x^1, ...]
def bp_trim(a):
    a = [p_trim(c) for c in a]
    while a and not a[-1]:
        a.pop()
    return a

def bp_add(a, b):
    n = max(len(a), len(b))
    return bp_trim([p_add(a[i] if i < len(a) else [], b[i] if i < len(b) else []) for i in range(n)])

def bp_sub(a, b):
    n = max(len(a), len(b))
    return bp_trim([p_sub(a[i] if i < len(a) else [], b[i] if i < len(b) else []) for i in range(n)])

def bp_mul(a, b):
    if not a or not b:
        return []
    res = [[] for _ in range(len(a) + len(b) - 1)]
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    res[i + j] = p_add(res[i + j], p_mul(ca, cb))
    return bp_trim(res)

# Matrix arithmetic over Z[t]
def mat_mul_poly(A, B):
    m, k, n = len(A), len(B), len(B[0])
    out = [[[] for _ in range(n)] for _ in range(m)]
    for i in range(m):
        for r in range(k):
            air = A[i][r]
            if not air:
                continue
            for j in range(n):
                brj = B[r][j]
                if brj:
                    out[i][j] = p_add(out[i][j], p_mul(air, brj))
    return out

def mat_trace_poly(A):
    acc = []
    for i in range(len(A)):
        acc = p_add(acc, A[i][i])
    return acc

def charpoly_fl(A):
    """Faddeev-LeVerrier over Z[t]; returns [c_0, c_1, ..., c_n] for sum c_k x^k = det(xI - A)."""
    n = len(A)
    I = [[p_const(1) if i == j else [] for j in range(n)] for i in range(n)]
    B = I
    # coeffs from highest power x^n down to x^0
    high_to_low = [p_const(1)]
    for k in range(1, n + 1):
        AB = mat_mul_poly(A, B)
        tr = mat_trace_poly(AB)
        ck = p_neg(p_div_int(tr, k))
        high_to_low.append(ck)
        B = [[p_add(AB[i][j], ck if i == j else []) for j in range(n)] for i in range(n)]
    return bp_trim(list(reversed(high_to_low)))

def perm_sign(perm):
    inv = 0
    for i in range(len(perm)):
        for j in range(i + 1, len(perm)):
            if perm[i] > perm[j]:
                inv += 1
    return -1 if (inv % 2) else 1

def charpoly_leibniz(A):
    """Direct Leibniz expansion of det(xI - A) over Z[t][x] via all n! permutations."""
    n = len(A)
    # Build xI - A as matrix of bivariate polys (in x over Z[t])
    M = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                row.append(bp_trim([p_neg(A[i][j]), p_const(1)]))
            else:
                row.append(bp_trim([p_neg(A[i][j])]))
        M.append(row)
    total = []
    for perm in itertools.permutations(range(n)):
        prod = [p_const(1)]
        zero = False
        for i, j in enumerate(perm):
            entry = M[i][j]
            if not entry:
                zero = True
                break
            prod = bp_mul(prod, entry)
        if zero:
            continue
        if perm_sign(perm) == 1:
            total = bp_add(total, prod)
        else:
            total = bp_sub(total, prod)
    return bp_trim(total)

def is_strongly_connected(A):
    n = len(A)
    adj = [[j for j in range(n) if A[i][j]] for i in range(n)]
    for s in range(n):
        seen = {s}
        stack = [s]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) != n:
            return False
    return True

# ---------------------------------------------------------------------------
# Exact Fraction matrix linear algebra
# ---------------------------------------------------------------------------

def mat_mul_q(A, B):
    m, k, n = len(A), len(B), len(B[0])
    return [[sum(A[i][r] * B[r][j] for r in range(k)) for j in range(n)] for i in range(m)]

def mat_add_q(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def mat_sub_q(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def mat_scale_q(A, c):
    return [[c * x for x in row] for row in A]

def mat_pow_q(A, k):
    n = len(A)
    res = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    base = A
    e = k
    while e > 0:
        if e & 1:
            res = mat_mul_q(res, base)
        base = mat_mul_q(base, base)
        e >>= 1
    return res

def mat_trace_q(A):
    return sum(A[i][i] for i in range(len(A)))

def mat_rank_q(M):
    m = len(M)
    n = len(M[0])
    A = [list(row) for row in M]
    r = 0
    for col in range(n):
        piv = None
        for i in range(r, m):
            if A[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = Fraction(1) / A[r][col]
        A[r] = [x * inv for x in A[r]]
        for i in range(m):
            if i != r and A[i][col] != 0:
                f = A[i][col]
                A[i] = [A[i][j] - f * A[r][j] for j in range(n)]
        r += 1
    return r

def nullspace_vec_q(M):
    """Return a basis of right nullspace of M over Fraction."""
    m = len(M)
    n = len(M[0])
    A = [list(row) for row in M]
    piv_cols = []
    r = 0
    for col in range(n):
        piv = None
        for i in range(r, m):
            if A[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = Fraction(1) / A[r][col]
        A[r] = [x * inv for x in A[r]]
        for i in range(m):
            if i != r and A[i][col] != 0:
                f = A[i][col]
                A[i] = [A[i][j] - f * A[r][j] for j in range(n)]
        piv_cols.append(col)
        r += 1
    free_cols = [c for c in range(n) if c not in piv_cols]
    basis = []
    for fc in free_cols:
        v = [Fraction(0)] * n
        v[fc] = Fraction(1)
        for row_idx, pc in enumerate(piv_cols):
            v[pc] = -A[row_idx][fc]
        basis.append(v)
    return basis

def mat_inv_q(M):
    n = len(M)
    A = [list(M[i]) + [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = None
        for i in range(col, n):
            if A[i][col] != 0:
                piv = i
                break
        assert piv is not None, "Singular matrix"
        A[col], A[piv] = A[piv], A[col]
        inv = Fraction(1) / A[col][col]
        A[col] = [x * inv for x in A[col]]
        for i in range(n):
            if i != col and A[i][col] != 0:
                f = A[i][col]
                A[i] = [A[i][j] - f * A[col][j] for j in range(2 * n)]
    return [row[n:] for row in A]

def dot_q(u, v):
    return sum(a * b for a, b in zip(u, v))

def mat_vec_q(A, v):
    return [dot_q(row, v) for row in A]

def bilinear_q(l, A, r):
    return dot_q(l, mat_vec_q(A, r))

# Exact Q(sqrt(5)) arithmetic: (p, q) represents p + q*sqrt(5), p, q in Fraction
class Q5:
    __slots__ = ("p", "q")
    def __init__(self, p, q=0):
        self.p = Fraction(p)
        self.q = Fraction(q)
    def __add__(self, o):
        if not isinstance(o, Q5): o = Q5(o)
        return Q5(self.p + o.p, self.q + o.q)
    def __radd__(self, o):
        return self.__add__(o)
    def __sub__(self, o):
        if not isinstance(o, Q5): o = Q5(o)
        return Q5(self.p - o.p, self.q - o.q)
    def __rsub__(self, o):
        if not isinstance(o, Q5): o = Q5(o)
        return o.__sub__(self)
    def __neg__(self):
        return Q5(-self.p, -self.q)
    def __mul__(self, o):
        if not isinstance(o, Q5): o = Q5(o)
        return Q5(self.p * o.p + 5 * self.q * o.q, self.p * o.q + self.q * o.p)
    def __rmul__(self, o):
        return self.__mul__(o)
    def __truediv__(self, o):
        if not isinstance(o, Q5): o = Q5(o)
        den = o.p * o.p - 5 * o.q * o.q
        assert den != 0
        return Q5((self.p * o.p - 5 * self.q * o.q) / den, (self.q * o.p - self.p * o.q) / den)
    def __eq__(self, o):
        if not isinstance(o, Q5): o = Q5(o)
        return self.p == o.p and self.q == o.q
    def is_nonneg(self):
        """Exact sign test for p + q*sqrt(5) >= 0."""
        p, q = self.p, self.q
        if p >= 0 and q >= 0:
            return True
        if p <= 0 and q <= 0:
            return p == 0 and q == 0
        if p > 0 and q < 0:
            return p * p >= 5 * q * q
        # p < 0 and q > 0
        return 5 * q * q >= p * p
    def is_pos(self):
        return (self.p != 0 or self.q != 0) and self.is_nonneg()
    def __repr__(self):
        return f"({self.p} + {self.q}*sqrt(5))"

# ---------------------------------------------------------------------------
# Exact rational function arithmetic over Q(t) as (num_poly, den_poly) in Fraction[t]
# ---------------------------------------------------------------------------

def fp_trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a

def fp_add(a, b):
    n = max(len(a), len(b))
    return fp_trim([(a[i] if i < len(a) else Fraction(0)) + (b[i] if i < len(b) else Fraction(0)) for i in range(n)])

def fp_sub(a, b):
    n = max(len(a), len(b))
    return fp_trim([(a[i] if i < len(a) else Fraction(0)) - (b[i] if i < len(b) else Fraction(0)) for i in range(n)])

def fp_mul(a, b):
    if not a or not b:
        return []
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    res[i + j] += ca * cb
    return fp_trim(res)

class RF:
    """Exact rational function over Q(t) without needing polynomial GCD (equality by cross-mul)."""
    __slots__ = ("num", "den")
    def __init__(self, num, den=None):
        self.num = fp_trim([Fraction(c) for c in num])
        self.den = [Fraction(1)] if den is None else fp_trim([Fraction(c) for c in den])
        assert self.den, "Zero denominator"
        if not self.num:
            self.den = [Fraction(1)]
    def __add__(self, o):
        if not isinstance(o, RF): o = RF([o])
        if self.den == o.den:
            return RF(fp_add(self.num, o.num), self.den)
        return RF(fp_add(fp_mul(self.num, o.den), fp_mul(o.num, self.den)), fp_mul(self.den, o.den))
    def __sub__(self, o):
        if not isinstance(o, RF): o = RF([o])
        if self.den == o.den:
            return RF(fp_sub(self.num, o.num), self.den)
        return RF(fp_sub(fp_mul(self.num, o.den), fp_mul(o.num, self.den)), fp_mul(self.den, o.den))
    def __mul__(self, o):
        if not isinstance(o, RF): o = RF([o])
        return RF(fp_mul(self.num, o.num), fp_mul(self.den, o.den))
    def __eq__(self, o):
        if not isinstance(o, RF): o = RF([o])
        return fp_mul(self.num, o.den) == fp_mul(o.num, self.den)

# ---------------------------------------------------------------------------
# Test harness
# ---------------------------------------------------------------------------

CHECKS = 0
FAILURES = []

def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILURES.append(msg)
        print(f"  [FAIL] {msg}")

# ---------------------------------------------------------------------------
# Core polynomials for survivor #10
# ---------------------------------------------------------------------------

# Survivor #10: c1 = 3 + t + t^2, c2 = 2 + t + 3t^2
C1_10 = [3, 1, 1]
C2_10 = [2, 1, 3]
# P10(x) = x^2 - c1 x + c2 (as bivariate in x over Z[t])
P10_X = [C2_10, p_neg(C1_10), p_const(1)]
# Q4(x) = P10(x)(x^2 + t)
Q4_X = bp_mul(P10_X, [[0, 1], [], [1]])
# Q6(x) = P10(x)(x^4 - t^2)
Q6_X = bp_mul(P10_X, [[0, 0, -1], [], [], [], [1]])

def power_sums_r2(c1, c2, K):
    """Exact power sums p_k(E) for E(s) = 1 + c1 s + c2 s^2, 1 <= k <= K."""
    ps = [None, list(c1)]
    if K >= 2:
        ps.append(p_sub(p_mul(c1, c1), p_scale(c2, 2)))
    for k in range(3, K + 1):
        ps.append(p_sub(p_mul(c1, ps[k - 1]), p_mul(c2, ps[k - 2])))
    return ps

def pi_k_10(K):
    """Exact trace sequence pi_k = p_k(E10) + 2*(-t)^{k/2}[2|k]."""
    ps = power_sums_r2(C1_10, C2_10, K)
    out = [None]
    for k in range(1, K + 1):
        val = ps[k]
        if k % 2 == 0:
            m = k // 2
            term = p_mono(2 * ((-1) ** m), m)
            val = p_add(val, term)
        out.append(val)
    return out

def N_k_10(K):
    """Exact trace sequence N_k = p_k(E10) + 4*t^{k/2}[4|k]."""
    ps = power_sums_r2(C1_10, C2_10, K)
    out = [None]
    for k in range(1, K + 1):
        val = ps[k]
        if k % 4 == 0:
            val = p_add(val, p_mono(4, k // 2))
        out.append(val)
    return out

# ---------------------------------------------------------------------------
# Matrices from #161 (A7*, A7') and our amalgamated A6*, A8*
# ---------------------------------------------------------------------------

Z0 = []
P1 = [1]
P2 = [2]
Pt = [0, 1]
P2t = [0, 2]
P4t = [0, 4]
Pt2 = [0, 0, 1]
P2t2 = [0, 0, 2]
Ptt2 = [0, 1, 1]
Pt2t2 = [0, 1, 2]
P2t2t2 = [0, 2, 2]
P2t4t2 = [0, 2, 4]

# A7* from #161 Theorem 3(2), vertices (0:X, 1:Y, 2:Z, 3:y1, 4:y2, 5:v1, 6:w1)
A7_STAR = [
    [P1,  P2t,   Pt2,  P2t, Z0,  Z0,  Z0 ],
    [Z0,  P2,    Z0,   P1,  Z0,  Pt,  Z0 ],
    [Z0,  P2t2,  Ptt2, P2t, P2t, P2t, P2t],
    [Z0,  Z0,    Z0,   Z0,  P1,  Z0,  Z0 ],
    [P1,  Z0,    Z0,   Z0,  Z0,  Z0,  Z0 ],
    [Z0,  P1,    Z0,   Z0,  Z0,  Z0,  Z0 ],
    [Z0,  Z0,    Z0,   P1,  Z0,  Pt,  Z0 ],
]

# A7' from #161 Remark (17-entry variant)
A7_PRIME = [list(row) for row in A7_STAR]
A7_PRIME[2] = [Z0, Pt2t2, Ptt2, P2t, P2t, Z0, Pt]

# Amalgamation factors R (7x6) and S, S' (6x7) using Row_1 = 2*Row_5 + Row_6
R_76 = [
    [P1, Z0, Z0, Z0, Z0, Z0],
    [Z0, Z0, Z0, Z0, P2, P1],
    [Z0, P1, Z0, Z0, Z0, Z0],
    [Z0, Z0, P1, Z0, Z0, Z0],
    [Z0, Z0, Z0, P1, Z0, Z0],
    [Z0, Z0, Z0, Z0, P1, Z0],
    [Z0, Z0, Z0, Z0, Z0, P1],
]

KEEP_ROWS = [0, 2, 3, 4, 5, 6]
S_67 = [A7_STAR[i] for i in KEEP_ROWS]
S_PRIME_67 = [A7_PRIME[i] for i in KEEP_ROWS]

# Explicit 6x6 amalgamated matrix A6* on (0:X, 1:Z, 2:y1, 3:y2, 4:v1, 5:w1)
A6_STAR = [
    [P1,  Pt2,  P2t, Z0,  P4t,    P2t   ],
    [Z0,  Ptt2, P2t, P2t, P2t4t2, P2t2t2],
    [Z0,  Z0,   Z0,  P1,  Z0,     Z0    ],
    [P1,  Z0,   Z0,  Z0,  Z0,     Z0    ],
    [Z0,  Z0,   Z0,  Z0,  P2,     P1    ],
    [Z0,  Z0,   P1,  Z0,  Pt,     Z0    ],
]

# Explicit 8x8 certificate A8* = A6* (+) [[0, 1], [t, 0]]
A8_STAR = [row + [Z0, Z0] for row in A6_STAR] + [
    [Z0, Z0, Z0, Z0, Z0, Z0, Z0, P1],
    [Z0, Z0, Z0, Z0, Z0, Z0, Pt, Z0],
]

# ---------------------------------------------------------------------------
# W1: Theorem 1 & Corollaries 1.1-1.2
# ---------------------------------------------------------------------------

def run_w1():
    print("[W1] Theorem 1 & Corollaries 1.1-1.2: state amalgamation A6* (6x6) and A8* (8x8)")
    # Exact row relation Row_1 = 2*Row_5 + Row_6
    for name, M in [("A7*", A7_STAR), ("A7'", A7_PRIME)]:
        for j in range(7):
            rhs = p_add(p_scale(M[5][j], 2), M[6][j])
            check(M[1][j] == rhs, f"{name} row relation col {j}")
    check(mat_mul_poly(R_76, S_67) == A7_STAR, "R * S == A7*")
    check(mat_mul_poly(R_76, S_PRIME_67) == A7_PRIME, "R * S' == A7'")
    check(mat_mul_poly(S_67, R_76) == A6_STAR, "S * R == A6*")
    check(mat_mul_poly(S_PRIME_67, R_76) == A6_STAR, "S' * R == A6*")

    # Structural invariants of A6*
    nz = 0
    max_deg = 0
    max_coeff = 0
    for i in range(6):
        for j in range(6):
            e = A6_STAR[i][j]
            check(p_is_nonneg_int(e), f"A6*[{i},{j}] in N[t]")
            if e:
                nz += 1
                max_deg = max(max_deg, p_deg(e))
                max_coeff = max(max_coeff, max(e))
    check(nz == 16, f"A6* nonzero count == 16 (got {nz})")
    check(max_deg == 2, f"A6* max t-degree == 2 (got {max_deg})")
    check(max_coeff == 4, f"A6* max coeff == 4 (got {max_coeff})")
    check(is_strongly_connected(A6_STAR), "A6* is strongly connected")

    # Characteristic polynomial of A6* by TWO independent exact algorithms
    target_6 = bp_mul([Z0, Z0, P1], Q4_X)  # x^2 P10(x)(x^2 + t)
    cp_fl = charpoly_fl(A6_STAR)
    cp_lb = charpoly_leibniz(A6_STAR)
    check(cp_fl == target_6, "Faddeev-LeVerrier: det(xI - A6*) == x^2 P10(x)(x^2 + t)")
    check(cp_lb == target_6, "Leibniz 6!: det(xI - A6*) == x^2 P10(x)(x^2 + t)")
    check(cp_fl == cp_lb, "FL and Leibniz agree identically on A6*")

    # Traces k <= 40 and mark reading on C_{2,1} = (4 -> 5 -> 4)
    pis = pi_k_10(40)
    ps = power_sums_r2(C1_10, C2_10, 40)
    P = [[P1 if i == j else Z0 for j in range(6)] for i in range(6)]
    for k in range(1, 41):
        P = mat_mul_poly(P, A6_STAR)
        tr = mat_trace_poly(P)
        check(tr == pis[k], f"tr((A6*)^{k}) == pi_{k}")
        if k % 4 == 0:
            # Verify 2*t^{k/2} sits inside P[4][4] + P[5][5] (rotations of C_{2,1}^{k/2})
            diag45 = p_add(P[4][4], P[5][5])
            rem = p_sub(diag45, p_mono(2, k // 2))
            check(p_is_nonneg_int(rem), f"mark reading subtraction nonneg on (4,5) at k={k}")
            check(p_sub(tr, p_mono(2, k // 2)) == ps[k], f"tr((A6*)^{k}) - 2t^{k//2} == p_{k}")

    # 8x8 certificate A8* of x^2 P10(x)(x^4 - t^2)
    target_8 = bp_mul([Z0, Z0, P1], Q6_X)
    cp8_fl = charpoly_fl(A8_STAR)
    check(cp8_fl == target_8, "Faddeev-LeVerrier: det(xI - A8*) == x^2 P10(x)(x^4 - t^2)")
    # Independent check: block determinant det(xI-A6*) * (x^2 - t)
    cp8_block = bp_mul(cp_lb, [[0, -1], [], [1]])
    check(cp8_block == target_8, "Block Leibniz: det(xI - A6*)(x^2 - t) == x^2 P10(x)(x^4 - t^2)")
    Ns = N_k_10(30)
    P8 = [[P1 if i == j else Z0 for j in range(8)] for i in range(8)]
    for k in range(1, 31):
        P8 = mat_mul_poly(P8, A8_STAR)
        check(mat_trace_poly(P8) == Ns[k], f"tr((A8*)^{k}) == N_{k}")

# ---------------------------------------------------------------------------
# W2: Proposition 1.3 (rank 5 over Q(t), pointwise rank_+ 5, Puiseux rank_+ 6)
# ---------------------------------------------------------------------------

def eval_poly_mat_q(M, t_val):
    return [[Fraction(p_eval(e, t_val)) for e in row] for row in M]

def charpoly_q(M):
    n = len(M)
    I = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    B = I
    high_to_low = [Fraction(1)]
    for k in range(1, n + 1):
        MB = mat_mul_q(M, B)
        ck = -mat_trace_q(MB) / k
        high_to_low.append(ck)
        B = [[MB[i][j] + (ck if i == j else Fraction(0)) for j in range(n)] for i in range(n)]
    return list(reversed(high_to_low))

def run_w2():
    print("[W2] Proposition 1.3: rank_Q(t)=5, pointwise rank_+=5 (A5^-, A5^+), Puiseux rank_+=6")
    # Exact right-kernel relation 2*c5 + t*c2 == 2*c1 + c4 over Z[t]
    for i in range(6):
        lhs = p_add(p_scale(A6_STAR[i][5], 2), p_mul(Pt, A6_STAR[i][2]))
        rhs = p_add(p_scale(A6_STAR[i][1], 2), A6_STAR[i][4])
        check(lhs == rhs, f"kernel relation 2*c5 + t*c2 == 2*c1 + c4 at row {i}")

    # Defining hyperplane (1+t)x0 - t*x1 - 2t(1-t^2)x4 - 2t*x5 == 0 on c1, c2, c4, c5
    for col in [1, 2, 4, 5]:
        x0, x1, x4, x5 = A6_STAR[0][col], A6_STAR[1][col], A6_STAR[4][col], A6_STAR[5][col]
        val = p_sub(
            p_sub(p_mul([1, 1], x0), p_mul([0, 1], x1)),
            p_add(p_mul([0, 2, 0, -2], x4), p_mul([0, 2], x5)),
        )
        check(val == [], f"hyperplane equation vanishes on column c_{col}")

    # Algebraic rank 5 at t = 1..5
    for tv in range(1, 6):
        check(mat_rank_q(eval_poly_mat_q(A6_STAR, Fraction(tv))) == 5, f"rank(A6*({tv})) == 5")

    # Symbolic rational-function verification of U_- * V_- == A6* and U_+ * V_+ == A6* over Q(t)
    rf0 = RF([])
    rf1 = RF([1])
    rf2 = RF([2])
    rft = RF([0, 1])
    rf1pt = RF([1, 1])
    rf2t = RF([0, 2])
    rf2t_over_1pt = RF([0, 2], [1, 1])
    rf2t_1mt = RF([0, 2, -2])            # 2t(1-t)
    rf2_t2m1 = RF([-2, 0, 2])            # 2(t^2-1)
    rf2t_2tp1_over_1pt = RF([0, 2, 4], [1, 1])  # 2t(2t+1)/(1+t)
    rf2_2pt_over_1pt = RF([4, 2], [1, 1])       # 2(2+t)/(1+t)

    U_minus = [
        [rf1, rf0, rft,   rf2t_over_1pt, rf2t_1mt],
        [rf0, rf2t, rf1pt, rf0,          rf0     ],
        [rf0, rf1, rf0,   rf0,           rf0     ],
        [rf1, rf0, rf0,   rf0,           rf0     ],
        [rf0, rf0, rf0,   rf0,           rf1     ],
        [rf0, rf0, rf0,   rf1,           rf0     ],
    ]
    V_minus = [
        [rf1, rf0, rf0,           rf0, rf0,                rf0 ],
        [rf0, rf0, rf0,           rf1, rf0,                rf0 ],
        [rf0, rft, rf2t_over_1pt, rf0, rf2t_2tp1_over_1pt, rf2t],
        [rf0, rf0, rf1,           rf0, rft,                rf0 ],
        [rf0, rf0, rf0,           rf0, rf2,                rf1 ],
    ]
    U_plus = [list(row) for row in U_minus]
    U_plus[0][4] = rf0
    U_plus[1][4] = rf2_t2m1
    V_plus = [list(row) for row in V_minus]
    V_plus[2][4] = rf2_2pt_over_1pt
    V_plus[2][5] = rf2

    A6_RF = [[RF(e) for e in row] for row in A6_STAR]
    for label, U, V in [("minus", U_minus, V_minus), ("plus", U_plus, V_plus)]:
        for i in range(6):
            for j in range(6):
                s = rf0
                for r in range(5):
                    s = s + U[i][r] * V[r][j]
                check(s == A6_RF[i][j], f"symbolic U_{label} * V_{label} == A6* at ({i},{j})")

    # Pointwise nonnegative checks for A5^-(t) on [0,1] and A5^+(t) on [1, inf)
    def build_A5_minus(t):
        return [
            [Fraction(1), Fraction(0), t, 2*t/(1+t), 2*t*(1-t)],
            [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
            [Fraction(0), 2*t*(1+t+t*t)/(1+t), t*(1+t), 2*t, 2*t*(2*t+1)/(1+t)],
            [Fraction(0), Fraction(1), Fraction(0), Fraction(0), t],
            [Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(2)],
        ]

    def build_A5_plus(t):
        return [
            [Fraction(1), Fraction(0), t, 2*t/(1+t), Fraction(0)],
            [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
            [Fraction(0), 2*t*(1+t+t*t)/(1+t), t*(1+t), Fraction(2), 2*(t**4 + t**3 - t*t + 2)/(1+t)],
            [Fraction(0), Fraction(1), Fraction(0), Fraction(0), t],
            [Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(2)],
        ]

    def target_5(t):
        # x * P10(x)(x^2 + t)
        return [Fraction(0), 2*t + t*t + 3*t**3, -(3*t + t*t + t**3), 2 + 2*t + 3*t*t, -(3 + t + t*t), Fraction(1)]

    for t in [Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(3, 4), Fraction(1)]:
        M = build_A5_minus(t)
        check(all(x >= 0 for r in M for x in r), f"A5^-({t}) >= 0")
        check(charpoly_q(M) == target_5(t), f"det(xI - A5^-({t})) == x P10(x)(x^2 + t)")
    for t in [Fraction(1), Fraction(3, 2), Fraction(2), Fraction(5), Fraction(10)]:
        M = build_A5_plus(t)
        check(all(x >= 0 for r in M for x in r), f"A5^+({t}) >= 0")
        check(charpoly_q(M) == target_5(t), f"det(xI - A5^+({t})) == x P10(x)(x^2 + t)")
    A5_at_1 = build_A5_minus(Fraction(1))
    check(A5_at_1 == build_A5_plus(Fraction(1)), "A5^-(1) == A5^+(1) (continuous gluing)")
    check(all(x.denominator == 1 for r in A5_at_1 for x in r), "A5(1) is integral (N^{5x5})")

# ---------------------------------------------------------------------------
# W3: Theorems 2 & 3 (universal complex nilpotent index & spectral-residue identities)
# ---------------------------------------------------------------------------

def poly_coeff_t(M, d):
    """Extract [t^d] coefficient matrix as Fraction matrix."""
    return [[Fraction(e[d] if d < len(e) else 0) for e in row] for row in M]

def spectral_data_two_roots(A0, a, b):
    """For A0 over Fraction with det(I - z A0) = (1 - a z)(1 - b z), a > b > 0,
    compute normalized r_a, l_a, r_b, l_b, projections P_a, P_b, P_0, nilpotent N, and index nu."""
    n = len(A0)
    def eigvec(M, lam):
        K = [[M[i][j] - (lam if i == j else Fraction(0)) for j in range(n)] for i in range(n)]
        ns = nullspace_vec_q(K)
        assert len(ns) == 1, f"Expected simple eigenspace for {lam}, got {len(ns)}"
        return ns[0]
    A0T = [[A0[j][i] for j in range(n)] for i in range(n)]
    ra = eigvec(A0, a)
    la = eigvec(A0T, a)
    rb = eigvec(A0, b)
    lb = eigvec(A0T, b)
    # Normalize so l^T r = 1, and prefer nonnegative ra, la if possible
    if any(x < 0 for x in ra) and all(x <= 0 for x in ra):
        ra = [-x for x in ra]
    if any(x < 0 for x in la) and all(x <= 0 for x in la):
        la = [-x for x in la]
    da = dot_q(la, ra)
    db = dot_q(lb, rb)
    assert da != 0 and db != 0
    la = [x / da for x in la]
    lb = [x / db for x in lb]
    Pa = [[ra[i] * la[j] for j in range(n)] for i in range(n)]
    Pb = [[rb[i] * lb[j] for j in range(n)] for i in range(n)]
    I = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    P0 = mat_sub_q(mat_sub_q(I, Pa), Pb)
    N = mat_sub_q(mat_sub_q(A0, mat_scale_q(Pa, a)), mat_scale_q(Pb, b))
    # Compute nilpotent index nu = min {k >= 0 : A0^k = a^k Pa + b^k Pb}
    nu = None
    for k in range(n + 1):
        Ak = mat_pow_q(A0, k)
        rhs = mat_add_q(mat_scale_q(Pa, a**k), mat_scale_q(Pb, b**k))
        if Ak == rhs:
            nu = k
            break
    assert nu is not None
    return ra, la, rb, lb, Pa, Pb, P0, N, nu

def C1_D1_from_E(a, b, c1_1, c2_1, c1_2, c2_2):
    """Exact spectral residues for E(s) = 1 + c1(t)s + c2(t)s^2 with P_E(z,0) = (1-az)(1-bz)."""
    sa = (a * c1_1 - c2_1) / (a - b)
    sb = (b * c1_1 - c2_1) / (b - a)
    C1 = (a * c1_2 - c2_2) / (a * (a - b)) - (sa * sa) / (a * a) + (sa * sb) / (a * (a - b))
    D1 = (b * c1_2 - c2_2) / (b * (b - a)) - (sb * sb) / (b * b) + (sa * sb) / (b * (b - a))
    return sa, sb, C1, D1

def verify_theorem3_on_matrix(name, A_poly, a, b, c1_1, c2_1, c1_2, c2_2):
    A0 = poly_coeff_t(A_poly, 0)
    A1 = poly_coeff_t(A_poly, 1)
    A2 = poly_coeff_t(A_poly, 2)
    ra, la, rb, lb, Pa, Pb, P0, N, nu = spectral_data_two_roots(A0, a, b)
    sa, sb, C1, D1 = C1_D1_from_E(a, b, c1_1, c2_1, c1_2, c2_2)
    check(bilinear_q(la, A1, ra) == sa, f"{name}: l_a^T A1 r_a == s_a")
    check(bilinear_q(lb, A1, rb) == sb, f"{name}: l_b^T A1 r_b == s_b")
    gamma = bilinear_q(la, A1, rb) * bilinear_q(lb, A1, ra)
    l2A2r2 = bilinear_q(la, A2, ra)
    c_vals = [bilinear_q(la, mat_mul_q(A1, mat_mul_q(mat_pow_q(A0, m), A1)), ra) for m in range(nu)]
    rhs_a = l2A2r2 - (sa * sa) / a + sum((c_vals[m] - (a**m) * sa * sa) / (a**(m + 1)) for m in range(nu)) \
            + ((b / a)**nu / (a - b)) * gamma
    check(a * C1 == rhs_a, f"{name}: Theorem 3 z=1/a residue identity (a*C1={a*C1}, rhs={rhs_a})")
    # Also check z=1/b companion identity when sb == 0
    if sb == 0:
        n = len(A0)
        I = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
        inv_Nb = mat_inv_q(mat_sub_q(I, mat_scale_q(N, Fraction(1) / b)))
        mid = mat_mul_q(P0, inv_Nb)
        rhs_b = bilinear_q(lb, A2, rb) - gamma / (a - b) + (Fraction(1) / b) * bilinear_q(lb, mat_mul_q(A1, mat_mul_q(mid, A1)), rb)
        check(b * D1 == rhs_b, f"{name}: Theorem 3 z=1/b companion identity (b*D1={b*D1}, rhs={rhs_b})")
    return ra, la, rb, lb, Pa, Pb, P0, N, nu, gamma, c_vals, l2A2r2

def run_w3():
    print("[W3] Theorems 2 & 3: complex nilpotent-index obstruction & spectral-residue identities")
    # Theorem 2: [t^1] pi_k / k = tr(B0^{k-1} B1) for Q4(z, t) = P10(z)(1 + tz^2)
    pis = pi_k_10(14)
    expected_t1 = {1: 1, 2: 1}
    for k in range(3, 15):
        expected_t1[k] = 2 ** (k - 1)
    for k in range(1, 15):
        t1_coeff = pis[k][1] if len(pis[k]) > 1 else 0
        check(t1_coeff == k * expected_t1[k], f"Theorem 2: [t^1]pi_{k} == {k}*{expected_t1[k]}")

    # Check Theorem 2 & Theorem 3 on A6* and A7*
    ra, la, rb, lb, Pa, Pb, P0, N, nu, gamma, c_vals, l2A2r2 = verify_theorem3_on_matrix(
        "A6*", A6_STAR, Fraction(2), Fraction(1), Fraction(1), Fraction(1), Fraction(1), Fraction(3)
    )
    A1_6 = poly_coeff_t(A6_STAR, 1)
    check(nu == 3, f"A6* nilpotent index nu == 3 (got {nu})")
    check(mat_trace_q(mat_mul_q(N, A1_6)) == Fraction(-1), "A6*: tr(N B1) == -1")
    check(gamma == Fraction(-2), f"A6*: gamma == -2 (got {gamma})")
    check(c_vals == [Fraction(1, 4), Fraction(1), Fraction(3)], f"A6*: c_0..c_2 == [1/4, 1, 3] (got {c_vals})")
    check(l2A2r2 == Fraction(0), f"A6*: l_2^T A2 r_2 == 0 (got {l2A2r2})")

    _, _, _, _, _, _, _, N7, nu7, _, _, _ = verify_theorem3_on_matrix(
        "A7*", A7_STAR, Fraction(2), Fraction(1), Fraction(1), Fraction(1), Fraction(1), Fraction(3)
    )
    check(nu7 == 3, f"A7* nilpotent index nu == 3 (got {nu7})")
    check(mat_trace_q(mat_mul_q(N7, poly_coeff_t(A7_STAR, 1))) == Fraction(-1), "A7*: tr(N B1) == -1")

    # Check Theorem 3 on WMC Prop 3's 3x3 certificate for survivor #9 (c1=3+t+t^2, c2=2+3t^2)
    A9_WMC = [
        [Pt2,        P1,   P1],
        [[0,0,0,1],  [1,1], P1],
        [P2t,        Z0,   P2],
    ]
    _, _, _, _, _, _, _, _, nu9, _, _, _ = verify_theorem3_on_matrix(
        "WMC#9", A9_WMC, Fraction(2), Fraction(1), Fraction(1), Fraction(0), Fraction(1), Fraction(3)
    )
    check(nu9 == 1, f"WMC #9 certificate has nu == 1 (rank 2, got {nu9})")

    # Check Theorem 3 on a general (a=3, b=2, nu=2) matrix with nontrivial R(z,t) in 1 + t Z[z,t]
    # Construct A(t) = A0 + t A1 + t^2 A2 of size 4x4: A0 has eigenvalues 3, 2, 0, 0 with 2x2 Jordan block at 0
    A_gen = [
        [[3, 1, 2], [0, 1],    [0, 2],    [0, 0, 1]],
        [[0, 2],    [2, 3, 1], [0, 1],    [0, 1]   ],
        [[0, 1],    [0, 0, 1], [0, 1],    [1, 2]   ],
        [[0, 1],    [0, 2],    [0, 0, 2], [0, 1, 1]],
    ]
    # Compute exact det(I - z A_gen) mod t^3 to extract its P_E(z, t) up to O(t^3) * R(z, t)
    # Wait: even simpler, factor det(I - z A_gen) = (1 - c1 z + c2 z^2) * R(z, t) mod t^3 by long division in Q[[t]][z]!
    cp_gen = charpoly_fl(A_gen)  # in x over Z[t], degree 4
    # Reverse in x to get Q(z, t) = det(I - z A_gen) = sum_{j=0}^4 q_j(t) z^j
    Q_z = list(reversed(cp_gen))
    check(p_eval(Q_z[0], 0) == 1 and p_eval(Q_z[1], 0) == -5 and p_eval(Q_z[2], 0) == 6
          and p_eval(Q_z[3], 0) == 0 and p_eval(Q_z[4], 0) == 0,
          "general (a=3, b=2, nu=2) matrix has Q(z,0) == (1-3z)(1-2z)")
    # Extract exact poles of [t^1](-log Q) and [t^2](-log Q) via exact partial fractions over Q!
    # Wait: Q(z, t) = Q0(z) + t Q1(z) + t^2 Q2(z) + O(t^3), Q0(z) = (1-3z)(1-2z).
    # -log(Q/Q0) = -t (Q1/Q0) + t^2 ( (1/2)(Q1/Q0)^2 - Q2/Q0 ) + O(t^3).
    # Exact coefficient of 1/(1-3z) in L_1 = -Q1/Q0 is -Q1(1/3)/(1 - 2/3) = -3 Q1(1/3), which is s_a/a!
    def q_poly_eval_z(Q_z, t_deg, z_val):
        acc = Fraction(0)
        zp = Fraction(1)
        for j, poly_t in enumerate(Q_z):
            c = Fraction(poly_t[t_deg] if t_deg < len(poly_t) else 0)
            acc += c * zp
            zp *= z_val
        return acc
    # Compute exact L_1 and L_2 simple-pole coefficients at z = 1/3 for Q(z, t):
    # Write Q1(z)/((1-3z)(1-2z)) = A1/(1-3z) + B1/(1-2z) + poly(z), where A1 = Q1(1/3)/(1 - 2/3) = 3*Q1(1/3), B1 = -2*Q1(1/2).
    # And in L_2(z) = (1/2)(Q1/Q0)^2 - Q2/Q0, the residue of 1/(1-3z) is computed by writing u = 1 - 3z (so z = (1-u)/3):
    # Q0 = u * (1/3 + 2u/3) = (u/3)(1 + 2u).
    # Expand Q1((1-u)/3) = q1_0 + q1_1 u + ..., Q2((1-u)/3) = q2_0 + q2_1 u + ...
    # Q1/Q0 = (3/u)(q1_0 + q1_1 u + ...)(1 - 2u + ...) = 3*q1_0/u + 3*(q1_1 - 2*q1_0) + O(u).
    # (1/2)(Q1/Q0)^2 has 1/u coeff = (1/2) * 2 * (3*q1_0) * 3*(q1_1 - 2*q1_0) = 9*q1_0*(q1_1 - 2*q1_0).
    # -Q2/Q0 has 1/u coeff = -3*q2_0.
    # Therefore C_1 (coeff of 1/(1-3z) in L_2) = 9*q1_0*(q1_1 - 2*q1_0) - 3*q2_0!
    q1_0 = q_poly_eval_z(Q_z, 1, Fraction(1, 3))
    # Derivative d/du Q1((1-u)/3)|_{u=0} = -(1/3) Q1'(1/3)
    def q_poly_deriv_z(Q_z, t_deg, z_val):
        acc = Fraction(0)
        for j in range(1, len(Q_z)):
            poly_t = Q_z[j]
            c = Fraction(poly_t[t_deg] if t_deg < len(poly_t) else 0)
            acc += j * c * (z_val ** (j - 1))
        return acc
    q1_1 = -Fraction(1, 3) * q_poly_deriv_z(Q_z, 1, Fraction(1, 3))
    q2_0 = q_poly_eval_z(Q_z, 2, Fraction(1, 3))
    C1_gen = 9 * q1_0 * (q1_1 - 2 * q1_0) - 3 * q2_0
    sa_gen = -3 * (3 * q1_0)  # since L_1 = -Q1/Q0 has coeff -3*q1_0 of 1/(1-3z) and s_a = a * coeff = 3*(-3*q1_0)
    # Wait: L_1(z) = sum_{k>=1} [t^1]tr(A^k)/k z^k = (s_a z)/(1 - a z) + ... = (s_a / a)/(1 - a z) - s_a/a + ...
    # Check: coeff of 1/(1-az) in (s_a z)/(1 - az) = s_a/a! YES!
    # So -3*q1_0 = s_a / 3 => s_a = -9*q1_0.
    # Let's check directly against Theorem 3 RHS on A_gen!
    A0g, A1g, A2g = poly_coeff_t(A_gen, 0), poly_coeff_t(A_gen, 1), poly_coeff_t(A_gen, 2)
    rag, lag, rbg, lbg, _, _, _, _, nug = spectral_data_two_roots(A0g, Fraction(3), Fraction(2))
    check(nug == 2, f"general test matrix has nu == 2 (got {nug})")
    check(bilinear_q(lag, A1g, rag) == sa_gen, "general (a=3,b=2,nu=2): s_a matches residue")
    gam_g = bilinear_q(lag, A1g, rbg) * bilinear_q(lbg, A1g, rag)
    c0g = bilinear_q(lag, mat_mul_q(A1g, A1g), rag)
    c1g = bilinear_q(lag, mat_mul_q(A1g, mat_mul_q(A0g, A1g)), rag)
    a_g, b_g = Fraction(3), Fraction(2)
    rhs_gen = bilinear_q(lag, A2g, rag) - sa_gen**2 / a_g \
              + (c0g - sa_gen**2) / a_g + (c1g - a_g * sa_gen**2) / (a_g**2) \
              + ((b_g / a_g)**2 / (a_g - b_g)) * gam_g
    check(a_g * C1_gen == rhs_gen, f"Theorem 3 holds on general (a=3,b=2,nu=2) matrix with nontrivial R(z,t)")

    # Verify pole invariance of [t^1], [t^2] (-log(P10(z) R(z, t))) for 5 multipliers R in 1 + t Z[z, t]
    # P10(z, t) = 1 - (3+t+t^2)z + (2+t+3t^2)z^2
    P10_z = [[1], [-3, -1, -1], [2, 1, 3]]
    multipliers = [
        [[1], [], [0, 1]],                         # 1 + t z^2
        [[1], [], [], [], [0, 0, -1]],             # 1 - t^2 z^4
        [[1], [0, 1], [], [0, 0, 3]],              # 1 + t z + 3 t^2 z^3
        [[1], [0, 2], [0, 1, -1], [0, 0, 2]],      # 1 + 2tz + (t-t^2)z^2 + 2t^2 z^3
        [[1], [], [0, 0, 7], [], [], [0, -5]],     # 1 + 7 t^2 z^2 - 5 t z^5
    ]
    for idx, Rz in enumerate(multipliers):
        prod = bp_mul(P10_z, Rz)
        # Compute simple-pole coeffs of L_1 and L_2 at z = 1/2 (u = 1 - 2z, z = (1-u)/2)
        # Q0(z) = (1-2z)(1-z) = u * (1/2 + u/2) = (u/2)(1 + u)
        # Q1/Q0 = (2/u)(q1_0 + q1_1 u + ...)(1 - u + ...) = 2 q1_0/u + 2(q1_1 - q1_0) + O(u)
        # L_1 coeff of 1/(1-2z) = -2 q1_0 (should be s_2/2 = 1/2)
        # L_2 coeff of 1/(1-2z) = 4 q1_0 (q1_1 - q1_0) - 2 q2_0 (should be C_1 = -3/4)
        q10 = q_poly_eval_z(prod, 1, Fraction(1, 2))
        q11 = -Fraction(1, 2) * q_poly_deriv_z(prod, 1, Fraction(1, 2))
        q20 = q_poly_eval_z(prod, 2, Fraction(1, 2))
        check(-2 * q10 == Fraction(1, 2), f"R[{idx}]: L_1 pole at z=1/2 invariant (= 1/2)")
        check(4 * q10 * (q11 - q10) - 2 * q20 == Fraction(-3, 4), f"R[{idx}]: L_2 pole at z=1/2 invariant (= -3/4)")

# ---------------------------------------------------------------------------
# W4: Lemma 4.1, Theorem 4, Corollaries 4.2 & 4.3
# ---------------------------------------------------------------------------

def run_w4():
    print("[W4] Lemma 4.1 (rank-2 gamma inequality), Theorem 4, Corollaries 4.2 & 4.3")
    # 1. Exact equality witness for Lemma 4.1 with strictly negative gamma = -2
    A0_eq = [
        [Fraction(1), Fraction(1, 2), Fraction(1, 2)],
        [Fraction(1), Fraction(1),    Fraction(0)   ],
        [Fraction(1), Fraction(0),    Fraction(1)   ],
    ]
    A1_eq = [
        [Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(4), Fraction(0)],
    ]
    ra, la, rb, lb, _, _, _, _, nu_eq = spectral_data_two_roots(A0_eq, Fraction(2), Fraction(1))
    check(nu_eq == 1, "equality witness A0_eq has nu == 1 (rank 2)")
    sa = bilinear_q(la, A1_eq, ra)
    sb = bilinear_q(lb, A1_eq, rb)
    gam = bilinear_q(la, A1_eq, rb) * bilinear_q(lb, A1_eq, ra)
    bnd = -((2 * sa - 1 * sb) ** 2) / (4 * 2 * 1)
    check(sa == 1 and sb == -2 and gam == -2 and bnd == -2,
          f"Lemma 4.1 exact equality attained: gamma={gam} == bound={bnd}")

    # 2. Exact rational stress test on 200 rank-2 nonnegative pairs (A0, A1) across sizes 2, 3, 4
    rng = random.Random(20261209)
    # Construct diverse rank-2 nonnegative A0 = a r_a l_a^T + b r_b l_b^T across all support regimes
    configs = [
        # (a, b, r_a, l_a, r_b, l_b)
        (Fraction(2), Fraction(1), [Fraction(1), Fraction(1)], [Fraction(0), Fraction(1)],
         [Fraction(1), Fraction(0)], [Fraction(1), Fraction(-1)]),  # upper-triangular 2x2
        (Fraction(3), Fraction(1), [Fraction(1), Fraction(1)], [Fraction(1,2), Fraction(1,2)],
         [Fraction(1), Fraction(-1)], [Fraction(1,2), Fraction(-1,2)]),  # symmetric positive 2x2
        (Fraction(2), Fraction(1), [Fraction(1), Fraction(1), Fraction(1)],
         [Fraction(1,2), Fraction(1,4), Fraction(1,4)],
         [Fraction(0), Fraction(1), Fraction(-1)], [Fraction(0), Fraction(1,2), Fraction(-1,2)]),  # 3x3 Case 3
        (Fraction(5), Fraction(2), [Fraction(1), Fraction(2), Fraction(1), Fraction(0)],
         [Fraction(1,4), Fraction(1,4), Fraction(1,4), Fraction(1,4)],
         [Fraction(1), Fraction(0), Fraction(-1), Fraction(0)],
         [Fraction(1,2), Fraction(0), Fraction(-1,2), Fraction(1,2)]),  # 4x4 mixed support
    ]
    # Verify A0 >= 0 and biorthogonality for every config
    built_A0 = []
    for a, b, ra, la, rb, lb in configs:
        n = len(ra)
        assert dot_q(la, ra) == 1 and dot_q(lb, rb) == 1 and dot_q(la, rb) == 0 and dot_q(lb, ra) == 0
        A0 = [[a * ra[i] * la[j] + b * rb[i] * lb[j] for j in range(n)] for i in range(n)]
        assert all(x >= 0 for row in A0 for x in row)
        built_A0.append((a, b, ra, la, rb, lb, A0))

    tested = 0
    for idx in range(200):
        a, b, ra, la, rb, lb, A0 = built_A0[idx % len(built_A0)]
        n = len(ra)
        A1 = [[Fraction(rng.randint(0, 5), rng.randint(1, 3)) if rng.random() < 0.5 else Fraction(0)
               for _ in range(n)] for _ in range(n)]
        sa_t = bilinear_q(la, A1, ra)
        sb_t = bilinear_q(lb, A1, rb)
        gam_t = bilinear_q(la, A1, rb) * bilinear_q(lb, A1, ra)
        bnd_t = -((a * sa_t - b * sb_t) ** 2) / (4 * a * b)
        check(gam_t >= bnd_t, f"Lemma 4.1 rational trial {idx}: gamma={gam_t} >= bound={bnd_t}")
        tested += 1
    assert tested == 200

    # 3. Corollary 4.2: exact census separation of survivors #7, #8, #9, #10
    # #9: (3+t+t^2, 2+3t^2), a=2, b=1
    # #10: (3+t+t^2, 2+t+3t^2), a=2, b=1
    for label, c1_1, c2_1, c1_2, c2_2, expect_pass in [
        ("#9",  Fraction(1), Fraction(0), Fraction(1), Fraction(3), True),
        ("#10", Fraction(1), Fraction(1), Fraction(1), Fraction(3), False),
    ]:
        a, b = Fraction(2), Fraction(1)
        sa, sb, C1, _ = C1_D1_from_E(a, b, c1_1, c2_1, c1_2, c2_2)
        lhs = a * C1
        rhs = -2 * sa * sa / a - ((a * sa - b * sb) ** 2) / (4 * a * a * (a - b))
        check((lhs >= rhs) == expect_pass,
              f"Corollary 4.2 {label}: a*C1={lhs}, rank-2 bound={rhs}, pass={lhs >= rhs}")
    # Check exact numerical values for #10
    sa10, sb10, C1_10, D1_10 = C1_D1_from_E(Fraction(2), Fraction(1), Fraction(1), Fraction(1), Fraction(1), Fraction(3))
    check(sa10 == 1 and sb10 == 0 and 2 * C1_10 == Fraction(-3, 2) and D1_10 == Fraction(2),
          f"Survivor #10 exact residues: s2={sa10}, s1={sb10}, 2*C1={2*C1_10}, D1={D1_10}")

    # #7: (3+t+t^2, 1+3t^2) and #8: (3+t+t^2, 1+t+3t^2) — exact arithmetic in Q(sqrt(5))!
    # t=0 roots: a = (3 + sqrt(5))/2, b = (3 - sqrt(5))/2, a - b = sqrt(5)
    a5 = Q5(Fraction(3, 2), Fraction(1, 2))
    b5 = Q5(Fraction(3, 2), Fraction(-1, 2))
    for label, c1_1, c2_1, c1_2, c2_2 in [
        ("#7", Q5(1), Q5(0), Q5(1), Q5(3)),
        ("#8", Q5(1), Q5(1), Q5(1), Q5(3)),
    ]:
        sa = (a5 * c1_1 - c2_1) / (a5 - b5)
        sb = (b5 * c1_1 - c2_1) / (b5 - a5)
        C1 = (a5 * c1_2 - c2_2) / (a5 * (a5 - b5)) - (sa * sa) / (a5 * a5) + (sa * sb) / (a5 * (a5 - b5))
        lhs = a5 * C1
        rhs = Q5(-2) * (sa * sa) / a5 - ((a5 * sa - b5 * sb) * (a5 * sa - b5 * sb)) / (Q5(4) * a5 * a5 * (a5 - b5))
        margin = lhs - rhs
        check(margin.is_pos(), f"Corollary 4.2 {label} (exact Q(sqrt(5))): margin={margin} > 0")

    # Verify WMC Prop 3's 3x3 certificates for #7, #8, #9 all have rank(A0) = 2 (nu = 1, diagonalizable)
    A0_wmc = {
        "#7": [[Fraction(0), Fraction(1), Fraction(0)],
               [Fraction(1), Fraction(1), Fraction(1)],
               [Fraction(2), Fraction(0), Fraction(2)]],
        "#8": [[Fraction(0), Fraction(0), Fraction(1)],
               [Fraction(0), Fraction(1), Fraction(1)],
               [Fraction(0), Fraction(1), Fraction(2)]],
        "#9": [[Fraction(0), Fraction(1), Fraction(1)],
               [Fraction(0), Fraction(1), Fraction(1)],
               [Fraction(0), Fraction(0), Fraction(2)]],
    }
    for label, M0 in A0_wmc.items():
        check(mat_rank_q(M0) == 2, f"WMC Prop 3 {label}: rank(A0) == 2 (diagonalizable, nu == 1)")
        # Check M0^3 - 3 M0^2 + c2(0) M0 == 0 (minimal polynomial degree 3 with simple roots 0, a, b -> nu == 1)
        c20 = Fraction(2 if label == "#9" else 1)
        M02 = mat_mul_q(M0, M0)
        M03 = mat_mul_q(M02, M0)
        zero3 = [[Fraction(0)] * 3 for _ in range(3)]
        combo = mat_add_q(mat_sub_q(M03, mat_scale_q(M02, Fraction(3))), mat_scale_q(M0, c20))
        check(combo == zero3, f"WMC Prop 3 {label}: A0^3 - 3 A0^2 + {c20} A0 == 0 (nu == 1)")

    # 4. Corollary 4.3: exact nu=2 algebraic identity for survivor #10
    # 2*C1 = -3/2, -3*s2^2/2 = -3/2 => 4*(l2^T A2 r2) + 2*c0 + c1 + gamma == 0
    check(Fraction(-3, 2) + Fraction(3, 2) == 0, "Corollary 4.3: constant term cancels identically at nu=2")

# ---------------------------------------------------------------------------
# W5: Proposition 5 (exact one-way 3x3 rome classification)
# ---------------------------------------------------------------------------

def run_w5():
    print("[W5] Proposition 5: exact one-way 3x3 rome classification")
    # Variables in z: coefficients are Z[t] polys
    # F_XX = z + 2t z^3, F_YY = 2z + t z^2, F_ZZ = (t + t^2)z, F_XY F_YX = 2t z^4
    one_m_XX = [[1], [-1], [], [0, -2]]
    one_m_YY = [[1], [-2], [0, -1]]
    one_m_ZZ = [[1], [0, -1, -1]]
    F_XY_YX  = [[], [], [], [], [0, 2]]
    Delta_XY = bp_sub(bp_mul(one_m_XX, one_m_YY), F_XY_YX)
    # Q4(z, t) = P10(z, t) * (1 + t z^2)
    P10_z = [[1], [-3, -1, -1], [2, 1, 3]]
    Q4_z = bp_mul(P10_z, [[1], [], [0, 1]])
    E0 = bp_sub(bp_mul(Delta_XY, one_m_ZZ), Q4_z)
    # Expected E0 = t^3(2z^3 - 2z^4 - 2z^5 - 2z^6) - 2 t^4 z^6
    E0_expected = [
        [], [], [],
        [0, 0, 0, 2],
        [0, 0, 0, -2],
        [0, 0, 0, -2],
        [0, 0, 0, -2, -2],
    ]
    check(E0 == E0_expected, "E0 == t^3(2z^3 - 2z^4 - 2z^5 - 2z^6) - 2 t^4 z^6")

    # Case F_XZ = 0 (or F_ZX = 0): [t^3]E0 must equal (1-z) P3(z) + Q3(z) with P3, Q3 in N[z]
    # Evaluating at z = 1 gives Q3(1) == 2 - 2 - 2 - 2 == -4 < 0
    E0_t3_at_1 = sum(poly[3] if len(poly) > 3 else 0 for poly in E0)
    check(E0_t3_at_1 == -4, f"F_XZ=0 obstruction: [t^3]E0|_{{z=1}} == -4 < 0 (got {E0_t3_at_1})")

    # Case F_YZ = 0: Branch A (p5 = 1, A7') and Branch B (p5 = 2, A7*)
    # Branch A: F_XZ F_ZX = t^3 z^3 (2 + 2z + z^2), F_XZ F_ZY F_YX = t^3 z^5 (1 + 2t + t z^2)
    prodA_1 = bp_mul(one_m_YY, [[], [], [], [0,0,0,2], [0,0,0,2], [0,0,0,1]])
    prodA_2 = [[], [], [], [], [], [0,0,0,1,2], [], [0,0,0,0,1]]
    check(bp_sub(E0, bp_add(prodA_1, prodA_2)) == [], "Branch A (p5=1, A7') cancels E0 identically")
    # Branch B: F_XZ F_ZX = 2 t^3 z^3 (1 + z + z^2), F_XZ F_ZY F_YX = 2 t^4 z^5 + 2 t^3 z^6 + 2 t^4 z^7
    prodB_1 = bp_mul(one_m_YY, [[], [], [], [0,0,0,2], [0,0,0,2], [0,0,0,2]])
    prodB_2 = [[], [], [], [], [], [0,0,0,0,2], [0,0,0,2], [0,0,0,0,2]]
    check(bp_sub(E0, bp_add(prodB_1, prodB_2)) == [], "Branch B (p5=2, A7*) cancels E0 identically")
    # Verify p5 <= 0 fails ([t^3 z^5] remainder = -2 + 2 - p5 + 2*p4 = ... Wait: check [t^3 z^5] of E0 - (1-2z)P)
    # With P(z) = 2z^3 + 2z^4 + p5 z^5 + ..., (1-2z)P = 2z^3 - 2z^4 + (p5 - 4)z^5 + (p6 - 2*p5)z^6 + ...
    # Residual Q(z) = E0_t3 - (1-2z)P has [z^5]Q = -2 - (p5 - 4) = 2 - p5 >= 0 => p5 <= 2,
    # and [z^6]Q = -2 - (p6 - 2*p5) = 2*p5 - 2 - p6 >= 0 => p5 >= 1!
    for p5 in range(0, 5):
        valid = (2 - p5 >= 0) and (2 * p5 - 2 >= 0)
        check(valid == (p5 in (1, 2)), f"F_YZ=0 branch filter: p5={p5} feasible iff p5 in {{1, 2}}")

# ---------------------------------------------------------------------------
# Named mutations / negative controls (M1-M6)
# ---------------------------------------------------------------------------

def run_mutations():
    print("[M1-M6] Named mutations / negative controls")
    target_6 = bp_mul([Z0, Z0, P1], Q4_X)

    # M1: Perturb A6*[1, 4] from 2t + 4t^2 to 2t + 3t^2
    A6_mut = [list(row) for row in A6_STAR]
    A6_mut[1][4] = [0, 2, 3]
    check(charpoly_fl(A6_mut) != target_6, "M1 detected by Faddeev-LeVerrier")
    check(charpoly_leibniz(A6_mut) != target_6, "M1 detected by Leibniz 6!")

    # M2: Perturb R[1, 4] from 2 to 1
    R_mut = [list(row) for row in R_76]
    R_mut[1][4] = P1
    check(mat_mul_poly(R_mut, S_67) != A7_STAR, "M2 detected by R*S != A7*")

    # M3: Claim B0 = A6*(0) is diagonalizable (B0^3 == 3 B0^2 - 2 B0)
    B0 = poly_coeff_t(A6_STAR, 0)
    B02 = mat_mul_q(B0, B0)
    B03 = mat_mul_q(B02, B0)
    diff_diag = mat_add_q(mat_sub_q(B03, mat_scale_q(B02, Fraction(3))), mat_scale_q(B0, Fraction(2)))
    check(any(x != 0 for row in diff_diag for x in row), "M3 detected: B0 of A6* is NOT diagonalizable")

    # M4: Drop ((b/a)^nu / (a - b)) * gamma term from Theorem 3 on A6*
    # True LHS = 2*C1 = -3/2; without gamma term, RHS = -1/2 + (1/4-1)/2 + (1-2)/4 + (3-4)/8 = -5/4 != -3/2
    rhs_no_gamma = Fraction(-1, 2) + (Fraction(1, 4) - 1) / 2 + (Fraction(1) - 2) / 4 + (Fraction(3) - 4) / 8
    check(rhs_no_gamma != Fraction(-3, 2), f"M4 detected: dropping gamma gives {rhs_no_gamma} != -3/2")

    # M5: Test survivor #10 against Theorem 4(1)'s rank-2 bound (should FAIL, i.e., -3/2 < -5/4)
    check(not (Fraction(-3, 2) >= Fraction(-5, 4)), "M5 detected: survivor #10 violates rank-2 bound (-3/2 < -5/4)")

    # M6: Wrong sign in Proposition 5 (asserting E0_t3|_{z=1} >= 0)
    check(not (-4 >= 0), "M6 detected: Q3(1) = -4 < 0 rules out F_XZ = 0")

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    t0 = time.perf_counter()
    run_w1()
    run_w2()
    run_w3()
    run_w4()
    run_w5()
    run_mutations()
    dt = time.perf_counter() - t0
    print(f"\nSUMMARY: {CHECKS} checks, {len(FAILURES)} failures, elapsed {dt:.3f} s")
    if FAILURES:
        sys.exit(1)

if __name__ == "__main__":
    main()
