"""Finite checks for library/realisations/type-ranking.md.
Run: python3 witness.py [--quick]     Exit status 0 iff every check passes.
Standard library only.  The frozen rule (R1-R5) is in log.md.

Oracles independent of rank.py: type-generation's definitional enumeration,
transport and brute-force orbits (its witness.py, definitions only, loaded
unchanged); polya-sampling's counts and sampler (polya.py, loaded unchanged).
"""
import sys, os, time, random, threading
HERE = os.path.dirname(os.path.abspath(__file__))
TGD = os.path.join(HERE, "..", "type-generation")
PSD = os.path.join(HERE, "..", "polya-recursive-sampling")
sys.path[:0] = [HERE, TGD, PSD]
import typegen as T
import polya as P
import rank as RK

QUICK = "--quick" in sys.argv
fails, checks = [], 0
def check(name, cond, quiet=True):
    global checks
    checks += 1
    if not cond:
        fails.append(name)
        print(("  (mutant caught) " if name.startswith("[mut]") else "FAIL ") + name)
    elif not quiet:
        print("ok   " + name)
    return cond

TGW = os.path.join(TGD, "witness.py")
src = open(TGW).read()
src = src[:src.index("# ------------------------------------------------------------------ run")]
tg = {"__name__": "tgw", "__file__": TGW}
_argv = sys.argv; sys.argv = [TGW]
exec(compile(src, TGW, "exec"), tg)
sys.argv = _argv

# brute-force limits and series degrees as in polya-sampling's witness
LIMIT = {"S(C)": 5, "E(C)'": 5, "S(C)'": 4, "L(C)*": 5, "C'(A)": 5, "C*(A)": 5,
         "A'": 5, "S(E2+X)": 5, "C(C)": 5}
HEAVY = {"S(C)", "S(C)'", "E(C)'", "C'(A)", "C*(A)", "L(C)*", "A'"}

def zoo():
    return [(name, F) for name, F, _ in tg["zoo"]()]

def fresh(name):
    return dict(zoo())[name]

