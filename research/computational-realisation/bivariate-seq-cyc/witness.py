"""Witness for library/realisations/bivariate-seq-cyc.md (frozen rule in log.md).
Run: python3 witness.py [--quick] > witness-output.txt

Oracles: lyndon-row-inversion's lri.py as integrated (biv.ON = False), itself checked
against lb.py, graded.py, optypes.py and typegen.py; lb.py's cone counter (lri.ON =
False) for G; typegen.py's definitional types for the species new here.
Standard library only."""
import sys, os, time, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import biv as B
X, LB, GR, O, T, P, RK = B.X, B.LB, B.GR, B.O, B.T, B.P, B.RK

QUICK = "--quick" in sys.argv
fails, checks = [], 0
def check(name, cond, quiet=True):
    global checks
    checks += 1
    if not cond:
        fails.append(name); print("FAIL " + name)
    elif not quiet:
        print("ok   " + name)
    return cond

card = O.Card
EVEN, ODD = card(lambda k: k % 2 == 0, "even"), card(lambda k: k % 2 == 1, "odd")
GE2, POS = card(lambda k: k >= 2, ">=2"), card(lambda k: k >= 1, ">=1")
R13 = card(lambda k: k % 3 == 1, "=1(3)")
R = O.Restr

def even_trees():
    Bn = T.Rec("B"); return Bn.define(T.Prod(T.Xs(), T.Comp(R(T.Ek(), EVEN), Bn)))

def species():
    """(name, builder, new here)"""
    return [
        ("E_even(C)", lambda: T.Comp(R(T.Ek(), EVEN), T.Cs()), False),
        ("C_odd(A)", lambda: T.Comp(R(T.Cs(), ODD), T.rooted_trees()), False),
        ("L_>=2(E2+X)", lambda: T.Comp(R(T.Ls(), GE2), T.Sum(T.Ek(2), T.Xs())), False),
        ("E_=1(3)(X.E)", lambda: T.Comp(R(T.Ek(), R13), T.Prod(T.Xs(), T.Ek())), False),
        ("(C(A))_even", lambda: R(T.Comp(T.Cs(), T.rooted_trees()), EVEN), False),
        ("L_>=2(C_odd(X+X))", lambda: T.Comp(R(T.Ls(), GE2), T.Comp(R(T.Cs(), ODD), T.Sum(T.Xs(), T.Xs()))), False),
        ("E_odd(E_even+(C))", lambda: T.Comp(R(T.Ek(), ODD), T.Comp(R(T.Ek(), card(lambda k: k % 2 == 0 and k > 0, "even+")), T.Cs())), False),
        ("(C_odd)'", lambda: T.Der(R(T.Cs(), ODD)), False),
        ("(S_even)*", lambda: T.Point(R(T.Ss(), EVEN)), False),
        ("S_odd(C_>=2)", lambda: T.Comp(R(T.Ss(), ODD), R(T.Cs(), GE2)), False),
        ("B = X.E_even(B)", even_trees, False),
        ("(E(C))_odd(X+X.X)", lambda: T.Comp(R(T.Comp(T.Ek(), T.Cs()), ODD), T.Sum(T.Xs(), T.Prod(T.Xs(), T.Xs()))), False),
        ("C_>=2(E2+X)", lambda: T.Comp(R(T.Cs(), GE2), T.Sum(T.Ek(2), T.Xs())), False),
        ("(L(C))_odd(A)", lambda: T.Comp(R(T.Comp(T.Ls(), T.Cs()), ODD), T.rooted_trees()), True),
        ("(C(X.L))_even(A)", lambda: T.Comp(R(T.Comp(T.Cs(), T.Prod(T.Xs(), T.Ls())), EVEN), T.rooted_trees()), True),
    ]
SP = species()
CYC_NEW = ["(C(X.L))_even(A)", "(L(C))_odd(A)"]
LRI_FIVE = ["C_odd(A)", "L_>=2(C_odd(X+X))", "(C(A))_even", "C_>=2(E2+X)", "(E(C))_odd(X+X.X)"]

