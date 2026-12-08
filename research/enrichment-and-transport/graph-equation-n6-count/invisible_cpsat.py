"""Per-level count of the fibre of Gamma's state with Gamma's next state, by CP-SAT enumeration
(graph-equation-n6-count): an independent check of dp.invisible_only.  Requires ortools 9.15.6755.
Usage: python3 invisible_cpsat.py NAME n [TABLES.pkl]"""
import sys
import time
from math import comb

from ortools.sat.python import cp_model

import dp


def level_count(B, k1, T, target):
    q = B["q"]
    n = len(B["R"][k1])
    M = cp_model.CpModel()
    N = B["groupsize"]
    x = [M.NewIntVar(0, comb(q, k1) * B["orders"][k1][i] // N, f"x{i}") for i in range(n)]
    rows_r, rows_d = {}, {}
    for i in range(n):
        for u, m in B["R"][k1][i]:
            rows_r.setdefault(u, []).append((i, m))
        for w, m in B["PD"][k1][i]:
            rows_d.setdefault(w, []).append((i, m))
    for u in range(len(B["levels"][k1 - 1])):
        M.Add(sum(m * x[i] for i, m in rows_r.get(u, [])) == T.get(u, 0))
    for w in range(n):
        M.Add(sum(m * x[i] for i, m in rows_d.get(w, [])) == target.get(w, 0))
    s = cp_model.CpSolver()
    s.parameters.enumerate_all_solutions = True
    s.parameters.num_workers = 1  # exhaustive enumeration needs a single worker

    class Cb(cp_model.CpSolverSolutionCallback):
        def __init__(self):
            super().__init__()
            self.c = 0

        def on_solution_callback(self):
            self.c += 1

    cb = Cb()
    st = s.Solve(M, cb)
    assert st == cp_model.OPTIMAL or (st == cp_model.INFEASIBLE and cb.c == 0), s.StatusName(st)
    return cb.c


if __name__ == "__main__":
    name, n = sys.argv[1], int(sys.argv[2])
    B = dp.load(name, n, sys.argv[3] if len(sys.argv) > 3 else None)
    from math import factorial
    B["groupsize"] = factorial(n)
    q = B["q"]
    gam = [{i: v for i, v in enumerate(row) if v} for row in B["gam"]]
    gstate = [dp.apply_rows(B["PD"][k], gam[k]) for k in range(q + 1)]
    per = []
    for k1 in range(1, q + 1):
        t0 = time.time()
        c = level_count(B, k1, gstate[k1 - 1], gstate[k1])
        per.append(c)
        print(f"  level {k1}: {c} ({time.time()-t0:.1f}s)", flush=True)
    tot = 1
    for c in per:
        tot *= c
    print(f"{name} n={n}: invisible-only solutions {tot} = product of {per}")
