"""Finite checks for library/realisations/operation-types.md.
Run: python3 witness.py [--quick]     Exit status 0 iff every check passes.
Standard library only.  The frozen rule (Q1-Q5) is in log.md; Q6 is cost.py.

Oracles independent of optypes.py's codes: type-generation's definitional
enumeration, transport, types and brute-force orbits (typegen.py and its
witness's definitions, loaded unchanged); its cycle-index calculus, extended
here by the degree filter of restriction and the cycle-index rule of the
arithmetic product (arithmetic-product (4)); rectangles enumerated from the
definition (optypes.rectangles, not used by the ranking code).
"""
import sys, os, time
from math import factorial, comb
from fractions import Fraction
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import optypes as O
T, P, RK = O.T, O.P, O.RK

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

TGD = os.path.join(HERE, "..", "type-generation")
TGW = os.path.join(TGD, "witness.py")
src = open(TGW).read()
src = src[:src.index("# ------------------------------------------------------------------ run")]
tg = {"__name__": "tgw", "__file__": TGW}
_argv = sys.argv; sys.argv = [TGW]
exec(compile(src, TGW, "exec"), tg)
sys.argv = _argv

# ---------------------------------------------------------------- cycle index, extended
_Z = tg["Z"]
def zbox_mono(lam, mu):
    """p_lam box p_mu = prod_{i,j} p_{lcm}^{gcd} (arithmetic-product (4))."""
    from math import gcd
    if not lam and not mu: return ()
    if not lam or not mu: return None
    out = []
    for a in lam:
        for b in mu:
            g = gcd(a, b); out += [a * b // g] * g
    return tuple(sorted(out, reverse=True))

def Zx(F, N, memo):
    if isinstance(F, O.Restr):
        return {k: v for k, v in Zx(F.F, N, memo).items() if sum(k) in F.A}
    if isinstance(F, O.ArithProd):
        a, b = Zx(F.F, N, memo), Zx(F.G, N, memo)
        r = Counter()
        for l1, v1 in a.items():
            for l2, v2 in b.items():
                if sum(l1) * sum(l2) <= N:
                    m = zbox_mono(l1, l2)
                    if m is not None: r[m] += v1 * v2
        return {k: v for k, v in r.items() if v}
    return _Z(F, N, memo)
tg["Z"] = Zx

def series_types(F, N):
    return [int(c) for c in tg["type_counts"](Zx(F, N, {}), N)]

# ---------------------------------------------------------------- brute force
def orbit_data(F, n):
    U = tuple(range(n))
    Es = F.enum(U)
    ids = tg["orbit_ids"](F, U, Es)
    size = Counter(ids.values())
    return Es, ids, size

def bij(name, Rk, F, n, free_only, tag=""):
    """Rk's unrank is a bijection [0, t_n) onto the S_n-orbits of F[n] (free orbits
    only, if free_only), built structures valid; rank o unrank = id."""
    Es, ids, size = orbit_data(F, n)
    want = {o for o, s in size.items() if (s == factorial(n) or not free_only)}
    tn = Rk.count(n)
    if not check(f"{tag}{name} n={n}: t_n = {'free ' if free_only else ''}brute-force orbits ({tn} vs {len(want)})", tn == len(want)):
        return False
    terms = [Rk.unrank(n, r) for r in range(tn)]
    ok = check(f"{tag}{name} n={n}: unrank injective", len(set(terms)) == tn)
    ok &= check(f"{tag}{name} n={n}: rank o unrank = id", all(Rk.rank(t) == r for r, t in enumerate(terms)))
    Eset, hit = set(Es), set()
    for t in terms:
        s = Rk.build(t)
        if not check(f"{tag}{name} n={n}: built structure valid for {t!r}", s in Eset): return False
        hit.add(ids[s])
    ok &= check(f"{tag}{name} n={n}: every {'free ' if free_only else ''}orbit hit exactly once", hit == want)
    return ok

def roundtrip(Rk, n, cap=20000):
    tn = Rk.count(n)
    if tn > cap: return None
    return all(Rk.rank(Rk.unrank(n, r)) == r for r in range(tn))

# ---------------------------------------------------------------- species
def card(pred, name): return O.Card(pred, name)
EVEN, ODD = card(lambda k: k % 2 == 0, "even"), card(lambda k: k % 2 == 1, "odd")
GE2, POS = card(lambda k: k >= 2, ">=2"), card(lambda k: k >= 1, ">=1")
R13 = card(lambda k: k % 3 == 1, "=1(3)")

def products():
    E, L, C, X, E2 = T.Ek(), T.Ls(), T.Cs(), T.Xs(), T.Ek(2)
    A = T.rooted_trees()
    B = O.ArithProd
    return [
        ("E#E", B(E, E), 6), ("L#L", B(L, L), 6), ("C#E", B(C, T.Ek()), 6), ("E2#E2", B(E2, T.Ek(2)), 6),
        ("A#C", B(A, T.Cs()), 6), ("(E#E)#E", B(B(T.Ek(), T.Ek()), T.Ek()), 6),
        ("C((E#E)+)", T.Comp(C, O.Restr(B(T.Ek(), T.Ek()), POS)), 6), ("(E#C)*", T.Point(B(T.Ek(), T.Cs())), 6),
        ("X#C", B(X, T.Cs()), 6), ("A#(X+X)", B(T.rooted_trees(), T.Sum(T.Xs(), T.Xs())), 6),
        ("L.(C#C)", T.Prod(T.Ls(), B(T.Cs(), T.Cs())), 6), ("S#L", B(T.Ss(), T.Ls()), 6),
    ]

def restrictions():
    E, L, C, X = T.Ek(), T.Ls(), T.Cs(), T.Xs()
    A = T.rooted_trees()
    R = O.Restr
    return [
        ("E_even(C)", T.Comp(R(E, EVEN), C), 6), ("C_odd(A)", T.Comp(R(C, ODD), A), 6),
        ("L_>=2(E2+X)", T.Comp(R(L, GE2), T.Sum(T.Ek(2), T.Xs())), 6),
        ("E_=1(3)(X.E)", T.Comp(R(E, R13), T.Prod(T.Xs(), T.Ek())), 6),
        ("(C(A))_even", R(T.Comp(T.Cs(), T.rooted_trees()), EVEN), 6),
        ("L_>=2(C_odd(X+X))", T.Comp(R(T.Ls(), GE2), T.Comp(R(T.Cs(), ODD), T.Sum(T.Xs(), T.Xs()))), 6),
        ("E_odd(E_even+(C))", T.Comp(R(T.Ek(), ODD), T.Comp(R(T.Ek(), card(lambda k: k % 2 == 0 and k > 0, "even+")), T.Cs())), 6),
        ("(C_odd)'", T.Der(R(T.Cs(), ODD)), 6), ("(S_even)*", T.Point(R(T.Ss(), EVEN)), 6),
        ("S_odd(C_>=2)", T.Comp(R(T.Ss(), ODD), R(T.Cs(), GE2)), 6),
    ]

def zoo():
    return [(nm, F) for nm, F, _ in tg["zoo"]() if "x" not in nm]

LIMIT = {"S(C)": 5, "E(C)'": 5, "S(C)'": 4, "L(C)*": 5, "C'(A)": 5, "C*(A)": 5,
         "A'": 5, "S(E2+X)": 5, "C(C)": 5}

def asym_formula(N):
    """a(x) = x exp sum_k (-1)^{k+1} a(x^k)/k (asymmetry-index (3)), by the
    product form a_{n+1} = [x^n] prod_m (1 + x^m)^{a_m}."""
    a = [0, 1]
    for n in range(1, N):
        # coefficient of x^n in prod_{m<=n} (1+x^m)^{a_m}
        poly = [1] + [0] * n
        for m in range(1, n + 1):
            new = [0] * (n + 1)          # multiply by (1 + x^m)^{a_m} = sum_k C(a_m, k) x^{km}
            for i in range(n + 1):
                if poly[i]:
                    for k in range(0, (n - i) // m + 1):
                        new[i + k * m] += poly[i] * comb(a[m], k)
            poly = new
        a.append(poly[n])
    return a[:N + 1]

# ---------------------------------------------------------------- the checks
def q1q2(t0):
    print("Q1-Q2  asymmetric types of every non-x zoo species")
    for name, _ in zoo():
        F = dict(zoo())[name]
        lim = LIMIT.get(name, 6)
        if QUICK: lim = min(lim, 4)
        Rk = O.AsymRanker(F)
        good = all(bij(name, Rk, F, n, True, "asym ") for n in range(lim + 1))
        tl = 7 if (name in LIMIT or QUICK) else 8
        tl = min(tl, 6) if name in ("S(C)'", "E(C)'", "S(C)", "C*(A)", "C'(A)", "L(C)*", "A'") else tl
        got = [Rk.count(n) for n in range(tl + 1)]
        ref = [sum(1 for t in F.types(n) if t.order == 1) for n in range(tl + 1)]
        good &= check(f"asym {name}: counts = typegen types with |Aut| = 1 to n = {tl}: {got}", got == ref)
        rt = [roundtrip(Rk, n) for n in range(11 if not QUICK else 8)]
        good &= check(f"asym {name}: rank o unrank = id for every r, n <= 10 with t_n <= 20000", all(x is not False for x in rt))
        check(f"Q1-Q2 asym {name}: bijection onto free orbits n <= {lim}; counts to {tl} ({time.time() - t0:.0f} s)", good, quiet=False)
    Rk = O.AsymRanker(T.rooted_trees())
    N = 40
    got = [Rk.count(n) for n in range(N + 1)]
    check(f"Q1 asymmetric rooted trees = x exp sum (-1)^(k+1) a(x^k)/k to n = {N}: {got[:14]}...", got == asym_formula(N), quiet=False)
    print(f"     {time.time() - t0:.1f} s")

def q3(t0):
    print("Q3  arithmetic product: listing with automorphism groups, ranking, asymmetric part")
    for name, F, lim in products():
        if QUICK: lim = min(lim, 4)
        R = O.OpRanker(F)
        good = True
        for n in range(lim + 1):
            good &= bij(name, R, F, n, False)
            # listing: one type per orbit, generators fix the representative and
            # generate a group of the listed order = brute-force stabiliser order
            Es, ids, size = orbit_data(F, n)
            TY = F.types(n)
            reps = [ids.get(t.rep) for t in TY]
            good &= check(f"{name} n={n}: listed representatives valid and one per orbit",
                          None not in reps and len(set(reps)) == len(reps) == len(size))
            for t in TY:
                good &= check(f"{name} n={n}: generators fix the representative",
                              all(F.transport(t.rep, dict(enumerate(g))) == t.rep for g in t.gens))
                G = T.closure(t.gens, n) if n else {()}
                good &= check(f"{name} n={n}: |<gens>| = listed |Aut| = n!/orbit size ({len(G)}, {t.order}, {factorial(n) // size[ids[t.rep]]})",
                              len(G) == t.order == factorial(n) // size[ids[t.rep]])
        Ns = 12 if not QUICK else 8
        got = [R.count(n) for n in range(Ns + 1)]
        good &= check(f"{name}: counts = cycle-index type counts (Z box rule) to {Ns}: {got}", got == series_types(F, Ns))
        rt = [roundtrip(R, n) for n in range(11 if not QUICK else 8)]
        good &= check(f"{name}: rank o unrank = id, n <= 10", all(x is not False for x in rt))
        Ra = O.AsymRanker(F)
        good &= all(bij(name, Ra, F, n, True, "asym ") for n in range(lim + 1))
        check(f"Q3 {name}: bijection, listing and Aut to n = {lim}; series to {Ns}; asymmetric part", good, quiet=False)
    # E2 box E2 = X^4/V4, V4 the normal Klein four-group
    F = O.ArithProd(T.Ek(2), T.Ek(2))
    (t,) = F.types(4)
    G = T.closure(t.gens, 4)
    V4 = {(0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)}
    check("Q3 E2#E2: the one type of order 4 has Aut = the normal Klein four-group", set(G) == V4, quiet=False)
    # X box F = F_+
    for nm, Fm in (("C", T.Cs()), ("A", T.rooted_trees()), ("E", T.Ek())):
        a, b = O.OpRanker(O.ArithProd(T.Xs(), Fm)), RK.Ranker(Fm, T)
        check(f"Q3 X#{nm}: type counts = those of {nm}_+ to 15",
              [a.count(n) for n in range(1, 16)] == [b.count(n) for n in range(1, 16)] and a.count(0) == 0, quiet=False)
    # why the refusal at a non-trivial argument is forced: L2 and E2 have the same type
    # series, but (L2 box L2)(X+X) and (E2 box E2)(X+X) have 16 and 7 types of order 4
    L2 = lambda: O.Restr(T.Ls(), card(lambda k: k == 2, "{2}"))
    def norb(F_):
        U = tuple(range(4)); Es = F_.enum(U)
        return len(set(tg["orbit_ids"](F_, U, Es).values()))
    a = norb(T.Comp(O.ArithProd(L2(), L2()), T.Sum(T.Xs(), T.Xs())))
    b = norb(T.Comp(O.ArithProd(T.Ek(2), T.Ek(2)), T.Sum(T.Xs(), T.Xs())))
    same = [O.OpRanker(L2()).count(n) for n in range(8)] == [RK.Ranker(T.Ek(2), T).count(n) for n in range(8)]
    check(f"Q3 L2, E2 have equal type series, yet (L2#L2)(X+X) and (E2#E2)(X+X) have {a} and {b} types of order 4 (brute force)",
          same and (a, b) == (16, 7), quiet=False)
    # refusals
    for nm, Fm in (("(E#E)(X+X)", T.Comp(O.ArithProd(T.Ek(), T.Ek()), T.Sum(T.Xs(), T.Xs()))),
                   ("(E#C)'", T.Der(O.ArithProd(T.Ek(), T.Cs()))),
                   ("CxC", T.Cart(T.Cs(), T.Cs()))):
        try:
            O.OpRanker(Fm).count(4); ok = False
        except P.NotRealised as e:
            ok = True; why = str(e)
        check(f"Q3 refused with a reason: {nm} ({why if ok else 'not refused'})", ok, quiet=False)
    print(f"     {time.time() - t0:.1f} s")

def q4(t0):
    print("Q4  cardinality restriction by order inflation")
    for name, F, lim in restrictions():
        if QUICK: lim = min(lim, 4)
        R = O.OpRanker(F)
        good = all(bij(name, R, F, n, False) for n in range(lim + 1))
        Ns = 10 if not QUICK else 7
        got = [R.count(n) for n in range(Ns + 1)]
        good &= check(f"{name}: counts = multisected cycle index to {Ns}: {got}", got == series_types(F, Ns))
        rt = [roundtrip(R, n) for n in range(11 if not QUICK else 7)]
        good &= check(f"{name}: rank o unrank = id for every r, n <= 10 with t_n <= 20000", all(x is not False for x in rt))
        Ra = O.AsymRanker(F)
        good &= all(bij(name, Ra, F, n, True, "asym ") for n in range(lim + 1))
        check(f"Q4 {name}: bijection to n = {lim}, series to {Ns}, round trip, asymmetric part", good, quiet=False)
    # the sharper inflation bound M = n (record, Lemma 4.1 remark): same bijections
    O.MUT.clear(); O.MUT.add("restrict-M-equals-n"); O.reset()
    good = True
    for name, F, lim in restrictions():
        R = O.OpRanker(F)
        good &= all(bij(name, R, F, n, False, "M=n ") for n in range(min(lim, 4 if QUICK else 6) + 1))
    O.MUT.clear(); O.reset()
    check("Q4 with inflation M = n instead of n + 1: every restricted species still bijective onto orbits", good, quiet=False)
    print(f"     {time.time() - t0:.1f} s")

# ---------------------------------------------------------------- Q5: mutations
def detects(mut, build, lim, asym=False, aut=False):
    O.MUT.clear(); O.MUT.add(mut); O.reset()
    before = len(fails)
    SILENT[0] = True
    try:
        F = build()
        Rk = (O.AsymRanker if asym else O.OpRanker)(F)
        for n in range(lim + 1):
            bij(mut, Rk, F, n, asym)
            if aut:
                for t in F.types(n):
                    check("aut", len(T.closure(t.gens, n) if n else {()}) == t.order)
        for n in range(11):
            if roundtrip(Rk, n) is False: check("rt", False)
    except Exception as e:      # a crash also detects the wrong rule
        check("crash " + type(e).__name__, False)
    SILENT[0] = False
    caught = len(fails) > before
    del fails[before:]
    O.MUT.clear(); O.reset()
    return caught

def q5(t0):
    print("Q5  deliberately wrong rules")
    E, C = T.Ek, T.Cs
    cases = [
        ("strict-multichoose", lambda: T.rooted_trees(), 6, True, False),
        ("asym-cyc-all-periods", lambda: T.Comp(T.Cs(), T.Sum(T.Xs(), T.Xs())), 6, True, False),
        ("asym-inner-all", lambda: T.Comp(T.Cs(), T.rooted_trees()), 6, True, False),
        ("asym-set-multi", lambda: T.Comp(T.Ek(), T.Cs()), 6, True, False),
        ("rect-radix", lambda: O.ArithProd(T.rooted_trees(), T.Sum(T.Xs(), T.Xs())), 6, False, False),
        ("rect-aut-rows-only", lambda: O.ArithProd(T.Ek(2), T.Ek(2)), 4, False, True),
        ("restrict-ignore-A", lambda: T.Comp(O.Restr(T.Ek(), EVEN), T.Cs()), 6, False, False),
        ("restrict-small-M", lambda: T.Comp(O.Restr(T.Ek(), R13), T.Prod(T.Xs(), T.Ek())), 6, False, False),
        ("infl-off-by-one", lambda: T.Comp(O.Restr(T.Ek(), EVEN), T.Cs()), 6, False, False),
    ]
    for mut, build, lim, asym, aut in cases:
        check(f"Q5 mutation {mut} detected", detects(mut, build, lim, asym, aut), quiet=False)
    print(f"     {time.time() - t0:.1f} s")

def main():
    t0 = time.time()
    q1q2(t0); q3(t0); q4(t0); q5(t0)
    print(f"\n{checks} checks, {len(fails)} failures, {time.time() - t0:.0f} s")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
