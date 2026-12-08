"""Q5 cost observations for library/realisations/lyndon-bisection.md (one machine,
not a benchmark).  Run: python3 cost.py > cost-output.txt
Lyndon lines: counts t_0..t_n, then one unrank and one rank of a random r (the
same r as graded-restriction's cost.py), graded.py (lb.ON = False) against the
cone counter.  Strict-set lines: counts of the asymmetric part, dense against sparse."""
import sys, os, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lb as LB
O, T = LB.O, LB.T
EVEN = O.Card(lambda k: k % 2 == 0, "even"); ODD = O.Card(lambda k: k % 2 == 1, "odd")
SPEC = {"C_odd(A)": lambda: T.Comp(O.Restr(T.Cs(), ODD), T.rooted_trees()),
        "E_even(C)": lambda: T.Comp(O.Restr(T.Ek(), EVEN), T.Cs()),
        "E_even(A)": lambda: T.Comp(O.Restr(T.Ek(), EVEN), T.rooted_trees())}

def lyn(label, name, n, on):
    rng = random.Random(20261208 + n)
    LB.ON = on; LB.reset()
    R = O.OpRanker(SPEC[name]())
    t0 = time.time(); tn = R.count(n); tc = time.time() - t0
    r = rng.randrange(tn)
    t1 = time.time(); u = R.unrank(n, r); tu = time.time() - t1
    t1 = time.time(); back = R.rank(u); tr = time.time() - t1
    assert back == r
    print(f"{label:14s} {name:10s} n={n:4d} digits(t_n)={len(str(tn)):3d}  counts {tc:7.2f} s  unrank {tu:8.3f} s  rank {tr:6.3f} s  G calls in cone {LB.STATS['cone']}", flush=True)

def asym(label, name, n, on):
    LB.ON = on; LB.reset()
    R = O.AsymRanker(SPEC[name]())
    t0 = time.time(); tn = R.count(n); tc = time.time() - t0
    extra = ""
    if tn:
        r = random.Random(n).randrange(tn)
        t1 = time.time(); u = R.unrank(n, r); tu = time.time() - t1
        assert R.rank(u) == r
        extra = f"  unrank {tu:7.3f} s"
    print(f"{label:14s} asym {name:10s} n={n:4d} t_n={tn}  counts {tc:7.2f} s{extra}", flush=True)

for n in (40, 80):
    lyn("graded.py", "C_odd(A)", n, False)
for n in (40, 80, 120, 160):
    lyn("cone", "C_odd(A)", n, True)
for name in ("E_even(C)", "E_even(A)"):
    for n in (20, 40):
        asym("dense", name, n, False)
    for n in (20, 40, 80):
        asym("sparse", name, n, True)
