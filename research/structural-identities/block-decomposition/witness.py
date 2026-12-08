#!/usr/bin/env python3
"""Witness for library/laws/block-decomposition.md (standard library only).

W1  rooted cut  K_B^. ~= X.E(B'(K_B^.))  : explicit map, inverse, naturality
W2  dissymmetry K_B + K_B^flag ~= K_B^. + K_B^block (centre map), and the two
    cutting isomorphisms K^flag ~= K^. . B'(K^.), K^block ~= B(K^.)
W3  graphs: connected graph <-> its blocks (K_{B_G}); edge-union inverse
W4  series: labelled formula, cycle-index fixed points, type counts
W5  mutations that must be detected
Run:  python3 witness.py [--quick]
"""
import sys
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial
from collections import Counter

QUICK = "--quick" in sys.argv
CHECKS = 0
FAILS = 0


def check(cond, msg):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        if FAILS <= 20:
            print("FAIL:", msg)


# ---------------------------------------------------------------- transport
def sub(obj, m):
    """Replace atoms (or whole sub-objects that are keys of m) recursively."""
    try:
        if obj in m:
            return m[obj]
    except TypeError:
        pass
    if isinstance(obj, tuple):
        return tuple(sub(x, m) for x in obj)
    if isinstance(obj, frozenset):
        return frozenset(sub(x, m) for x in obj)
    return obj


def key(x):
    return repr(sorted(x, key=repr)) if isinstance(x, frozenset) else repr(x)


# ---------------------------------------------------------------- block species
# A block species: gen(k) -> list of structures on range(k) (data objects whose
# atoms are 0..k-1); structures on any finite set of atoms by relabelling.
def is_2conn(k, edges):
    adj = {i: set() for i in range(k)}
    for e in edges:
        a, b = tuple(e)
        adj[a].add(b)
        adj[b].add(a)

    def connected(vs):
        vs = set(vs)
        if not vs:
            return True
        start = next(iter(vs))
        seen = {start}
        st = [start]
        while st:
            x = st.pop()
            for y in adj[x]:
                if y in vs and y not in seen:
                    seen.add(y)
                    st.append(y)
        return seen == vs

    if not connected(range(k)):
        return False
    return all(connected(set(range(k)) - {v}) for v in range(k))


def all_graphs(k):
    pairs = [frozenset(p) for p in combinations(range(k), 2)]
    for mask in range(1 << len(pairs)):
        yield frozenset(pairs[i] for i in range(len(pairs)) if mask >> i & 1)


class BSpecies:
    def __init__(self, name, gen):
        self.name = name
        self._gen = gen
        self._cache = {}

    def base(self, k):
        if k not in self._cache:
            self._cache[k] = [] if k < 2 else list(self._gen(k))
        return self._cache[k]

    def on(self, elems):
        """B-structures on a set of atoms: list of (frozenset(elems), data)."""
        el = sorted(elems, key=key)
        m = dict(enumerate(el))
        S = frozenset(el)
        return [(S, sub(d, m)) for d in self.base(len(el))]


def gen_E2(k):
    return [None] if k == 2 else []


def gen_Ege2(k):
    return [None]


def gen_E3(k):
    return [None] if k == 3 else []


def gen_cactus(k):  # E2 + polygons (undirected cycles on >= 3 points)
    if k == 2:
        return [None]
    out = set()
    for p in permutations(range(1, k)):
        if p[0] < p[-1]:
            cyc = (0,) + p
            out.add(frozenset(frozenset((cyc[i], cyc[(i + 1) % k])) for i in range(k)))
    return sorted(out, key=key)


def gen_L(k):
    return list(permutations(range(k)))


def gen_BG(k):
    if k == 2:
        return [frozenset([frozenset((0, 1))])]
    return [g for g in all_graphs(k) if is_2conn(k, g)]


# ---------------------------------------------------------------- K_B
def set_partitions(items):
    items = list(items)
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


