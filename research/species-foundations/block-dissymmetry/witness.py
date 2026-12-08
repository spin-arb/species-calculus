#!/usr/bin/env python3
"""Witness for species-foundations--block-dissymmetry (see log.md, frozen rule).

Q1  block-vertex tree centre map  C^. + B(C^.) -> C + B^.(C^.): bijective and natural
    (generators of S_n) on every labelled connected graph, n <= NMAX.
Q2  root decomposition C^. = X.E(B'(C^.)): decomposition/reconstruction round trip.
Q3  labelled series with edge weight t, and cycle-index identities, for five block classes,
    every series computed from explicit graphs (Burnside fixed points; no pointing or
    derivative law used for the brute-force side).
Q4  inversion: kernels of the two equations, and Z_B recovered from Z_C, Z_C^. .
Q5  type series to n = 12 for trees and cacti from Z_B alone.
Mutations M1..M5 must each be detected.

Own code; standard library only. Run: python3 -I witness.py
"""
import itertools
import sys
from fractions import Fraction
from math import factorial
from collections import defaultdict, Counter

NMAX = 6
CHECKS = 0
FAILS = 0


def check(cond, msg):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        if FAILS <= 20:
            print("FAIL:", msg)
    return cond


# ---------------------------------------------------------------- graphs
def edge_list(n):
    return [(i, j) for i in range(n) for j in range(i + 1, n)]


def adjacency(n, edges):
    adj = [set() for _ in range(n)]
    for i, j in edges:
        adj[i].add(j)
        adj[j].add(i)
    return adj


def is_connected(n, adj, verts=None):
    verts = set(range(n)) if verts is None else set(verts)
    if not verts:
        return False
    start = next(iter(verts))
    seen = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w in verts and w not in seen:
                seen.add(w)
                stack.append(w)
    return seen == verts


def blocks_of(n, edges, mutate_2edge=False):
    """Blocks of a connected graph as list of (frozenset vertices, frozenset edges).
    Blocks = classes of edges under 'lie on a common cycle' (Hopcroft-Tarjan, edge stack).
    mutate_2edge (M2): return 2-edge-connected components and bridges instead."""
    adj = adjacency(n, edges)
    if mutate_2edge:
        bridges = set()
        blks = blocks_of(n, edges)
        for vs, es in blks:
            if len(es) == 1:
                bridges |= es
        rest = [e for e in edges if frozenset(e) not in bridges]
        radj = adjacency(n, rest)
        seen = set()
        out = [(frozenset(b), frozenset([b])) for b in bridges]
        for v in range(n):
            if v in seen or not radj[v]:
                continue
            comp = {v}
            stack = [v]
            while stack:
                u = stack.pop()
                for w in radj[u]:
                    if w not in comp:
                        comp.add(w)
                        stack.append(w)
            seen |= comp
            es = frozenset(frozenset(e) for e in rest if e[0] in comp)
            out.append((frozenset(comp), es))
        return out
    disc = {}
    low = {}
    counter = [0]
    estack = []
    out = []

    def dfs(u, parent):
        disc[u] = low[u] = counter[0]
        counter[0] += 1
        for w in sorted(adj[u]):
            if w not in disc:
                estack.append((u, w))
                dfs(w, u)
                low[u] = min(low[u], low[w])
                if low[w] >= disc[u]:
                    es = set()
                    while True:
                        e = estack.pop()
                        es.add(frozenset(e))
                        if e == (u, w):
                            break
                    vs = frozenset(x for e in es for x in e)
                    out.append((vs, frozenset(es)))
            elif w != parent and disc[w] < disc[u]:
                estack.append((u, w))
                low[u] = min(low[u], disc[w])

    sys.setrecursionlimit(10000)
    dfs(0, None)
    return out


