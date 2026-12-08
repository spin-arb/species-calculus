"""Witness for library/realisations/lri-t0-repair.md (frozen rule in log.md).
Run: python3 witness.py [--quick] > witness-output.txt

Oracles: lb.py's cone counter (lri._cone_G) for G; biv.py as integrated (its run-time
switch to lri's direct route) for unranks; lri.py's _G_rows where the defect cannot
occur.  Species builders as in bivariate-seq-cyc's witness.
Standard library only."""
import sys, os, time, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import t0 as F                      # before biv: biv's switch then wraps the repaired counter
sys.path.insert(0, os.path.join(HERE, "..", "bivariate-seq-cyc"))
import biv as B
X, LB, GR, O, T, P, RK = F.X, F.LB, F.GR, F.O, F.T, F.P, F.RK

QUICK = "--quick" in sys.argv
fails, checks = [], 0
def check(name, cond):
    global checks
    checks += 1
    print(("ok   " if cond else "FAIL ") + name)
    if not cond: fails.append(name)
    return cond

card, R = O.Card, O.Restr
EVEN, ODD = card(lambda k: k % 2 == 0, "even"), card(lambda k: k % 2 == 1, "odd")
GE2 = card(lambda k: k >= 2, ">=2")
SP = {
    "(C(X.L))_even(A)": lambda: T.Comp(R(T.Comp(T.Cs(), T.Prod(T.Xs(), T.Ls())), EVEN), T.rooted_trees()),
    "(L(C))_odd(A)": lambda: T.Comp(R(T.Comp(T.Ls(), T.Cs()), ODD), T.rooted_trees()),
    "C_odd(A)": lambda: T.Comp(R(T.Cs(), ODD), T.rooted_trees()),
    "L_>=2(C_odd(X+X))": lambda: T.Comp(R(T.Ls(), GE2), T.Comp(R(T.Cs(), ODD), T.Sum(T.Xs(), T.Xs()))),
    "(C(A))_even": lambda: R(T.Comp(T.Cs(), T.rooted_trees()), EVEN),
    "C_>=2(E2+X)": lambda: T.Comp(R(T.Cs(), GE2), T.Sum(T.Ek(2), T.Xs())),
    "(E(C))_odd(X+X.X)": lambda: T.Comp(R(T.Comp(T.Ek(), T.Cs()), ODD), T.Sum(T.Xs(), T.Prod(T.Xs(), T.Xs()))),
}
SP["(C(C))_odd(A)"] = lambda: T.Comp(R(T.Comp(T.Cs(), T.Cs()), ODD), T.rooted_trees())
SP["(C(X+X.X))_even(A)"] = lambda: T.Comp(R(T.Comp(T.Cs(), T.Sum(T.Xs(), T.Prod(T.Xs(), T.Xs()))), EVEN), T.rooted_trees())
EXTRA = ["(C(C))_odd(A)", "(C(X+X.X))_even(A)"]     # Q1c only: added after the quick run (log, attempt 1)
NEW = ["(C(X.L))_even(A)", "(L(C))_odd(A)"]
FIVE = ["C_odd(A)", "L_>=2(C_odd(X+X))", "(C(A))_even", "C_>=2(E2+X)", "(E(C))_odd(X+X.X)"]

def ranker(name):
    B.reset(); F.STATS["shared_rows"] = 0
    return O.OpRanker(SP[name]())

def exhaust(name, N, cap=20000):
    """rank o unrank = id at every rank, n = 1..N while t_n <= cap; returns last n."""
    last = 0
    for n in range(1, N + 1):
        Rk = ranker(name); t = Rk.count(n)
        if t > cap: break
        for r in range(t): assert Rk.rank(Rk.unrank(n, r)) == r
        last = n
    return last

# ---------------------------------------------------------------- G against an oracle
CMP = {"calls": 0, "bad": 0, "raised": 0, "shared": 0, "products_a": 0, "products_b": 0}
def make_cmp(oracle):
    def g(self, v):
        p0 = X.STATS["products"]; s0 = F.STATS["shared_rows"]
        try: a = F._G_t0(self, v)
        except AssertionError:
            CMP["raised"] += 1; a = None
        CMP["shared"] += F.STATS["shared_rows"] - s0
        p1 = X.STATS["products"]
        b = oracle(self, v)
        if GR._gctx(self) is not None:
            CMP["calls"] += 1
            CMP["products_a"] += p1 - p0; CMP["products_b"] += X.STATS["products"] - p1
            if a != b: CMP["bad"] += 1
        return b
    return g

def with_cmp(oracle, f):
    for k in CMP: CMP[k] = 0
    B.ON = False; B.OFF.add("lri-fix")            # counts as lri.py; no run-time switch
    RK.LexLyndon.G = make_cmp(oracle)
    try: return f()
    finally:
        RK.LexLyndon.G = B._G_safe; B.ON = True; B.OFF.discard("lri-fix")

def q1():
    print("Q1  repaired route: G = lb.py's G on every graded call (exhaustive unranks, n <= 9)")
    for name in NEW:
        n = with_cmp(X._cone_G, lambda: exhaust(name, 7 if QUICK else 9))
        check(f"{name}: to n = {n}, {CMP['calls']} calls, {CMP['bad']} differ, {CMP['raised']} raise; "
              f"repaired terms {CMP['shared']}", CMP["bad"] == 0 and CMP["raised"] == 0 and CMP["calls"] > 0 and CMP["shared"] >= 100)
    print("Q1b every group forced through T_0")
    e = X.EFRAC; X.EFRAC = 0
    try:
        for name in NEW + ["C_odd(A)"]:
            n = with_cmp(X._cone_G, lambda: exhaust(name, 7 if QUICK else 8))
            check(f"{name} (forced): to n = {n}, {CMP['calls']} calls, {CMP['bad']} differ, {CMP['raised']} raise; "
                  f"repaired terms {CMP['shared']}", CMP["bad"] == 0 and CMP["raised"] == 0 and CMP["calls"] > 0)
    finally: X.EFRAC = e

