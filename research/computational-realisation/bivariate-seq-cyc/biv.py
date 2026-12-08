"""Seq, Cyc and E restated on the grade lattice: bivariate tables by packed rows.

Below an inflation W~ = X.W(X^M), graded-restriction showed that an order N < M^2
that carries types is N = qM + r, with r the number of letters (pieces) and q the
sum of their W-orders, and that the univariate recurrences there *are* the
bivariate ones read through that encoding.  What remained (lyndon-row-inversion's
profile) was cost: polya's Seq and Cyc recurrences are run one encoded order at a
time through memoised nodes, about n^3 candidate terms with several Python calls
each.

Here, at a context below an inflation, the argument is read once as a bivariate
table W(x, y) = sum w(q, r) x^q y^r, and the node's whole table is computed by
rows in y (record, section 1):
    Seq:  L = 1/(1 - W):                L_r = sum_{j=1..r} W_j L_{r-j}
    Cyc:  y d/dy C = sum_d phi(d) rho(x^d, y^d),  rho = (y W_y) L:
          r c(q, r) = sum_{d | gcd(q, r)} phi(d) rho(q/d, r/d),
          rho_r = sum_{j=1..r} j W_j L_{r-j}
    E:    y d/dy E = H E,  H(x, y) = sum_l (y W_y)(x^l, y^l):
          r E_r = sum_{j=1..r} H_j E_{r-j}
Each row product is one big-integer product of Kronecker-packed rows; the slot
width comes from a univariate bound at y = 1 (record, Lemma 1.2), and only the
slots of degree <= Q are read.  Directly at an inflation W = y A(x), so each row
of Seq costs one product and rho = L - 1.

The tables serve coef() for Seq and Cyc, and e(., ., None) for E; E_k (a fixed
number of argument letters) and every code of rank.py are unchanged, so every count
is the same number and the ranking bijection is the same (record, Theorem 2.1).
A table is built only when no guarded recursion is being evaluated on the stack (a
restriction inside B = X.E_even(B) runs the earlier code), and a request met while
its own table is being built runs the earlier code too (record, 2.2).

Loads lyndon-row-inversion's lri.py (and through it lb.py, graded.py, optypes.py,
typegen.py, polya.py, rank.py) unchanged and patches at run time.  It also repairs
one route of lri.py's cone counter that drops terms when letters have several pieces
(end of this file; record, section 3).
API
  ON        True: the tables; False: lri.py exactly (the witness's oracle)
  OFF       switch single parts off ("seq", "cyc", "set"; "lri-fix": the repair at the end)
  MUT       deliberately wrong rules (witness)
  STATS     tables built, rows, products, served and fallen-back coefficients
  GROW      growth factor of a table's extent (Q -> max(q, Q * GROW))
Standard library only."""
import sys, os
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "..", "lyndon-row-inversion")
if p not in sys.path: sys.path.insert(0, p)
import lri as X
LB, GR, O, T, P, RK = X.LB, X.GR, X.O, X.T, X.P, X.RK

ON = True
OFF = set()
MUT = set()
GROW = 1.5
STATS = {"tables": 0, "rows": 0, "products": 0, "served": 0, "reentrant": 0, "outside": 0, "lri_direct": 0}

_tab = {}          # (kind, node, ctx) -> table
_building = set()

def reset():
    X.reset(); _tab.clear(); _building.clear(); _active[0] = 0
    for k in STATS: STATS[k] = 0

divisors, totient = X.divisors, X.totient