def classify(vs, es):
    """Membership of a block in each class."""
    k = len(vs)
    m = len(es)
    deg = Counter(x for e in es for x in e)
    polygon = k >= 3 and m == k and all(deg[v] == 2 for v in vs)
    complete = m == k * (k - 1) // 2
    return {
        "all": True,
        "trees": k == 2,
        "cacti": k == 2 or polygon,
        "blockgraphs": complete,
        "triangles": k == 3 and complete,
    }


CLASSES = ["all", "trees", "cacti", "blockgraphs", "triangles"]


# ------------------------------------------------- Q1: block-vertex tree centre map
def bv_tree(n, blks):
    nodes = [("v", i) for i in range(n)] + [("b", es) for vs, es in blks]
    nbr = defaultdict(set)
    for vs, es in blks:
        for v in vs:
            nbr[("v", v)].add(("b", es))
            nbr[("b", es)].add(("v", v))
    return nodes, nbr


def bfs_dist(nbr, s):
    d = {s: 0}
    q = [s]
    for u in q:
        for w in nbr[u]:
            if w not in d:
                d[w] = d[u] + 1
                q.append(w)
    return d


def centre_and_dist(nodes, nbr):
    ecc = {x: max(bfs_dist(nbr, x).values()) for x in nodes}
    r = min(ecc.values())
    cs = [x for x in nodes if ecc[x] == r]
    return cs, ecc


def phi_data(n, edges, mutate_m1=False, mutate_2edge=False):
    """Return (left, right, Phi dict, inverse dict, centre count)."""
    blks = blocks_of(n, edges, mutate_2edge)
    nodes, nbr = bv_tree(n, blks)
    cs, ecc = centre_and_dist(nodes, nbr)
    c = cs[0]
    d = bfs_dist(nbr, c)
    left = list(nodes)  # vertex-pointed (C^.) and block-pointed (B(C^.))
    right = [None] + [(es, v) for vs, es in blks for v in sorted(vs)]  # C + B^.(C^.)
    phi = {}
    for x in nodes:
        if x == c:
            phi[x] = None
        else:
            par = [w for w in nbr[x] if d[w] == d[x] - 1]
            p = par[0]
            v, b = (x, p) if x[0] == "v" else (p, x)
            phi[x] = (b[1], v[1])
    inv = {None: c}
    for es, v in right[1:]:
        a, b = ("v", v), ("b", es)
        if mutate_m1:
            inv[(es, v)] = a if d[a] < d[b] else b
        else:
            inv[(es, v)] = a if d[a] > d[b] else b
    return left, right, phi, inv, len(cs), ecc


def relabel_edges(edges, s):
    return sorted(tuple(sorted((s[i], s[j]))) for i, j in edges)


def relabel_left(x, s):
    if x[0] == "v":
        return ("v", s[x[1]])
    return ("b", frozenset(frozenset(s[i] for i in e) for e in x[1]))


def relabel_right(y, s):
    if y is None:
        return None
    es, v = y
    return (frozenset(frozenset(s[i] for i in e) for e in es), s[v])


def connected_graphs(n):
    E = edge_list(n)
    out = []
    for mask in range(1 << len(E)):
        es = [E[k] for k in range(len(E)) if mask >> k & 1]
        if is_connected(n, adjacency(n, es)):
            out.append(es)
    return out


def q1(graphs, mutate_m1=False, mutate_2edge=False, verbose=True):
    fails = 0
    total = 0
    for n in sorted(graphs):
        gens = []
        if n >= 2:
            gens.append([1, 0] + list(range(2, n)))
            gens.append([(i + 1) % n for i in range(n)])
        for es in graphs[n]:
            left, right, phi, inv, nc, ecc = phi_data(n, es, mutate_m1, mutate_2edge)
            ok = nc == 1
            ok &= all(v % 2 == 0 for v in [max(ecc.values())]) or mutate_2edge
            img = [phi[x] for x in left]
            ok &= len(set(img)) == len(left) == len(right) and set(img) == set(right)
            ok &= all(inv[phi[x]] == x for x in left)
            for s in gens:
                es2 = relabel_edges(es, s)
                l2, r2, phi2, inv2, _, _ = phi_data(n, es2, mutate_m1, mutate_2edge)
                ok &= all(phi2[relabel_left(x, s)] == relabel_right(phi[x], s) for x in left)
            total += 1
            if not ok:
                fails += 1
    return total, fails


