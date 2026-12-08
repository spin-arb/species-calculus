#!/usr/bin/env python3
"""Witness for library/laws/graph-blocks.md (investigation construction-discovery--graph-blocks).

Sections
  A  block trees T_B for many block classes B: explicit natural isomorphisms
     T_B^* = X.E(B'(T_B^*)), the incidence and block pointings, and the
     dissymmetry T_B + T_B^inc = T_B^* + T_B^blk (centre of the incidence tree),
     each checked as a bijection onto an independently generated target and
     for equivariance under every permutation.
  B  union map T_B -> graphs for subspecies B of connected graphs on >= 2
     vertices: injectivity, image and surjectivity against the predictions
     frozen in log.md (injective iff B is contained in Blk; onto connected
     graphs iff Blk is contained in B); the two-copy witness for separable g.
  C  cycle-index level: formulas for Z_{T^*}, Z_T from Z_B against
     enumerated fixed points; recovery of Z_Blk from Z_C by plethystic
     inversion against brute-force blocks to degree NMAX.
  D  the derivative obstruction: B = X^2 and B~ = 2E_2 have equal
     derivatives, rooted block trees isomorphic (explicit map), unrooted not.
  M  mutations, each of which must be detected.

Pure Python 3, standard library only.  Run: python3 -I witness.py
"""
import itertools
import sys
from fractions import Fraction
from math import factorial, gcd
from collections import Counter

CHECKS = 0
FAILS = 0


def check(cond, msg):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print("FAIL:", msg)


# ---------------------------------------------------------------- graphs
def edges_on(S):
    return [frozenset(p) for p in itertools.combinations(sorted(S), 2)]


def all_graphs(S):
    E = edges_on(S)
    for m in range(1 << len(E)):
        yield frozenset(E[i] for i in range(len(E)) if m >> i & 1)


def adj(S, g):
    a = {v: set() for v in S}
    for e in g:
        x, y = tuple(e)
        a[x].add(y)
        a[y].add(x)
    return a


def connected(S, g):
    S = set(S)
    if not S:
        return True
    a = adj(S, g)
    start = next(iter(S))
    seen = {start}
    st = [start]
    while st:
        v = st.pop()
        for w in a[v]:
            if w not in seen:
                seen.add(w)
                st.append(w)
    return seen == S


def is_block(S, g):
    """connected, >= 2 vertices, no cut vertex (K2 included)."""
    S = frozenset(S)
    if len(S) < 2 or not connected(S, g):
        return False
    if len(S) == 2:
        return True
    for v in S:
        if not connected(S - {v}, frozenset(e for e in g if v not in e)):
            return False
    return True


def blocks_of(S, g):
    """blocks of a connected graph, by brute force: two edges are equivalent
    iff they lie on a common cycle; classes are the blocks' edge sets.
    Independent of the block-tree code."""
    E = sorted(g, key=sorted)
    # e ~ f iff e == f or there is a cycle through both iff
    # g minus e still connects the endpoints of e through a path using f.
    # Use: e and f in same block iff the subgraph is 2-connected... simpler:
    # union-find over edges: e ~ f if they share a vertex v and v is not a
    # cut vertex separating them.
    parent = {e: e for e in E}

    def find(e):
        while parent[e] != e:
            parent[e] = parent[parent[e]]
            e = parent[e]
        return e

    for e, f in itertools.combinations(E, 2):
        common = e & f
        if not common:
            continue
        (v,) = tuple(common)
        x = next(iter(e - {v}))
        y = next(iter(f - {v}))
        rest = frozenset(h for h in g if v not in h)
        if connected_pair(set(S) - {v}, rest, x, y):
            parent[find(e)] = find(f)
    cls = {}
    for e in E:
        cls.setdefault(find(e), set()).add(e)
    out = set()
    for es in cls.values():
        V = frozenset().union(*es)
        out.add((V, frozenset(es)))
    return frozenset(out)


def connected_pair(S, g, x, y):
    a = adj(S, g)
    seen = {x}
    st = [x]
    while st:
        v = st.pop()
        if v == y:
            return True
        for w in a[v]:
            if w not in seen:
                seen.add(w)
                st.append(w)
    return y in seen


def tg(sig, g):
    return frozenset(frozenset(sig[v] for v in e) for e in g)


# ---------------------------------------------------------------- block classes
class Klass:
    """a species B with B[S] = 0 for |S| <= 1; gen(S) lists B[S], tr(sig, b)
    transports. graph = True if structures are edge sets on S."""

    def __init__(self, name, gen, tr, graph, maxn, in_blk=None, has_blk=None):
        self.name, self._gen, self.tr, self.graph, self.maxn = name, gen, tr, graph, maxn
        self.in_blk, self.has_blk = in_blk, has_blk
        self._cache = {}

    def gen(self, S):
        S = frozenset(S)
        if len(S) < 2:
            return []
        key = len(S)
        if key not in self._cache:
            base = frozenset(range(key))
            self._cache[key] = self._gen(base)
        if S == frozenset(range(len(S))):
            return self._cache[key]
        srt = sorted(S, key=repr)
        sig = {i: srt[i] for i in range(len(S))}
        return [self.tr(sig, b) for b in self._cache[key]]


