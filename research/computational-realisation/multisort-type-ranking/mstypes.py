"""Types of multisort species with monomial weights, counted, sampled and ranked
through one univariate order by a carry-free additive encoding.

A multisort expression is a Python function  builder(*atoms) -> typegen expression,
called with K = S + W atoms: S sort atoms X_1..X_S (one point of that sort) and W
weight constants T_1..T_W (no point, weight t_i).  Its *grade* is
v = (a_1, ..., a_S, w_1, ..., w_W): points of each sort and exponent of each weight.

The encoding (record, section 1).  For M > |v| (|v| = sum of all coordinates),
    enc_M(v) = |v| M^(K-1) + sum_{i=2..K} v_i M^(K-i),
linear in v, so atom i is given order c_i = enc_M(e_i):
    c_1 = M^(K-1),   c_i = M^(K-1) + M^(K-i)  (i >= 2),
and the univariate expression F^M = builder(E_{c_1}, ..., E_{c_K}) (each atom a
block of c_i labels) has, at order enc_M(v), exactly the types of F of grade v.
Every univariate code (polya-sampling, type-ranking; loaded unchanged) then counts,
samples exactly uniformly and ranks them; ranks do not depend on M.

Admitted builders: atoms only at base level (never inside the outer operand of a
substitution); outer operands are univariate typegen expressions (E, E_k, L, C, S,
their sums, products, substitutions, derivatives); +, ., substitution and guarded
recursion at base.  Refused: derivative, pointing and Cartesian product at base
(a partial derivative or pointing in one sort is not the univariate one at the
encoded atoms), and univariate X, E, L, C, S applied directly at base level.

API
  R = MSRanker(builder, S, W=0)
  R.count(v)            types of grade v
  R.table(n)            {v: count} over all grades with |v| = n
  R.unrank(v, r)        (M, term) for 0 <= r < count(v)
  R.rank(mterm)         its inverse
  R.structure(mterm)    a multisort structure of that type: ('X', (j, k)) for the
                        k-th point of sort j, ('T', i) for a weight constant
  R.sample(v, pick)     uniform type of grade v (rank drawn uniformly)
  enc(v, M), dec(N, M, K)
Oracle (independent of the encoding): oracle_types(builder, S, W, a) enumerates
structures with typegen's definitions on labelled points of each sort and forms
orbits under the sort-preserving permutations.
Standard library only.  MUT holds names of deliberately wrong rules (witness).
"""
import sys, os
from itertools import permutations, product as iproduct
HERE = os.path.dirname(os.path.abspath(__file__))
for d in ("type-generation", "polya-recursive-sampling", "type-ranking"):
    p = os.path.join(HERE, "..", d)
    if p not in sys.path: sys.path.insert(0, p)
import typegen as T
import polya as P
import rank as RK
sys.setrecursionlimit(1000000)

MUT = set()

# ====================================================================== encoding
def dyadic(n):
    """Smallest power of two > n (and >= 2)."""
    M = 2
    while M <= n: M *= 2
    return M

def atom_orders(K, M):
    if "base-digits" in MUT:                 # pointwise-collective Cor. 2(c) style: c_i = M^(i-1)
        return [M ** i for i in range(K)]
    if K == 1: return [1]
    top = M ** (K - 1)
    return [top] + [top + M ** (K - i) for i in range(2, K + 1)]

def enc(v, M):
    return sum(vi * ci for vi, ci in zip(v, atom_orders(len(v), M)))

def dec(N, M, K):
    """The grade v with enc_M(v) = N and |v| < M, or None."""
    if K == 1: return (N,)
    top = M ** (K - 1)
    q, rest = divmod(N, top)
    if q >= M: return None
    ds = []
    for i in range(2, K + 1):
        d, rest = divmod(rest, M ** (K - i))
        ds.append(d)
    a1 = q - sum(ds)
    if a1 < 0: return None
    return tuple([a1] + ds)

def grades(n, K):
    """All v in N^K with |v| = n, in increasing enc order."""
    out = []
    def rec(i, left, acc):
        if i == K - 1:
            out.append(tuple(acc + [left])); return
        for x in range(left + 1):
            rec(i + 1, left - x, acc + [x])
    rec(0, n, [])
    M = dyadic(n)
    return sorted(out, key=lambda v: enc(v, M))

# ====================================================================== admission
class Refused(Exception):
    pass

BASE_OK = (T.Sum, T.Prod, T.Comp, T.Rec, T.One)

def check(F, atoms):
    """Raise Refused unless atoms occur only at base level of an admitted builder."""
    ids = {id(a) for a in atoms}
    seen = set()
    def univariate(G):
        if id(G) in seen: return
        seen.add(id(G))
        if id(G) in ids: raise Refused("sort atom inside an outer operand of a substitution")
        for ch in ("F", "G", "body"):
            H = getattr(G, ch, None)
            if isinstance(H, T.Species): univariate(H)
    based = set()
    def base(G):
        if id(G) in ids: return
        if id(G) in based: return
        based.add(id(G))
        if isinstance(G, T.Comp):
            univariate(G.F); base(G.G); return
        if isinstance(G, (T.Sum, T.Prod)):
            base(G.F); base(G.G); return
        if isinstance(G, T.Rec):
            base(G.body); return
        if isinstance(G, T.One): return
        raise Refused("%s at base level" % type(G).__name__)
    base(F)