# ------------------------------------------------- Q2: root decomposition
def decompose(n, es, r, blks):
    adj = adjacency(n, es)
    parts = []
    for vs, bes in blks:
        if r not in vs:
            continue
        rest = [e for e in es if frozenset(e) not in bes]
        radj = adjacency(n, rest)
        branches = {}
        for w in vs - {r}:
            comp = {w}
            stack = [w]
            while stack:
                u = stack.pop()
                for x in radj[u]:
                    if x not in comp:
                        comp.add(x)
                        stack.append(x)
            bedges = frozenset(frozenset(e) for e in rest if e[0] in comp and e[1] in comp)
            branches[w] = (frozenset(comp), bedges)
        parts.append((vs, bes, branches))
    return parts


def q2(graphs):
    total = fails = 0
    for n in range(1, NMAX + 1):
        for es in graphs[n]:
            blks = blocks_of(n, es)
            gblocks = set(b for _, b in blks)
            for r in range(n):
                parts = decompose(n, es, r, blks)
                ok = True
                cover = [r]
                union = set()
                for vs, bes, br in parts:
                    union |= bes
                    for w, (cv, ce) in br.items():
                        cover += list(cv)
                        union |= ce
                        sub = sorted(tuple(sorted(e)) for e in ce)
                        # branch is a connected graph rooted at w, its blocks are blocks of g
                        loc = sorted(cv)
                        idx = {v: i for i, v in enumerate(loc)}
                        sub_i = [(idx[a], idx[b]) for a, b in sub]
                        ok &= is_connected(len(loc), adjacency(len(loc), sub_i))
                        if len(loc) > 1:
                            sb = blocks_of(len(loc), sub_i)
                            ok &= all(frozenset(frozenset(loc[i] for i in e) for e in b) in gblocks for _, b in sb)
                ok &= sorted(cover) == list(range(n))
                ok &= union == set(frozenset(e) for e in es)
                total += 1
                if not ok:
                    fails += 1
    return total, fails


# ------------------------------------------------- polynomials in power sums
def pmul(a, b, N):
    out = defaultdict(Fraction)
    for la, ca in a.items():
        da = sum(la)
        for lb, cb in b.items():
            if da + sum(lb) <= N:
                out[tuple(sorted(la + lb, reverse=True))] += ca * cb
    return {k: v for k, v in out.items() if v}


def padd(*ps, coeffs=None):
    out = defaultdict(Fraction)
    for i, p in enumerate(ps):
        c = 1 if coeffs is None else coeffs[i]
        for k, v in p.items():
            out[k] += c * v
    return {k: v for k, v in out.items() if v}


def pscale_index(g, k, N):
    """p_j -> p_{jk}"""
    return {tuple(j * k for j in lam): c for lam, c in g.items() if sum(lam) * k <= N}


def plethysm(f, g, N):
    """f o g, g without constant term."""
    assert () not in g
    gk = {}
    out = defaultdict(Fraction)
    for lam, c in f.items():
        if sum(lam) > N:
            continue
        term = {(): Fraction(1)}
        for k in lam:
            if k not in gk:
                gk[k] = pscale_index(g, k, N)
            term = pmul(term, gk[k], N)
            if not term:
                break
        for mu, d in term.items():
            out[mu] += c * d
    return {k: v for k, v in out.items() if v}


def degree_part(p, n):
    return {k: v for k, v in p.items() if sum(k) == n}


def d_p1(p):
    out = {}
    for lam, c in p.items():
        m = lam.count(1)
        if m:
            l2 = list(lam)
            l2.remove(1)
            out[tuple(l2)] = out.get(tuple(l2), 0) + c * m
    return out


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def z_lambda(lam):
    c = Counter(lam)
    r = 1
    for k, m in c.items():
        r *= k ** m * factorial(m)
    return r