def graph_class(name, pred, maxn, in_blk, has_blk):
    return Klass(name, lambda S: [g for g in all_graphs(S) if pred(S, g)], tg, True, maxn, in_blk, has_blk)


def is_complete(S, g):
    return len(g) == len(S) * (len(S) - 1) // 2


def is_cycle_or_edge(S, g):
    if len(S) == 2:
        return len(g) == 1
    a = adj(S, g)
    return connected(S, g) and all(len(a[v]) == 2 for v in S)


def is_p3(S, g):
    return len(S) == 3 and len(g) == 2


BLK = graph_class("Blk", is_block, 7, True, True)
CLASSES = [
    BLK,
    graph_class("K2 (trees)", lambda S, g: len(S) == 2 and len(g) == 1, 7, True, False),
    graph_class("complete (block graphs)", lambda S, g: len(S) >= 2 and is_complete(S, g), 7, True, False),
    graph_class("polygons+K2 (cacti)", is_cycle_or_edge, 7, True, False),
    graph_class("odd-order blocks", lambda S, g: len(S) % 2 == 1 and is_block(S, g), 7, True, False),
    graph_class("P3", is_p3, 7, False, False),
    graph_class("Blk+P3", lambda S, g: is_block(S, g) or is_p3(S, g), 7, False, True),
    graph_class("connected", lambda S, g: len(S) >= 2 and connected(S, g), 6, False, True),
    Klass("X^2 (abstract)", lambda S: [tuple(p) for p in itertools.permutations(sorted(S))] if len(S) == 2 else [],
          lambda sig, b: tuple(sig[v] for v in b), False, 7),
    Klass("2E_2 (abstract)", lambda S: [(c, frozenset(S)) for c in (0, 1)] if len(S) == 2 else [],
          lambda sig, b: (b[0], frozenset(sig[v] for v in b[1])), False, 7),
    Klass("E_{>=2} (abstract)", lambda S: [frozenset(S)] if len(S) >= 2 else [],
          lambda sig, b: frozenset(sig[v] for v in b), False, 7),
]

HOLE = ("*",)


# ---------------------------------------------------------------- block trees
def block_trees(B, U):
    """T_B[U]: sets of pairs (S, b), b in B[S], |S| >= 2, whose incidence graph
    (elements of U and blocks) is a tree.  Independent enumeration: all
    selections with sum(|S| - 1) = |U| - 1, pairwise |S cap S'| <= 1, then a
    connectivity test."""
    U = frozenset(U)
    n = len(U)
    if n == 0:
        return []
    if n == 1:
        return [frozenset()]
    cands = []
    for k in range(2, n + 1):
        for S in itertools.combinations(sorted(U, key=repr), k):
            S = frozenset(S)
            for b in B.gen(S):
                cands.append((S, b))
    out = []

    def rec(start, chosen, budget):
        if budget == 0:
            if incidence_connected(U, chosen):
                out.append(frozenset(chosen))
            return
        for i in range(start, len(cands)):
            S, b = cands[i]
            if len(S) - 1 > budget:
                continue
            if any(len(S & T) > 1 for T, _ in chosen):
                continue
            chosen.append(cands[i])
            rec(i + 1, chosen, budget - (len(S) - 1))
            chosen.pop()

    rec(0, [], n - 1)
    return out


def incidence_connected(U, beta):
    nodes = [("v", x) for x in U] + [("b", S) for S, _ in beta]
    nb = {v: set() for v in nodes}
    for S, _ in beta:
        for x in S:
            nb[("v", x)].add(("b", S))
            nb[("b", S)].add(("v", x))
    seen = {nodes[0]}
    st = [nodes[0]]
    while st:
        v = st.pop()
        for w in nb[v]:
            if w not in seen:
                seen.add(w)
                st.append(w)
    return len(seen) == len(nodes)


def tr_beta(B, sig, beta):
    return frozenset((frozenset(sig[x] for x in S), B.tr(sig, b)) for S, b in beta)


def verts(beta, default=None):
    V = set()
    for S, _ in beta:
        V |= S
    return V


def branch(beta, x, S):
    """the part of the incidence tree hanging at element x away from block S:
    (vertex set W, blocks)."""
    W = {x}
    blocks = set()
    frontier = [x]
    while frontier:
        v = frontier.pop()
        for T, b in beta:
            if v in T and T != S and (T, b) not in blocks:
                blocks.add((T, b))
                for y in T:
                    if y not in W:
                        W.add(y)
                        frontier.append(y)
    return frozenset(W), frozenset(blocks)


def rename_hole(B, b, x):
    """B-structure on S -> B'-structure on S - {x}: x becomes the hole."""
    return B.tr(_Ident(x, HOLE), b)


class _Ident(dict):
    def __init__(self, a, c):
        super().__init__()
        self.a, self.c = a, c

    def __missing__(self, k):
        return self.c if k == self.a else k


# rooted structure: (root, beta).  E(B'(T*)) structure on V: frozenset of
# components; a component = (b' on the set of classes, frozenset of classes),
# a class = (W, rooted structure on W).  B' labels are the class vertex sets W.

def decompose_rooted(B, r, beta):
    comps = []
    for S, b in beta:
        if r not in S:
            continue
        classes = []
        lab = {r: HOLE}
        for x in S - {r}:
            W, bl = branch(beta, x, S)
            classes.append((W, (x, bl)))
            lab[x] = W
        bprime = B.tr(_Map(lab), b)
        comps.append((bprime, frozenset(classes)))
    return (r, frozenset(comps))


