"""Witness for library/realisations/lyndon-bisection.md (frozen rule in log.md).
Run: python3 witness.py [--quick] > witness-output.txt

Oracles: graded-restriction's graded.py as integrated (lb.ON = False; itself checked
against operation-types' inflation code and typegen), and typegen's definitional
types with trivial automorphism group.  Standard library only."""
import sys, os, time, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lb as LB
O, T, P, RK, GR = LB.O, LB.T, LB.P, LB.RK, LB.GR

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

def card(pred, name): return O.Card(pred, name)
EVEN, ODD = card(lambda k: k % 2 == 0, "even"), card(lambda k: k % 2 == 1, "odd")
GE2 = card(lambda k: k >= 2, ">=2")
R13 = card(lambda k: k % 3 == 1, "=1(3)")
R = O.Restr

def cyclic():
    """graded cyclic codes: a restricted C, or a C below a restriction."""
    return [
        ("C_odd(A)", lambda: T.Comp(R(T.Cs(), ODD), T.rooted_trees())),
        ("L_>=2(C_odd(X+X))", lambda: T.Comp(R(T.Ls(), GE2), T.Comp(R(T.Cs(), ODD), T.Sum(T.Xs(), T.Xs())))),
        ("(C(A))_even", lambda: R(T.Comp(T.Cs(), T.rooted_trees()), EVEN)),
        ("C_>=2(E2+X)", lambda: T.Comp(R(T.Cs(), GE2), T.Sum(T.Ek(2), T.Xs()))),
        ("(E(C))_odd(X+X.X)", lambda: T.Comp(R(T.Comp(T.Ek(), T.Cs()), ODD), T.Sum(T.Xs(), T.Prod(T.Xs(), T.Xs())))),
    ]

def even_trees():
    B = T.Rec("B"); return B.define(T.Prod(T.Xs(), T.Comp(R(T.Ek(), EVEN), B)))

def strict():
    """species whose asymmetric part has a strict set below an inflation (name, builder, typegen limit)."""
    return [
        ("E_even(A)", lambda: T.Comp(R(T.Ek(), EVEN), T.rooted_trees()), 6),
        ("E_even(C)", lambda: T.Comp(R(T.Ek(), EVEN), T.Cs()), 6),
        ("E_=1(3)(X.E)", lambda: T.Comp(R(T.Ek(), R13), T.Prod(T.Xs(), T.Ek())), 6),
        ("B = X.E_even(B)", even_trees, 6),
        ("E_>=2(L+)", lambda: T.Comp(R(T.Ek(), GE2), R(T.Ls(), card(lambda k: k >= 1, ">=1"))), 6),
        ("E_odd(X+X)", lambda: T.Comp(R(T.Ek(), ODD), T.Sum(T.Xs(), T.Xs())), 6),
        ("E_odd(E_even+(A))", lambda: T.Comp(R(T.Ek(), ODD), T.Comp(R(T.Ek(), card(lambda k: k % 2 == 0 and k > 0, "even+")), T.rooted_trees())), 5),
    ]

def ranker(build, on, asym=False):
    LB.ON = on; LB.reset()
    return (O.AsymRanker if asym else O.OpRanker)(build())

# ---------------------------------------------------------------- Q1, Q2
GCMP = {"calls": 0, "bad": 0}
_cone = LB._G_cone
def _G_both(self, v):
    a = _cone(self, v)
    if LB.ON and GR._gctx(self) is not None and "cone" not in LB.OFF:
        GCMP["calls"] += 1
        if a != LB._orig_G(self, v): GCMP["bad"] += 1
    return a

def ranks_for(c, n, rng):
    return range(c) if c <= 20000 else sorted(rng.randrange(c) for _ in range(200))

