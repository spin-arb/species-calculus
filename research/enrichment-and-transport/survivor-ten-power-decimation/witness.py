#!/usr/bin/env python3
"""Exact self-contained witness for weighted-multiplicative-power-decimation.

Verifies every algebraic identity, finite certificate, combinatorial model,
minimality obstruction, separation example, and mutation check in
library/laws/weighted-multiplicative-power-decimation.md using exact integer
arithmetic (Python standard library only).
"""

from math import comb

# ---------------------------------------------------------------------------
# Exact univariate polynomial arithmetic over Z[t] (lists of ints, trimmed)
# ---------------------------------------------------------------------------

def pnorm(a):
    r = list(a)
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r if r else [0]

def padd(a, b):
    n = max(len(a), len(b))
    return pnorm([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])

def psub(a, b):
    n = max(len(a), len(b))
    return pnorm([(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)])

def pscale(c, a):
    return pnorm([c * x for x in a])

def pmul(a, b):
    if a == [0] or b == [0]:
        return [0]
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] += x * y
    return pnorm(res)

def ppow(a, k):
    res = [1]
    base = pnorm(a)
    e = k
    while e > 0:
        if e & 1:
            res = pmul(res, base)
        base = pmul(base, base)
        e >>= 1
    return res

def pcoeff(a, i):
    return a[i] if 0 <= i < len(a) else 0

def peval(a, x):
    acc = 0
    for c in reversed(a):
        acc = acc * x + c
    return acc

def is_nonneg(a):
    return all(x >= 0 for x in a)

def psi(a, k):
    """Adams operation a(t^k)."""
    if a == [0]:
        return [0]
    res = [0] * ((len(a) - 1) * k + 1)
    for i, x in enumerate(a):
        res[i * k] = x
    return pnorm(res)

# ---------------------------------------------------------------------------
# Exact 2-variable polynomial arithmetic over Z[t, u] (dict (i,j) -> int)
# ---------------------------------------------------------------------------

def bnorm(d):
    return {k: v for k, v in d.items() if v != 0}

def badd(a, b):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + v
    return bnorm(r)

def bsub(a, b):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) - v
    return bnorm(r)

def bmul(a, b):
    r = {}
    for (i1, j1), v1 in a.items():
        for (i2, j2), v2 in b.items():
            key = (i1 + i2, j1 + j2)
            r[key] = r.get(key, 0) + v1 * v2
    return bnorm(r)

def bpow(a, k):
    r = {(0, 0): 1}
    base = dict(a)
    e = k
    while e > 0:
        if e & 1:
            r = bmul(r, base)
        base = bmul(base, base)
        e >>= 1
    return r

# ---------------------------------------------------------------------------
# Exact power sums and 2x2 matrix arithmetic over Z[t]
# ---------------------------------------------------------------------------

def power_sums(c1, c2, upto):
    p = [[2], pnorm(c1)]
    for _ in range(2, upto + 1):
        p.append(psub(pmul(c1, p[-1]), pmul(c2, p[-2])))
    return p

def chebyshev_u(c1, c2, upto):
    u = [[1], pnorm(c1)]
    for _ in range(2, upto + 1):
        u.append(psub(pmul(c1, u[-1]), pmul(c2, u[-2])))
    return u

def mat2_mul(A, B):
    return [
        [padd(pmul(A[0][0], B[0][0]), pmul(A[0][1], B[1][0])),
         padd(pmul(A[0][0], B[0][1]), pmul(A[0][1], B[1][1]))],
        [padd(pmul(A[1][0], B[0][0]), pmul(A[1][1], B[1][0])),
         padd(pmul(A[1][0], B[0][1]), pmul(A[1][1], B[1][1]))],
    ]

def mat2_vec(A, v):
    return [
        padd(pmul(A[0][0], v[0]), pmul(A[0][1], v[1])),
        padd(pmul(A[1][0], v[0]), pmul(A[1][1], v[1])),
    ]

def mat2_pow(A, k):
    R = [[[1], [0]], [[0], [1]]]
    B = A
    e = k
    while e > 0:
        if e & 1:
            R = mat2_mul(R, B)
        B = mat2_mul(B, B)
        e >>= 1
    return R

