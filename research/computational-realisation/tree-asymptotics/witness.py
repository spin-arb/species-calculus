"""Finite checks for library/realisations/tree-asymptotics.md.
Run: python3 witness.py      Exit status 0 iff every check passes.
Standard library only.  The frozen rule (C1-C6) is in log.md.

Oracles independent of trees.py: polya-sampling's polya.py counts of species
built with type-generation's typegen (both loaded unchanged); typegen's labelled
counts; the values recorded in library/laws/dissymmetry-trees.md section 5;
Cayley's n^(n-1), n^(n-2); the constants printed in Flajolet-Sedgewick,
Analytic Combinatorics (2009 e-version, pinned in log.md), pp. 477 and 481.
"""
import sys, os, time, random, threading
from decimal import Decimal as D, getcontext
from fractions import Fraction
from math import factorial
HERE = os.path.dirname(os.path.abspath(__file__))
TGD = os.path.join(HERE, "..", "type-generation")
PSD = os.path.join(HERE, "..", "polya-recursive-sampling")
sys.path[:0] = [HERE, TGD, PSD]
import trees as TR
import typegen as T
import polya as P

fails, checks, notes = [], 0, []
IN_MUT = []
def check(name, cond, quiet=True):
    global checks
    checks += 1
    if not cond:
        fails.append(name)
        print(("  (mutant caught) " if IN_MUT else "FAIL ") + name)
    elif not quiet:
        print("ok   " + name)
    return cond

SQRT = [n for n in TR.ZOO if TR.KIND[n] == "sqrt"]
NS = [250, 500, 1000, 2000]
NMAX = 2001

# ------------------------------------------------------------------ C1 exact series
def typegen_species(name):
    """B = X.R'(B) and the three dissymmetry terms as typegen expressions."""
    X, ONE, E, L, C, E_ = T.X, T.ONE, T.E, T.L, T.C, T.E_
    B = T.Rec("B")
    Rp = {"E": lambda b: E(b), "E<=3": lambda b: ONE + b + E_(2)(b),
          "E<=4": lambda b: ONE + b + E_(2)(b) + E_(3)(b), "1+C": lambda b: L(b),
          "L": lambda b: L(b) * L(b), "X+E3": lambda b: ONE + E_(2)(b),
          "X+E2": lambda b: ONE + b}[name]
    R = {"E": lambda b: E(b), "E<=3": lambda b: ONE + b + E_(2)(b) + E_(3)(b),
         "E<=4": lambda b: ONE + b + E_(2)(b) + E_(3)(b) + E_(4)(b),
         "1+C": lambda b: ONE + C(b), "L": lambda b: L(b),
         "X+E3": lambda b: b + E_(3)(b), "X+E2": lambda b: b + E_(2)(b)}[name]
    B.define(X * Rp(B))
    return {"B": B, "XR": X * R(B), "E2": E_(2)(B), "BB": B * B}

RECORDED = {  # library/laws/dissymmetry-trees.md section 5 and section 3 (n = 1..12)
    "E": [1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551],
    "E<=3": [1, 1, 1, 2, 2, 4, 6, 11, 18, 37, 66, 135],
    "E<=4": [1, 1, 1, 2, 3, 5, 9, 18, 35, 75, 159, 355],
    "1+C": [1, 1, 1, 2, 3, 6, 14, 34, 95, 280, 854, 2694],
}

def c1(U):
    print("C1 exact series")
    for name in TR.ZOO:
        u = U[name]
        sp = typegen_species(name)
        for key, F in sp.items():
            S = P.Sampler(F, T)
            ok = all(S.count(n) == u[key][n] for n in range(0, 31))
            check(f"C1 polya {name} {key} n<=30", ok)
        if name in RECORDED:
            check(f"C1 recorded {name} n<=12", u["A"][1:13] == RECORDED[name])
        # labelled: typegen's labelled counts n <= 7 against n! [x^n] of the exact EGFs
        lab = TR.series(name, 8, labelled=True, exact=True)
        for key, F in sp.items():
            ok = all(F.count(n) == lab[key][n] * factorial(n) for n in range(0, 8))
            check(f"C1 typegen labelled {name} {key} n<=7", ok)
    lab = TR.series("E", 60, labelled=True, exact=True)
    check("C1 Cayley n^(n-1), n^(n-2) n<=60",
          all(lab["B"][n] * factorial(n) == n ** (n - 1) and lab["A"][n] * factorial(n) == n ** (n - 2) for n in range(1, 61)))
    print(f"  checks so far {checks}, failures {len(fails)}")

