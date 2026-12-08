"""One-variable truncated power series over Q (lists of Fractions), enough for the
fibrewise-Mobius search: products, inverses, composition, rational powers."""
from fractions import Fraction as Fr
N = 16
def S(c): c = [Fr(x) for x in c]; return (c + [Fr(0)] * N)[:N]
ONE = S([1]); T = S([0, 1])
def add(a, b, s=1): return [x + s * y for x, y in zip(a, b)]
def sc(a, k): return [k * x for x in a]
def mul(a, b):
    r = [Fr(0)] * N
    for i, x in enumerate(a):
        if x:
            for j in range(N - i): r[i + j] += x * b[j]
    return r
def inv(a):
    assert a[0] != 0
    r = [Fr(0)] * N; r[0] = 1 / a[0]
    for n in range(1, N): r[n] = -sum(a[k] * r[n - k] for k in range(1, n + 1)) / a[0]
    return r
def div(a, b): return mul(a, inv(b))
def comp(a, b):
    assert b[0] == 0
    r = [Fr(0)] * N; p = ONE[:]
    for i in range(N):
        if a[i]: r = add(r, sc(p, a[i]))
        p = mul(p, b)
    return r
def pw(a, e):
    """a^e for a[0] = 1, e rational (binomial series)."""
    assert a[0] == 1
    u = add(a, ONE, -1); r = ONE[:]; t = ONE[:]; c = Fr(1)
    for k in range(1, N):
        c = c * (Fr(e) - k + 1) / k; t = mul(t, u); r = add(r, sc(t, c))
    return r
G = div(T, add(ONE, T, -1))          # g(t) = t/(1 - t)