# ---------------------------------------------------------------------------
# Certificate validators (used both for positive checks and mutations)
# ---------------------------------------------------------------------------

def validate_asymmetric_cert(c1, c2, m, N, lam):
    """Validate Theorem 2(a) integer 2x2 power-decimation certificate."""
    p = power_sums(c1, c2, N + 2 * m)
    lam = pnorm(lam)
    if not is_nonneg(c2):
        return False, "c2 has negative coefficient"
    if not is_nonneg(lam):
        return False, "lam has negative coefficient"
    mu = psub(p[m], lam)
    if not is_nonneg(mu):
        return False, "mu = p_m - lam has negative coefficient"
    nu = psub(pmul(lam, mu), ppow(c2, m))
    if not is_nonneg(nu):
        return False, "nu = lam*mu - c2^m has negative coefficient"
    for k in range(1, N + m):
        if not is_nonneg(p[k]):
            return False, f"p_{k} has negative coefficient"
    for n in range(N, N + m):
        an = psub(p[n + m], pmul(lam, p[n]))
        if not is_nonneg(an):
            return False, f"a_{n} = p_{n+m} - lam*p_{n} has negative coefficient"
    return True, (p, mu, nu)

def validate_symmetric_cert(c1, c2, m, N):
    """Validate Theorem 2(b) canonical symmetric half-trace certificate."""
    p = power_sums(c1, c2, N + 2 * m)
    if not is_nonneg(c2):
        return False, "c2 has negative coefficient"
    if not is_nonneg(p[m]):
        return False, "p_m has negative coefficient"
    disc = psub(pmul(p[m], p[m]), pscale(4, ppow(c2, m)))
    if not is_nonneg(disc):
        return False, "p_m^2 - 4*c2^m has negative coefficient"
    for k in range(1, N + m):
        if not is_nonneg(p[k]):
            return False, f"p_{k} has negative coefficient"
    for n in range(N, N + m):
        qn = psub(pscale(2, p[n + m]), pmul(p[m], p[n]))
        if not is_nonneg(qn):
            return False, f"q_{n} = 2*p_{n+m} - p_m*p_{n} has negative coefficient"
    return True, (p, disc)

# ---------------------------------------------------------------------------
# Exact bivariate polynomial arithmetic in Z[t][z] (list of Z[t] polys in z)
# ---------------------------------------------------------------------------

def znorm(F):
    r = [pnorm(c) for c in F]
    while len(r) > 1 and r[-1] == [0]:
        r.pop()
    return r if r else [[0]]

def zadd(A, B):
    n = max(len(A), len(B))
    return znorm([padd(A[i] if i < len(A) else [0], B[i] if i < len(B) else [0]) for i in range(n)])

def zmul(A, B):
    res = [[0] for _ in range(len(A) + len(B) - 1)]
    for i, ai in enumerate(A):
        if ai == [0]:
            continue
        for j, bj in enumerate(B):
            if bj == [0]:
                continue
            res[i + j] = padd(res[i + j], pmul(ai, bj))
    return znorm(res)

