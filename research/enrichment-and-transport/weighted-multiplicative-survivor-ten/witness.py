"""Witness for library/laws/weighted-multiplicative-survivor-ten.md.

Pure standard library, exact integer polynomial arithmetic, self-contained.
Run: python3 witness.py   (passes when every check passes and every named
mutation is detected).
"""
import random
import sys

FAIL = []
CHECKS = [0]


def check(cond, label):
    CHECKS[0] += 1
    if not cond:
        FAIL.append(label)


# ---------- univariate polynomials in t: lists of ints ----------
def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def tadd(a, b, s=1):
    n = max(len(a), len(b))
    r = [0] * n
    for i, x in enumerate(a):
        r[i] += x
    for i, x in enumerate(b):
        r[i] += s * x
    return trim(r)


def tmul(a, b, cap=None):
    if not a or not b:
        return []
    n = len(a) + len(b) - 1
    if cap is not None:
        n = min(n, cap)
    r = [0] * n
    for i, x in enumerate(a):
        if x == 0 or i >= n:
            continue
        for j, y in enumerate(b):
            if i + j >= n:
                break
            r[i + j] += x * y
    return trim(r)


def nonneg(a):
    return all(x >= 0 for x in a)


def coeff(a, e):
    return a[e] if 0 <= e < len(a) else 0


C1 = [3, 1, 1]
C2 = [2, 1, 3]


def psums(c1, c2, K):
    p = [[2], c1[:]]
    for k in range(2, K + 1):
        p.append(tadd(tmul(c1, p[k - 1]), tmul(c2, p[k - 2]), -1))
    return p


def mono(e, c=1):
    return [0] * e + [c]


def subs_pow(a, m):
    if not a:
        return []
    r = [0] * ((len(a) - 1) * m + 1)
    for i, x in enumerate(a):
        r[i * m] = x
    return r


