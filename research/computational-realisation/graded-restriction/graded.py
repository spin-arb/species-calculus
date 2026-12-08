"""A code graded by (order, pieces) for cardinality restriction under substitution,
realised as operation-types' order inflation read through its encoding.

operation-types section 3 ranks the types of F_A o W through F o W~, W~ = X.W(X^M),
reading order nM + k for the types of order n with k pieces, M = n + 1.  The map
(n, k) -> nM + k is an additive encoding of the bivariate grading, injective and
order-preserving on {0 <= k <= n < M} (record, Lemma 1), so the inflated univariate
recurrences *are* the bivariate ones.  The cost of section 3 comes from three
things that the encoding does not need, each removed here at run time:

  (i)   one inflation context per order n (M = n + 1): here M = the smallest power
        of two >= n + 1, so one context serves every order in a dyadic band;
  (ii)  dense loops over every order <= nM: inside an inflated context, loops over
        argument orders run over the candidate orders only (mM + 1 directly under
        the inflation; the reachable set {qM + r : 1 <= r <= q} below it);
  (iii) coefficients at unreachable orders: returned as 0 without recursion;
  and   (iv) Lyndon words are counted by the Moebius formula instead of the
        multiset code of Chen-Fox-Lyndon factorisations, and the lexicographic
        Lyndon counter's series are kept sparse over reachable orders.

Contexts not under an inflation run the original code unchanged.  operation-types'
optypes.py (and through it typegen.py, polya.py, rank.py) is loaded unchanged.

API
  ON                      True: graded code; False: operation-types' code exactly
  graded_table(F, W, n)   [t(n, 1), ..., t(n, n)]: types of F o W of order n with k pieces
  O.OpRanker(...)         as before; count / unrank / rank / build go through the patches
Standard library only.  MUT holds names of deliberately wrong rules (witness).
"""
import sys, os, bisect
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "..", "operation-type-ranking")
if p not in sys.path: sys.path.insert(0, p)
import optypes as O
T, P, RK = O.T, O.P, O.RK
from math import comb

MUT = set()
OFF = set()        # ablation: steps switched off ("dyadic", "loops", "short", "lyndon")
ON = True
STATS = {"short_circuits": 0}

# ====================================================================== the encoding
def dyadic(n):
    """Smallest power of two >= n + 1 (>= 2)."""
    M = 2
    while M < n + 1: M *= 2
    return M

def reachable(N, M):
    """N is the image of a grade (q, r) with 1 <= r <= q (or N = 0), for N < M^2."""
    if N == 0 or N >= M * M: return True
    q, r = divmod(N, M)
    if "reach-strict" in MUT: return 1 <= r < q
    return 1 <= r <= q

_inflM = {}
def infl_of(ctx):
    """M of the nearest inflation context on the argument chain, or None."""
    if ctx is None: return None
    v = _inflM.get(ctx, 0)
    if v == 0:
        x, v = ctx, None
        while x is not None:
            if isinstance(x[0], O.Infl): v = x[0].M; break
            x = x[1]
        _inflM[ctx] = v
    return v

_reach = {}
def reach_list(M, N):
    """Sorted reachable orders 1..N (N < M^2: the grades; beyond: every order)."""
    L = _reach.get(M)
    if L is None:
        L = [q * M + r for q in range(1, M) for r in range(1, q + 1) if "reach-strict" not in MUT or r < q]
        _reach[M] = L
    if N < M * M: return L[:bisect.bisect_right(L, N)]
    return L + list(range(M * M, N + 1))

def cands(ctx, N):
    """Candidate orders of argument types at ctx up to N (a superset of the support)."""
    if N < 1: return []
    if ctx is None: return [1]
    if "loops" in OFF: return range(1, N + 1)
    if isinstance(ctx[0], O.Infl):
        M = ctx[0].M
        top = (N - 1) // M
        if "cand-drop" in MUT: top -= 1
        return [m * M + 1 for m in range(1, top + 1)]
    M = infl_of(ctx)
    if M is None: return range(1, N + 1)
    return reach_list(M, N)

def prev_cand(ctx, x):
    """Largest candidate order <= x (0 if none), for graded contexts."""
    if x < 1: return 0
    if "loops" in OFF: return x
    if isinstance(ctx[0], O.Infl):
        M = ctx[0].M
        q = (x - 1) // M
        return q * M + 1 if q >= 1 else 0
    M = infl_of(ctx)
    if x >= M * M: return x
    q, r = divmod(x, M)
    if 1 <= r <= q: return x
    if r == 0: q -= 1
    return q * M + q if q >= 1 else 0