# ====================================================================== oracle species
class SortAtom(T.Species):
    """One point of sort j: labels are pairs (j, k)."""
    def __init__(self, j): super().__init__(); self.j = j
    def _cnt(self, n): return 1 if n == 1 else 0
    def enum(self, U): return [("X", U[0])] if len(U) == 1 and U[0][0] == self.j else []
    def support(self, s): return frozenset([s[1]])
    def transport(self, s, sig): return ("X", sig[s[1]])

class WConst(T.Species):
    """A weight constant t_i: one structure on the empty set."""
    def __init__(self, i): super().__init__(); self.i = i
    def _cnt(self, n): return 1 if n == 0 else 0
    def enum(self, U): return [("T", self.i)] if not U else []
    def support(self, s): return frozenset()
    def transport(self, s, sig): return s

def weight_of(s, W):
    w = [0] * W
    def walk(x):
        if isinstance(x, tuple):
            if len(x) == 2 and x[0] == "T" and isinstance(x[1], int): w[x[1]] += 1; return
            for y in x: walk(y)
    walk(s)
    return tuple(w)

def sort_perms(a):
    """All sort-preserving permutations of the labels (j, k), as dicts."""
    blocks = [[(j, k) for k in range(aj)] for j, aj in enumerate(a)]
    for ps in iproduct(*[list(permutations(b)) for b in blocks]):
        sig = {}
        for b, p in zip(blocks, ps):
            sig.update(zip(b, p))
        yield sig

def canon(F, s, a, perms=None):
    if perms is None: perms = list(sort_perms(a))
    return min(repr(F.transport(s, sig)) for sig in perms)

def oracle_types(builder, S, W, a):
    """{w: set of canonical keys} for the structures of sort content a."""
    atoms = [SortAtom(j) for j in range(S)] + [WConst(i) for i in range(W)]
    F = builder(*atoms)
    U = tuple((j, k) for j, aj in enumerate(a) for k in range(aj))
    perms = list(sort_perms(a))
    out = {}
    for s in F.enum(U):
        out.setdefault(weight_of(s, W), set()).add(canon(F, s, a, perms))
    return F, out

# ====================================================================== the ranker
class MSRanker:
    def __init__(self, builder, S, W=0):
        self.builder, self.S, self.W, self.K = builder, S, W, S + W
        self._byM = {}
        # the oracle-side expression, for transport and canonical forms
        self.oatoms = [SortAtom(j) for j in range(S)] + [WConst(i) for i in range(W)]
        self.OF = builder(*self.oatoms)

    def M_for(self, v):
        n = sum(v)
        if "M-equal" in MUT: return max(n, 2)
        return dyadic(n)

    def at(self, M):
        if M not in self._byM:
            cs = atom_orders(self.K, M)
            atoms = [T.E_(c) for c in cs]
            F = self.builder(*atoms)
            check(F, atoms)
            self._byM[M] = (RK.Ranker(F, T), cs)
        return self._byM[M]

    def count(self, v):
        M = self.M_for(v)
        R, _ = self.at(M)
        return R.count(enc(v, M))

    def table(self, n):
        return {v: self.count(v) for v in grades(n, self.K)}

    def unrank(self, v, r):
        M = self.M_for(v)
        R, _ = self.at(M)
        return (M, R.unrank(enc(v, M), r))

    def rank(self, mterm):
        M, t = mterm
        R, _ = self.at(M)
        return R.rank(t)

    def sample(self, v, rng):
        c = self.count(v)
        if not c: raise ValueError("no types of grade %r" % (v,))
        return self.unrank(v, rng.randrange(c))

    def structure(self, mterm):
        """Decode a built univariate structure into a multisort structure."""
        M, t = mterm
        R, cs = self.at(M)
        s = R.build(t)
        idx = {c: i for i, c in enumerate(cs)}
        nxt = [0] * self.S
        def walk(x):
            if isinstance(x, tuple) and len(x) == 2 and x[0] == "E" and isinstance(x[1], tuple) \
               and x[1] and all(isinstance(y, int) for y in x[1]):
                i = idx[len(x[1])]
                if i < self.S:
                    k = nxt[i]; nxt[i] += 1
                    return ("X", (i, k))
                return ("T", i - self.S)
            if isinstance(x, tuple): return tuple(walk(y) for y in x)
            return x
        d = walk(s)
        a = tuple(nxt)
        U = [(j, k) for j in range(self.S) for k in range(a[j])]
        return self.OF.transport(d, {u: u for u in U}), a

    def key(self, mterm):
        s, a = self.structure(mterm)
        return canon(self.OF, s, a), a, weight_of(s, self.W)
