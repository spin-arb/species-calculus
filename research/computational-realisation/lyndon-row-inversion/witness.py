"""Witness for library/realisations/lyndon-row-inversion.md (frozen rule in log.md).
Run: python3 witness.py [--quick] > witness-output.txt

Oracle: lyndon-bisection's lb.py as integrated (lri.ON = False), itself checked
against graded-restriction's graded.py, operation-types and typegen; and
polya-recursive-sampling's Cyc._d_terms for the divisor lists.  Standard library only."""
import sys, os, time, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lri as X
LB, O, T, P, RK, GR = X.LB, X.O, X.T, X.P, X.RK, X.GR

QUICK = "--quick" in sys.argv
fails, checks = [], 0
SILENT = [False]
def check(name, cond, quiet=True):
    global checks
    checks += 1
    if not cond:
        fails.append(name)
        if not SILENT[0]: print("FAIL " + name)
    elif not quiet and not SILENT[0]:
        print("ok   " + name)
    return cond

card = O.Card
EVEN, ODD = card(lambda k: k % 2 == 0, "even"), card(lambda k: k % 2 == 1, "odd")
GE2 = card(lambda k: k >= 2, ">=2")
R = O.Restr

def cyclic():
    """lyndon-bisection's five graded cyclic codes."""
    return [
        ("C_odd(A)", lambda: T.Comp(R(T.Cs(), ODD), T.rooted_trees())),
        ("L_>=2(C_odd(X+X))", lambda: T.Comp(R(T.Ls(), GE2), T.Comp(R(T.Cs(), ODD), T.Sum(T.Xs(), T.Xs())))),
        ("(C(A))_even", lambda: R(T.Comp(T.Cs(), T.rooted_trees()), EVEN)),
        ("C_>=2(E2+X)", lambda: T.Comp(R(T.Cs(), GE2), T.Sum(T.Ek(2), T.Xs()))),
        ("(E(C))_odd(X+X.X)", lambda: T.Comp(R(T.Comp(T.Ek(), T.Cs()), ODD), T.Sum(T.Xs(), T.Prod(T.Xs(), T.Xs())))),
    ]

def ranker(build, on):
    X.ON = on; X.reset()
    return O.OpRanker(build())

# ---------------------------------------------------------------- Q1, Q2
GCMP = {"calls": 0, "bad": 0, "E": 0, "direct": 0}
_rows = X._G_rows
def _G_both(self, v):
    p0 = X.STATS["products"]
    a = _rows(self, v)
    if X.ON and GR._gctx(self) is not None and "rows" not in X.OFF:
        GCMP["calls"] += 1
        X.ON = False
        try: b = _rows(self, v)
        finally: X.ON = True
        if a != b: GCMP["bad"] += 1
    return a

_tail = None
def q1q2(t0):
    print("Q1  same Lyndon bijection: row-inversion unrank = lb.py unrank; rank o unrank = id")
    print("Q2  the grouped-tail G equals lb.py's cone G on every call made during Q1")
    RK.LexLyndon.G = _G_both
    try:
        N0 = 7 if QUICK else 9
        big = (12,) if QUICK else (12, 16, 20)
        for name, build in cyclic():
            Ro, Rn = ranker(build, False), ranker(build, True)
            same = rt = True
            for n in list(range(N0 + 1)) + list(big):
                X.ON = False; co = Ro.count(n)
                X.ON = True; cn = Rn.count(n)
                same &= check(f"{name} n={n}: counts {cn} = {co}", cn == co)
                if n > N0 or co <= 20000:
                    rng = random.Random(n * 7919 + len(name))
                    rs = range(co) if co <= 20000 else sorted(rng.randrange(co) for _ in range(200))
                    X.ON = False; to = [Ro.unrank(n, r) for r in rs]
                    X.ON = True; tn_ = [Rn.unrank(n, r) for r in rs]
                    same &= check(f"{name} n={n}: same type at {len(rs)} ranks", to == tn_)
                    rt &= check(f"{name} n={n}: rank o unrank = id", all(Rn.rank(t) == r for r, t in zip(rs, tn_)))
            check(f"Q1 {name}: same bijection n <= {N0} (all ranks where t_n <= 20000) and 200 ranks at n = {big}; round trip", same and rt, quiet=False)
        # larger rectangles: many groups, both routes
        build = cyclic()[0][1]
        Ro, Rn = ranker(build, False), ranker(build, True)
        for n, cnt in (((30, 5),) if QUICK else ((40, 20), (60, 10))):
            X.ON = False; co = Ro.count(n)
            X.ON = True; cn = Rn.count(n)
            rs = sorted(random.Random(n).randrange(co) for _ in range(cnt))
            X.ON = False; to = [Ro.unrank(n, r) for r in rs]
            X.ON = True; e0 = X.STATS["products"]; tn_ = [Rn.unrank(n, r) for r in rs]
            ok = cn == co and to == tn_ and all(Rn.rank(t) == r for r, t in zip(rs, tn_))
            check(f"Q1 C_odd(A) n={n}: same type at {cnt} random ranks, round trip ({X.STATS['products'] - e0} row products)", ok, quiet=False)
    finally:
        RK.LexLyndon.G = _rows
        X.ON = True
    check(f"Q2 grouped-tail G = cone G on {GCMP['calls']} calls ({GCMP['bad']} differ)", GCMP["bad"] == 0 and GCMP["calls"] >= (100 if QUICK else 1000), quiet=False)
    print(f"     {time.time() - t0:.1f} s")

