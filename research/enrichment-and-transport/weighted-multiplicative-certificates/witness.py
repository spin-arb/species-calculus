#!/usr/bin/env python3
"""Witness for library/laws/weighted-multiplicative-certificates.md.

Pure standard library, exact integer polynomial arithmetic in t.  Self-contained.
Polynomials in t are lists of integer coefficients, lowest degree first.

W1  Necklace lemma: tr A^n = sum_{d|n} d * psi^{n/d}(a_d) where a_d is the
    weighted count of primitive closed walks of length d up to rotation,
    checked by direct enumeration of closed walks on random small matrices.
W2  Necklace components of the ten survivors: #1 negative at d = 2, #10 at
    d = 4; the other eight non-negative for d <= 60.
W3  certificates over N[t] (3 x 3 for seven survivors, 4 x 4 for #4): characteristic
    polynomial x^(n-2) P_E(x) exactly
    and tr A^k = p_k for k <= 30, for the survivors that have one.
W4  Power sums p_k in N[t] for the two survivors without certificate, k <= 3000
    (finite evidence only).
W5  Real 2 x 2 bound for #1 and #10 (grid check of the inequality proved in
    the record; illustration, the proof is the record's).
W6  Root-series alphabet: E = prod_i (1 + (1 + theta_i t) s), theta_i the roots
    of x^3 - 5x^2 + 6x - 1: coefficients, irreducibility over Z[t] (Gauss),
    phi_E(m_lambda) in N[t] for every |lambda| <= 16, total positivity of the
    theta_i (sign changes of a Sturm-free count by interval evaluation).
W7  Example 8 model: ordered pairs (A, B), |A| >= |B|, decorated by a closed
    walk of length |A| - |B| of [[1 + t, 1], [1, 1]], weight t^|B| * walk;
    enumerated on [n], n <= 6, its orbit decomposition equals phi_E(m_lambda),
    and |F[n]|_w = (2 + t)^n.
Mutations (each must be detected): M1 perturbed certificate entry; M2 Adams
operation replaced by the identity in W1; M3 model with |A| > |B| only;
M4 a cubic whose theta has a negative conjugate (x^3 - 3x + 1 shifted);
M5 a survivor perturbed to fail.
"""
import itertools
import random
import sys
from fractions import Fraction

CHECKS = 0
FAIL = 0


def check(cond, msg):
    global CHECKS, FAIL
    CHECKS += 1
    if not cond:
        FAIL += 1
        print("FAIL:", msg)


# ---------- polynomial arithmetic in t ----------
def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])


def neg(a):
    return [-x for x in a]


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return trim(r)


def scal(c, a):
    return trim([c * x for x in a])


def psi(a, k):
    """Adams operation on Z[t] with monomial basis: t -> t^k."""
    if not a:
        return []
    r = [0] * (k * (len(a) - 1) + 1)
    for i, x in enumerate(a):
        r[i * k] = x
    return r


def nonneg(a):
    return all(x >= 0 for x in a)


def powsums(c1, c2, K):
    p = [[2], c1]
    for _ in range(2, K + 1):
        p.append(sub(mul(c1, p[-1]), mul(c2, p[-2])))
    return p


