"""Square-root singularities of R-enriched trees and the dissymmetry cancellation.

For a species R (here one of a small zoo), planted R-enriched trees B = X.R'(B)
and free R-enriched trees A_R = X.R(B) + E2(B) - B^2 (library/laws/
dissymmetry-trees.md section 5).  This module gives

  unlabelled(name, N)   exact integer type series B~, (X.R(B))~, E2(B)~, (B.B)~, A~
                        to order N, by direct recurrences (no polya.py);
  labelled(name, N)     the exponential series b_n/n!, ..., a_n/n! as Decimals;
  psi_b1_unlabelled     d Psi/d b1 along the solution, as an exact series;
  characteristic(name)  (rho, beta) solving G = w, G_w = 1 at 60 digits, with
                        the jet of G at that point, gamma, kappa and the
                        predicted constants of B, A^., A (labelled or not).

Standard library only.  MUT holds names of deliberately wrong rules (witness).
"""
from decimal import Decimal as D, getcontext
from math import gcd
from fractions import Fraction

MUT = set()
PREC = 60

def phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)

# ---------------------------------------------------------------- zoo
# Each R is given by its cycle index as a function of power sums (series or jets)
# through the operations of a ring object; R' likewise.  'periodic'/'linear' are
# the boundary cases.  Plane trees: R = 1 + C (cyclic order at each vertex).
ZOO = ["E", "E<=3", "E<=4", "1+C", "L", "X+E3", "X+E2"]
KIND = {"E": "sqrt", "E<=3": "sqrt", "E<=4": "sqrt", "1+C": "sqrt", "L": "sqrt",
        "X+E3": "periodic", "X+E2": "linear"}

def Rprime_of(name):
    return {"E": "E", "E<=3": "E<=2", "E<=4": "E<=3", "1+C": "L", "L": "L^2",
            "X+E3": "1+E2", "X+E2": "1+X"}[name]

# ---------------------------------------------------------------- exact integer series
def div(t, n):
    """exact division: integers must divide (asserted); Decimals divide."""
    if isinstance(t, int):
        assert t % n == 0, (t, n)
        return t // n
    return t / n

def mul(a, b, N):
    out = [a[0] * 0] * (N + 1)
    for i, x in enumerate(a):
        if x == 0 or i > N: continue
        for j in range(0, N + 1 - i):
            y = b[j]
            if y: out[i + j] += x * y
    return out

