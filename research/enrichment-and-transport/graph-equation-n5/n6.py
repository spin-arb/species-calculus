"""Q = P2 at n = 6 (q = 15): build once, then (1) one solution different from Gamma and the
levels and orbit types where it differs, (2) enumeration of solutions within a time budget.
Requires ortools."""
import sys
import time

from ortools.sat.python import cp_model

import solve

t0 = time.time()
G = solve.CASES["P2"](6)
C, levels, rows, gam = solve.build(G)
print(f"built: {G.N} elements, {len(G.reps)} classes, types per level {[len(l) for l in levels]} ({time.time()-t0:.0f}s)", flush=True)
print("Gamma satisfies the equations:", solve.check_vector(rows, gam), flush=True)

M, x = solve.model(G, C, levels, rows, gam, differ=True)
s = cp_model.CpSolver()
s.parameters.num_workers = 4
st = s.Solve(M)
print("solution != Gamma:", s.StatusName(st), flush=True)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    sol = [[s.Value(v) for v in row] for row in x]
    for k in range(len(sol)):
        for i, (a, b) in enumerate(zip(sol[k], gam[k])):
            if a != b:
                L, v = levels[k][i]
                loc = G.local[L]
                print(f"  k={k} |L|={G.order[L]} f_L={G.fixQ(L)} fibre (orbit size, mult)="
                      f"{[(loc.size[c], m) for c, m in enumerate(v) if m]} Gamma {b} F {a}")

budget = float(sys.argv[1]) if len(sys.argv) > 1 else 1200
M, x = solve.model(G, C, levels, rows, gam)
s = cp_model.CpSolver()
s.parameters.enumerate_all_solutions = True
s.parameters.num_workers = 1
s.parameters.max_time_in_seconds = budget
cb = solve.Collector(x, 10 ** 6)
st = s.Solve(M, cb)
print(f"enumeration: status {s.StatusName(st)}, {len(cb.sols)} solutions found "
      f"({'complete' if st == cp_model.OPTIMAL else 'INCOMPLETE: budget or limit reached'}); {time.time()-t0:.0f}s", flush=True)