# ------------------------------------------------------------------ R1: the ranking's own totals
def own(N, ctx, n, memo):
    """t_n recomputed with the ranking's own codes for E, E_k and C (product form
    and Lyndon counts), polya only for the arguments' coefficients."""
    key = (id(N), ctx, n)
    if key in memo:
        if memo[key] is None: raise RecursionError("unguarded")
        return memo[key]
    memo[key] = None
    if isinstance(N, P.Zero): v = 0
    elif isinstance(N, P.One): v = 1 if n == 0 else 0
    elif isinstance(N, P.Atom): v = P.arg_coef(ctx, n)
    elif isinstance(N, P.Sum): v = own(N.F, ctx, n, memo) + own(N.G, ctx, n, memo)
    elif isinstance(N, P.Prod):
        v = 0
        for i in range(n + 1):
            if i <= n - i:
                a = own(N.F, ctx, i, memo); v += a * own(N.G, ctx, n - i, memo) if a else 0
            else:
                b = own(N.G, ctx, n - i, memo); v += own(N.F, ctx, i, memo) * b if b else 0
    elif isinstance(N, P.Comp): v = own(N.F, (N.G, ctx), n, memo)
    elif isinstance(N, P.Map): v = own(N.N, ctx, n, memo)
    elif isinstance(N, P.Rec): v = own(N.body, ctx, n, memo)
    elif isinstance(N, P.Set): v = RK.code("E", N, ctx).f(n, n, N.k)
    elif isinstance(N, P.Seq): v = 1 if n == 0 else sum(P.arg_coef(ctx, m) * own(N, ctx, n - m, memo) for m in range(1, n + 1))
    elif isinstance(N, P.Cyc):
        Lt = RK.code("C", N, ctx)
        v = sum(Lt.lyn(n // d) for d in RK.divisors(n)) if n else 0
    else: raise P.NotRealised(type(N).__name__)
    memo[key] = v
    return v

# ------------------------------------------------------------------ R2: bijection onto brute-force orbits
def r2(name, F, n, tag=""):
    R = RK.Ranker(F, T)
    tn = R.count(n)
    U = tuple(range(n))
    Es = F.enum(U)
    ids = tg["orbit_ids"](F, U, Es)
    orbits = set(ids.values())
    if not check(f"{tag}{name} n={n}: t_n = number of brute-force orbits ({tn} vs {len(orbits)})", tn == len(orbits)):
        return False
    terms = [R.unrank(n, r) for r in range(tn)]
    ok = check(f"{tag}{name} n={n}: unrank injective", len(set(terms)) == tn)
    ok &= check(f"{tag}{name} n={n}: rank o unrank = id", all(R.rank(t) == r for r, t in enumerate(terms)))
    Eset = set(Es)
    hit = set()
    for t in terms:
        s = R.build(t)
        if not check(f"{tag}{name} n={n}: built structure valid for {t!r}", s in Eset):
            return False
        hit.add(ids[s])
    ok &= check(f"{tag}{name} n={n}: every orbit hit exactly once ({len(hit)} of {tn})", len(hit) == tn == len(terms))
    return ok

# ------------------------------------------------------------------ G(v) on every word, against brute force
def all_words(Lt, s):
    if s == 0: yield (); return
    for m in range(1, s + 1):
        for q in range(Lt.a(m)):
            for w in all_words(Lt, s - m): yield ((m, q),) + w

def gcheck_one(name, smax, tag=""):
    F = fresh(name)
    R = RK.Ranker(F, T); R.count(smax)
    Lt = RK.code("C", R.N.F, (R.N.G, None))
    ok, nw = True, 0
    for s in range(1, smax + 1):
        ws = list(all_words(Lt, s))
        lyn = sorted(w for w in ws if len(RK.duval(w)) == 1)
        for v in ws:
            nw += 1
            if Lt.count_le(v) != sum(1 for w in lyn if w <= v):
                ok = False; break
        if not ok: break
    check(f"{tag}R3 {name}: count_le(v) = brute-force number of Lyndon words <= v for all {nw} words v of order <= {smax}", ok, quiet=bool(tag))
    return ok

def gcheck():
    RK.STATS["cycle_of_order_s"] = RK.STATS["cycles_seen"] = 0
    for name, smax in (("C(X+X)", 10 if not QUICK else 8), ("C(X.L)", 10 if not QUICK else 8), ("C(A)", 7)):
        gcheck_one(name, smax)

# ------------------------------------------------------------------ R5 helpers
def gm_chain_stats(F, smax, cap):
    """Garsia-Milne chains over all Lyndon words of order s of the argument of C."""
    RK.CYCLIC = "gm"; RK.reset()
    R = RK.Ranker(F, T)
    R.count(smax)
    # find the Cyc node and its context: F is C o W, compiled as Comp(Cyc, W)
    N = R.N
    assert isinstance(N, P.Comp) and isinstance(N.F, P.Cyc)
    ctx = (N.G, None)
    Lt = RK.code("C", N.F, ctx)
    rows = []
    for s in range(1, smax + 1):
        ly = Lt.lyn(s)
        if ly > cap: break
        RK.STATS["by_s"].clear()
        lens = []
        for q in range(ly):
            before = RK.STATS["by_s"].get(s, [0, 0, 0])[:]
            w = Lt.lyn_unrank(s, q)
            row = RK.STATS["by_s"][s]
            lens.append(row[1] - before[1])
        nb = Lt.nonlyn(s)
        rows.append((s, ly, nb, max(lens) if lens else 0, sum(lens), Lt.l(s)))
    RK.CYCLIC = "lex"; RK.reset()
    return rows

# ------------------------------------------------------------------ run
def main():
    t0 = time.time()
    Z = zoo()
    realised = []
    print("R1  the ranking's own totals against polya-sampling's counts")
    for name, F in Z:
        try:
            R = RK.Ranker(F, T)
        except P.NotRealised as e:
            check(f"{name}: refused only because it contains a cartesian product", "x" in name and "cartesian" in str(e))
            continue
        realised.append((name, F))
        N = 8 if name in HEAVY else (12 if not QUICK else 8)
        memo = {}
        got = [own(R.N, None, n, memo) for n in range(N + 1)]
        ref = [R.count(n) for n in range(N + 1)]
        check(f"R1 {name}: own totals = polya t_n to degree {N}: {got[:9]}...", got == ref, quiet=False)
    check(f"R1: {len(realised)} of {len(Z)} species realised; the refused are exactly those containing x",
          len(Z) - len(realised) == sum(1 for nm, _ in Z if "x" in nm), quiet=False)
    print(f"     {time.time() - t0:.1f} s")

    for mode in ("lex", "gm"):
        RK.CYCLIC = mode; RK.reset()
        print(f"R2  bijection onto brute-force S_n-orbits (cyclic ranking: {mode})")
        for name, _ in realised:
            lim = LIMIT.get(name, 6)
            if QUICK: lim = min(lim, 4)
            good = all(r2(name, fresh(name), n) for n in range(lim + 1))
            check(f"R2[{mode}] {name}: bijection [0, t_n) -> isomorphism types, n <= {lim}", good, quiet=False)
        print(f"     {time.time() - t0:.1f} s")
    RK.CYCLIC = "lex"; RK.reset()

    print("R3  beyond brute force")
    for name, _ in realised:
        R = RK.Ranker(fresh(name), T)
        top = 10 if not QUICK else 7
        ok, done = True, 0
        for n in range(top + 1):
            tn = R.count(n)
            if tn > 20000: continue
            ok &= all(R.rank(R.unrank(n, r)) == r for r in range(tn))
            done = n
        check(f"R3 {name}: rank o unrank = id on all r < t_n, every n <= {top} with t_n <= 20000 (largest n {done})", ok, quiet=False)
    rnd = random.Random(20261208)
    big = ["A", "C(A)", "S(A)", "S", "E(C)", "P", "A_L", "L(C)", "C(X+X)", "S(C)", "A'", "C*(A)"]
    for name in big:
        R = RK.Ranker(fresh(name), T)
        S = R.S
        pick = P.rng_pick(rnd)
        for n in ((30, 60) if not QUICK else (20,)):
            tn = R.count(n)
            k = 200 if not QUICK else 30
            if name in ("S(C)", "C*(A)", "A'") : k //= 4
            rs = [rnd.randrange(tn) for _ in range(k)]
            ok = all(R.rank(R.unrank(n, r)) == r for r in rs)
            check(f"R3 {name} n={n}: rank o unrank = id on {k} random ranks of {tn}", ok, quiet=False)
            samples = [S.sample(n, pick) for _ in range(k // 4)]
            ok = all(0 <= R.rank(t) < tn and R.unrank(n, R.rank(t)) == t for t in samples)
            check(f"R3 {name} n={n}: polya's canonical samples are ranked and recovered exactly ({k // 4})", ok, quiet=False)
    # the cyclic code is lexicographic on Lyndon words and agrees with the CFL count
    for name, smax in (("C(X+X)", 12), ("C(X.L)", 12), ("C(A)", 9)):
        F = fresh(name)
        R = RK.Ranker(F, T); R.count(smax)
        Lt = RK.code("C", R.N.F, (R.N.G, None))
        ok = True
        for s in range(1, smax + 1):
            ly = Lt.lyn(s)
            ws = [Lt.lyn_unrank(s, q) for q in range(ly)]
            ok &= all(len(RK.duval(w)) == 1 for w in ws)
            ok &= all(ws[i] < ws[i + 1] for i in range(len(ws) - 1))
            ok &= Lt.count_le(Lt.maxext([], s)) == ly
        check(f"R3 {name}: cyclic code lists Lyndon words in strictly increasing lexicographic order, count = CFL count, s <= {smax}", ok, quiet=False)
    gcheck()
    print(f"     advance cycles met in the all-words check: {RK.STATS['cycles_seen']} automata with a cycle, "
          f"{RK.STATS['cycle_of_order_s']} with a cycle of order exactly s (only those survive the Moebius sum)")
    print(f"     {time.time() - t0:.1f} s")

    print("R4  mutations (each must be detected by R2)")
    MUTS = [("ms-binom", "E(C)", 4, "lex"), ("ms-no-shift", "A", 6, "lex"), ("set-k-cap", "E3(X.E)", 5, "lex"),
            ("prod-radix", "A*", 4, "lex"), ("lex-no-mobius", "C(X+X)", 6, "lex"), ("seq-no-offset", "L(C)", 4, "lex"), ("sum-swap", "L+C", 3, "lex"),
            ("cyc-d1-only", "C(X+X)", 4, "lex"),
            ("lyn-no-chain", "C(X+X)", 4, "gm")]
    for mut, name, n, mode in MUTS:
        RK.MUT.clear(); RK.MUT.add(mut); RK.CYCLIC = mode; RK.reset()
        bad = False
        old = len(fails)
        try:
            for k in range(n + 1):
                if not r2(name, fresh(name), k, tag="[mut] "):
                    bad = True; break
        except Exception as e:
            print(f"  (mutant caught) [mut] {name}: {type(e).__name__}: {str(e)[:60]}")
            bad = True
        del fails[old:]
        RK.MUT.clear(); RK.CYCLIC = "lex"; RK.reset()
        check(f"R4 mutation {mut} on {name} ({mode}) detected", bad, quiet=False)
    print("     one rule of the counting automaton is inert on R2 (not exercised by the words the ranking queries);")
    print("     it is detected by the all-words check of count_le instead:")
    for mut in ("lex-longest-only",):
        RK.MUT.clear(); RK.MUT.add(mut); RK.reset()
        old = len(fails)
        inert = True
        try:
            for k in range(7):
                if not r2("C(X+X)", fresh("C(X+X)"), k, tag="[mut] "): inert = False; break
        except Exception: inert = False
        del fails[old:]
        RK.reset()
        try: bad = not gcheck_one("C(X+X)", 8, tag="[mut] ")
        except Exception: bad = True
        del fails[old:]
        RK.MUT.clear(); RK.reset()
        print(f"     {mut}: inert on R2 for C(X+X), n <= 6: {inert}")
        check(f"R4 mutation {mut} detected by the all-words count_le check", bad, quiet=False)

    print("R5  cost (observation, one machine)")
    print("     Garsia-Milne chain lengths over all Lyndon words of order s: s, lyn_s, |B_s| (non-Lyndon words), max, mean, bound |B_s|/lyn_s")
    for name, smax, cap in (("C(X+X)", 16 if not QUICK else 12, 5000), ("C(X.L)", 16 if not QUICK else 12, 5000), ("C(A)", 11 if not QUICK else 9, 5000)):
        rows = gm_chain_stats(fresh(name), smax, cap)
        for s, ly, nb, mx, tot, l in rows:
            print(f"     {name} s={s}: lyn={ly} |B|={nb} max={mx} mean={tot / ly if ly else 0:.3f} bound={nb / ly if ly else 0:.3f}")
        check(f"R5 {name}: mean chain <= |B_s|/lyn_s at every s (Theorem 3.3 b)", all(tot <= nb for s, ly, nb, mx, tot, l in rows), quiet=False)
        check(f"R5 {name}: lyn_s + |B_s| = l_s at every s", all(ly + nb == l for s, ly, nb, mx, tot, l in rows), quiet=False)
    print("     time per unrank / rank (3 random ranks each)")
    for mode, cases in (("gm", [("C(X+X)", (10, 20) if QUICK else (10, 20, 26))]),
                        ("lex", [("C(X+X)", (26, 100) if QUICK else (26, 100, 200)), ("A", (100, 300) if QUICK else (100, 300, 1000)),
                                 ("E(C)", (100, 300) if QUICK else (100, 300, 1000)), ("C(A)", (100,) if QUICK else (100, 200)),
                                 ("S(A)", (100,) if QUICK else (100, 200))])):
        for name, ns in cases:
            for n in ns:
                RK.CYCLIC = mode; RK.reset()
                R = RK.Ranker(fresh(name), T)
                ta = time.time(); tn = R.count(n); tb = time.time()
                rs = [rnd.randrange(tn) for _ in range(3)]
                us = [R.unrank(n, r) for r in rs]; tc = time.time()
                ok = all(R.rank(u) == r for u, r in zip(us, rs)); td = time.time()
                print(f"     [{mode}] {name} n={n}: t_n has {len(str(tn))} digits; counts {tb - ta:.2f} s; unrank {(tc - tb) / 3:.3f} s; rank {(td - tc) / 3:.3f} s")
                check(f"R5 [{mode}] {name} n={n}: rank o unrank = id", ok)
    RK.CYCLIC = "lex"; RK.reset()

    print(f"\n{checks} checks, {len(fails)} failures, {time.time() - t0:.1f} s")
    return 1 if fails else 0

if __name__ == "__main__":
    threading.stack_size(512 * 1024 * 1024)
    rc = [1]
    th = threading.Thread(target=lambda: rc.__setitem__(0, main()))
    th.start(); th.join()
    sys.exit(rc[0])