class _Map(dict):
    def __init__(self, m):
        super().__init__(m)

    def __missing__(self, k):
        return k


def compose_rooted(B, struct):
    r, comps = struct
    beta = set()
    for bprime, classes in comps:
        lab = {HOLE: r}
        for W, (x, bl) in classes:
            lab[W] = x
            beta |= bl
        b = B.tr(_Map(lab), bprime)
        beta.add((frozenset(lab.values()), b))
    return (r, frozenset(beta))


def tr_rooted(B, sig, rt):
    return (sig[rt[0]], tr_beta(B, sig, rt[1]))


def set_partitions(items):
    items = list(items)
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def relabel_rooted_all(B, TR, W):
    """all rooted block trees on W, by transporting those on range(|W|)."""
    W = sorted(W, key=repr)
    base = TR[len(W)]
    sig = {i: W[i] for i in range(len(W))}
    return [tr_rooted(B, sig, t) for t in base]


def subst_structs(Bgen_on_classes, TR, B, V):
    """(Bfun)(T*) structures on V, Bfun a function of the set of classes
    (frozensets) listing structures: partition V into classes, a rooted tree
    on each class, a Bfun-structure on the set of classes."""
    out = []
    for p in set_partitions(sorted(V, key=repr)):
        classes = [frozenset(c) for c in p]
        for bb in Bgen_on_classes(frozenset(classes)):
            for choice in itertools.product(*[relabel_rooted_all(B, TR, c) for c in classes]):
                out.append((bb, frozenset((classes[i], (choice[i][0], choice[i][1])) for i in range(len(classes)))))
    return out


def gen_target_rooted(B, TR, U):
    """X.E(B'(T*))[U], generated independently of decompose_rooted."""
    out = []
    for r in U:
        rest = sorted(set(U) - {r}, key=repr)
        for p in set_partitions(rest):
            per = []
            for part in p:
                per.append(subst_structs(lambda cl: B.gen(frozenset(cl) | {HOLE}), TR, B, part))
            for choice in itertools.product(*per):
                out.append((r, frozenset(choice)))
    return out


def perms(n):
    return list(itertools.permutations(range(n)))


