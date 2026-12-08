"""Enumerate the visible state paths of Knuth's equation and count each exactly (graph-equation-n6-count).

A solution is a path F_0..F_q; its *state path* is (t_k = (P - D) F_k)_k.  Two solutions with the same state
path differ only at invisible marks, and the number of solutions with a given state path is the product over
levels of the fibre counts #{x >= 0 : R x = t_{k-1}, (P - D) x = t_k} (invisible_cpsat.level_count).

Paths are found by CP-SAT on the whole system (all levels at once) with a nogood per found path.  The nogood
compares per-level hashes h_k = r . t_k with r random: it can only wrongly exclude a path that collides with a
found one at every level.  Run with two independent seeds; equal path sets are the check.
Requires ortools 9.15.6755.  Usage: python3 paths.py NAME n TABLES.pkl SEED [time_limit_s]"""
import random
import sys
import time
from math import comb, factorial

from ortools.sat.python import cp_model

import dp
import invisible_cpsat as ic


def main():
    name, n, tables, seed = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    budget = float(sys.argv[5]) if len(sys.argv) > 5 else 3000
    t0 = time.time()
    B = dp.load(name, n, tables if tables != "-" else None)
    B["groupsize"] = factorial(n)
    q = B["q"]
    rng = random.Random(seed)
    M = cp_model.CpModel()
    X = []
    for k in range(q + 1):
        X.append([M.NewIntVar(0, comb(q, k) * B["orders"][k][i] // B["groupsize"], f"x{k}_{i}")
                  for i in range(len(B["levels"][k]))])
    for i, v in enumerate(X[0]):
        M.Add(v == (1 if i == 0 else 0))
    for k in range(q + 1):
        rows = {}
        if k + 1 <= q:
            for i, row in enumerate(B["R"][k + 1]):
                for u, m in row:
                    rows.setdefault(u, []).append((X[k + 1][i], m))
        for i, row in enumerate(B["PD"][k]):
            for w, m in row:
                rows.setdefault(w, []).append((X[k][i], -m))
        for u, terms in rows.items():
            M.Add(sum(m * v for v, m in terms) == 0)
    # hashes of the states
    H = []
    for k in range(q + 1):
        r = [rng.randrange(1, 10 ** 6) for _ in range(len(B["levels"][k]))]
        coef = []
        for i, row in enumerate(B["PD"][k]):
            c = sum(r[w] * m for w, m in row)
            coef.append(c)
        H.append((r, coef))
    hk = [sum(c * v for c, v in zip(H[k][1], X[k]) if c) for k in range(q + 1)]
    print(f"model built ({time.time()-t0:.0f}s)", flush=True)
    found = []
    total = 0
    while time.time() - t0 < budget:
        s = cp_model.CpSolver()
        s.parameters.num_workers = 4
        s.parameters.random_seed = seed
        s.parameters.max_time_in_seconds = max(10.0, budget - (time.time() - t0))
        st = s.Solve(M)
        if st == cp_model.INFEASIBLE:
            print(f"INFEASIBLE: no further state path; {len(found)} paths, {total} solutions ({time.time()-t0:.0f}s)", flush=True)
            return
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            print(f"stopped: {s.StatusName(st)}; {len(found)} paths, {total} solutions so far (INCOMPLETE)", flush=True)
            return
        xs = [{i: s.Value(v) for i, v in enumerate(row) if s.Value(v)} for row in X]
        assert dp.check_solution(B, xs)
        states = [dp.apply_rows(B["PD"][k], xs[k]) for k in range(q + 1)]
        hv = [sum(H[k][0][w] * m for w, m in states[k].items()) for k in range(q + 1)]
        mult = 1
        per = []
        for k1 in range(1, q + 1):
            c = ic.level_count(B, k1, states[k1 - 1], states[k1])
            per.append(c)
            mult *= c
        assert mult >= 1
        found.append((states, per))
        total += mult
        dev = [k for k in range(q + 1) if states[k] != dp.apply_rows(B["PD"][k], {i: v for i, v in enumerate(B["gam"][k]) if v})]
        print(f"path {len(found)}: levels where the state differs from Gamma's {dev}; fibre counts {per}; "
              f"{mult} solutions; running total {total} ({time.time()-t0:.0f}s)", flush=True)
        ds = [M.NewBoolVar("") for _ in range(q + 1)]
        for k in range(q + 1):
            M.Add(hk[k] != hv[k]).OnlyEnforceIf(ds[k])
        M.AddBoolOr(ds)
    print(f"budget reached: {len(found)} paths, {total} solutions so far (INCOMPLETE)", flush=True)


if __name__ == "__main__":
    main()