def perm_of_type(lam):
    s = []
    start = 0
    for k in lam:
        s += [start + (i + 1) % k for i in range(k)]
        start += k
    return s


def Z_E(N):
    out = {(): Fraction(1)}
    for n in range(1, N + 1):
        for lam in partitions(n):
            out[lam] = Fraction(1, z_lambda(lam))
    return out


# ------------------------------------------------- Burnside fixed-point counts
def fixed_counts(n, lam, mutate_identity_only=False):
    """For sigma of type lam on [n]: per class, fixed C, fixed C^., fixed B, fixed B^."""
    s = perm_of_type(lam)
    E = edge_list(n)
    eidx = {e: k for k, e in enumerate(E)}
    seen = set()
    orbits = []
    for e in E:
        if e in seen:
            continue
        orb = []
        x = e
        while x not in seen:
            seen.add(x)
            orb.append(x)
            x = tuple(sorted((s[x[0]], s[x[1]])))
        orbits.append(orb)
    fixpts = sum(1 for i in range(n) if s[i] == i)
    res = {cl: [0, 0, 0, 0] for cl in CLASSES}
    if mutate_identity_only and lam != (1,) * n:
        return res
    for mask in range(1 << len(orbits)):
        es = [e for k, o in enumerate(orbits) if mask >> k & 1 for e in o]
        adj = adjacency(n, es)
        if not is_connected(n, adj):
            continue
        if n == 1:
            for cl in CLASSES:
                res[cl][0] += 1
                res[cl][1] += fixpts
            continue
        blks = blocks_of(n, es)
        memb = {cl: all(classify(vs, b)[cl] for vs, b in blks) for cl in CLASSES}
        isblock = len(blks) == 1
        for cl in CLASSES:
            if memb[cl]:
                res[cl][0] += 1
                res[cl][1] += fixpts
                if isblock:
                    res[cl][2] += 1
                    res[cl][3] += fixpts
    return res


def cycle_indices(N, mutate_identity_only=False):
    """Z_C, Z_C^., Z_B, Z_B^., Z_B' per class; Z_B' to degree N-1 from B at degree N."""
    fc = {}
    for n in range(1, N + 1):
        for lam in partitions(n):
            fc[lam] = fixed_counts(n, lam, mutate_identity_only)
    Z = {cl: {k: {} for k in ["C", "Cp", "B", "Bp", "Bd"]} for cl in CLASSES}
    for lam, res in fc.items():
        z = z_lambda(lam)
        for cl in CLASSES:
            for k, i in [("C", 0), ("Cp", 1), ("B", 2), ("Bp", 3)]:
                if res[cl][i]:
                    Z[cl][k][lam] = Fraction(res[cl][i], z)
    for n in range(0, N):
        for lam in partitions(n):
            lam1 = tuple(sorted(lam + (1,), reverse=True))
            for cl in CLASSES:
                v = fc[lam1][cl][2]
                if v:
                    Z[cl]["Bd"][lam] = Fraction(v, z_lambda(lam))
    return Z


# ------------------------------------------------- labelled bivariate series (x egf, t edges)
def lab_counts(graphs, mutate_2edge=False):
    """per class: C[n], B[n] as dict t-degree -> count"""
    C = {cl: {n: Counter() for n in range(NMAX + 1)} for cl in CLASSES}
    B = {cl: {n: Counter() for n in range(NMAX + 1)} for cl in CLASSES}
    for n in range(1, NMAX + 1):
        for es in graphs[n]:
            if n == 1:
                for cl in CLASSES:
                    C[cl][1][0] += 1
                continue
            blks = blocks_of(n, es, mutate_2edge)
            for cl in CLASSES:
                if all(classify(vs, b)[cl] for vs, b in blks):
                    C[cl][n][len(es)] += 1
                    if len(blks) == 1:
                        B[cl][n][len(es)] += 1
    return C, B


