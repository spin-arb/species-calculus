"""Q5 cost observations for library/realisations/lyndon-row-inversion.md (one machine,
not a benchmark).  Run: python3 cost.py > cost-output.txt
C_odd o A: counts t_0..t_n, then one unrank and one rank of a random r (the same r as
graded-restriction's and lyndon-bisection's cost.py), lb.py (lri.ON = False) against
this module.  lb.py lines are run only where they finish in a few minutes."""
import sys, os, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lri as X
O, T = X.O, X.T
ODD = O.Card(lambda k: k % 2 == 1, "odd")
def build(): return T.Comp(O.Restr(T.Cs(), ODD), T.rooted_trees())

def line(label, n, on):
    X.ON = on; X.reset()
    R = O.OpRanker(build())
    t0 = time.time(); tn = R.count(n); tc = time.time() - t0
    r = random.Random(20261208 + n).randrange(tn)
    t1 = time.time(); u = R.unrank(n, r); tu = time.time() - t1
    t1 = time.time(); back = R.rank(u); tr = time.time() - t1
    assert back == r
    print(f"{label:9s} C_odd(A) n={n:4d} digits(t_n)={len(str(tn)):3d}  counts {tc:7.2f} s  unrank {tu:8.3f} s  rank {tr:6.3f} s  "
          f"G calls {X.STATS['rows']}  row products {X.STATS['products']}  groups {X.STATS['groups']}", flush=True)

for n in (80, 120, 160):
    line("lb.py", n, False)
for n in (40, 80, 120, 160, 200, 240):
    line("rows", n, True)
