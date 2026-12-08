"""Exact count of solutions of Knuth's equation by a transfer along the levels (graph-equation-n6-count).

Standard library only.  Uses the orbit-type calculus of graph-equation-n5/orbit_types.py, imported unchanged.
(E_k) reads R F_{k+1} = (P - D) F_k in orbit-type counts; F_0 = the one-point set; F_{q+1} = 0, so (E_q) reads
(P - D) F_q = 0.  A solution is a path F_0, ..., F_q; we aggregate the states t_k = (P - D) F_k with multiplicities.

Fibre {x >= 0 integral : R x = t}: types at level k+1 are processed in decreasing order of |L|.  A *pointed*
type (L, B + point) is the only one whose restriction reaches (L, B) with full group L (coefficient fix_L(B) + 1),
so its count is forced once larger groups are set; a *fixed-point-free* type is branched on, bounded above by
the room its restrictions leave (every contribution is non-negative).
"""
import itertools
import os
import pickle
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "graph-equation-n5"))
import orbit_types as ot  # noqa: E402

sys.setrecursionlimit(100000)

CASES = {  # as graph-equation-n5/solve.py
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


def build(G):
    """per level: types; R (level k+1 -> k) as index lists; PD = (P - D) as index lists within level k; Gamma"""
    C = ot.Calculus(G)
    q = len(G.Q)
    levels = [C.level(k) for k in range(q + 1)]
    R = [None] * (q + 1)  # R[k+1][i] = [(u, m)] targets at level k
    PD = []
    for k in range(q + 1):
        idx = C.tindex[k]
        rows = []
        for t in levels[k]:
            d = {}
            for u, m in C.P(t).items():
                d[idx[u]] = d.get(idx[u], 0) + m
            for u, m in C.D(t).items():
                d[idx[u]] = d.get(idx[u], 0) - m
            rows.append(tuple((u, m) for u, m in sorted(d.items()) if m))
        PD.append(rows)
        if k >= 1:
            pidx = C.tindex[k - 1]
            R[k] = [tuple(sorted((pidx[u], m) for u, m in C.R(k, t).items())) for t in levels[k]]
    gam = []
    for k in range(q + 1):
        g = C.gamma(k)
        v = [0] * len(levels[k])
        for t, m in g.items():
            v[C.tindex[k][t]] = m
        gam.append(v)
    info = []  # per level: (pointed?, self-target, coefficient)
    for k in range(q + 1):
        row = []
        for i, (L, vec) in enumerate(levels[k]):
            loc = G.local[L]
            f = vec[loc.trivial]
            if k >= 1 and f:
                u = C.tindex[k - 1][C.restrict(L, vec, L, minus_fixed=True)]
                assert dict(R[k][i])[u] == f
                row.append((True, u, f))
            else:
                row.append((False, None, None))
        info.append(row)
    orders = [[G.order[L] for L, _ in levels[k]] for k in range(q + 1)]
    return dict(q=q, levels=levels, R=R, PD=PD, gam=gam, info=info, orders=orders, nreps=len(G.reps))


def processing_order(B, k1):
    """decreasing |L|; within one order, pointed types (forced) before fixed-point-free ones (branched)"""
    info, orders = B["info"][k1], B["orders"][k1]
    return sorted(range(len(info)), key=lambda i: (-orders[i], 0 if info[i][0] else 1, i))


def last_contributors(B, k1, order):
    """for each position p of the processing order, the targets w of (P - D) whose last contributor is at p"""
    PD = B["PD"][k1]
    last = {}
    for p, i in enumerate(order):
        for w, _m in PD[i]:
            last[w] = p
    out = [[] for _ in PD]
    for w, p in last.items():
        out[p].append(w)
    return out


def fibre(B, k1, T, out, lookahead=True):
    """every x >= 0 at level k1 with R x = T (T: dict u -> value at level k1 - 1); calls out(x) with x a dict.
    With lookahead, x whose state (P - D) x has a negative entry are skipped: R has non-negative
    coefficients, so such a state has an empty fibre at the next level (and is not 0, so not final)."""
    R, info, PD = B["R"][k1], B["info"][k1], B["PD"][k1]
    cache = B.setdefault("_order", {})
    if k1 not in cache:
        order = processing_order(B, k1)
        cache[k1] = (order, last_contributors(B, k1, order))
    order, last = cache[k1]
    n = len(R)
    acc = {}
    pd = {}
    x = {}

    def add(i, v):
        x[i] = x.get(i, 0) + v
        if not x[i]:
            del x[i]
        for w, m in R[i]:
            acc[w] = acc.get(w, 0) + m * v
        if lookahead:
            for w, m in PD[i]:
                pd[w] = pd.get(w, 0) + m * v

    def closed_ok(p):
        return not lookahead or all(pd.get(w, 0) >= 0 for w in last[p])

    def rec(p):
        changes = []
        ok = True
        while p < n and info[order[p]][0]:
            i = order[p]
            _, u, f = info[i]
            r = T.get(u, 0) - acc.get(u, 0)
            if r < 0 or r % f:
                ok = False
                break
            v = r // f
            if v:
                add(i, v)
                changes.append((i, v))
                if any(w != u and acc[w] > T.get(w, 0) for w, _m in R[i]):
                    ok = False
                    break
            if not closed_ok(p):
                ok = False
                break
            p += 1
        if ok:
            if p == n:
                out(dict(x))
            else:
                i = order[p]
                ub = min((T.get(w, 0) - acc.get(w, 0)) // m for w, m in R[i])
                for v in range(ub + 1):
                    if v:
                        add(i, 1)
                    if closed_ok(p):
                        rec(p + 1)
                if ub > 0:
                    add(i, -ub)
        for j, v in reversed(changes):
            add(j, -v)

    rec(0)


def apply_rows(rows, x):
    t = {}
    for i, v in x.items():
        for u, m in rows[i]:
            t[u] = t.get(u, 0) + m * v
    return {u: s for u, s in t.items() if s}


def count(B, verbose=False, keep=False):
    """number of solutions; with keep, also every solution as a list of per-level dicts (small cases only)"""
    q = B["q"]
    top = 0  # level 0 has the types (L, empty set); the full group is first in the sorted order
    assert B["orders"][0][0] == max(B["orders"][0])
    x0 = {top: 1}
    states = {frozenset(apply_rows(B["PD"][0], x0).items()): (1, [[x0]] if keep else None)}
    stats = []
    for k1 in range(1, q + 1):
        t0 = time.time()
        new = {}
        nfib = 0
        for key, (mult, paths) in states.items():
            T = dict(key)
            sols = []
            fibre(B, k1, T, sols.append)
            nfib += len(sols)
            for xs in sols:
                nk = frozenset(apply_rows(B["PD"][k1], xs).items())
                m0, p0 = new.get(nk, (0, [] if keep else None))
                if keep:
                    p0 = p0 + [p + [xs] for p in paths]
                new[nk] = (m0 + mult, p0)
        states = new
        stats.append((k1, len(states), nfib, time.time() - t0))
        if verbose:
            print(f"  level {k1}: {len(states)} states, {nfib} fibre points, {time.time()-t0:.1f}s", flush=True)
    final = states.get(frozenset(), (0, []))
    return final[0], final[1], stats


def load(name, n, cache=None):
    if cache and os.path.exists(cache):
        with open(cache, "rb") as fh:
            return pickle.load(fh)
    B = build(CASES[name](n))
    if cache:
        with open(cache, "wb") as fh:
            pickle.dump(B, fh)
    return B


def check_solution(B, xs):
    """direct check of (E_k) for k = 0..q on a solution given as per-level dicts"""
    q = B["q"]
    for k in range(q + 1):
        lhs = apply_rows(B["R"][k + 1], xs[k + 1]) if k + 1 <= q else {}
        rhs = apply_rows(B["PD"][k], xs[k])
        if lhs != rhs:
            return False
    return xs[0] == {0: 1}


if __name__ == "__main__":
    name, n = sys.argv[1], int(sys.argv[2])
    t0 = time.time()
    B = load(name, n, sys.argv[3] if len(sys.argv) > 3 else None)
    print(f"{name} n={n}: q={B['q']}, {B['nreps']} subgroup classes, types per level "
          f"{[len(l) for l in B['levels']]} (built {time.time()-t0:.1f}s)", flush=True)
    keep = sum(len(l) for l in B["levels"]) < 3000
    c, sols, stats = count(B, verbose=True, keep=keep)
    print(f"{name} n={n}: {c} solutions ({time.time()-t0:.1f}s)")
    if keep:
        gam = [{i: v for i, v in enumerate(row) if v} for row in B["gam"]]
        assert len(sols) == c and all(check_solution(B, s) for s in sols)
        assert len({tuple(tuple(sorted(d.items())) for d in s) for s in sols}) == c
        print(f"  every solution re-checked against (E_0)..(E_q); distinct; Gamma among them: {gam in sols}")
