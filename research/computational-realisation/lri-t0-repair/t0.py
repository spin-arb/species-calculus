"""lyndon-row-inversion's cone counter with its T_0 route repaired.

lri.py inverts 1 - R row by row as Q_a = sum_c sum_{rows at of T_c} T_{c,at} S_{c,a-at},
S_c = P_c Q, and routes a group c whose E_c (letters <= c) is short through
T_c = T_0 - E_c, so that the long products with T_0 are shared by every routed group:
    Q_a = sum_{direct c} T_c S_c  +  sum_{at} T_{0,at} (sum_{routed c} S_{c,a-at})
                                  -  sum_{routed c} E_c S_c.
lri.py accumulates the middle sum only over the rows at that E_c has.  A row of T_0
that E_c lacks (letters with that many pieces, all above c) then never receives S_c.
Directly at an inflation every letter has one piece, T_0 and E_c have the single row
1, and nothing is lost; below a deeper context the counter is wrong
(bivariate-seq-cyc, section 3).  Here the middle sum runs over every row of T_0
(record lri-t0-repair, Lemma 1.1); nothing else changes.  The rest of the function
is lri.py's _G_rows verbatim (at lyndon-row-inversion @ c5d992a9), with its module
names qualified.

Loads lri.py (and through it lb.py and the rest) unchanged and replaces
RK.LexLyndon.G.  Import biv.py *after* this module to compose: biv's run-time
switch (T_0 route off below deeper contexts) then wraps this counter, and
biv.OFF.add("lri-fix") lets the repaired route run there instead.
API
  ON        True: this counter; False: lri.py's counter exactly
  MUTS      deliberately wrong rules (witness): "e-rows-only" (lri.py's rule);
            lri.MUT is honoured too
  STATS     shared_rows: terms lri.py's rule would have dropped (non-zero S_c)
  original  lri.py's _G_rows (the defective route), for comparison
Standard library only."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "..", "lyndon-row-inversion")
if p not in sys.path: sys.path.insert(0, p)
import lri as X
LB, GR, O, T, P, RK = X.LB, X.GR, X.O, X.T, X.P, X.RK

ON = True
OFF = X.OFF          # the same set: biv.py switches lri's T_0 route through it
MUTS = set()
STATS = {"shared_rows": 0}   # routed S_c placed under a T_0 row that E_c lacks (the repaired terms)
original = X._G_rows

def _G_t0(self, v):
    ctx = GR._gctx(self)
    MUT = X.MUT | MUTS
    if not ON: return original(self, v)
    if not X.ON or "rows" in OFF or ctx is None or not LB.ON or "cone" in LB.OFF:
        return X._cone_G(self, v)
    Mi = GR.infl_of(ctx)
    s = RK.word_order(v)
    reg = X.region(s, Mi)
    if reg is None:
        X.STATS["fallback"] += 1
        return X._cone_G(self, v)
    X.STATS["rows"] += 1
    A, B = reg[0] + 1, reg[1] + 1
    def inreg(t):
        g = X.grade(t, Mi)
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
    nu = min((X.grade(m, Mi)[1] for m in R), default=0)
    if "nu-plus-one" in MUT: nu += 1
    Bq = B - nu
    # --- slot width (Lemma 1.2): every packed coefficient is <= A * max l_t on the rectangle
    key = (id(self), Mi, A, B)
    lmax = X._lmax.get(key)
    if lmax is None:
        lmax = max([self.l(X._order(a, b, Mi)) for a in range(A) for b in range(B)] + [1])
        X._lmax[key] = lmax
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
                a, b = X.grade(m, Mi)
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
                   sum(ln for _, ln, _ in Erows[c].values()) * X.EFRAC <= Bq)
    X.STATS["groups"] += len(groups)
    X.STATS["routedE"] += sum(1 for c in groups if useE[c])
    def prod(S, sv, tv, Tp, width_T):
        """(S * y^tv T) mod y^Bq for S of valuation >= sv, T packed from its valuation."""
        if not S or sv + tv >= Bq: return 0
        w = Bq - sv - tv
        if "val-cut-short" in MUT: w -= 1
        wm = (1 << (w * L)) - 1
        X.STATS["products"] += 1
        Tm = Tp if width_T <= w else Tp & wm
        return (((S >> (sv * L)) & wm) * Tm) << ((sv + tv) * L)
    # --- Q = 1/(1 - R) on the rectangle, rows a = 0..A-1
    Q = [1] + [0] * (A - 1)
    Qval = [0] + [Bq] * (A - 1)                    # each row's y-valuation (Bq if zero)
    for a in range(1, A):
        acc, neg = 0, 0
        Ssum = {}                                  # sum of S_c over routed groups, by T_0 row
        for c, pre in groups.items():
            routed = useE[c]
            # The repair (record, Lemma 1.1).  A routed group needs S_c = (P_c Q)_{a - at}
            # under *every* row at of T_0 (T_c S = T_0 S - E_c S, and T_0 = T_c + E_c by
            # rows), not only under the rows E_c has.  lri.py looped over E_c's rows.
            if routed and "e-rows-only" not in MUT: rowsc = T0
            elif routed: rowsc = Erows[c]
            else: rowsc = Trows[c]
            Ec = Erows[c]
            for at in rowsc:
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
                if routed:
                    if at not in Ec: STATS["shared_rows"] += 1
                    if at in Ec:
                        tv, wT, Tp = Ec[at]
                        neg += prod(S, sv, tv, Tp, wT)
                    old = Ssum.get(at)
                    Ssum[at] = (S, sv) if old is None else (old[0] + S, min(old[1], sv))
                else:
                    tv, wT, Tp = rowsc[at]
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
            am, bm = X.grade(m, Mi)
            if am <= a and bm <= b: w += m * c * Qat(a - am, b - bm)
        for cc in cyc_orders:
            if t % cc == 0: w += cc
        return w
    tot = sum(RK.mobius(d) * W(s // d) for d in range(1, s + 1) if s % d == 0)
    assert tot % s == 0, "necklace count not integral"
    return tot // s

RK.LexLyndon.G = _G_t0
