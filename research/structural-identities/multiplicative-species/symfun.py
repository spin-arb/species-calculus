"""Partitions, the matrix R (p_nu = sum_lambda R[nu][lambda] m_lambda), integer
polynomials with only positive real roots, and the species F_P.

F_P = sum over partitions lambda of m_lambda(alpha) E_lambda, alpha the roots of
P; computed here WITHOUT roots: p_k(alpha) by Newton's identities from P's
coefficients, then m_lambda(alpha) by solving prod_j p_{nu_j} =
sum_lambda R[nu][lambda] mu_lambda over the rationals.
"""
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial, prod


@lru_cache(None)
def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        return ((),)
    out = []
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            out.append((k,) + rest)
    return tuple(out)


def R(nu, lam):
    """Number of maps from the parts of nu (by position) to the positions of lam
    with the parts sent to position i summing to lam[i]: the coefficient of
    x^lam in p_nu, and the number of S_nu-fixed ordered set partitions of shape
    lam."""
    lam = list(lam)

    @lru_cache(None)
    def go(j, rem):
        if j == len(nu):
            return 1 if all(r == 0 for r in rem) else 0
        tot = 0
        for i in range(len(rem)):
            if rem[i] >= nu[j]:
                r = list(rem)
                r[i] -= nu[j]
                tot += go(j + 1, tuple(r))
        return tot
    return go(0, tuple(lam))


@lru_cache(None)
def Rmatrix(n):
    ps = partitions(n)
    return ps, [[R(nu, lam) for lam in ps] for nu in ps]


def solve(A, b):
    """Exact Gaussian elimination, A square invertible (lists of ints/Fractions)."""
    n = len(A)
    M = [[Fraction(x) for x in row] + [Fraction(bb)] for row, bb in zip(A, b)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


# ---- polynomials: coefficient lists e = [1, e1, e2, ..., er],
#      P(x) = x^r - e1 x^(r-1) + e2 x^(r-2) - ...
def power_sums(e, K):
    """p_1..p_K of the roots, by Newton's identities (integers)."""
    r = len(e) - 1
    E = lambda i: e[i] if i <= r else 0
    p = [0] * (K + 1)
    for k in range(1, K + 1):
        s = sum((-1) ** (i - 1) * E(i) * p[k - i] for i in range(1, k))
        s += (-1) ** (k - 1) * k * E(k)
        p[k] = s
    return p


def elem_from_power(p, r):
    e = [Fraction(1)]
    for k in range(1, r + 1):
        e.append(sum((-1) ** (i - 1) * e[k - i] * p[i] for i in range(1, k + 1)) / k)
    assert all(x.denominator == 1 for x in e), e
    return [int(x) for x in e]


def F_P(e, n):
    """dict partition -> multiplicity mu_lambda of E_lambda in degree n."""
    p = power_sums(e, n)
    ps, Rm = Rmatrix(n)
    rhs = [prod(p[j] for j in nu) for nu in ps]
    # rows nu: sum_lam R[nu][lam] mu[lam] = rhs[nu]
    mu = solve(Rm, rhs)
    return dict(zip(ps, mu))


# ---- exact real-root counting (Sturm) for integer polynomials -------------
def to_dense(e):
    """Coefficients of P from highest degree: [1, -e1, e2, -e3, ...]."""
    return [Fraction((-1) ** i * c) for i, c in enumerate(e)]


def pdiv(a, b):
    a = list(a)
    q = [Fraction(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and any(a):
        f = a[0] / b[0]
        q[len(q) - (len(a) - len(b)) - 1] = f
        for i in range(len(b)):
            a[i] -= f * b[i]
        a.pop(0)
    while a and a[0] == 0:
        a.pop(0)
    return q, a


def deriv(a):
    d = len(a) - 1
    return [c * (d - i) for i, c in enumerate(a[:-1])]


def gcd(a, b):
    while b and any(b):
        _, r = pdiv(a, b)
        a, b = b, r
    return [c / a[0] for c in a]


def evalp(a, x):
    v = Fraction(0)
    for c in a:
        v = v * x + c
    return v


def sign_changes(seq):
    s = [x for x in seq if x != 0]
    return sum(1 for u, v in zip(s, s[1:]) if (u > 0) != (v > 0))


def count_positive_roots_distinct(a):
    """Number of distinct real roots in (0, +inf) of a (squarefree assumed)."""
    seq = [a, deriv(a)]
    while len(seq[-1]) > 1 or (len(seq[-1]) == 1 and False):
        _, r = pdiv(seq[-2], seq[-1])
        if not r or not any(r):
            break
        seq.append([-c for c in r])
    at0 = sign_changes([evalp(q, Fraction(0)) for q in seq])
    atinf = sign_changes([q[0] for q in seq])
    return at0 - atinf


def all_roots_positive_real(e):
    a = to_dense(e)
    if len(a) == 1:
        return True
    if evalp(a, Fraction(0)) == 0:
        return False
    g = gcd(a, deriv(a))
    sf, _ = pdiv(a, g)
    return count_positive_roots_distinct(sf) == len(sf) - 1


def totally_positive_polys(trace):
    """All monic integer P with every root real and > 0 and root sum `trace`,
    as e-lists.  Bounds: Maclaurin, e_k <= C(r,k) (trace/r)^k, and AM-GM forces
    e_r >= 1, so r <= trace."""
    out = []
    for r in range(1, trace + 1):
        bnd = [comb(r, k) * Fraction(trace, r) ** k for k in range(r + 1)]

        def rec(k, e):
            if k > r:
                if all_roots_positive_real(e):
                    out.append(tuple(e))
                return
            for v in range(1, int(bnd[k]) + 1):
                rec(k + 1, e + [v])
        rec(2, [1, trace])
    if trace == 0:
        out.append((1,))
    return out


def poly_mul(e, f):
    a, b = to_dense(e), to_dense(f)
    c = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return tuple(int((-1) ** i * x) for i, x in enumerate(c))


def poly_tensor(e, f):
    """Polynomial whose roots are the pairwise products of the roots."""
    r, s = len(e) - 1, len(f) - 1
    K = r * s
    pe, pf = power_sums(e, K), power_sums(f, K)
    p = [0] + [pe[k] * pf[k] for k in range(1, K + 1)]
    return tuple(elem_from_power(p, K))


def is_reducible(e, smaller):
    a = to_dense(e)
    for f in smaller:
        b = to_dense(f)
        if 1 < len(b) < len(a):
            _, r = pdiv(a, b)
            if not r or not any(r):
                return True
    return False


def name(e):
    """Readable name of P."""
    r = len(e) - 1
    terms = []
    for i, c in enumerate(to_dense(e)):
        c = int(c)
        d = r - i
        if c == 0:
            continue
        mon = "" if d == 0 else ("x" if d == 1 else f"x^{d}")
        coef = str(abs(c)) if (abs(c) != 1 or d == 0) else ""
        terms.append(("-" if c < 0 else "+") + coef + mon)
    s = "".join(terms)
    return s[1:] if s.startswith("+") else s
