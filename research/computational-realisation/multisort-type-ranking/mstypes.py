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

def weight_of(s, W, F=None):
    """Weight exponents of a structure.  With the expression F, by its definition: a
    substitution's weight is the sum over the *set* of its argument structures
    (F.support), so an S-structure, which lists each argument structure twice (as
    source and image), counts it once.  Without F (W == 0 callers) the count of
    ('T', i) leaves."""
    w = [0] * W
    if F is None:
        def walk(x):
            if isinstance(x, tuple):
                if len(x) == 2 and x[0] == "T" and isinstance(x[1], int): w[x[1]] += 1; return
                for y in x: walk(y)
        walk(s)
        return tuple(w)
    def ev(G, x):
        if isinstance(G, WConst): w[G.i] += 1; return
        if isinstance(G, SortAtom) or isinstance(G, T.One): return
        if isinstance(G, T.Sum): ev((G.F, G.G)[x[1]], x[2]); return
        if isinstance(G, T.Prod): ev(G.F, x[1]); ev(G.G, x[2]); return
        if isinstance(G, T.Rec): ev(G.body, x); return
        if isinstance(G, T.Comp):
            for g in G.F.support(x[1]): ev(G.G, g)
            return
        raise ValueError(type(G).__name__)
    ev(F, s)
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
        out.setdefault(weight_of(s, W, F), set()).add(canon(F, s, a, perms))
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
        if "swap-decode" in MUT and self.K >= 2:
            idx[cs[0]], idx[cs[1]] = 1, 0
        nxt = [0] * self.S
        seen = {}
        def walk(x):
            if isinstance(x, tuple) and len(x) == 2 and x[0] == "E" and isinstance(x[1], tuple) \
               and x[1] and all(isinstance(y, int) for y in x[1]):
                i = idx[len(x[1])]
                if i >= self.S: return ("T", i - self.S)
                if x[1] not in seen:          # one label per block, however often it recurs
                    seen[x[1]] = (i, nxt[i]); nxt[i] += 1
                return ("X", seen[x[1]])
            if isinstance(x, tuple): return tuple(walk(y) for y in x)
            return x
        d = walk(s)
        a = tuple(nxt)
        U = [(j, k) for j in range(self.S) for k in range(a[j])]
        return self.OF.transport(d, {u: u for u in U}), a

    def key(self, mterm):
        s, a = self.structure(mterm)
        return canon(self.OF, s, a), a, weight_of(s, self.W, self.OF)

# ====================================================================== sparse counting
# Every node of an encoded expression, at every context, has its support inside
# Reach_M = {enc_M(b) : |b| < M} below M^K (record, Lemma 1.3).  The counting sums
# below skip orders outside it; the term lists that sampling and ranking read
# (conv_terms, Set._terms, Seq._terms, Cyc._rho_terms/_d_terms) are left as they are,
# so every rank is unchanged (record, Proposition 2.4).  SPARSE = False: dense code.
SPARSE = True
OFF = set()          # ablation: 'atom-dense' (encoded atoms by the E_k recurrence)
STATS = {"short": 0}

class Reach:
    def __init__(self, M, K):
        self.M, self.K = M, K
        self.top = M ** (K - 1)
        L = sorted({enc(b, M) for n in range(M) for b in _all(n, K)})
        if "reach-drop" in MUT: L = [x for x in L if x % M != 1 or x < M]
        self.list, self.set = L, set(L)
        self.lim = M ** K
    def has(self, e):
        return e >= self.lim or e in self.set
    def upto(self, n):
        import bisect
        if n >= self.lim: return self.list + list(range(self.lim, n + 1))
        return self.list[:bisect.bisect_right(self.list, n)]

def _all(n, K):
    if K == 1: yield (n,); return
    for x in range(n + 1):
        for r in _all(n - x, K - 1): yield (x,) + r

def tag(root, reach):
    seen = set(); st = [root]
    while st:
        x = st.pop()
        if id(x) in seen or not isinstance(x, P.Node): continue
        seen.add(id(x)); x._reach = reach
        for a in ("F", "G", "N", "L", "body"):
            y = getattr(x, a, None)
            if isinstance(y, P.Node): st.append(y)

def _rch(node):
    return getattr(node, "_reach", None) if SPARSE else None

_orig_coef = P.Node.coef
def _coef(self, ctx, n):
    R = _rch(self)
    if R is not None and n >= 1 and not R.has(n):
        STATS["short"] += 1
        return 0
    return _orig_coef(self, ctx, n)
P.Node.coef = _coef