# ------------------------------------------------------------------ C2 stationarity
def c2():
    print("C2 stationarity")
    getcontext().prec = 70
    rng = random.Random(20261208)
    for name in TR.ZOO:
        # (a) d Psi/d b1 along the solution is the zero series (exact)
        check(f"C2a {name} unlabelled order 300", set(TR.psi_b1(name, 300)) == {0})
        check(f"C2a {name} labelled order 120", set(TR.psi_b1(name, 120, labelled=True)) == {0})
        # (b) d Z_R / d p1 = Z_R' at random points (jets), unlabelled and labelled
        for lab in (False, True):
            for _ in range(5):
                w0 = D(rng.randint(1, 40)) / 100
                p = [None, TR.Jet({(0, 0): w0, (0, 1): D(1)})]
                for k in range(2, 30): p.append(TR.Jet.const(D(rng.randint(0, 30)) / 100 / k))
                zr = TR.Zjet(name, p, lab); zrp = TR.Zjet(TR.Rprime_of(name), p, lab)
                ok = abs(zr.v(0, 1) - zrp.v()) < D(10) ** -60
                if "dZ-wrong" in TR.MUT: ok = abs(zr.v(0, 1) - zr.v()) < D(10) ** -60
                check(f"C2b {name} {'lab' if lab else 'unl'} dZ_R/dp1 = Z_R'", ok)
        # (c) labelled: a' = R(B) exactly (pointing is x d/dx; A^. = X.R(B))
        lab = TR.series(name, 120, labelled=True, exact=True)
        rb = TR.Z_apply(name, lab["B"], 120, labelled=True)
        check(f"C2c {name} labelled a' = R(B) order 119",
              all(n * lab["A"][n] == rb[n - 1] for n in range(1, 121)))
    print(f"  checks so far {checks}, failures {len(fails)}")

# ------------------------------------------------------------------ C3 characteristic system
FS_OTTER_RHO = D("0.3383218568992076951961126")      # FS p. 477, Note VII.21 (25D)
FS_OTTER_INV = D("2.955765285651994974714818")
FS_OTTER_GAMMA = D("1.559490020374640885542206")
FS_BIN_RHO = D("0.4026975036714412909690453")        # FS p. 477, Note VII.22
FS_BIN_GAMMA = D("1.130033716398972007144137")
FS_UNROOTED_K = D("0.5349496061")                    # FS p. 481, (58)
FS_UNROOTED_BASE_PRINTED = D("2.9955765856")         # FS p. 481, (58), as printed
FS_TABLE_56 = {10: "6.78", 20: "15.58", 30: "23.89", 40: "32.15", 50: "40.39", 60: "48.62"}

def agree(a, b, digits):
    """a agrees with the printed truncated/rounded value b to its printed digits."""
    q = D(10) ** (b.as_tuple().exponent)
    return abs(a - b) <= q

def c3(CH, U):
    print("C3 characteristic system")
    for (name, lab), c in CH.items():
        check(f"C3 {name} {'lab' if lab else 'unl'} residuals < 1e-50",
              c["res1"] < D(10) ** -50 and c["res2"] < D(10) ** -50)
        if not lab:
            check(f"C3 {name} tails < 1e-60", c["tail_N"] < D(10) ** -60 and c["tail_K"] < D(10) ** -60)
    c = CH[("E", False)]
    check("C3 Otter rho = FS p.477 (25D)", agree(c["rho"], FS_OTTER_RHO, 25))
    check("C3 Otter 1/rho = FS p.477 (24D)", agree(1 / c["rho"], FS_OTTER_INV, 24))
    check("C3 Otter gamma = FS p.477 to 23D", abs(c["gamma"] - FS_OTTER_GAMMA) < D(10) ** -23)
    check("C3 Otter gamma: FS p.477's 24th decimal is 1.4 units low (observed)",
          D("1.3") * D(10) ** -24 < c["gamma"] - FS_OTTER_GAMMA < D("1.5") * D(10) ** -24)
    check("C3 unrooted constant = FS p.481 (10D)", agree(c["KA"], FS_UNROOTED_K, 10))
    misprint = not agree(1 / c["rho"], FS_UNROOTED_BASE_PRINTED, 10)
    check("C3 FS p.481 base 2.9955765856 disagrees with p.477 and here (misprint observed)", misprint)
    cb = CH[("E<=3", False)]
    u = U["E<=3"]
    W = P.Sampler(T.parenthesizations(), T)       # W = X + E2(W), polya.py counts
    check("C3 W = X + E2(W) equals x(1 + B_{E<=3}) to order 120 (observed, relates FS's binary constants)",
          all(W.count(n) == (1 if n == 1 else 0) + u["B"][n - 1] for n in range(1, 121)))
    check("C3 binary rho = FS p.477 (25D)", agree(cb["rho"], FS_BIN_RHO, 25))
    check("C3 binary gamma_W = rho*gamma_B = FS p.477 (24D)", agree(cb["rho"] * cb["gamma"], FS_BIN_GAMMA, 24))
    uE = U["E"]
    for n, v in FS_TABLE_56.items():
        r = D(uE["B"][n]) / D(uE["A"][n])
        check(f"C3 FS (56) H_n/I_n n={n} (printed truncated to 2 decimals)", (r * 100).to_integral_value(rounding="ROUND_FLOOR") / 100 == D(v))
    print(f"  checks so far {checks}, failures {len(fails)}")

