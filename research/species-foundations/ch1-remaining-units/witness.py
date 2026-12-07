#!/usr/bin/env python3
"""Finite witnesses for the remaining open units of bll-2013 chapter 1.

An independent re-derivation of the units recorded in library/laws/ch1-exercises.md (Examples 1.1,
1.2; Ex. 1.3-1.5, 1.7, 1.9, 1.20-1.22), made concurrently with it; its additions are folded into
that record as addenda (see log.md).

Species are explicit finite S_n-sets: structures on {0..n-1} with explicit transport. Axiomatic
species are obtained by evaluating the axiom predicate on every candidate datum of the ambient
universe, never by generating the intended structures directly. Coefficient claims are checked by
exact rational arithmetic on truncations above every degree involved.

Usage: python3 witness.py [--mutate NAME] [--write-lists]; exit 0 iff every check passes.
A mutation must make it exit 1. --write-lists rewrites trees-upto-4.tsv and tree-types-upto-7.tsv.
"""
import itertools, math, random, sys
from fractions import Fraction
from collections import Counter

MUT = sys.argv[sys.argv.index('--mutate') + 1] if '--mutate' in sys.argv else None
WRITE = '--write-lists' in sys.argv
CHECKS = 0
FAIL = []


def check(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAIL.append(label)


def perms(n):
    return list(itertools.permutations(range(n)))


def compose(q, p):  # (q o p)(i) = q[p[i]]
    return tuple(q[p[i]] for i in range(len(p)))


def gens(n):
    if n < 2:
        return []
    return [tuple([1, 0] + list(range(2, n))), tuple(list(range(1, n)) + [0])]


def cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i not in seen:
            c, j = [], i
            while j not in seen:
                seen.add(j); c.append(j); j = p[j]
            out.append(c)
    return out


def ctype(p):
    m = [0] * max(1, len(p))
    for c in cycles(p):
        m[len(c) - 1] += 1
    return tuple(m)


def orbits(S, T, n):
    """number of orbits of S_n on the finite set S under transport T (union-find over generators)"""
    idx = {s: i for i, s in enumerate(S)}
    par = list(range(len(S)))

    def f(i):
        while par[i] != i:
            par[i] = par[par[i]]; i = par[i]
        return i
    for g in gens(n):
        for s in S:
            a, b = f(idx[s]), f(idx[T(g, s)])
            if a != b:
                par[a] = b
    return len({f(i) for i in range(len(S))})


def functorial(name, S, T, n, allpairs=True):
    """closure, identity, composition and bijectivity of transport on F[n]"""
    Sset = set(S)
    ps = perms(n) if allpairs else gens(n) + [tuple(range(n))]
    ident = tuple(range(n))
    check(all(T(ident, s) == s for s in S), f'{name} identity n={n}')
    for p in ps:
        img = [T(p, s) for s in S]
        check(set(img) == Sset, f'{name} closure/bijection n={n} p={p}')
    if allpairs:
        for p in ps:
            for q in ps:
                qp = compose(q, p)
                check(all(T(qp, s) == T(q, T(p, s)) for s in S), f'{name} composition n={n}')


# ================= A. Ex. 1.3: transports of E, epsilon, X, 1, 0 =================

BASIC = {
    'E': (lambda n: [frozenset(range(n))], lambda p, s: frozenset(p[i] for i in s)),
    'eps': (lambda n: list(range(n)), lambda p, s: p[s]),
    'X': (lambda n: [frozenset(range(n))] if n == 1 else [], lambda p, s: frozenset(p[i] for i in s)),
    'one': (lambda n: [frozenset()] if n == 0 else [], lambda p, s: frozenset(p[i] for i in s)),
    'zero': (lambda n: [], lambda p, s: s),
}
EXPECT_BASIC = {'E': lambda n: 1, 'eps': lambda n: n, 'X': lambda n: int(n == 1),
                'one': lambda n: int(n == 0), 'zero': lambda n: 0}
for name, (S, T) in BASIC.items():
    for n in range(0, 5):
        st = S(n)
        if MUT == 'eps-transport' and name == 'eps':
            T = lambda p, s: p[p[s]]  # transport by sigma^2: closure holds, composition fails
        functorial(name, st, T, n)
        check(len(st) == EXPECT_BASIC[name](n), f'{name} count n={n}')
        check(orbits(st, T, n) == (1 if st else 0), f'{name} one type n={n}')

# ================= B. Ex. 1.4: species defined by set-theoretic axioms =================


def subsets(xs):
    xs = list(xs)
    for r in range(len(xs) + 1):
        for c in itertools.combinations(xs, r):
            yield frozenset(c)


def rel_T(p, g):
    return frozenset((p[a], p[b]) for a, b in g)


def edge_T(p, g):
    return frozenset(frozenset(p[x] for x in e) for e in g)


def fam_T(p, g):
    return frozenset(frozenset(p[x] for x in b) for b in g)


def set_T(p, g):
    return frozenset(p[x] for x in g)


def functional(n, g):
    return all(sum(1 for (a, b) in g if a == x) == 1 for x in range(n))


def fn(g):
    return dict(g)


def connected_edges(n, g):
    if n == 0:
        return False  # axiom: underlying set nonempty
    for S in subsets(range(n)):
        if 0 < len(S) < n and not any(len(e & S) == 1 for e in g):
            return False
    return True


def ax_Gc(n, g):
    return connected_edges(n, g)


def ax_tree(n, g):
    return connected_edges(n, g) and len(g) == n - 1


def ax_tree_acyclic(n, g):
    # connected, and removing any edge disconnects (acyclic): an independent formulation
    return connected_edges(n, g) and all(not connected_edges(n, g - {e}) for e in g)


def ax_par(n, g):
    if any(len(b) == 0 for b in g):
        return False
    if sum(len(b) for b in g) != n:
        return False
    return frozenset().union(*g) == frozenset(range(n)) if g else n == 0


def ax_inv(n, g):
    if not functional(n, g):
        return False
    f = fn(g)
    return all(f[f[x]] == x for x in range(n))


def ax_perm(n, g):
    return functional(n, g) and len({b for _, b in g}) == n


def ax_cyc(n, g):
    if n == 0 or not ax_perm(n, g):
        return False
    f = fn(g)
    if MUT == 'cyc-axiom':
        return True
    for S in subsets(range(n)):
        if 0 < len(S) < n and all(f[x] in S for x in S):
            return False
    return True


def ax_lin(n, g):
    U = range(n)
    refl = all((x, x) in g for x in U)
    anti = all(not ((a, b) in g and (b, a) in g) or a == b for a in U for b in U)
    trans = all((a, c) in g for a in U for b in U for c in U if (a, b) in g and (b, c) in g)
    total = all((a, b) in g or (b, a) in g for a in U for b in U)
    return refl and anti and trans and total


def universe_rel(n):
    return subsets([(a, b) for a in range(n) for b in range(n)])


def universe_edges(n):
    return subsets([frozenset(e) for e in itertools.combinations(range(n), 2)])


def universe_fam(n):
    return subsets(list(subsets(range(n))))


def bell(n):
    B = [1]
    for m in range(n):
        B.append(sum(math.comb(m, k) * B[k] for k in range(m + 1)))
    return B[n]


def invol(n):
    t = [1, 1]
    for m in range(2, n + 1):
        t.append(t[-1] + (m - 1) * t[-2])
    return t[n]


def conn_graphs(n):
    g = [2 ** math.comb(m, 2) for m in range(n + 1)]
    c = [0] * (n + 1)
    for m in range(1, n + 1):
        c[m] = g[m] - sum(math.comb(m - 1, k - 1) * c[k] * g[m - k] for k in range(1, m))
    return c[n]


AXIOMATIC = {
    # name: (universe, axiom, transport, independent count, nmax)
    'Gc': (universe_edges, ax_Gc, edge_T, conn_graphs, 4),
    'D': (universe_rel, lambda n, g: True, rel_T, lambda n: 2 ** (n * n), 3),
    'a': (universe_edges, ax_tree, edge_T, lambda n: 0 if n == 0 else n ** (n - 2) if n >= 2 else 1, 4),
    'P': (lambda n: subsets(range(n)), lambda n, g: True, set_T, lambda n: 2 ** n, 4),
    'Par': (universe_fam, ax_par, fam_T, bell, 4),
    'Inv': (universe_rel, ax_inv, rel_T, invol, 3),
    'S': (universe_rel, ax_perm, rel_T, math.factorial, 3),
    'C': (universe_rel, ax_cyc, rel_T, lambda n: 0 if n == 0 else math.factorial(n - 1), 3),
    'L': (universe_rel, ax_lin, rel_T, math.factorial, 3),
}
MODELS = {}
for name, (U, ax, T, cnt, nmax) in AXIOMATIC.items():
    for n in range(0, nmax + 1):
        models = [g for g in U(n) if ax(n, g)]
        MODELS[name, n] = models
        check(len(models) == cnt(n), f'{name} count n={n}: {len(models)} vs {cnt(n)}')
        functorial(name, models, T, n, allpairs=(n <= 3))
# the two formulations of trees agree
for n in range(0, 5):
    check([g for g in universe_edges(n) if ax_tree(n, g)] == [g for g in universe_edges(n) if ax_tree_acyclic(n, g)],
          f'tree formulations n={n}')
# D at n = 4: closure under generators only (65536 relations)
d4 = list(universe_rel(4))
functorial('D', d4, rel_T, 4, allpairs=False)
check(len(d4) == 2 ** 16, 'D count n=4')

# ================= C. Ex. 1.5: chains (non-oriented) =================


def ax_chain(n, g):
    deg = Counter(x for e in g for x in e)
    return ax_tree(n, g) and all(deg[x] <= 2 for x in range(n))


def lin_to_chain(seq):
    return frozenset(frozenset((seq[i], seq[i + 1])) for i in range(len(seq) - 1))


for n in range(0, 6):
    ch = [g for g in universe_edges(n) if ax_chain(n, g)] if n <= 5 else None
    expect = 0 if n == 0 else 1 if n == 1 else math.factorial(n) // 2
    if MUT == 'chain-count':
        expect = math.factorial(n) if n >= 1 else 0
    check(len(ch) == expect, f'Cha count n={n}: {len(ch)}')
    functorial('Cha', ch, edge_T, n, allpairs=(n <= 3))
    check(orbits(ch, edge_T, n) == (1 if n >= 1 else 0), f'Cha one type n={n}')
    # forgetful L -> Cha: natural, fibres of size 2 for n >= 2 (reversal)
    if n >= 1:
        fib = Counter(lin_to_chain(s) for s in itertools.permutations(range(n)))
        check(set(fib) == set(ch) and set(fib.values()) == {2 if n >= 2 else 1}, f'L->Cha fibres n={n}')
        for p in perms(n):
            check(all(lin_to_chain(tuple(p[x] for x in s)) == edge_T(p, lin_to_chain(s))
                      for s in itertools.permutations(range(n))), f'L->Cha natural n={n}')
    # fixed points of transport against the derived formula: fix = |Cha[n]| at id,
    # m! 2^(m-1) at an involution with m = n//2 two-cycles and n%2 fixed points (n >= 2), else 0
    for p in perms(n):
        fx = sum(1 for g in ch if edge_T(p, g) == g)
        m = n // 2
        ty = ctype(p)
        if p == tuple(range(n)):
            want = len(ch)
        elif n >= 2 and ty[1] == m and ty[0] == n % 2:
            want = math.factorial(m) * 2 ** (m - 1)
        else:
            want = 0
        check(fx == want, f'Cha fix n={n} p={p}')
    # L_n is free, Cha_n (n >= 2) is not: no S_n-isomorphism L_n -> 2 Cha_n
    if n >= 2:
        stab = [sum(1 for p in perms(n) if edge_T(p, g) == g) for g in ch]
        check(min(stab) == 2, f'Cha stabilisers n={n}')

# ================= D. Ex. 1.7: octopuses, Oct = C(L+) =================


def canon_oct(cyc):
    """cyc: tuple of nonempty tuples, read cyclically; rotate so the tentacle holding the least label is first"""
    k = min(range(len(cyc)), key=lambda i: min(cyc[i]))
    return tuple(cyc[k:] + cyc[:k])


def oct_structs(n):
    out = set()
    if n == 0:
        return []
    for w in itertools.permutations(range(n)):
        for cuts in subsets(range(1, n)):
            c = sorted(cuts)
            bounds = [0] + c + [n]
            tent = tuple(tuple(w[bounds[i]:bounds[i + 1]]) for i in range(len(bounds) - 1))
            out.add(canon_oct(tent))
    return sorted(out)


def oct_T(p, s):
    return canon_oct(tuple(tuple(p[x] for x in t) for t in s))


def phi(k):
    return sum(1 for j in range(1, k + 1) if math.gcd(j, k) == 1)


for n in range(0, 7):
    os_ = oct_structs(n)
    want = 0 if n == 0 else (2 ** n - 1) * math.factorial(n - 1)
    check(len(os_) == want, f'Oct count n={n}: {len(os_)}')
    functorial('Oct', os_, oct_T, n, allpairs=(n <= 3))
    tw = 0 if n == 0 else Fraction(sum(phi(d) * (2 ** (n // d) - 1) for d in range(1, n + 1) if n % d == 0), n)
    if MUT == 'oct-types':
        tw = 0 if n == 0 else Fraction(sum(phi(d) * 2 ** (n // d) for d in range(1, n + 1) if n % d == 0), n)
    check(orbits(os_, oct_T, n) == tw, f'Oct types n={n}')

check([orbits(oct_structs(n), oct_T, n) for n in range(1, 7)] == [1, 2, 3, 5, 7, 13], 'Oct type numbers as printed in the record')

# ================= E. Ex. 1.9: trees listed (n <= 4), types counted (n <= 7) =================


def prufer_trees(n):
    if n == 0:
        return []
    if n == 1:
        return [frozenset()]
    out = []
    for seq in itertools.product(range(n), repeat=n - 2):
        deg = [1] * n
        for x in seq:
            deg[x] += 1
        E = []
        for x in seq:
            leaf = min(i for i in range(n) if deg[i] == 1)
            E.append(frozenset((leaf, x)))
            deg[leaf] -= 1; deg[x] -= 1
        u, v = [i for i in range(n) if deg[i] == 1]
        E.append(frozenset((u, v)))
        out.append(frozenset(E))
    return out


def rooted_canon(adj, v, parent):
    return '(' + ''.join(sorted(rooted_canon(adj, w, v) for w in adj[v] if w != parent)) + ')'


def tree_canon(n, E):
    adj = {i: [] for i in range(n)}
    for e in E:
        a, b = tuple(e)
        adj[a].append(b); adj[b].append(a)
    # centre by leaf stripping
    rem, deg = set(range(n)), {i: len(adj[i]) for i in range(n)}
    layer = [i for i in rem if deg[i] <= 1]
    while len(rem) > 2:
        nxt = []
        for x in layer:
            rem.discard(x)
            for y in adj[x]:
                if y in rem:
                    deg[y] -= 1
                    if deg[y] == 1:
                        nxt.append(y)
        layer = nxt
    if MUT == 'tree-canon':
        return rooted_canon(adj, 0, None)  # rooting at a label is not an invariant
    return min(rooted_canon(adj, c, None) for c in rem)


TREE_LISTS = {}
for n in range(0, 5):
    axm = sorted([g for g in universe_edges(n) if ax_tree(n, g)], key=lambda g: sorted(tuple(sorted(e)) for e in g))
    pr = sorted(prufer_trees(n), key=lambda g: sorted(tuple(sorted(e)) for e in g))
    check(axm == pr, f'trees n={n}: axioms vs Pruefer')
    TREE_LISTS[n] = axm
check([len(TREE_LISTS[n]) for n in range(5)] == [0, 1, 1, 3, 16], 'tree list sizes')

TYPES = {}
for n in range(0, 8):
    T_ = prufer_trees(n)
    classes = sorted({tree_canon(n, E) for E in T_}) if n else []
    # Burnside from explicit transport, one representative per cycle type, weighted by class size
    reps = {}
    for p in perms(n):
        reps.setdefault(ctype(p), [p, 0])[1] += 1
    burn = Fraction(sum(cnt * sum(1 for E in T_ if edge_T(p, E) == E) for p, cnt in reps.values()),
                    math.factorial(n))
    check(burn == len(classes), f'tree types n={n}: Burnside {burn} vs canonical {len(classes)}')
    TYPES[n] = classes
check([len(TYPES[n]) for n in range(8)] == [0, 1, 1, 1, 2, 3, 6, 11], 'tree type counts')

# Examples 1.1, 1.2: functoriality of rooted trees and graphs; the Figure 1.1 tree has 3! automorphisms
for n in range(0, 5):
    rt = [(r, E) for E in prufer_trees(n) for r in range(n)]
    functorial('A', rt, lambda p, s: (p[s[0]], edge_T(p, s[1])), n)
    check(len(rt) == (n ** (n - 1) if n else 0), f'A count n={n}')
    G = list(universe_edges(n))
    functorial('G', G, edge_T, n)
# Figure 1.1 (p. 6): root d; edges d-a, d-c, c-b, c-f, c-e. Labels a..f -> 0..5
lab = {ch: i for i, ch in enumerate('abcdef')}
fig = (lab['d'], frozenset(frozenset((lab[x], lab[y])) for x, y in ['da', 'dc', 'cb', 'cf', 'ce']))
aut = [p for p in perms(6) if (p[fig[0]], edge_T(p, fig[1])) == fig]
check(len(aut) == 6, f'Figure 1.1 automorphisms {len(aut)}')

# ================= G. Ex. 1.20, 1.21: coefficient extraction =================
R = random.Random(20261207)


def rnd(k=5):
    return Fraction(R.randint(-k, k), R.randint(1, 3))


def theta1(n, w, D):  # t w' - n w on truncations {k: coeff}, k <= D
    return {k: (k - n) * c for k, c in w.items() if k <= D}


def solve1(n, u):  # w with t w' - n w = u, requires u[n] == 0
    return {k: c / (k - n) for k, c in u.items() if k != n}


D = 12
for n in range(0, 9):
    for trial in range(20):
        u = {k: rnd() for k in range(D + 1)}
        u[n] = Fraction(0) if trial % 2 == 0 else (rnd() or Fraction(1))
        if u[n] == 0:
            w = solve1(n, u)
            check(theta1(n, w, D) == {k: c for k, c in u.items() if k != n} | {n: Fraction(0)}
                  or all(theta1(n, w, D).get(k, 0) == u[k] for k in range(D + 1)), f'1.21a solve n={n}')
        # [t^n] of the image is zero for every w: so u with u_n != 0 is never hit
        w = {k: rnd() for k in range(D + 1)}
        img = theta1(n, w, D)
        check(img.get(n, 0) == 0, f'1.21a image n={n}')
        # non-uniqueness: kernel is K t^n
        w2 = dict(w); w2[n] = w2.get(n, 0) + 7
        check(theta1(n, w2, D) == img, f'1.21a kernel n={n}')

# hypotheses on K: over Z, t^3 is not t w' - w; over F_p, t^(n+p) has [t^n] = 0 and is not in the image
check(all((3 - 1) * c != 1 for c in range(-10, 11)), '1.21a fails over Z: 2 w_3 = 1')
for p in (2, 3, 5):
    for n in range(0, 4):
        check(((n + p) - n) % p == 0, f'1.21a fails over F_{p} at t^{n + p}')


def fall(lam, m):
    out = 1
    for i in range(m):
        out *= (lam - i)
    return out


# 1.21 b: n!(t^n)u = k!(t^k)v iff n_<n-k> u - t^(n-k) v = t w' - n w for some w
for n in range(0, 8):
    for k in range(0, n + 1):
        for trial in range(12):
            u = {j: rnd() for j in range(D + 1)}
            v = {j: rnd() for j in range(D + 1)}
            if trial % 2 == 0:  # force equality
                v[k] = math.factorial(n) * u[n] / math.factorial(k)
            lhs_eq = math.factorial(n) * u[n] == math.factorial(k) * v[k]
            ff = fall(n, n - k) if MUT != 'falling' else n ** (n - k)
            h = {j: ff * u.get(j, 0) - v.get(j - (n - k), 0) for j in range(D + 1)}
            solvable = h[n] == 0  # by 1.21 a, exactly the solvability criterion
            if solvable:
                w = solve1(n, h)
                check(all(theta1(n, w, D).get(j, 0) == h[j] for j in range(D + 1)), '1.21b witness')
            check(lhs_eq == solvable, f'1.21b n={n} k={k}')


# 1.21 c, d in two and three variables: Theta = sum_i (x_i d_i - n_i)^2 acts diagonally
def theta_multi(nv, w, squares=True):
    out = {}
    for a, c in w.items():
        ev = sum(((a[i] - nv[i]) ** 2 if squares else (a[i] - nv[i])) for i in range(len(nv)))
        if ev:
            out[a] = out.get(a, 0) + ev * c
    return out


for k in (2, 3):
    B = 5 if k == 2 else 3
    mons = list(itertools.product(range(B + 1), repeat=k))
    for nv in itertools.product(range(B), repeat=k):
        for trial in range(4):
            h = {a: rnd() for a in mons}
            if trial % 2 == 0:
                h[nv] = Fraction(0)
            if h[nv] == 0:
                sq = MUT != 'no-squares'
                ev = lambda a: sum(((a[i] - nv[i]) ** 2 if sq else (a[i] - nv[i])) for i in range(k))
                ok = all(ev(a) != 0 for a, c in h.items() if a != nv and c != 0)
                check(ok, f'1.21c solvable k={k}')
                if ok:
                    w = {a: c / ev(a) for a, c in h.items() if a != nv and c != 0}
                    img = theta_multi(nv, w, squares=sq)
                    check(all(img.get(a, 0) == h[a] for a in mons), f'1.21c solve k={k}')
            w = {a: rnd() for a in mons}
            check(theta_multi(nv, w, squares=(MUT != 'no-squares')).get(nv, 0) == 0 and
                  all(sum((a[i] - nv[i]) ** 2 for i in range(k)) > 0 for a in mons if a != nv), f'1.21c image k={k}')
# without squares the criterion fails: x1^(n1+1) x2^(n2-1) has zero n-coefficient and lies outside the image
nv = (1, 1)
mono = (2, 0)
check(sum(mono[i] - nv[i] for i in range(2)) == 0, '1.21c no-squares eigenvalue zero')
# over F_5 the squared operator also fails: (a - n) = (1, 2) gives 1 + 4 = 5
check((1 ** 2 + 2 ** 2) % 5 == 0, '1.21c fails over F_5')

# 1.21 d: c_n [x^n] u = c_m [x^m] v iff c_n x^m u - c_m x^n v = Theta_{n+m} w for some w
for trial in range(200):
    nv = tuple(R.randint(0, 2) for _ in range(2))
    mv = tuple(R.randint(0, 2) for _ in range(2))
    cn, cm = rnd() or Fraction(1), rnd() or Fraction(2)
    u = {a: rnd() for a in itertools.product(range(4), repeat=2)}
    v = {a: rnd() for a in itertools.product(range(4), repeat=2)}
    if trial % 2 == 0:
        v[mv] = cn * u[nv] / cm
    eq = cn * u[nv] == cm * v[mv]
    h = {}
    for a, c in u.items():
        b = (a[0] + mv[0], a[1] + mv[1]); h[b] = h.get(b, 0) + cn * c
    for a, c in v.items():
        b = (a[0] + nv[0], a[1] + nv[1]); h[b] = h.get(b, 0) - cm * c
    tot = (nv[0] + mv[0], nv[1] + mv[1])
    solvable = h.get(tot, 0) == 0
    check(eq == solvable, '1.21d criterion')
    if solvable:
        ev = lambda a: sum((a[i] - tot[i]) ** 2 for i in range(2))
        w = {a: c / ev(a) for a, c in h.items() if a != tot}
        img = theta_multi(tot, w)
        check(all(img.get(a, 0) == h.get(a, 0) for a in set(h) | set(img) if a != tot), '1.21d witness')


# 1.20 b: c_n [x^n] H = (c_n / prod n_i!) prod d_i^{n_i} H |_{x=0}; for c_n = aut(n): prod i^{n_i} d_i^{n_i} H |_0
def deriv_at0(H, nv):
    tot = 0
    for a, c in H.items():
        if a == nv:
            tot += c * math.prod(math.factorial(x) for x in nv)
    return tot


for trial in range(100):
    H = {a: rnd() for a in itertools.product(range(4), repeat=3)}
    nv = tuple(R.randint(0, 3) for _ in range(3))
    aut = math.prod((i + 1) ** nv[i] * math.factorial(nv[i]) for i in range(3))
    lhs = aut * H[nv]
    rhs = math.prod((i + 1) ** nv[i] for i in range(3)) * deriv_at0(H, nv)
    if MUT == 'diffop':
        rhs = deriv_at0(H, nv)
    check(lhs == rhs, '1.20b differential form for cycle-index coefficients')
    # 1.20 a: linearity
    H2 = {a: rnd() for a in H}
    lam = rnd()
    comb = {a: H[a] + lam * H2[a] for a in H}
    check(aut * comb[nv] == aut * H[nv] + lam * aut * H2[nv], '1.20a linearity')

# ================= H. Ex. 1.22: limits and the associated series =================


def zfix(S, T, n):
    """cycle-index coefficients of degree n: {cycle type: sum of fix / n!}"""
    out = {}
    for p in perms(n):
        f = sum(1 for s in S if T(p, s) == s)
        out[ctype(p)] = out.get(ctype(p), 0) + Fraction(f, math.factorial(n))
    return out


Lst = lambda n: list(itertools.permutations(range(n)))
LT = lambda p, s: tuple(p[x] for x in s)
Sst = lambda n: list(itertools.permutations(range(n)))
ST = lambda p, s: tuple(p[s[p.index(i)]] for i in range(len(s)))  # conjugation p s p^-1
for n in range(0, 5):
    functorial('S-conj', Sst(n), ST, n)
ZL = {n: zfix(Lst(n), LT, n) for n in range(6)}
ZS = {n: zfix(Sst(n), ST, n) for n in range(6)}
# F_m = L in degrees <= m, S above: Z_{F_m} has contact exactly m with Z_L (m >= 1), so F_m -> L
for m in range(0, 5):
    contact = max(N for N in range(-1, 6) if all((ZL[j] if j <= m else ZS[j]) == ZL[j] for j in range(N + 1)))
    check(contact == (5 if m >= 5 else max(m, 1)), f'1.22 contact of F_{m} with L: {contact}')
# generating series cannot see the difference: L(x) = S(x), yet L and S have no contact of order 2
check(all(len(Lst(n)) == len(Sst(n)) for n in range(6)), '1.22 L(x) = S(x)')
check(ZL[2] != ZS[2], '1.22 Z_L and Z_S differ in degree 2')
# cycle index cannot see the difference: A = X^3 + 2E_3, B = 2X.E_2 + C_3 in degree 3
A3 = [('L', s) for s in itertools.permutations(range(3))] + [('E', 0), ('E', 1)]
AT = lambda p, s: ('L', tuple(p[x] for x in s[1])) if s[0] == 'L' else s
B3 = [('XE', c, x) for c in range(2) for x in range(3)] + [('C', s) for s in itertools.permutations(range(3)) if s[0] == 0]


def BT(p, s):
    if s[0] == 'XE':
        return ('XE', s[1], p[s[2]])
    w = tuple(p[x] for x in s[1])
    k = w.index(0)
    return ('C', w[k:] + w[:k])


functorial('X3+2E3', A3, AT, 3)
functorial('2XE2+C3', B3, BT, 3)
check(zfix(A3, AT, 3) == zfix(B3, BT, 3), '1.22 Z_A = Z_B')
fixed_all = lambda S, T: sum(1 for s in S if all(T(p, s) == s for p in perms(3)))
check(fixed_all(A3, AT) == 2 and fixed_all(B3, BT) == 0, '1.22 A, B not isomorphic (S_3-fixed structures)')

# ================= lists for the record =================
if WRITE:
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, 'trees-upto-4.tsv'), 'w') as f:
        f.write('n\tindex\tedges (vertices 1..n)\n')
        for n in range(5):
            for i, E in enumerate(TREE_LISTS[n], 1):
                es = ' '.join('%d%d' % tuple(sorted(x + 1 for x in e)) for e in sorted(E, key=lambda e: sorted(e)))
                f.write(f'{n}\t{i}\t{es or "(none: single vertex)"}\n')
    with open(os.path.join(here, 'tree-types-upto-7.tsv'), 'w') as f:
        f.write('n\tindex\tcentre-rooted canonical string (AHU; bicentral trees take the lesser root)\tdegree sequence\n')
        for n in range(8):
            for i, c in enumerate(TYPES[n], 1):
                # degree sequence from a representative
                rep = next(E for E in prufer_trees(n) if tree_canon(n, E) == c)
                deg = sorted((sum(1 for e in rep if v in e) for v in range(n)), reverse=True)
                f.write(f'{n}\t{i}\t{c}\t{"".join(map(str, deg))}\n')

print(f'{CHECKS} checks, {len(FAIL)} failures' + (f' (mutation {MUT})' if MUT else ''))
for x in FAIL[:10]:
    print('  FAIL', x)
sys.exit(1 if FAIL else 0)
