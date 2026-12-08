"""Q6 cost observations for library/realisations/graded-restriction.md (one machine,
not a benchmark).  Run: python3 cost.py > cost-output.txt
Each line: counts (t_0..t_n, as OpRanker.count does), one unrank and one rank of a
random r, for the inflation code (ON = False), the graded code, and the graded
code with one step switched off (ablation)."""
import sys, os, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import graded as G
O, T = G.O, G.T
EVEN = O.Card(lambda k: k % 2 == 0, "even"); ODD = O.Card(lambda k: k % 2 == 1, "odd")
SPEC = {"E_even(C)": lambda: T.Comp(O.Restr(T.Ek(), EVEN), T.Cs()),
        "C_odd(A)": lambda: T.Comp(O.Restr(T.Cs(), ODD), T.rooted_trees()),
        "E_odd(E_even+(C))": lambda: T.Comp(O.Restr(T.Ek(), ODD), T.Comp(O.Restr(T.Ek(), O.Card(lambda k: k % 2 == 0 and k > 0, "even+")), T.Cs()))}

def run(label, name, n, on=True, off=()):
    rng = random.Random(20261208 + n)
    G.ON = on; G.OFF.clear(); G.OFF.update(off); G.reset()
    R = O.OpRanker(SPEC[name]())
    t0 = time.time(); tn = R.count(n); tc = time.time() - t0
    r = rng.randrange(tn)
    t1 = time.time(); u = R.unrank(n, r); tu = time.time() - t1
    t1 = time.time(); back = R.rank(u); tr = time.time() - t1
    assert back == r
    print(f"{label:22s} {name:18s} n={n:4d} digits(t_n)={len(str(tn)):3d}  counts {tc:7.2f} s  unrank {tu:7.3f} s  rank {tr:6.3f} s", flush=True)

for name in ("E_even(C)", "C_odd(A)"):
    for n in (20, 40):
        run("inflation (M = n+1)", name, n, on=False)
    for n in (20, 40, 80, 120):
        run("graded", name, n)
    for off in ("dyadic", "loops", "short", "lyndon"):
        run("graded without " + off, name, 40, off=(off,))
for n in (12, 16, 20):
    run("inflation (M = n+1)", "E_odd(E_even+(C))", n, on=False)
for n in (12, 16, 20, 30):
    run("graded", "E_odd(E_even+(C))", n)
G.OFF.clear()
