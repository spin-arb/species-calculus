"""Listing and ranking the isomorphism types of three operations recorded on
8 December 2026: the asymmetric part, the arithmetic product and cardinality
restriction, composed with every operation of polya-sampling / type-ranking.

Loads type-generation's typegen.py, polya-sampling's polya.py and type-ranking's
rank.py unchanged as modules, and extends them at run time without editing them:
  * three typegen classes (definitions; enumeration, transport, types with
    automorphism groups):  ArithProd(F, G)  (F box G, rectangles),
                           Restr(F, A)      (F_A, A a Card),
  * polya-style nodes:     Rect   (box at argument x),
                           Restrict (F_A at any argument, by order inflation),
                           Infl   (the inflated argument context),
                           StrictSet, PrimCyc (asymmetric sets and cycles),
  * rank.py's module-level unrank / rank / order and polya's compile are
    wrapped so that their recursion reaches the new nodes.

API
  R = OpRanker(F, T)        types of F (F may contain ArithProd and Restr)
  A = AsymRanker(F, T)      asymmetric types of F
  .count(n) .unrank(n, r) .rank(term) .build(term)
Refused (NotRealised, with the reason): x and box-composites as before; box
evaluated at a non-trivial argument (outer operand of a substitution, derivative).

Standard library only.  MUT holds names of deliberately wrong rules (witness).
"""
import sys, os
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__))
for d in ("type-generation", "polya-recursive-sampling", "type-ranking"):
    p = os.path.join(HERE, "..", d)
    if p not in sys.path: sys.path.insert(0, p)
import typegen as T
import polya as P
import rank as RK

sys.setrecursionlimit(1000000)
MUT = set()

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

# ====================================================================== definitions (typegen side)
class Card:
    """A set A of cardinalities, given by a predicate."""
    def __init__(self, pred, name):
        self.pred, self.name = pred, name
    def __contains__(self, k): return bool(self.pred(k))
    def minus1(self):
        """A - 1 = {a - 1 : a in A, a >= 1}."""
        return Card(lambda k, p=self.pred: p(k + 1), "(%s)-1" % self.name)
    def __repr__(self): return self.name

class Restr(T.Species):
    """F_A[U] = F[U] if |U| in A, else empty; transport of F."""
    def __init__(self, F, A): super().__init__(); self.F, self.A = F, A
    def _cnt(self, n): return self.F.count(n) if n in self.A else 0
    def enum(self, U): return self.F.enum(U) if len(U) in self.A else []
    def support(self, s): return self.F.support(s)
    def transport(self, s, sig): return self.F.transport(s, sig)
    def relabel(self, s, m): return self.F.relabel(s, m)
    def _typ(self, n): return self.F.types(n) if n in self.A else []

def rectangles(U):
    """All rectangles (rows, cols) on U: rows a partition into a blocks of size b,
    cols a partition into b blocks of size a, every row meeting every column once.
    Written from the definition (arithmetic-product notation), independently of
    the ranking code."""
    U = list(U); n = len(U)
    if n == 0:
        yield ((), ()); return
    for a in divisors(n):
        b = n // a
        for rows in _equal_partitions(U, b):          # a blocks of size b
            rows = sorted(rows, key=lambda B: T.lk(min(B, key=T.lk)))
            R0 = rows[0]
            def rec(i, cols):
                if i == len(rows):
                    yield cols; return
                for perm in T.permutations(rows[i]):
                    yield from rec(i + 1, [c + (x,) for c, x in zip(cols, perm)])
            for cols in rec(1, [(x,) for x in R0]):
                yield (T.srt(T.srt(B) for B in rows), T.srt(T.srt(c) for c in cols))

def _equal_partitions(U, b):
    if not U:
        yield []; return
    first, rest = U[0], U[1:]
    for others in T.combinations(rest, b - 1):
        B = (first,) + others
        R = [x for x in rest if x not in others]
        for p in _equal_partitions(R, b):
            yield [B] + p