class KB:
    def __init__(self, B):
        self.B = B
        self._base = {}

    def base(self, n):
        """K_B[range(n)] enumerated directly: sets of blocks with tree incidence."""
        if n in self._base:
            return self._base[n]
        U = list(range(n))
        subsets = [frozenset(c) for k in range(2, n + 1) for c in combinations(U, k)
                   if self.B.base(k)]
        cols = []

        def rec(i, budget, chosen):
            if budget == 0:
                cols.append(list(chosen))
                return
            for j in range(i, len(subsets)):
                s = subsets[j]
                if len(s) - 1 <= budget:
                    chosen.append(s)
                    rec(j + 1, budget - len(s) + 1, chosen)
                    chosen.pop()

        out = []
        if n == 0:
            self._base[n] = []
            return []
        rec(0, n - 1, [])
        for col in cols:
            par = list(range(n))

            def find(x):
                while par[x] != x:
                    par[x] = par[par[x]]
                    x = par[x]
                return x

            for S in col:
                l = list(S)
                for y in l[1:]:
                    par[find(y)] = find(l[0])
            if len({find(x) for x in U}) != 1:
                continue
            choices = [self.B.on(S) for S in col]
            for pick in product(*choices):
                out.append(frozenset(pick))
        self._base[n] = out
        return out

    def on(self, U):
        el = sorted(U)
        m = dict(enumerate(el))
        return [sub(s, m) for s in self.base(len(el))]


def vertex_set(beta, root=None):
    vs = set()
    for S, _ in beta:
        vs |= S
    if root is not None:
        vs.add(root)
    return frozenset(vs)


def incidence(beta, U):
    adj = {("v", x): [] for x in U}
    for b in beta:
        adj[("b", b)] = []
        for x in b[0]:
            adj[("b", b)].append(("v", x))
            adj[("v", x)].append(("b", b))
    return adj


def branch(beta, w, avoid):
    """Vertices and blocks reachable from vertex w without using block `avoid`."""
    vs, bs = {w}, set()
    st = [w]
    while st:
        x = st.pop()
        for b in beta:
            if b != avoid and x in b[0] and b not in bs:
                bs.add(b)
                for y in b[0]:
                    if y not in vs:
                        vs.add(y)
                        st.append(y)
    return frozenset(vs), frozenset(bs)


# ---- Theorem 1: rooted cut
def cut_rooted(r, beta):
    groups = []
    for b in beta:
        S, data = b
        if r not in S:
            continue
        m = {r: "*"}
        Rs = []
        for w in S - {r}:
            vs, bs = branch(beta, w, b)
            m[w] = vs
            Rs.append((w, bs))
        groups.append(((frozenset(m[x] for x in S), sub(data, m)), frozenset(Rs)))
    return (r, frozenset(groups))


def glue_rooted(r, groups):
    beta = set()
    for (Sset, data), Rs in groups:
        m = {"*": r}
        for (w, bs) in Rs:
            m[vertex_set(bs, w)] = w
            beta |= bs
        beta.add((frozenset(m[x] for x in Sset), sub(data, m)))
    return (r, frozenset(beta))


def rooted_on(K, U):
    return [(w, s) for s in K.on(U) for w in U]


def Bprime_R_on(K, W):
    """B'(R)-structures on W: partition into classes, R on each, B' on the set of classes."""
    out = []
    for P in set_partitions(sorted(W)):
        classes = [frozenset(c) for c in P]
        Bs = K.B.on(classes + ["*"])
        if not Bs:
            continue
        Rch = [rooted_on(K, c) for c in classes]
        for Rpick in product(*Rch):
            for Bstr in Bs:
                out.append((Bstr, frozenset(Rpick)))
    return out


def XEBpR_on(K, U):
    """X.E(B'(R)) on U, R = K^., enumerated independently of cut_rooted."""
    out = []
    for r in U:
        rest = sorted(set(U) - {r})
        for Q in set_partitions(rest):  # E-level: groups of points
            opts = [Bprime_R_on(K, g) for g in Q]
            for pick in product(*opts):
                out.append((r, frozenset(pick)))
    return out