def graded(ctx):
    return ON and ctx is not None and infl_of(ctx) is not None

def reset():
    O.reset(); _inflM.clear(); _reach.clear(); STATS["short_circuits"] = 0

# ====================================================================== (i) dyadic M
_orig_M = O.Restrict.M
def _M(self, n):
    if not ON or "dyadic" in OFF: return _orig_M(self, n)
    if "M-n-minus-1" in MUT: return max(n - 1, 1)
    return dyadic(n)
O.Restrict.M = _M

# ====================================================================== (iii) unreachable orders
_orig_coef = P.Node.coef
def _coef(self, ctx, n):
    if n >= 1 and "short" not in OFF and graded(ctx) and not isinstance(self, O.Infl) and not reachable(n, infl_of(ctx)):
        STATS["short_circuits"] += 1
        return 0
    return _orig_coef(self, ctx, n)
P.Node.coef = _coef

# ====================================================================== (ii) polya recurrences
_orig_set_terms, _orig_set_e = P.Set._terms, P.Set.e
def _set_terms(self, ctx, n, j):
    if not graded(ctx): return _orig_set_terms(self, ctx, n, j)
    out = []
    for l in range(1, (n if j is None else min(j, n)) + 1):
        for m in cands(ctx, n // l):
            if j is None:
                r = self.e(ctx, n - l * m, None)
                a = P.arg_coef(ctx, m) if r else 0
                out.append((m * a * r, l, m))
            else:
                r = self.e(ctx, n - l * m, j - l)
                a = P.arg_coef(ctx, m) if r else 0
                out.append((a * r, l, m))
    return out
def _set_e(self, ctx, n, j):
    if n >= 1 and "short" not in OFF and graded(ctx) and not reachable(n, infl_of(ctx)): return 0
    return _orig_set_e(self, ctx, n, j)
P.Set._terms, P.Set.e = _set_terms, _set_e

_orig_seq_terms = P.Seq._terms
def _seq_terms(self, ctx, n):
    if not graded(ctx): return _orig_seq_terms(self, ctx, n)
    out = []
    for m in cands(ctx, n):
        r = self.coef(ctx, n - m)
        out.append((P.arg_coef(ctx, m) * r if r else 0, m))
    return out
P.Seq._terms = _seq_terms

_orig_rho, _orig_dterms = P.Cyc._rho_terms, P.Cyc._d_terms
def _rho_terms(self, ctx, s):
    if not graded(ctx): return _orig_rho(self, ctx, s)
    out = []
    if not reachable(s, infl_of(ctx)): return out
    for m in cands(ctx, s):
        r = self.L.coef(ctx, s - m)
        a = P.arg_coef(ctx, m) if r else 0
        out.append((m * a * r, m))
    return out
P.Cyc._rho_terms = _rho_terms

# ====================================================================== (ii) rank.py codes
_orig_code = RK.code
def _code(kind, node, ctx):
    c = _orig_code(kind, node, ctx)
    c._ctx = ctx
    if isinstance(c, RK.Letters): c.B._ctx = ctx; c.B._words = True
    return c
RK.code = _code

def _gctx(code):
    ctx = getattr(code, "_ctx", None)
    return ctx if graded(ctx) else None

def _mprev(code, ctx, x):
    """Largest order <= x that can carry an element of the code's alphabet."""
    if getattr(code, "_words", False):          # alphabet of Lyndon words: reachable orders
        M = infl_of(ctx)
        if x < 1: return 0
        if "loops" in OFF: return x
        if x >= M * M: return x
        q, r = divmod(x, M)
        if 1 <= r <= q: return x
        if r == 0: q -= 1
        return q * M + q if q >= 1 else 0
    return prev_cand(ctx, x)

_orig_ms_f, _orig_ms_unrank, _orig_ms_rank = RK.MultisetCode.f, RK.MultisetCode.unrank, RK.MultisetCode.rank
def _ms_f(self, n, m, j):
    ctx = _gctx(self)
    if ctx is None: return _orig_ms_f(self, n, m, j)
    if n == 0: return 1 if j in (None, 0) else 0
    if not reachable(n, infl_of(ctx)): return 0
    m = _mprev(self, ctx, min(m, n))
    if m <= 0 or j == 0: return 0
    key = (n, m, j)
    v = self._f.get(key)
    if v is None:
        am = self.a(m)
        v = 0
        for k in range(0, n // m + 1):
            if j is not None and k > j: break
            sub = self.f(n - k * m, m - 1, None if j is None else j - k)
            if sub: v += RK.mset_count(am, k) * sub
        self._f[key] = v
    return v
def _ms_unrank(self, n, r, j, m):
    ctx = _gctx(self)
    if ctx is None: return _orig_ms_unrank(self, n, r, j, m)
    out = []
    m = _mprev(self, ctx, min(m, n))
    while n > 0:
        assert m >= 1
        am = self.a(m)
        for k in range(0, n // m + 1):
            if j is not None and k > j: raise AssertionError("rank out of range")
            jj = None if j is None else j - k
            sub = self.f(n - k * m, m - 1, jj)
            w = RK.mset_count(am, k) * sub
            if r < w:
                q, r = divmod(r, sub)
                out += [(m, x) for x in RK.mset_unrank(am, k, q)]
                n -= k * m; j = jj; m = _mprev(self, ctx, min(m - 1, n))
                break
            r -= w
        else:
            raise AssertionError("rank out of range")
    assert r == 0 and j in (None, 0)
    return out
def _ms_rank(self, parts, n, j, m):
    ctx = _gctx(self)
    if ctx is None: return _orig_ms_rank(self, parts, n, j, m)
    by = {}
    for mm, x in parts: by.setdefault(mm, []).append(x)
    r = 0
    m = _mprev(self, ctx, min(m, n))
    while n > 0:
        am = self.a(m)
        xs = sorted(by.get(m, []))
        k = len(xs)
        for kk in range(k):
            jj = None if j is None else j - kk
            r += RK.mset_count(am, kk) * self.f(n - kk * m, m - 1, jj)
        jj = None if j is None else j - k
        r += RK.mset_rank(xs) * self.f(n - k * m, m - 1, jj)
        n -= k * m; j = jj; m = _mprev(self, ctx, min(m - 1, n))
    return r
RK.MultisetCode.f, RK.MultisetCode.unrank, RK.MultisetCode.rank = _ms_f, _ms_unrank, _ms_rank

# ---------------------------------------------------------------- words, Lyndon words
_orig_l, _orig_lyn = RK.Letters.l, RK.Letters.lyn
def _l(self, s):
    ctx = _gctx(self)
    if ctx is None: return _orig_l(self, s)
    v = self._l.get(s)
    if v is None:
        if s >= 1 and not reachable(s, infl_of(ctx)): v = 0
        else: v = sum(self.a(m) * self.l(s - m) for m in cands(ctx, s))
        self._l[s] = v
    return v
RK.Letters.l = _l

def _lyn_mobius(self, s):
    """s lyn(s) = sum_{d | s} mu(s/d) p(d),  p(d) = [x^d] x A'/(1 - A) = sum_m m a_m l_{d-m}."""
    ctx = _gctx(self)
    if ctx is None or "lyndon" in OFF or not isinstance(self, RK.LexLyndon): return _orig_lyn(self, s)
    v = self._lyn.get(s)
    if v is None:
        if s >= 1 and not reachable(s, infl_of(ctx)): v = 0
        else:
            tot = 0
            for d in range(1, s + 1):
                if s % d: continue
                if not reachable(d, infl_of(ctx)): continue
                pd = sum(m * self.a(m) * self.l(d - m) for m in cands(ctx, d))
                mu = RK.mobius(d) if "mobius-swap" in MUT else RK.mobius(s // d)
                tot += mu * pd
            assert tot % s == 0 or "mobius-swap" in MUT, "Lyndon count not integral"
            v = tot // s
        self._lyn[s] = v
    return v
RK.Letters.lyn = _lyn_mobius

_orig_maxletter, _orig_G, _orig_lyn_unrank = RK.LexLyndon.maxletter, RK.LexLyndon.G, RK.LexLyndon.lyn_unrank
def _maxletter(self, rem):
    ctx = _gctx(self)
    if ctx is None: return _orig_maxletter(self, rem)
    for m in reversed(cands(ctx, rem)):
        if self.a(m) and self.l(rem - m): return (m, self.a(m) - 1)
    return None
RK.LexLyndon.maxletter = _maxletter

def _G(self, v):
    """type-ranking's G(v) (Lyndon words of order s all of whose rotations are > v),
    with the series kept sparse over reachable orders.  Same automaton, same
    determinant factorisation, same Moebius sum; only zero terms are skipped."""
    ctx = _gctx(self)
    if ctx is None or "lyndon" in OFF: return _orig_G(self, v)
    Mi = infl_of(ctx)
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
        Mm = max(v[jj] for jj in J)
        Mx[j] = Mm
        js = max(jj for jj in J if v[jj] == Mm)
        nxt[j] = js + 1 if js + 1 < K else None
    letters = [m for m in cands(ctx, s) if self.a(m)]
    def gt(j):
        mM, qM = Mx[j]
        out = {}
        for m in letters:
            if m < mM: continue
            c = self.a(m) - qM - 1 if m == mM else self.a(m)
            if c: out[m] = c
        return out
    R = {}
    j, o = 0, 0
    while True:
        for m, c in gt(j).items():
            if m <= s - o: R[o + m] = R.get(o + m, 0) + c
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
    Rk = sorted(R)
    Q = {0: 1}
    for t in reach_list(Mi, s):
        acc = 0
        for m in Rk:
            if m > t: break
            q = Q.get(t - m)
            if q: acc += R[m] * q
        if acc: Q[t] = acc
    def W(t):
        w = sum(m * R[m] * Q.get(t - m, 0) for m in Rk if m <= t)
        for c in cyc_orders:
            if t % c == 0: w += c
        return w
    tot = sum(RK.mobius(d) * W(s // d) for d in range(1, s + 1) if s % d == 0)
    assert tot % s == 0, "necklace count not integral"
    return tot // s
RK.LexLyndon.G = _G

def _lyn_unrank(self, s, q):
    ctx = _gctx(self)
    if ctx is None: return _orig_lyn_unrank(self, s, q)
    target = q + 1
    p = []
    while RK.word_order(p) < s:
        rem = s - RK.word_order(p)
        chosen = None
        for m in cands(ctx, rem):
            am = self.a(m)
            if not am or not self.l(rem - m): continue
            if self.count_le(self.maxext(p + [(m, am - 1)], s)) >= target:
                lo, hi = -1, am - 1
                while hi - lo > 1:
                    mid = (lo + hi) // 2
                    if self.count_le(self.maxext(p + [(m, mid)], s)) >= target: hi = mid
                    else: lo = mid
                chosen = (m, hi); break
        if chosen is None: raise AssertionError("Lyndon rank out of range")
        p.append(chosen)
    return tuple(p)
RK.LexLyndon.lyn_unrank = _lyn_unrank

# ====================================================================== sequences in unrank / rank
_o_unrank, _o_rank = O.unrank, O.rank
def unrank(N, ctx, n, r):
    if isinstance(N, P.Seq) and graded(ctx):
        tot = N.coef(ctx, n)
        if not 0 <= r < tot: raise IndexError("rank %r outside [0, %r)" % (r, tot))
        out = []
        while n > 0:
            for m in cands(ctx, n):
                sub = N.coef(ctx, n - m)
                w = P.arg_coef(ctx, m) * sub
                if r < w:
                    q, r = divmod(r, sub)
                    out.append(RK.arg_unrank(ctx, m, q)); n -= m
                    break
                r -= w
            else:
                raise AssertionError("rank out of range")
        return ("L", tuple(out))
    return _o_unrank(N, ctx, n, r)

def rank(N, ctx, n, t):
    if isinstance(N, P.Seq) and graded(ctx):
        r = 0
        for u in t[1]:
            m = O.order(u)
            for mm in cands(ctx, m - 1):
                r += P.arg_coef(ctx, mm) * N.coef(ctx, n - mm)
            r += RK.arg_rank(ctx, m, u) * N.coef(ctx, n - m)
            n -= m
        return r
    return _o_rank(N, ctx, n, t)

RK.unrank, RK.rank, O.unrank, O.rank = unrank, rank, unrank, rank

# ====================================================================== the k-graded table
ALL = O.Card(lambda k: True, "all")
def graded_table(F, W, n, R=None):
    """[t(n, 1), ..., t(n, n)]: the types of F o W of order n with k pieces, read off
    one inflated context (Lemma 1).  F, W typegen species, W[empty] empty."""
    if R is None: R = O.OpRanker(T.Comp(O.Restr(F, ALL), W))
    N = R.N
    while isinstance(N, P.Map): N = N.N
    assert isinstance(N, P.Comp) and isinstance(N.F, O.Restrict), type(N)
    node, ctx = N.F, (N.G, None)
    M = node.M(n)
    c = node.infl(ctx, M)
    return [node.F.coef(c, n * M + k) for k in range(1, n + 1)]

def erase_M(t):
    """A term with the inflation parameter erased (('A', M, k, u) -> ('A', k, u); ('@', M, x) -> ('@', x))."""
    if not isinstance(t, tuple): return t
    if t and t[0] == "A" and len(t) == 4: return ("A", t[2], erase_M(t[3]))
    if t and t[0] == "@" and len(t) == 3: return ("@", erase_M(t[2]))
    return tuple(erase_M(u) for u in t)