def necklaces(N, K):
    """a_n with N_n(t) = sum_{d|n} d a_d(t^{n/d}); None if not integral."""
    a = {}
    for n in range(1, K + 1):
        s = N[n][:]
        for d in range(1, n):
            if n % d == 0:
                s = tadd(s, [d * x for x in subs_pow(a[d], n // d)], -1)
        if any(x % n for x in s):
            return None
        a[n] = [x // n for x in s]
    return a


# ---------- matrices over N[t] ----------
def mat_mul(A, B, cap=None):
    n = len(A)
    m = len(B[0])
    R = [[[] for _ in range(m)] for _ in range(n)]
    for i in range(n):
        for k in range(len(B)):
            if not A[i][k]:
                continue
            for j in range(m):
                if B[k][j]:
                    R[i][j] = tadd(R[i][j], tmul(A[i][k], B[k][j], cap))
    return R


def trace(A):
    r = []
    for i in range(len(A)):
        r = tadd(r, A[i][i])
    return r


# =====================================================================
# W1. Theorem 1 (several removable cycles): the two facts the proof uses.
# (i) for every vertex v, [w^m](A^{dm})_vv >= ([w](A^d)_vv)^m, so
#     [w^m] tr A^{dm} >= sum_v n_v^m >= sum_v n_v;
# (ii) distinct rates give distinct monomials at every length.
# =====================================================================
random.seed(20261208)
for trial in range(20):
    n = random.choice([2, 3, 4])
    A = [[trim([random.choice([0, 0, 1, 2]) for _ in range(3)]) for _ in range(n)]
         for _ in range(n)]
    pw = {1: A}
    for k in range(2, 9):
        pw[k] = mat_mul(pw[k - 1], A)
    for d in (1, 2, 3, 4):
        for e in range(0, 2 * d + 1):
            nv = [coeff(pw[d][v][v], e) for v in range(n)]
            for m in (1, 2):
                if d * m > 8:
                    continue
                lhs = coeff(trace(pw[d * m]), e * m)
                check(lhs >= sum(x ** m for x in nv) >= sum(nv),
                      "W1 bound d=%d e=%d m=%d" % (d, e, m))
# distinct rates -> distinct monomials: rates e/d as fractions
from fractions import Fraction as Fr
facs = [(4, 2), (2, 2), (3, 3), (1, 0), (6, 1)]
for k in range(1, 61):
    seen = {}
    for (d, e) in facs:
        if k % d == 0:
            mono_exp = e * k // d
            # two factors with the same exponent at the same length must share the rate
            if mono_exp in seen:
                check(Fr(seen[mono_exp][1], seen[mono_exp][0]) == Fr(e, d),
                      "W1 rates k=%d" % k)
            seen[mono_exp] = (d, e)
check(Fr(2, 4) != Fr(2, 2), "W1 rate distinct (x^4-t^2),(x^2-t^2)")

# =====================================================================
# W2. Survivor #10 data: p_k in N[t] (k <= 400); necklace components of
# E10 (one negative, a_4 has -t^2) and of E10(x^4 - t^2) (all >= 0, d <= 30).
# =====================================================================
K = 400
p = psums(C1, C2, K)
check(all(nonneg(p[k]) for k in range(1, K + 1)), "W2 p_k >= 0, k<=400")
KN = 30
N_E = [None] + [p[k] for k in range(1, KN + 1)]
aE = necklaces(N_E, KN)
check(aE is not None and coeff(aE[4], 2) == -1, "W2 a_4(E10) has -t^2")


def qR(k):  # power sums of x^4 - t^2
    return mono(k // 2, 4) if k % 4 == 0 else []


N_ER = [None] + [tadd(p[k], qR(k)) for k in range(1, KN + 1)]
aER = necklaces(N_ER, KN)
check(aER is not None and all(nonneg(aER[d]) for d in range(1, KN + 1)),
      "W2 necklaces of E10(x^4-t^2) >= 0, d<=30")
check(coeff(p[4], 2) == 0 and nonneg(p[4]), "W2 p_4 in N[t], [t^2]p_4 = 0")
check(coeff(aER[4], 2) == 0, "W2 [t^2] a_4(E10 (x^4 - t^2)) = 0")
check(coeff(p[2], 1) == 4, "W2 [t]p_2 = 4 (x^2 + t removable)")
disc = tadd(tmul(C1, C1), [4 * x for x in C2], -1)
check(disc == [1, 2, -5, 2, 1], "W2 discriminant of P")
# not a square in Z[t]: any square root would be +-(t^2 + t + a); compare
check(all(tmul([a, 1, 1], [a, 1, 1]) != disc for a in range(-10, 11)), "W2 discriminant not a square")
# necklaces of P(x)(x^2 + t): those of E(x^4 - t^2) less t at c = 2
def qS(k):
    if k % 2:
        return []
    return mono(k // 2, 2 if k % 4 == 0 else -2)
N_S = [None] + [tadd(p[k], qS(k)) for k in range(1, KN + 1)]
aS = necklaces(N_S, KN)
check(aS is not None and all(nonneg(aS[d]) for d in range(1, KN + 1))
      and aS[2] == tadd(aER[2], [0, 1], -1), "W2 necklaces of E10 (x^2 + t) >= 0, d<=30")

# =====================================================================
# W3. Proposition 2: the walk counts it uses, N_k = p_k + q_k.
# =====================================================================
N = lambda k: tadd(p[k], qR(k))
check(N(1) == [3, 1, 1], "W3 N_1")
check(coeff(N(2), 1) == 4 and coeff(N(2), 2) == 1, "W3 N_2 at t, t^2")
check(coeff(N(3), 2) == 0, "W3 N_3 at t^2")
check(coeff(N(4), 2) == 4, "W3 N_4 at t^2")
check([coeff(N(k), 1) for k in range(1, 12)] == [k * 2 ** (k - 1) for k in range(1, 12)],
      "W3 N_k at t = k 2^(k-1)")

# =====================================================================
# W4. Proposition 3: the explicit matrix A3 (80 vertices) has
# det(I - zA3) = Q (mod t^4) exactly, Q = (1 - c1 z + c2 z^2)(1 - t^2 z^4).
# Determinant by exact vertex elimination over Z[z,t] (bivariate dicts).
# =====================================================================
def badd(a, b, s=1):
    o = dict(a)
    for k, v in b.items():
        o[k] = o.get(k, 0) + s * v
    return {k: v for k, v in o.items() if v}


def bmul(a, b):
    o = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            o[(i + k, j + l)] = o.get((i + k, j + l), 0) + x * y
    return {k: v for k, v in o.items() if v}


def build_A3(mutate=None):
    edges = []  # (u, v, tdeg, mult)
    names = {}

    def V(name):
        if name not in names:
            names[name] = len(names)
        return names[name]

    def path(u, v, length, tdeg, mult, tag):
        # path u -> ... -> v of given length; weight mult*t^tdeg on its first edge
        prev = u
        for s in range(length):
            nxt = v if s == length - 1 else V((tag, s))
            edges.append((prev, nxt, tdeg if s == 0 else 0, mult if s == 0 else 1))
            prev = nxt

    X, Y, Zv = V("X"), V("Y"), V("Z")
    edges.append((X, X, 0, 1))                    # weight-1 loop (the root 1)
    edges.append((Y, Y, 0, 2))                    # two weight-1 loops (the root 2)
    for i in range(2):
        path(X, X, 5, 2, 1, ("xc", i))            # X-channels: t^2, length 5
    for i in range(4):
        path(Y, Y, 3, 1, 1, ("yc", i))            # Y-channels: t, length 3
    path(X, Y, 2, 1, 1, "xy")                     # X -> Y: t, length 2
    path(Y, X, 3, 2, 2, "yx")                     # Y -> X: 2t^2, length 3
    edges.append((Zv, Zv, 1, 1))                  # T
    edges.append((Zv, Zv, 2, 1))                  # U
    for i in range(2):
        a = V(("w", i))
        path(a, a, 2, 1, 1, ("wc", i))            # disjoint t-2-cycles C1, C2
    iso = [(3, 2), (4, 4), (5, 4), (6, 2)]
    for (l, c) in iso:
        for i in range(c):
            a = V(("iso", l, i))
            path(a, a, l, 3, 1, ("isoc", l, i))   # isolated t^3 cycles
    n = len(names)
    M = [[{} for _ in range(n)] for _ in range(n)]
    for (u, v, e, m) in edges:
        M[u][v] = badd(M[u][v], {(1, e): m})      # z * m t^e
    if mutate == "M1":
        M[Y][Y] = badd(M[Y][Y], {(1, 1): 1})     # an extra t-loop at Y
    if mutate == "M2":
        u = names[("iso", 3, 0)]
        M[u][names[(("isoc", 3, 0), 0)]] = {(1, 2): 1}  # t^3 -> t^2 on an isolated cycle
    return M, n


def det_I_minus(M):
    """det(I - M) for M with entries in z*Z[z,t], by eliminating loop-free
    vertices (Schur complement with pivot 1) and Laplace on the rest."""
    n = len(M)
    alive = list(range(n))
    M = [dict_row[:] for dict_row in M]
    changed = True
    while changed:
        changed = False
        for v in list(alive):
            if M[v][v]:
                continue
            # det(I - M) = det(I - (M' + M[:,v] M[v,:])) on alive \ {v}
            ins = [u for u in alive if u != v and M[u][v]]
            outs = [w for w in alive if w != v and M[v][w]]
            for u in ins:
                for w in outs:
                    M[u][w] = badd(M[u][w], bmul(M[u][v], M[v][w]))
            alive.remove(v)
            changed = True
            break
    # remaining vertices all carry loops; Laplace expansion along rows
    idx = alive

    def lap(rows, cols):
        if not rows:
            return {(0, 0): 1}
        r = rows[0]
        tot = {}
        for jj, c in enumerate(cols):
            entry = badd({(0, 0): 1} if r == c else {}, M[r][c], -1)
            if not entry:
                continue
            sub = lap(rows[1:], cols[:jj] + cols[jj + 1:])
            sign = -1 if jj % 2 else 1
            tot = badd(tot, bmul(entry, sub), sign)
        return tot

    # split into connected blocks for speed
    adj = {u: set() for u in idx}
    for u in idx:
        for w in idx:
            if u != w and (M[u][w] or M[w][u]):
                adj[u].add(w)
    seen, blocks = set(), []
    for u in idx:
        if u in seen:
            continue
        stack, comp = [u], []
        seen.add(u)
        while stack:
            x = stack.pop()
            comp.append(x)
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        blocks.append(sorted(comp))
    D = {(0, 0): 1}
    for b in blocks:
        D = bmul(D, lap(b, b))
    return D


Pe = {(0, 0): 1, (1, 0): -3, (1, 1): -1, (1, 2): -1, (2, 0): 2, (2, 1): 1, (2, 2): 3}
Q = bmul(Pe, {(0, 0): 1, (4, 2): -1})


def low(D, m):
    return {k: v for k, v in D.items() if k[1] < m}


M3, n3 = build_A3()
check(n3 == 80, "W4 A3 has 80 vertices")
D3 = det_I_minus(M3)
check(low(D3, 4) == low(Q, 4), "W4 det(I - zA3) = Q mod t^4")
check(low(D3, 5) != low(Q, 5), "W4 A3 is not a certificate (differs at t^4)")
# all entries of A3 are in N[t]
check(all(v > 0 for row in M3 for e in row for v in e.values()), "W4 entries in N[t]")
# cross-check by traces: tr A3^k mod t^4 equals N_k mod t^4 for k <= 12
A3t = [[[0] * 4 for _ in range(n3)] for _ in range(n3)]
for i in range(n3):
    for j in range(n3):
        for (zd, td), v in M3[i][j].items():
            A3t[i][j][td] += v
A3t = [[trim(e) for e in row] for row in A3t]
Pk = A3t
ok = True
for k in range(1, 13):
    if k > 1:
        Pk = mat_mul(Pk, A3t, cap=4)
    if trim(trace(Pk)[:4]) != trim(N(k)[:4]):
        ok = False
check(ok, "W4 traces of A3 agree with N_k mod t^4, k <= 12")

# =====================================================================
# Mutations: each must be detected.
# =====================================================================
mut_detected = {}
Mm, _ = build_A3("M1")
mut_detected["M1 extra t-loop at Y"] = low(det_I_minus(Mm), 4) != low(Q, 4)
Mm, _ = build_A3("M2")
mut_detected["M2 isolated t^3 cycle lowered to t^2"] = low(det_I_minus(Mm), 4) != low(Q, 4)
# M3: drop the removable factor: E10 alone has a negative necklace component
mut_detected["M3 necklaces of E10 without the factor"] = not all(
    nonneg(aE[d]) for d in range(1, KN + 1))
# M4: Proposition 2's mechanism: a vertex carrying T and a weight-1 loop
# (the 1 x 1 matrix [1 + t]) has [t^2] tr A^3 = 3, which N_3 forbids
A1 = [[[1, 1]]]
mut_detected["M4 T beside a weight-1 loop"] = coeff(trace(mat_mul(mat_mul(A1, A1), A1)), 2) != coeff(N(3), 2)

print("checks: %d, failures: %d" % (CHECKS[0], len(FAIL)))
for f in FAIL:
    print("FAIL", f)
for k, v in mut_detected.items():
    print("mutation", k, "detected" if v else "NOT DETECTED")
ok = not FAIL and all(mut_detected.values())
print("PASS" if ok else "FAILED")
sys.exit(0 if ok else 1)
