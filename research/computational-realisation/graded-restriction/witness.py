"""Witness for library/realisations/graded-restriction.md (frozen rule in log.md).
Run: python3 witness.py [--quick] > witness-output.txt

Oracles: operation-types' inflation code (graded.ON = False: M = n + 1, dense
loops, loaded unchanged), typegen.py's definitional type enumeration, and the
unrestricted code.  Standard library only."""
import sys, os, time, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import graded as G
O, T, P, RK = G.O, G.T, G.P, G.RK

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
GE2, POS = card(lambda k: k >= 2, ">=2"), card(lambda k: k >= 1, ">=1")
R13 = card(lambda k: k % 3 == 1, "=1(3)")

def even_trees():
    """B = X . E_even(B): rooted trees in which every vertex has an even number of children
    (a restriction inside a guarded recursion)."""
    B = T.Rec("B"); return B.define(T.Prod(T.Xs(), T.Comp(O.Restr(T.Ek(), EVEN), B)))

def restrictions():
    """operation-types Q4's ten restricted species, then two more (name, builder, typegen limit)."""
    R = O.Restr
    return [
        ("E_even(C)", lambda: T.Comp(R(T.Ek(), EVEN), T.Cs()), 6),
        ("C_odd(A)", lambda: T.Comp(R(T.Cs(), ODD), T.rooted_trees()), 6),
        ("L_>=2(E2+X)", lambda: T.Comp(R(T.Ls(), GE2), T.Sum(T.Ek(2), T.Xs())), 6),
        ("E_=1(3)(X.E)", lambda: T.Comp(R(T.Ek(), R13), T.Prod(T.Xs(), T.Ek())), 6),
        ("(C(A))_even", lambda: R(T.Comp(T.Cs(), T.rooted_trees()), EVEN), 6),
        ("L_>=2(C_odd(X+X))", lambda: T.Comp(R(T.Ls(), GE2), T.Comp(R(T.Cs(), ODD), T.Sum(T.Xs(), T.Xs()))), 6),
        ("E_odd(E_even+(C))", lambda: T.Comp(R(T.Ek(), ODD), T.Comp(R(T.Ek(), card(lambda k: k % 2 == 0 and k > 0, "even+")), T.Cs())), 6),
        ("(C_odd)'", lambda: T.Der(R(T.Cs(), ODD)), 6),
        ("(S_even)*", lambda: T.Point(R(T.Ss(), EVEN)), 6),
        ("S_odd(C_>=2)", lambda: T.Comp(R(T.Ss(), ODD), R(T.Cs(), GE2)), 6),
        # two more: a restriction inside a guarded recursion, and a restricted composite at an argument
        ("B = X.E_even(B)", even_trees, 6),
        ("(E(C))_odd(X+X.X)", lambda: T.Comp(R(T.Comp(T.Ek(), T.Cs()), ODD), T.Sum(T.Xs(), T.Prod(T.Xs(), T.Xs()))), 5),
    ]

def ranker(build, on):
    G.ON = on; G.reset()
    return O.OpRanker(build())

def counts(build, on, N, budget=60.0):
    R = ranker(build, on)
    out, t0 = [], time.time()
    for n in range(N + 1):
        out.append(R.count(n))
        if time.time() - t0 > budget: break
    return R, out

# ---------------------------------------------------------------- Q1, Q2
def q1q2(t0):
    print("Q1  counts: graded = inflation code (n <= 12) = typegen types (n <= limit)")
    print("Q2  same bijection (terms with M erased, n <= 9) and rank o unrank = id (n <= 12)")
    N1 = 8 if QUICK else 12
    N2 = 6 if QUICK else 9
    for name, build, lim in restrictions():
        if QUICK: lim = min(lim, 4)
        Ro, co = counts(build, False, N1)
        Rg, cg = counts(build, True, N1)
        m = min(len(co), len(cg))
        ok = check(f"{name}: graded counts = inflation counts to n = {m - 1}: {cg[:m]}", co[:m] == cg[:m])
        if m - 1 < N1: print(f"     {name}: inflation code stopped at n = {m - 1} (60 s budget)")
        G.ON = True
        tg = [len(build().types(n)) for n in range(lim + 1)]
        ok &= check(f"{name}: graded counts = typegen types to n = {lim}: {tg}", tg == cg[:lim + 1])
        # Q2 same bijection
        same = True
        for n in range(N2 + 1):
            if n >= len(cg) or cg[n] > 20000 or n >= len(co): continue
            G.ON = False
            to = [G.erase_M(Ro.unrank(n, r)) for r in range(co[n])]
            G.ON = True
            tgd = [G.erase_M(Rg.unrank(n, r)) for r in range(cg[n])]
            same &= check(f"{name} n={n}: graded unrank = inflation unrank (M erased)", to == tgd)
        rng = random.Random(hash(name) & 0xffff)
        rt = True
        G.ON = True
        for n in range(min(N1, len(cg) - 1) + 1):
            rs = range(cg[n]) if cg[n] <= 20000 else [rng.randrange(cg[n]) for _ in range(200)]
            rt &= all(Rg.rank(Rg.unrank(n, r)) == r for r in rs)
        ok &= check(f"{name}: graded rank o unrank = id to n = {min(N1, len(cg) - 1)}", rt)
        check(f"Q1/Q2 {name}: counts, typegen, same bijection, round trip", ok and same, quiet=False)
    print(f"     {time.time() - t0:.1f} s")