def B_R_on(K, U):
    out = []
    for P in set_partitions(sorted(U)):
        classes = [frozenset(c) for c in P]
        Bs = K.B.on(classes)
        if not Bs:
            continue
        for Rpick in product(*[rooted_on(K, c) for c in classes]):
            for Bstr in Bs:
                out.append((Bstr, frozenset(Rpick)))
    return out


def R_times_BpR_on(K, U):
    out = []
    U = sorted(U)
    for k in range(1, len(U) + 1):
        for V in combinations(U, k):
            W = frozenset(U) - frozenset(V)
            if not W:
                continue
            for a in rooted_on(K, V):
                for b in Bprime_R_on(K, W):
                    out.append((a, b))
    return out


# ---- Theorem 2: centre map
def centre_data(beta, U):
    adj = incidence(beta, U)
    nodes = list(adj)

    def bfs(s):
        d = {s: 0}
        q = [s]
        for x in q:
            for y in adj[x]:
                if y not in d:
                    d[y] = d[x] + 1
                    q.append(y)
        return d

    ecc = {x: max(bfs(x).values()) for x in nodes}
    e = min(ecc.values())
    cs = [x for x in nodes if ecc[x] == e]
    return cs, bfs(cs[0]) if len(cs) == 1 else None, adj


def dissym(item, U, mutate=False):
    if item[0] == "K":
        beta = item[1]
        cs, d, adj = centre_data(beta, U)
        c = cs[0]
        return ("V", c[1], beta) if c[0] == "v" else ("B", c[1], beta)
    _, v, b, beta = item
    cs, d, adj = centre_data(beta, U)
    if mutate or d[("b", b)] < d[("v", v)]:
        return ("V", v, beta)
    return ("B", b, beta)


def dissym_inv(item, U):
    kind, x, beta = item
    cs, d, adj = centre_data(beta, U)
    node = ("v", x) if kind == "V" else ("b", x)
    if node == cs[0]:
        return ("K", beta)
    parent = [y for y in adj[node] if d[y] == d[node] - 1][0]
    if kind == "V":
        return ("F", x, parent[1], beta)
    return ("F", parent[1], x, beta)


def cut_flag(v, b, beta):
    vs, bs = branch(beta, v, b)
    left = (v, bs)
    S, data = b
    m = {v: "*"}
    Rs = []
    for w in S - {v}:
        wv, wb = branch(beta, w, b)
        m[w] = wv
        Rs.append((w, wb))
    return (left, ((frozenset(m[x] for x in S), sub(data, m)), frozenset(Rs)))


def cut_block(b, beta):
    S, data = b
    m, Rs = {}, []
    for w in S:
        wv, wb = branch(beta, w, b)
        m[w] = wv
        Rs.append((w, wb))
    return ((frozenset(m[x] for x in S), sub(data, m)), frozenset(Rs))


def tr_perm(obj, sigma):
    return sub(obj, sigma)


def generators(n):
    gens = []
    if n >= 2:
        t = {i: i for i in range(n)}
        t[0], t[1] = 1, 0
        gens.append(t)
        gens.append({i: (i + 1) % n for i in range(n)})
    return gens


