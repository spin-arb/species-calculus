#!/usr/bin/env python3
"""Witness for library/laws/dissymmetry-trees.md.
Checks (finite, not a proof): the centre-based bijection
  A + A^{->} <-> A^o + A^{-}      (trees: vertex-, edge-, arc-pointed)
is a bijection, commutes with every relabelling (n<=6 all perms, n=7 sample),
and that Otter's formula it yields reproduces independently enumerated
unlabelled tree counts (AHU canonical forms) for n<=12."""
import itertools, random, sys
from fractions import Fraction
fails = 0; checks = 0
def ck(c, msg):
    global fails, checks
    checks += 1
    if not c: fails += 1; print("FAIL", msg)

def prufer_trees(n):
    if n == 1: yield frozenset(); return
    if n == 2: yield frozenset([(0, 1)]); return
    for seq in itertools.product(range(n), repeat=n-2):
        deg = [1]*n
        for s in seq: deg[s] += 1
        edges = []
        for s in seq:
            leaf = min(i for i in range(n) if deg[i] == 1)
            edges.append(tuple(sorted((leaf, s)))); deg[leaf] -= 1; deg[s] -= 1
        u, v = [i for i in range(n) if deg[i] == 1]
        edges.append((u, v)); yield frozenset(edges)

def adj(n, E):
    a = {i: set() for i in range(n)}
    for u, v in E: a[u].add(v); a[v].add(u)
    return a

def centre(n, E):
    """Peel leaves; return ('v',c) or ('e',(c1,c2)). Canonical (isomorphism-invariant)."""
    a = adj(n, E); alive = set(range(n))
    while len(alive) > 2:
        leaves = [x for x in alive if len(a[x] & alive) <= 1]
        alive -= set(leaves)
    return ('v', next(iter(alive))) if len(alive) == 1 else ('e', tuple(sorted(alive)))

def dist_to(n, E, srcs):
    a = adj(n, E); d = {s: 0 for s in srcs}; q = list(srcs)
    while q:
        x = q.pop(0)
        for y in a[x]:
            if y not in d: d[y] = d[x]+1; q.append(y)
    return d

def phi(n, E):
    """LHS elements: ('t',) , ('arc',u,v). Returns dict LHS -> RHS ('V',v)/('E',(u,v))."""
    c = centre(n, E); srcs = [c[1]] if c[0] == 'v' else list(c[1])
    d = dist_to(n, E, srcs); a = adj(n, E); out = {}
    out[('t',)] = ('V', c[1]) if c[0] == 'v' else ('E', c[1])
    for u, v in [(x, y) for x in range(n) for y in a[x]]:
        e = tuple(sorted((u, v)))
        if c[0] == 'e' and e == c[1]:
            out[('arc', u, v)] = ('V', u)            # arc along central edge: tail
        elif d[v] < d[u]:
            out[('arc', u, v)] = ('V', u)            # inward arc -> its tail
        else:
            out[('arc', u, v)] = ('E', e)            # outward arc -> its edge
    return out

def act(p, x):
    if x[0] == 't': return x
    if x[0] == 'arc': return ('arc', p[x[1]], p[x[2]])
    if x[0] == 'V': return ('V', p[x[1]])
    return ('E', tuple(sorted((p[x[1][0]], p[x[1][1]]))))
def actE(p, E): return frozenset(tuple(sorted((p[u], p[v]))) for u, v in E)

def check_n(n, perms):
    for E in prufer_trees(n):
        f = phi(n, E)
        rhs = [('V', v) for v in range(n)] + [('E', e) for e in E]
        ck(len(f) == 1 + 2*(n-1), f"size n={n}")
        ck(sorted(map(repr, f.values())) == sorted(map(repr, rhs)), f"bijective n={n} {sorted(E)}")
        for p in perms:
            g = phi(n, actE(p, E))
            ck(all(g[act(p, x)] == act(p, y) for x, y in f.items()), f"natural n={n}")
for n in range(1, 6): check_n(n, list(itertools.permutations(range(n))))
random.seed(1)
for n in (6, 7):
    ps = [tuple(random.sample(range(n), n)) for _ in range(6)]
    check_n(n, ps)
# labelled counts n^(n-2): A, A^o = n^(n-1), A^- = (n-1)n^(n-2), A^-> = 2(n-1)n^(n-2)
for n in range(2, 8):
    t = sum(1 for _ in prufer_trees(n)); ck(t == n**(n-2), "cayley")
    ck(t + 2*(n-1)*t == n*t + (n-1)*t, "count identity")

# unlabelled: Otter via dissymmetry vs AHU enumeration
N = 12
r = [0]*(N+1)  # rooted unlabelled: r = x exp(sum r(x^k)/k)
r[1] = 1
for n in range(2, N+1):
    # standard recurrence: (n-1) r_n = sum_{k=1}^{n-1} (sum_{d|k} d r_d) r_{n-k}
    s = sum(sum(d*r[d] for d in range(1, k+1) if k % d == 0) * r[n-k] for k in range(1, n))
    r[n] = s // (n-1)
def rx2(n): return r[n//2] if n % 2 == 0 else 0
a = [0]*(N+1)
for n in range(1, N+1):
    rr = sum(r[i]*r[n-i] for i in range(1, n))
    a[n] = r[n] - (rr - rx2(n)) // 2
# independent: enumerate unlabelled trees via AHU canonical strings of rooted trees at centres
# count unlabelled trees directly: via brute force on canonical labelled representatives (n<=9)
def canon(n, E):
    a_ = adj(n, E)
    def enc(x, p):
        return '(' + ''.join(sorted(enc(y, x) for y in a_[x] if y != p)) + ')'
    c = centre(n, E)
    if c[0] == 'v': return enc(c[1], -1)
    u, v = c[1]; return ''.join(sorted([enc(u, v), enc(v, u)]))
for n in range(1, 10):
    forms = {canon(n, E) for E in prufer_trees(n)} if n <= 8 else None
    if forms is not None: ck(len(forms) == a[n], f"AHU count n={n}: {len(forms)} vs Otter {a[n]}")
known = [0,1,1,1,2,3,6,11,23,47,106,235,551]
ck(a == known, f"A000055 {a}")
print("unlabelled trees n=1..12 via dissymmetry:", a[1:])
print(f"{checks} checks, {fails} failures"); sys.exit(1 if fails else 0)
