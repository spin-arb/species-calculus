"""The Lyndon unrank below an inflation, with its necklace counter run in the
dual cone of the target grade; and operation-types' strict-set code run sparsely.

graded-restriction's graded.py reads operation-types' inflation code through its
encoding (n, k) -> nM + k.  Profiling its slowest case (one unrank of C_odd o A,
n = 80) puts 99.6% of the time inside G(v), type-ranking's count of Lyndon words
all of whose rotations exceed v, called about 150 times.  G inverts 1 - R over
every reachable order t <= s.  But a term at t only reaches s if s - t lies in the
additive cone of grades, so for a target of grade (n, k) only the rectangle
0 <= r(t) <= k, 0 <= q(t) - r(t) <= n - k is ever read (record, Lemma 1).
Here Q = 1/(1 - R) is computed on that rectangle, one row per value of r, each row
a polynomial in q - r multiplied by Kronecker substitution (one big-integer
product per pair of rows).  Same automaton, same Moebius sum, same value of G, so
the same bijection; nothing else in the unrank changes.

operation-types' SubsetCode (strict sets: the asymmetric part of E and E_k) gets
the candidate-order loops that graded.py gave the multiset code.

Loads graded.py (and through it optypes.py, typegen.py, polya.py, rank.py)
unchanged and patches at run time.
API
  ON        True: the patches here; False: graded.py exactly (the witness's oracle)
  OFF       switch single patches off ("cone", "subsets")
  MUT       deliberately wrong rules (witness)
  STATS     calls of the cone counter and of the fallback
Standard library only."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "..", "graded-restriction")
if p not in sys.path: sys.path.insert(0, p)
import graded as GR
O, T, P, RK = GR.O, GR.T, GR.P, GR.RK
from math import comb

ON = True
OFF = set()
MUT = set()
STATS = {"cone": 0, "fallback": 0}

def reset():
    GR.reset(); STATS["cone"] = STATS["fallback"] = 0

def _graded(ctx):
    return ON and GR.graded(ctx)

# ====================================================================== the dual cone
def region(s, M):
    """(k, n - k) for a target order s = nM + k below M^2 with 0 <= k <= n, else None."""
    if s >= M * M: return None
    n, k = divmod(s, M)
    if not 0 <= k <= n: return None
    if "cone-r-short" in MUT: k -= 1
    if "cone-b-short" in MUT and n - k > 0: return (k, n - k - 1)
    return (k, n - k)

def grade(t, M):
    """(a, b) = (r, q - r) of t = qM + r, or None if t is not a grade."""
    q, r = divmod(t, M)
    if 0 <= r <= q: return (r, q - r)
    return None

_orig_G = RK.LexLyndon.G                         # graded.py's sparse G (itself patched)

def _G_cone(self, v):
    """type-ranking's G(v) restricted to the cone rectangle of s = order(v)."""
    ctx = GR._gctx(self)
    if not ON or ctx is None or "cone" in OFF: return _orig_G(self, v)
    Mi = GR.infl_of(ctx)
    s = RK.word_order(v)
    reg = region(s, Mi)
    if reg is None:
        STATS["fallback"] += 1
        return _orig_G(self, v)
    STATS["cone"] += 1
    A, B = reg[0] + 1, reg[1] + 1                # rows a = 0..k, columns b = 0..n-k
    def inreg(t):
        g = grade(t, Mi)
        if g is None or g[0] >= A or g[1] >= B: return None
        return g
    K = len(v)
    # --- the automaton, exactly as type-ranking / graded.py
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
    letters = [m for m in GR.cands(ctx, s) if inreg(m) is not None and self.a(m)]
    # R: first returns to state 0, kept on the rectangle only
    R = {}
    j, o = 0, 0
    while True:
        mM, qM = Mx[j]
        for m in letters:
            if m < mM: continue
            if m > s - o: break
            c = self.a(m) - qM - 1 if m == mM else self.a(m)
            if c and inreg(o + m) is not None: R[o + m] = R.get(o + m, 0) + c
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
    # --- Q = 1/(1 - R) on the rectangle, row by row (Kronecker substitution in b)
    rows = {}
    rmax = 0
    for t, c in R.items():
        a, b = grade(t, Mi)
        rows.setdefault(a, {})[b] = c
        if c > rmax: rmax = c
    # every Q value on the rectangle counts words of that order, so <= l(t) <= lmax
    lmax = max([self.l(GR_order(a, b, Mi)) for a in range(A) for b in range(B)] + [1])
    L = (rmax.bit_length() + lmax.bit_length() + B.bit_length() + 8 + 7) // 8 * 8
    Lb = L // 8
    mask = (1 << (B * L)) - 1
    def pack(d):
        buf = bytearray(B * Lb)
        for b, c in d.items():
            buf[b * Lb:(b + 1) * Lb] = c.to_bytes(Lb, "little")
        return int.from_bytes(buf, "little")
    Rp = {a: pack(d) for a, d in rows.items()}
    Q = [1] + [0] * (A - 1)                      # Q row 0 = 1 (only t = 0 has r = 0)
    ra = sorted(Rp)
    for a in range(1, A):
        acc = 0
        for am in ra:
            if am > a: break
            qa = Q[a - am]
            if qa: acc += Rp[am] * qa             # carries move upwards only: mask once
        Q[a] = acc & mask
    slot = (1 << L) - 1
    def Qat(a, b):
        if a < 0 or b < 0 or a >= A or b >= B: return 0
        return (Q[a] >> (b * L)) & slot
    def W(t):
        g = inreg(t)
        if g is None: return 0                     # Lemma 1: W vanishes off the grades
        a, b = g
        w = 0
        for m, c in R.items():
            am, bm = grade(m, Mi)
            if am <= a and bm <= b: w += m * c * Qat(a - am, b - bm)
        for cc in cyc_orders:
            if t % cc == 0: w += cc
        return w
    tot = sum(RK.mobius(d) * W(s // d) for d in range(1, s + 1) if s % d == 0)
    assert tot % s == 0, "necklace count not integral"
    return tot // s

def GR_order(a, b, M):
    return (a + b) * M + a

RK.LexLyndon.G = _G_cone

# ====================================================================== sparse strict sets
SC = O.SubsetCode
_o_f, _o_unrank, _o_rank = SC.f, SC.unrank, SC.rank

def _sctx(code):
    ctx = getattr(code, "_ctx", None)
    if "subsets" in OFF or not _graded(ctx): return None
    return ctx

def _prev(ctx, x):
    if "sub-cand-drop" in MUT:
        p = GR.prev_cand(ctx, x)
        return GR.prev_cand(ctx, p - 1) if p > 1 and x >= 8 else p
    return GR.prev_cand(ctx, x)

def _cnt(b, k):
    return RK.mset_count(b, k) if "sub-multichoose" in MUT else comb(b, k)

def _f(self, n, m, j):
    ctx = _sctx(self)
    if ctx is None: return _o_f(self, n, m, j)
    if n == 0: return 1 if j in (None, 0) else 0
    if not GR.reachable(n, GR.infl_of(ctx)): return 0
    m = _prev(ctx, min(m, n))
    if m <= 0 or j == 0: return 0
    key = (n, m, j)
    v = self._f.get(key)
    if v is None:
        v = 0
        for k in range(0, n // m + 1):
            if j is not None and k > j: break
            sub = self.f(n - k * m, m - 1, None if j is None else j - k)
            if sub: v += (sub if k == 0 else _cnt(self.b(m), k) * sub)
        self._f[key] = v
    return v

def _unrank(self, n, r, j, m):
    ctx = _sctx(self)
    if ctx is None: return _o_unrank(self, n, r, j, m)
    out = []
    m = _prev(ctx, min(m, n))
    while n > 0:
        assert m >= 1
        bm = self.b(m)
        for k in range(0, n // m + 1):
            if j is not None and k > j: raise AssertionError("rank out of range")
            jj = None if j is None else j - k
            sub = self.f(n - k * m, m - 1, jj)
            w = _cnt(bm, k) * sub
            if r < w:
                q, r = divmod(r, sub)
                out += [(m, x) for x in O.sub_unrank(bm, k, q)]
                n -= k * m; j = jj; m = _prev(ctx, min(m - 1, n))
                break
            r -= w
        else:
            raise AssertionError("rank out of range")
    assert r == 0 and j in (None, 0)
    return out

def _rank(self, parts, n, j, m):
    ctx = _sctx(self)
    if ctx is None: return _o_rank(self, parts, n, j, m)
    by = {}
    for mm, x in parts: by.setdefault(mm, []).append(x)
    r = 0
    m = _prev(ctx, min(m, n))
    while n > 0:
        bm = self.b(m)
        xs = sorted(by.get(m, []))
        k = len(xs)
        for kk in range(k):
            jj = None if j is None else j - kk
            r += _cnt(bm, kk) * self.f(n - kk * m, m - 1, jj)
        jj = None if j is None else j - k
        r += O.sub_rank(xs) * self.f(n - k * m, m - 1, jj)
        n -= k * m; j = jj; m = _prev(ctx, min(m - 1, n))
    return r

SC.f, SC.unrank, SC.rank = _f, _unrank, _rank

_o_scode = O.scode
def _scode(node, ctx):
    c = _o_scode(node, ctx)
    c._ctx = ctx
    return c
O.scode = _scode
