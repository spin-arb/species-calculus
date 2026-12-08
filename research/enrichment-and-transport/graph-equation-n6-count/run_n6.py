"""Driver for the n = 6 count: dp.count's transfer, run in parallel over states, with per-level checkpoints.
Usage: python3 run_n6.py TABLES.pkl STATEDIR [workers].  Standard library only."""
import multiprocessing as mp
import os
import pickle
import sys
import time

import dp

B = None


def work(key):
    t0 = time.time()
    out = dp.fibre_states(B, K1, dict(key))
    return key, out, time.time() - t0


def main():
    global B, K1
    tables, sdir = sys.argv[1], sys.argv[2]
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else os.cpu_count()
    with open(tables, "rb") as fh:
        B = pickle.load(fh)
    q = B["q"]
    os.makedirs(sdir, exist_ok=True)
    done = sorted(int(f[6:-4]) for f in os.listdir(sdir) if f.startswith("level_") and f.endswith(".pkl"))
    if done:
        k0 = done[-1]
        with open(os.path.join(sdir, f"level_{k0}.pkl"), "rb") as fh:
            states = pickle.load(fh)
    else:
        k0 = 0
        states = {frozenset(dp.apply_rows(B["PD"][0], {0: 1}).items()): 1}
    print(f"resume after level {k0}: {len(states)} states", flush=True)
    for k1 in range(k0 + 1, q + 1):
        K1 = k1
        dp.fibre_states(B, k1, {})  # warm the processing-order caches before forking
        t0 = time.time()
        new = {}
        npts = 0
        slow = 0.0
        with mp.get_context("fork").Pool(workers) as pool:
            for j, (key, out, dt) in enumerate(pool.imap_unordered(work, list(states), chunksize=1)):
                mult = states[key]
                for nk, c in out.items():
                    new[nk] = new.get(nk, 0) + c * mult
                    npts += c
                slow = max(slow, dt)
                if (j + 1) % max(1, len(states) // 20) == 0:
                    print(f"    level {k1}: {j+1}/{len(states)} states done, {time.time()-t0:.0f}s, slowest {slow:.1f}s", flush=True)
        states = new
        with open(os.path.join(sdir, f"level_{k1}.pkl"), "wb") as fh:
            pickle.dump(states, fh)
        print(f"  level {k1}: {len(states)} states, {npts} fibre points, {time.time()-t0:.1f}s", flush=True)
    print(f"solutions: {states.get(frozenset(), 0)}", flush=True)


K1 = None
if __name__ == "__main__":
    main()