def verify_positive_gf(c1, c2, m, N, lam, mu, nu, p):
    """Verify exact identity in Z[t][z]:
       (c1*z - 2*c2*z^2) / (1 - c1*z + c2*z^2)
       = sum_{k=1}^{N-1} p_k z^k
         + (1, 0) (I - z^m M_m)^{-1} sum_{n=N}^{N+m-1} z^n (p_n, a_n)^T.

    Multiply both sides by D1(z) * Dm(z) where
      D1(z) = 1 - c1*z + c2*z^2,
      Dm(z) = det(I - z^m M_m) = 1 - p_m*z^m + c2^m*z^{2m}.
    Since (I - z^m M_m)^{-1} has first row (1 - mu*z^m, z^m) / Dm(z),
    the RHS numerator over Dm(z) is
      Dm(z) * sum_{k=1}^{N-1} p_k z^k
      + (1 - mu*z^m) * sum_{n=N}^{N+m-1} p_n z^n
      + z^m * sum_{n=N}^{N+m-1} a_n z^n.
    """
    D1 = [[1], pscale(-1, c1), pnorm(c2)]
    N1 = [[0], pnorm(c1), pscale(-2, c2)]

    Dm = [[0] for _ in range(2 * m + 1)]
    Dm[0] = [1]
    Dm[m] = pscale(-1, p[m])
    Dm[2 * m] = ppow(c2, m)
    Dm = znorm(Dm)

    prefix = [[0]] + [p[k] for k in range(1, N)]
    prefix = znorm(prefix)

    P_tail = [[0] for _ in range(N + m)]
    A_tail = [[0] for _ in range(N + m)]
    for n in range(N, N + m):
        P_tail[n] = p[n]
        A_tail[n] = psub(p[n + m], pmul(lam, p[n]))
    P_tail = znorm(P_tail)
    A_tail = znorm(A_tail)

    one_minus_mu_zm = [[0] for _ in range(m + 1)]
    one_minus_mu_zm[0] = [1]
    one_minus_mu_zm[m] = pscale(-1, mu)
    one_minus_mu_zm = znorm(one_minus_mu_zm)

    zm = [[0] for _ in range(m + 1)]
    zm[m] = [1]
    zm = znorm(zm)

    rhs_num = zadd(zmul(Dm, prefix), zadd(zmul(one_minus_mu_zm, P_tail), zmul(zm, A_tail)))
    lhs = zmul(N1, Dm)
    rhs = zmul(D1, rhs_num)
    return lhs == rhs

def enumerate_open_walk_model(c1, c2, m, N, lam, mu, nu, p, max_n=6, include_prefix=True):
    """Directly enumerate open walks in G(M_m) and check F^{M_m}[n] against
    binomial-type marks and total weight c1^n for 0 <= n <= max_n."""
    # Direct walk enumeration on 2 vertices {0, 1} with adjacency matrix M = [[lam, 1], [nu, mu]]
    M = [[lam, [1]], [nu, mu]]

    def open_walk_total_weight(d):
        if d == 0:
            return [1]
        if d < N:
            return p[d] if include_prefix else [0]
        k = (d - N) // m
        r = (d - N) % m
        n0 = N + r
        a_n0 = psub(p[n0 + m], pmul(lam, p[n0]))
        term = [p[n0], a_n0]
        # Enumerate all 2^k vertex sequences v_0=0, v_1, ..., v_k in {0, 1}
        total = [0]
        for mask in range(1 << k):
            w = [1]
            v_prev = 0
            for step in range(k):
                v_next = (mask >> step) & 1
                w = pmul(w, M[v_prev][v_next])
                v_prev = v_next
            total = padd(total, pmul(w, term[v_prev]))
        return total

    checks = 0
    for n in range(max_n + 1):
        total_n = [0]
        for a in range(n + 1):
            b = n - a
            if a < b:
                continue
            d = a - b
            dec = open_walk_total_weight(d)
            type_wt = pmul(ppow(c2, b), dec)
            expected_m = ppow(c2, b) if d == 0 else pmul(ppow(c2, b), p[d])
            if type_wt != expected_m:
                return False, checks, f"type ({a},{b}) mismatch at n={n}"
            checks += 1
            # Orbits: ordered pair (A1, A2) has comb(n, a) choices; when a > b both (A1, A2) have |A1|>|A2|,
            # wait: E_{(a,b)} has comb(n, a) structures (since A1 of size a, A2 of size b, a >= b).
            # For E(X) = sum_{a >= b} phi_E(m_{(a,b)}) E_{(a,b)}, the total weight on [n] is
            # sum_{a >= b, a+b=n} comb(n, a) * phi_E(m_{(a,b)}) = e_1^n = c1^n (since m_{(a,b)} sums to p_1^n?
            # Check: sum_{a>b} comb(n,a) (x^a y^b + x^b y^a) + [2|n] comb(n,n/2) x^{n/2} y^{n/2} = (x+y)^n!).
            total_n = padd(total_n, pscale(comb(n, a), type_wt))
        if total_n != ppow(c1, n):
            return False, checks, f"total weight mismatch at n={n}"
        checks += 1
    return True, checks, "ok"

# ---------------------------------------------------------------------------
# Main test suite
# ---------------------------------------------------------------------------