def necklace(p, N, adams=psi):
    """a_d from p_n = sum_{d|n} d * adams(a_d, n/d); returns dict, or None if a division fails."""
    a = {}
    for n in range(1, N + 1):
        s = p[n]
        for d in range(1, n):
            if n % d == 0:
                s = sub(s, scal(d, adams(a[d], n // d)))
        if any(x % n for x in s):
            return None
        a[n] = [x // n for x in s]
    return a


def matmul(A, B):
    n = len(A)
    R = [[[] for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            s = []
            for k in range(n):
                s = add(s, mul(A[i][k], B[k][j]))
            R[i][j] = s
    return R


def tr(A):
    s = []
    for i in range(len(A)):
        s = add(s, A[i][i])
    return s


def charpoly(A):
    """Faddeev-LeVerrier over Q[t]: returns [e_1, ..., e_n] with det(xI - A) = x^n - e1 x^{n-1} + e2 ... ."""
    n = len(A)
    pk = []
    M = A
    for k in range(1, n + 1):
        if k > 1:
            M = matmul(M, A)
        pk.append(tr(M))
    e = [[1]]
    for k in range(1, n + 1):
        s = []
        for i in range(1, k + 1):
            term = mul(e[k - i], pk[i - 1])
            s = add(s, term if i % 2 == 1 else neg(term))
        assert all(x % k == 0 for x in s)
        e.append([x // k for x in s])
    return e[1:]


SURV = [([1, 2, 1], [0, 0, 3]), ([2, 1, 1], [1, 0, 2]), ([2, 1, 2], [1, 0, 3]), ([2, 2, 1], [0, 3, 3]),
        ([2, 2, 1], [1, 0, 3]), ([2, 2, 1], [1, 1, 3]), ([3, 1, 1], [1, 0, 3]), ([3, 1, 1], [1, 1, 3]),
        ([3, 1, 1], [2, 0, 3]), ([3, 1, 1], [2, 1, 3])]

CERT = {
    2: [[[0, 0, 1], [1], [1]], [[0, 1], [1], []], [[0, 0, 0, 1], [1], [1, 1]]],
    3: [[[0, 0, 1], [1], [1]], [[0, 1], [1], []], [[0, 0, 0, 1, 1], [1, 0, 1], [1, 1, 1]]],
    5: [[[0, 0, 1], [1], [1]], [[0, 0, 0, 1], [1, 1], [1]], [[0, 1, 0, 1], [0, 1], [1, 1]]],
    6: [[[0, 1, 1], [0, 1], []], [[1, 0, 1], [1], [0, 1]], [[0, 1, 1], [1], [1, 1]]],
    7: [[[0, 0, 1], [1], [0, 1]], [[1, 0, 0, 1], [1, 1], [1, 1]], [[2], [], [2]]],
    8: [[[0, 1, 1], [0, 0, 1], [1]], [[], [1], [1]], [[0, 1], [1, 1], [2]]],
    9: [[[0, 0, 1], [1], [1]], [[0, 0, 0, 1], [1, 1], [1]], [[0, 2], [], [2]]],
    4: [[[], [1], [], [1]], [[], [0, 1], [0, 0, 0, 1], []], [[1], [1], [0, 1, 1], []], [[0, 1], [1], [], [2]]],
}


# ---------- W1: necklace lemma on random matrices ----------
def closed_walk_necklaces(A, L):
    """Weighted count (poly in t) of primitive closed walks of length L up to rotation, by enumeration.
    Each entry of A is a multiset of monomials: entry poly c_j t^j means c_j parallel edges of weight t^j."""
    n = len(A)
    edges = []  # (i, j, exponent, id)
    eid = 0
    for i in range(n):
        for j in range(n):
            for e, c in enumerate(A[i][j]):
                for _ in range(c):
                    edges.append((i, j, e, eid))
                    eid += 1
    out = {}
    from_v = {}
    for ed in edges:
        from_v.setdefault(ed[0], []).append(ed)

    def rec(path):
        if len(path) == L:
            if path[-1][1] == path[0][0]:
                ids = tuple(x[3] for x in path)
                rots = [ids[k:] + ids[:k] for k in range(L)]
                if len(set(rots)) == L and ids == min(rots):
                    w = sum(x[2] for x in path)
                    out[w] = out.get(w, 0) + 1
            return
        v = path[-1][1]
        for ed in from_v.get(v, []):
            rec(path + [ed])
    for ed in edges:
        rec([ed])
    if not out:
        return []
    r = [0] * (max(out) + 1)
    for w, c in out.items():
        r[w] = c
    return trim(r)


def W1(mutate=False):
    rng = random.Random(12)
    detected = False
    for trial in range(12):
        n = rng.choice([2, 3])
        A = [[trim([rng.choice([0, 0, 1, 1, 2]) for _ in range(rng.choice([1, 2]))]) for _ in range(n)] for _ in range(n)]
        N = 5 if n == 2 else 4
        p = [[n]]
        M = A
        for k in range(1, N + 1):
            if k > 1:
                M = matmul(M, A)
            p.append(tr(M))
        adams = (lambda a, k: a) if mutate else psi
        a = necklace(p, N, adams)
        for d in range(1, N + 1):
            direct = closed_walk_necklaces(A, d)
            ok = a is not None and a[d] == direct
            if mutate:
                detected |= not ok
            else:
                check(ok, "W1 necklace lemma trial %d d=%d" % (trial, d))
                check(nonneg(direct), "W1 necklaces non-negative")
    return detected


# ---------- W2: necklace components of the survivors ----------
def W2():
    for idx, (c1, c2) in enumerate(SURV, 1):
        p = powsums(c1, c2, 60)
        a = necklace(p, 60)
        check(a is not None, "W2 integrality survivor %d" % idx)
        firstneg = next((d for d in range(1, 61) if not nonneg(a[d])), None)
        if idx == 1:
            check(firstneg == 2 and a[2] == [0, 2, -1, 2], "W2 survivor 1 a_2 = 2t - t^2 + 2t^3")
        elif idx == 10:
            check(firstneg == 4 and a[4] == [3, 8, -1, 4, 2, 3, 1, 1], "W2 survivor 10 a_4")
        else:
            check(firstneg is None, "W2 survivor %d necklace components >= 0 to d=60" % idx)


# ---------- W3: 3x3 certificates ----------
def W3(mutate=False):
    detected = False
    for idx, A in CERT.items():
        c1, c2 = SURV[idx - 1]
        A = [[list(x) for x in row] for row in A]
        if mutate:
            A[0][1] = add(A[0][1], [0, 1])
        allnn = all(nonneg(x) for row in A for x in row)
        e = charpoly(A)
        ok = allnn and e[0] == c1 and e[1] == c2 and all(x == [] for x in e[2:])
        p = powsums(c1, c2, 30)
        M = A
        for k in range(1, 31):
            if k > 1:
                M = matmul(M, A)
            ok_k = tr(M) == p[k]
            if not mutate:
                check(ok_k, "W3 tr A^%d = p_%d, survivor %d" % (k, k, idx))
            ok = ok and ok_k
        if mutate:
            detected |= not ok
        else:
            check(allnn, "W3 entries in N[t], survivor %d" % idx)
            check(e[0] == c1 and e[1] == c2 and all(x == [] for x in e[2:]), "W3 charpoly x^(n-2) P_E, survivor %d" % idx)
    return detected


# ---------- W4: long power-sum evidence ----------
def W4(K=3000, which=(1, 10), mutate=False):
    res = {}
    for idx in which:
        c1, c2 = SURV[idx - 1]
        if mutate:
            c2 = add(c2, [0, 0, 1])
        a, b = [2], c1
        ok = nonneg(b)
        for _ in range(2, K + 1):
            a, b = b, sub(mul(c1, b), mul(c2, a))
            if not nonneg(b):
                ok = False
                break
        res[idx] = ok
        if not mutate:
            check(ok, "W4 p_k in N[t] for k <= %d, survivor %d" % (K, idx))
    return res


# ---------- W5: real 2x2 bound ----------
def W5():
    # survivor 1: [t^2](a d) <= 2 < 3 for a = x + y t + z t^2, d = c1 - a, coefficients in [0, c1]
    grid = [Fraction(i, 8) for i in range(9)]
    worst = max(x * (1 - z) + z * (1 - x) + y * (2 - y) for x in grid for y in [2 * g for g in grid] for z in grid)
    check(worst <= 2, "W5 survivor 1 bound")
    # survivor 10: x(3-x) >= 2 forces x in [1,2]; then [t^2](ad) <= 9/4 < 3
    worst = Fraction(0)
    for x in [1 + g for g in grid]:
        for y in grid:
            for z in grid:
                worst = max(worst, x * (1 - z) + y * (1 - y) + z * (3 - x))
    check(worst <= Fraction(9, 4), "W5 survivor 10 bound")


# ---------- W6: root-series alphabet, an irreducible genuinely weighted cubic ----------
def cubic_from_theta(minpoly_e):
    """E = prod (1 + (1 + theta_i t) s) where theta_i are roots of x^3 - e1 x^2 + e2 x - e3.
    Using e_k(1 + theta t) expanded through symmetric functions of theta."""
    e1, e2, e3 = minpoly_e
    # alpha_i = 1 + theta_i t
    # c1 = 3 + e1 t
    # c2 = sum_{i<j} (1 + th_i t)(1 + th_j t) = 3 + 2 e1 t + e2 t^2
    # c3 = prod (1 + th_i t) = 1 + e1 t + e2 t^2 + e3 t^3
    return [3, e1], [3, 2 * e1, e2], [1, e1, e2, e3]


def phi_m(c, lam):
    """phi_E(m_lambda) in Z[t] for E = 1 + c1 s + c2 s^2 + c3 s^3 (three roots), from power sums:
    m_lambda times the order of the symmetry group of lambda's parts is the sum over injective
    assignments of parts to roots, expanded by inclusion-exclusion over coincidences."""
    lam = [x for x in lam if x > 0]
    p = psums3(c, max(sum(lam), 1))
    if len(lam) == 0:
        return [1]
    if len(lam) > 3:
        return []
    if len(lam) == 1:
        return p[lam[0]]
    if len(lam) == 2:
        a, b = lam
        r = sub(mul(p[a], p[b]), p[a + b])
        return [x // 2 for x in r] if a == b else r
    a, b, cc = lam
    # sum over injective assignments of (a,b,cc) to 3 distinct variables:
    # p_a p_b p_c - p_{a+b} p_c - p_{a+c} p_b - p_{b+c} p_a + 2 p_{a+b+c}
    r = mul(mul(p[a], p[b]), p[cc])
    r = sub(r, mul(p[a + b], p[cc]))
    r = sub(r, mul(p[a + cc], p[b]))
    r = sub(r, mul(p[b + cc], p[a]))
    r = add(r, scal(2, p[a + b + cc]))
    # divide by the symmetry of lambda
    from collections import Counter
    sym = 1
    for v in Counter(lam).values():
        for k in range(2, v + 1):
            sym *= k
    assert all(x % sym == 0 for x in r)
    return [x // sym for x in r]


_PS_CACHE = {}


def psums3(c, K):
    key = (tuple(map(tuple, c)), K)
    if key in _PS_CACHE:
        return _PS_CACHE[key]
    c1, c2, c3 = c
    p = [[3], c1]
    # Newton: p_k = c1 p_{k-1} - c2 p_{k-2} + c3 p_{k-3} (k >= 4); p_2 = c1 p1 - 2 c2; p_3 = c1 p2 - c2 p1 + 3 c3
    p.append(sub(mul(c1, p[1]), scal(2, c2)))
    p.append(add(sub(mul(c1, p[2]), mul(c2, p[1])), scal(3, c3)))
    for k in range(4, 3 * K + 4):
        p.append(add(sub(mul(c1, p[k - 1]), mul(c2, p[k - 2])), mul(c3, p[k - 3])))
    _PS_CACHE[key] = p
    return p


def partitions_upto(n, maxparts=3):
    out = []

    def rec(rem, maxp, cur):
        if len(cur) > maxparts:
            return
        if rem == 0:
            out.append(list(cur))
            return
        for x in range(min(rem, maxp), 0, -1):
            rec(rem - x, x, cur + [x])
    for m in range(1, n + 1):
        rec(m, m, [])
    return out


def real_roots_positive(e, lo=0.0, hi=50.0):
    """All three roots of x^3 - e1 x^2 + e2 x - e3 real and positive: three sign changes on (0, hi)."""
    e1, e2, e3 = e
    f = lambda x: x ** 3 - e1 * x ** 2 + e2 * x - e3
    xs = [lo + (hi - lo) * i / 20000 for i in range(20001)]
    changes = sum(1 for u, v in zip(xs, xs[1:]) if f(u) == 0 or (f(u) < 0) != (f(v) < 0))
    return changes == 3 and f(0) < 0


def W6(mutate=False):
    # mutation: theta the roots of x^3 - 3x^2 - 3x + 1 = (x + 1)(x^2 - 4x + 1), one of them negative
    e = (5, 6, 1) if not mutate else (3, -3, -1)
    c = cubic_from_theta(e)
    ok_roots = real_roots_positive(e)
    ok_all = True
    for lam in partitions_upto(16):
        v = phi_m(c, lam)
        if not nonneg(v):
            ok_all = False
            break
    if mutate:
        return (not ok_roots) or (not ok_all)
    check(ok_roots, "W6 theta totally positive")
    check(c == ([3, 5], [3, 10, 6], [1, 5, 6, 1]), "W6 coefficients")
    check(ok_all, "W6 phi_E(m_lambda) in N[t], |lambda| <= 16")
    # irreducibility over Z[t]: a factor of a cubic in s over Z[t] would be linear, 1 + g s with g | c3.
    # c3 = 1 + 5t + 6t^2 + t^3 has no rational root (t = +-1: 13, 1-5+6-1 = 1), so (degree 3) it is irreducible
    # over Q, and its divisors in Z[t] are +-1, +-c3.  Test E(-1/g) != 0 for g in {1, -1, c3, -c3}.
    c3 = c[2]
    check(sum(c3) != 0 and sum(x * (-1) ** i for i, x in enumerate(c3)) != 0, "W6 c3 no root +-1")
    # E(-1) and E(1) as polynomials in t:
    for sgn in (1, -1):
        val = add(add(add([1], scal(-sgn, c[0])), c[1]), scal(-sgn, c[2]))
        check(val != [], "W6 no factor 1 %s s" % ("+" if sgn == 1 else "-"))
    # factor 1 + g s with g = +-c3 means E(-1/g) = 0, i.e. g^3 - c1 g^2 + c2 g - c3 = 0
    for sgn in (1, -1):
        g = scal(sgn, c3)
        val = sub(add(sub(mul(mul(g, g), g), mul(c[0], mul(g, g))), mul(c[1], g)), c3)
        check(val != [], "W6 no factor 1 + (%d)c3 s" % sgn)
    return None


# ---------- W7: Example 8 model ----------
def W7(mutate=False):
    T = [[[1, 1], [1]], [[1], [1]]]  # [[1+t, 1], [1, 1]]
    c1, c2 = [2, 1], [0, 1]
    detected = False
    for n in range(0, 7):
        U = list(range(n))
        # walks: tr T^k
        trk = {0: [1]}
        M = None
        for k in range(1, n + 1):
            M = T if k == 1 else matmul(M, T)
            trk[k] = tr(M)
        total = []
        by_type = {}
        for r in range(n + 1):
            for A in itertools.combinations(U, r):
                a, b = r, n - r
                if (a < b) or (mutate and a == b and n > 0):
                    continue
                w = mul([0] * b + [1], trk[a - b] if a > b else [1])
                total = add(total, w)
                by_type.setdefault((a, b), [])
                by_type[(a, b)] = add(by_type[(a, b)], w)
        # compare with phi_E(m_lambda) E_lambda: E_(a,b) has C(n,a) structures (ordered pairs), all of weight class phi(m)
        p = powsums(c1, c2, n + 1)
        ok = True
        for a in range(n, -1, -1):
            b = n - a
            if a < b:
                continue
            if a > b:
                phi = mul([0] * b + [1], p[a - b])
            else:
                phi = [0] * b + [1]
            from math import comb
            expected = scal(comb(n, a), phi)
            if by_type.get((a, b), []) != expected:
                ok = False
        ok = ok and total == _pow([2, 1], n)
        if mutate:
            detected |= not ok
        else:
            check(ok, "W7 model on [%d]" % n)
    return detected


def _pow(a, n):
    r = [1]
    for _ in range(n):
        r = mul(r, a)
    return r


def main():
    W1()
    W2()
    W3()
    W4()
    W5()
    W6()
    W7()
    muts = {
        "M1 perturbed certificate": W3(mutate=True),
        "M2 Adams operation = identity": W1(mutate=True),
        "M3 model drops |A| = |B|": W7(mutate=True),
        "M4 theta with a negative conjugate": W6(mutate=True),
        "M5 survivor perturbed (c2 + t^2)": not all(W4(K=60, which=(2, 5), mutate=True).values()),
    }
    for k, v in muts.items():
        print("mutation", k, "detected" if v else "NOT DETECTED")
        check(v, "mutation " + k)
    print("checks", CHECKS, "failures", FAIL)
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
