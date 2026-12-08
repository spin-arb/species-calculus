"""Cost observations (Q8): one machine, one run per line; sparse code, and the dense
code (SPARSE = False, i.e. rank.py and polya.py unchanged) where it finishes quickly."""
import sys, os, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mstypes as MS, zoo as Z
cases = [("A=X+Y.E(A)", (10, 20, 40), 10), ("E(t.C(X))", (10, 20, 40), 10),
         ("E(X).C(Y+Z)", (6, 10, 14), 6), ("S(X+tY)", (6, 10, 14), 6)]
rng = random.Random(1)
byname = {z[0]: z for z in Z.ZOO}
for name, ns, dense_max in cases:
    _, b, S, W, _ = byname[name]
    K = S + W
    for n in ns:
        v = [n // K] * K
        v[0] += n - sum(v)
        v = tuple(v)
        for sparse in (True, False):
            if not sparse and n > dense_max: continue
            MS.SPARSE = sparse
            R = MS.MSRanker(b, S, W)
            t = time.time(); c = R.count(v); tc = time.time() - t
            r0 = rng.randrange(c)
            t = time.time(); m = R.unrank(v, r0); tu = time.time() - t
            t = time.time(); r = R.rank(m); tr = time.time() - t
            assert r == r0
            print("%-12s K=%d v=%-13r %-6s order %6d  types %-22d counts %7.2fs  unrank %6.3fs  rank %6.3fs"
                  % (name, K, v, "sparse" if sparse else "dense", MS.enc(v, R.M_for(v)), c, tc, tu, tr), flush=True)
MS.SPARSE = True