# ---------------------------------------------------------------- W1, W2
def run_structural(B, N):
    K = KB(B)
    for n in range(1, N + 1):
        U = list(range(n))
        Kn = K.base(n)
        gens = generators(n)
        # W1
        src = [(r, s) for s in Kn for r in U]
        tgt = set(XEBpR_on(K, U))
        imgs = [cut_rooted(r, s) for (r, s) in src]
        check(len(set(imgs)) == len(src), f"{B.name} n={n} cut_rooted injective")
        check(set(imgs) == tgt, f"{B.name} n={n} cut_rooted onto X.E(B'(R)) ({len(set(imgs))} vs {len(tgt)})")
        for (r, s), im in zip(src, imgs):
            check(glue_rooted(*im) == (r, s), f"{B.name} glue o cut")
            for g in gens:
                check(cut_rooted(g[r], tr_perm(s, g)) == tr_perm(im, g), f"{B.name} cut natural")
        for t in tgt:
            check(cut_rooted(*glue_rooted(*t)) == t, f"{B.name} cut o glue")
        # W2
        flags = [("F", v, b, s) for s in Kn for b in s for v in b[0]]
        left = [("K", s) for s in Kn] + flags
        right = [("V", x, s) for s in Kn for x in U] + [("B", b, s) for s in Kn for b in s]
        for s in Kn:
            cs, _, _ = centre_data(s, U)
            check(len(cs) == 1, f"{B.name} unique centre node")
        im2 = [dissym(it, U) for it in left]
        check(len(set(im2)) == len(left) and set(im2) == set(right),
              f"{B.name} n={n} dissymmetry bijection")
        for it, im in zip(left, im2):
            check(dissym_inv(im, U) == it, f"{B.name} dissym inverse")
            for g in gens:
                check(dissym(tr_perm(it, g), U) == tr_perm(im, g), f"{B.name} dissym natural")
        # cutting isomorphisms
        cf = [cut_flag(v, b, s) for (_, v, b, s) in flags]
        tgtf = set(R_times_BpR_on(K, U))
        check(len(set(cf)) == len(cf) and set(cf) == tgtf, f"{B.name} n={n} K^flag = R.B'(R)")
        cb = [cut_block(b, s) for s in Kn for b in s]
        tgtb = set(B_R_on(K, U))
        check(len(set(cb)) == len(cb) and set(cb) == tgtb, f"{B.name} n={n} K^block = B(R)")
        for (_, v, b, s), im in zip(flags, cf):
            for g in gens:
                check(cut_flag(g[v], tr_perm(b, g), tr_perm(s, g)) == tr_perm(im, g), "flag cut natural")
        print(f"  {B.name:8s} n={n}: |K|={len(Kn)} |K.|={len(src)} flags={len(flags)} blocks={len(cb)}")
    return K


# ---------------------------------------------------------------- W3 graphs
def blocks_of(n, edges, mutate=False):
    """Maximal S (|S|>=2) with g[S] connected and without cut vertex (by definition)."""
    def induced(S):
        idx = {x: i for i, x in enumerate(sorted(S))}
        return [frozenset(idx[x] for x in e) for e in edges if e <= S]

    good = []
    for k in range(2, n + 1):
        for S in combinations(range(n), k):
            S = frozenset(S)
            ie = induced(S)
            if mutate:
                ok = two_edge_connected(len(S), ie) or (k == 2 and len(ie) == 1)
            else:
                ok = (k == 2 and len(ie) == 1) or (k >= 3 and is_2conn(k, ie))
            if ok:
                good.append(S)
    maximal = [S for S in good if not any(S < T for T in good)]
    return frozenset((S, frozenset(e for e in edges if e <= S)) for S in maximal)


def two_edge_connected(k, edges):
    if not is_connected(k, edges):
        return False
    return all(is_connected(k, [f for f in edges if f != e]) for e in edges)


def is_connected(k, edges):
    if k == 0:
        return False
    adj = {i: set() for i in range(k)}
    for e in edges:
        a, b = tuple(e)
        adj[a].add(b)
        adj[b].add(a)
    seen = {0}
    st = [0]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                st.append(y)
    return len(seen) == k


def run_graphs(KG, N, mutate=False):
    bad = 0
    for n in range(1, N + 1):
        Kset = set(KG.base(n))
        conn = 0
        images = set()
        for g in all_graphs(n):
            if not is_connected(n, g):
                continue
            conn += 1
            bl = blocks_of(n, g, mutate)
            beta = frozenset(bl)
            ok_in = beta in Kset
            union = frozenset(e for (_, es) in beta for e in es)
            ok_inv = union == g
            if mutate:
                bad += (not ok_in) or (not ok_inv)
                continue
            check(ok_in, f"graph n={n} blocks form a K_BG structure")
            check(ok_inv, f"graph n={n} union of blocks = g")
            images.add(beta)
            for s in generators(n):
                gs = frozenset(tr_perm(e, s) for e in g)
                check(frozenset(blocks_of(n, gs)) == tr_perm(beta, s), "blocks natural")
        if not mutate:
            check(images == Kset, f"graph n={n} block map onto K_BG")
            print(f"  graphs n={n}: connected={conn} |K_BG|={len(Kset)}")
    return bad


