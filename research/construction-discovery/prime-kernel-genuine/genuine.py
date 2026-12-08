"""The genuine counterexample of the record (Theorem 2): an explicit molecular decomposition.

G = sum_n m0(n) X^n + sum_{j>=1, b>=1} m(j,b) X^j . (X^{qb} / <sigma_b>),
sigma_b a product of b disjoint q-cycles on the last qb points.
g_1 = 1, g_m = (q-1) * C^m * m!  (m >= 2), c(j,b) = binom(j+b, b) g_{j+b},
m(j,b) = q c(j,b) / (q-1),  m0(n) = g_n - sum_b c(n-qb, b) / (q-1)."""
from fractions import Fraction as Fr
from math import comb, factorial

def g_coef(q, m, C=2):
    return Fr(1) if m == 1 else Fr((q - 1) * C ** m * factorial(m))

def decomposition(q, N, C=2):
    """{(n, j, b): multiplicity} with b = 0 meaning the free X^n."""
    out = {}
    for n in range(1, N + 1):
        tot = Fr(0)
        for b in range(1, n // q + 1):
            j = n - q * b
            if j < 1: continue
            c = comb(j + b, b) * g_coef(q, j + b, C)
            out[(n, j, b)] = q * c / (q - 1); tot += c / (q - 1)
        out[(n, n, 0)] = g_coef(q, n, C) - tot
    return out

def cyclic_cycle_types(q, j, b):
    """Cycle types of the elements of <sigma_b> acting on j + qb points, computed from permutations."""
    n = j + q * b
    sigma = list(range(n))
    for t in range(b):
        base = j + q * t
        for i in range(q): sigma[base + i] = base + (i + 1) % q
    types = []; p = list(range(n))
    for _ in range(q):
        seen = [False] * n; ct = {}
        for s in range(n):
            if not seen[s]:
                L = 0; x = s
                while not seen[x]: seen[x] = True; x = p[x]; L += 1
                ct[L] = ct.get(L, 0) + 1
        types.append(ct)
        p = [sigma[x] for x in p]
    return types

def restriction(q, N, C=2):
    """Z_G restricted to x1 = z, xq = y, from the decomposition and the computed cycle types."""
    Z = {}
    for (n, j, b), m in decomposition(q, N, C).items():
        if b == 0:
            Z[(n, 0)] = Z.get((n, 0), 0) + m; continue
        types = cyclic_cycle_types(q, j, b)
        for ct in types:
            if set(ct) <= {1, q}:
                e = (ct.get(1, 0), ct.get(q, 0))
                Z[e] = Z.get(e, 0) + m * Fr(1, len(types))
    return {e: c for e, c in Z.items() if c}
