"""A bijective ranking of isomorphism types from type-series data.

For species expressions over 1, X, E, E_k, L, C, S with +, ., o (G[0] empty),
derivative, pointing and guarded recursion, compiled by polya-sampling's
polya.py (loaded unchanged), this module gives

  R = Ranker(F, T)      (Cartesian products are refused, as in polya.py)
  R.count(n)            t_n, the number of isomorphism types of order n
  R.unrank(n, r)        for 0 <= r < t_n, a polya canonical term of a type
  R.rank(term)          its inverse
  R.build(term)         an F-structure on [n] of that type (polya's build)

Every node is evaluated at an argument w (polya's context).  The codes:
  +, ., L          mixed radix over the unique decomposition
  o                F's code at the argument Phi_G(w)
  E, E_k           Phi_E(w) = prod_m (1 - x^m)^(-a_m): for m = n, n-1, ..., 1
                   the multiplicity k of order-m elements, then the k-multiset
                   of [0, a_m) by the combinatorial number system
  C                necklace = primitive necklace repeated d times; primitive
                   necklaces = Lyndon words over letters (order, rank); Lyndon
                   words ranked by the Garsia-Milne involution principle between
                   the word code and the multiset code of Chen-Fox-Lyndon
                   factorisations
Standard library only.  MUT holds names of deliberately wrong rules (witness).
"""
import sys, os
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "polya-recursive-sampling"))
import polya as P

sys.setrecursionlimit(1000000)
MUT = set()
CYCLIC = "lex"          # "lex": lexicographic Lyndon ranking; "gm": Garsia-Milne
STATS = {"chain_steps": 0, "lyn_rank_calls": 0, "max_chain": 0, "by_s": {}}

def _note(s, steps):
    STATS["chain_steps"] += steps; STATS["lyn_rank_calls"] += 1
    STATS["max_chain"] = max(STATS["max_chain"], steps)
    row = STATS["by_s"].setdefault(s, [0, 0, 0])      # max, total, calls
    row[0] = max(row[0], steps); row[1] += steps; row[2] += 1

def order(t):
    """Number of atoms ('x',) in a canonical term = its order."""
    if t == ("x",): return 1
    return sum(order(u) for u in t if isinstance(u, tuple))

# ------------------------------------------------------------------ multisets
def mset_count(a, k):
    if "ms-binom" in MUT: return comb(a, k)
    if a == 0: return 1 if k == 0 else 0
    return comb(a + k - 1, k)

def mset_rank(xs):
    """Sorted k-multiset x_0 <= ... <= x_{k-1} of [0, a) -> [0, C(a+k-1, k))."""
    if "ms-no-shift" in MUT: return sum(comb(x, i + 1) for i, x in enumerate(xs))
    return sum(comb(x + i, i + 1) for i, x in enumerate(xs))

def mset_unrank(a, k, q):
    out = [0] * k
    top = a + k - 1                      # c_i = x_i + i < a + k - 1
    for i in range(k - 1, -1, -1):
        lo, hi = i, top                  # largest c in [i, top) with C(c, i+1) <= q
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if comb(mid, i + 1) <= q: lo = mid
            else: hi = mid
        c = lo
        q -= comb(c, i + 1)
        out[i] = c - (0 if "ms-no-shift" in MUT else i)
        top = c
    assert q == 0
    return out

