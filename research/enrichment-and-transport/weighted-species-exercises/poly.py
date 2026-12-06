"""Minimal exact multivariate polynomials (Fraction coefficients) and truncated series helpers.

Used only by witness.py in this directory. A monomial is a sorted tuple of (variable, exponent) pairs.
Series truncation is by a weighted degree: variable 'x' has degree 1, 'x<i>' has degree i, every other
variable (weight parameters such as t, a, s, l) has degree 0.
"""
from fractions import Fraction
from math import factorial
import re


def _mono_mul(m1, m2):
    d = dict(m1)
    for v, e in m2:
        d[v] = d.get(v, 0) + e
    return tuple(sorted((v, e) for v, e in d.items() if e))


_XI = re.compile(r'^x(\d+)$')


def vdeg(v):
    if v == 'x':
        return 1
    m = _XI.match(v)
    return int(m[1]) if m else 0


def mdeg(m):
    return sum(vdeg(v) * e for v, e in m)


class P:
    __slots__ = ('c',)

    def __init__(self, c=None):
        self.c = {}
        if c:
            for m, a in c.items():
                if a:
                    self.c[m] = Fraction(a)

    @staticmethod
    def const(a):
        return P({(): Fraction(a)})

    @staticmethod
    def var(v, e=1):
        return P({((v, e),): 1})

    def _coerce(o):
        return o if isinstance(o, P) else P.const(o)

    def __add__(self, o):
        o = P._coerce(o)
        r = dict(self.c)
        for m, a in o.c.items():
            r[m] = r.get(m, 0) + a
        return P(r)

    __radd__ = __add__

    def __neg__(self):
        return P({m: -a for m, a in self.c.items()})

    def __sub__(self, o):
        return self + (-P._coerce(o))

    def __rsub__(self, o):
        return P._coerce(o) - self

    def mul(self, o, N=None):
        o = P._coerce(o)
        r = {}
        for m1, a1 in self.c.items():
            d1 = mdeg(m1) if N is not None else 0
            for m2, a2 in o.c.items():
                if N is not None and d1 + mdeg(m2) > N:
                    continue
                m = _mono_mul(m1, m2)
                r[m] = r.get(m, 0) + a1 * a2
        return P(r)

    def __mul__(self, o):
        return self.mul(o)

    __rmul__ = __mul__

    def __pow__(self, k):
        r = P.const(1)
        for _ in range(k):
            r = r * self
        return r

    def __eq__(self, o):
        return (self - P._coerce(o)).c == {}

    def __hash__(self):
        return hash(tuple(sorted(self.c.items())))

    def trunc(self, N):
        return P({m: a for m, a in self.c.items() if mdeg(m) <= N})

    def subs(self, v, val):
        """Substitute variable v by a polynomial val."""
        val = P._coerce(val)
        r = P()
        for m, a in self.c.items():
            e = dict(m).get(v, 0)
            rest = P({tuple((w, f) for w, f in m if w != v): a})
            r = r + rest * (val ** e)
        return r

    def diff(self, v):
        r = {}
        for m, a in self.c.items():
            d = dict(m)
            e = d.get(v, 0)
            if e:
                d[v] = e - 1
                mm = tuple(sorted((w, f) for w, f in d.items() if f))
                r[mm] = r.get(mm, 0) + a * e
        return P(r)

    def coeff(self, v, e):
        """Coefficient of v**e, as a polynomial in the other variables."""
        r = {}
        for m, a in self.c.items():
            if dict(m).get(v, 0) == e:
                mm = tuple((w, f) for w, f in m if w != v)
                r[mm] = r.get(mm, 0) + a
        return P(r)

    def coeff_mono(self, xmono):
        """Coefficient of an x-monomial (dict var->exp, all x-type variables), as a poly in parameters."""
        r = {}
        for m, a in self.c.items():
            xs = {w: f for w, f in m if vdeg(w)}
            if xs == xmono:
                mm = tuple((w, f) for w, f in m if not vdeg(w))
                r[mm] = r.get(mm, 0) + a
        return P(r)

    def __repr__(self):
        if not self.c:
            return '0'
        return ' + '.join(f"{a}*{'*'.join(f'{v}^{e}' for v, e in m) or '1'}" for m, a in sorted(self.c.items()))


def sexp(Q, N):
    """exp of a series with zero constant term, truncated at weighted degree N."""
    assert Q.coeff_mono({}).c.get((), 0) == 0 or all(mdeg(m) > 0 for m in Q.c), 'needs zero x-constant term'
    r = P.const(1)
    term = P.const(1)
    for k in range(1, N + 1):
        term = term.mul(Q, N) * Fraction(1, k)
        r = r + term
    return r.trunc(N)


def slog1m_inv(Q, N):
    """log(1/(1-Q)) = sum_{m>=1} Q^m/m for Q of positive degree."""
    r = P()
    term = P.const(1)
    for m in range(1, N + 1):
        term = term.mul(Q, N)
        r = r + term * Fraction(1, m)
    return r.trunc(N)


def spow_inv1m(Q, nu, N):
    """(1/(1-Q))^nu for a polynomial exponent nu: exp(nu * log(1/(1-Q)))."""
    return sexp(slog1m_inv(Q, N).mul(nu, N), N)


def psi(Q, k, params):
    """Adams operation: raise each listed weight parameter to the k-th power, x_i -> x_{ik}, x -> x^k."""
    r = {}
    for m, a in Q.c.items():
        mm = []
        for v, e in m:
            if v in params:
                mm.append((v, e * k))
            elif v == 'x':
                mm.append(('x', e * k))
            elif _XI.match(v):
                mm.append((f'x{int(_XI.match(v)[1]) * k}', e))
            else:
                mm.append((v, e))
        key = tuple(sorted(mm))
        r[key] = r.get(key, 0) + a
    return P(r)


def rising(a, n):
    r = P.const(1)
    for i in range(n):
        r = r * (a + i)
    return r


def binom(n, k):
    return factorial(n) // (factorial(k) * factorial(n - k)) if 0 <= k <= n else 0
