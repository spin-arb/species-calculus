"""W6 (observation, one machine, not a benchmark): preprocessing and sampling times.
Run: python3 scale.py"""
import sys, os, time, random, threading
from math import factorial
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "type-generation"), os.path.join(HERE, "..", "fixed-structure-ranking")]
import typegen as T, polya as P, fixrank as R

def size(t):
    return 1 if t == ("x",) else sum(size(x) for x in t if isinstance(x, tuple))

def run():
    rng = random.Random(20261208)
    A = T.rooted_trees
    cases = [("A", lambda: A(), [100, 1000]), ("P", T.parenthesizations, [1000]),
             ("A_L", T.plane_trees, [1000]), ("S(A)", lambda: T.Comp(T.Ss(), A()), [300]),
             ("C(A)", lambda: T.Comp(T.Cs(), A()), [300]), ("A'", lambda: T.Der(A()), [300]),
             ("S(C)", lambda: T.Comp(T.Ss(), T.Cs()), [200])]
    for name, mk, ns in cases:
        for n in ns:
            S = P.Sampler(mk(), T)
            t0 = time.time(); tn = S.count(n); t1 = time.time()
            pick = P.rng_pick(rng)
            ok = True
            for _ in range(10):
                t = S.sample(n, pick)
                ok &= size(t) == n
            t2 = time.time()
            print(f"{name:5} n={n:5}: t_n has {len(str(tn))} digits; counts {t1 - t0:6.2f} s; 10 samples {t2 - t1:6.2f} s; sizes ok {ok}")
            if n == 100 and name == "A":
                F = S.F; s = S.build(S.sample(n, pick))
                print(f"      built a labelled rooted tree on [100]: support is [100]: {sorted(F.support(s)) == list(range(100))}")
    for n in (20, 25):
        F = A(); t0 = time.time(); w = R.type_weights(F, n); t1 = time.time()
        print(f"fixed-structures A n={n}: partition-sum preprocessing {t1 - t0:6.2f} s ({len(w)} partitions with fix > 0)")
    S = P.Sampler(A(), T); t0 = time.time(); S.count(25); print(f"polya A n=25: counts {time.time() - t0:6.3f} s")

threading.stack_size(1024 * 1024 * 1024)
th = threading.Thread(target=run); th.start(); th.join()