class ArithProd(T.Species):
    """F box G: a rectangle on U with an F-structure on its rows and a G-structure
    on its columns.  Structure ('#', f, g): f's labels are the rows, g's the
    columns (each a sorted tuple of elements of U)."""
    def __init__(self, F, G): super().__init__(); self.F, self.G = F, G
    def _cnt(self, n):
        if n == 0: return self.F.count(0) * self.G.count(0)
        from math import factorial
        return sum(factorial(n) // (factorial(a) * factorial(n // a)) * self.F.count(a) * self.G.count(n // a)
                   for a in divisors(n))
    def enum(self, U):
        out = []
        for rows, cols in rectangles(U):
            out += [("#", f, g) for f in self.F.enum(rows) for g in self.G.enum(cols)]
        return out
    def support(self, s):
        r = frozenset()
        for R in self.F.support(s[1]): r |= frozenset(R)
        return r
    def transport(self, s, sig):
        rm = {R: T.srt(sig[x] for x in R) for R in self.F.support(s[1])}
        cm = {C: T.srt(sig[x] for x in C) for C in self.G.support(s[2])}
        return ("#", self.F.transport(s[1], rm), self.G.transport(s[2], cm))
    def relabel(self, s, m): return self.transport(s, m)
    def _typ(self, n):
        """Types listed from the operands' types: for ab = n, a pair (t_F of order a,
        t_G of order b) on the grid [a] x [b] (element (i, j) = i*b + j); the
        automorphism group is Aut(t_F) x Aut(t_G) in the product action."""
        if n == 0:
            return [T.Type(("#", tf.rep, tg.rep), [], tf.order * tg.order, 0)
                    for tf in self.F.types(0) for tg in self.G.types(0)]
        out = []
        for a in divisors(n):
            b = n // a
            rows = [tuple(i * b + j for j in range(b)) for i in range(a)]
            cols = [tuple(i * b + j for i in range(a)) for j in range(b)]
            for tf in self.F.types(a):
                for tg in self.G.types(b):
                    rep = ("#", self.F.relabel(tf.rep, {i: rows[i] for i in range(a)}),
                                self.G.relabel(tg.rep, {j: cols[j] for j in range(b)}))
                    gens = [tuple(g[k // b] * b + k % b for k in range(n)) for g in tf.gens]
                    if "rect-aut-rows-only" not in MUT:
                        gens += [tuple((k // b) * b + h[k % b] for k in range(n)) for h in tg.gens]
                    out.append(T.Type(rep, gens, tf.order * tg.order, n))
        return out

# ====================================================================== nodes (polya side)
def order(t):
    """Order of a canonical term, extending rank.order to the new terms."""
    if t == ("x",): return 1
    if t and t[0] == "#": return order(t[1]) * order(t[2])
    if t and t[0] == "@": return t[1] * order(t[2]) + 1
    if t and t[0] == "A": return (order(t[3]) - t[2]) // t[1]
    return sum(order(u) for u in t if isinstance(u, tuple))

class Rect(P.Node):
    """F box G at argument x: t_n = sum_{ab = n} f_a g_b (n >= 1), f_0 g_0 at n = 0.
    Term ('#', tF, tG)."""
    def __init__(self, F, G): super().__init__(); self.F, self.G = F, G
    def _pairs(self, n):
        if n == 0: return [(0, 0)]
        return [(a, n // a) for a in divisors(n)]
    def _coef(self, ctx, n):
        if ctx is not None:
            raise P.NotRealised("arithmetic product at a non-trivial argument: the types of (F box G)(W) "
                                "need Z_F box Z_G, not the type series of F and G")
        return sum(self.F.coef(None, a) * self.G.coef(None, b) for a, b in self._pairs(n))
    def build(self, ctx, t, fresh):
        a, b = order(t[1]), order(t[2])
        u = [next(fresh) for _ in range(a * b)]
        rows = [T.srt(u[i * b:(i + 1) * b]) for i in range(a)]
        cols = [T.srt(u[j::b]) for j in range(b)]
        if a * b == 0: rows, cols = [], []
        return ("#", self.F.build(None, t[1], iter(rows)), self.G.build(None, t[2], iter(cols)))
    def d(self, star):
        raise P.NotRealised("derivative of an arithmetic product (only pointing, by (F box G)* = F* box G*)")

class Infl(P.Node):
    """The argument W with orders inflated: a type of order m >= 1 has order mM + 1.
    Evaluated in the context of W; terms ('@', M, t)."""
    def __init__(self, M): super().__init__(); self.M = M
    def _m(self, mm):
        M = self.M
        if mm < M + 1 or (mm - 1) % M: return None
        return (mm - 1) // M
    def _coef(self, ctx, mm):
        m = self._m(mm)
        if "infl-off-by-one" in MUT and mm >= 1 and mm % self.M == 0:
            return P.arg_coef(ctx, mm // self.M)
        return 0 if m is None else P.arg_coef(ctx, m)
    def build(self, ctx, t, fresh): return P.arg_build(ctx, t[2], fresh)

class Restrict(P.Node):
    """F_A.  At argument x: F's types of order n if n in A.  At a non-trivial
    argument W: sum over k in A of [x^{nM+k}] Phi_F(W~), W~ = Infl(M), M = n + 1.
    Term at x: F's term; otherwise ('A', M, k, inflated F term)."""
    def __init__(self, F, A):
        super().__init__(); self.F, self.A = F, A; self._infl = {}
    def M(self, n):
        if "restrict-small-M" in MUT: return max(n - 1, 1)      # wrong rule (witness)
        if "restrict-M-equals-n" in MUT: return max(n, 1)       # the sharper bound (record, Lemma 4.1)
        return n + 1
    def infl(self, ctx, M):
        key = (ctx, M)
        if key not in self._infl: self._infl[key] = (Infl(M), ctx)
        return self._infl[key]
    def ks(self, n):
        if "restrict-ignore-A" in MUT: return list(range(1, n + 1))
        return [k for k in range(1, n + 1) if k in self.A]
    def _coef(self, ctx, n):
        if ctx is None: return self.F.coef(None, n) if n in self.A else 0
        if n == 0: return self.F.coef(ctx, 0) if 0 in self.A else 0
        M = self.M(n)
        c = self.infl(ctx, M)
        return sum(self.F.coef(c, n * M + k) for k in self.ks(n))
    def build(self, ctx, t, fresh):
        if ctx is None or t[0] != "A": return self.F.build(ctx, t, fresh)
        return self.F.build(self.infl(ctx, t[1]), t[3], fresh)
    def d(self, star):
        return Restrict(self.F.d(star), self.A.minus1())

class StrictSet(P.Node):
    """Asymmetric part of E / E_k at an asymmetric argument: sets of distinct
    argument types, Phi = prod_m (1 + x^m)^(b_m).  Term ('E', sorted tuple)."""
    def __init__(self, k=None): super().__init__(); self.k = k
    def _coef(self, ctx, n): return scode(self, ctx).f(n, n, self.k)
    def build(self, ctx, t, fresh): return ("E", tuple(P.arg_build(ctx, x, fresh) for x in t[1]))

class PrimCyc(P.Node):
    """Asymmetric part of C at an asymmetric argument: primitive necklaces =
    Lyndon words over the argument's types.  Term ('C', least rotation)."""
    def _coef(self, ctx, n):
        if n == 0: return 0
        Lt = RK.code("C", self, ctx)
        if "asym-cyc-all-periods" in MUT: return sum(Lt.lyn(n // d) for d in divisors(n))
        return Lt.lyn(n)
    def build(self, ctx, t, fresh): return ("C", tuple(P.arg_build(ctx, x, fresh) for x in t[1]))

# ---------------------------------------------------------------------- strict sets: subsets code
def sub_count(b, k):
    if "strict-multichoose" in MUT: return RK.mset_count(b, k)
    return comb(b, k)

def sub_rank(xs):
    """Increasing x_0 < ... < x_{k-1} in [0, b) -> [0, C(b, k)) (combinatorial number system)."""
    return sum(comb(x, i + 1) for i, x in enumerate(xs))

def sub_unrank(b, k, q):
    out = [0] * k
    top = b
    for i in range(k - 1, -1, -1):
        lo, hi = i, top                    # largest c in [i, top) with C(c, i+1) <= q
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if comb(mid, i + 1) <= q: lo = mid
            else: hi = mid
        out[i] = lo
        q -= comb(lo, i + 1)
        top = lo
    assert q == 0
    return out

class SubsetCode:
    """Sets of distinct elements graded by order m, b(m) elements of order m.
    f(n, m, j) = sum_k C(b_m, k) f(n - km, m - 1, j - k)."""
    def __init__(self, b): self.b, self._f = b, {}
    def f(self, n, m, j):
        m = min(m, n)
        if n == 0: return 1 if j in (None, 0) else 0
        if m <= 0 or j == 0: return 0
        key = (n, m, j)
        v = self._f.get(key)
        if v is None:
            v = 0
            for k in range(0, n // m + 1):
                if j is not None and k > j: break
                sub = self.f(n - k * m, m - 1, None if j is None else j - k)
                if sub: v += (sub if k == 0 else sub_count(self.b(m), k) * sub)   # b(m) only when needed (guarded recursion)
            self._f[key] = v
        return v
    def unrank(self, n, r, j, m):
        out = []; m = min(m, n)
        while n > 0:
            bm = self.b(m)
            for k in range(0, n // m + 1):
                if j is not None and k > j: raise AssertionError("rank out of range")
                jj = None if j is None else j - k
                sub = self.f(n - k * m, m - 1, jj)
                w = sub_count(bm, k) * sub
                if r < w:
                    q, r = divmod(r, sub)
                    out += [(m, x) for x in (sub_unrank(bm, k, q) if "strict-multichoose" not in MUT
                                             else RK.mset_unrank(bm, k, q))]
                    n -= k * m; j = jj; m = min(m - 1, n)
                    break
                r -= w
            else:
                raise AssertionError("rank out of range")
        assert r == 0 and j in (None, 0)
        return out
    def rank(self, parts, n, j, m):
        by = {}
        for mm, x in parts: by.setdefault(mm, []).append(x)
        r = 0; m = min(m, n)
        while n > 0:
            bm = self.b(m)
            xs = sorted(by.get(m, []))
            k = len(xs)
            for kk in range(k):
                jj = None if j is None else j - kk
                r += sub_count(bm, kk) * self.f(n - kk * m, m - 1, jj)
            jj = None if j is None else j - k
            r += (sub_rank(xs) if "strict-multichoose" not in MUT else RK.mset_rank(xs)) * self.f(n - k * m, m - 1, jj)
            n -= k * m; j = jj; m = min(m - 1, n)
        return r

_scodes = {}
def scode(node, ctx):
    key = (id(node), ctx)
    c = _scodes.get(key)
    if c is None:
        c = (SubsetCode(lambda m, ctx=ctx: P.arg_coef(ctx, m)), node)
        _scodes[key] = c
    return c[0]

# ====================================================================== unrank / rank extensions
_orig_unrank, _orig_rank, _orig_compile = RK.unrank, RK.rank, P.compile

def unrank(N, ctx, n, r):
    if isinstance(N, Rect):
        tot = N.coef(ctx, n)
        if not 0 <= r < tot: raise IndexError("rank %r outside [0, %r)" % (r, tot))
        for a, b in N._pairs(n):
            fa, gb = N.F.coef(None, a), N.G.coef(None, b)
            w = fa * gb
            if r < w:
                q, s = divmod(r, gb) if "rect-radix" not in MUT else (r % fa, r // fa)
                return ("#", unrank(N.F, None, a, q), unrank(N.G, None, b, s))
            r -= w
        raise AssertionError
    if isinstance(N, Infl):
        m = N._m(n)
        return ("@", N.M, RK.arg_unrank(ctx, m, r))
    if isinstance(N, Restrict):
        tot = N.coef(ctx, n)
        if not 0 <= r < tot: raise IndexError("rank %r outside [0, %r)" % (r, tot))
        if ctx is None: return unrank(N.F, None, n, r)
        if n == 0: return ("A", 1, 0, unrank(N.F, ctx, 0, r))
        M = N.M(n); c = N.infl(ctx, M)
        for k in N.ks(n):
            w = N.F.coef(c, n * M + k)
            if r < w: return ("A", M, k, unrank(N.F, c, n * M + k, r))
            r -= w
        raise AssertionError
    if isinstance(N, StrictSet):
        tot = N.coef(ctx, n)
        if not 0 <= r < tot: raise IndexError("rank %r outside [0, %r)" % (r, tot))
        parts = scode(N, ctx).unrank(n, r, N.k, n)
        return ("E", tuple(sorted(RK.arg_unrank(ctx, m, x) for m, x in parts)))
    if isinstance(N, PrimCyc):
        tot = N.coef(ctx, n)
        if not 0 <= r < tot: raise IndexError("rank %r outside [0, %r)" % (r, tot))
        lw = RK.code("C", N, ctx).lyn_unrank(n, r)
        return ("C", P.min_rotation(tuple(RK.arg_unrank(ctx, m, q) for m, q in lw)))
    return _orig_unrank(N, ctx, n, r)

def rank(N, ctx, n, t):
    if isinstance(N, Rect):
        a, b = order(t[1]), order(t[2])
        r = sum(N.F.coef(None, aa) * N.G.coef(None, bb) for aa, bb in N._pairs(n) if aa < a)
        return r + rank(N.F, None, a, t[1]) * N.G.coef(None, b) + rank(N.G, None, b, t[2])
    if isinstance(N, Infl):
        return RK.arg_rank(ctx, N._m(n), t[2])
    if isinstance(N, Restrict):
        if ctx is None: return rank(N.F, None, n, t)
        if n == 0: return rank(N.F, ctx, 0, t[3])
        _, M, k, u = t
        c = N.infl(ctx, M)
        r = sum(N.F.coef(c, n * M + kk) for kk in N.ks(n) if kk < k)
        return r + rank(N.F, c, n * M + k, u)
    if isinstance(N, StrictSet):
        parts = [(order(u), RK.arg_rank(ctx, order(u), u)) for u in t[1]]
        return scode(N, ctx).rank(parts, n, N.k, n)
    if isinstance(N, PrimCyc):
        letters = tuple((order(u), RK.arg_rank(ctx, order(u), u)) for u in t[1])
        return RK.code("C", N, ctx).lyn_rank(RK.least_rotation(letters))
    return _orig_rank(N, ctx, n, t)

def compile(F, T_, memo=None):
    if memo is None: memo = {}
    if id(F) in memo: return memo[id(F)]
    c = lambda G: compile(G, T_, memo)
    if isinstance(F, ArithProd): N = Rect(c(F.F), c(F.G))
    elif isinstance(F, Restr): N = Restrict(c(F.F), F.A)
    elif isinstance(F, T.Point) and isinstance(F.F, ArithProd):
        # (F box G)* = F* box G*: the point is the cell where the pointed row and column meet
        def iso(s):
            _, (_, f, R), (_, g, Cc) = s
            v, = set(R) & set(Cc)
            return ("p", ("#", f, g), v)
        pF, pG = T.Point(F.F.F), T.Point(F.F.G)      # both alive while compiling (memo is by id)
        N = P.Map(iso, Rect(c(pF), c(pG)), "(FboxG)*")
        N.keep = (pF, pG)
    elif isinstance(F, T.Der) and isinstance(F.F, ArithProd):
        raise P.NotRealised("derivative of an arithmetic product")
    else:
        return _orig_compile(F, T_, memo)
    memo[id(F)] = N
    return N

# the wrappers become the modules' own globals, so the original recursion reaches them
RK.unrank, RK.rank, RK.order, P.compile = unrank, rank, order, compile

# ====================================================================== the asymmetric transform
def asym(N, memo=None):
    """A node tree whose types (at an argument of asymmetric types) are the
    asymmetric types of N.  Sets -> strict sets, cycles -> primitive cycles."""
    if memo is None: memo = {}
    if id(N) in memo: return memo[id(N)]
    a = lambda M: asym(M, memo)
    if isinstance(N, P.Rec):
        R = P.Rec(N.name + "~"); memo[id(N)] = R; R.body = a(N.body); return R
    if isinstance(N, (P.Zero, P.One, P.Atom)): out = N
    elif isinstance(N, P.Sum): out = P.Sum(a(N.F), a(N.G))
    elif isinstance(N, P.Prod): out = P.Prod(a(N.F), a(N.G))
    elif isinstance(N, P.Comp):
        out = P.Comp(a(N.F), N.G if "asym-inner-all" in MUT else a(N.G))
    elif isinstance(N, P.Map): out = P.Map(N.f, a(N.N), N.name)
    elif isinstance(N, P.Seq): out = P.Seq()
    elif isinstance(N, P.Set): out = N if "asym-set-multi" in MUT else StrictSet(N.k)
    elif isinstance(N, P.Cyc): out = PrimCyc()
    elif isinstance(N, Rect): out = Rect(a(N.F), a(N.G))
    elif isinstance(N, Restrict): out = Restrict(a(N.F), N.A)
    else: raise P.NotRealised("asymmetric part of " + type(N).__name__)
    memo[id(N)] = out
    return out

# ====================================================================== rankers
class _Base:
    def count(self, n):
        for k in range(n + 1): self.N.coef(None, k)
        return self.N.coef(None, n)
    def unrank(self, n, r):
        self.count(n)
        return unrank(self.N, None, n, r)
    def rank(self, term):
        n = order(term)
        self.count(n)
        return rank(self.N, None, n, term)
    def build(self, term):
        it = iter(range(10 ** 9))
        s = self.N.build(None, term, it)
        used = next(it)
        return self.F.transport(s, {i: i for i in range(used)})

class OpRanker(_Base):
    def __init__(self, F, T_=T):
        self.F, self.N = F, compile(F, T_)

class AsymRanker(_Base):
    def __init__(self, F, T_=T):
        self.F, self.N = F, asym(compile(F, T_))

def reset():
    _scodes.clear(); RK.reset()
