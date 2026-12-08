"""Classify the solutions at Q = P2, n = 5 by where their marks differ from Gamma's.

Mark of an orbit (L, A) at a graph subgroup K_{L',A'}:
  (1/|L|) * #{g in G : g^-1 L' g <= L and g.Res A = A'} * |Aut_{L'}(A')|.
A difference at (L', A') with f_{L'} = 0 and A' fixed-point-free is invisible to the
equation (Proposition 8); every other difference is visible.  Requires ortools."""
from math import factorial

import orbit_types as ot
import solve

G = solve.CASES["P2"](5)
st, sols, gam, C, levels = solve.count_solutions(G)
q = len(G.Q)


def aut(L, vec):
    loc = G.local[L]
    r = 1
    for c, m in enumerate(vec):
        if m:
            S = loc.cls[c]
            NS = sum(1 for l in loc.Lel if G.conjH(l, S) == S)
            r *= factorial(m) * (NS // G.order[S]) ** m
    return r


cache = {}


def mark(k, i, j):
    if (k, i, j) not in cache:
        L, A = levels[k][i]
        Lp, Ap = levels[k][j]
        cnt = 0
        if G.order[Lp] <= G.order[L]:
            for g in range(G.N):
                M = G.conjH(G.inv[g], Lp)
                if M & L == M and C.restrict(L, A, M) == (Lp, Ap):
                    cnt += 1
        v, r = divmod(cnt * aut(Lp, Ap), G.order[L])
        assert r == 0
        cache[(k, i, j)] = v
    return cache[(k, i, j)]


def marks(k, vec):
    T = len(levels[k])
    return [sum(vec[i] * mark(k, i, j) for i in range(T) if vec[i]) for j in range(T)]


gm = [marks(k, gam[k]) for k in range(q + 1)]
print(f"{st}: {len(sols)} solutions, Gamma among them: {gam in sols}")
pure, visible_sets = 0, {}
for s in sols:
    if s == gam:
        continue
    vis, inv = [], []
    for k in range(q + 1):
        if s[k] == gam[k]:
            continue
        m = marks(k, s[k])
        for j, (a, b) in enumerate(zip(m, gm[k])):
            if a != b:
                L, A = levels[k][j]
                fixA = A[G.local[L].trivial]
                row = (k, G.order[L], G.fixQ(L), fixA, a - b)
                (inv if (G.fixQ(L) == 0 and fixA == 0) else vis).append(row)
    pure += not vis
    print("visible (k, |L|, f_L, fix A, mark diff):", vis, "| invisible at levels", sorted({r[0] for r in inv}))
print(f"differ from Gamma only at invisible marks: {pure}; with a visible difference: {len(sols) - 1 - pure}")
