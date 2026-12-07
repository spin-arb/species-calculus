#!/usr/bin/env python3
"""Finite witnesses for library/laws/ch1-exercises.md (bll-2013 ch. 1: Examples 1.1, 1.2;
Exercises 1.1, 1.3-1.5, 1.7, 1.9, 1.20-1.22).

Species defined by axioms are realised by generating every relational structure of the right shape
on a finite set and filtering by the axiom predicate; transport is the image of the relation under
the bijection. Counts are compared with values obtained by an independent route (a recurrence or a
closed formula proved in the record), never with the predicate's own output. Series statements are
checked with exact rational arithmetic on truncated multivariate polynomials.

Usage: python3 witness.py [--mutate NAME] [--emit DIR]; exit 0 iff every check passes.
A mutation must make it exit 1. --emit writes the Ex. 1.9 lists as TSV into DIR.
"""
import itertools, math, random, sys
from fractions import Fraction
from collections import Counter, defaultdict

MUT = sys.argv[sys.argv.index('--mutate') + 1] if '--mutate' in sys.argv else None
EMIT = sys.argv[sys.argv.index('--emit') + 1] if '--emit' in sys.argv else None
CHECKS = 0
FAIL = []
FAMILY = Counter()


def check(cond, label):
    global CHECKS
    CHECKS += 1
    FAMILY[label.split(':')[0]] += 1
    if not cond:
        FAIL.append(label)


def perms(n):
    return list(itertools.permutations(range(n)))


def compose(t, s):  # (t o s)(i) = t[s[i]]
    return tuple(t[s[i]] for i in range(len(s)))


def inverse(s):
    r = [0] * len(s)
    for i, j in enumerate(s):
        r[j] = i
    return tuple(r)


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
    c = Counter(len(x) for x in cycles(p))
    return tuple(c.get(k, 0) for k in range(1, len(p) + 1))


def class_reps(n):
    reps = {}
    for p in perms(n):
        reps.setdefault(ctype(p), p)
    return reps


# ---------- generic relational transport ----------
# A structure is a frozenset of "atoms"; an atom is an element, a tuple of elements, or a frozenset
# of elements. Transport applies sigma (a dict or a tuple) inside each atom.

def tr_atom(sig, a):
    if isinstance(a, frozenset):
        return frozenset(tr_atom(sig, x) for x in a)
    if isinstance(a, tuple):
        return tuple(tr_atom(sig, x) for x in a)
    return sig[a]


def transport(sig, s):
    return tr_atom(sig, s)


def pairs2(U):
    return [frozenset(p) for p in itertools.combinations(sorted(U), 2)]


def subsets(xs):
    xs = list(xs)
    for r in range(len(xs) + 1):
        for c in itertools.combinations(xs, r):
            yield frozenset(c)


def connected(U, edges):
    U = list(U)
    if not U:
        return False
    adj = defaultdict(set)
    for e in edges:
        a, b = tuple(e)
        adj[a].add(b); adj[b].add(a)
    seen, stack = {U[0]}, [U[0]]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y); stack.append(y)
    return len(seen) == len(U)


# ---------- species by axioms (Ex. 1.4) ----------
# Each entry: (shape generator on U, predicate on (U, s)).

def gen_graphs(U):
    for g in subsets(pairs2(U)):
        yield g


def gen_digraphs(U):
    for g in subsets([(a, b) for a in sorted(U) for b in sorted(U)]):
        yield g


def gen_endo_graphs(U):  # functional digraphs psi of (1.5)
    U = sorted(U)
    for img in itertools.product(U, repeat=len(U)):
        yield frozenset(zip(U, img))


def gen_set_systems(U):
    for fam in subsets(list(subsets(U))):
        yield fam


def gen_relations(U):
    yield from gen_digraphs(U)


def as_map(psi):
    return dict(psi)


def is_function(U, psi):
    d = defaultdict(int)
    for (a, b) in psi:
        d[a] += 1
        if a not in U or b not in U:
            return False
    return all(d[x] == 1 for x in U)


def is_perm(U, psi):
    return is_function(U, psi) and len({b for (_, b) in psi}) == len(U)


def one_cycle(U, psi):
    if not U or not is_perm(U, psi):
        return False
    m = as_map(psi)
    x0 = min(U); x = m[x0]; k = 1
    while x != x0:
        x = m[x]; k += 1
    return k == len(U)


def is_partition(U, pi):
    if any(len(b) == 0 for b in pi):
        return False
    tot = [x for b in pi for x in b]
    return len(tot) == len(set(tot)) and set(tot) == set(U)


