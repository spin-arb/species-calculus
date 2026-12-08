"""Cross-check with the drawn-on record's own search (graph-equation-uniqueness witness.py §B,
read unchanged from its directory): its chain search over orbit types with marks from double
cosets, run at Q = P2, n = 5.  Prints the number of solution chains and whether Gamma is one."""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "graph-equation-uniqueness"))
import witness as W  # noqa: E402

t0 = time.time()
G = W.Grp(W.S_n(5), 5, W.Q_pairs(5), W.act_set)
print(f"group built ({time.time()-t0:.0f}s)", flush=True)
chains, counts, levels = W.solve(G, budget=int(sys.argv[1]) if len(sys.argv) > 1 else 3000)
print("partial families per level:", counts, flush=True)
if chains is None:
    print("budget exhausted")
    sys.exit(2)
gam = [W.gamma_counts(G, levels[k]) for k in range(len(G.Q) + 1)]
print(f"solutions: {len(chains)}; Gamma among them: {any(list(ch) == gam for ch in chains)} ({time.time()-t0:.0f}s)")