# ---------------------------------------------------------------- Q3
def q3(t0):
    print("Q3  k-graded table: sum_k t(n, k) = unrestricted count (n <= 30); t(n, k) = typegen (n <= 6)")
    N = 16 if QUICK else 30
    pairs = [("E o C", T.Ek, T.Cs), ("C o A", T.Cs, T.rooted_trees),
             ("L o (E2 + X)", T.Ls, lambda: T.Sum(T.Ek(2), T.Xs())), ("E o (X.E)", T.Ek, lambda: T.Prod(T.Xs(), T.Ek())),
             ("S o C", T.Ss, T.Cs)]
    for name, F, W in pairs:
        G.ON = True; G.reset()
        R = O.OpRanker(T.Comp(O.Restr(F(), G.ALL), W()))
        U = O.OpRanker(T.Comp(F(), W()))
        good = True
        rows = {}
        for n in range(1, N + 1):
            row = G.graded_table(F(), W(), n, R)
            rows[n] = row
            good &= check(f"{name} n={n}: sum_k t(n,k) = {sum(row)} = unrestricted {U.count(n)}", sum(row) == U.count(n))
        check(f"Q3 {name}: sum over k of the graded table = unrestricted counts, n = 1..{N}", good, quiet=False)
        print(f"     {name}: t(8, k) = {rows[8]}")
    for name, F, W in pairs[:3]:
        good = True
        lim = 5 if QUICK else 6
        for n in range(1, lim + 1):
            G.ON = True; G.reset()
            row = G.graded_table(F(), W(), n)
            tgr = [len(T.Comp(O.Restr(F(), card(lambda x, k=k: x == k, "{%d}" % k)), W()).types(n)) for k in range(1, n + 1)]
            good &= check(f"{name} n={n}: t(n,k) = typegen {tgr}", row == tgr)
        check(f"Q3 {name}: t(n, k) = typegen types with k pieces, n <= {lim}", good, quiet=False)
    print(f"     {time.time() - t0:.1f} s")

# ---------------------------------------------------------------- Q4
def q4(t0):
    print("Q4  Lyndon counts by Moebius = multiset-code counts on every graded context")
    G.ON = True
    n_codes = n_vals = 0
    good = True
    for name, build, _ in restrictions():
        G.reset()
        R = O.OpRanker(build())
        for n in range(8 if QUICK else 11):
            R.count(n)
            if R.count(n) and R.count(n) <= 3000:
                for r in range(R.count(n)): R.unrank(n, r)
        for c, node in list(RK._codes.values()):
            if not isinstance(c, RK.LexLyndon) or G._gctx(c) is None: continue
            n_codes += 1
            ref = RK.Letters(c.a)                 # no context: rank.py's own l and lyn
            for s in sorted(c._lyn):
                n_vals += 1
                good &= check(f"{name}: lyn({s}) Moebius {c._lyn[s]} = multiset code {ref.lyn(s)}", c._lyn[s] == ref.lyn(s))
    check(f"Q4 Moebius Lyndon counts = multiset-code counts ({n_codes} graded cyclic codes, {n_vals} values)", good and n_vals > 0, quiet=False)
    print(f"     {time.time() - t0:.1f} s")

# ---------------------------------------------------------------- Q5
def detects(mut, cases, N):
    G.MUT.clear(); G.MUT.add(mut)
    SILENT[0] = True
    hit = False
    try:
        for name, build in cases:
            G.MUT.clear()
            _, co = counts(build, False, N, 30)
            G.MUT.add(mut)
            try:
                Rg, cg = counts(build, True, N, 30)
                if cg != co[:len(cg)]: hit = True; break
                for n in range(len(cg)):
                    if cg[n] > 3000: continue
                    G.ON = True
                    if any(Rg.rank(Rg.unrank(n, r)) != r for r in range(cg[n])): hit = True; break
                if hit: break
            except (AssertionError, IndexError, RecursionError, ZeroDivisionError, P.NotRealised):
                hit = True; break
    finally:
        SILENT[0] = False
        G.MUT.clear(); G.reset()
    return hit

def q5(t0):
    print("Q5  deliberately wrong rules are detected")
    R = O.Restr
    cases = {
        "M-n-minus-1": [("E_=1(3)(X.E)", lambda: T.Comp(R(T.Ek(), R13), T.Prod(T.Xs(), T.Ek())))],
        "cand-drop": [("E_even(C)", lambda: T.Comp(R(T.Ek(), EVEN), T.Cs()))],
        "reach-strict": [("C_odd(A)", lambda: T.Comp(R(T.Cs(), ODD), T.rooted_trees()))],
        "mobius-swap": [("C_odd(A)", lambda: T.Comp(R(T.Cs(), ODD), T.rooted_trees())),
                        ("L_>=2(C_odd(X+X))", lambda: T.Comp(R(T.Ls(), GE2), T.Comp(R(T.Cs(), ODD), T.Sum(T.Xs(), T.Xs()))))],
    }
    for mut, cs in cases.items():
        check(f"Q5 wrong rule '{mut}' detected", detects(mut, cs, 8), quiet=False)
    print(f"     {time.time() - t0:.1f} s")

def main():
    t0 = time.time()
    q1q2(t0); q3(t0); q4(t0); q5(t0)
    print(f"\n{checks} checks, {len(fails)} failures, {time.time() - t0:.0f} s")
    for f in fails[:20]: print("  FAILED: " + f)
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
