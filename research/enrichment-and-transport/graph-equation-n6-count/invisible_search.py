"""Per-level invisible-only fibre counts by the standard-library search dp.fibre_count_to (graph-equation-n6-count),
an independent check of invisible_cpsat.py.  Usage: python3 invisible_search.py TABLES.pkl LEVEL [LEVEL ...]"""
import pickle
import sys
import time

import dp

B = pickle.load(open(sys.argv[1], "rb"))
gam = [{i: v for i, v in enumerate(row) if v} for row in B["gam"]]
gstate = [dp.apply_rows(B["PD"][k], gam[k]) for k in range(B["q"] + 1)]
for k1 in map(int, sys.argv[2:]):
    t0 = time.time()
    c = dp.fibre_count_to(B, k1, gstate[k1 - 1], gstate[k1])
    print(f"  level {k1}: {c} ({time.time()-t0:.1f}s)", flush=True)