# series: dict (xdeg, tdeg) -> Fraction, ordinary in x (egf coefficients already divided)
def smul(a, b, N):
    out = defaultdict(Fraction)
    for (i, j), c in a.items():
        for (k, l), d in b.items():
            if i + k <= N:
                out[(i + k, j + l)] += c * d
    return {k: v for k, v in out.items() if v}


def sadd(a, b, c=1):
    out = defaultdict(Fraction, a)
    for k, v in b.items():
        out[k] += c * v
    return {k: v for k, v in out.items() if v}


def scompose(f_coeffs, g, N):
    """sum_k f_k(t) g^k, f_coeffs: dict k -> {tdeg: Fraction}"""
    out = {}
    power = {(0, 0): Fraction(1)}
    for k in range(0, N + 1):
        if k in f_coeffs:
            fk = {(0, j): c for j, c in f_coeffs[k].items()}
            out = sadd(out, smul(fk, power, N))
        power = smul(power, g, N)
    return out


def sexp(g, N):
    out = {(0, 0): Fraction(1)}
    term = {(0, 0): Fraction(1)}
    for k in range(1, N + 1):
        term = smul(term, g, N)
        term = {kk: v / k for kk, v in term.items()}
        out = sadd(out, term)
    return out


def egf(counts, shift=0):
    """counts: n -> Counter(tdeg -> count), returns ordinary dict for x^{n-shift}/(n-shift)!"""
    out = {}
    for n, cnt in counts.items():
        if n - shift < 0:
            continue
        for j, c in cnt.items():
            out[(n - shift, j)] = Fraction(c, factorial(n - shift))
    return out


def lab_checks(C, B, drop_bp=False):
    N = NMAX
    res = {}
    for cl in CLASSES:
        Cs = egf(C[cl])
        Cp = {(i, j): c * i for (i, j), c in Cs.items()}  # n * C[n] / n!
        Bcoef = {n: {j: Fraction(c, factorial(n)) for j, c in B[cl][n].items()} for n in B[cl]}
        Bd = {n - 1: {j: Fraction(c, factorial(n - 1)) for j, c in B[cl][n].items()} for n in B[cl] if n >= 1}
        Bpt = {n: {j: Fraction(c * n, factorial(n)) for j, c in B[cl][n].items()} for n in B[cl]}
        root = smul({(1, 0): Fraction(1)}, sexp(scompose(Bd, Cp, N), N), N)
        lhs = sadd(Cs, {} if drop_bp else scompose(Bpt, Cp, N))
        rhs = sadd(Cp, scompose(Bcoef, Cp, N))
        res[cl] = (root == Cp, lhs == rhs)
    return res