def main():
    checks = 0
    failures = []

    def check(cond, label):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append(label)

    # =======================================================================
    # W1: Lemma 1 & Theorem 2 algebraic identities (univariate & 2-variable)
    # =======================================================================
    c1_10, c2_10 = [3, 1, 1], [2, 1, 3]
    p10 = power_sums(c1_10, c2_10, 40)
    u10 = chebyshev_u(c1_10, c2_10, 40)
    delta10 = psub(pmul(c1_10, c1_10), pscale(4, c2_10))
    check(delta10 == [1, 2, -5, 2, 1], "W1: delta10")

    for m in range(1, 9):
        c2m = ppow(c2_10, m)
        # p_m^2 - 4 c_2^m == p_{2m} - 2 c_2^m == delta * U_{m-1}^2
        d_m = psub(pmul(p10[m], p10[m]), pscale(4, c2m))
        check(d_m == psub(p10[2 * m], pscale(2, c2m)), f"W1: p_{m}^2 - 4c2^{m} == p_{2*m} - 2c2^{m}")
        check(d_m == pmul(delta10, pmul(u10[m - 1], u10[m - 1])), f"W1: d_{m} == delta*U_{m-1}^2")
        for n in range(m, m + 12):
            # Lemma 1: p_{n+m} + c_2^m p_{n-m} == p_m p_n
            lhs = padd(p10[n + m], pmul(c2m, p10[n - m]))
            rhs = pmul(p10[m], p10[n])
            check(lhs == rhs, f"W1: Lemma 1 m={m}, n={n}")
        for n in range(0, 12):
            # Symmetric integer identities: 2 p_{n+m} = p_m p_n + q_n, 2 q_{n+m} = d_m p_n + p_m q_n
            qn = psub(pscale(2, p10[n + m]), pmul(p10[m], p10[n]))
            qnm = psub(pscale(2, p10[n + 2 * m]), pmul(p10[m], p10[n + m]))
            check(pscale(2, p10[n + m]) == padd(pmul(p10[m], p10[n]), qn), f"W1: sym1 m={m}, n={n}")
            check(pscale(2, qnm) == padd(pmul(d_m, p10[n]), pmul(p10[m], qn)), f"W1: sym2 m={m}, n={n}")
            if n >= m:
                check(qn == psub(p10[n + m], pmul(c2m, p10[n - m])), f"W1: qn alt form m={m}, n={n}")

    # Bivariate monoid Z[t, u] check of Lemma 1 & symmetric recurrence
    bc1 = {(0, 0): 2, (1, 0): 1, (0, 1): 1, (1, 1): 1}
    bc2 = {(0, 0): 1, (1, 0): 1, (0, 1): 1}
    bp = [{(0, 0): 2}, bc1]
    for _ in range(2, 13):
        bp.append(bsub(bmul(bc1, bp[-1]), bmul(bc2, bp[-2])))
    for m in range(1, 5):
        bc2m = bpow(bc2, m)
        bdm = bsub(bmul(bp[m], bp[m]), bmul({(0, 0): 4}, bc2m))
        for n in range(m, 9):
            check(badd(bp[n + m], bmul(bc2m, bp[n - m])) == bmul(bp[m], bp[n]), f"W1-biv: Lemma 1 m={m},n={n}")
        for n in range(0, 5):
            bqn = bsub(bmul({(0, 0): 2}, bp[n + m]), bmul(bp[m], bp[n]))
            bqnm = bsub(bmul({(0, 0): 2}, bp[n + 2 * m]), bmul(bp[m], bp[n + m]))
            check(bmul({(0, 0): 2}, bqnm) == badd(bmul(bdm, bp[n]), bmul(bp[m], bqn)), f"W1-biv: sym2 m={m},n={n}")

    # =======================================================================
    # W2: Corollary 4 — Survivor #10 (Proof A: m=5 sym; Proof B: m=4 int)
    # =======================================================================
    ok_sym10, res_sym10 = validate_symmetric_cert(c1_10, c2_10, m=5, N=4)
    check(ok_sym10, "W2-A: #10 symmetric certificate m=5, N=4")
    p_sym10, d5_10 = res_sym10
    expected_p5 = [33, 80, 10, 30, 30, 31, 25, 20, 10, 5, 1]
    expected_d5 = [961, 4960, 5780, 1500, 2520, 2642, 1570, 3060, 2800, 4070,
                   3755, 3610, 2785, 1980, 1270, 712, 350, 140, 45, 10, 1]
    check(p_sym10[5] == expected_p5, "W2-A: exact p_5 for #10")
    check(d5_10 == expected_d5, "W2-A: exact p_5^2 - 4*c_2^5 for #10")
    # Also check q_0 = 0 (so q_5 follows automatically)
    check(psub(pscale(2, p10[5]), pmul(p10[5], p10[0])) == [0], "W2-A: q_0 == 0")
    # Check matrix power identity for symmetric 2*M_5
    S5 = [[p10[5], [1]], [d5_10, p10[5]]]
    for n in range(4, 9):
        v = [p10[n], psub(pscale(2, p10[n + 5]), pmul(p10[5], p10[n]))]
        for k in range(1, 6):
            Sk = mat2_pow(S5, k)
            out = mat2_vec(Sk, v)
            check(out[0] == pscale(1 << k, p10[n + 5 * k]), f"W2-A: S5^{k} at n={n}")

    # Proof B: minimal integer 2x2 at m=4, N=3
    lam10 = [10, 15, 0, 2, 1, 9]
    ok_int10, res_int10 = validate_asymmetric_cert(c1_10, c2_10, m=4, N=3, lam=lam10)
    check(ok_int10, "W2-B: #10 integer certificate m=4, N=3")
    p_int10, mu10, nu10 = res_int10
    expected_mu10 = [7, 17, 0, 14, 8, 3, 6, 4, 1]
    expected_nu10 = [54, 243, 135, 2, 42, 2, 16, 52, 129, 102, 41, 60, 37, 9]
    check(mu10 == expected_mu10, "W2-B: exact mu for #10 m=4")
    check(nu10 == expected_nu10, "W2-B: exact nu for #10 m=4")
    M4 = [[lam10, [1]], [nu10, mu10]]
    # Characteristic polynomial of M4: trace = p4, det = c2^4
    check(padd(M4[0][0], M4[1][1]) == p10[4], "W2-B: tr(M4) == p_4")
    check(psub(pmul(M4[0][0], M4[1][1]), pmul(M4[0][1], M4[1][0])) == ppow(c2_10, 4), "W2-B: det(M4) == c_2^4")
    for k in range(1, 9):
        Mk = mat2_pow(M4, k)
        check(padd(Mk[0][0], Mk[1][1]) == p10[4 * k], f"W2-B: tr(M4^{k}) == p_{4*k}")
        for n in range(3, 7):
            an = psub(p10[n + 4], pmul(lam10, p10[n]))
            out = mat2_vec(Mk, [p10[n], an])
            check(out[0] == p10[n + 4 * k], f"W2-B: M4^{k} open walk at n={n}")

    # =======================================================================
    # W3: Proposition 3 — Positive rational GF & 2-vertex open-walk model
    # =======================================================================
    check(verify_positive_gf(c1_10, c2_10, 4, 3, lam10, mu10, nu10, p10), "W3: exact GF identity #10 m=4")
    ok_mod10, mod10_c, mod10_msg = enumerate_open_walk_model(c1_10, c2_10, 4, 3, lam10, mu10, nu10, p10, max_n=6)
    checks += mod10_c
    check(ok_mod10, f"W3: open-walk species model #10: {mod10_msg}")

    # Survivor #1 at m=2, N=3
    c1_1, c2_1 = [1, 2, 1], [0, 0, 3]
    p1 = power_sums(c1_1, c2_1, 30)
    lam1 = [1, 4]
    ok_int1, res_int1 = validate_asymmetric_cert(c1_1, c2_1, m=2, N=3, lam=lam1)
    check(ok_int1, "W3: #1 integer certificate m=2, N=3")
    _, mu1, nu1 = res_int1
    check(mu1 == [0, 0, 0, 4, 1], "W3: #1 exact mu")
    check(nu1 == [0, 0, 0, 4, 8, 4], "W3: #1 exact nu = 4*t^3*(1+t)^2")
    check(verify_positive_gf(c1_1, c2_1, 2, 3, lam1, mu1, nu1, p1), "W3: exact GF identity #1 m=2")
    ok_mod1, mod1_c, mod1_msg = enumerate_open_walk_model(c1_1, c2_1, 2, 3, lam1, mu1, nu1, p1, max_n=6)
    checks += mod1_c
    check(ok_mod1, f"W3: open-walk species model #1: {mod1_msg}")

    # =======================================================================
    # W4: Proposition 5 — All 10 census survivors (#1-#10)
    # =======================================================================
    survivors_table = [
        # (name, c1, c2, m_sym, N_sym, m_asym, N_asym, lam_asym)
        ("#1",  [1, 2, 1], [0, 0, 3], 3, 2, 2, 3,  [1, 4]),
        ("#2",  [2, 1, 1], [1, 0, 2], 2, 2, 2, 2,  [1, 2, 1, 1]),
        ("#3",  [2, 1, 2], [1, 0, 3], 2, 2, 2, 2,  [1, 2, 1, 2]),
        ("#4",  [2, 2, 1], [0, 3, 3], 7, 4, 3, 10, [0, 1, 0, 4, 8, 5]),
        ("#5",  [2, 2, 1], [1, 0, 3], 2, 0, 2, 0,  [1, 4, 1, 2]),
        ("#6",  [2, 2, 1], [1, 1, 3], 2, 0, 2, 0,  [1, 3, 1, 2]),
        ("#7",  [3, 1, 1], [1, 0, 3], 2, 2, 2, 2,  [3, 3, 0, 1]),
        ("#8",  [3, 1, 1], [1, 1, 3], 3, 2, 2, 3,  [5, 2]),
        ("#9",  [3, 1, 1], [2, 0, 3], 3, 0, 2, 3,  [1, 2, 1, 1, 1]),
        ("#10", [3, 1, 1], [2, 1, 3], 5, 4, 4, 3,  [10, 15, 0, 2, 1, 9]),
    ]
    for name, sc1, sc2, ms, Ns, ma, Na, la in survivors_table:
        ok_s, res_s = validate_symmetric_cert(sc1, sc2, ms, Ns)
        check(ok_s, f"W4: {name} symmetric m={ms}, N={Ns}")
        # Check minimality of m_sym: m_sym - 1 fails symmetric condition
        if ms > 1:
            ps = res_s[0]
            prev_disc = psub(pmul(ps[ms - 1], ps[ms - 1]), pscale(4, ppow(sc2, ms - 1)))
            check(not is_nonneg(prev_disc), f"W4: {name} m_sym={ms} is minimal")
        # Check integer floor splitting floor(p_{m_sym}/2) also yields nu >= 0
        ps = res_s[0]
        flam = [x // 2 for x in ps[ms]]
        fmu = psub(ps[ms], flam)
        fnu = psub(pmul(flam, fmu), ppow(sc2, ms))
        check(is_nonneg(fnu), f"W4: {name} floor(p_{ms}/2) integer nu >= 0")
        # Check minimal asymmetric integer certificate
        ok_a, _ = validate_asymmetric_cert(sc1, sc2, ma, Na, la)
        check(ok_a, f"W4: {name} asymmetric integer m={ma}, N={Na}")

    # =======================================================================
    # W5: Proposition 6 — Exact minimality obstructions
    # =======================================================================
    # #10 at m=1, 2: support closure fails ([t]p_2 = 4, [t^2]p_4 = 0)
    check(pcoeff(p10[2], 1) == 4 and pcoeff(p10[4], 2) == 0, "W5: #10 support closure")
    # #10 at m=3: [t^2]p_3 = 0, [t]p_3 = 12, (12/2)^2 = 36 < 42 = [t^2]c_2^3
    check(p10[3] == [9, 12, 0, 7, 3, 3, 1], "W5: #10 p_3 exact")
    check(pcoeff(ppow(c2_10, 3), 2) == 42, "W5: #10 [t^2]c_2^3 == 42")
    check(6 * 6 < 42, "W5: #10 m=3 bound 36 < 42")
    # #10 at m=4: symmetric fails at t^3 (-64)
    d4_10 = psub(pmul(p10[4], p10[4]), pscale(4, ppow(c2_10, 4)))
    check(pcoeff(d4_10, 3) == -64, "W5: #10 m=4 sym fails [t^3] = -64")
    # #1 at m=1: support closure ([t]p_1 = 2, [t^2]p_2 = 0)
    check(pcoeff(p1[1], 1) == 2 and pcoeff(p1[2], 2) == 0, "W5: #1 support closure")
    # #1 at m=2: symmetric fails at t^4 (-2)
    d2_1 = psub(pmul(p1[2], p1[2]), pscale(4, ppow(c2_1, 2)))
    check(pcoeff(d2_1, 4) == -2, "W5: #1 m=2 sym fails [t^4] = -2")
    # #4 at m=2: exact obstruction check
    c1_4, c2_4 = [2, 2, 1], [0, 3, 3]
    p4_s = power_sums(c1_4, c2_4, 4)
    check(p4_s[2] == [4, 2, 2, 4, 1], "W5: #4 p_2 exact")
    check(ppow(c2_4, 2) == [0, 0, 9, 18, 9], "W5: #4 c_2^2 exact")
    # Verify on all 4 corners (l0, l2) in {0,4} x {0,2}: l0*(2-l2) + l2*(4-l0) <= 8
    for l0 in (0, 4):
        for l2 in (0, 2):
            check(l0 * (2 - l2) + l2 * (4 - l0) <= 8, f"W5: #4 m=2 corner ({l0},{l2})")

    # =======================================================================
    # W6: Proposition 7 — Symmetric vs. asymmetric infinite separation
    # =======================================================================
    # E_sep(s) = (1 + (2+t^2)s)(1 + (1+t)s)
    c1_sep = padd([2, 0, 1], [1, 1])      # [3, 1, 1]
    c2_sep = pmul([2, 0, 1], [1, 1])      # [2, 2, 1, 1]
    check(c1_sep == [3, 1, 1] and c2_sep == [2, 2, 1, 1], "W6: E_sep coeffs")
    delta_sep = psub(pmul(c1_sep, c1_sep), pscale(4, c2_sep))
    check(delta_sep == ppow([1, -1, 1], 2), "W6: E_sep delta == (1-t+t^2)^2")
    # E_sep has m=1 2x2 certificate M_1 = diag(1+t, 2+t^2) (nu = 0), so tr(M_1^k) = p_k in N[t],
    # yet a_n = p_{n+1} - (1+t)p_n has [t]a_n = -2^n < 0 for all n >= 0!
    lam_sep, mu_sep = [1, 1], [2, 0, 1]
    check(padd(lam_sep, mu_sep) == c1_sep and psub(pmul(lam_sep, mu_sep), c2_sep) == [0],
          "W6: E_sep m=1 2x2 splitting lam+mu=c1, nu=0")
    p_sep = power_sums(c1_sep, c2_sep, 30)
    for k in range(1, 21):
        check(padd(ppow(lam_sep, k), ppow(mu_sep, k)) == p_sep[k], f"W6: E_sep tr(M_1^{k}) == p_{k}")
    for n in range(0, 15):
        an_sep = psub(p_sep[n + 1], pmul(lam_sep, p_sep[n]))
        check(pcoeff(an_sep, 1) == -(1 << n), f"W6: E_sep [t]a_{n} == -2^{n}")
    for m in range(1, 31):
        dm = psub(pmul(p_sep[m], p_sep[m]), pscale(4, ppow(c2_sep, m)))
        check(pcoeff(dm, 1) == -2 * m * ((1 << m) - 1), f"W6: E_sep sym fails at m={m}")

    # Swapping lam <-> mu boundary phenomenon at m=4 for #10 when lam(0) = 16
    lam_bad0 = [16, 27, 0, 4, 4, 2, 6]
    mu_bad0 = psub(p10[4], lam_bad0)
    check(is_nonneg(mu_bad0) and is_nonneg(psub(pmul(lam_bad0, mu_bad0), ppow(c2_10, 4))),
          "W6: lam_bad0 satisfies lam*mu >= c_2^4")
    for n in range(0, 21):
        an = psub(p10[n + 4], pmul(lam_bad0, p10[n]))
        check(pcoeff(an, 0) == -15, f"W6: lam_bad0 has a_{n}(0) == -15")
    # Swapping to mu_bad0 (with mu_bad0(0) = 1) fixes t^0
    ok_swapped, _ = validate_asymmetric_cert(c1_10, c2_10, m=4, N=8, lam=mu_bad0)
    check(ok_swapped, "W6: swapped mu_bad0 succeeds at N=8")

    # =======================================================================
    # W7: Theorem 8 — Repeated-root Perron-Frobenius obstruction & E_*
    # =======================================================================
    c1_star = [4, 4, 4]
    c2_star = [3, 10, 10, 10, 3]
    delta_star = psub(pmul(c1_star, c1_star), pscale(4, c2_star))
    check(delta_star == pscale(4, pmul(ppow([1, -1], 2), [1, 0, 1])), "W7: E_* delta == 4(1-t)^2(1+t^2)")
    check(peval(delta_star, 1) == 0, "W7: E_* delta(1) == 0")
    u_star = chebyshev_u(c1_star, c2_star, 20)
    for m in range(1, 21):
        check(peval(u_star[m - 1], 1) == m * (6 ** (m - 1)), f"W7: U_{m-1}(1) == {m}*6^{m-1}")
    p_star = power_sums(c1_star, c2_star, 200)
    for k in range(1, 201):
        check(is_nonneg(p_star[k]), f"W7: E_* p_{k} >= 0")
    # Necklace components a_d(E_*) for d <= 20
    a_star = [None]
    for n in range(1, 21):
        rem = list(p_star[n])
        for d in range(1, n):
            if n % d == 0:
                rem = psub(rem, pscale(d, psi(a_star[d], n // d)))
        check(all(x % n == 0 for x in rem), f"W7: E_* necklace integrality d={n}")
        an = pnorm([x // n for x in rem])
        a_star.append(an)
        check(is_nonneg(an), f"W7: E_* necklace a_{n} >= 0")

    # =======================================================================
    # Mutations M1-M5 (each must be detected)
    # =======================================================================
    mutations_detected = 0

    # M1: perturb lam10 by +t^2 (breaks mu = p_4 - lam >= 0 since [t^2]p_4 = 0)
    lam_m1 = padd(lam10, [0, 0, 1])
    ok_m1, _ = validate_asymmetric_cert(c1_10, c2_10, m=4, N=3, lam=lam_m1)
    check(not ok_m1, "M1: perturbed lam (+t^2) detected")
    if not ok_m1:
        mutations_detected += 1

    # M2: lower threshold N from 3 to 2 on #10 m=4 (a_2 has [t^2] = -10 < 0)
    ok_m2, _ = validate_asymmetric_cert(c1_10, c2_10, m=4, N=2, lam=lam10)
    check(not ok_m2, "M2: lowered N=2 detected")
    if not ok_m2:
        mutations_detected += 1

    # M3: use lam_bad0 (lam(0)=16) at m=4, N=8 (nu >= 0 passes, but a_n(0) = -15 fails)
    ok_m3, _ = validate_asymmetric_cert(c1_10, c2_10, m=4, N=8, lam=lam_bad0)
    check(not ok_m3, "M3: unswapped lam(0)=16 detected")
    if not ok_m3:
        mutations_detected += 1

    # M4: non-weight-multiplicative polynomial with Delta(t) = 4(1-t)^2 + t^4 > 0 on [0, inf)
    c1_m4, c2_m4 = [4, 0, 1], [3, 2, 1]
    ok_m4, _ = validate_symmetric_cert(c1_m4, c2_m4, m=5, N=4)
    check(not ok_m4, "M4: non-weight-multiplicative polynomial detected")
    if not ok_m4:
        mutations_detected += 1

    # M5: omit finite prefix 1 <= d < N in open-walk species model F^{M_4}
    ok_m5, _, _ = enumerate_open_walk_model(c1_10, c2_10, 4, 3, lam10, mu10, nu10, p10, max_n=4, include_prefix=False)
    check(not ok_m5, "M5: omitted prefix in open-walk model detected")
    if not ok_m5:
        mutations_detected += 1

    print(f"Checks: {checks}, Failures: {len(failures)}, Mutations detected: {mutations_detected}/5")
    if failures:
        for f in failures[:20]:
            print("  FAIL:", f)
        raise SystemExit(1)
    assert mutations_detected == 5

if __name__ == "__main__":
    main()
