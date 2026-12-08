"""The cone counter's inversion of 1 - R by grouped letter tails, and the cycle
recurrence's divisor loop by divisors only.

lyndon-bisection's lb.py computes G(v) (type-ranking's count of Lyndon words all of
whose rotations exceed v) on the cone rectangle of the target grade, inverting
1 - R row by row: Q_a = sum_{a'} R_{a'} Q_{a-a'}, about A^2/2 big-integer products
of packed rows (A = k + 1).  At C_odd o A, n = 120 that is 94% of one unrank.

Here R is not treated as an arbitrary series.  type-ranking's automaton reads R
off one walk: step i of the advance chain sits at prefix order o_i and accepts any
letter greater than the state's maximal letter M_i, so
    R = sum_i z^{o_i} T_{M_i},    T_c = sum of z^{ord(x)} over letters x > c,
and therefore  Q = 1 + R Q = 1 + sum_c T_c (P_c Q),  P_c = sum_{i : M_i = c} z^{o_i}.
P_c Q is shifts and additions of Q rows; one product per (group c, non-zero row
of T_c) per row of Q instead of one per non-zero row of R.  Below an inflation the
letters of a Lyndon code at a direct inflation all have one piece, so T_c has the
single row a = 1 and each row of Q costs one product per distinct M_i (record,
Lemma 1.1).  Products are also cut to the degrees that can reach the rectangle
(the valuation of each operand), and the slot width is the proved bound
bits(A * max l_t) + 1 (Lemma 1.2), not the earlier sum of three bit lengths.
The automaton, R as a dictionary (for W), the cycle terms and the Moebius sum are
lb.py's; only Q is computed differently, so G and the bijection are unchanged.

polya-recursive-sampling's Cyc._d_terms scans every d <= n for divisors and
computes phi(d) by d gcds.  Below an inflation n reaches 160 M = 40 960 and this is
the bulk of the counts of C_odd o A past n = 150.  Here: the same list of
(phi(d) * rho_{n/d}, d) in the same order, from a cached divisor list and a cached
totient by factorisation (record, Proposition 2.1).

Loads lb.py (and through it graded.py, optypes.py, typegen.py, polya.py, rank.py)
unchanged and patches at run time.
API
  ON        True: the patches here; False: lb.py exactly (the witness's oracle)
  OFF       switch single patches off ("rows", "divisors")
  MUT       deliberately wrong rules (witness)
  STATS     products, groups, calls of the row counter
Standard library only."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "..", "lyndon-bisection")
if p not in sys.path: sys.path.insert(0, p)
import lb as LB
GR, O, T, P, RK = LB.GR, LB.O, LB.T, LB.P, LB.RK

ON = True
OFF = set()
MUT = set()
EFRAC = 4           # route a group through T_0 when its E_c has at most B / EFRAC coefficients
STATS = {"rows": 0, "fallback": 0, "products": 0, "groups": 0, "routedE": 0}

def reset():
    LB.reset(); _lmax.clear(); _divs.clear(); _tot.clear()
    for k in STATS: STATS[k] = 0

region, grade = LB.region, LB.grade

def _order(a, b, M):
    return (a + b) * M + a

_lmax = {}

# ====================================================================== the row counter
_cone_G = RK.LexLyndon.G                        # lb.py's cone counter (itself on graded.py)

def _G_rows(self, v):
    ctx = GR._gctx(self)
    if not ON or "rows" in OFF or ctx is None or not LB.ON or "cone" in LB.OFF:
        return _cone_G(self, v)
    Mi = GR.infl_of(ctx)
    s = RK.word_order(v)
    reg = region(s, Mi)
    if reg is None:
        STATS["fallback"] += 1
        return _cone_G(self, v)
    STATS["rows"] += 1
    A, B = reg[0] + 1, reg[1] + 1
    def inreg(t):
        g = grade(t, Mi)
        if g is None or g[0] >= A or g[1] >= B: return None
        return g
    K = len(v)
    # --- the automaton, exactly as type-ranking / graded.py / lb.py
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
    # R (dictionary, for W) and the walk's steps (prefix order, maximal letter)
    R = {}
    steps = []
    j, o = 0, 0
    while True:
        steps.append((o, Mx[j]))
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
    # --- Q is read only below the least y-degree of R (Lemma 1.1 (b))
    nu = min((grade(m, Mi)[1] for m in R), default=0)
    if "nu-plus-one" in MUT: nu += 1
    Bq = B - nu
    # --- slot width (Lemma 1.2): every packed coefficient is <= A * max l_t on the rectangle
    key = (id(self), Mi, A, B)
    lmax = _lmax.get(key)
    if lmax is None:
        lmax = max([self.l(_order(a, b, Mi)) for a in range(A) for b in range(B)] + [1])
        _lmax[key] = lmax
    bound = A * lmax
    if "slot-short" in MUT: bound = lmax >> 40
    L = (bound.bit_length() + 1 + 7) // 8 * 8
    Lb = L // 8
    mask = (1 << (Bq * L)) - 1
    def pack(d, width=B):
        buf = bytearray(width * Lb)
        for b, c in d.items():
            if b < width: buf[b * Lb:(b + 1) * Lb] = c.to_bytes(Lb, "little")
        return int.from_bytes(buf, "little")
    # --- the groups: T_c by rows a (Lemma 1.1); steps with their prefix grades
    groups = {}
    for o, c in steps:
        if o == 0: g0 = (0, 0)
        else:
            g0 = inreg(o)
            if g0 is None: continue                # prefix already outside: contributes nothing
        groups.setdefault(c, []).append(g0)
    acnt = {m: self.a(m) for m in letters}
    def tail_rows(c, strict_low):
        """T_c (letters > c) or, with strict_low, E_c (letters <= c), by rows a."""
        mM, qM = c
        if "group-merge" in MUT: qM = 0
        rows = {}
        for m in letters:
            if strict_low:
                if m > mM: break
                cnt = qM + 1 if m == mM else acnt[m]
            else:
                if m < mM: continue
                cnt = acnt[m] - qM - 1 if m == mM else acnt[m]
            if cnt:
                a, b = grade(m, Mi)
                rows.setdefault(a, {})[b] = cnt
        return {a: (min(d), max(d) - min(d) + 1, pack({b - min(d): x for b, x in d.items()})) for a, d in rows.items()}
    # T_0: every letter (the tail below the smallest letter); E_c = T_0 - T_c
    T0 = tail_rows((0, -1), False)
    Trows, Erows, useE = {}, {}, {}
    for c in groups:
        Trows[c] = tail_rows(c, False)
        Erows[c] = tail_rows(c, True)
        # Lemma 1.3: route c through T_0 when E_c is short against the rows it meets
        useE[c] = ("E" not in OFF and "noE" not in MUT and
                   all(a in T0 for a in Erows[c]) and
                   sum(ln for _, ln, _ in Erows[c].values()) * EFRAC <= Bq)
    STATS["groups"] += len(groups)
    STATS["routedE"] += sum(1 for c in groups if useE[c])
    def prod(S, sv, tv, Tp, width_T):
        """(S * y^tv T) mod y^Bq for S of valuation >= sv, T packed from its valuation."""
        if not S or sv + tv >= Bq: return 0
        w = Bq - sv - tv
        if "val-cut-short" in MUT: w -= 1
        wm = (1 << (w * L)) - 1
        STATS["products"] += 1
        Tm = Tp if width_T <= w else Tp & wm
        return (((S >> (sv * L)) & wm) * Tm) << ((sv + tv) * L)
    # --- Q = 1/(1 - R) on the rectangle, rows a = 0..A-1
    Q = [1] + [0] * (A - 1)
    Qval = [0] + [Bq] * (A - 1)                    # each row's y-valuation (Bq if zero)
    for a in range(1, A):
        acc, neg = 0, 0
        Ssum = {}                                  # sum of S_c over routed groups, by T_0 row
        for c, pre in groups.items():
            rowsc = Erows[c] if useE[c] else Trows[c]
            for at, (tv, wT, Tp) in rowsc.items():
                cc = a - at
                if cc < 0: continue
                # S = (P_c Q)_cc = sum over steps of y^beta Q_{cc - alpha}
                S, sv = 0, B
                for (alpha, beta) in pre:
                    i = cc - alpha
                    if "shift-drop" in MUT and alpha > 0: beta = 0
                    if i < 0 or not Q[i] or beta + Qval[i] >= Bq: continue
                    S += Q[i] << (beta * L)
                    if beta + Qval[i] < sv: sv = beta + Qval[i]
                if not S: continue
                if useE[c]:
                    neg += prod(S, sv, tv, Tp, wT)
                    old = Ssum.get(at)
                    Ssum[at] = (S, sv) if old is None else (old[0] + S, min(old[1], sv))
                else:
                    acc += prod(S, sv, tv, Tp, wT)
        for at, (S, sv) in Ssum.items():
            tv, wT, Tp = T0[at]
            acc += prod(S, sv, tv, Tp, wT)
        Q[a] = (acc - neg) & mask if "E-sign" not in MUT else (acc + neg) & mask
        if Q[a]:
            low = (Q[a] & -Q[a]).bit_length() - 1
            Qval[a] = low // L
    slot = (1 << L) - 1
    def Qat(a, b):
        if a < 0 or b < 0 or a >= A or b >= Bq: return 0
        return (Q[a] >> (b * L)) & slot
    def W(t):
        g = inreg(t)
        if g is None: return 0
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

RK.LexLyndon.G = _G_rows

# ====================================================================== divisors of the cycle recurrence
_divs, _tot = {}, {}

def divisors(n):
    d = _divs.get(n)
    if d is None:
        lo, hi = [], []
        i = 1
        while i * i <= n:
            if n % i == 0:
                lo.append(i)
                if i * i != n: hi.append(n // i)
            i += 1
        d = lo + hi[::-1]
        if "div-drop-last" in MUT and len(d) > 2: d = d[:-1]
        _divs[n] = d
    return d

def totient(n):
    t = _tot.get(n)
    if t is None:
        t, m, f = n, n, 2
        while f * f <= m:
            if m % f == 0:
                while m % f == 0: m //= f
                t -= t // f
            f += 1
        if m > 1: t -= t // m
        if "phi-off" in MUT and n > 2: t = n - 1
        _tot[n] = t
    return t

_o_dterms = P.Cyc._d_terms
def _d_terms(self, ctx, n):
    if not ON or "divisors" in OFF: return _o_dterms(self, ctx, n)
    out = []
    for d in divisors(n):
        rho = sum(w for w, _ in self._rho_terms(ctx, n // d))
        out.append(((1 if "cyc-no-phi" in P.MUT else totient(d)) * rho, d))
    return out
P.Cyc._d_terms = _d_terms