def ranker(build, on):
    B.ON = on; B.reset()
    return O.OpRanker(build())

def counts(build, on, N, budget=60.0):
    Rk = ranker(build, on)
    out, t0 = [], time.time()
    for n in range(N + 1):
        out.append(Rk.count(n))
        if time.time() - t0 > budget: break
    return Rk, out

# ---------------------------------------------------------------- Q1
def q1():
    print("Q1  counts: biv = lri (oracle) to n = 30 (60 s budget); new species = typegen to n = 6")
    N = 16 if QUICK else 30
    for name, build, new in SP:
        _, co = counts(build, False, N)
        _, cb = counts(build, True, N)
        m = min(len(co), len(cb))
        check(f"{name}: counts equal to n = {m - 1} (t_{m-1} = {cb[m-1]}); tables {B.STATS['tables']}, served {B.STATS['served']}",
              co[:m] == cb[:m], quiet=False)
        if new:
            lim = 5 if QUICK else 6
            tg = [len(build().types(n)) for n in range(lim + 1)]
            check(f"{name}: counts = typegen's definitional types to n = {lim}: {tg}", cb[:lim + 1] == tg, quiet=False)

# ---------------------------------------------------------------- Q2
SERVED = []
def _rec(kind, f):
    def g(self, ctx, n, *j):
        before = B.STATS["served"]
        v = f(self, ctx, n, *j)
        if B.STATS["served"] > before: SERVED.append((kind, self, ctx, n, v))
        return v
    return g
P.Seq._coef = _rec("seq", P.Seq._coef)
P.Cyc._coef = _rec("cyc", P.Cyc._coef)
P.Set.e = _rec("set", P.Set.e)

def q2():
    print("Q2  every served coefficient satisfies the earlier code's one-step recurrence (counts to n = 24)")
    N = 14 if QUICK else 24
    total = 0
    for name, build, _ in SP:
        SERVED.clear()
        Rk = ranker(build, True)
        Rk.count(N)
        bad = 0
        recs = list(SERVED)
        for kind, node, ctx, n, v in recs:
            if kind == "seq": w = B._o_seq(node, ctx, n)
            elif kind == "cyc": w = B._o_cyc(node, ctx, n)
            else:
                node._t.pop((ctx, n, None), None)
                w = B._o_set_e(node, ctx, n, None)
            if w != v: bad += 1
        total += len(recs)
        check(f"{name}: {len(recs)} served entries, {bad} differ", bad == 0, quiet=False)
    check(f"Q2 total entries checked {total} >= 10000", total >= 10000 or QUICK, quiet=False)

# ---------------------------------------------------------------- Q3, Q4
GCALLS = {"calls": 0, "bad": 0}
_G = B._lri_G
def _G_cmp(self, v):
    a = B._G_safe(self, v)
    if GR._gctx(self) is not None and X.ON:
        X.ON = False
        try: b = _G(self, v)
        finally: X.ON = True
        GCALLS["calls"] += 1
        if a != b: GCALLS["bad"] += 1
    return a

def terms(Rk, n, rs):
    return [GR.erase_M(Rk.unrank(n, r)) for r in rs]

def q3():
    print("Q3  same bijection: unrank biv = oracle (M erased), rank o unrank = id")
    N1 = 7 if QUICK else 9
    rng = random.Random(20261208)
    for name, build, _ in SP:
        lines = 0
        ok = True
        for n in range(1, N1 + 1):
            Ro = ranker(build, False); t = Ro.count(n)
            if t > 20000: break
            a = terms(Ro, n, range(t))
            Rb = ranker(build, True); Rb.count(n)
            b = terms(Rb, n, range(t))
            ok &= a == b
            ok &= all(Rb.rank(Rb.unrank(n, r)) == r for r in range(t))
            lines += 1
        for n in ((12, 16) if QUICK else (12, 16, 20)):
            Ro = ranker(build, False); t = Ro.count(n)
            if t == 0: continue
            rs = [rng.randrange(t) for _ in range(20 if QUICK else 100)]
            a = terms(Ro, n, rs)
            Rb = ranker(build, True); Rb.count(n)
            ok &= a == terms(Rb, n, rs)
            ok &= all(Rb.rank(Rb.unrank(n, r)) == r for r in rs)
        check(f"{name}: same type at every rank to n = {lines}, at random ranks n = 12, 16, 20", ok, quiet=False)
    build = dict((s[0], s[1]) for s in SP)["C_odd(A)"]
    n = 40 if QUICK else 60
    Ro = ranker(build, False); t = Ro.count(n)
    rs = [rng.randrange(t) for _ in range(10)]
    a = terms(Ro, n, rs)
    Rb = ranker(build, True); Rb.count(n)
    check(f"C_odd(A): same type at 10 random ranks at n = {n}", a == terms(Rb, n, rs) and all(Rb.rank(Rb.unrank(n, r)) == r for r in rs), quiet=False)

