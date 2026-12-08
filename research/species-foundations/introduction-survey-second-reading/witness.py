#!/usr/bin/env python3
"""Second reader's witness for library/laws/introduction-survey.md (bll-2013 §0.1).

Written without reading the author's witness.py. Methods deliberately differ:
labelled trees from Prüfer codes, unlabelled counts by Burnside (fixed points
summed over one permutation per cycle type, weighted by class size), series by
exact rational arithmetic, the Laguerre display by power series with polynomial
coefficients in (alpha, t). Standard library only. Run: python3 -I witness.py
"""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial
import sys

CHECKS = 0
FAIL = []


def check(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAIL.append(label)


# ---------------------------------------------------------------- partitions
def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def perm_of_type(lam):
    """A permutation of range(n) (as tuple) with cycle type lam."""
    n = sum(lam)
    p = list(range(n))
    i = 0
    for k in lam:
        for j in range(k):
            p[i + j] = i + (j + 1) % k
        i += k
    return tuple(p)


def class_size(lam):
    n = sum(lam)
    z = 1
    from collections import Counter
    for k, m in Counter(lam).items():
        z *= k ** m * factorial(m)
    return factorial(n) // z


def burnside(n, fixcount):
    """Number of S_n-orbits, given fixcount(sigma)."""
    tot = sum(class_size(l) * fixcount(perm_of_type(l)) for l in partitions(n))
    assert tot % factorial(n) == 0
    return tot // factorial(n)


# ---------------------------------------------------------------- trees
def prufer_trees(n):
    """All labelled trees on range(n) as frozensets of edges (Prüfer decoding)."""
    if n == 1:
        yield frozenset()
        return
    if n == 2:
        yield frozenset([(0, 1)])
        return
    for code in product(range(n), repeat=n - 2):
        deg = [1] * n
        for c in code:
            deg[c] += 1
        edges = []
        for c in code:
            leaf = min(i for i in range(n) if deg[i] == 1)
            edges.append((min(leaf, c), max(leaf, c)))
            deg[leaf] -= 1
            deg[c] -= 1
        u, v = [i for i in range(n) if deg[i] == 1]
        edges.append((u, v))
        yield frozenset(edges)


def relabel_edges(E, s):
    return frozenset((min(s[a], s[b]), max(s[a], s[b])) for a, b in E)


def adjacency(E, n):
    adj = {i: set() for i in range(n)}
    for a, b in E:
        adj[a].add(b)
        adj[b].add(a)
    return adj


def is_tree(E, verts):
    verts = set(verts)
    if len(E) != len(verts) - 1:
        return False
    if not verts:
        return False
    adj = {v: set() for v in verts}
    for a, b in E:
        if a not in verts or b not in verts:
            return False
        adj[a].add(b)
        adj[b].add(a)
    seen, stack = set(), [next(iter(verts))]
    while stack:
        v = stack.pop()
        if v in seen:
            continue
        seen.add(v)
        stack.extend(adj[v] - seen)
    return seen == verts


# rooted tree on a vertex set: (root, frozenset of edges)
def root_decompose(root, E, n_verts):
    """A = X.E(A): rooted tree -> (root, frozenset of rooted subtrees)."""
    verts = set()
    for a, b in E:
        verts |= {a, b}
    verts.add(root)
    adj = {v: set() for v in verts}
    for a, b in E:
        adj[a].add(b)
        adj[b].add(a)
    subs = []
    for c in adj[root]:
        # component of c after removing root
        comp, stack = set(), [c]
        while stack:
            v = stack.pop()
            if v in comp or v == root:
                continue
            comp.add(v)
            stack.extend(adj[v])
        subE = frozenset(e for e in E if e[0] in comp and e[1] in comp)
        subs.append((c, subE, frozenset(comp)))
    return (root, frozenset(subs))


def root_compose(root, subs):
    E = set()
    for c, subE, comp in subs:
        E |= subE
        E.add((min(root, c), max(root, c)))
    return (root, frozenset(E))


def w1_functor():
    """§1: graph transport is bijective and functorial; the map F -> E is natural, not invertible."""
    for n in range(0, 5):
        pairs = list(combinations(range(n), 2))
        graphs = [frozenset(c) for r in range(len(pairs) + 1) for c in combinations(pairs, r)]
        gs = set(graphs)
        perms = list(permutations(range(n)))
        for s in perms:
            img = {relabel_edges(g, s) for g in graphs}
            check(img == gs, f"W1 graph transport bijective n={n}")
            inv = tuple(sorted(range(n), key=lambda i: s[i]))
            check(all(relabel_edges(relabel_edges(g, s), inv) == g for g in graphs), "W1 inverse")
        if n <= 3:
            for s in perms:
                for t in perms:
                    ts = tuple(t[s[i]] for i in range(n))
                    check(all(relabel_edges(relabel_edges(g, s), t) == relabel_edges(g, ts) for g in graphs),
                          "W1 functorial")
    # the unique map L -> E (E has one structure per set) is natural; not invertible at n = 2
    n = 2
    L = list(permutations(range(n)))  # linear orders as tuples
    check(len(L) == 2, "W1 |L[2]| = 2, so L -> E is not a bijection")
    # naturality of L -> E is immediate (E[s] is the identity of a one-point set); not computed.


def w2_rooted():
    """§2: A = X.E(A) bijective and natural; a_n = n^{n-1}; series A = x e^A."""
    for n in range(1, 7):
        trees = list(prufer_trees(n))
        check(len(trees) == (n ** (n - 2) if n >= 2 else 1), f"W2 Cayley free n={n}")
        rooted = [(r, E) for E in trees for r in range(n)]
        check(len(rooted) == n ** (n - 1), f"W2 a_n=n^(n-1) n={n}")
        decs = {}
        for r, E in rooted:
            d = root_decompose(r, E, n)
            # each subtree is a tree on its component, rooted at the child
            check(all(is_tree(subE, comp) and c in comp for c, subE, comp in d[1]), "W2 subtrees are rooted trees")
            check(root_compose(*d) == (r, E), "W2 inverse")
            decs[d] = (r, E)
        check(len(decs) == len(rooted), f"W2 injective n={n}")
        # surjectivity by count: |X.E(A)[n]| = n * sum over set partitions of [n-1] of prod a_|B|
        check(len(decs) == n * count_EA(n - 1), f"W2 count X.E(A) n={n}")
        if n <= 5:
            for s in permutations(range(n)):
                for r, E in rooted:
                    lhs = root_decompose(s[r], relabel_edges(E, s), n)
                    root, subs = root_decompose(r, E, n)
                    rhs = (s[root], frozenset((s[c], relabel_edges(sE, s), frozenset(s[v] for v in comp))
                                              for c, sE, comp in subs))
                    check(lhs == rhs, f"W2 natural n={n}")
    # series: A = x exp(A) to degree 20 in exact rationals
    N = 20
    A = [Q(0)] * (N + 1)
    for _ in range(N + 1):
        A = mul_x(exp_series(A, N), N)
    for n in range(1, N + 1):
        check(A[n] == Q(n ** (n - 1), factorial(n)), f"W2 A=xe^A degree {n}")


def count_EA(m):
    """|E(A)[m]| via exponential formula: sum over set partitions of products of k^{k-1}."""
    # b_m = sum_k C(m-1,k-1) k^{k-1} b_{m-k}  (block containing the first element)
    b = [1] + [0] * m
    for j in range(1, m + 1):
        b[j] = sum(comb(j - 1, k - 1) * k ** (k - 1) * b[j - k] for k in range(1, j + 1))
    return b[m]


# ---------------------------------------------------------------- series helpers
def mul(a, b, N):
    c = [Q(0)] * (N + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(0, N + 1 - i):
                if b[j]:
                    c[i + j] += x * b[j]
    return c


def mul_x(a, N):
    return [Q(0)] + a[:N]


def exp_series(g, N):
    """exp(g) for g[0] = 0, via E' = g'E."""
    assert g[0] == 0
    E = [Q(0)] * (N + 1)
    E[0] = Q(1)
    for n in range(1, N + 1):
        E[n] = sum(k * g[k] * E[n - k] for k in range(1, n + 1)) / n
    return E


def subs_pow(a, k, N):
    c = [Q(0)] * (N + 1)
    for i, x in enumerate(a):
        if i * k <= N:
            c[i * k] += x
    return c


def w3_types():
    """§3: T = x exp(sum_{k>=1} T(x^k)/k); recurrence; Burnside counts of unlabelled rooted trees."""
    N = 20
    T = [Q(0)] * (N + 1)
    for _ in range(N + 1):
        g = [Q(0)] * (N + 1)
        for k in range(1, N + 1):
            tk = subs_pow(T, k, N)
            for i in range(N + 1):
                g[i] += tk[i] / k
        T = mul_x(exp_series(g, N), N)
    check(all(x.denominator == 1 for x in T), "W3 integral")
    Tint = [int(x) for x in T]
    # recurrence n T_{n+1} = sum_{k=1}^n s_k T_{n-k+1}, s_k = sum_{d|k} d T_d
    R = [0, 1] + [0] * (N - 1)
    for n in range(1, N):
        s = lambda k: sum(d * R[d] for d in range(1, k + 1) if k % d == 0)
        tot = sum(s(k) * R[n - k + 1] for k in range(1, n + 1))
        check(tot % n == 0, "W3 recurrence integral")
        R[n + 1] = tot // n
    check(R == Tint, "W3 recurrence = functional equation to degree 20")
    check(Tint[20] == 12826228, "W3 T_20")
    # the misprinted range k >= 0 has no meaning: T(x^0) = T(1) is not a power series in x
    # (it is the constant sum of all T_n, which diverges); nothing to compute, recorded in log.
    # Burnside over labelled rooted trees (Prüfer x root), n <= 7
    for n in range(1, 8):
        trees = list(prufer_trees(n))
        rooted = [(r, E) for E in trees for r in range(n)]

        def fix(s):
            return sum(1 for r, E in rooted if s[r] == r and relabel_edges(E, s) == E)
        check(burnside(n, fix) == Tint[n], f"W3 Burnside T_{n}")
    return Tint


def w4_labelled_identity():
    """§4: 2(n-1)n^{n-2} = sum C(n,k)k^{k-1}(n-k)^{n-k-1}; both dissymmetry sides by enumeration."""
    for n in range(1, 31):
        rhs = sum(comb(n, k) * k ** (k - 1) * (n - k) ** (n - k - 1) for k in range(1, n))
        lhs = 2 * (n - 1) * n ** (n - 2) if n >= 2 else 0
        check(lhs == rhs, f"W4 identity n={n}")
    for n in range(1, 8):
        a_free = len(list(prufer_trees(n)))
        A = n ** (n - 1)
        # A^2: ordered pairs of rooted trees on complementary non-empty blocks
        A2 = sum(comb(n, k) * k ** (k - 1) * (n - k) ** (n - k - 1) for k in range(1, n))
        # E2(A): enumerate unordered pairs {B, C} of complementary blocks explicitly
        E2A = 0
        for k in range(1, n):
            for B in combinations(range(n), k):
                if 0 in B:  # each unordered pair counted once: the block holding 0
                    E2A += k ** (k - 1) * (n - k) ** (n - k - 1)
        check(A + E2A == a_free + A2, f"W4 dissymmetry counts n={n}")
        check(2 * E2A == A2, f"W4 E2(A) is half A^2 n={n}")
    # boundary n = 0: A, E2(A), A^2 are empty on the empty set, so the isomorphism forces a[empty] = empty
    # (argument only: recorded in the log, not computed)


def w5_otter(Tint):
    """§4: Otter's formula against Burnside counts of free trees."""
    N = 20
    T = [Q(x) for x in Tint]
    T2 = mul(T, T, N)
    Tx2 = subs_pow(T, 2, N)
    t = [T[i] + (Tx2[i] - T2[i]) / 2 for i in range(N + 1)]
    check(all(x.denominator == 1 for x in t), "W5 integral")
    tint = [int(x) for x in t]
    check(tint[20] == 823065, "W5 t_20")
    for n in range(1, 8):
        trees = list(prufer_trees(n))

        def fix(s):
            return sum(1 for E in trees if relabel_edges(E, s) == E)
        check(burnside(n, fix) == tint[n], f"W5 Burnside t_{n}")
    # E2(A) type series 1/2 (T^2 + T(x^2)) against Burnside on unordered pairs of rooted trees, n <= 6
    for n in range(2, 7):
        structs = []
        for k in range(1, n):
            for B in combinations(range(n), k):
                if 0 not in B:
                    continue
                C = tuple(i for i in range(n) if i not in B)
                for EB in rooted_on(B):
                    for EC in rooted_on(C):
                        structs.append(frozenset([EB, EC]))
        S = set(structs)
        check(len(S) == len(structs), "W5 E2(A) structures distinct")

        def fix(s):
            def img(rt):
                r, E = rt
                return (s[r], relabel_edges(E, s))
            return sum(1 for P in structs if frozenset(img(x) for x in P) == P)
        expect = (T2[n] + Tx2[n]) / 2
        check(burnside(n, fix) == expect, f"W5 E2(A) types n={n}")
    return tint


def rooted_on(V):
    V = tuple(V)
    m = len(V)
    out = []
    for E in prufer_trees(m):
        E2 = frozenset((min(V[a], V[b]), max(V[a], V[b])) for a, b in E)
        for r in V:
            out.append((r, E2))
    return out


# ---------------------------------------------------------------- species catalogue for §5, §6
def species(name, n):
    U = range(n)
    if name == "E":
        return [()]
    if name == "L":
        return [tuple(p) for p in permutations(U)]
    if name == "S":  # permutations as maps
        return [tuple(p) for p in permutations(U)]
    if name == "C":  # cyclic orders: successor maps that are one n-cycle
        if n == 0:
            return []
        return [tuple(p) for p in permutations(U) if is_ncycle(p)]
    raise ValueError


def is_ncycle(p):
    n = len(p)
    i, k = 0, 0
    while True:
        i = p[i]
        k += 1
        if i == 0:
            return k == n


def transport(name, x, s):
    if name == "E":
        return x
    if name == "L":
        return tuple(s[i] for i in x)
    # S, C: maps f transported to s f s^{-1}
    n = len(x)
    out = [None] * n
    for i in range(n):
        out[s[i]] = s[x[i]]
    return tuple(out)


def cycles_fixed(s):
    return sum(1 for i, j in enumerate(s) if i == j)


def w6_pointing():
    """§5: F-bullet: labelled counts x d/dx, Z as x1 d/dx1, type series by Prop 2.33 b, not x d/dx."""
    for name in "ELSC":
        for n in range(0, 6):
            F = species(name, n)
            Fb = [(f, u) for f in F for u in range(n)]
            check(len(Fb) == n * len(F), f"W6 labelled {name} n={n}")
            for lam in partitions(n):
                s = perm_of_type(lam)
                fixF = sum(1 for f in F if transport(name, f, s) == f)
                fixFb = sum(1 for f, u in Fb if transport(name, f, s) == f and s[u] == u)
                check(fixFb == cycles_fixed(s) * fixF, f"W6 fix multiplicative {name} {lam}")
            # type count of F-bullet by Burnside = [x^n] x dZ_F/dx1 (x, x^2, ...)
            types_b = burnside(n, lambda s: sum(1 for f, u in Fb if transport(name, f, s) == f and s[u] == u)) if n else 0
            # x d/dx1 Z_F evaluated at x_k = x^k: coefficient = (1/n!) sum_sigma c1(sigma) fix F[sigma] ... = types_b
            check(types_b == sum(class_size(l) * cycles_fixed(perm_of_type(l)) *
                                 sum(1 for f in F if transport(name, f, perm_of_type(l)) == f)
                                 for l in partitions(n)) // max(1, factorial(n)), f"W6 Prop 2.33 b {name} n={n}")
            if name == "E" and n >= 1:
                check(types_b == 1, f"W6 E-bullet has one type n={n}")
                check(n * 1 != types_b or n == 1, f"W6 x d/dx on type series fails n={n}")


def w7_cartesian():
    """§6: fix(FxG) = fix F . fix G; type counts not multiplicative; Prop 2.38 b."""
    names = "ELSC"
    for a in names:
        for b in names:
            for n in range(0, 5):
                F, G = species(a, n), species(b, n)
                for lam in partitions(n):
                    s = perm_of_type(lam)
                    fF = sum(1 for f in F if transport(a, f, s) == f)
                    fG = sum(1 for g in G if transport(b, g, s) == g)
                    fFG = sum(1 for f in F for g in G if transport(a, f, s) == f and transport(b, g, s) == g)
                    check(fFG == fF * fG, f"W7 fix product {a}x{b} {lam}")
    for n, exp_LL, exp_CC in [(2, 2, 1), (3, 6, 2), (4, 24, 3)]:
        LL = burnside(n, lambda s: sum(1 for f in species("L", n) for g in species("L", n)
                                       if transport("L", f, s) == f and transport("L", g, s) == g))
        CC = burnside(n, lambda s: sum(1 for f in species("C", n) for g in species("C", n)
                                       if transport("C", f, s) == f and transport("C", g, s) == g))
        check(LL == exp_LL == factorial(n), f"W7 LxL types n={n}")
        check(CC == exp_CC, f"W7 CxC types n={n}")
        check(1 * 1 != LL, f"W7 Hadamard of type counts fails n={n}")


# ---------------------------------------------------------------- Laguerre
# polynomials in (alpha, t) as dict {(i, j): Fraction}
def padd(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}


def pmul(p, q):
    r = {}
    for (a, b), v in p.items():
        for (c, d), w in q.items():
            r[(a + c, b + d)] = r.get((a + c, b + d), 0) + v * w
    return {k: v for k, v in r.items() if v}


def pscale(p, c):
    return {k: v * c for k, v in p.items() if v * c}


ONE = {(0, 0): Q(1)}
ALPHA = {(1, 0): Q(1)}
T_ = {(0, 1): Q(1)}


def cycles(p):
    seen, c = set(), 0
    for i in range(len(p)):
        if i not in seen:
            c += 1
            j = i
            while j not in seen:
                seen.add(j)
                j = p[j]
    return c


def set_partitions(xs):
    xs = list(xs)
    if not xs:
        yield []
        return
    first, rest = xs[0], xs[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def w8_laguerre():
    """§7: model S_(alpha+1) . E(L+_(-t)) = display = n! L_n^(alpha)(t) (classical)."""
    N = 6
    alpha1 = padd(ALPHA, ONE)
    # brute-force model
    model = []
    for n in range(N + 1):
        tot = {}
        U = list(range(n))
        for k in range(n + 1):
            for A in combinations(U, k):
                B = [u for u in U if u not in A]
                wS = {}
                for p in permutations(range(k)):
                    w = ONE
                    for _ in range(cycles(p)):
                        w = pmul(w, alpha1)
                    wS = padd(wS, w)
                if k == 0:
                    wS = ONE
                wE = {}
                for part in set_partitions(B):
                    nlin = 1
                    for blk in part:
                        nlin *= factorial(len(blk))
                    w = pscale(ONE, nlin)
                    for _ in part:
                        w = pmul(w, pscale(T_, -1))
                    wE = padd(wE, w)
                tot = padd(tot, pmul(wS, wE))
        model.append(tot)
    # display: power series in x with coefficients polynomials; (1-x)^{-(alpha+1)} times exp(-t x/(1-x))
    # (1-x)^{-(a+1)} = sum_m (a+1)(a+2)...(a+m)/m! x^m
    P = []
    c = ONE
    for m in range(N + 1):
        if m > 0:
            c = pscale(pmul(c, padd(ALPHA, pscale(ONE, m))), Q(1, m))
        P.append(c)
    # g = -t x/(1-x) = sum_{m>=1} -t x^m; exp via E' = g' E
    g = [{}] + [pscale(T_, -1) for _ in range(N)]
    Ex = [ONE] + [{} for _ in range(N)]
    for n in range(1, N + 1):
        acc = {}
        for k in range(1, n + 1):
            acc = padd(acc, pscale(pmul(g[k], Ex[n - k]), k))
        Ex[n] = pscale(acc, Q(1, n))
    for n in range(N + 1):
        coef = {}
        for i in range(n + 1):
            coef = padd(coef, pmul(P[i], Ex[n - i]))
        disp = pscale(coef, factorial(n))
        # classical L_n^(a)(t) = sum_k C(n+a, n-k) (-t)^k / k!; C(n+a, n-k) = prod_{j=k+1}^{n}(a+j)/(n-k)!
        cl = {}
        for k in range(n + 1):
            b = ONE
            for j in range(k + 1, n + 1):
                b = pmul(b, padd(ALPHA, pscale(ONE, j)))
            b = pscale(b, Q((-1) ** k, factorial(n - k) * factorial(k)))
            b = pmul(b, {(0, k): Q(1)})
            cl = padd(cl, b)
        check(model[n] == disp, f"W8 model = display n={n}")
        check(disp == pscale(cl, factorial(n)), f"W8 display = n! classical n={n}")
        if n >= 2:
            check(disp != cl, f"W8 normalisation matters n={n}")


def main():
    w1_functor()
    w2_rooted()
    Tint = w3_types()
    w4_labelled_identity()
    tint = w5_otter(Tint)
    w6_pointing()
    w7_cartesian()
    w8_laguerre()
    print("T_1..10 =", Tint[1:11])
    print("t_1..10 =", tint[1:11])
    print(f"{CHECKS} checks, {len(FAIL)} failures")
    for f in FAIL[:20]:
        print("FAIL", f)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