# ---------------------------------------------------------------- W4 series
def partitions(n, maxp=None):
    if maxp is None:
        maxp = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, maxp), 0, -1):
        for rest in partitions(n - p, p):
            yield (p,) + rest


def zee(lam):
    c = Counter(lam)
    z = 1
    for k, m in c.items():
        z *= k ** m * factorial(m)
    return z


def perm_of(lam):
    sigma, i = {}, 0
    for p in lam:
        for j in range(p):
            sigma[i + j] = i + (j + 1) % p
        i += p
    return sigma


def pmul(A, B, N):
    C = {}
    for a, x in A.items():
        da = sum(a)
        for b, y in B.items():
            if da + sum(b) <= N:
                k = tuple(sorted(a + b, reverse=True))
                C[k] = C.get(k, 0) + x * y
    return {k: v for k, v in C.items() if v}


def padd(A, B, s=1):
    C = dict(A)
    for k, v in B.items():
        C[k] = C.get(k, 0) + s * v
    return {k: v for k, v in C.items() if v}


def pscale(A, k, N):
    return {tuple(p * k for p in lam): v for lam, v in A.items() if sum(lam) * k <= N}


def compose(G, F, N):
    """Plethysm G o F, F without constant term."""
    assert () not in F
    out = {}
    cache = {}
    for lam, c in G.items():
        if sum(lam) > N:
            continue
        term = {(): Fraction(1)}
        for p in lam:
            if p not in cache:
                cache[p] = pscale(F, p, N)
            term = pmul(term, cache[p], N)
        out = padd(out, {k: c * v for k, v in term.items()})
    return out


def dp1(G):
    out = {}
    for lam, c in G.items():
        m = lam.count(1)
        if m:
            l = list(lam)
            l.remove(1)
            k = tuple(l)
            out[k] = out.get(k, 0) + c * m
    return out


def Z_brute_B(B, N):
    Z = {}
    for k in range(2, N + 1):
        base = B.base(k)
        for lam in partitions(k):
            s = perm_of(lam)
            fix = sum(1 for d in base if sub(d, s) == d)
            if fix:
                Z[lam] = Fraction(fix, zee(lam))
    return Z


def Z_E(N):
    return {lam: Fraction(1, zee(lam)) for n in range(N + 1) for lam in partitions(n)}


def Z_formula(B, N, mutate=False):
    ZB = Z_brute_B(B, N)
    ZBp = dp1(ZB)
    inner = ZB if mutate == "B-for-Bprime" else ZBp
    ZE = Z_E(N)
    R = {(1,): Fraction(1)}
    for _ in range(N + 1):
        R = pmul({(1,): Fraction(1)}, compose(ZE, compose(inner, R, N), N), N)
    K = padd(R, compose(ZB, R, N))
    if mutate != "drop-flag-term":
        K = padd(K, pmul(R, compose(ZBp, R, N), N), -1)
    return K, R


def run_series(B, K, N, Nfix):
    Zk, Zr = Z_formula(B, N)
    lab = [Zk.get((1,) * n, 0) * factorial(n) for n in range(N + 1)]
    for n in range(1, N + 1):
        check(lab[n] == len(K.base(n)), f"{B.name} labelled n={n}: formula {lab[n]} vs {len(K.base(n))}")
    types = []
    for n in range(1, N + 1):
        types.append(sum(v for lam, v in Zk.items() if sum(lam) == n))
    for n in range(1, Nfix + 1):
        Kn = K.base(n)
        tot = Fraction(0)
        for lam in partitions(n):
            s = perm_of(lam)
            fix = sum(1 for x in Kn if tr_perm(x, s) == x)
            check(Fraction(fix) == zee(lam) * Zk.get(lam, 0), f"{B.name} fix n={n} {lam}: {fix} vs {zee(lam) * Zk.get(lam, 0)}")
            tot += Fraction(fix, zee(lam))
        check(tot == types[n - 1], f"{B.name} types n={n}")
    print(f"  {B.name:8s} labelled 1..{N}: {[int(x) for x in lab[1:]]}")
    print(f"  {B.name:8s} types    1..{N}: {[int(t) for t in types]}")
    return Zk


