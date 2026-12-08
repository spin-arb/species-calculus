"""Enumerate the invisible-only fibre at each level (CP-SAT, as invisible_cpsat.py) and describe each point by its
difference from Gamma in orbit types (graph-equation-n6-count).  Usage: python3 classify_invisible.py NAME n TABLES.pkl"""
import itertools
import sys
from collections import Counter
from math import comb, factorial

from ortools.sat.python import cp_model

import dp


def describe_group(n, mask):
    el = list(itertools.permutations(range(n)))
    mem = [el[i] for i in range(len(el)) if mask >> i & 1]
    edges = list(itertools.combinations(range(n), 2))
    f = sum(1 for e in edges if all(frozenset(g[i] for i in e) == frozenset(e) for g in mem))
    def ctype(g):
        seen, c = set(), []
        for i in range(n):
            if i in seen:
                continue
            j, l = i, 0
            while j not in seen:
                seen.add(j)
                j = g[j]
                l += 1
            c.append(l)
        return tuple(sorted(c, reverse=True))
    types = Counter(ctype(g) for g in mem)
    gen = max(mem, key=lambda g: (ctype(g) != tuple([1] * n), len(set(ctype(g)))))
    return len(mem), f, dict(types)


def fibre_points(B, k1, T, target):
    q = B["q"]
    n = len(B["R"][k1])
    M = cp_model.CpModel()
    x = [M.NewIntVar(0, comb(q, k1) * B["orders"][k1][i] // B["groupsize"], "") for i in range(n)]
    rr, rd = {}, {}
    for i in range(n):
        for u, m in B["R"][k1][i]:
            rr.setdefault(u, []).append((i, m))
        for w, m in B["PD"][k1][i]:
            rd.setdefault(w, []).append((i, m))
    for u in range(len(B["levels"][k1 - 1])):
        M.Add(sum(m * x[i] for i, m in rr.get(u, [])) == T.get(u, 0))
    for w in range(n):
        M.Add(sum(m * x[i] for i, m in rd.get(w, [])) == target.get(w, 0))
    s = cp_model.CpSolver()
    s.parameters.enumerate_all_solutions = True
    s.parameters.num_workers = 1
    pts = []

    class Cb(cp_model.CpSolverSolutionCallback):
        def on_solution_callback(self):
            pts.append({i: self.Value(v) for i, v in enumerate(x) if self.Value(v)})

    st = s.Solve(M, Cb())
    assert st == cp_model.OPTIMAL
    return pts


if __name__ == "__main__":
    name, n = sys.argv[1], int(sys.argv[2])
    B = dp.load(name, n, sys.argv[3])
    B["groupsize"] = factorial(n)
    q = B["q"]
    gam = [{i: v for i, v in enumerate(row) if v} for row in B["gam"]]
    gs = [dp.apply_rows(B["PD"][k], gam[k]) for k in range(q + 1)]
    desc = {}
    for k1 in range(1, q + 1):
        pts = fibre_points(B, k1, gs[k1 - 1], gs[k1])
        if len(pts) == 1:
            continue
        print(f"level {k1}: {len(pts)} points")
        for j, x in enumerate(pts):
            d = {i: x.get(i, 0) - gam[k1].get(i, 0) for i in set(x) | set(gam[k1])}
            d = {i: v for i, v in d.items() if v}
            parts = []
            for i, v in sorted(d.items(), key=lambda t: -B["orders"][k1][t[0]]):
                L, vec = B["levels"][k1][i]
                key = L
                if key not in desc:
                    desc[key] = describe_group(n, L)
                order, f, ct = desc[key]
                parts.append(f"{v:+d}·[|L|={order}, f={f}, classes {ct}, fibre {[c for c in vec if c]}]")
            print(f"  point {j}: " + ("Gamma" if not d else "; ".join(parts)))
