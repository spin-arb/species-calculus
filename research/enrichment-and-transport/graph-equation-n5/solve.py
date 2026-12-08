"""Exact integer search for solutions of Knuth's equation at fixed n (graph-equation-n5).

Builds the orbit-type equations of orbit_types.py at every level k = 0..q, checks that
Gamma satisfies them, and asks CP-SAT (exact integer arithmetic) for every solution,
or for a solution different from Gamma.  Requires ortools (pinned in log.md).
"""
import itertools
import sys
import time

from ortools.sat.python import cp_model

import orbit_types as ot


def build(G, verbose=False):
    C = ot.Calculus(G)
    q = len(G.Q)
    levels = [C.level(k) for k in range(q + 1)]
    rows = []  # per level k: dict target -> list of (k', idx, coef)
    for k in range(q + 1):
        eq = {}
        if k + 1 <= q:
            for i, t in enumerate(levels[k + 1]):
                for u, m in C.R(k + 1, t).items():
                    eq.setdefault(u, []).append((k + 1, i, m))
        for i, t in enumerate(levels[k]):
            for u, m in C.D(t).items():
                eq.setdefault(u, []).append((k, i, m))
            for u, m in C.P(t).items():
                eq.setdefault(u, []).append((k, i, -m))
        for u in eq:
            assert u in C.tindex[k], (k, u)
        rows.append(eq)
        if verbose:
            print(f"  level {k}: {len(levels[k])} types, {len(eq)} equations", flush=True)
    gam = []
    for k in range(q + 1):
        g = C.gamma(k)
        v = [0] * len(levels[k])
        for t, m in g.items():
            v[C.tindex[k][t]] = m
        gam.append(v)
    return C, levels, rows, gam


def check_vector(rows, vec):
    for k, eq in enumerate(rows):
        for u, terms in eq.items():
            s = sum(m * vec[kk][i] for kk, i, m in terms)
            if s:
                return False
    return True


def model(G, C, levels, rows, gam, differ=False):
    q = len(G.Q)
    M = cp_model.CpModel()
    x = []
    for k in range(q + 1):
        x.append([M.NewIntVar(0, C.bound(t, k), f"c{k}_{i}") for i, t in enumerate(levels[k])])
    # F_0 = 1
    top = C.tindex[0][(G.reps[0], G.local[G.reps[0]].canon(tuple([0] * len(G.local[G.reps[0]].cls))))]
    for i, v in enumerate(x[0]):
        M.Add(v == (1 if i == top else 0))
    for k, eq in enumerate(rows):
        for u, terms in eq.items():
            M.Add(sum(m * x[kk][i] for kk, i, m in terms) == 0)
    if differ:
        bs = []
        for k in range(q + 1):
            for i, v in enumerate(x[k]):
                b = M.NewBoolVar("")
                M.Add(v != gam[k][i]).OnlyEnforceIf(b)
                bs.append(b)
        M.AddBoolOr(bs)
    return M, x


class Collector(cp_model.CpSolverSolutionCallback):
    def __init__(self, x, limit):
        super().__init__()
        self.x, self.sols, self.limit = x, [], limit

    def on_solution_callback(self):
        self.sols.append([[self.Value(v) for v in row] for row in self.x])
        if len(self.sols) >= self.limit:
            self.StopSearch()


def count_solutions(G, limit=10 ** 5, workers=1, verbose=False):
    C, levels, rows, gam = build(G, verbose)
    assert check_vector(rows, gam), "Gamma fails the equations"
    M, x = model(G, C, levels, rows, gam)
    s = cp_model.CpSolver()
    s.parameters.enumerate_all_solutions = True
    s.parameters.num_workers = workers
    cb = Collector(x, limit)
    st = s.Solve(M, cb)
    return s.StatusName(st), cb.sols, gam, C, levels


def differs(G, workers=4, time_limit=None, verbose=False, seed=0):
    C, levels, rows, gam = build(G, verbose)
    ok = check_vector(rows, gam)
    M, x = model(G, C, levels, rows, gam, differ=True)
    s = cp_model.CpSolver()
    s.parameters.num_workers = workers
    s.parameters.random_seed = seed
    if time_limit:
        s.parameters.max_time_in_seconds = time_limit
    s.parameters.log_search_progress = verbose
    st = s.Solve(M)
    sol = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = [[s.Value(v) for v in row] for row in x]
    return ok, s.StatusName(st), sol, gam, C, levels, s.WallTime()


def S(n):
    return range(n)


CASES = {
    "P2": lambda n: ot.Group(n, [frozenset(p) for p in itertools.combinations(range(n), 2)],
                             lambda g, x: frozenset(g[i] for i in x)),
    "arcs": lambda n: ot.Group(n, list(itertools.permutations(range(n), 2)), lambda g, x: tuple(g[i] for i in x)),
    "UxU": lambda n: ot.Group(n, [(a, b) for a in range(n) for b in range(n)], lambda g, x: tuple(g[i] for i in x)),
    "XE": lambda n: ot.Group(n, [(i,) for i in range(n)], lambda g, x: tuple(g[i] for i in x)),
    "E": lambda n: ot.Group(n, ["*"], lambda g, x: x),
    "LL": lambda n: ot.Group(n, [(o[:i], o[i:]) for o in itertools.permutations(range(n)) for i in range(n + 1)],
                             lambda g, x: (tuple(g[i] for i in x[0]), tuple(g[i] for i in x[1]))),
    "2X2": lambda n: ot.Group(n, [(c, o) for c in (0, 1) for o in itertools.permutations(range(n))],
                              lambda g, x: (x[0], tuple(g[i] for i in x[1]))),
}

if __name__ == "__main__":
    name, n = sys.argv[1], int(sys.argv[2])
    t0 = time.time()
    G = CASES[name](n)
    print(f"{name} n={n}: |G|={G.N}, q={len(G.Q)}, {len(G.reps)} subgroup classes ({time.time()-t0:.1f}s)", flush=True)
    if len(sys.argv) > 3 and sys.argv[3] == "count":
        st, sols, gam, C, levels = count_solutions(G, verbose=True)
        print(f"status {st}: {len(sols)} solutions; Gamma among them: {gam in sols} ({time.time()-t0:.1f}s)")
    else:
        ok, st, sol, gam, C, levels, wt = differs(G, workers=int(sys.argv[3]) if len(sys.argv) > 3 else 4, verbose=False)
        print(f"Gamma satisfies equations: {ok}; search for a solution != Gamma: {st} ({wt:.1f}s solver, {time.time()-t0:.1f}s total)")