def _arg_cands(R, ctx, n):
    if ctx is None: return [1] if n >= 1 else []
    return [m for m in R.upto(n) if m >= 1]

_orig_prod = P.Prod._coef
def _prod_coef(self, ctx, n):
    R = _rch(self)
    if R is None: return _orig_prod(self, ctx, n)
    tot = 0
    for i in R.upto(n):
        if not R.has(n - i): continue
        if i <= n - i:
            a = self.F.coef(ctx, i); b = self.G.coef(ctx, n - i) if a else 0
        else:
            b = self.G.coef(ctx, n - i); a = self.F.coef(ctx, i) if b else 0
        tot += a * b
    return tot
P.Prod._coef = _prod_coef

_orig_set_e = P.Set.e
def _set_e(self, ctx, n, j):
    R = _rch(self)
    if R is None or n == 0 or j == 0: return _orig_set_e(self, ctx, n, j)
    # ctx None: an encoded atom E_c at x.  Phi_{E_j}(x) = x^j (one j-multiset of the
    # single letter x), so e(None, n, j) = [n == j]; the recurrence would run over
    # every (n', j') below it (record, Proposition 2.4 c).
    if ctx is None:
        if "atom-dense" in OFF: return _orig_set_e(self, ctx, n, j)
        return 1 if (j is None or n == j) else 0
    if not R.has(n): return 0
    key = (ctx, n, j)
    if key not in self._t:
        self._t[key] = None
        tot = 0
        for l in range(1, (n if j is None else min(j, n)) + 1):
            for m in _arg_cands(R, ctx, n // l):
                if not R.has(n - l * m): continue
                r = self.e(ctx, n - l * m, None if j is None else j - l)
                a = P.arg_coef(ctx, m) if r else 0
                tot += (m * a * r) if j is None else (a * r)
        self._t[key] = tot // (n if j is None else j)
    v = self._t[key]
    if v is None: raise RecursionError("unguarded recursion in E")
    return v
P.Set.e = _set_e

_orig_seq = P.Seq._coef
def _seq_coef(self, ctx, n):
    R = _rch(self)
    if R is None or n == 0: return _orig_seq(self, ctx, n)
    tot = 0
    for m in _arg_cands(R, ctx, n):
        if not R.has(n - m): continue
        r = self.coef(ctx, n - m)
        if r: tot += P.arg_coef(ctx, m) * r
    return tot
P.Seq._coef = _seq_coef

_orig_cyc = P.Cyc._coef
def _cyc_coef(self, ctx, n):
    R = _rch(self)
    if R is None or n == 0: return _orig_cyc(self, ctx, n)
    tot = 0
    for d in range(1, n + 1):
        if n % d: continue
        s = n // d
        if not R.has(s): continue
        rho = 0
        for m in _arg_cands(R, ctx, s):
            if not R.has(s - m): continue
            r = self.L.coef(ctx, s - m)
            if r: rho += m * P.arg_coef(ctx, m) * r
        tot += P.phi(d) * rho
    return tot // n
P.Cyc._coef = _cyc_coef

_orig_at = MSRanker.at
def _at(self, M):
    fresh = M not in self._byM
    out = _orig_at(self, M)
    if fresh:
        tag(out[0].N, Reach(M, self.K))
    return out
MSRanker.at = _at

# ---------------------------------------------------------------- the multiset code
# rank.py's MultisetCode.f(n, m, j) steps the largest part order m down by one.  At a
# context below the encoding the alphabet is empty at unreachable m, where
# f(n, m, j) = f(n, m - 1, j) (only k = 0 contributes); jumping to the previous
# reachable order gives the same value with memo entries only at reachable m.
def _prev(R, m):
    import bisect
    if m >= R.lim: return m
    i = bisect.bisect_right(R.list, m)
    return R.list[i - 1] if i else 0

_orig_code = RK.code
def _code(kind, node, ctx):
    c = _orig_code(kind, node, ctx)
    if ctx is not None and kind == "E":
        R = _rch(ctx[0])
        if R is not None and "mset-dense" not in OFF: c._reach = R
    if ctx is not None and kind != "E":       # cycles: the multiset code of Lyndon words
        R = _rch(ctx[0])
        if R is not None and "mset-dense" not in OFF and isinstance(getattr(c, "B", None), RK.MultisetCode):
            c.B._reach = R
            c._reach = R
    return c
RK.code = _code

_orig_f = RK.MultisetCode.f
def _f(self, n, m, j):
    R = getattr(self, "_reach", None)
    if R is not None and SPARSE:
        m = min(m, n)
        if m > 0 and not R.has(m): m = _prev(R, m)
    return _orig_f(self, n, m, j)
RK.MultisetCode.f = _f

# ---------------------------------------------------------------- encoded atoms in rank.py
# An encoded atom E_c at x has exactly one type, the multiset of c copies of x, with
# rank 0; rank.py would reach it through the multiset code over every (n', m, j').
_orig_unrank, _orig_rank = RK.unrank, RK.rank
def _unrank(N, ctx, n, r):
    if ctx is None and isinstance(N, P.Set) and _rch(N) is not None and "atom-dense" not in OFF:
        if r != 0 or N.coef(None, n) != 1: raise IndexError("rank %r outside the atom" % r)
        return ("E", tuple([("x",)] * n))
    return _orig_unrank(N, ctx, n, r)
def _rank(N, ctx, n, t):
    if ctx is None and isinstance(N, P.Set) and _rch(N) is not None and "atom-dense" not in OFF:
        return 0
    return _orig_rank(N, ctx, n, t)
RK.unrank, RK.rank = _unrank, _rank

# ---------------------------------------------------------------- the Lyndon counter
# type-ranking's LexLyndon.G(v) computes R (first returns), Q = 1/(1 - R) and W on
# every order 1..s.  R, Q and W are sums over walks whose orders are sums of letter
# orders, so below the encoding they vanish off Reach_M (record, Lemma 1.3); the same
# recurrences are summed over the support of R and over reachable t only.  This is
# rank.py's G at its commit with only those loops changed (MUT hooks: original G).
def _G_sparse(self, v):
    R_ = getattr(self, "_reach", None)
    if R_ is None or not SPARSE or RK.MUT or "lyndon-dense" in OFF:
        return _orig_G(self, v)
    s = RK.word_order(v)
    K = len(v)
    fail = [0] * (K + 1); fail[0] = -1
    k = -1
    for i in range(K):
        while k >= 0 and v[k] != v[i]: k = fail[k]
        k += 1; fail[i + 1] = k
    def chain(j):
        out = []
        while j >= 0:
            out.append(j); j = fail[j]
        return out
    nxt, Mx = [None] * K, [None] * K
    for j in range(K):
        J = chain(j)
        M = max(v[jj] for jj in J)
        Mx[j] = M
        js = max(jj for jj in J if v[jj] == M)
        nxt[j] = js + 1 if js + 1 < K else None
    cands = [m for m in R_.upto(s) if m >= 1]
    R = {}
    j, o = 0, 0
    while True:
        mM, qM = Mx[j]
        for m in cands:
            if m < mM: continue
            if m > s - o: break
            g = self.a(m) - qM - 1 if m == mM else self.a(m)
            if g: R[o + m] = R.get(o + m, 0) + g
        if nxt[j] is None: break
        o += Mx[j][0]
        if o >= s: break
        j = nxt[j]
    cyc_orders = []
    colour = [0] * K
    for st in range(1, K):
        if colour[st]: continue
        path, x = [], st
        while x is not None and x != 0 and colour[x] == 0:
            colour[x] = 1; path.append(x); x = nxt[x]
        if x is not None and x != 0 and colour[x] == 1:
            cyc = path[path.index(x):]
            cyc_orders.append(sum(Mx[y][0] for y in cyc))
        for y in path: colour[y] = 2
    Rs = sorted(R.items())
    Q = {0: 1}
    W = {}
    for t in cands:
        q = w = 0
        for m, rm in Rs:
            if m > t: break
            qq = Q.get(t - m)
            if qq: q += rm * qq; w += m * rm * qq
        if q: Q[t] = q
        for c in cyc_orders:
            if t % c == 0: w += c
        if w: W[t] = w
    tot = sum(RK.mobius(d) * W.get(s // d, 0) for d in range(1, s + 1) if s % d == 0)
    assert tot % s == 0, "necklace count not integral"
    return tot // s

_orig_G = RK.LexLyndon.G
RK.LexLyndon.G = _G_sparse

# words of order s (Letters.l): zero off Reach_M; the sum runs over reachable m only
_orig_l = RK.Letters.l
def _l(self, s):
    R_ = getattr(self, "_reach", None)
    if R_ is None or not SPARSE or "lyndon-dense" in OFF: return _orig_l(self, s)
    v = self._l.get(s)
    if v is None:
        if not R_.has(s): v = 0
        else:
            v = 0
            for m in R_.upto(s):
                if m >= 1 and R_.has(s - m):
                    x = self.a(m)
                    if x: v += x * self.l(s - m)
        self._l[s] = v
    return v
RK.Letters.l = _l
