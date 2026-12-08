"""Q6 cost observations for library/realisations/operation-types.md (one machine,
not a benchmark).  Run: python3 cost.py > cost-output.txt"""
import sys, os, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import optypes as O
T = O.T
rng = random.Random(20261208)

def run(label, R, ns, reps=1):
    for n in ns:
        O.reset()
        t0 = time.time(); tn = R().count(n) if False else None
        Rk = R()
        t0 = time.time(); tn = Rk.count(n); tc = time.time() - t0
        if tn == 0:
            print(f"{label:28s} n={n:5d}  t_n = 0"); continue
        tu = tr = 0.0
        for _ in range(reps):
            r = rng.randrange(tn)
            t1 = time.time(); t = Rk.unrank(n, r); tu += time.time() - t1
            t1 = time.time(); back = Rk.rank(t); tr += time.time() - t1
            assert back == r
        print(f"{label:28s} n={n:5d}  digits(t_n)={len(str(tn)):4d}  counts {tc:7.2f} s  unrank {tu / reps:7.3f} s  rank {tr / reps:7.3f} s", flush=True)

EVEN = O.Card(lambda k: k % 2 == 0, "even")
ODD = O.Card(lambda k: k % 2 == 1, "odd")
run("asym A", lambda: O.AsymRanker(T.rooted_trees()), (100, 300, 1000))
run("asym S(A)", lambda: O.AsymRanker(T.Comp(T.Ss(), T.rooted_trees())), (100, 300))
run("asym C(X+X)", lambda: O.AsymRanker(T.Comp(T.Cs(), T.Sum(T.Xs(), T.Xs()))), (100, 200))
run("A#C", lambda: O.OpRanker(O.ArithProd(T.rooted_trees(), T.Cs())), (720, 1000))
run("asym A#A", lambda: O.AsymRanker(O.ArithProd(T.rooted_trees(), T.rooted_trees())), (720,))
run("E_even(C)", lambda: O.OpRanker(T.Comp(O.Restr(T.Ek(), EVEN), T.Cs())), (20, 40))
run("C_odd(A)", lambda: O.OpRanker(T.Comp(O.Restr(T.Cs(), ODD), T.rooted_trees())), (20, 40))
run("(C(A))_even [top level]", lambda: O.OpRanker(O.Restr(T.Comp(T.Cs(), T.rooted_trees()), EVEN)), (100,))
