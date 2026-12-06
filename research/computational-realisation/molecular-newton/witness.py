"""Finite checks for library/laws/newton-iteration-virtual-species.md and
library/realisations/molecular-algebra.md.  Run: python3 witness.py
Exit status 0 iff every check passes.  Standard library only.
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from molalg import R, V, X, one, zero, E, Ek, L
from brute import (burnside, rooted_trees, act_rooted, strahler_rooted, prufer_trees,
                   act_tree, adjacency, parenthesizations, act_par, strahler_par,
                   plane_trees, act_plane, strahler_plane)
from math import factorial

N = 8          # molecular computations
NB = 7         # brute-force validation (labelled structures)
NP = 6         # plane trees brute force
fails, checks = [], 0

def check(name, cond):
    global checks
    checks += 1
    print(("ok   " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)

def newton(H, HY, Y0, steps):
    Ys = [Y0]
    for _ in range(steps):
        Y = Ys[-1]
        Ys.append(Y + L(HY(Y)) * (H(Y) - Y))
    return Ys

def solve_picard(H, N):
    Y = zero(N)
    for _ in range(N + 1):
        Y = H(Y)
    return Y

t0 = time.time()
# ---------------------------------------------------------------- §1 engine validation
print("§1 molecular engine against brute-force labelled rooted trees")
A = solve_picard(lambda Y: X(N) * E(Y), N)
check("A = X E(A) is a fixed point in the Burnside ring through degree 8", A == X(N) * E(A))
for n in range(1, NB + 1):
    B = burnside(rooted_trees(n), act_rooted, n)
    check(f"molecular A_{n} = orbit/stabiliser decomposition of labelled rooted trees on [{n}]",
          B == A.deg(n))
labelled = [sum(v * factorial(n) // R.order(k) for k, v in A.deg(n).d.items()) for n in range(1, N + 1)]
check("labelled counts of molecular A_n equal n^(n-1), n <= 8", labelled == [n ** (n - 1) for n in range(1, N + 1)])
asym = [A.deg(n).d.get(R.classify(n, []), 0) for n in range(1, N + 1)]
print("   asymmetric rooted tree types n=1..8:", asym, "(secondary sanity: OEIS A004111 lists 1,1,1,2,3,6,12,25)")
types = [sum(A.deg(n).d.values()) for n in range(1, N + 1)]
print("   rooted tree types n=1..8:", types)

# ---------------------------------------------------------------- §2 Newton iterates for A are Strahler classes
print("§2 Newton iteration for A = X E(A) from Y_0 = 0")
YA = newton(lambda Y: X(N) * E(Y), lambda Y: X(N) * E(Y), zero(N), 3)
ords = [(A - Y).order() for Y in YA]
print("   ord(A - Y_k), k = 0..3:", ords, " cycle-index ord:", [(A - Y).z_order() for Y in YA])
check("contact ord(A - Y_k) = 2^(k+1) - 1 for k = 0,1,2 and > 8 for k = 3",
      ords[:3] == [1, 3, 7] and ords[3] is None)
check("every Newton iterate Y_0..Y_3 is a genuine species through degree 8", all(Y.is_genuine() for Y in YA))
for k in range(0, 4):
    for n in range(1, NB + 1):
        S = {s for s in rooted_trees(n) if strahler_rooted(s, n) <= k}
        B = burnside(S, act_rooted, n) if S else zero(N)
        check(f"Y_{k} degree {n} = species of rooted trees of Strahler number <= {k}", B == YA[k].deg(n))
# first discrepancy is the complete binary tree
cbt2 = (A - YA[2]).deg(7)
check("A - Y_2 in degree 7 is one molecular species, of stabiliser order 8 (complete binary tree of height 2)",
      len(cbt2.d) == 1 and list(cbt2.d.values()) == [1] and R.order(next(iter(cbt2.d))) == 8)
for k in range(0, 3):
    first = (A - YA[k]).deg(2 ** (k + 1) - 1)
    wk = 2 ** (2 ** k - 1)
    check(f"A - Y_{k} at its first degree {2**(k+1)-1} is X^n/W_{k}, |W_{k}| = 2^(2^{k}-1) = {wk}",
          len(first.d) == 1 and list(first.d.values()) == [1] and R.order(next(iter(first.d))) == wk)
# Picard (fixed-point) iteration: contact only increases by one
YP = [zero(N)]
for _ in range(4):
    YP.append(X(N) * E(YP[-1]))
check("Picard iterates H^k(0) have contact k+1 (k = 0..4)", [(A - Y).order() for Y in YP] == [1, 2, 3, 4, 5])

# ---------------------------------------------------------------- §3 other implicit equations
print("§3 Newton for P = X + E_2(P) and A_L = X L(A_L)")
P = solve_picard(lambda Y: X(N) + Ek(Y, 2), N)
YPk = newton(lambda Y: X(N) + Ek(Y, 2), lambda Y: Y, zero(N), 4)
po = [(P - Y).order() for Y in YPk]
print("   ord(P - Y_k), k = 0..4:", po)
check("P contact ord(P - Y_k) = 2^k for k = 0..3, > 8 for k = 4", po == [1, 2, 4, 8, None])
check("P Newton iterates genuine", all(Y.is_genuine() for Y in YPk))
for n in range(1, NB + 1):
    allp = parenthesizations(range(n))
    check(f"molecular P_{n} = brute-force commutative parenthesizations on [{n}]",
          burnside(allp, act_par, n) == P.deg(n))
    for k in range(0, 4):
        S = {t for t in allp if strahler_par(t) <= k}
        B = burnside(S, act_par, n) if S else zero(N)
        check(f"P Newton Y_{k} degree {n} = parenthesizations of Strahler <= {k}", B == YPk[k].deg(n))
AL = solve_picard(lambda Y: X(N) * L(Y), N)
YL = newton(lambda Y: X(N) * L(Y), lambda Y: X(N) * L(Y) * L(Y), zero(N), 3)
lo = [(AL - Y).order() for Y in YL]
print("   ord(A_L - Y_k), k = 0..3:", lo)
check("A_L contact 2^(k+1) - 1", lo == [1, 3, 7, None])
check("A_L Newton iterates genuine", all(Y.is_genuine() for Y in YL))
for n in range(1, NP + 1):
    allt = plane_trees(range(n))
    check(f"molecular A_L,{n} = brute-force plane trees on [{n}]", burnside(allt, act_plane, n) == AL.deg(n))
    for k in range(0, 4):
        S = {t for t in allt if strahler_plane(t) <= k}
        B = burnside(S, act_plane, n) if S else zero(N)
        check(f"A_L Newton Y_{k} degree {n} = plane trees of Strahler <= {k}", B == YL[k].deg(n))

# ---------------------------------------------------------------- §4 starting points, virtual iterates
print("§4 Newton from other starting points (virtual iterates, contact still doubles)")
E2 = V({R.classify(2, [(1, 0)]): 1}, N)
X2 = X(N) * X(N)
for label, Y0 in [("X", X(N)), ("X + X^2", X(N) + X2), ("X + E_2", X(N) + E2),
                  ("X - X^2", X(N) - X2), ("2X", X(N).scale(2))]:
    Ys = newton(lambda Y: X(N) * E(Y), lambda Y: X(N) * E(Y), Y0, 3)
    os_ = [(A - Y).order() for Y in Ys]
    zs = [(A - Y).z_order() for Y in Ys]
    gen = [Y.is_genuine() for Y in Ys]
    print(f"   Y_0 = {label}: ord {os_}, cycle-index ord {zs}, genuine {gen}")
    ok = all(b is None or (a is not None and b >= 2 * a + 1) for a, b in zip(os_, os_[1:]))
    check(f"Y_0 = {label}: ord(A - Y_(k+1)) >= 2 ord(A - Y_k) + 1 wherever computed", ok)
    check(f"Y_0 = {label}: Burnside and cycle-index contact agree", os_ == zs)
    if label == "X + E_2":
        check("Y_0 = X + E_2: Y_1 is not genuine (a negative molecular coefficient)", not Ys[1].is_genuine())
    if label == "X - X^2":
        check("Y_0 = X - X^2: Y_1 is not genuine", not Ys[1].is_genuine())

# ---------------------------------------------------------------- §5 dissymmetry at species level
print("§5 dissymmetry A + E_2(A) = a + A^2 in the Burnside ring")
E2A = Ek(A, 2)
a_virtual = A + E2A - A * A
for n in range(1, NB + 1):
    a_n = burnside(set(prufer_trees(n)), act_tree, n)
    check(f"degree {n}: (A + E_2(A))_n = a_n + (A^2)_n with a_n from labelled trees", (A + E2A).deg(n) == a_n + (A * A).deg(n))
check("a = A + E_2(A) - A^2 is genuine through degree 8", a_virtual.is_genuine())
free_types = [sum(a_virtual.deg(n).d.values()) for n in range(1, N + 1)]
free_asym = [a_virtual.deg(n).d.get(R.classify(n, []), 0) for n in range(1, N + 1)]
print("   free tree types n=1..8:", free_types, " asymmetric:", free_asym,
      "(secondary sanity: OEIS A000055 1,1,1,2,3,6,11,23; A000220 1,0,0,0,0,0,1,1)")
check("labelled counts of a_n equal n^(n-2), n <= 8",
      [sum(v * factorial(n) // R.order(k) for k, v in a_virtual.deg(n).d.items()) for n in range(1, N + 1)]
      == [1] + [n ** (n - 2) for n in range(2, N + 1)])

def centre(t, n):
    adj = adjacency(t, n)
    alive = set(range(n))
    deg = {v: len(adj[v]) for v in alive}
    while len(alive) > 2:
        leaves = [v for v in alive if deg[v] <= 1]
        for v in leaves:
            alive.discard(v)
            for w in adj[v]:
                if w in alive:
                    deg[w] -= 1
    if len(alive) == 1:
        return ("v", next(iter(alive)))
    return ("e", frozenset(alive))

def toward(t, n, c, v):
    """Neighbour of vertex v on the path from v to the centre c (v not the centre vertex)."""
    adj = adjacency(t, n)
    targets = {c[1]} if c[0] == "v" else set(c[1])
    if v in targets and c[0] == "e":
        return None
    prev, frontier, seen = {v: None}, [v], {v}
    while frontier:
        nxt = []
        for x in frontier:
            for y in adj[x]:
                if y not in seen:
                    seen.add(y); prev[y] = x; nxt.append(y)
        frontier = nxt
    target = min(targets, key=lambda z: len(path_to(prev, z)))
    p = path_to(prev, target)
    return p[1]

def path_to(prev, z):
    out = [z]
    while prev[out[-1]] is not None:
        out.append(prev[out[-1]])
    return out[::-1]

def phi(s, n):
    """Centre bijection: (tree, vertex or edge) -> tree or (tree, arc)."""
    t, (kind, x) = s
    c = centre(t, n)
    if (kind, x) == c:
        return ("tree", t)
    if kind == "v":
        if c[0] == "e" and x in c[1]:
            (y,) = tuple(c[1] - {x})
            return ("arc", t, (x, y))           # endpoint of the central edge: arc leaving it
        y = toward(t, n, c, x)
        return ("arc", t, (y, x))               # arc pointing away from the centre, into x
    u, v = tuple(x)                             # non-central edge: arc pointing toward the centre
    cu, cv = toward_dist(t, n, c, u), toward_dist(t, n, c, v)
    far, near = (u, v) if cu > cv else (v, u)
    return ("arc", t, (far, near))

def toward_dist(t, n, c, v):
    adj = adjacency(t, n)
    targets = {c[1]} if c[0] == "v" else set(c[1])
    dist, frontier = {v: 0}, [v]
    while frontier:
        nxt = []
        for x in frontier:
            for y in adj[x]:
                if y not in dist:
                    dist[y] = dist[x] + 1; nxt.append(y)
        frontier = nxt
    return min(dist[z] for z in targets)

def act_left(p, s):
    t, (kind, x) = s
    return (act_tree(p, t), (kind, p[x] if kind == "v" else frozenset(p[i] for i in x)))

def act_right(p, r):
    if r[0] == "tree":
        return ("tree", act_tree(p, r[1]))
    return ("arc", act_tree(p, r[1]), (p[r[2][0]], p[r[2][1]]))

for n in range(1, NB + 1):
    trees = list(prufer_trees(n))
    left = [(t, ("v", v)) for t in trees for v in range(n)] + [(t, ("e", e)) for t in trees for e in t]
    right = {("tree", t) for t in trees} | {("arc", t, (u, v)) for t in trees for e in t for (u, v) in [tuple(e), tuple(e)[::-1]]}
    img = [phi(s, n) for s in left]
    check(f"n = {n}: centre map is a bijection vertex-or-edge-pointed trees -> trees + arc-pointed trees ({len(left)} structures)",
          len(set(img)) == len(left) and set(img) == right)
    gens = [tuple([1, 0] + list(range(2, n))), tuple(list(range(1, n)) + [0])] if n >= 2 else []
    nat = all(phi(act_left(g, s), n) == act_right(g, phi(s, n)) for g in gens for s in left)
    check(f"n = {n}: centre map commutes with transport (generators of S_{n})", nat)

# ---------------------------------------------------------------- §6 the Newton operator on down-closed classes
print("§6 Newton step from a down-closed class C = trees whose non-C subtrees form a root path")
from brute import children

def shape(ch, v):
    return "(" + "".join(sorted(shape(ch, c) for c in ch[v])) + ")"

def newton_class(pred):
    """pred on shapes -> pred' on shapes: non-pred subtrees form a path from the root."""
    def p2(sh):
        tree = parse(sh)
        def bad(t):          # vertices (as subtrees) not in pred
            return not pred(enc(t))
        def ok(t):
            nb = [c for c in t if bad(c)]
            return len(nb) <= 1 and all(ok(c) for c in nb)
        return (not bad(tree)) or ok(tree)
    return p2