def section_A():
    print("== A: block trees, recursion, pointings, dissymmetry")
    for B in CLASSES:
        nmax = 5 if B.name not in ("connected", "Blk+P3", "Blk", "odd-order blocks") else 5
        if B.name in ("K2 (trees)", "X^2 (abstract)", "2E_2 (abstract)", "E_{>=2} (abstract)", "polygons+K2 (cacti)", "complete (block graphs)"):
            nmax = 6
        T = {n: block_trees(B, range(n)) for n in range(0, nmax + 1)}
        TR = {n: [(r, t) for t in T[n] for r in range(n)] for n in range(0, nmax + 1)}
        counts = []
        for n in range(1, nmax + 1):
            U = list(range(n))
            Tn = T[n]
            check(len(set(Tn)) == len(Tn), f"{B.name} n={n}: duplicates")
            # every tree: sum(|S|-1) = n-1, covers U
            for t in Tn:
                check(sum(len(S) - 1 for S, _ in t) == n - 1 and (n == 1 or verts(t) == set(U)), "tree shape")
            # --- recursion T* = X.E(B'(T*))
            img = [decompose_rooted(B, r, t) for r, t in TR[n]]
            tgt = gen_target_rooted(B, TR, U)
            check(len(set(img)) == len(img), f"{B.name} n={n}: recursion not injective")
            check(set(img) == set(tgt) and len(tgt) == len(set(tgt)), f"{B.name} n={n}: recursion not onto target")
            for (r, t), s in zip(TR[n], img):
                check(compose_rooted(B, s) == (r, t), f"{B.name} n={n}: recursion inverse")
            # --- pointings and dissymmetry
            inc = [(t, (x, S)) for t in Tn for S, _ in t for x in S]
            blk = [(t, S) for t in Tn for S, _ in t]
            # incidence: T^inc = T* . B'(T*)
            inc_img = [incidence_map(B, t, x, S) for t, (x, S) in inc]
            inc_tgt = []
            for k in range(1, n + 1):
                for L in itertools.combinations(U, k):
                    R = [u for u in U if u not in L]
                    left = relabel_rooted_all(B, TR, L)
                    right = subst_structs(lambda cl: B.gen(frozenset(cl) | {HOLE}), TR, B, R) if R else []
                    for a in left:
                        for c in right:
                            inc_tgt.append((a, c))
            check(len(set(inc_img)) == len(inc_img) and set(inc_img) == set(inc_tgt) and len(inc_tgt) == len(set(inc_tgt)),
                  f"{B.name} n={n}: incidence pointing")
            blk_img = [block_map(B, t, S) for t, S in blk]
            blk_tgt = subst_structs(lambda cl: B.gen(cl), TR, B, U)
            check(len(set(blk_img)) == len(blk_img) and set(blk_img) == set(blk_tgt) and len(blk_tgt) == len(set(blk_tgt)),
                  f"{B.name} n={n}: block pointing")
            left = [("T", t) for t in Tn] + [("inc", z) for z in inc]
            right = [("pt", rt) for rt in TR[n]] + [("blk", z) for z in blk]
            phi = [dissym(B, side) for side in left]
            check(len(set(phi)) == len(phi) and set(phi) == set(right), f"{B.name} n={n}: dissymmetry not bijective")
            # equivariance of all maps
            P = perms(n) if n <= 5 else perms(n)[:: max(1, len(perms(n)) // 60)]
            tset = set(Tn)
            for p in P:
                sig = dict(enumerate(p))
                for t in Tn[:40]:
                    t2 = tr_beta(B, sig, t)
                    check(t2 in tset, "transport closes")
                    for r in list(range(n))[:2]:
                        check(decompose_rooted(B, sig[r], t2) == tr_E(B, sig, decompose_rooted(B, r, t)), "recursion natural")
                    check(dissym(B, ("T", t2)) == tr_side(B, sig, dissym(B, ("T", t))), "dissym natural (T)")
                    for S, _ in list(t)[:2]:
                        x = min(S)
                        z2 = ("inc", (t2, (sig[x], frozenset(sig[v] for v in S))))
                        check(dissym(B, z2) == tr_side(B, sig, dissym(B, ("inc", (t, (x, S))))), "dissym natural (inc)")
            counts.append((len(Tn), len(TR[n]), len(inc), len(blk)))
        print(f"  {B.name:24s} |T|,|T*|,|inc|,|blk| for n=1..{nmax}: {counts}")


def tr_E(B, sig, s):
    r, comps = s
    out = []
    for bprime, classes in comps:
        lab = {HOLE: HOLE}
        ncl = []
        for W, rt in classes:
            W2 = frozenset(sig[v] for v in W)
            lab[W] = W2
            ncl.append((W2, tr_rooted(B, sig, rt)))
        out.append((B.tr(_Map(lab), bprime), frozenset(ncl)))
    return (sig[r], frozenset(out))


def incidence_map(B, t, x, S):
    W, bl = branch(t, x, S)
    rooted = (x, bl)
    # the other side: block S with hole at x, branches at its other vertices
    lab = {x: HOLE}
    classes = []
    for y in S - {x}:
        Wy, bly = branch(t, y, S)
        lab[y] = Wy
        classes.append((Wy, (y, bly)))
    b = dict(t)[S] if False else next(bb for SS, bb in t if SS == S)
    return (rooted, (B.tr(_Map(lab), b), frozenset(classes)))


def block_map(B, t, S):
    lab = {}
    classes = []
    for y in S:
        Wy, bly = branch(t, y, S)
        lab[y] = Wy
        classes.append((Wy, (y, bly)))
    b = next(bb for SS, bb in t if SS == S)
    return (B.tr(_Map(lab), b), frozenset(classes))


def centre(t, U=None):
    """centre of the incidence tree by simultaneous leaf stripping; returns
    the list of central nodes (one or two)."""
    if not t:
        V = U
        return [("v", next(iter(V)))]
    nodes = set(("v", x) for x in verts(t)) | set(("b", S) for S, _ in t)
    nb = {v: set() for v in nodes}
    for S, _ in t:
        for x in S:
            nb[("v", x)].add(("b", S))
            nb[("b", S)].add(("v", x))
    alive = set(nodes)
    while len(alive) > 2:
        leaves = [v for v in alive if len(nb[v] & alive) <= 1]
        alive -= set(leaves)
    return sorted(alive, key=repr)


def dist_from(t, c):
    nb = {}
    for S, _ in t:
        for x in S:
            nb.setdefault(("v", x), set()).add(("b", S))
            nb.setdefault(("b", S), set()).add(("v", x))
    d = {c: 0}
    q = [c]
    while q:
        v = q.pop(0)
        for w in nb.get(v, ()):
            if w not in d:
                d[w] = d[v] + 1
                q.append(w)
    return d


FAR = True  # mutation hook


def dissym(B, side):
    kind, z = side
    if kind == "T":
        t = z
        cs = centre(t, U={0}) if t else [("v", 0)]
        check(len(cs) == 1, "centre is a single node")
        c = cs[0]
        if c[0] == "v":
            return ("pt", (c[1], t))
        return ("blk", (t, c[1]))
    t, (x, S) = z
    c = centre(t)[0]
    d = dist_from(t, c)
    vx, vS = ("v", x), ("b", S)
    far = vx if d[vx] > d[vS] else vS
    if not FAR:
        far = vS if far == vx else vx
    if far[0] == "v":
        return ("pt", (x, t))
    return ("blk", (t, S))


def tr_side(B, sig, s):
    kind, z = s
    if kind == "pt":
        return ("pt", tr_rooted(B, sig, z))
    t, S = z
    return ("blk", (tr_beta(B, sig, t), frozenset(sig[v] for v in S)))


# ---------------------------------------------------------------- B: union map
def union(t):
    g = set()
    for _, b in t:
        g |= b
    return frozenset(g)


def section_B():
    print("== B: union map T_B -> graphs for B inside connected graphs")
    for B in CLASSES:
        if not B.graph:
            continue
        nmax = 6 if B.name not in ("connected", "Blk+P3", "Blk", "odd-order blocks", "P3") else 5
        if B.name in ("Blk", "P3"):
            nmax = 6
        first_noninj = None
        onto_all = True
        image_ok = True
        for n in range(1, nmax + 1):
            U = list(range(n))
            Tn = block_trees(B, U) if not (B is BLK and n == 6) else None
            conn = [g for g in all_graphs(U) if connected(U, g)]
            if Tn is None:
                # n = 6 for Blk: build T from graphs by brute-force blocks, check union inverts
                Tn = [blocks_of(U, g) if n > 1 else frozenset() for g in conn]
                check(all(incidence_connected(frozenset(U), t) and sum(len(S) - 1 for S, _ in t) == n - 1 for t in Tn),
                      "Blk n=6: brute-force blocks form a block tree")
                check(all(is_block(S, b) for t in Tn for S, b in t), "Blk n=6: classes are blocks")
            imgs = [union(t) for t in Tn]
            inj = len(set(imgs)) == len(imgs)
            if not inj and first_noninj is None:
                first_noninj = n
            # predicted image when injective: connected graphs all of whose blocks lie in B
            pred = set(g for g in conn if n == 1 or all(bb in set(B.gen(S)) for S, bb in blocks_of(U, g)))
            if B.in_blk:
                image_ok &= set(imgs) == pred
                # inverse: blocks_of
                for t, g in zip(Tn, imgs):
                    check(n == 1 or blocks_of(U, g) == t, f"{B.name} n={n}: blocks invert union")
            onto_all &= set(imgs) >= set(conn)
            check(all(connected(U, g) for g in imgs), "union is connected")
            if n <= 5:
                for p in perms(n):
                    sig = dict(enumerate(p))
                    for t in Tn[:30]:
                        check(union(tr_beta(B, sig, t)) == tg(sig, union(t)), "union natural")
        inj_pred = bool(B.in_blk)
        check((first_noninj is None) == inj_pred, f"{B.name}: injectivity prediction")
        check(onto_all == bool(B.has_blk), f"{B.name}: surjectivity prediction")
        check(image_ok, f"{B.name}: image prediction")
        print(f"  {B.name:24s} injective to n={nmax}: {first_noninj is None} (first failure n={first_noninj});"
              f" onto connected graphs: {onto_all}; predicted ({inj_pred}, {bool(B.has_blk)})")
    # two-copy witness: g separable with cut vertex v = g1 u_v g2; h = g u_v g~
    for name, g1, g2 in [("P3", {(0, 1)}, {(0, 2)}),
                         ("paw", {(0, 1), (1, 2), (0, 2)}, {(0, 3)}),
                         ("bowtie", {(0, 1), (1, 2), (0, 2)}, {(0, 3), (3, 4), (0, 4)}),
                         ("C4+tail", {(0, 1), (1, 2), (2, 3), (0, 3)}, {(0, 4), (4, 5)})]:
        g1 = frozenset(frozenset(e) for e in g1)
        g2 = frozenset(frozenset(e) for e in g2)
        V1 = frozenset().union(*g1)
        V2 = frozenset().union(*g2)
        check(V1 & V2 == {0}, "g1, g2 meet at the cut vertex 0")
        off = 100
        cp = lambda h: frozenset(frozenset(v if v == 0 else v + off for v in e) for e in h)
        G1, G2 = cp(g1), cp(g2)
        A = g1 | g2
        Bv = G1 | G2
        C1 = g1 | G2
        C2 = G1 | g2
        h = A | Bv
        VA, VB, VC1, VC2 = (frozenset().union(*x) for x in (A, Bv, C1, C2))
        Uh = VA | VB
        groupings = [frozenset([(VA, A), (VB, Bv)]), frozenset([(VC1, C1), (VC2, C2)])]
        ok = groupings[0] != groupings[1]
        for gr in groupings:
            ok &= union(gr) == h and incidence_connected(Uh, gr) and sum(len(S) - 1 for S, _ in gr) == len(Uh) - 1
            for S, b in gr:
                # each member is a relabelled copy of g = g1 u g2
                ok &= iso_graph(S, b, VA, A)
        check(ok, f"two-copy witness for {name}")
        check(not is_block(VA, A), f"{name} is separable")
    print("  two-copy witnesses (P3, paw, bowtie, C4+tail): two distinct groupings of one graph, each part a copy of g")


def iso_graph(S1, g1, S2, g2):
    if len(S1) != len(S2) or len(g1) != len(g2):
        return False
    S1 = sorted(S1)
    for p in itertools.permutations(sorted(S2)):
        sig = dict(zip(S1, p))
        if tg(sig, g1) == g2:
            return True
    return False


# ---------------------------------------------------------------- C: cycle indices
NMAX = 7


def partitions(n, maxp=None):
    if maxp is None:
        maxp = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxp), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def zee(lam):
    c = Counter(lam)
    z = 1
    for k, m in c.items():
        z *= k ** m * factorial(m)
    return z


def perm_of_type(lam):
    p = []
    i = 0
    for k in lam:
        cyc = list(range(i, i + k))
        p += cyc[1:] + cyc[:1]
        i += k
    return tuple(p)


class SF:
    """symmetric function in power sums, truncated at degree NMAX:
    dict sorted-partition-tuple -> Fraction."""

    def __init__(self, d=None):
        self.d = {k: Fraction(v) for k, v in (d or {}).items() if v != 0 and sum(k) <= NMAX}

    def __add__(self, o):
        d = dict(self.d)
        for k, v in o.d.items():
            d[k] = d.get(k, 0) + v
        return SF(d)

    def __neg__(self):
        return SF({k: -v for k, v in self.d.items()})

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        if not isinstance(o, SF):
            return SF({k: v * o for k, v in self.d.items()})
        d = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                if sum(k1) + sum(k2) > NMAX:
                    continue
                k = tuple(sorted(k1 + k2, reverse=True))
                d[k] = d.get(k, 0) + v1 * v2
        return SF(d)

    __rmul__ = __mul__

    def deg(self, n):
        return SF({k: v for k, v in self.d.items() if sum(k) == n})

    def low(self):
        return min((sum(k) for k in self.d), default=None)

    def __eq__(self, o):
        return (self - o).d == {}

    def scale(self, m):
        """p_i -> p_{m i}"""
        return SF({tuple(m * i for i in k): v for k, v in self.d.items()})

    def dp1(self):
        d = {}
        for k, v in self.d.items():
            c = k.count(1)
            if c:
                l = list(k)
                l.remove(1)
                kk = tuple(l)
                d[kk] = d.get(kk, 0) + v * c
        return SF(d)

    def labelled(self):
        return [self.deg(n).d.get((1,) * n, Fraction(0)) * factorial(n) for n in range(NMAX + 1)]

    def types(self):
        out = [Fraction(0)] * (NMAX + 1)
        for k, v in self.d.items():
            out[sum(k)] += v
        return out


ONE = SF({(): 1})
P1 = SF({(1,): 1})


def p(k):
    return SF({(k,): 1})


def sf_pow(f, m):
    r = ONE
    for _ in range(m):
        r = r * f
    return r


def sf_exp(f):
    # f has zero constant term
    r = ONE
    term = ONE
    for m in range(1, NMAX + 1):
        term = term * f * Fraction(1, m)
        r = r + term
    return r


def sf_log1p(f):
    # log(1 + f), f zero constant term
    r = SF()
    term = ONE
    for m in range(1, NMAX + 1):
        term = term * f
        r = r + term * Fraction((-1) ** (m + 1), m)
    return r


def pleth(f, g):
    """f o g (plethysm), g with zero constant term."""
    cache = {}
    r = SF()
    for k, v in f.d.items():
        t = ONE
        for i in k:
            if i not in cache:
                cache[i] = g.scale(i)
            t = t * cache[i]
        r = r + t * v
    return r


def mobius(k):
    m, x, q = 1, k, 2
    while q * q <= x:
        if x % q == 0:
            x //= q
            if x % q == 0:
                return 0
            m = -m
        q += 1
    if x > 1:
        m = -m
    return m


def E_of(f):
    """Z_{E}(f) = exp(sum_k f(p_k)/k)"""
    s = SF()
    for k in range(1, NMAX + 1):
        s = s + f.scale(k) * Fraction(1, k)
    return sf_exp(s)


def Log_E(F):
    """the Y with E(Y) = F, F(0) = 1: Y = sum_k mu(k)/k (log F)(p_k)."""
    L = sf_log1p(F - ONE)
    r = SF()
    for k in range(1, NMAX + 1):
        if mobius(k):
            r = r + L.scale(k) * Fraction(mobius(k), k)
    return r


def comp_inverse(F, iters=None):
    """Q with F o Q = p1, F = p1 + higher."""
    H = F - P1
    Q = P1
    for _ in range(iters if iters is not None else NMAX):
        Q = P1 - pleth(H, Q)
    return Q


def div_p1(f):
    d = {}
    for k, v in f.d.items():
        l = list(k)
        assert 1 in l
        l.remove(1)
        d[tuple(l)] = v
    return SF(d)


def edge_orbits(perm, n):
    seen = set()
    orb = 0
    for e in itertools.combinations(range(n), 2):
        e = frozenset(e)
        if e in seen:
            continue
        orb += 1
        x = e
        while x not in seen:
            seen.add(x)
            x = frozenset(perm[v] for v in x)
    return orb


def Z_graphs():
    d = {}
    for n in range(NMAX + 1):
        for lam in partitions(n):
            d[lam] = Fraction(2 ** edge_orbits(perm_of_type(lam), n), zee(lam))
    return SF(d)


def graph_from_mask(n, m, E):
    return [E[i] for i in range(len(E)) if m >> i & 1]


def bitgraph_is_block(n, nbr, removed=0):
    pass


def fixed_blocks_count(lam):
    """number of blocks on range(n) fixed by the permutation of type lam:
    enumerate unions of edge orbits, test with bitmask code."""
    n = sum(lam)
    perm = perm_of_type(lam)
    if n < 2:
        return 0
    orbits = []
    seen = set()
    for e in itertools.combinations(range(n), 2):
        if e in seen:
            continue
        o = []
        x = e
        while x not in seen:
            seen.add(x)
            o.append(x)
            x = tuple(sorted((perm[x[0]], perm[x[1]])))
        orbits.append(o)
    cnt = 0
    full = (1 << n) - 1
    for m in range(1 << len(orbits)):
        nbr = [0] * n
        for i in range(len(orbits)):
            if m >> i & 1:
                for a, b in orbits[i]:
                    nbr[a] |= 1 << b
                    nbr[b] |= 1 << a
        if bm_block(n, nbr, full):
            cnt += 1
    return cnt


def bm_conn(n, nbr, mask):
    if mask == 0:
        return True
    start = mask & -mask
    seen = start
    frontier = start
    while frontier:
        new = 0
        f = frontier
        while f:
            low = f & -f
            v = low.bit_length() - 1
            new |= nbr[v]
            f ^= low
        new &= mask & ~seen
        seen |= new
        frontier = new
    return seen == mask


def bm_block(n, nbr, full):
    if n == 2:
        return nbr[0] == 2
    if not bm_conn(n, nbr, full):
        return False
    for v in range(n):
        if not bm_conn(n, nbr, full & ~(1 << v)):
            return False
    return True


def Z_from_fix(fixfun, nmax):
    d = {}
    for n in range(nmax + 1):
        for lam in partitions(n):
            d[lam] = Fraction(fixfun(lam), zee(lam))
    return SF(d)


def Z_of_class(B, nmax):
    def fx(lam):
        n = sum(lam)
        if n < 2:
            return 0
        perm = perm_of_type(lam)
        sig = dict(enumerate(perm))
        bs = B.gen(frozenset(range(n)))
        return sum(1 for b in bs if B.tr(sig, b) == b)
    return Z_from_fix(fx, nmax)


def Z_T_from_B(ZB):
    """T* = X.E(B'(T*)) by iteration; T = T* + B(T*) - T*.B'(T*)."""
    Bp = ZB.dp1()
    Ts = P1
    for _ in range(NMAX + 1):
        Ts = P1 * E_of(pleth(Bp, Ts))
    T = Ts + pleth(ZB, Ts) - Ts * pleth(Bp, Ts)
    return Ts, T


def section_C():
    global NMAX
    print(f"== C: cycle indices (degree <= {NMAX})")
    # formulas vs enumeration for every class at small degree
    keep = NMAX
    NMAX = 5
    for B in CLASSES:
        ZB = Z_of_class(B, 5)
        Ts, T = Z_T_from_B(ZB)
        # enumerated fixed points of T_B and T_B^*
        trees = {n: block_trees(B, range(n)) for n in range(1, 6)}

        def fixT(lam):
            n = sum(lam)
            if n == 0:
                return 0
            sig = dict(enumerate(perm_of_type(lam)))
            return sum(1 for t in trees[n] if tr_beta(B, sig, t) == t)

        def fixTs(lam):
            n = sum(lam)
            if n == 0:
                return 0
            sig = dict(enumerate(perm_of_type(lam)))
            return sum(1 for t in trees[n] for r in range(n) if sig[r] == r and tr_beta(B, sig, t) == t)
        check(Z_from_fix(fixT, 5) == T, f"{B.name}: Z_T by dissymmetry")
        check(Z_from_fix(fixTs, 5) == Ts, f"{B.name}: Z_T* by recursion")
        check(Ts == P1 * T.dp1(), f"{B.name}: Z_T* = p1 dZ_T/dp1")
    NMAX = keep
    # recovery of blocks from connected graphs
    ZG = Z_graphs()
    ZC = Log_E(ZG)
    ZCs = P1 * ZC.dp1()
    Q = comp_inverse(ZCs)
    check(pleth(ZCs, Q) == P1, "Q is the plethystic inverse of Z_{C*}")
    check(pleth(Q, ZCs) == P1, "Q is a two-sided inverse")
    Y = Log_E(div_p1(ZCs))
    ZBp = pleth(Y, Q)
    ZB = pleth(ZC, Q) - P1 + P1 * ZBp
    # the derivative lowers degree by one: compare below the truncation degree
    for n in range(NMAX):
        check(ZB.dp1().deg(n) == ZBp.deg(n), f"derivative of recovered Z_B is the recovered Z_B' in degree {n}")
    import time
    t0 = time.time()
    Zbrute = Z_from_fix(fixed_blocks_count, NMAX)
    check(ZB == Zbrute, "Z_Blk by inversion = brute force")
    for n in range(NMAX + 1):
        check(ZB.deg(n) == Zbrute.deg(n), f"Z_Blk degree {n}")
    # and back: blocks generate connected graphs
    Ts, T = Z_T_from_B(Zbrute)
    check(T == ZC, "Z_C rebuilt from brute-force Z_Blk by recursion and dissymmetry")
    check(E_of(T) == ZG, "E(T_Blk) = graphs at cycle-index level")
    print("  labelled blocks n=0..%d: %s" % (NMAX, [int(x) for x in ZB.labelled()]))
    print("  unlabelled blocks n=0..%d: %s" % (NMAX, [int(x) for x in ZB.types()]))
    print("  labelled connected graphs: %s" % [int(x) for x in ZC.labelled()])
    print("  brute-force blocks cycle index to degree %d in %.1fs" % (NMAX, time.time() - t0))
    return ZG, ZC, Zbrute


# ---------------------------------------------------------------- D: derivative obstruction
def section_D():
    print("== D: X^2 and 2E_2: equal derivatives, rooted trees isomorphic, trees not")
    X2 = next(B for B in CLASSES if B.name.startswith("X^2"))
    E2c = next(B for B in CLASSES if B.name.startswith("2E_2"))
    global NMAX
    keep = NMAX
    NMAX = 6
    Za, Zb = Z_of_class(X2, 6), Z_of_class(E2c, 6)
    check(Za.dp1() == Zb.dp1(), "Z_{X^2}' = Z_{2E_2}'")
    check(not (Za == Zb), "Z_{X^2} != Z_{2E_2}")
    Tsa, Ta = Z_T_from_B(Za)
    Tsb, Tb = Z_T_from_B(Zb)
    check(Tsa == Tsb, "rooted block trees have equal cycle index")
    check(not (Ta == Tb), "unrooted block trees differ")
    check(Ta - Tb == pleth(Za - Zb, Tsa), "Z_{T_B} - Z_{T_B~} = (Z_B - Z_B~) o Z_{T*}")
    check((Ta - Tb) == -(Tsa.scale(2)), "difference is -Z_{T*}(p2, p4, ...)")
    check(Ta.labelled() == Tb.labelled(), "same labelled counts")
    print("  types of oriented trees:     ", [int(x) for x in Ta.types()])
    print("  types of 2-edge-coloured trees:", [int(x) for x in Tb.types()])
    NMAX = keep
    # explicit natural iso of rooted structures: arc pointing away from the root -> colour 0
    for n in range(1, 6):
        Ta_n = block_trees(X2, range(n))
        Tb_n = set(block_trees(E2c, range(n)))
        img = []
        for t in Ta_n:
            for r in range(n):
                img.append((r, orient_to_colour(t, r)))
        check(len(set(img)) == len(img) and set(img) == set((r, t) for t in Tb_n for r in range(n)),
              f"n={n}: orientation-to-colour is a bijection of rooted trees")
        for pm in perms(n):
            sig = dict(enumerate(pm))
            for t in Ta_n[:20]:
                r = 0
                lhs = orient_to_colour(tr_beta(X2, sig, t), sig[r])
                rhs = tr_beta(E2c, sig, orient_to_colour(t, r))
                check(lhs == rhs, "orientation-to-colour natural")


def orient_to_colour(t, r):
    # distance from r in the tree
    d = {r: 0}
    q = [r]
    edges = [b for _, b in t]
    while q:
        v = q.pop(0)
        for a, b in edges:
            for x, y in ((a, b), (b, a)):
                if x == v and y not in d:
                    d[y] = d[v] + 1
                    q.append(y)
    out = set()
    for S, (a, b) in t:
        out.add((S, (0 if d[b] > d[a] else 1, S)))
    return frozenset(out)


# ---------------------------------------------------------------- M: mutations
def section_M(ZG, ZC, Zbrute):
    global FAR, NMAX
    print("== M: mutations")
    det = []
    # M1: dissymmetry maps an incidence to the nearer endpoint
    FAR = False
    B = CLASSES[1]
    T4 = block_trees(B, range(4))
    left = [("T", t) for t in T4] + [("inc", (t, (x, S))) for t in T4 for S, _ in t for x in S]
    phi = [dissym_silent(B, s) for s in left]
    det.append(("M1 nearer endpoint", len(set(phi)) != len(phi)))
    FAR = True
    # M2: drop the incidence term of the dissymmetry
    Ts, T = Z_T_from_B(Zbrute)
    bad = Ts + pleth(Zbrute, Ts)
    det.append(("M2 dissymmetry without incidence term", not (bad == ZC)))
    # M3: recover T from T* alone (antiderivative in p1)
    anti = SF({tuple(sorted(k + (1,), reverse=True)): v / (k.count(1) + 1) for k, v in div_p1(Ts).d.items()})
    det.append(("M3 T from T* by p1-antiderivative", not (anti == ZC)))
    # M4: plethystic inverse one iteration short
    ZCs = P1 * ZC.dp1()
    Qs = comp_inverse(ZCs, iters=NMAX - 2)
    Y = Log_E(div_p1(ZCs))
    ZBp = pleth(Y, Qs)
    ZBbad = pleth(ZC, Qs) - P1 + P1 * ZBp
    det.append(("M4 truncated inverse", not (ZBbad == Zbrute)))
    # M5: B' alone: integrate Z_{B'} in p1 instead of dissymmetry
    Q = comp_inverse(ZCs)
    ZBp = pleth(Y, Q)
    integ = SF({tuple(sorted(k + (1,), reverse=True)): v / (k.count(1) + 1) for k, v in ZBp.d.items()})
    det.append(("M5 Z_B as p1-antiderivative of Z_B'", not (integ == Zbrute)))
    # M6: declare P3 inside Blk: the union-map prediction fails
    P3 = next(B for B in CLASSES if B.name == "P3")
    U = range(5)
    imgs = [union(t) for t in block_trees(P3, U)]
    det.append(("M6 P3 claimed injective", len(set(imgs)) != len(imgs)))
    for name, d in det:
        check(d, f"mutation not detected: {name}")
        print(f"  {name}: {'detected' if d else 'NOT DETECTED'}")


def dissym_silent(B, side):
    global CHECKS
    c = CHECKS
    r = dissym(B, side)
    return r


def main():
    section_A()
    section_B()
    ZG, ZC, Zb = section_C()
    section_D()
    section_M(ZG, ZC, Zb)
    print(f"checks: {CHECKS}, failures: {FAILS}")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