def q2routes(t0):
    print("Q2b both routes (T_0 with E_c, and T_c directly) exercised, each alone also equal")
    build = cyclic()[0][1]
    n = 30 if QUICK else 50
    res = {}
    for label, efrac in (("mixed", 4), ("all-E-where-possible", 1), ("direct", 10**9)):
        X.EFRAC = efrac
        Rn = ranker(build, True)
        c = Rn.count(n)
        rs = sorted(random.Random(5 * n).randrange(c) for _ in range(5))
        e0 = X.STATS["routedE"]
        res[label] = [Rn.unrank(n, r) for r in rs]
        used = X.STATS["routedE"] - e0
        check(f"Q2b EFRAC route '{label}': {used} groups routed through T_0 - E_c", (used == 0) if label == "direct" else (used > 0), quiet=False)
    X.EFRAC = 4
    X.ON = False; Ro = ranker(build, False); X.ON = False
    ref = [Ro.unrank(n, r) for r in sorted(random.Random(5 * n).randrange(Ro.count(n)) for _ in range(5))]
    X.ON = True
    for k, v in res.items():
        check(f"Q2b C_odd(A) n={n}, EFRAC route '{k}': same 5 types as lb.py", v == ref, quiet=False)
    print(f"     {time.time() - t0:.1f} s")

# ---------------------------------------------------------------- Q3
def q3(t0):
    print("Q3  divisor lists: Cyc._d_terms identical (same list, same order) on every call; counts equal")
    recs = {"calls": 0, "bad": 0}
    new = P.Cyc._d_terms
    def both(self, ctx, n):
        a = new(self, ctx, n)
        X.ON = False
        try: b = new(self, ctx, n)
        finally: X.ON = True
        recs["calls"] += 1
        if a != b: recs["bad"] += 1
        return a
    P.Cyc._d_terms = both
    try:
        sp = [("C", T.Cs, 30), ("C(X+X)", lambda: T.Comp(T.Cs(), T.Sum(T.Xs(), T.Xs())), 30),
              ("S = E(C)", lambda: T.Comp(T.Ek(), T.Cs()), 30),
              ("C(A)", lambda: T.Comp(T.Cs(), T.rooted_trees()), 30)] + [(nm, b, 40) for nm, b in cyclic()]
        if QUICK: sp = [(a, b, min(c, 16)) for a, b, c in sp]
        for name, build, N in sp:
            X.ON = True; X.reset(); Pn = O.OpRanker(build())
            cn = [Pn.count(n) for n in range(N + 1)]
            X.ON = False; X.reset(); Po = O.OpRanker(build())
            co = [Po.count(n) for n in range(N + 1)]
            X.ON = True
            check(f"Q3 {name}: counts equal to n = {N} (t_{N} = {cn[N]})", cn == co, quiet=False)
    finally:
        P.Cyc._d_terms = new
        X.ON = True
    check(f"Q3 _d_terms lists identical on {recs['calls']} calls ({recs['bad']} differ)", recs["bad"] == 0 and recs["calls"] >= 1000, quiet=False)
    print(f"     {time.time() - t0:.1f} s")

# ---------------------------------------------------------------- Q4
def detects(mut, N, ranks):
    SILENT[0] = True
    hit = False
    build = cyclic()[0][1] if not mut.startswith(("div", "phi")) else (lambda: T.Comp(T.Cs(), T.Sum(T.Xs(), T.Xs())))
    try:
        X.MUT.clear()
        Ro = ranker(build, False); X.ON = False
        co = Ro.count(N)
        rs = sorted(random.Random(N).randrange(co) for _ in range(ranks)) if co else []
        ref = [Ro.unrank(N, r) for r in rs]
        cos = [Ro.count(n) for n in range(N + 1)]
        X.MUT.add(mut)
        try:
            Rn = ranker(build, True)
            cns = [Rn.count(n) for n in range(N + 1)]
            if cns != cos: hit = True
            elif [Rn.unrank(N, r) for r in rs] != ref: hit = True
        except (AssertionError, IndexError, RecursionError, ZeroDivisionError, ValueError, OverflowError):
            hit = True
    finally:
        SILENT[0] = False
        X.MUT.clear(); X.ON = True; X.reset()
    return hit

def q4(t0):
    print("Q4  deliberately wrong rules are detected")
    cases = {"nu-plus-one": (20, 30), "group-merge": (20, 30), "shift-drop": (20, 30), "val-cut-short": (20, 30),
             "slot-short": (40, 10), "E-sign": (20, 30), "div-drop-last": (12, 0), "phi-off": (12, 0)}
    for mut, (N, k) in cases.items():
        check(f"Q4 wrong rule '{mut}' detected", detects(mut, N, k), quiet=False)
    print(f"     {time.time() - t0:.1f} s")

def main():
    t0 = time.time()
    q1q2(t0); q2routes(t0); q3(t0); q4(t0)
    print(f"\n{checks} checks, {len(fails)} failures, {time.time() - t0:.0f} s")
    for f in fails[:20]: print("  FAILED: " + f)
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
