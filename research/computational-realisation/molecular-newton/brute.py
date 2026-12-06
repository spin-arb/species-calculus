"""Brute-force labelled structures, independent of the molecular algebra.

Each species is enumerated on [n] as a set of canonical hashable structures with an
explicit transport.  burnside() decomposes the resulting S_n-set into orbits and
classifies each orbit's stabiliser up to S_n-conjugacy (the only shared code is
the conjugacy classifier of molalg.Registry).  Standard library only.
"""
from itertools import combinations, permutations
from collections import Counter
from molalg import R, V

# ---------------------------------------------------------------- S_n-set decomposition

def burnside(structs, act, n, N=8):
    """Molecular decomposition of the S_n-set `structs` (transport act(sigma, s))."""
    structs = set(structs)
    gens = []
    if n >= 2:
        gens.append(tuple([1, 0] + list(range(2, n))))
        gens.append(tuple(list(range(1, n)) + [0]))
    seen, reps = set(), []
    for s in structs:
        if s in seen:
            continue
        reps.append(s)
        stack = [s]
        seen.add(s)
        while stack:
            x = stack.pop()
            for g in gens:
                y = act(g, x)
                assert y in structs, "transport leaves the set"
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
    out = Counter()
    for s in reps:
        stab = [p for p in R.perms(n) if act(p, s) == s]
        out[R.classify(n, stab)] += 1
    return V(dict(out), N)

# ---------------------------------------------------------------- rooted and free trees

def prufer_trees(n):
    """All labelled trees on [n] as frozensets of 2-element frozensets."""
    if n == 1:
        yield frozenset()
        return
    if n == 2:
        yield frozenset([frozenset((0, 1))])
        return
    from itertools import product
    for seq in product(range(n), repeat=n - 2):
        deg = [1] * n
        for x in seq:
            deg[x] += 1
        edges = []
        for x in seq:
            leaf = min(i for i in range(n) if deg[i] == 1)
            edges.append(frozenset((leaf, x)))
            deg[leaf] -= 1
            deg[x] -= 1
        u, v = [i for i in range(n) if deg[i] == 1]
        edges.append(frozenset((u, v)))
        yield frozenset(edges)

def act_tree(p, t):
    return frozenset(frozenset(p[i] for i in e) for e in t)

def adjacency(t, n):
    adj = {i: set() for i in range(n)}
    for e in t:
        u, v = tuple(e)
        adj[u].add(v)
        adj[v].add(u)
    return adj

def rooted_trees(n):
    """Rooted trees on [n] as (root, edge set)."""
    return {(r, t) for t in prufer_trees(n) for r in range(n)}

def act_rooted(p, s):
    return (p[s[0]], act_tree(p, s[1]))

def children(s, n):
    r, t = s
    adj = adjacency(t, n)
    ch, order, parent = {i: [] for i in range(n)}, [r], {r: None}
    for x in order:
        for y in adj[x]:
            if y != parent[x]:
                parent[y] = x
                ch[x].append(y)
                order.append(y)
    return r, ch

def strahler_rooted(s, n):
    r, ch = children(s, n)
    def st(v):
        vals = sorted((st(c) for c in ch[v]), reverse=True)
        if not vals:
            return 1
        if len(vals) >= 2 and vals[0] == vals[1]:
            return vals[0] + 1
        return vals[0]
    return st(r)

# ---------------------------------------------------------------- commutative parenthesizations P = X + E2(P)

def parenthesizations(S):
    """Leaf-labelled unordered binary trees on the frozenset S."""
    S = frozenset(S)
    if len(S) == 1:
        return {next(iter(S))}
    m = min(S)
    rest = sorted(S - {m})
    out = set()
    for k in range(0, len(rest)):
        for B in combinations(rest, k):
            left = frozenset((m,) + B)
            right = S - left
            if not right:
                continue
            for a in parenthesizations(left):
                for b in parenthesizations(right):
                    out.add(frozenset((a, b)))
    return out

def act_par(p, t):
    if isinstance(t, int):
        return p[t]
    return frozenset(act_par(p, c) for c in t)

def strahler_par(t):
    if isinstance(t, int):
        return 1
    a, b = (strahler_par(c) for c in t)
    return a + 1 if a == b else max(a, b)

# ---------------------------------------------------------------- plane trees A_L = X L(A_L)

def plane_trees(S):
    """Ordered rooted trees on the frozenset S: (root, tuple of subtrees)."""
    S = frozenset(S)
    out = set()
    for r in S:
        for forest in plane_forests(S - {r}):
            out.add((r, forest))
    return out

def plane_forests(S):
    S = frozenset(S)
    if not S:
        return {()}
    out = set()
    elems = sorted(S)
    # first tree in the list: any nonempty subset
    for k in range(1, len(elems) + 1):
        for B in combinations(elems, k):
            B = frozenset(B)
            for t in plane_trees(B):
                for f in plane_forests(S - B):
                    out.add((t,) + f)
    return out

def act_plane(p, t):
    return (p[t[0]], tuple(act_plane(p, c) for c in t[1]))

def strahler_plane(t):
    vals = sorted((strahler_plane(c) for c in t[1]), reverse=True)
    if not vals:
        return 1
    if len(vals) >= 2 and vals[0] == vals[1]:
        return vals[0] + 1
    return vals[0]