class MultisetCode:
    """Multisets of elements graded by order m >= 1, with a(m) elements of order m
    (each identified by its rank in [0, a(m))).  f(n, m, j): multisets of total
    order n, all parts of order <= m, with j parts (j None: any number)."""
    def __init__(self, a):
        self.a, self._f = a, {}
    def f(self, n, m, j):
        m = min(m, n)
        if n == 0: return 1 if j in (None, 0) else 0
        if m <= 0 or j == 0: return 0
        if j is not None and "set-k-cap" in MUT: j = None
        key = (n, m, j)
        v = self._f.get(key)
        if v is None:
            am = self.a(m)
            v = 0
            for k in range(0, n // m + 1):
                if j is not None and k > j: break
                sub = self.f(n - k * m, m - 1, None if j is None else j - k)
                if sub: v += mset_count(am, k) * sub
            self._f[key] = v
        return v
    def unrank(self, n, r, j, m):
        """-> list of (order, element rank), orders non-increasing."""
        out = []
        m = min(m, n)
        while n > 0:
            assert m >= 1
            am = self.a(m)
            for k in range(0, n // m + 1):
                if j is not None and k > j: raise AssertionError("rank out of range")
                jj = None if j is None else j - k
                sub = self.f(n - k * m, m - 1, jj)
                w = mset_count(am, k) * sub
                if r < w:
                    q, r = divmod(r, sub)
                    out += [(m, x) for x in mset_unrank(am, k, q)]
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
        r = 0
        m = min(m, n)
        while n > 0:
            am = self.a(m)
            xs = sorted(by.get(m, []))
            k = len(xs)
            for kk in range(k):
                jj = None if j is None else j - kk
                r += mset_count(am, kk) * self.f(n - kk * m, m - 1, jj)
            jj = None if j is None else j - k
            r += mset_rank(xs) * self.f(n - k * m, m - 1, jj)
            n -= k * m; j = jj; m = min(m - 1, n)
        return r

# ------------------------------------------------------------------ words and Lyndon words
def duval(w):
    """Chen-Fox-Lyndon factorisation of a word (tuple of comparable letters):
    Lyndon factors l_1 >= l_2 >= ... (Duval's algorithm)."""
    out, i, n = [], 0, len(w)
    while i < n:
        j, k = i + 1, i
        while j < n and w[k] <= w[j]:
            k = i if w[k] < w[j] else k + 1
            j += 1
        while i <= k:
            out.append(tuple(w[i:i + j - k])); i += j - k
    return out

def word_order(w):
    return sum(m for m, _ in w)

class Letters:
    """Words over letters (m, q), q in [0, a(m)): the L-code, Lyndon counts and the
    Garsia-Milne ranking of Lyndon words."""
    def __init__(self, a):
        self.a = a
        self._l = {0: 1}
        self._lyn = {}
        self.B = MultisetCode(self.lyn)       # multisets of Lyndon words
        self._lr, self._lu = {}, {}
    def l(self, s):
        v = self._l.get(s)
        if v is None:
            v = sum(self.a(m) * self.l(s - m) for m in range(1, s + 1))
            self._l[s] = v
        return v
    def nonlyn(self, s):
        """Words of order s with >= 2 CFL factors = multisets of Lyndon words of
        order < s with total s (parts <= s-1)."""
        return self.B.f(s, s - 1, None)
    def lyn(self, s):
        v = self._lyn.get(s)
        if v is None:
            v = self.l(s) - self.nonlyn(s)
            self._lyn[s] = v
        return v
    # word code phi: first letter's order, its rank, then the rest
    def phi(self, w):
        r, s = 0, word_order(w)
        for m, q in w:
            for mm in range(1, m):
                r += self.a(mm) * self.l(s - mm)
            r += q * self.l(s - m)
            s -= m
        return r
    def phi_inv(self, s, r):
        out = []
        while s > 0:
            for m in range(1, s + 1):
                sub = self.l(s - m)
                w = self.a(m) * sub
                if r < w:
                    q, r = divmod(r, sub)
                    out.append((m, q)); s -= m
                    break
                r -= w
            else:
                raise AssertionError("word rank out of range")
        return tuple(out)
    def _concat(self, parts):
        lw = [self.lyn_unrank(m, q) for m, q in parts]
        lw.sort(reverse=True)                   # CFL order: non-increasing
        return tuple(x for f in lw for x in f)
    def lyn_rank(self, w):
        """Lyndon word -> [0, lyn(s)).  Chain: phi(w) < |B_s| means phi(w) is the
        code of a non-Lyndon word b; continue from the word phi^{-1}(psi(b))... (here
        from the word whose phi is psi^{-1}'s image).  See the record, Theorem 3.2."""
        key = w
        if key in self._lr: return self._lr[key]
        s = word_order(w)
        nb = self.nonlyn(s)
        r = self.phi(w)
        steps = 0
        if "lyn-no-chain" not in MUT:
            while r < nb:
                parts = self.B.unrank(s, r, None, s - 1)
                r = self.phi(self._concat(parts))
                steps += 1
        _note(s, steps)
        out = r - nb
        self._lr[key] = out
        return out
    def lyn_unrank(self, s, q):
        key = (s, q)
        if key in self._lu: return self._lu[key]
        nb = self.nonlyn(s)
        w = self.phi_inv(s, q + nb)
        steps = 0
        while True:
            fac = duval(w)
            if len(fac) == 1 or "lyn-no-chain" in MUT: break
            parts = [(word_order(f), self.lyn_rank(f)) for f in fac]
            w = self.phi_inv(s, self.B.rank(parts, s, None, s - 1))
            steps += 1
        _note(s, steps)
        self._lu[key] = w
        return w


def mobius(n):
    m, k, p = 1, n, 2
    while p * p <= k:
        if k % p == 0:
            k //= p
            if k % p == 0: return 0
            m = -m
        p += 1
    return -m if k > 1 else m

class LexLyndon(Letters):
    """Lyndon words of order s over letters (m, q) ranked in lexicographic order.

    count_le(v) = #{Lyndon words of order s that are <= v} = lyn(s) - G(v), where
    G(v) is the number of primitive necklaces all of whose rotations are > v.  A
    periodic word z = y^oo has all rotations > v iff it avoids the patterns
    v[:j]c (c < v[j]) and v; the automaton of those patterns has states
    0..|v|-1 and, from state j with border chain J and M_j = max{v[j'] : j' in J},
    an edge to 0 for each letter c > M_j, one 'advance' edge on c = M_j, and death
    otherwise.  Words y (fixed start) whose periodic extension avoids the patterns
    are closed walks, one each, so with W(t) = sum over them weighted by the order
    of the first letter,  sum_t W(t) x^t = x d/dx (-log det(I - M(x))),
    det(I - M) = (1 - R(x)) * prod_{advance cycles C} (1 - x^{|C|}),
    R the first-return series at state 0; and G(v) = (1/s) sum_{d|s} mu(d) W(s/d)."""
    def maxletter(self, rem):
        for m in range(rem, 0, -1):
            if self.a(m) and self.l(rem - m): return (m, self.a(m) - 1)
        return None
    def maxext(self, p, s):
        p = list(p); rem = s - word_order(p)
        while rem > 0:
            c = self.maxletter(rem)
            p.append(c); rem -= c[0]
        return tuple(p)
    def G(self, v):
        s = word_order(v)
        K = len(v)
        # failure function (KMP) over letters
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
            if "lex-longest-only" in MUT: M = v[j]
            Mx[j] = M
            js = max(jj for jj in J if v[jj] == M) if "lex-longest-only" not in MUT else j
            nxt[j] = js + 1 if js + 1 < K else None          # None: dead (v occurs)
        def gt(j):                                            # orders of letters > M_j
            mM, qM = Mx[j]
            out = [0] * (s + 1)
            for m in range(mM, s + 1):
                out[m] = self.a(m) - qM - 1 if m == mM else self.a(m)
            return out
        # R: walks from 0 along advance edges (deterministic), then a gt-edge to 0
        R = [0] * (s + 1)
        j, o = 0, 0
        while True:
            g = gt(j)
            for m in range(1, s + 1 - o):
                if g[m]: R[o + m] += g[m]
            if nxt[j] is None: break
            o += Mx[j][0]
            if o >= s: break
            j = nxt[j]
        # advance cycles among states 1..K-1 (functional graph on advance edges)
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
        if s in cyc_orders: STATS["cycle_of_order_s"] = STATS.get("cycle_of_order_s", 0) + 1
        if cyc_orders: STATS["cycles_seen"] = STATS.get("cycles_seen", 0) + 1
        # W(t) = [x^t] x R'/(1 - R) + sum over cycles; Q = 1/(1 - R)
        Q = [0] * (s + 1); Q[0] = 1
        for t in range(1, s + 1):
            Q[t] = sum(R[m] * Q[t - m] for m in range(1, t + 1))
        W = [0] * (s + 1)
        for t in range(1, s + 1):
            W[t] = sum(m * R[m] * Q[t - m] for m in range(1, t + 1))
            for w in cyc_orders:
                if t % w == 0 and "lex-no-cycles" not in MUT: W[t] += w
        tot = sum(mobius(d) * W[s // d] for d in range(1, s + 1) if s % d == 0 and ("lex-no-mobius" not in MUT or d == 1))
        assert tot % s == 0 or "lex-no-mobius" in MUT, "necklace count not integral"
        return tot // s
    def count_le(self, v):
        return self.lyn(word_order(v)) - self.G(v)
    def lyn_rank(self, w):
        STATS["lyn_rank_calls"] += 1
        return self.count_le(w) - 1
    def lyn_unrank(self, s, q):
        target = q + 1
        p = []
        while word_order(p) < s:
            rem = s - word_order(p)
            chosen = None
            for m in range(1, rem + 1):
                am = self.a(m)
                if not am or not self.l(rem - m): continue
                if self.count_le(self.maxext(p + [(m, am - 1)], s)) >= target:
                    lo, hi = -1, am - 1                       # smallest q with count >= target
                    while hi - lo > 1:
                        mid = (lo + hi) // 2
                        if self.count_le(self.maxext(p + [(m, mid)], s)) >= target: hi = mid
                        else: lo = mid
                    chosen = (m, hi); break
            if chosen is None: raise AssertionError("Lyndon rank out of range")
            p.append(chosen)
        return tuple(p)

# ------------------------------------------------------------------ argument helpers
def arg_unrank(ctx, m, r):
    if ctx is None:
        assert m == 1 and r == 0
        return ("x",)
    return unrank(ctx[0], ctx[1], m, r)

def arg_rank(ctx, m, t):
    if ctx is None: return 0
    return rank(ctx[0], ctx[1], m, t)

_codes = {}
def code(kind, node, ctx):
    key = (kind, id(node), ctx)
    c = _codes.get(key)
    if c is None:
        a = lambda m, ctx=ctx: P.arg_coef(ctx, m)
        c = MultisetCode(a) if kind == "E" else (Letters(a) if CYCLIC == "gm" else LexLyndon(a))
        _codes[key] = (c, node)               # keep node alive so id() stays unique
        return c
    return c[0]

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

# ------------------------------------------------------------------ unrank / rank
def unrank(N, ctx, n, r):
    tot = N.coef(ctx, n)
    if not 0 <= r < tot: raise IndexError("rank %r outside [0, %r)" % (r, tot))
    if isinstance(N, P.One): return ("1",)
    if isinstance(N, P.Atom): return arg_unrank(ctx, n, r)
    if isinstance(N, P.Sum):
        f = N.F.coef(ctx, n)
        if "sum-swap" in MUT: f = N.G.coef(ctx, n)
        return ("+", 0, unrank(N.F, ctx, n, r)) if r < f else ("+", 1, unrank(N.G, ctx, n, r - f))
    if isinstance(N, P.Prod):
        ws = P.conv_terms(N.F, N.G, ctx, n)
        for i, w in enumerate(ws):
            if r < w:
                g = N.G.coef(ctx, n - i)
                if "prod-radix" in MUT: g = N.F.coef(ctx, i)
                q, s = divmod(r, g)
                return (".", unrank(N.F, ctx, i, q), unrank(N.G, ctx, n - i, s))
            r -= w
    if isinstance(N, P.Comp): return unrank(N.F, (N.G, ctx), n, r)
    if isinstance(N, P.Map): return unrank(N.N, ctx, n, r)
    if isinstance(N, P.Rec): return unrank(N.body, ctx, n, r)
    if isinstance(N, P.Set):
        parts = code("E", N, ctx).unrank(n, r, N.k, n)
        return ("E", tuple(sorted(arg_unrank(ctx, m, x) for m, x in parts)))
    if isinstance(N, P.Seq):
        out = []
        while n > 0:
            for m in range(1, n + 1):
                sub = N.coef(ctx, n - m)
                w = P.arg_coef(ctx, m) * sub
                if r < w:
                    q, r = divmod(r, sub)
                    out.append(arg_unrank(ctx, m, q)); n -= m
                    break
                r -= w
        return ("L", tuple(out))
    if isinstance(N, P.Cyc):
        Lt = code("C", N, ctx)
        for d in divisors(n):
            w = Lt.lyn(n // d)
            if r < w:
                lw = Lt.lyn_unrank(n // d, r)
                beads = tuple(arg_unrank(ctx, m, q) for m, q in lw)
                if "cyc-d1-only" not in MUT: beads = beads * d
                return ("C", P.min_rotation(beads))
            r -= w
    raise P.NotRealised(type(N).__name__)

def least_rotation(w):
    k = len(w)
    return min(w[i:] + w[:i] for i in range(k))

def rank(N, ctx, n, t):
    if isinstance(N, P.One): return 0
    if isinstance(N, P.Atom): return arg_rank(ctx, n, t)
    if isinstance(N, P.Sum):
        if t[1] == 0: return rank(N.F, ctx, n, t[2])
        return N.F.coef(ctx, n) + rank(N.G, ctx, n, t[2])
    if isinstance(N, P.Prod):
        i = order(t[1])
        ws = P.conv_terms(N.F, N.G, ctx, n)
        return sum(ws[:i]) + rank(N.F, ctx, i, t[1]) * N.G.coef(ctx, n - i) + rank(N.G, ctx, n - i, t[2])
    if isinstance(N, P.Comp): return rank(N.F, (N.G, ctx), n, t)
    if isinstance(N, P.Map): return rank(N.N, ctx, n, t)
    if isinstance(N, P.Rec): return rank(N.body, ctx, n, t)
    if isinstance(N, P.Set):
        parts = []
        for u in t[1]:
            m = order(u)
            parts.append((m, arg_rank(ctx, m, u)))
        return code("E", N, ctx).rank(parts, n, N.k, n)
    if isinstance(N, P.Seq):
        r = 0
        for u in t[1]:
            m = order(u)
            for mm in range(1, m):
                r += P.arg_coef(ctx, mm) * N.coef(ctx, n - mm)
            if "seq-no-offset" in MUT: r -= sum(P.arg_coef(ctx, mm) * N.coef(ctx, n - mm) for mm in range(1, m))
            r += arg_rank(ctx, m, u) * N.coef(ctx, n - m)
            n -= m
        return r
    if isinstance(N, P.Cyc):
        Lt = code("C", N, ctx)
        letters = []
        for u in t[1]:
            m = order(u)
            letters.append((m, arg_rank(ctx, m, u)))
        w = least_rotation(tuple(letters))
        k = len(w)
        p = next(p for p in divisors(k) if w[p:] + w[:p] == w)
        d = k // p
        r = sum(Lt.lyn(n // dd) for dd in divisors(n) if dd < d)
        return r + Lt.lyn_rank(w[:p])
    raise P.NotRealised(type(N).__name__)

class Ranker:
    def __init__(self, F, T):
        self.S = P.Sampler(F, T)
        self.N = self.S.N
    def count(self, n):
        return self.S.count(n)
    def unrank(self, n, r):
        self.count(n)
        return unrank(self.N, None, n, r)
    def rank(self, term):
        n = order(term)
        self.count(n)
        return rank(self.N, None, n, term)
    def build(self, term):
        return self.S.build(term)

def reset():
    _codes.clear()
    for k in list(STATS): STATS[k] = {} if k == "by_s" else 0