def q4():
    print("Q4  the repair of lri.py's T_0 route: G = lb.py's G with it; a difference or a raise without it")
    N1 = 7 if QUICK else 9
    RK.LexLyndon.G = _G_cmp
    try:
        for name in CYC_NEW:
            build = dict((s[0], s[1]) for s in SP)[name]
            GCALLS["calls"] = GCALLS["bad"] = 0
            for n in range(1, N1 + 1):
                Rb = ranker(build, True); t = Rb.count(n)
                if t > 20000: break
                for r in range(t): Rb.unrank(n, r)
            check(f"{name}: with the repair, {GCALLS['calls']} graded G calls, {GCALLS['bad']} differ from lb.py",
                  GCALLS["bad"] == 0 and GCALLS["calls"] > 0, quiet=False)
        build = dict((s[0], s[1]) for s in SP)["(C(X.L))_even(A)"]
        B.OFF.add("lri-fix")
        GCALLS["calls"] = GCALLS["bad"] = 0
        raised = None
        try:
            for n in range(1, 9):
                Rb = ranker(build, True); t = Rb.count(n)
                for r in range(t): Rb.unrank(n, r)
        except AssertionError as e:
            raised = (n, str(e))
        finally:
            B.OFF.discard("lri-fix")
        check(f"(C(X.L))_even(A) without the repair: {GCALLS['bad']} of {GCALLS['calls']} G calls differ; raised {raised}",
              GCALLS["bad"] > 0 or raised is not None, quiet=False)
    finally:
        RK.LexLyndon.G = B._G_safe
    for name in LRI_FIVE:
        build = dict((s[0], s[1]) for s in SP)[name]
        Rb = ranker(build, True)
        for n in range(1, 10):
            t = Rb.count(n)
            for r in range(min(t, 2000)): Rb.unrank(n, r)
        check(f"{name}: the repair never triggers (direct inflation): {B.STATS['lri_direct']} triggers",
              B.STATS["lri_direct"] == 0, quiet=False)

# ---------------------------------------------------------------- Q5
WRONG = ["width-half", "cut-short", "rho-no-j", "phi-one", "cyc-div-q", "set-H-no-r", "set-H-l1", "gather-one-row", "ignore-rec"]
def q5():
    print("Q5  wrong rules detected (count differs from the oracle at n <= 20, or a raise)")
    N = 20
    ref = {}
    for name, build, _ in SP:
        _, ref[name] = counts(build, False, N)
    for mut in WRONG:
        B.MUT.clear(); B.MUT.add(mut)
        how = None
        for name, build, _ in SP:
            try:
                _, cb = counts(build, True, N)
                m = min(len(cb), len(ref[name]))
                if cb[:m] != ref[name][:m]:
                    how = f"{name} counts differ"; break
            except (AssertionError, RecursionError) as e:
                how = f"{name} raised {type(e).__name__}: {str(e)[:50]}"; break
        B.MUT.clear()
        check(f"wrong rule {mut}: {how}", how is not None, quiet=False)

t0 = time.time()
q1(); q2(); q3(); q4(); q5()
print(f"\n{checks} checks, {len(fails)} failures, {time.time() - t0:.0f} s")
for f in fails: print("FAILED: " + f)