# ====================================================================== packing
def _wbytes(bound):
    """Bytes per slot for non-negative values <= bound (record, Lemma 1.2)."""
    b = max(1, (bound.bit_length() + 7) // 8)
    if "width-half" in MUT: b = max(1, b // 2)
    return b

def pack(row, wb):
    return int.from_bytes(b"".join(c.to_bytes(wb, "little") for c in row), "little")

def unpack(x, wb, Q):
    """Slots 0..Q of x (x already reduced below 2^(8 wb (Q+1)))."""
    b = x.to_bytes(wb * (Q + 1), "little")
    return [int.from_bytes(b[i * wb:(i + 1) * wb], "little") for i in range(Q + 1)]

# ====================================================================== the argument as a table
def gather(ctx, Q):
    """W[j][q] = w(q, j): argument types with j letters and W-order sum q, 1 <= j <= q <= Q."""
    M = GR.infl_of(ctx)
    W = [[0] * (Q + 1) for _ in range(Q + 1)]
    for N in GR.cands(ctx, Q * M + Q):
        q, r = divmod(N, M)
        if q > Q or not 1 <= r <= q: continue
        if "gather-one-row" in MUT and r > 1: continue
        W[r][q] = P.arg_coef(ctx, N)
    return W

def bound_seq(W, Q):
    """B(q) = [x^q] 1/(1 - W(x, 1)): an upper bound for every L(q, r) (Lemma 1.2 a)."""
    Wu = [sum(W[r][q] for r in range(Q + 1)) for q in range(Q + 1)]
    B = [1] + [0] * Q
    for q in range(1, Q + 1):
        B[q] = sum(Wu[m] * B[q - m] for m in range(1, q + 1))
    return max(B)

def bound_set(W, Q):
    """[x^q] of Polya-exp of W(x, 1): an upper bound for every e(q, r) (Lemma 1.2 b)."""
    Wu = [sum(W[r][q] for r in range(Q + 1)) for q in range(Q + 1)]
    h = [0] * (Q + 1)
    for d in range(1, Q + 1):
        if Wu[d]:
            for k in range(d, Q + 1, d): h[k] += d * Wu[d]
    E = [1] + [0] * Q
    for n in range(1, Q + 1):
        E[n] = sum(h[k] * E[n - k] for k in range(1, n + 1)) // n
    return max(E)

# ====================================================================== the three tables
# Rows are stored shifted by their valuation: every coefficient with r letters has
# q >= r, so row r is kept as R'_r(i) = R(r + i, r), 0 <= i <= Q - r (Lemma 1.3), and
# every product is cut to the Q - r + 1 slots that row r can use.
def shifted(W, Q):
    return [None] + [[W[j][j + i] for i in range(Q - j + 1)] for j in range(1, Q + 1)]

def _mask(wb, k):
    return (1 << (8 * wb * k)) - 1

def seq_rows(W, Q, rho):
    """Shifted rows L'_0..L'_Q of 1/(1 - W) (and, if rho, of rho = (y W_y) L)."""
    B = bound_seq(W, Q)
    wb = _wbytes(Q * B if rho else B)
    Ws = shifted(W, Q)
    Wp = [(j, pack(Ws[j], wb)) for j in range(1, Q + 1) if any(Ws[j])]
    Lp = [1] + [0] * Q
    Rp = [0] * (Q + 1)
    for r in range(1, Q + 1):
        k = Q - r + 1
        if "cut-short" in MUT and k > 1: k -= 1
        mk = _mask(wb, k)
        s = t = 0
        for j, wj in Wp:
            if j > r: break
            lp = Lp[r - j]
            if lp:
                pr = (wj & mk) * (lp & mk); STATS["products"] += 1
                s += pr
                if rho: t += (1 if "rho-no-j" in MUT else j) * pr
        Lp[r] = s & mk
        if rho: Rp[r] = t & mk
        STATS["rows"] += 1
    L = [unpack(Lp[r], wb, Q - r) for r in range(Q + 1)]
    R = [None] + [unpack(Rp[r], wb, Q - r) for r in range(1, Q + 1)] if rho else None
    return L, R

def set_rows(W, Q):
    """Shifted rows E'_0..E'_Q of Polya-exp of W, by r E_r = sum_j H_j E_{r-j}."""
    H = [[0] * (Q + 1) for _ in range(Q + 1)]
    for r in range(1, Q + 1):
        for q in range(r, Q + 1):
            w = W[r][q]
            if not w: continue
            l = 1
            while l * q <= Q:
                H[l * r][l * q] += (1 if "set-H-no-r" in MUT else r) * w
                l += 1
                if "set-H-l1" in MUT: break
    Bd = bound_set(W, Q)
    wb = _wbytes(Q * Bd)
    Hs = shifted(H, Q)
    Hp = [(j, pack(Hs[j], wb)) for j in range(1, Q + 1) if any(Hs[j])]
    E = [[1] + [0] * Q]
    Ep = [pack(E[0], wb)]
    for r in range(1, Q + 1):
        k = Q - r + 1
        mk = _mask(wb, k)
        s = 0
        for j, hj in Hp:
            if j > r: break
            ep = Ep[r - j]
            if ep:
                s += (hj & mk) * (ep & mk); STATS["products"] += 1
        row = unpack(s & mk, wb, Q - r)
        for i in range(len(row)):
            assert row[i] % r == 0, "E row not integral"
            row[i] //= r
        E.append(row); Ep.append(pack(row, wb) if any(row) else 0)
        STATS["rows"] += 1
    return E

class Table:
    __slots__ = ("Q", "L", "R", "C")
    def __init__(self, Q, L, R=None):
        self.Q, self.L, self.R, self.C = Q, L, R, {}

def build(kind, node, ctx, Q):
    W = gather(ctx, Q)
    STATS["tables"] += 1
    if kind == "seq":
        L, _ = seq_rows(W, Q, False); return Table(Q, L)
    if kind == "cyc":
        L, R = seq_rows(W, Q, True); return Table(Q, L, R)
    return Table(Q, set_rows(W, Q))

_active = [0]      # Rec evaluations on the stack
_o_rec = P.Rec._coef
def _rec_coef(self, ctx, n):
    _active[0] += 1
    try: return _o_rec(self, ctx, n)
    finally: _active[0] -= 1
P.Rec._coef = _rec_coef

def table(kind, node, ctx, q):
    """The node's table at ctx covering x-degree q, or None (run the earlier code).
    A table is built only when no recursion is being evaluated (record, 2.2): reading
    the argument ahead of the request could otherwise meet a coefficient in progress."""
    key = (kind, node, ctx)
    t = _tab.get(key)
    if t is not None and t.Q >= q: return t
    if (_active[0] and "ignore-rec" not in MUT) or key in _building:
        STATS["reentrant"] += 1
        return None
    M = GR.infl_of(ctx)
    Q = q if t is None else max(q, int(t.Q * GROW))
    Q = min(Q, M - 1)
    _building.add(key)
    try:
        t = build(kind, node, ctx, Q)
    finally:
        _building.discard(key)
    _tab[key] = t
    return t

def _grade(ctx, n):
    """(q, r) of an encoded order below M^2 at a graded context, else None."""
    if not GR.graded(ctx): return None
    M = GR.infl_of(ctx)
    if n >= M * M:
        STATS["outside"] += 1
        return None
    q, r = divmod(n, M)
    return (q, r)

# ====================================================================== patches
_o_seq = P.Seq._coef
def _seq_coef(self, ctx, n):
    if not ON or "seq" in OFF or n == 0: return _o_seq(self, ctx, n)
    g = _grade(ctx, n)
    if g is None: return _o_seq(self, ctx, n)
    q, r = g
    if not 1 <= r <= q: return 0
    t = table("seq", self, ctx, q)
    if t is None: return _o_seq(self, ctx, n)
    STATS["served"] += 1
    return t.L[r][q - r]
P.Seq._coef = _seq_coef

_o_cyc = P.Cyc._coef
def _cyc_coef(self, ctx, n):
    if not ON or "cyc" in OFF or n == 0: return _o_cyc(self, ctx, n)
    g = _grade(ctx, n)
    if g is None: return _o_cyc(self, ctx, n)
    q, r = g
    if not 1 <= r <= q: return 0
    t = table("cyc", self, ctx, q)
    if t is None: return _o_cyc(self, ctx, n)
    STATS["served"] += 1
    v = t.C.get((q, r))
    if v is None:
        tot = 0
        for d in divisors(gcd(q, r)):
            tot += (1 if "phi-one" in MUT else totient(d)) * t.R[r // d][(q - r) // d]
        if "cyc-div-q" in MUT: r = q
        assert tot % r == 0, "cycle count not integral"
        v = tot // r
        t.C[(q, r)] = v
    return v
P.Cyc._coef = _cyc_coef

_o_set_e = P.Set.e          # graded.py's (short-circuit, then polya's memoised e)
def _set_e(self, ctx, n, j):
    if not ON or "set" in OFF or j is not None or n == 0: return _o_set_e(self, ctx, n, j)
    g = _grade(ctx, n)
    if g is None: return _o_set_e(self, ctx, n, j)
    q, r = g
    if not 1 <= r <= q: return 0
    t = table("set", self, ctx, q)
    if t is None: return _o_set_e(self, ctx, n, j)
    STATS["served"] += 1
    return t.L[r][q - r]
P.Set.e = _set_e

# ====================================================================== a repair to lri.py's route
# lri.py routes a group c of the cone counter through T_0 (T_c S = T_0 S - E_c S,
# its Lemma 1.3) but adds T_0's rows only for the rows that E_c has.  Directly at an
# inflation every letter has one piece, T_0 and E_c both have the single row a = 1,
# and nothing is lost.  Below a deeper context letters have several pieces, a row of
# T_0 that E_c lacks is dropped, and G(v) is wrong (record, section 3: C o (X.L)
# below an inflation fails at n = 7).  Here the T_0 route is switched off for codes
# whose context is not a direct inflation; there lri.py's direct route (every row of
# T_c) runs, which is its Lemma 1.1 unchanged.
_lri_G = RK.LexLyndon.G
def _G_safe(self, v):
    ctx = GR._gctx(self)
    if "lri-fix" in OFF or ctx is None or isinstance(ctx[0], O.Infl) or "E" in X.OFF:
        return _lri_G(self, v)
    STATS["lri_direct"] = STATS.get("lri_direct", 0) + 1
    X.OFF.add("E")
    try: return _lri_G(self, v)
    finally: X.OFF.discard("E")
RK.LexLyndon.G = _G_safe