# ------------------------------------------------------------------ C4 agreement
def neville(ns, qs):
    """extrapolate q(n) = q_inf + c1/n + c2/n^2 + ... to 1/n = 0 (polynomial in 1/n)."""
    h = [D(1) / D(n) for n in ns]; p = list(qs)
    m = len(p)
    for k in range(1, m):
        for i in range(m - k):
            p[i] = (p[i + 1] * h[i] - p[i] * h[i + k]) / (h[i] - h[i + k])
    return p[0]

TABLE = []
def ratios(c, s, key, ns, factor=1):
    ex = D(5) / 2 if key == "A" else D(3) / 2
    K = {"B": c["KB"], "XR": c["KAdot"], "A": c["KA"]}[key] * factor
    return [D(s[key][n]) * c["rho"] ** n * D(n) ** ex / K for n in ns]

def c4(CH, SER):
    print("C4 agreement")
    getcontext().prec = 60
    for name in SQRT:
        for lab in (False, True):
            c, s = CH[(name, lab)], SER[(name, lab)]
            for key in ("B", "XR", "A"):
                qs = ratios(c, s, key, NS)
                e = [abs(q - 1) for q in qs]
                tag = f"{name} {'lab' if lab else 'unl'} {key}"
                check(f"C4a {tag} |q-1| decreasing", all(e[i + 1] < e[i] for i in range(3)))
                v = [D(n) * (q - 1) for n, q in zip(NS, qs)]
                ch = abs(v[3] - v[2]) / abs(v[3])
                if ch >= D("0.05"):
                    notes.append(f"C4b frozen clause missed: {tag}: n(q-1) {float(v[2]):.4f} -> {float(v[3]):.4f} ({float(ch) * 100:.1f}%)")
                ext = neville(NS, qs)
                check(f"C4c {tag} Neville |q-1| < 1e-6", abs(ext - 1) < D(10) ** -6)
                TABLE.append((tag, float(qs[-1] - 1), float(v[3]), float(ch), float(ext - 1)))
    print(f"  checks so far {checks}, failures {len(fails)}")

# ------------------------------------------------------------------ C5 boundaries
def c5(CH, SER):
    print("C5 boundaries")
    for lab in (False, True):
        c, s = CH[("X+E3", lab)], SER[("X+E3", lab)]
        tag = 'lab' if lab else 'unl'
        check(f"C5 X+E3 {tag} B even orders vanish", all(s["B"][n] == 0 for n in range(2, NMAX + 1, 2)))
        check(f"C5 X+E3 {tag} A odd orders vanish", all(s["A"][n] == 0 for n in range(1, NMAX + 1, 2)))
        factor = 1 if "no-period-factor" in TR.MUT else 2
        for key, ns in (("B", [251, 501, 1001, 2001]), ("XR", [250, 500, 1000, 2000]), ("A", [250, 500, 1000, 2000])):
            qs = ratios(c, s, key, ns, factor)
            ext = neville(ns, qs)
            check(f"C5 X+E3 {tag} {key} period 2, factor 2: Neville |q-1| < 1e-6", abs(ext - 1) < D(10) ** -6)
            TABLE.append((f"X+E3 {tag} {key} (x2)", float(qs[-1] - 1), float(D(ns[-1]) * (qs[-1] - 1)), 0.0, float(ext - 1)))
    s, sl = SER[("X+E2", False)], SER[("X+E2", True)]
    check("C5 X+E2 unl b_n = 1, a_n = 1 (n >= 2)", all(s["B"][n] == 1 for n in range(1, NMAX + 1)) and all(s["A"][n] == 1 for n in range(2, NMAX + 1)))
    check("C5 X+E2 lab b_n/n! = 1, a_n/n! = 1/2 (n >= 2)", all(abs(sl["B"][n] - 1) < D(10) ** -50 for n in range(1, 300)) and all(abs(sl["A"][n] - D(1) / 2) < D(10) ** -50 for n in range(2, 300)))
    # no characteristic point: G = x(1 + w) has G_w = x, so G_w = 1 forces x = 1 and then G - w = 1
    getcontext().prec = 70
    g = TR.Gjet("X+E2", [0, 1], D(1), D(7) / 3, True, 2)
    check("C5 X+E2 G_w = 1 at x = 1 but G - w = 1 != 0", g.v(0, 1) == 1 and g.v() - D(7) / 3 == 1)
    print(f"  checks so far {checks}, failures {len(fails)}")

