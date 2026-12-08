"""Cycle-index formal maps and vector fields for species substitution,
restricted to a divisor-closed set D of cycle lengths.

A function of the cycle-index variables x_d (d in D) is a dict
{exponent tuple aligned with D: Fraction}, truncated at size
sum_d d*e_d <= N.  Z_{F o G} = Z_F(Phi_G) with Phi_G[d] = psi_d Z_G,
psi_d: x_j -> x_{jd} (0 when jd is not in D).  bll-2013 Theorem 2.15 c
(p. 39) for the plethystic formula.
"""
from fractions import Fraction as Fr
from math import factorial, gcd
from itertools import product as iprod

def divisors(m): return [d for d in range(1, m + 1) if m % d == 0]
def totient(n): return sum(1 for i in range(1, n + 1) if gcd(i, n) == 1)

class Ring:
    def __init__(self, D, N):
        self.D = tuple(sorted(D)); self.N = N; self.n = len(self.D)
        self.ix = {d: i for i, d in enumerate(self.D)}
        assert self.D[0] == 1 and all(e in self.ix for d in self.D for e in divisors(d)), 'D must be divisor-closed'
    def wt(self, e): return sum(d * k for d, k in zip(self.D, e))
    def one(self): return {(0,) * self.n: Fr(1)}
    def var(self, d):
        if d not in self.ix: return {}
        e = [0] * self.n; e[self.ix[d]] = 1; return {tuple(e): Fr(1)}
    def clean(self, A): return {k: c for k, c in A.items() if c and self.wt(k) <= self.N}
    def add(self, A, B, s=1):
        r = dict(A)
        for k, c in B.items(): r[k] = r.get(k, 0) + s * c
        return self.clean(r)
    def scale(self, A, c): return {k: c * v for k, v in A.items() if c * v}
    def mul(self, A, B):
        r = {}; N = self.N
        Bw = [(k, c, self.wt(k)) for k, c in B.items()]
        for k1, c1 in A.items():
            w1 = self.wt(k1)
            for k2, c2, w2 in Bw:
                if w1 + w2 <= N:
                    k = tuple(a + b for a, b in zip(k1, k2)); r[k] = r.get(k, 0) + c1 * c2
        return {k: c for k, c in r.items() if c}
    def pw(self, A, e, cache):
        key = (id(A), e)
        if key not in cache:
            cache[key] = self.one() if e == 0 else self.mul(self.pw(A, e - 1, cache), A)
        return cache[key]
    def subst(self, A, comps):
        """A(comps): comps[i] substituted for x_{D[i]}; comps without constant term."""
        cache = {}; r = {}
        for e, c in A.items():
            t = self.one()
            for i, k in enumerate(e):
                if k: t = self.mul(t, self.pw(comps[i], k, cache))
            for kk, v in t.items(): r[kk] = r.get(kk, 0) + c * v
        return self.clean(r)
    def d(self, A, d):
        i = self.ix[d]; r = {}
        for e, c in A.items():
            if e[i]:
                k = list(e); k[i] -= 1; r[tuple(k)] = r.get(tuple(k), 0) + e[i] * c
        return r
    def field(self, comps, A):
        r = {}
        for i, dd in enumerate(self.D):
            if comps[i]: r = self.add(r, self.mul(comps[i], self.d(A, dd)))
        return r
    def psi(self, A, d):
        """x_j -> x_{jd}, zero when jd not in D."""
        r = {}
        for e, c in A.items():
            k = [0] * self.n; ok = True
            for j, ej in zip(self.D, e):
                if ej:
                    if j * d not in self.ix: ok = False; break
                    k[self.ix[j * d]] += ej
            if ok:
                k = tuple(k); r[k] = r.get(k, 0) + c
        return self.clean(r)
    def phi_map(self, ZG):
        return [self.psi(ZG, d) for d in self.D]
    def log_map(self, P):
        out = []
        for d in self.D:
            u = self.var(d); L = {}
            for j in range(1, self.N + 2):
                u = self.add(self.subst(u, P), u, -1)
                if not u: break
                L = self.add(L, self.scale(u, Fr((-1) ** (j + 1), j)))
            out.append(L)
        return out
    def exp_field(self, comps, t=1):
        out = []
        for d in self.D:
            u = self.var(d); r = dict(u)
            for j in range(1, self.N + 2):
                u = self.field(comps, u)
                if not u: break
                r = self.add(r, self.scale(u, Fr(t) ** j / factorial(j)))
            out.append(r)
        return out

    # ---- cycle indices of basic species (restricted to D, truncated)
    def Z_E(self, n):
        """Z_{E_n}: coefficient of t^n in exp(sum x_k t^k / k)."""
        # recursive: n Z_n = sum_{k=1}^n x_k Z_{n-k}
        Zs = [self.one()]
        for m in range(1, n + 1):
            r = {}
            for k in range(1, m + 1):
                if k in self.ix: r = self.add(r, self.mul(self.var(k), Zs[m - k]))
            Zs.append(self.scale(r, Fr(1, m)))
        return Zs[n]
    def Z_C(self, n):
        r = {}
        for d in divisors(n):
            if d in self.ix:
                t = self.one()
                for _ in range(n // d): t = self.mul(t, self.var(d))
                r = self.add(r, self.scale(t, Fr(totient(d), n)))
        return r
    def Z_Xn(self, n):
        t = self.one()
        for _ in range(n): t = self.mul(t, self.var(1))
        return t
    def Z_Lplus(self):
        r = {}
        for n in range(1, self.N + 1): r = self.add(r, self.Z_Xn(n))
        return r

def species(R, terms):
    """terms: list of (coef, kind, n) with kind in 'X','E','C','L+' or a product list."""
    r = {}
    for c, spec in terms:
        z = R.one()
        for kind, n in spec:
            f = {'X': R.Z_Xn, 'E': R.Z_E, 'C': R.Z_C}[kind](n) if kind != 'L+' else R.Z_Lplus()
            z = R.mul(z, f)
        r = R.add(r, R.scale(z, Fr(c)))
    return r

def exp_part(R, A):
    """restriction to x_1 only (the exponential series)."""
    return {e[0]: c for e, c in A.items() if all(k == 0 for k in e[1:])}