def parse(sh):
    st = [[]]
    for ch_ in sh:
        if ch_ == "(":
            st.append([])
        else:
            t = st.pop(); st[-1].append(t)
    return st[0][0]

def enc(t):
    return "(" + "".join(sorted(enc(c) for c in t)) + ")"

for label, Y0, pred in [("X", X(N), lambda sh: sh == "()"),
                        ("X + X^2", X(N) + X(N) * X(N), lambda sh: sh in ("()", "(())"))]:
    Ys = newton(lambda Y: X(N) * E(Y), lambda Y: X(N) * E(Y), Y0, 2)
    preds = [pred, newton_class(pred)]
    preds.append(newton_class(preds[1]))
    for k in range(3):
        for n in range(1, NB + 1):
            S = set()
            for s in rooted_trees(n):
                r, ch = children(s, n)
                if preds[k](shape(ch, r)):
                    S.add(s)
            B = burnside(S, act_rooted, n) if S else zero(N)
            check(f"Y_0 = {label}: Y_{k} degree {n} = {k}-fold Newton class (non-class subtrees form a root path)",
                  B == Ys[k].deg(n))

print(f"\n{checks} checks, {len(fails)} failures; {len(R.classes)} subgroup classes met, "
      f"{R.conj_tests} conjugacy searches, {time.time() - t0:.0f}s")
sys.exit(1 if fails else 0)
