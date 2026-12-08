"""Test a proposed single-level change F_k = Gamma_k + D against (E_{k-1}) and (E_k), with
F = Gamma at every other level, using the orbit-type equations of orbit_types.py.

Since Gamma solves every equation, F solves them iff
  sum_t D(t) R(t) = 0          (the change seen from level k-1), and
  sum_t D(t) (D(t) - P(t)) = 0 (the change seen at level k),
and F_k is an actual set iff Gamma_k + D >= 0 orbit-type-wise.  Standard library only."""
import itertools
import sys
import time

import orbit_types as ot


def cyc(n, s):
    p = list(range(n))
    for part in s.strip("()").split(")("):
        if part:
            pts = [int(c) - 1 for c in part]
            for i, x in enumerate(pts):
                p[x] = pts[(i + 1) % len(pts)]
    return tuple(p)


def subgroup(G, gens):
    return G.closure([G.idx[cyc(G.n, g)] for g in gens])


def make_type(G, L, stabs):
    """canonical type of (L, A) where A has one orbit L/S for each S in stabs"""
    R, x = G.torep[L]
    rloc = G.local[R]
    w = [0] * len(rloc.cls)
    for S in stabs:
        w[rloc.cls_of[G.conjH(x, S)]] += 1
    return (R, rloc.canon(tuple(w)))


def add(acc, d, m):
    for u, v in d.items():
        acc[u] = acc.get(u, 0) + m * v


def test(G, C, k, change):
    """change: list of (type, multiplicity); returns (E_{k-1} residual, E_k residual, positive?)"""
    r1, r2 = {}, {}
    for t, m in change:
        add(r1, C.R(k, t), m)
        add(r2, C.D(t), m)
        add(r2, C.P(t), -m)
    r1 = {u: v for u, v in r1.items() if v}
    r2 = {u: v for u, v in r2.items() if v}
    gam = C.gamma(k)
    tot = {}
    for t, m in change:
        tot[t] = tot.get(t, 0) + m
    pos = all(gam.get(t, 0) + m >= 0 for t, m in tot.items())
    return r1, r2, pos, {t: (gam.get(t, 0), gam.get(t, 0) + m) for t, m in tot.items()}


def P2(n):
    return ot.Group(n, [frozenset(p) for p in itertools.combinations(range(n), 2)],
                    lambda g, x: frozenset(g[i] for i in x))


def triv(G):
    return 1 << G.e


def report(name, G, C, k, change):
    r1, r2, pos, counts = test(G, C, k, change)
    ok = not r1 and not r2 and pos
    print(f"{name}: E_(k-1) residual {len(r1)} types, E_k residual {len(r2)} types, actual set {pos}"
          f" -> {'SOLUTION' if ok else 'not a solution'}; (Gamma, F) counts "
          f"{[(G.order[t[0]], G.fixQ(t[0]), c) for t, c in counts.items()]}", flush=True)
    return ok


def twists(n):
    t0 = time.time()
    G = P2(n)
    C = ot.Calculus(G)
    print(f"n = {n}: group and subgroups built ({time.time()-t0:.0f}s)", flush=True)
    e = triv(G)
    out = {}
    # (a) k = 4: paths P5 on {1..5} -> two copies of <(2345)> regular
    t = subgroup(G, ["(23)(45)"])
    c4 = subgroup(G, ["(2345)"])
    out["a"] = report("k=4 paths -> 2 x <(2345)> regular", G, C, 4,
                      [(make_type(G, t, [e, e]), -1), (make_type(G, c4, [e]), 2)])
    # (b) k = 5: bull -> pentagon (D10) + 2 x <(12345)> regular
    d10 = subgroup(G, ["(12345)", "(25)(34)"])
    c5 = subgroup(G, ["(12345)"])
    refl = subgroup(G, ["(25)(34)"])
    out["b"] = report("k=5 bull -> pentagon + 2 x <(12345)> regular", G, C, 5,
                      [(make_type(G, t, [t, e, e]), -1), (make_type(G, d10, [refl]), 1), (make_type(G, c5, [e]), 2)])
    # (c) k = 6 on K5: house (complement of P5) -> two orbits of <(2345)> with label orbits 4 + 2
    c2 = subgroup(G, ["(24)(35)"])
    out["c"] = report("k=6 house -> 2 x <(2345)> (4 + 2)", G, C, 6,
                      [(make_type(G, t, [t, t, e, e]), -1), (make_type(G, c4, [e, c2]), 2)])
    return out


if __name__ == "__main__":
    for n in map(int, sys.argv[1:]):
        twists(n)
