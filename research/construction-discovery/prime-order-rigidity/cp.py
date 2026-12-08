"""C_p mark series: two-variable formal maps and vector fields for species
substitution at the marks of a cyclic group of prime order p.

A species (or virtual Q-species) F gives
  f_F(z, y) = sum_{a, q} |F[T_{a,q}]^sigma| z^a y^q / (a! q! p^q),
where T_{a,q} has a fixed points and q p-cycles of sigma (generator of C_p),
and its exponential series F(x) = sum |F[n]| x^n / n!.
Polynomials are dicts {(i, j): Fraction} for z^i y^j, truncated by weight
i + p*j <= N.  One-variable series are dicts {i: Fraction}.
"""
from fractions import Fraction as Fr
from math import factorial
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'centraliser-lie-algebra'))
from engine import closure

def sigma(p, a, q):
    n = a + p * q; s = list(range(n))
    for c in range(q):
        base = a + p * c
        for i in range(p): s[base + i] = base + (i + 1) % p
    return tuple(s), n

def series_of(S, A, p, N):
    """f_A truncated at weight N (needs A in degrees <= the engine's nmax)."""
    out = {}
    for n, v in A.items():
        if n > N: continue
        for q in range(0, n // p + 1):
            a = n - p * q
            s, _ = sigma(p, a, q)
            cid = S.classify(n, closure([s], n))
            c = v[cid]
            if c: out[(a, q)] = out.get((a, q), 0) + Fr(c) / (factorial(a) * factorial(q) * p ** q)
    return {k: c for k, c in out.items() if c}

def exp_series(S, A):
    return {n: Fr(v[0]) / factorial(n) for n, v in A.items() if v[0]}

# ---- two-variable truncated polynomial arithmetic (weight z=1, y=p)
class Ring:
    def __init__(self, p, N): self.p, self.N = p, N
    def wt(self, k): return k[0] + self.p * k[1]
    def clean(self, A): return {k: c for k, c in A.items() if c and self.wt(k) <= self.N}
    def add(self, A, B, s=1):
        r = dict(A)
        for k, c in B.items(): r[k] = r.get(k, 0) + s * c
        return self.clean(r)
    def scale(self, A, c): return self.clean({k: c * v for k, v in A.items()})
    def mul(self, A, B):
        r = {}
        for (i, j), c in A.items():
            for (k, l), d in B.items():
                if i + k + self.p * (j + l) <= self.N:
                    r[(i + k, j + l)] = r.get((i + k, j + l), 0) + c * d
        return self.clean(r)
    def dz(self, A): return self.clean({(i - 1, j): i * c for (i, j), c in A.items() if i})
    def dy(self, A): return self.clean({(i, j - 1): j * c for (i, j), c in A.items() if j})
    def subst(self, A, Z, Y):
        """A(Z, Y) for Z, Y without constant term (Horner by powers)."""
        r = {}; zp = [{(0, 0): Fr(1)}]
        maxi = max([i for i, j in A] + [0]); maxj = max([j for i, j in A] + [0])
        for _ in range(maxi): zp.append(self.mul(zp[-1], Z))
        yp = [{(0, 0): Fr(1)}]
        for _ in range(maxj): yp.append(self.mul(yp[-1], Y))
        for (i, j), c in A.items():
            r = self.add(r, self.scale(self.mul(zp[i], yp[j]), c))
        return r
    def apply_field(self, fz, fy, A):
        """nu(A) = fz dA/dz + fy dA/dy."""
        return self.add(self.mul(fz, self.dz(A)), self.mul(fy, self.dy(A)))
    def log_map(self, Pz, Py):
        """Components of the vector field nu with exp(nu) = (Pz, Py) (unipotent)."""
        out = []
        for coord in [{(1, 0): Fr(1)}, {(0, 1): Fr(1)}]:
            u = dict(coord); L = {}
            for j in range(1, self.N + 2):
                u = self.add(self.subst(u, Pz, Py), u, -1)
                if not u: break
                L = self.add(L, self.scale(u, Fr((-1) ** (j + 1), j)))
            out.append(L)
        return out
    def exp_field(self, fz, fy, t=1):
        out = []
        for coord in [{(1, 0): Fr(1)}, {(0, 1): Fr(1)}]:
            u = dict(coord); r = dict(coord)
            for j in range(1, self.N + 2):
                u = self.apply_field(fz, fy, u)
                if not u: break
                r = self.add(r, self.scale(u, Fr(t) ** j / factorial(j)))
            out.append(r)
        return out

# ---- one-variable
def mul1(a, b, N):
    r = {}
    for i, c in a.items():
        for j, d in b.items():
            if i + j <= N: r[i + j] = r.get(i + j, 0) + c * d
    return {k: v for k, v in r.items() if v}

def residue_inv(w):
    """Residue at 0 of 1/w(x) for w = c_k x^k + ..., c_k != 0."""
    k = min(w); ck = w[k]
    # 1/w = x^-k / ck * 1/(1 + u), u = sum_{j>0} (w_{k+j}/ck) x^j; need coefficient x^{k-1}
    u = {j - k: c / ck for j, c in w.items() if j > k}
    inv = {0: Fr(1)}; term = {0: Fr(1)}
    for m in range(1, k):
        term = mul1(term, {j: -c for j, c in u.items()}, k - 1)
        for i, c in term.items(): inv[i] = inv.get(i, 0) + c
    return inv.get(k - 1, Fr(0)) / ck
