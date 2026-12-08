"""An independent multivariate Polya evaluator (the second oracle).

Series in K variables (sorts then weights) as dicts grade -> Fraction, truncated at
total degree D.  A typegen expression built on mstypes' oracle atoms (SortAtom,
WConst) is evaluated directly: + and . as series operations, F o G as the
plethystic operator Phi_F(w) = Z_F(p_1(w), p_2(w), ...), with p_m(w)(v) = w(v / m),
and guarded recursion by fixed-point iteration.  Outer operands: 1, X, E, E_k, L, C,
S and their sums, products and substitutions.  Shares no code with polya.py,
rank.py or mstypes' encoding.  Standard library only.
"""
from fractions import Fraction
from math import gcd
import mstypes as MS
T = MS.T

def totient(m):
    return sum(1 for k in range(1, m + 1) if gcd(k, m) == 1)

class Ser:
    def __init__(self, K, D):
        self.K, self.D = K, D
    def zero(self): return {}
    def one(self): return {(0,) * self.K: Fraction(1)}
    def var(self, i):
        v = [0] * self.K; v[i] = 1
        return {tuple(v): Fraction(1)} if 1 <= self.D else {}
    def add(self, a, b):
        c = dict(a)
        for k, x in b.items():
            c[k] = c.get(k, 0) + x
        return {k: x for k, x in c.items() if x}
    def scale(self, a, s):
        return {k: x * s for k, x in a.items() if x * s}
    def mul(self, a, b):
        c = {}
        D = self.D
        for k1, x1 in a.items():
            s1 = sum(k1)
            for k2, x2 in b.items():
                if s1 + sum(k2) > D: continue
                k = tuple(p + q for p, q in zip(k1, k2))
                c[k] = c.get(k, 0) + x1 * x2
        return {k: x for k, x in c.items() if x}
    def adams(self, a, m):
        return {tuple(m * p for p in k): x for k, x in a.items() if m * sum(k) <= self.D}
    def const(self, a):
        return a.get((0,) * self.K, 0)
    def powsum(self, u, coeffs):
        """sum_j coeffs(j) u^j, u without constant term."""
        assert not self.const(u)
        out = self.scale(self.one(), coeffs(0))
        pw = self.one()
        for j in range(1, self.D + 1):
            pw = self.mul(pw, u)
            if not pw: break
            out = self.add(out, self.scale(pw, coeffs(j)))
        return out
    def exp(self, u):
        f = [Fraction(1)]
        for j in range(1, self.D + 1): f.append(f[-1] / j)
        return self.powsum(u, lambda j: f[j])
    def log1m_inv(self, u):           # log 1/(1 - u)
        return self.powsum(u, lambda j: Fraction(1, j) if j else Fraction(0))
    def inv1m(self, u):               # 1/(1 - u)
        return self.powsum(u, lambda j: Fraction(1))

def phi_outer(R, F, w):
    """Phi_F(w) for a univariate typegen expression F at argument series w."""
    if isinstance(F, T.One): return R.one()
    if isinstance(F, T.Xs): return w
    if isinstance(F, T.Sum): return R.add(phi_outer(R, F.F, w), phi_outer(R, F.G, w))
    if isinstance(F, T.Prod): return R.mul(phi_outer(R, F.F, w), phi_outer(R, F.G, w))
    if isinstance(F, T.Comp): return phi_outer(R, F.F, phi_outer(R, F.G, w))
    if isinstance(F, T.Ek):
        if F.k is None:
            u = {}
            for m in range(1, R.D + 1):
                u = R.add(u, R.scale(R.adams(w, m), Fraction(1, m)))
            return R.exp(u)
        h = [R.one()]                  # k h_k = sum_m p_m h_{k-m}
        for k in range(1, F.k + 1):
            acc = {}
            for m in range(1, k + 1):
                acc = R.add(acc, R.mul(R.adams(w, m), h[k - m]))
            h.append(R.scale(acc, Fraction(1, k)))
        return h[F.k]
    if isinstance(F, T.Ls): return R.inv1m(w)
    if isinstance(F, T.Cs):
        out = {}
        for m in range(1, R.D + 1):
            out = R.add(out, R.scale(R.log1m_inv(R.adams(w, m)), Fraction(totient(m), m)))
        return out
    if isinstance(F, T.Ss):
        out = R.one()
        for m in range(1, R.D + 1):
            out = R.mul(out, R.inv1m(R.adams(w, m)))
        return out
    raise NotImplementedError(type(F).__name__)

def evaluate(builder, S, W, D):
    """{grade: count} with total degree <= D, by series."""
    atoms = [MS.SortAtom(j) for j in range(S)] + [MS.WConst(i) for i in range(W)]
    F = builder(*atoms)
    R = Ser(S + W, D)
    ids = {id(a): i for i, a in enumerate(atoms)}
    recs = []
    def collect(G, seen=set()):
        if id(G) in seen: return
        seen.add(id(G))
        if isinstance(G, T.Rec): recs.append(G); collect(G.body, seen)
        for ch in ("F", "G"):
            H = getattr(G, ch, None)
            if isinstance(H, T.Species): collect(H, seen)
    collect(F, set())
    cur = {id(r): {} for r in recs}
    def ev(G):
        if id(G) in ids: return R.var(ids[id(G)])
        if isinstance(G, T.Rec): return cur[id(G)]
        if isinstance(G, T.One): return R.one()
        if isinstance(G, T.Sum): return R.add(ev(G.F), ev(G.G))
        if isinstance(G, T.Prod): return R.mul(ev(G.F), ev(G.G))
        if isinstance(G, T.Comp): return phi_outer(R, G.F, ev(G.G))
        raise NotImplementedError(type(G).__name__)
    for _ in range(D + 2):
        cur = {id(r): ev(r.body) for r in recs}
    out = ev(F)
    for k, x in out.items():
        assert x.denominator == 1, (k, x)
    return {k: int(x) for k, x in out.items()}