def dilate(a, k, N):
    out = [a[0] * 0] * (N + 1)
    for i in range(0, N // k + 1):
        out[i * k] = a[i]
    return out

def add(*ss):
    N = len(ss[0]) - 1
    return [sum((s[i] for s in ss), ss[0][0] * 0) for i in range(N + 1)]

def scale(c, a):
    return [c * x for x in a]

def exp_int(a, N):
    """exp of an integer-coefficient series with a[0] = 0 whose exp has integer
    coefficients; n e_n = sum k a_k e_{n-k} (exact division asserted)."""
    e = [0] * (N + 1); e[0] = 1
    for n in range(1, N + 1):
        s = sum(k * a[k] * e[n - k] for k in range(1, n + 1) if a[k])
        assert s % n == 0
        e[n] = s // n
    return e

def inv1m(a, N):
    """1/(1 - a), a[0] = 0."""
    z = a[0] * 0
    l = [z] * (N + 1); l[0] = z + 1
    for m in range(1, N + 1):
        l[m] = sum((a[j] * l[m - j] for j in range(1, m + 1) if a[j]), z)
    return l

def pE_k(p, k, N):
    """Z_{E_k}(p1, p2, ...) for k <= 4, p[j] the series of power sum j."""
    one = [p[1][0] * 0 + 1] + [p[1][0] * 0] * N
    if k == 0: return one
    if k == 1: return p[1]
    p1, p2 = p[1], p[2]
    if k == 2:
        return [div(x, 2) for x in add(mul(p1, p1, N), p2)]
    p3 = p[3]
    p11 = mul(p1, p1, N)
    if k == 3:
        s = add(mul(p11, p1, N), scale(3, mul(p1, p2, N)), scale(2, p3))
        return [div(x, 6) for x in s]
    p4 = p[4]
    s = add(mul(p11, p11, N), scale(6, mul(p11, p2, N)), scale(3, mul(p2, p2, N)),
            scale(8, mul(p1, p3, N)), scale(6, p4))
    return [div(x, 24) for x in s]

def power_sums(b, N, labelled=False):
    """p_k = b(x^k); for labelled (exponential) series every p_k, k >= 2, is 0,
    since F(x) = Z_F(x, 0, 0, ...)."""
    z = b[0] * 0
    return {k: (dilate(b, k, N) if (k == 1 or not labelled) else [z] * (N + 1)) for k in range(1, 5)}

def Z_apply(spec, b, N, labelled=False):
    """Phi_spec(b) = Z_spec(b(x), b(x^2), ...) (types; exact integers) or, labelled,
    Z_spec(b(x), 0, 0, ...) (exponential series; Decimals)."""
    p = power_sums(b, N, labelled)
    z = b[0] * 0
    one = [z + 1] + [z] * N
    if spec == "E":
        # n e_n = sum_m s_m e_{n-m},  s_m = sum_{d|m} d b_d  (labelled: d = m only)
        s = [z] * (N + 1)
        for d in range(1, N + 1):
            if b[d]:
                for m in range(d, N + 1 if not labelled else d + 1, d): s[m] += d * b[d]
        e = [z] * (N + 1); e[0] = z + 1
        for n in range(1, N + 1):
            t = sum((s[m] * e[n - m] for m in range(1, n + 1) if s[m]), z)
            e[n] = div(t, n)
        return e
    if spec.startswith("E<="):
        k = int(spec[3:])
        return add(*[pE_k(p, j, N) for j in range(0, k + 1)])
    if spec == "L":
        return inv1m(b, N)
    if spec == "L^2":
        l = inv1m(b, N); return mul(l, l, N)
    if spec == "C":
        # n c_n = sum_{d|n} phi(d) rho_{n/d},  rho = x b'/(1-b)
        l = inv1m(b, N)
        xb1 = [i * b[i] for i in range(N + 1)]
        rho = mul(xb1, l, N)
        c = [z] * (N + 1)
        for n in range(1, N + 1):
            t = sum((phi(d) * rho[n // d] for d in range(1, n + 1 if not labelled else 2) if n % d == 0), z)
            c[n] = div(t, n)
        return c
    if spec == "1+C":
        return add(one, Z_apply("C", b, N, labelled))
    if spec == "1+E2":
        return add(one, pE_k(p, 2, N))
    if spec == "1+X":
        return add(one, b)
    if spec == "X+E3":
        return add(b, pE_k(p, 3, N))
    if spec == "X+E2":
        return add(b, pE_k(p, 2, N))
    raise ValueError(spec)

def shift(a):            # multiply by x
    return [a[0] * 0] + a[:-1]

def series_B(name, N, labelled=False, exact=False):
    """B~ = x Z_{R'}(B~(x), B~(x^2), ...), solved order by order: b_{n+1} = [x^n] Z_{R'}(b),
    which involves b_1..b_n only.  Monomials in power sums are kept as running arrays."""
    Rp = name if "planted-R" in MUT else Rprime_of(name)
    z = (Fraction(0) if exact else D(0)) if labelled else 0
    b = [z] * (N + 1)
    p1p1 = [z] * (N + 1); p1p1p1 = [z] * (N + 1); p1p2 = [z] * (N + 1)
    l = [z] * (N + 1); q = [z] * (N + 1); e = [z] * (N + 1); s = [z] * (N + 1)
    def p(k, n):
        if labelled and k >= 2: return z
        return b[n // k] if n % k == 0 else z
    for n in range(0, N):
        # update running monomials at order n (they use b_1..b_n)
        if n >= 1:
            for m in range(n, (N + 1) if not labelled else n + 1, n): s[m] += n * b[n]   # s_m = sum_{d|m} d b_d
        p1p1[n] = sum((b[i] * b[n - i] for i in range(1, n)), z)
        p1p1p1[n] = sum((b[i] * p1p1[n - i] for i in range(1, n)), z)
        p1p2[n] = sum((b[i] * p(2, n - i) for i in range(1, n)), z)
        l[n] = z + 1 if n == 0 else sum((b[j] * l[n - j] for j in range(1, n + 1)), z)
        q[n] = sum((l[i] * l[n - i] for i in range(0, n + 1)), z)
        if n == 0: e[0] = z + 1
        else: e[n] = div(sum((s[m] * e[n - m] for m in range(1, n + 1)), z), n)
        one = z + (1 if n == 0 else 0)
        E2 = div(p1p1[n] + p(2, n), 2)
        E3 = div(p1p1p1[n] + 3 * p1p2[n] + 2 * p(3, n), 6)
        if Rp == "E": v = e[n]
        elif Rp == "E<=2": v = one + b[n] + E2
        elif Rp == "E<=3": v = one + b[n] + E2 + E3
        elif Rp == "L": v = l[n]
        elif Rp == "L^2": v = q[n]
        elif Rp == "1+E2": v = one + E2
        elif Rp == "1+X": v = one + b[n]
        elif Rp == "E<=4": raise ValueError("E<=4 as R' not in the zoo")
        else: raise ValueError(Rp)
        b[n + 1] = v
    return b

def series(name, N, labelled=False, exact=False):
    """Type series (exact integers) or, labelled, exponential series (Decimals) of
    B, X.R(B), E2(B), B.B and A_R = X.R(B) + E2(B) - B.B."""
    b = series_B(name, N, labelled, exact)
    xr = shift(Z_apply(name, b, N, labelled))
    e2 = pE_k(power_sums(b, N, labelled), 2, N)
    bb = mul(b, b, N)
    if "half-square" in MUT:
        a = [xr[i] + e2[i] - div(bb[i], 2) for i in range(N + 1)]
    else:
        a = [xr[i] + e2[i] - bb[i] for i in range(N + 1)]
    return {"B": b, "XR": xr, "E2": e2, "BB": bb, "A": a}

def unlabelled(name, N): return series(name, N, False)
def labelled(name, N): return series(name, N, True)
def unlabelled_B(name, N): return series_B(name, N, False)

def psi_b1(name, N, labelled=False):
    """d Psi_R / d b1 = x Z_{R'}(b) - b1 at b_k = B~(x^k), as an exact series.
    Under MUT 'half-square' Psi carries -b1^2/2, whose b1-derivative is x Z_{R'} - 0."""
    b = series_B(name, N, labelled, exact=True)
    g = shift(Z_apply(Rprime_of(name), b, N, labelled))
    if "half-square" in MUT:
        return g[:]                      # d/db1 [x Z_R + (b1^2+b2)/2 - b1^2/2] = x Z_R'
    return [g[i] - b[i] for i in range(N + 1)]

# ---------------------------------------------------------------- jets (order 3 in dx, dw)
ORD = 3
class Jet:
    """Truncated bivariate Taylor polynomial sum c[i,j] dx^i dw^j, i + j <= ORD."""
    __slots__ = ("c",)
    def __init__(self, c=None): self.c = dict(c or {})
    @staticmethod
    def const(v): return Jet({(0, 0): D(v)})
    def __add__(self, o):
        o = o if isinstance(o, Jet) else Jet.const(o)
        c = dict(self.c)
        for k, v in o.c.items(): c[k] = c.get(k, D(0)) + v
        return Jet(c)
    __radd__ = __add__
    def __neg__(self): return Jet({k: -v for k, v in self.c.items()})
    def __sub__(self, o): return self + (-(o if isinstance(o, Jet) else Jet.const(o)))
    def __rsub__(self, o): return Jet.const(o) - self
    def __mul__(self, o):
        if not isinstance(o, Jet): return Jet({k: v * D(o) for k, v in self.c.items()})
        c = {}
        for (i, j), v in self.c.items():
            for (k, l), w in o.c.items():
                if i + j + k + l <= ORD: c[(i + k, j + l)] = c.get((i + k, j + l), D(0)) + v * w
        return Jet(c)
    __rmul__ = __mul__
    def __truediv__(self, o): return self * (D(1) / D(o))
    def __pow__(self, n):
        r = Jet.const(1)
        for _ in range(n): r = r * self
        return r
    def v(self, i=0, j=0): return self.c.get((i, j), D(0))
    def split(self):
        h = Jet(self.c); h.c.pop((0, 0), None); return self.v(), h
    def exp(self):
        u0, h = self.split(); s = Jet.const(1); t = Jet.const(1)
        for k in range(1, ORD + 1): t = t * h / k; s = s + t
        return s * u0.exp()
    def inv1m(self):               # 1/(1 - u)
        u0, h = self.split(); c = D(1) / (1 - u0); s = Jet.const(1); t = Jet.const(1)
        for _ in range(1, ORD + 1): t = t * h * c; s = s + t
        return s * c
    def log1m_inv(self):           # log 1/(1 - u)
        u0, h = self.split(); c = D(1) / (1 - u0); s = Jet.const(-(1 - u0).ln()); t = Jet.const(1)
        for k in range(1, ORD + 1): t = t * h * c; s = s + t / k
        return s

def jet_series_at(b, y):
    """b(y) for a Jet y in dx only, from the coefficient list b (tail bounded by caller)."""
    y0, h = y.split()
    ders = []
    for j in range(ORD + 1):        # b^{(j)}(y0)/j!
        tot = D(0); yp = D(1)
        # sum_n C(n, j) b_n y0^(n-j)
        yp = y0 ** j if j else D(1)
        eps = D(10) ** (-(getcontext().prec + 5))
        for n in range(j, len(b)):
            if b[n]:
                term = D(comb(n, j)) * D(b[n]) * (y0 ** (n - j))
                tot += term
                if n > 20 and term < eps * (abs(tot) + 1): break
        ders.append(tot)
    r = Jet.const(ders[0]); t = Jet.const(1)
    for j in range(1, ORD + 1): t = t * h; r = r + t * ders[j]
    return r

from math import comb

def Zjet(spec, p, labelled):
    """Z_spec at power-sum jets p[k] (k >= 1; p[k] = 0 for k >= 2 if labelled)."""
    P = lambda k: p[k] if (k == 1 or not labelled) else Jet.const(0)
    if spec == "E":
        s = p[1]
        if not labelled:
            for k in range(2, len(p)): s = s + p[k] / k
        return s.exp()
    def Ek(k):
        if k == 0: return Jet.const(1)
        if k == 1: return P(1)
        if k == 2: return (P(1) ** 2 + P(2)) / 2
        if k == 3: return (P(1) ** 3 + 3 * P(1) * P(2) + 2 * P(3)) / 6
        if k == 4: return (P(1) ** 4 + 6 * P(1) ** 2 * P(2) + 3 * P(2) ** 2 + 8 * P(1) * P(3) + 6 * P(4)) / 24
    if spec.startswith("E<="):
        s = Jet.const(0)
        for j in range(int(spec[3:]) + 1): s = s + Ek(j)
        return s
    if spec == "L": return P(1).inv1m()
    if spec == "L^2": return P(1).inv1m() ** 2
    if spec == "1+E2": return 1 + Ek(2)
    if spec == "1+X": return 1 + P(1)
    if spec == "C":
        s = P(1).log1m_inv()
        if not labelled:
            for k in range(2, len(p)): s = s + p[k].log1m_inv() * D(phi(k)) / k
        return s
    if spec == "1+C": return 1 + Zjet("C", p, labelled)
    if spec == "X+E3": return P(1) + Ek(3)
    if spec == "X+E2": return P(1) + Ek(2)
    raise ValueError(spec)

def Gjet(name, b, x0, w0, labelled, K):
    """G(x, w) = x Z_{R'}(w, B(x^2), ..., B(x^K)) as a jet at (x0, w0)."""
    X = Jet({(0, 0): D(x0), (1, 0): D(1)})
    W = Jet({(0, 0): D(w0), (0, 1): D(1)})
    p = [None, W]
    if not labelled and "labelled-G" not in MUT:
        for k in range(2, K + 1): p.append(jet_series_at(b, X ** k))
    else:
        for k in range(2, K + 1): p.append(Jet.const(0))
    return X * Zjet(Rprime_of(name), p, labelled or "labelled-G" in MUT)

def characteristic(name, labelled=False, N=400, K=None, digits=PREC):
    """Solve G(r, s) = s, G_w(r, s) = 1 by Newton; return a dict of constants.
    b: exact type series to order N (unlabelled), used for B(x^k), k >= 2."""
    getcontext().prec = digits + 20
    b = unlabelled_B(name, N) if not labelled else None
    if K is None: K = 2 if labelled else 260
    # start: ratio estimate from an exact or Decimal series
    ser = series_B(name, 120, labelled)
    n = 119 if ser[119] else 118
    nn = n - 2 if KIND[name] == "periodic" else n - 1
    x = (ser[nn] / ser[n]) ** (D(1) / (n - nn)) if labelled else (D(ser[nn]) / D(ser[n])) ** (D(1) / (n - nn))
    w = sum((D(ser[i]) * x ** i for i in range(len(ser))), D(0))
    for it in range(200):
        g = Gjet(name, b, x, w, labelled, K)
        F1, F2 = g.v() - w, g.v(0, 1) - 1
        a11, a12 = g.v(1, 0), g.v(0, 1) - 1
        a21, a22 = g.v(1, 1), 2 * g.v(0, 2)
        det = a11 * a22 - a12 * a21
        dx = (F1 * a22 - a12 * F2) / det
        dw = (a11 * F2 - a21 * F1) / det
        x, w = x - dx, w - dw
        if abs(dx) + abs(dw) < D(10) ** (-(digits + 5)): break
    g = Gjet(name, b, x, w, labelled, K)
    Gx, Gww = g.v(1, 0), 2 * g.v(0, 2)
    gamma = (2 * x * Gx / Gww).sqrt()
    kappa = x * Gx
    if "kappa-one" in MUT: kappa = w if not labelled else w
    pi = D("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899")
    KB = gamma / (2 * pi.sqrt())
    KA = kappa * KB
    if "gamma-half" in MUT: KA = kappa * KB * 2 / 3
    res = {"rho": x, "beta": w, "Gx": Gx, "Gww": Gww, "gamma": gamma, "kappa": kappa,
           "KB": KB, "KAdot": w * KB, "KA": KA,
           "res1": abs(g.v() - w), "res2": abs(g.v(0, 1) - 1), "iters": it, "K": K, "N": N}
    if not labelled:
        # rigorous tail bounds: b_n rho^n <= beta (positive coefficients, B(rho) = beta),
        # so for y <= rho^2, sum_{n > N} n^3 b_n y^n <= beta sum_{n > N} n^3 (y/rho)^n,
        # and B(x^k) <= beta x^(k-1)/rho^(k-1)... for the truncation at K: B(x^k) <= beta (x^k/rho).
        r = x
        res["tail_N"] = w * sum((D(m) ** 3 * r ** m for m in range(N + 1, N + 400)), D(0)) / (1 - r)
        # only R' = E uses infinitely many power sums; B(x^k) <= beta x^k / rho for x^k <= rho
        res["tail_K"] = (w * r ** K / (1 - r) / r) if Rprime_of(name) == "E" else D(0)
    getcontext().prec = digits
    return res