def q1c():
    print("Q1c (added after the quick run, not part of the frozen rule): two more species with C below a deeper context")
    for name in EXTRA:
        n = with_cmp(X._cone_G, lambda: exhaust(name, 7 if QUICK else 9))
        check(f"{name}: to n = {n}, {CMP['calls']} calls, {CMP['bad']} differ, {CMP['raised']} raise; "
              f"repaired terms {CMP['shared']}", CMP["bad"] == 0 and CMP["raised"] == 0 and CMP["calls"] > 0 and CMP["shared"] >= 100)
        F.MUTS.add("e-rows-only")
        try: n = with_cmp(X._cone_G, lambda: exhaust(name, 7 if QUICK else 9))
        finally: F.MUTS.discard("e-rows-only")
        check(f"{name} with e-rows-only: to n = {n}, {CMP['bad']} of {CMP['calls']} calls differ ({CMP['raised']} raise)", CMP["bad"] > 0)

def q2():
    print("Q2  lri.py's rule (e-rows-only) reproduces the defect")
    F.MUTS.add("e-rows-only")
    try:
        name = NEW[0]
        n = with_cmp(X._cone_G, lambda: exhaust(name, 7))
        check(f"{name} with e-rows-only: to n = {n}, {CMP['bad']} of {CMP['calls']} calls differ or raise ({CMP['raised']} raise)",
              CMP["bad"] > 0)
    finally: F.MUTS.discard("e-rows-only")

def q3():
    print("Q3  directly at an inflation nothing changes: t0 = lri.py's _G_rows, same products, no repaired term")
    for name in FIVE:
        n = with_cmp(F.original, lambda: exhaust(name, 6 if QUICK else 8))
        check(f"{name}: to n = {n}, {CMP['calls']} calls, {CMP['bad']} differ; repaired terms {CMP['shared']}; "
              f"products {CMP['products_a']} = {CMP['products_b']}",
              CMP["bad"] == 0 and CMP["calls"] > 0 and CMP["shared"] == 0 and CMP["products_a"] == CMP["products_b"])

def terms(name, n, rs, repaired):
    """unranks with biv's tables; repaired: t0's route under biv (switch off); else biv as integrated."""
    F.ON = repaired
    if repaired: B.OFF.add("lri-fix")
    try:
        Rk = ranker(name); Rk.count(n)
        out = [GR.erase_M(Rk.unrank(n, r)) for r in rs]
        ok = all(Rk.rank(Rk.unrank(n, r)) == r for r in rs)
        return out, ok, dict(X.STATS), F.STATS["shared_rows"], B.STATS["lri_direct"]
    finally:
        F.ON = True; B.OFF.discard("lri-fix")

def q4():
    print("Q4  composed with biv.py (switch off): same unrank as biv as integrated")
    rng = random.Random(20261208)
    for name in NEW:
        ok, lines = True, 0
        for n in range(1, (7 if QUICK else 9) + 1):
            Rk = ranker(name); t = Rk.count(n)
            if t > 20000: break
            a, _, _, _, _ = terms(name, n, range(t), False)
            b, ok2, _, _, sw = terms(name, n, range(t), True)
            ok &= a == b and ok2 and sw == 0
            lines = n
        for n in ((12, 16) if QUICK else (12, 16, 20)):
            Rk = ranker(name); t = Rk.count(n)
            rs = [rng.randrange(t) for _ in range(20 if QUICK else 50)]
            a, _, _, _, _ = terms(name, n, rs, False)
            b, ok2, _, _, _ = terms(name, n, rs, True)
            ok &= a == b and ok2
        check(f"{name}: same type at every rank to n = {lines}, at random ranks n = 12, 16, 20; rank o unrank = id", ok)

def q5():
    print("Q5  cost (observation): one unrank at the same random ranks; biv's direct-route switch vs repaired T_0 route")
    rng = random.Random(5)
    for name in NEW + EXTRA:
        for n in ((20, 30) if QUICK else (20, 30, 40)):
            Rk = ranker(name); t = Rk.count(n)
            rs = [rng.randrange(t) for _ in range(3)]
            line = []
            for repaired in (False, True):
                F.ON = repaired
                if repaired: B.OFF.add("lri-fix")
                try:
                    Rk = ranker(name); Rk.count(n)
                    p0 = X.STATS["products"]; tt = time.time()
                    out = [GR.erase_M(Rk.unrank(n, r)) for r in rs]
                    dt = time.time() - tt
                    line.append((dt, X.STATS["products"] - p0, X.STATS["routedE"], X.STATS["groups"], out))
                finally:
                    F.ON = True; B.OFF.discard("lri-fix")
            (d0, p0, _, g0, o0), (d1, p1, r1, g1, o1) = line
            print(f"     {name} n = {n}: direct {d0:.2f} s, {p0} products; repaired T_0 {d1:.2f} s, {p1} products "
                  f"({r1} of {g1} groups routed); same types {o0 == o1}")
            if d0 + d1 > 240: break

t_start = time.time()
q1(); q1c(); q2(); q3(); q4(); q5()
print(f"\n{checks} checks, {len(fails)} failures, {time.time() - t_start:.0f} s")
for f in fails: print("FAILED: " + f)
