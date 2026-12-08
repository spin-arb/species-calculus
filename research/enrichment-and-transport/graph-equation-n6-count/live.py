"""Exact count by live states (graph-equation-n6-count).

live_k = the set of states t_k = (P - D) F_k over all solutions F, enumerated level by level by CP-SAT on the
whole system with a nogood per found state (per-level hash h_k = r . t_k, r random; a state colliding with a
found one would be missed, so two seeds are run and must agree).  Every solution's state path runs through the
live sets, and a chain of live states with non-zero fibre counts at every step is the state path of actual
solutions, so the count is sum over chains of the product of fibre counts, by a transfer over live states.
Transitions from a in live_{k-1} are enumerated once per a by CP-SAT with (P - D) x constrained to live_k.
Requires ortools 9.15.6755.  Usage: python3 live.py NAME n TABLES.pkl SEED OUT.pkl"""
import pickle
import random
import sys
import time
from math import comb, factorial

from ortools.sat.python import cp_model

import dp


def full_model(B):
    q = B["q"]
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
    return M, X


def hash_coef(B, k, rng):
    r = [rng.randrange(1, 10 ** 6) for _ in range(len(B["levels"][k]))]
    return r, [sum(r[w] * m for w, m in row) for row in B["PD"][k]]


def live_states(B, k, seed, log):
    """all states t_k of solutions, as a list of dicts"""
    M, X = full_model(B)
    r, coef = hash_coef(B, k, random.Random(seed * 1000 + k))
    h = sum(c * v for c, v in zip(coef, X[k]) if c)
    found = []
    while True:
        s = cp_model.CpSolver()
        s.parameters.num_workers = 4
        s.parameters.random_seed = seed
        st = s.Solve(M)
        if st == cp_model.INFEASIBLE:
            return found
        assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE), s.StatusName(st)
        xk = {i: s.Value(v) for i, v in enumerate(X[k]) if s.Value(v)}
        t = dp.apply_rows(B["PD"][k], xk)
        assert t not in found
        found.append(t)
        M.Add(h != sum(r[w] * m for w, m in t.items()))
        log(f"    level {k}: {len(found)} live states")


def transitions(B, k1, a, live_next, seed):
    """dict b_index -> #{x at level k1 : R x = a, (P - D) x = live_next[b]}"""
    q = B["q"]
    n = len(B["R"][k1])
    M = cp_model.CpModel()
    x = [M.NewIntVar(0, comb(q, k1) * B["orders"][k1][i] // B["groupsize"], f"x{i}") for i in range(n)]
    rows_r, rows_d = {}, {}
    for i in range(n):
        for u, m in B["R"][k1][i]:
            rows_r.setdefault(u, []).append((i, m))
        for w, m in B["PD"][k1][i]:
            rows_d.setdefault(w, []).append((i, m))
    for u in range(len(B["levels"][k1 - 1])):
        M.Add(sum(m * x[i] for i, m in rows_r.get(u, [])) == a.get(u, 0))
    # (P - D) x is one of live_next: selector b
    sel = M.NewIntVar(0, len(live_next) - 1, "sel")
    for w in range(n):
        vals = [b.get(w, 0) for b in live_next]
        expr = sum(m * x[i] for i, m in rows_d.get(w, []))
        if len(set(vals)) == 1:
            M.Add(expr == vals[0])
        else:
            e = M.NewIntVar(min(vals), max(vals), "")
            M.AddElement(sel, vals, e)
            M.Add(expr == e)
    s = cp_model.CpSolver()
    s.parameters.enumerate_all_solutions = True
    s.parameters.num_workers = 1

    class Cb(cp_model.CpSolverSolutionCallback):
        def __init__(self):
            super().__init__()
            self.c = {}

        def on_solution_callback(self):
            xs = {i: self.Value(v) for i, v in enumerate(x) if self.Value(v)}
            t = dp.apply_rows(B["PD"][k1], xs)
            b = live_next.index(t)
            self.c[b] = self.c.get(b, 0) + 1

    cb = Cb()
    st = s.Solve(M, cb)
    assert st == cp_model.OPTIMAL or (st == cp_model.INFEASIBLE and not cb.c), s.StatusName(st)
    return cb.c


def main():
    name, n, tables, seed, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), sys.argv[5]
    t0 = time.time()
    B = dp.load(name, n, tables if tables != "-" else None)
    B["groupsize"] = factorial(n)
    q = B["q"]
    log = lambda s: print(f"{s} ({time.time()-t0:.0f}s)", flush=True)
    live = [[{}] if False else None] * (q + 1)
    live = []
    for k in range(q + 1):
        live.append(live_states(B, k, seed, log))
        log(f"  live states at level {k}: {len(live[k])}")
    # transfer
    vec = {0: 1}  # level 0
    assert len(live[0]) == 1
    trans = []
    for k1 in range(1, q + 1):
        new = {}
        tk = {}
        for ai, c in vec.items():
            tr = transitions(B, k1, live[k1 - 1][ai], live[k1], seed)
            tk[ai] = tr
            for b, m in tr.items():
                new[b] = new.get(b, 0) + c * m
        trans.append(tk)
        vec = new
        log(f"  level {k1}: {len(vec)} live states reached")
    final = [b for b in vec if not live[q][b]]
    total = sum(vec[b] for b in final)
    log(f"{name} n={n}: {total} solutions; live states per level {[len(l) for l in live]}")
    with open(out, "wb") as fh:
        pickle.dump(dict(live=live, trans=trans, total=total), fh)


if __name__ == "__main__":
    main()