def zee_one(n):
    return factorial(n)


# ---------------------------------------------------------------- canonical-form type counts (independent)
def canon_graph(n, g):
    best = None
    for p in permutations(range(n)):
        m = dict(enumerate(p))
        h = tuple(sorted(tuple(sorted(m[x] for x in e)) for e in g))
        if best is None or h < best:
            best = h
    return best


def main():
    t_specs = [
        (BSpecies("E2", gen_E2), 6, 6),
        (BSpecies("E>=2", gen_Ege2), 6, 6),
        (BSpecies("E3", gen_E3), 7, 7),
        (BSpecies("cactus", gen_cactus), 6, 6),
        (BSpecies("L>=2", gen_L), 4 if QUICK else 5, 5),
        (BSpecies("BG", gen_BG), 4 if QUICK else 6, 6),
    ]
    print("W1/W2 structural maps")
    Ks = {}
    for B, Nstruct, Nser in t_specs:
        Nst = min(Nstruct, 5) if B.name in ("E3",) else Nstruct
        if QUICK:
            Nst = min(Nst, 4)
        Ks[B.name] = (B, run_structural(B, Nst), Nser)

    print("W3 graphs <-> blocks")
    KG = Ks["BG"][1]
    run_graphs(KG, 4 if QUICK else 6)

    print("W4 series")
    for name, (B, K, Nser) in Ks.items():
        N = min(Nser, 5) if QUICK else Nser
        run_series(B, K, N, min(N, 6))

    # trees: compare with dissymmetry-trees values and Cayley
    B = Ks["E2"][0]
    K = Ks["E2"][1]
    for n in range(1, 7):
        check(len(K.base(n)) == (n ** (n - 2) if n >= 2 else 1), f"Cayley n={n}")

    # connected graphs: type counts against canonical forms
    N_can = 5 if QUICK else 6
    Zk = Z_formula(Ks["BG"][0], N_can)[0]
    for n in range(1, N_can + 1):
        if n == 6 and not QUICK:
            # canonical forms at n = 6 are slow; use 5 random-free full check only up to 5
            continue
        reps = {canon_graph(n, g) for g in all_graphs(n) if is_connected(n, g)}
        tval = sum(v for lam, v in Zk.items() if sum(lam) == n)
        check(tval == len(reps), f"connected graph types n={n}: {tval} vs {len(reps)}")
    BGb = Ks["BG"][0]
    for k in range(2, 6):
        reps = {canon_graph(k, g) for g in BGb.base(k)}
        zb = Z_brute_B(BGb, k)
        tval = sum(v for lam, v in zb.items() if sum(lam) == k)
        check(tval == len(reps), f"block types k={k}")
    print("  block (2-connected + K2) types k=2..6:",
          [int(sum(v for lam, v in Z_brute_B(BGb, 6).items() if sum(lam) == k)) for k in range(2, 7)])

    # W4b: invert the equation: blocks from connected graphs (labelled)
    M = 5
    cnt = [len(KG.base(m)) if m >= 1 else 0 for m in range(M + 2)]
    cp = [Fraction(cnt[m + 1], factorial(m)) for m in range(M + 1)]  # egf of C'

    def smul(a, b):
        return [sum(a[i] * b[m - i] for i in range(m + 1)) for m in range(M + 1)]

    # log c'(x), c'(0) = 1
    u = [Fraction(0)] + cp[1:]
    logc = [Fraction(0)] * (M + 1)
    pw = [Fraction(1)] + [Fraction(0)] * M
    for j in range(1, M + 1):
        pw = smul(pw, u)
        logc = [logc[i] + Fraction((-1) ** (j + 1), j) * pw[i] for i in range(M + 1)]
    r = [Fraction(0)] + cp[:M]
    rpow = [[Fraction(1)] + [Fraction(0)] * M]
    for j in range(1, M + 1):
        rpow.append(smul(rpow[-1], r))
    beta = [Fraction(0)] * (M + 1)  # egf coefficients of B'
    for m in range(1, M + 1):
        acc = sum(beta[j] * rpow[j][m] for j in range(1, m))
        beta[m] = logc[m] - acc  # rpow[m][m] = 1
    derived = [beta[j] * factorial(j) for j in range(1, M + 1)]
    brute = [len(KG.B.base(j + 1)) for j in range(1, M + 1)]
    check(derived == brute, f"blocks from connected graphs {derived} vs {brute}")
    print("  labelled blocks k=2..6 from log C'(x) = B'(x C'(x)):", [int(d) for d in derived], "brute:", brute)

    # W4c: the derivative readings of the instance table (cycle indices, k <= 5)
    Nd = 5

    def Zpoly_from(fn):
        return {lam: Fraction(fn(lam), zee(lam)) for k in range(1, Nd + 1) for lam in partitions(k) if fn(lam)}

    def path_fix(lam):  # undirected paths on k >= 2 points fixed by type lam
        k = sum(lam)
        if k < 2:
            return 0
        if all(x == 1 for x in lam):
            return factorial(k) // 2
        twos, ones = lam.count(2), lam.count(1)
        if twos + ones == len(lam) and twos == k // 2 and ones == k % 2:
            # sigma reverses the path: order the 2-cycles and orient each, halve for reversal
            return 2 ** (twos - 1) * factorial(twos)
        return 0

    readings = {
        "E>=2": lambda lam: 1,  # E - 1
        "E3": lambda lam: 1 if sum(lam) == 2 else 0,  # E2
        "cactus": lambda lam: (1 if lam == (1,) else 0) + path_fix(lam),  # X + Q
        "L>=2": lambda lam: (sum(lam) + 1) * factorial(sum(lam)) if all(x == 1 for x in lam) else 0,  # L.L - 1
    }
    for name, fn in readings.items():
        B = Ks[name][0]
        got = dp1(Z_brute_B(B, Nd + 1))
        got = {k: v for k, v in got.items() if 1 <= sum(k) <= Nd}
        want = Zpoly_from(fn)
        check(got == want, f"derivative reading {name}")
        print(f"  derivative reading {name}: Z_(B') agrees through degree {Nd}: {got == want}")

    print("W5 mutations")
    detected = 0
    # M1 drop flag term
    for name in ("E2", "BG"):
        B, K, _ = Ks[name]
        Zm, _ = Z_formula(B, 5, "drop-flag-term")
        lab = [Zm.get((1,) * n, 0) * factorial(n) for n in range(6)]
        if any(lab[n] != len(K.base(n)) for n in range(1, 6)):
            detected += 1
            print(f"  M1 drop -R.B'(R) [{name}]: detected")
    # M2 send every flag to its vertex
    B, K, _ = Ks["cactus"]
    n = 4
    U = list(range(n))
    Kn = K.base(n)
    flags = [("F", v, b, s) for s in Kn for b in s for v in b[0]]
    im = [dissym(f, U, mutate=True) for f in flags] + [dissym(("K", s), U) for s in Kn]
    if len(set(im)) != len(im):
        detected += 1
        print("  M2 flags all to vertices: detected (not injective)")
    # M3 2-edge-connected components as blocks
    bad = run_graphs(KG, 5, mutate=True)
    if bad:
        detected += 1
        print(f"  M3 2-edge-connected 'blocks': detected ({bad} graphs fail)")
    # M4 B in place of B'
    for name in ("E2", "E>=2"):
        B, K, _ = Ks[name]
        Zm, _ = Z_formula(B, 5, "B-for-Bprime")
        lab = [Zm.get((1,) * n, 0) * factorial(n) for n in range(6)]
        if any(lab[n] != len(K.base(n)) for n in range(1, 6)):
            detected += 1
            print(f"  M4 B for B' [{name}]: detected")
    check(detected == 6, f"mutations detected {detected}/6")
    print(f"checks: {CHECKS}, failures: {FAILS}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