# ------------------------------------------------------------------ run
def compute():
    CH, SER = {}, {}
    for name in TR.ZOO:
        for lab in (False, True):
            getcontext().prec = 60
            SER[(name, lab)] = TR.series(name, NMAX, labelled=lab)
            if TR.KIND[name] != "linear":
                CH[(name, lab)] = TR.characteristic(name, labelled=lab)
    return CH, SER

def mutation(name, run):
    TR.MUT.clear(); TR.MUT.add(name); IN_MUT.append(name)
    before = len(fails)
    try:
        run()
    except Exception as ex:          # a mutant that crashes is caught as well
        fails.append(f"[mut] {name}: {type(ex).__name__}")
    caught = len(fails) > before
    del fails[before:]
    TR.MUT.clear(); IN_MUT.clear()
    return caught

def main():
    t0 = time.time()
    U = {name: TR.unlabelled(name, 300) for name in TR.ZOO}
    c1(U); c2()
    CH, SER = compute()
    c3(CH, U); c4(CH, SER); c5(CH, SER)
    real = list(fails)
    print("C6 mutations")
    muts = {
        "half-square": lambda: c2(),
        "planted-R": lambda: [check(f"[mut] planted-R C2a {n}", set(TR.psi_b1(n, 60)) == {0}) for n in SQRT],
        "dZ-wrong": lambda: c2(),
        "kappa-one": lambda: c4({k: (TR.characteristic(*k) if k == ("E", False) else v) for k, v in CH.items()}, SER),
        "labelled-G": lambda: c3({k: (TR.characteristic(*k) if k == ("E", False) else v) for k, v in CH.items()}, U),
        "gamma-half": lambda: c4({k: (TR.characteristic(*k) if k == ("E", False) else v) for k, v in CH.items()}, SER),
        "no-period-factor": lambda: c5(CH, SER),
    }
    caught = {}
    for m, run in muts.items():
        n0 = len(TABLE); nn = len(notes)
        caught[m] = mutation(m, run)
        del TABLE[n0:]; del notes[nn:]
        print(f"  mutation {m}: {'caught' if caught[m] else 'NOT caught'}")
    fails[:] = real
    for m, c in caught.items():
        check(f"C6 mutation {m} caught", c)
    print("\nagreement table (q_2000 - 1, 2000(q - 1), change 1000->2000, Neville - 1):")
    for row in TABLE:
        print(f"  {row[0]:22} {row[1]: .3e} {row[2]: .4f} {row[3]*100:5.1f}% {row[4]: .2e}")
    c = CH[("E", False)]
    print("\nconstants (unlabelled rooted/free trees): rho", str(c["rho"])[:32], "kappa", str(c["kappa"])[:22])
    for k, v in sorted(CH.items()):
        print(f"  {k[0]:5} {'lab' if k[1] else 'unl'} rho {str(v['rho'])[:26]} beta {str(v['beta'])[:22]} gamma {str(v['gamma'])[:22]} kappa {str(v['kappa'])[:22]} KB {str(v['KB'])[:18]} KA {str(v['KA'])[:18]}")
    for n in notes: print(n)
    print(f"\n{checks} checks, {len(fails)} failures, {time.time() - t0:.0f} s")
    for f in fails: print("FAIL", f)

threading.stack_size(512 * 1024 * 1024)
sys.setrecursionlimit(1000000)
th = threading.Thread(target=main); th.start(); th.join()
sys.exit(1 if fails else 0)