def is_total_order(U, r):
    # reflexive, antisymmetric, transitive, total
    for a in U:
        if (a, a) not in r:
            return False
    for a in U:
        for b in U:
            if a != b and ((a, b) in r) == ((b, a) in r):
                return False
            for c in U:
                if (a, b) in r and (b, c) in r and (a, c) not in r:
                    return False
    return all(a in U and b in U for (a, b) in r)


def is_tree(U, g):
    return connected(U, g) and len(g) == len(U) - 1


SPECIES = {
    'Gc': (gen_graphs, lambda U, g: connected(U, g), 5),
    'D': (gen_digraphs, lambda U, g: True, 3),
    'a': (gen_graphs, is_tree, 5),
    'P': (lambda U: (frozenset([S]) for S in subsets(U)), lambda U, s: True, 5),   # subset S wrapped
    'Par': (gen_set_systems, is_partition, 4),
    'Inv': (gen_endo_graphs, lambda U, p: is_function(U, p) and all(as_map(p)[as_map(p)[x]] == x for x in U), 5),
    'S': (gen_endo_graphs, is_perm, 5),
    'C': (gen_endo_graphs, one_cycle, 5),
    'L': (gen_relations, is_total_order, 3),
}


def independent_counts(name, N):
    """Counts by a route other than the predicate: recurrences or closed formulas."""
    if name == 'Gc':
        g = [2 ** (k * (k - 1) // 2) for k in range(N + 1)]
        c = [0] * (N + 1)
        for n in range(1, N + 1):  # g_n = sum_k C(n-1,k-1) c_k g_{n-k}  (component of a fixed point)
            c[n] = g[n] - sum(math.comb(n - 1, k - 1) * c[k] * g[n - k] for k in range(1, n))
        return c
    if name == 'D':
        return [2 ** (n * n) for n in range(N + 1)]
    if name == 'a':
        return [0] + [n ** (n - 2) if n >= 2 else 1 for n in range(1, N + 1)]
    if name == 'P':
        return [2 ** n for n in range(N + 1)]
    if name == 'Par':
        B = [1]
        for n in range(N):
            B.append(sum(math.comb(n, k) * B[k] for k in range(n + 1)))
        return B
    if name == 'Inv':
        t = [1, 1]
        for n in range(2, N + 1):
            t.append(t[n - 1] + (n - 1) * t[n - 2])
        return t[:N + 1]
    if name == 'S':
        return [math.factorial(n) for n in range(N + 1)]
    if name == 'C':
        return [0] + [math.factorial(n - 1) for n in range(1, N + 1)]
    if name == 'L':
        return [math.factorial(n) for n in range(N + 1)]


def run_axiom_species():
    for name, (gen, pred, N) in SPECIES.items():
        ind = independent_counts(name, N)
        if MUT == 'gc-empty' and name == 'Gc':
            ind[0] = 1
        for n in range(N + 1):
            U = list(range(n))
            Fn = [s for s in gen(U) if pred(U, s)]
            check(len(Fn) == ind[n], f'axioms-count:{name} n={n} got {len(Fn)} want {ind[n]}')
            Fset = set(Fn)
            P = perms(n)
            # (a) transport of a model is a model, onto F[U]
            for sg in P:
                img = {transport(sg, s) for s in Fn}
                check(img == Fset, f'axioms-closed:{name} n={n} sigma={sg}')
            # (b) functoriality, all pairs (n <= 3), generators otherwise
            PP = P if n <= 3 else [p for p in P if ctype(p)[0] >= n - 2]  # transpositions, 3-cycles, id
            for s in Fn[:40]:
                check(transport(tuple(range(n)), s) == s, f'axioms-id:{name}')
                for sg in PP:
                    for tg in PP:
                        check(transport(compose(tg, sg), s) == transport(tg, transport(sg, s)),
                              f'axioms-functor:{name} n={n}')
            # across three distinct label sets (Ex. 1.1's U, V, W), n <= 3
            if n <= 3:
                V = [f'v{i}' for i in range(n)]; W = [f'w{i}' for i in range(n)]
                for s in Fn[:20]:
                    for p in P:
                        sig = {i: V[p[i]] for i in range(n)}
                        for q in P:
                            tau = {V[i]: W[q[i]] for i in range(n)}
                            ts = {i: tau[sig[i]] for i in range(n)}
                            check(transport(ts, s) == transport(tau, transport(sig, s)), f'axioms-3sets:{name}')
    # End transport as image equals sigma psi sigma^-1 (pp. 10-11)
    for n in range(5):
        U = list(range(n))
        for psi in gen_endo_graphs(U):
            m = as_map(psi)
            for sg in perms(n):
                si = inverse(sg)
                conj = frozenset((v, sg[m[si[v]]]) for v in U)
                check(transport(sg, psi) == conj, 'end-conj:')


# ---------- Ex. 1.1 and Example 1.2: graphs ----------

def run_graphs():
    for n in range(6):
        U = list(range(n))
        Gn = list(gen_graphs(U))
        check(len(Gn) == 2 ** math.comb(n, 2), 'graphs-count:')
        P = perms(n) if n <= 4 else list(class_reps(n).values()) + [tuple(range(n))]
        for g in Gn if n <= 4 else Gn[::37]:
            for sg in P:
                h = transport(sg, g)
                check(all(len(e) == 2 for e in h) and len(h) == len(g), 'graphs-welldef:')
                for tg in (P if n <= 3 else P[:6]):
                    lhs = transport(compose(tg, sg), g)
                    rhs = transport(tg, h) if MUT != 'graph-functor' else transport(sg, transport(tg, g))
                    check(lhs == rhs, f'graphs-functor: n={n}')
            check(transport(tuple(range(n)), g) == g, 'graphs-id:')


# ---------- Example 1.1: a rooted tree, its transport and automorphisms ----------

def rooted_trees(U):
    """all rooted trees on U as parent maps (root -> None)"""
    U = list(U)
    out = []
    for r in U:
        rest = [x for x in U if x != r]
        for img in itertools.product(U, repeat=len(rest)):
            par = dict(zip(rest, img)); par[r] = None
            ok = True
            for x in rest:
                seen = set(); y = x
                while y is not None and y not in seen:
                    seen.add(y); y = par[y]
                if y is not None:
                    ok = False; break
            if ok:
                out.append(frozenset(par.items()))
    return out


def tr_parent(sig, t):
    return frozenset((sig[x], None if p is None else sig[p]) for x, p in t)


def canon_rooted(t):
    par = dict(t)
    ch = defaultdict(list)
    root = None
    for x, p in par.items():
        if p is None:
            root = x
        else:
            ch[p].append(x)

    def enc(x):
        return '(' + ''.join(sorted(enc(y) for y in ch[x])) + ')'
    return enc(root)


def run_example_1_1():
    U = ['a', 'b', 'c', 'd', 'e', 'f']
    # reading of Figure 1.2 (raster, printed p. 7): root d; d-a, d-c; c-b, c-f, c-e
    s = frozenset({('d', None), ('a', 'd'), ('c', 'd'), ('b', 'c'), ('f', 'c'), ('e', 'c')})
    # sigma read from the dashed arrows / vertex positions of Figure 1.2
    sigma = {'a': 'x', 'b': '4', 'c': 'u', 'd': 'v', 'e': '5', 'f': '3'}
    t = tr_parent(sigma, s)
    check(t == frozenset({('v', None), ('x', 'v'), ('u', 'v'), ('4', 'u'), ('3', 'u'), ('5', 'u')}), 'ex11-transport:')
    check(canon_rooted(t) == canon_rooted(s), 'ex11-iso:')
    auts = []
    for p in itertools.permutations(U):
        sg = dict(zip(U, p))
        if tr_parent(sg, s) == s:
            auts.append(sg)
    check(len(auts) == 6, f'ex11-aut:{len(auts)}')
    check(all(sg['a'] == 'a' and sg['d'] == 'd' and sg['c'] == 'c' for sg in auts), 'ex11-aut-support:')
    # Figure 1.4: b -> f, f -> e, e -> b (the labels at b's, f's and e's positions)
    fig14 = {'a': 'a', 'b': 'f', 'c': 'c', 'd': 'd', 'e': 'b', 'f': 'e'}
    if MUT == 'fig14':
        fig14 = {'a': 'c', 'b': 'f', 'c': 'a', 'd': 'd', 'e': 'b', 'f': 'e'}
    check(tr_parent(fig14, s) == s, 'ex11-fig14:')
    allT = rooted_trees(U)
    check(len(allT) == 6 ** 5, 'ex11-cayley:')
    orbit = [r for r in allT if canon_rooted(r) == canon_rooted(s)]
    check(len(orbit) == math.factorial(6) // 6, f'ex11-orbit:{len(orbit)}')
    check(len(orbit) == len({tr_parent(dict(zip(U, p)), s) for p in itertools.permutations(U)}), 'ex11-orbit2:')


# ---------- Ex. 1.3: E, epsilon, X, 1, 0 ----------

def run_ex_1_3():
    for n in range(6):
        U = tuple(range(n)); V = tuple(f'v{i}' for i in range(n))
        sp = {
            'E': [frozenset(U)],
            'eps': list(U),
            'X': [frozenset(U)] if n == 1 else [],
            'One': [frozenset(U)] if n == 0 else [],
            'Zero': [],
        }
        fixpred = {
            'E': lambda c: 1, 'eps': lambda c: c[0] if n else 0,
            'X': lambda c: 1 if n == 1 else 0, 'One': lambda c: 1 if n == 0 else 0, 'Zero': lambda c: 0,
        }
        if MUT == 'eps-fix':
            fixpred['eps'] = lambda c: 1
        for name, Fn in sp.items():
            for p in perms(n):
                sig = {i: V[p[i]] for i in range(n)}
                img = [tr_atom(sig, s) for s in Fn]
                check(len(set(img)) == len(Fn), f'ex13-bij:{name}')
                if name == 'E' or (name == 'X' and n == 1) or (name == 'One' and n == 0):
                    check(img == [frozenset(V)], f'ex13-E:{name}')
                if name == 'eps':
                    check(img == [V[p[i]] for i in range(n)], 'ex13-eps:')
                fx = sum(1 for s in Fn if tr_atom(p, s) == s)
                check(fx == (fixpred[name](ctype(p)) if n else (1 if name in ('E', 'One') else 0)),
                      f'ex13-fix:{name} n={n}')


# ---------- Ex. 1.5: chains ----------

def gen_chains(U):
    """axiomatic: graphs on U, connected, acyclic, max degree <= 2 (path graphs), U nonempty"""
    for g in gen_graphs(U):
        if is_tree(U, g):
            deg = Counter(x for e in g for x in e)
            if all(deg[x] <= 2 for x in U):
                yield g


def chain_of_order(lst):
    return frozenset(frozenset(lst[i:i + 2]) for i in range(len(lst) - 1))


def run_ex_1_5():
    for n in range(0, 7):
        U = list(range(n))
        Ch = list(gen_chains(U))
        want = 0 if n == 0 else (1 if n == 1 else math.factorial(n) // 2)
        check(len(Ch) == want, f'cha-count: n={n} {len(Ch)}')
        # forgetful map L -> Cha is natural and exactly 2-to-1 for n >= 2
        orders = list(itertools.permutations(U))
        fib = Counter(chain_of_order(o) for o in orders) if n else Counter()
        if n >= 1:
            check(set(fib) == set(Ch), 'cha-surj:')
            check(all(v == (2 if n >= 2 else 1) for v in fib.values()), 'cha-fibres:')
        if n <= 5:
            for o in orders:
                for sg in perms(n):
                    check(transport(sg, chain_of_order(o)) == chain_of_order(tuple(sg[x] for x in o)), 'cha-natural:')
        # fixed points per permutation versus the closed formula
        S = set(Ch)
        for p in (perms(n) if n <= 5 else list(class_reps(n).values())):
            fx = sum(1 for c in Ch if transport(p, c) == c)
            ty = ctype(p)
            m = ty[1] if n >= 2 else 0
            if n == 0:
                pred = 0
            elif n == 1:
                pred = 1
            elif all(x == 0 for x in ty[1:]):  # identity
                pred = math.factorial(n) // 2
            elif ty[0] == n % 2 and m == n // 2 and all(x == 0 for x in ty[2:]):
                pred = 2 ** (m - 1) * math.factorial(m)
                if MUT == 'cha-fix':
                    pred = 2 ** m * math.factorial(m)
            else:
                pred = 0
            check(fx == pred, f'cha-fix: n={n} type={ty} {fx} {pred}')
        # one isomorphism type per n >= 1
        if 1 <= n <= 6:
            orbs = set()
            rem = set(Ch)
            gens = [tuple([1, 0] + list(range(2, n)))] if n >= 2 else []
            if n >= 2:
                gens.append(tuple(list(range(1, n)) + [0]))
            while rem:
                x = rem.pop(); stack = [x]; orb = {x}
                while stack:
                    y = stack.pop()
                    for gg in gens:
                        z = transport(gg, y)
                        if z not in orb:
                            orb.add(z); stack.append(z)
                rem -= orb; orbs.add(frozenset(orb))
            check(len(orbs) == 1, 'cha-types:')
            # 2.Cha_n is not isomorphic to L_n as S_n-sets for n >= 2: L is free, Cha is not
            if n >= 2:
                check(any(transport(p, c) == c for c in Ch for p in perms(n) if p != tuple(range(n))), 'cha-not-free:')


# ---------- Ex. 1.7: octopuses ----------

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


def gen_octopuses(U):
    """constructive description: a cyclic order on a nonempty set of tentacles, each tentacle a
    linear order (head first) of a block of a partition of U.  Encoded as the functional digraph
    'next towards the body': head -> head of the next tentacle on the cycle; other -> predecessor."""
    out = set()
    for pi in set_partitions(U):
        if not pi:
            continue
        for lists in itertools.product(*[list(itertools.permutations(b)) for b in pi]):
            heads = [l[0] for l in lists]
            k = len(lists)
            first = lists[0]
            for rest in itertools.permutations(range(1, k)):
                cyc = [0] + list(rest)
                psi = {}
                for i, j in enumerate(cyc):
                    psi[lists[j][0]] = lists[cyc[(i + 1) % k]][0]
                for l in lists:
                    for a, b in zip(l[1:], l[:-1]):
                        psi[a] = b
                out.add(frozenset(psi.items()))
    return out


def recurrent(m):
    rec = set()
    for x in m:
        y = x
        for _ in range(len(m)):
            y = m[y]
        rec.add(y)
    # close under m
    r = set()
    for y in rec:
        z = y
        while z not in r:
            r.add(z); z = m[z]
    return r


def is_octopus_endo(U, psi):
    """axiomatic: a connected endofunction in which every point has at most one non-recurrent preimage"""
    if not U:
        return False
    m = as_map(psi)
    g = {frozenset((a, b)) for a, b in m.items() if a != b}
    if not connected(U, g) and len(U) > 1:
        return False
    rec = recurrent(m)
    pre = Counter(m[x] for x in U if x not in rec)
    lim = 1 if MUT != 'oct-axiom' else 2
    return all(pre[y] <= lim for y in U)


def run_ex_1_7():
    for n in range(0, 6):
        U = list(range(n))
        cons = gen_octopuses(U)
        want = 0 if n == 0 else math.factorial(n - 1) * (2 ** n - 1)
        check(len(cons) == want, f'oct-count: n={n} {len(cons)} {want}')
        ax = {psi for psi in gen_endo_graphs(U) if is_octopus_endo(U, psi)}
        check(ax == cons, f'oct-axioms: n={n} {len(ax)} {len(cons)}')
        for sg in perms(n):
            check({transport(sg, s) for s in cons} == cons, 'oct-closed:')
    # Lah-number route: sum_k C(n-1,k-1) n!/k! (k-1)!
    for n in range(1, 12):
        lah = sum(math.comb(n - 1, k - 1) * math.factorial(n) // math.factorial(k) * math.factorial(k - 1)
                  for k in range(1, n + 1))
        check(lah == math.factorial(n - 1) * (2 ** n - 1), 'oct-lah:')


# ---------- Ex. 1.9: trees on small sets and unlabelled trees ----------

def canon_free(n, edges):
    adj = defaultdict(list)
    for e in edges:
        a, b = tuple(e)
        adj[a].append(b); adj[b].append(a)
    # centre(s)
    deg = {x: len(adj[x]) for x in range(n)}
    leaves = [x for x in range(n) if deg[x] <= 1]
    rem = n
    removed = set()
    while rem > 2:
        new = []
        for x in leaves:
            removed.add(x); rem -= 1
            for y in adj[x]:
                if y not in removed:
                    deg[y] -= 1
                    if deg[y] == 1:
                        new.append(y)
        leaves = new
    centres = [x for x in range(n) if x not in removed]

    def enc(x, p):
        return '(' + ''.join(sorted(enc(y, x) for y in adj[x] if y != p)) + ')'
    return min(enc(c, None) for c in centres)


def rooted_counts(N):
    # r_n: rooted unlabelled trees (A000081 recurrence)
    r = [0, 1]
    for n in range(1, N):
        s = 0
        for k in range(1, n + 1):
            s += sum(d * r[d] for d in range(1, k + 1) if k % d == 0) * r[n - k + 1]
        r.append(s // n)
    return r


def run_ex_1_9():
    rows_a, rows_b = [], []
    for n in range(0, 5):
        U = list(range(1, n + 1))
        T = [g for g in gen_graphs(U) if is_tree(U, g)]
        want = 0 if n == 0 else n ** (n - 2) if n >= 2 else 1
        check(len(T) == want, f'trees-labelled: n={n}')
        for g in sorted(T, key=lambda g: sorted(tuple(sorted(e)) for e in g)):
            rows_a.append((n, ' '.join(f'{a}-{b}' for a, b in sorted(tuple(sorted(e)) for e in g)) or '(single vertex)'))
    # unlabelled up to 7 vertices: orbits of labelled trees via Pruefer sequences
    r = rooted_counts(8)
    for n in range(1, 8):
        types = Counter()
        if n <= 2:
            seqs = [()]
        else:
            seqs = itertools.product(range(n), repeat=n - 2)
        for seq in seqs:
            edges = pruefer_to_edges(n, seq)
            types[canon_free(n, edges)] += 1
        # Otter: t_n = r_n - (1/2)(sum_{i+j=n} r_i r_j - [n even] r_{n/2})
        conv = sum(r[i] * r[n - i] for i in range(1, n))
        otter = r[n] - (conv - (r[n // 2] if n % 2 == 0 else 0)) // 2
        if MUT == 'otter':
            otter += 1
        check(len(types) == otter, f'trees-unlabelled: n={n} {len(types)} {otter}')
        check(sum(types.values()) == (n ** (n - 2) if n >= 2 else 1), 'trees-pruefer:')
        # orbit sizes are n!/|Aut|, Aut by brute force for n <= 6
        for code, cnt in sorted(types.items()):
            edges = edges_from_code(code)
            if n <= 6:
                es = {frozenset(e) for e in edges}
                aut = sum(1 for p in perms(n) if transport(p, frozenset(es)) == frozenset(es))
                check(cnt * aut == math.factorial(n), 'trees-aut:')
            degs = Counter(x for e in edges for x in e)
            rows_b.append((n, code, cnt, len(edges), max(degs.values()) if degs else 0))
    if EMIT:
        with open(f'{EMIT}/trees-labelled.tsv', 'w') as f:
            f.write('n\tedges (vertex set {1..n})\n')
            for n, e in rows_a:
                f.write(f'{n}\t{e}\n')
        with open(f'{EMIT}/trees-unlabelled.tsv', 'w') as f:
            f.write('n\tcanonical_centre_code\tlabelled_count\tedges\tmax_degree\n')
            for row in rows_b:
                f.write('\t'.join(map(str, row)) + '\n')


def pruefer_to_edges(n, seq):
    if n == 1:
        return []
    if n == 2:
        return [(0, 1)]
    deg = [1] * n
    for x in seq:
        deg[x] += 1
    edges = []
    for x in seq:
        leaf = min(i for i in range(n) if deg[i] == 1)
        edges.append((leaf, x)); deg[leaf] -= 1; deg[x] -= 1
    u, v = [i for i in range(n) if deg[i] == 1]
    edges.append((u, v))
    return edges


def edges_from_code(code):
    edges, stack, nxt = [], [], 0
    for ch in code:
        if ch == '(':
            v = nxt; nxt += 1
            if stack:
                edges.append((stack[-1], v))
            stack.append(v)
        else:
            stack.pop()
    return edges


# ---------- truncated multivariate series over Q ----------

def series_random(k, deg, rng, density=0.7):
    out = {}
    for e in itertools.product(range(deg + 1), repeat=k):
        if rng.random() < density:
            out[e] = Fraction(rng.choice([-1, 1]) * rng.randint(1, 9), rng.randint(1, 5))
    return out


def op_euler(h, i, c):  # (x_i d/dx_i - c) h
    return {e: (e[i] - c) * v for e, v in h.items() if (e[i] - c) * v != 0}


def add(a, b, s=1):
    out = dict(a)
    for e, v in b.items():
        out[e] = out.get(e, 0) + s * v
    return {e: v for e, v in out.items() if v != 0}


def scale(a, s):
    return {e: s * v for e, v in a.items() if s * v != 0}


def shift(a, m):
    return {tuple(x + y for x, y in zip(e, m)): v for e, v in a.items()}


def op_D(h, n, squared=True):
    out = {}
    for i in range(len(n)):
        t = op_euler(h, i, n[i])
        if squared:
            t = op_euler(t, i, n[i])
        out = add(out, t)
    return out


def partial(h, i):
    out = {}
    for e, v in h.items():
        if e[i] > 0:
            f = list(e); f[i] -= 1
            out[tuple(f)] = out.get(tuple(f), 0) + e[i] * v
    return {e: v for e, v in out.items() if v != 0}


def run_ex_1_20_21():
    rng = random.Random(20261207)
    # 1.20 a) linearity of c_n [x^n]; b) c_n [x^n] H = c_n / prod n_i! * (prod d_i^{n_i} H)(0)
    for trial in range(60):
        k = rng.randint(1, 3)
        H = series_random(k, 4, rng); G = series_random(k, 4, rng)
        a, b = Fraction(rng.randint(-5, 5)), Fraction(rng.randint(-5, 5), 3)
        n = tuple(rng.randint(0, 4) for _ in range(k))
        c = Fraction(rng.randint(1, 7))
        ext = lambda S: c * S.get(n, 0)
        check(ext(add(scale(H, a), scale(G, b))) == a * ext(H) + b * ext(G), 'ex120-linear:')
        D = H
        for i in range(k):
            for _ in range(n[i]):
                D = partial(D, i)
        den = math.prod(math.factorial(x) for x in n)
        val = D.get(tuple([0] * k), 0)
        if MUT == 'ex120-diff':
            den = 1
        check(c * Fraction(val) / den == ext(H), 'ex120-diff:')
    # 1.21 a) univariate, over Q
    for trial in range(80):
        n = rng.randint(0, 5)
        u = series_random(1, 9, rng)
        u.pop((n,), None)
        # solve w_k = u_k/(k-n), k != n; w_n free
        w = {e: v / (e[0] - n) for e, v in u.items()}
        w[(n,)] = Fraction(rng.randint(-3, 3))
        img = op_D(w, (n,), squared=False)
        check(img == u, 'ex121a-solve:')
        w2 = series_random(1, 9, rng)
        check(op_D(w2, (n,), squared=False).get((n,), 0) == 0, 'ex121a-converse:')
    # 1.21 a) fails without a Q-algebra hypothesis: over F_p, u = t^{n+p} is not t w' - n w
    for p in (2, 3):
        for n in range(3):
            deg = n + p
            target = {(n + p,): 1}
            found = False
            for coeffs in itertools.product(range(p), repeat=deg + 2):
                w = {(i,): coeffs[i] for i in range(deg + 2) if coeffs[i]}
                img = {e: v % p for e, v in op_D(w, (n,), squared=False).items() if v % p}
                img = {e: v for e, v in img.items() if e[0] <= deg}
                if img == target:
                    found = True; break
            check(not found, f'ex121a-charp: p={p} n={n}')
    # over Z: u = t^{n+2} needs w_{n+2} = 1/2
    check(Fraction(1, 2).denominator != 1, 'ex121a-Z:')
    # 1.21 b) n_{<n-k>} u - t^{n-k} v = t w' - n w  iff  n![t^n]u = k![t^k]v
    for trial in range(80):
        n = rng.randint(0, 6); k = rng.randint(0, n)
        u = series_random(1, 9, rng); v = series_random(1, 9, rng)
        if trial % 2 == 0:  # force equality
            u[(n,)] = Fraction(math.factorial(k), math.factorial(n)) * v.get((k,), 0)
            u = {e: x for e, x in u.items() if x != 0}
        holds = math.factorial(n) * u.get((n,), 0) == math.factorial(k) * v.get((k,), 0)
        falling = Fraction(math.factorial(n), math.factorial(k))
        if MUT == 'ex121b-falling':
            falling = Fraction(math.factorial(n))
        lhs = add(scale(u, falling), shift(v, (n - k,)), -1)
        check((lhs.get((n,), 0) == 0) == holds, 'ex121b:')
        if holds:
            w = {e: x / (e[0] - n) for e, x in lhs.items() if e[0] != n}
            check(op_D(w, (n,), squared=False) == lhs, 'ex121b-solve:')
    # 1.21 c) multivariate with squares, and the unsquared operator fails for k >= 2
    for trial in range(60):
        kk = rng.randint(1, 3)
        n = tuple(rng.randint(0, 3) for _ in range(kk))
        h = series_random(kk, 5, rng); h.pop(n, None)
        w = {e: v / sum((a - b) ** 2 for a, b in zip(e, n)) for e, v in h.items()}
        check(op_D(w, n) == h, 'ex121c-solve:')
        w2 = series_random(kk, 5, rng)
        check(op_D(w2, n).get(n, 0) == 0, 'ex121c-converse:')
    for n in [(1, 1), (0, 2), (2, 1, 3)]:
        m = list(n); i = next(j for j in range(len(n)) if n[j] >= 1); m[i] -= 1; m[(i + 1) % len(n)] += 1
        m = tuple(m)
        # x^m has zero x^n coefficient, but sum_i (x_i d_i - n_i) kills x^m, so x^m is not in the unsquared image
        check(sum(a - b for a, b in zip(m, n)) == 0 and m != n, 'ex121c-unsquared:')
        check(op_D({m: Fraction(1)}, n, squared=False) == {}, 'ex121c-unsquared-kernel:')
        check(op_D({m: Fraction(1)}, n, squared=True) != {}, 'ex121c-squared-ok:')
    # 1.21 d) c_n [x^n]u = c_m [x^m]v iff c_n x^m u - c_m x^n v in image of sum (x_i d_i - n_i - m_i)^2,
    # and, when m <= n, iff (c_n/c_m) u - x^{n-m} v in image of sum (x_i d_i - n_i)^2
    for trial in range(80):
        kk = rng.randint(1, 3)
        n = tuple(rng.randint(0, 3) for _ in range(kk)); m = tuple(rng.randint(0, 3) for _ in range(kk))
        cn, cm = Fraction(rng.randint(1, 9), rng.randint(1, 4)), Fraction(rng.randint(1, 9), rng.randint(1, 4))
        u = series_random(kk, 4, rng); v = series_random(kk, 4, rng)
        if trial % 2 == 0:
            u[n] = cm * v.get(m, 0) / cn
            u = {e: x for e, x in u.items() if x != 0}
        holds = cn * u.get(n, 0) == cm * v.get(m, 0)
        nm = tuple(a + b for a, b in zip(n, m))
        lhs = add(scale(shift(u, m), cn), scale(shift(v, n), cm), -1)
        check((lhs.get(nm, 0) == 0) == holds, 'ex121d-general:')
        if holds:
            w = {e: x / sum((a - b) ** 2 for a, b in zip(e, nm)) for e, x in lhs.items()}
            check(op_D(w, nm) == lhs, 'ex121d-solve:')
        if all(b <= a for a, b in zip(n, m)):
            nmin = tuple(a - b for a, b in zip(n, m))
            l2 = add(scale(u, cn / cm), shift(v, nmin), -1)
            check((l2.get(n, 0) == 0) == holds, 'ex121d-ordered:')


# ---------- Ex. 1.22: limits ----------

def fix_counts_S(n):
    """fix S[sigma] = |centraliser| = z_type, for each sigma in S_n"""
    return {p: math.prod(k ** m * math.factorial(m) for k, m in enumerate(ctype(p), 1)) for p in perms(n)}


def Z_coeffs(fixfun, N):
    """Z_F as {type: coefficient}, weight <= N, via Burnside sum over S_n"""
    Z = {}
    for n in range(N + 1):
        acc = Counter()
        for p in perms(n):
            acc[ctype(p)] += fixfun(n, p)
        for t, v in acc.items():
            if v:
                Z[(n, t)] = Fraction(v, math.factorial(n))
    return Z


def run_ex_1_22():
    N = 5
    fixS = lambda n, p: math.prod(k ** m * math.factorial(m) for k, m in enumerate(ctype(p), 1))
    ZS = Z_coeffs(fixS, N)
    for M in range(N + 1):
        trunc = lambda n, p, M=M: fixS(n, p) if n <= (M if MUT != 'trunc' else M + 1) else 0
        ZT = Z_coeffs(trunc, N)
        # contact of order N' for all N' <= M; not of order M+1 (when M < N)
        for K in range(N + 1):
            agree = all(ZT.get(key, 0) == ZS.get(key, 0) for key in set(ZT) | set(ZS) if key[0] <= K)
            check(agree == (K <= M), f'ex122-contact: M={M} K={K}')
    # the converse fails for generating series: L(x) = S(x) but L and S are not isomorphic (n = 2)
    lt = [1 for n in range(N + 1)]  # L has one type on each n
    from math import comb
    st = []
    for n in range(N + 1):
        st.append(len({ctype(p) for p in perms(n)}))
    check(lt[2] != st[2], 'ex122-converse:')


def main():
    run_graphs()
    run_example_1_1()
    run_ex_1_3()
    run_axiom_species()
    run_ex_1_5()
    run_ex_1_7()
    run_ex_1_9()
    run_ex_1_20_21()
    run_ex_1_22()
    for fam, c in sorted(FAMILY.items()):
        print(f'{fam:28s} {c}')
    print(f'checks: {CHECKS}, failures: {len(FAIL)}')
    for f in FAIL[:20]:
        print('FAIL', f)
    sys.exit(1 if FAIL else 0)


if __name__ == '__main__':
    main()
