"""Q6 cost observations for library/realisations/bivariate-seq-cyc.md (one machine,
not a benchmark).  Run: python3 cost.py > cost-output.txt
Counts t_0..t_n (and one unrank of C_odd o A at n = 120, at lyndon-row-inversion's
random rank), lri.py (biv.ON = False) against this module.  lri lines are run only
where they finish in about a minute."""
import sys, os, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import biv as B
O, T = B.O, B.T
ODD, EVEN = O.Card(lambda k: k % 2 == 1, "odd"), O.Card(lambda k: k % 2 == 0, "even")
SPEC = {"C_odd(A)": lambda: T.Comp(O.Restr(T.Cs(), ODD), T.rooted_trees()),
        "E_even(C)": lambda: T.Comp(O.Restr(T.Ek(), EVEN), T.Cs()),
        "(L(C))_odd(A)": lambda: T.Comp(O.Restr(T.Comp(T.Ls(), T.Cs()), ODD), T.rooted_trees()),
        "S_odd(C_>=2)": lambda: T.Comp(O.Restr(T.Ss(), ODD), O.Restr(T.Cs(), O.Card(lambda k: k >= 2, ">=2")))}

def line(label, name, n, on, unrank=False):
    B.ON = on; B.reset()
    R = O.OpRanker(SPEC[name]())
    t0 = time.time(); tn = R.count(n); tc = time.time() - t0
    extra = ""
    if unrank:
        r = random.Random(20261208 + n).randrange(tn)
        t1 = time.time(); u = R.unrank(n, r); tu = time.time() - t1
        assert R.rank(u) == r
        extra = f"  unrank {tu:7.2f} s"
    print(f"{label:5s} {name:14s} n={n:4d} digits(t_n)={len(str(tn)):3d}  counts {tc:7.2f} s{extra}  "
          f"tables {B.STATS['tables']} products {B.STATS['products']}", flush=True)

for n in (80, 160, 240): line("lri", "C_odd(A)", n, False)
for n in (80, 160, 240, 320, 400): line("biv", "C_odd(A)", n, True)
line("lri", "C_odd(A)", 120, False, True); line("biv", "C_odd(A)", 120, True, True)
for n in (40, 120): line("lri", "E_even(C)", n, False)
for n in (40, 120, 240, 320): line("biv", "E_even(C)", n, True)
for n in (40, 60): line("lri", "(L(C))_odd(A)", n, False)
for n in (40, 60, 120): line("biv", "(L(C))_odd(A)", n, True)
for n in (40, 60): line("lri", "S_odd(C_>=2)", n, False)
for n in (40, 60, 120): line("biv", "S_odd(C_>=2)", n, True)