# ------------------------------------------------- type series (univariate), Q5
def ser_mul(a, b, N):
    out = [Fraction(0)] * (N + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(0, N + 1 - i):
                if b[j]:
                    out[i + j] += x * b[j]
    return out


def ser_sub_pow(a, k, N):
    out = [Fraction(0)] * (N + 1)
    for i, x in enumerate(a):
        if i * k <= N:
            out[i * k] += x
    return out


def eval_Z(Z, y, N):
    """Z(y(x), y(x^2), ...)"""
    out = [Fraction(0)] * (N + 1)
    cache = {}
    for lam, c in Z.items():
        if sum(lam) > N:
            continue
        t = [Fraction(0)] * (N + 1)
        t[0] = Fraction(1)
        for k in lam:
            if k not in cache:
                cache[k] = ser_sub_pow(y, k, N)
            t = ser_mul(t, cache[k], N)
        for i in range(N + 1):
            out[i] += c * t[i]
    return out


def ser_exp_pleth(h, N):
    """type series of E o H: exp(sum_k h(x^k)/k), h[0] = 0"""
    s = [Fraction(0)] * (N + 1)
    for k in range(1, N + 1):
        hk = ser_sub_pow(h, k, N)
        for i in range(N + 1):
            s[i] += hk[i] / k
    out = [Fraction(0)] * (N + 1)
    out[0] = Fraction(1)
    term = list(out)
    for m in range(1, N + 1):
        term = ser_mul(term, s, N)
        term = [x / m for x in term]
        out = [a + b for a, b in zip(out, term)]
    return out


def type_series_from_ZB(ZB, N):
    Bd = d_p1(ZB)
    Bp = {}
    for lam, c in Bd.items():
        k = tuple(sorted(lam + (1,), reverse=True))
        Bp[k] = Bp.get(k, 0) + c
    y = [Fraction(0)] * (N + 1)
    for _ in range(N + 1):
        h = eval_Z(Bd, y, N)
        e = ser_exp_pleth(h, N)
        y = [Fraction(0)] + e[:N]
    c = [a + b - d for a, b, d in zip(y, eval_Z(ZB, y, N), eval_Z(Bp, y, N))]
    return y, c


def dihedral(k):
    from math import gcd
    out = defaultdict(Fraction)
    for d in range(1, k + 1):
        if k % d == 0:
            phi = sum(1 for i in range(1, d + 1) if gcd(i, d) == 1)
            out[(d,) * (k // d)] += Fraction(phi, 2 * k)
    if k % 2:
        out[tuple(sorted((2,) * ((k - 1) // 2) + (1,), reverse=True))] += Fraction(1, 2)
    else:
        out[(2,) * (k // 2)] += Fraction(1, 4)
        out[tuple(sorted((2,) * (k // 2 - 1) + (1, 1), reverse=True))] += Fraction(1, 4)
    return dict(out)


# ------------------------------------------------- main
def main():
    graphs = {n: connected_graphs(n) for n in range(1, NMAX + 1)}
    print("connected labelled graphs n=1..%d:" % NMAX, [len(graphs[n]) for n in range(1, NMAX + 1)])

    # Q1
    total, fails = q1(graphs)
    check(fails == 0, "Q1 centre map")
    print("Q1 graphs checked (bijection, unique centre, even diameter, generators):", total, "failures", fails)
    global CHECKS
    CHECKS += total - 1
    _, f1 = q1({n: graphs[n] for n in graphs if n <= 4}, mutate_m1=True)
    check(f1 > 0, "M1 not detected")
    print("M1 (incidence -> nearer node) graphs failing:", f1)
    _, f2 = q1({n: graphs[n] for n in graphs if n <= 5}, mutate_2edge=True)
    print("observation: centre map with 2-edge-connected components and bridges in place of blocks,"
          " graphs failing (the tree argument alone cannot see the difference):", f2)
    Cm, Bm = lab_counts(graphs, mutate_2edge=True)
    rm = lab_checks(Cm, Bm)["all"]
    check(not rm[0], "M2 not detected")
    print("M2 (2-edge-connected components as blocks) labelled root, dissymmetry hold:", rm)

    # Q2
    total, fails = q2(graphs)
    check(fails == 0, "Q2 root decomposition")
    CHECKS += total - 1
    print("Q2 rooted graphs decomposed and reconstructed:", total, "failures", fails)

    # Q3 labelled
    C, B = lab_counts(graphs)
    for cl in CLASSES:
        print("  labelled", cl, "C:", [sum(C[cl][n].values()) for n in range(1, NMAX + 1)],
              "B:", [sum(B[cl][n].values()) for n in range(1, NMAX + 1)])
    res = lab_checks(C, B)
    for cl, (r, d) in res.items():
        check(r, "Q3 labelled root %s" % cl)
        check(d, "Q3 labelled dissymmetry %s" % cl)
    print("Q3 labelled (edge-weighted) root/dissymmetry:", res)
    res3 = lab_checks(C, B, drop_bp=True)
    check(not any(d for r, d in res3.values()), "M3 not detected")
    print("M3 (drop B^.(C^.)) dissymmetry holds for:", [cl for cl, (r, d) in res3.items() if d])

    # Q3 cycle index
    N = NMAX
    Z = cycle_indices(N)
    ZE = Z_E(N)
    p1 = {(1,): Fraction(1)}
    for cl in CLASSES:
        z = Z[cl]
        root_rhs = pmul(p1, plethysm(ZE, plethysm(z["Bd"], z["Cp"], N), N), N)
        ok_root = root_rhs == z["Cp"]
        lhs = padd(z["C"], plethysm(z["Bp"], z["Cp"], N))
        rhs = padd(z["Cp"], plethysm(z["B"], z["Cp"], N))
        ok_dis = lhs == rhs
        check(ok_root, "Q3 cycle-index root %s" % cl)
        check(ok_dis, "Q3 cycle-index dissymmetry %s" % cl)
        unl = [sum(c for lam, c in z["C"].items() if sum(lam) == n) for n in range(1, N + 1)]
        unb = [sum(c for lam, c in z["B"].items() if sum(lam) == n) for n in range(1, N + 1)]
        print("Q3 cycle index", cl, "root", ok_root, "dissymmetry", ok_dis,
              "unlabelled C:", [int(x) for x in unl], "B:", [int(x) for x in unb])
        # brute-force cross-checks of the pointing/derivative laws, used later in Q4
        check(z["Bd"] == {k: v for k, v in d_p1(z["B"]).items() if sum(k) < N}, "Z_B' = dZ_B/dp1 %s" % cl)
        check(z["Bp"] == pmul(p1, d_p1(z["B"]), N), "Z_B^. = p1 dZ_B/dp1 %s" % cl)
        check(z["Cp"] == pmul(p1, d_p1(z["C"]), N), "Z_C^. = p1 dZ_C/dp1 %s" % cl)
    # M4, M5
    Zm = cycle_indices(5, mutate_identity_only=True)
    z = Zm["all"]
    lhs = padd(z["C"], plethysm(z["Bp"], z["Cp"], 5))
    rhs = padd(z["Cp"], plethysm(z["B"], z["Cp"], 5))
    root_rhs = pmul(p1, plethysm(Z_E(5), plethysm(z["Bd"], z["Cp"], 5), 5), 5)
    check(not (lhs == rhs and root_rhs == z["Cp"]), "M4 not detected")
    print("M4 (Burnside over identity only) both identities hold:", lhs == rhs and root_rhs == z["Cp"])
    z = Z["all"]
    zbd5 = {k: v for k, v in z["B"].items() if sum(k) < N}
    root_m5 = pmul(p1, plethysm(ZE, plethysm(zbd5, z["Cp"], N), N), N)
    check(root_m5 != z["Cp"], "M5 not detected")
    print("M5 (Z_B for Z_B') root identity holds:", root_m5 == z["Cp"])

    # Q4 kernels and inversion
    for cl in CLASSES:
        z = Z[cl]

        def dis_res(zb):
            zbp = pmul(p1, d_p1(zb), N)
            return padd(z["C"], plethysm(zbp, z["Cp"], N), z["Cp"], plethysm(zb, z["Cp"], N),
                        coeffs=[1, 1, -1, -1])

        def root_res(zb):
            zbd = d_p1(zb)
            return padd(pmul(p1, plethysm(ZE, plethysm(zbd, z["Cp"], N), N), N), z["Cp"], coeffs=[1, -1])

        base_d, base_r = dis_res(z["B"]), root_res(z["B"])
        check(base_d == {} and base_r == {}, "Q4 base residuals %s" % cl)
        for pert in [{(2, 1): Fraction(1)}, {(3, 1): Fraction(1)}, {(2, 2, 1): Fraction(1)}, {(3, 2, 1): Fraction(-2)}]:
            check(dis_res(padd(z["B"], pert)) == {}, "Q4 dissymmetry blind to p1*G %s %s" % (cl, pert))
            check(root_res(padd(z["B"], pert)) != {}, "Q4 root sees p1*G %s %s" % (cl, pert))
        for pert in [{(2,): Fraction(1)}, {(3,): Fraction(1)}, {(2, 2): Fraction(1)}, {(3, 2): Fraction(1, 3)}]:
            check(root_res(padd(z["B"], pert)) == {}, "Q4 root blind to G(p2,..) %s %s" % (cl, pert))
            check(dis_res(padd(z["B"], pert)) != {}, "Q4 dissymmetry sees G(p2,..) %s %s" % (cl, pert))
        # inversion: solve Z_B degree by degree from Z_C, Z_C^. (brute force)
        sol = {}
        for n in range(2, N + 1):
            # m1 != 1 part from dissymmetry at degree n; m1 >= 1 part from root eq at degree n+1 (only n < N)
            known = dict(sol)
            unknown_lams = list(partitions(n))
            # dissymmetry residual with degree-n part zero, at degree n
            r = degree_part(dis_res(known), n)
            # degree-n contribution of beta_lam p_lam: (1 - m1) beta_lam p_lam  (C^. = p1 + ...)
            for lam in unknown_lams:
                m1 = lam.count(1)
                if m1 != 1:
                    sol[lam] = r.get(lam, Fraction(0)) / (1 - m1)
            # root residual at degree n sees degree-n terms of Z_B through p1*dZ_B/dp1 (coefficient m1)
            rr = degree_part(root_res(sol), n)
            for lam in unknown_lams:
                if lam.count(1) == 1:
                    sol[lam] = -rr.get(lam, Fraction(0))
            # consistency: with the m1 = 1 terms filled, the root residual at degree n vanishes
            check(degree_part(root_res(sol), n) == {}, "Q4 root consistency %s %d" % (cl, n))
        target = {k: v for k, v in z["B"].items()}
        ok = all(sol.get(lam, 0) == target.get(lam, 0) for n in range(2, N + 1) for lam in partitions(n))
        check(ok, "Q4 inversion %s" % cl)
        print("Q4", cl, "Z_B recovered from Z_C, Z_C^. in degrees <= %d:" % N, ok)

    # Q5 type series to 12
    M = 12
    trees_y, trees_c = type_series_from_ZB({(1, 1): Fraction(1, 2), (2,): Fraction(1, 2)}, M)
    ZBc = {(1, 1): Fraction(1, 2), (2,): Fraction(1, 2)}
    for k in range(3, M + 1):
        ZBc = padd(ZBc, dihedral(k))
    cac_y, cac_c = type_series_from_ZB(ZBc, M)
    print("Q5 unlabelled trees n=1..12:", [int(x) for x in trees_c[1:]])
    print("Q5 unlabelled rooted trees:", [int(x) for x in trees_y[1:]])
    print("Q5 unlabelled cacti n=1..12:", [int(x) for x in cac_c[1:]])
    print("Q5 unlabelled rooted cacti:", [int(x) for x in cac_y[1:]])
    check(all(x.denominator == 1 for x in trees_c + cac_c), "Q5 integrality")
    check([int(x) for x in trees_c[1:]] == [1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551], "Q5 trees vs record")
    for cl, ser in [("trees", trees_c), ("cacti", cac_c)]:
        bf = [sum(c for lam, c in Z[cl]["C"].items() if sum(lam) == n) for n in range(1, N + 1)]
        check(bf == ser[1:N + 1], "Q5 %s vs brute force" % cl)
    # dihedral cycle index against brute-force Z_B for cacti blocks
    for k in range(3, N + 1):
        check(degree_part(Z["cacti"]["B"], k) == dihedral(k), "dihedral %d" % k)
    print("oracle only (OEIS A000083, offset 0, fetched 2026-12-08): 1,1,1,2,4,9,23,63,188,596,1979,6804,24118")

    print("checks", CHECKS, "failures", FAILS)
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