def q1q2(t0):
    print("Q1  same Lyndon bijection: cone unrank = graded.py unrank; rank o unrank = id")
    print("Q2  the cone G equals graded.py's G on every call made during Q1")
    RK.LexLyndon.G = _G_both
    try:
        N0 = 7 if QUICK else 9
        big = (12,) if QUICK else (12, 16, 20)
        for name, build in cyclic():
            Ro, Rn = ranker(build, False), ranker(build, True)
            same = rt = True
            for n in list(range(N0 + 1)) + list(big):
                LB.ON = False; co = Ro.count(n)
                LB.ON = True; cn = Rn.count(n)
                same &= check(f"{name} n={n}: counts {cn} = {co}", cn == co)
                if n > N0 or co <= 20000:
                    rs = ranks_for(co, n, random.Random(n * 7919 + len(name)))
                    LB.ON = False; to = [Ro.unrank(n, r) for r in rs]
                    LB.ON = True; tn_ = [Rn.unrank(n, r) for r in rs]
                    same &= check(f"{name} n={n}: same type at {len(rs)} ranks", to == tn_)
                    rt &= check(f"{name} n={n}: rank o unrank = id", all(Rn.rank(t) == r for r, t in zip(rs, tn_)))
            check(f"Q1 {name}: same bijection n <= {N0} (all ranks where t_n <= 20000) and 200 ranks at n = {big}; round trip", same and rt, quiet=False)
    finally:
        RK.LexLyndon.G = _cone
        LB.ON = True
    check(f"Q2 cone G = graded G on {GCMP['calls']} calls ({GCMP['bad']} differ)", GCMP["bad"] == 0 and GCMP["calls"] >= (100 if QUICK else 1000), quiet=False)
    print(f"     {time.time() - t0:.1f} s")

# ---------------------------------------------------------------- Q3
def q3(t0):
    print("Q3  sparse strict sets: asymmetric types; counts = dense (n <= 14), = typegen |Aut| = 1 (n <= limit), same type, round trip")
    N1 = 10 if QUICK else 14
    N2 = 8 if QUICK else 10
    for name, build, lim in strict():
        if QUICK: lim = min(lim, 4)
        Ro, Rn = ranker(build, False, True), ranker(build, True, True)
        LB.ON = False; co = [Ro.count(n) for n in range(N1 + 1)]
        LB.ON = True; cn = [Rn.count(n) for n in range(N1 + 1)]
        ok = check(f"asym {name}: sparse counts = dense counts to n = {N1}: {cn}", cn == co)
        tg = [sum(1 for t in build().types(n) if t.order == 1) for n in range(lim + 1)]
        ok &= check(f"asym {name}: counts = typegen types with |Aut| = 1 to n = {lim}: {tg}", tg == cn[:lim + 1])
        for n in range(N2 + 1):
            if co[n] > 20000: continue
            LB.ON = False; to = [Ro.unrank(n, r) for r in range(co[n])]
            LB.ON = True; tn_ = [Rn.unrank(n, r) for r in range(cn[n])]
            ok &= check(f"asym {name} n={n}: same type at every rank", to == tn_)
            ok &= check(f"asym {name} n={n}: rank o unrank = id", all(Rn.rank(t) == r for r, t in enumerate(tn_)))
        check(f"Q3 asym {name}: counts to {N1}, typegen to {lim}, same bijection and round trip to {N2}", ok, quiet=False)
    print(f"     {time.time() - t0:.1f} s")

# ---------------------------------------------------------------- Q4
def detects(mut, cases, N, asym):
    SILENT[0] = True
    hit = False
    try:
        for build in cases:
            LB.MUT.clear()
            Ro = ranker(build, False, asym); co = [Ro.count(n) for n in range(N + 1)]
            ref = {n: [Ro.unrank(n, r) for r in range(co[n])] for n in range(N + 1) if co[n] <= 3000}
            LB.MUT.add(mut)
            try:
                Rn = ranker(build, True, asym)
                cn = [Rn.count(n) for n in range(N + 1)]
                if cn != co: hit = True; break
                for n, ts in ref.items():
                    if [Rn.unrank(n, r) for r in range(co[n])] != ts: hit = True; break
                if hit: break
            except (AssertionError, IndexError, RecursionError, ZeroDivisionError, P.NotRealised):
                hit = True; break
    finally:
        SILENT[0] = False
        LB.MUT.clear(); LB.ON = True; LB.reset()
    return hit

def q4(t0):
    print("Q4  deliberately wrong rules are detected")
    cyc = dict(cyclic()); st = {nm: b for nm, b, _ in strict()}
    cases = {
        "cone-r-short": ([cyc["C_odd(A)"]], 9, False),
        "cone-b-short": ([cyc["C_odd(A)"]], 9, False),
        "sub-cand-drop": ([st["E_even(A)"], st["E_>=2(L+)"]], 12, True),
        "sub-multichoose": ([st["E_odd(X+X)"], st["E_even(A)"]], 10, True),
    }
    for mut, (cs, N, asym) in cases.items():
        check(f"Q4 wrong rule '{mut}' detected", detects(mut, cs, N, asym), quiet=False)
    print(f"     {time.time() - t0:.1f} s")

def main():
    t0 = time.time()
    q1q2(t0); q3(t0); q4(t0)
    print(f"\n{checks} checks, {len(fails)} failures, {time.time() - t0:.0f} s")
    for f in fails[:20]: print("  FAILED: " + f)
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
