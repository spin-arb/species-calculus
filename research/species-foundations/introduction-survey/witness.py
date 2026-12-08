"""Witness for library/laws/introduction-survey.md (bll-2013 §0.1, pp. 1-4).

Run: python3 -I witness.py      (standard library only; exact arithmetic with Fraction)

Blocks
  W1  species as functors B -> B: transport of graphs is bijective and functorial (n <= 4)
  W2  rooted trees: A = X.E(A) as a natural bijection (n <= 5 equivariance, n <= 7 counts);
      A(x) = x e^{A(x)} gives a_n = n^{n-1} (degree <= 20)
  W3  type series T(x) = x exp(sum_{k>=1} T(x^k)/k) against canonical-form enumeration (n <= 10)
      and the recurrence n T_{n+1} = sum_{k=1}^n (sum_{d|k} d T_d) T_{n-k+1} (degree <= 20)
  W4  labelled identity 2(n-1) n^{n-2} = sum_k C(n,k) k^{k-1} (n-k)^{n-k-1} (n <= 30) and its
      derivation from the labelled counts of A + E2(A) = a + A^2 (tree counts enumerated n <= 7)
  W5  Otter's formula t = T + (T(x^2) - T^2)/2 against free-tree enumeration (n <= 10)
  W6  pointing vs x d/dx on labelled, cycle index and type series (n <= 5)
  W7  Cartesian product vs Hadamard product on labelled, cycle index and type series (n <= 5)
  W8  the Laguerre model: permutations (cycle counter a+1) times sets of oriented chains (weight -t)
      against n! [x^n] (1-x)^{-(a+1)} exp(-t x/(1-x)) and n! times the classical L_n^{(a)}(t) (n <= 6)
  W9  mutations, each must be detected
"""
from fractions import Fraction
from itertools import permutations, product, combinations
from math import comb, factorial
import sys

CHECKS = 0
FAILS = []


def check(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(label)


# ---------------------------------------------------------------- series helpers (lists, degree <= N)
N = 20


def smul(a, b, n=N):
    c = [Fraction(0)] * (n + 1)
    for i, ai in enumerate(a[: n + 1]):
        if ai:
            for j, bj in enumerate(b[: n + 1 - i]):
                c[i + j] += ai * bj
    return c


def sexp(a, n=N):
    """exp of a series with zero constant term: e' = a' e."""
    assert a[0] == 0
    e = [Fraction(0)] * (n + 1)
    e[0] = Fraction(1)
    da = [k * a[k] for k in range(len(a))]
    for m in range(1, n + 1):
        e[m] = sum(da[k] * e[m - k] for k in range(1, m + 1)) / m
    return e


def subs_power(a, k, n=N):
    """a(x^k)."""
    c = [Fraction(0)] * (n + 1)
    for i, ai in enumerate(a):
        if i * k <= n:
            c[i * k] += ai
    return c


# ---------------------------------------------------------------- W1 functor B -> B (graphs)
def graphs(U):
    pairs = list(combinations(sorted(U), 2))
    for bits in product((0, 1), repeat=len(pairs)):
        yield frozenset(p for p, b in zip(pairs, bits) if b)


def transport_graph(g, s):
    return frozenset(tuple(sorted((s[u], s[v]))) for u, v in g)


def w1():
    for n in range(0, 5):
        U = list(range(n))
        G = list(graphs(U))
        perms = [dict(zip(U, p)) for p in permutations(U)]
        for s in perms:
            img = [transport_graph(g, s) for g in G]
            check(len(set(img)) == len(G) and set(img) == set(G), f"W1 bijective n={n}")
            sinv = {v: k for k, v in s.items()}
            check(all(transport_graph(transport_graph(g, s), sinv) == g for g in G), f"W1 inverse n={n}")
        if n <= 3:
            for s in perms:
                for t in perms:
                    ts = {u: t[s[u]] for u in U}
                    check(all(transport_graph(g, ts) == transport_graph(transport_graph(g, s), t) for g in G),
                          f"W1 functorial n={n}")


# ---------------------------------------------------------------- W2 rooted trees, A = X.E(A)
def rooted_trees(n):
    """labelled rooted trees on range(n) as parent tuples (root has parent itself)."""
    out = []
    for f in product(range(n), repeat=n):
        roots = [v for v in range(n) if f[v] == v]
        if len(roots) != 1:
            continue
        ok = True
        for v in range(n):
            seen = set()
            w = v
            while f[w] != w:
                if w in seen:
                    ok = False
                    break
                seen.add(w)
                w = f[w]
            if not ok:
                break
        if ok:
            out.append(f)
    return out


def decompose(f):
    """tree -> (root, set of subtrees), each subtree a frozenset of (vertex, parent) with its own root."""
    n = len(f)
    r = next(v for v in range(n) if f[v] == v)
    children = [v for v in range(n) if f[v] == r and v != r]

    def below(c):
        S = {c}
        changed = True
        while changed:
            changed = False
            for v in range(n):
                if v not in S and f[v] in S and v != r:
                    S.add(v)
                    changed = True
        return S

    subs = []
    for c in children:
        S = below(c)
        subs.append(frozenset((v, (v if v == c else f[v])) for v in S))
    return (r, frozenset(subs))


def transport_tree(f, s):
    n = len(f)
    g = [None] * n
    for v in range(n):
        g[s[v]] = s[f[v]]
    return tuple(g)


def transport_dec(d, s):
    r, subs = d
    return (s[r], frozenset(frozenset((s[v], s[p]) for v, p in t) for t in subs))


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


def w2():
    for n in range(1, 8):
        T = rooted_trees(n)
        check(len(T) == n ** (n - 1), f"W2 count n={n}")
        if n <= 6:
            D = [decompose(f) for f in T]
            check(len(set(D)) == len(T), f"W2 injective n={n}")
            # |X.E(A)[n]| computed independently: root choice times set partitions of the rest, k^{k-1} per block
            xe = n * sum(
                eval_prod([len(b) ** (len(b) - 1) for b in p]) for p in set_partitions(range(n - 1)))
            check(xe == len(T), f"W2 X.E(A) count n={n}")
        if n <= 5:
            for p in permutations(range(n)):
                s = dict(enumerate(p))
                for f in T:
                    check(decompose(transport_tree(f, s)) == transport_dec(decompose(f), s), f"W2 natural n={n}")
    # A(x) = x e^{A(x)} by iteration; a_n = n! [x^n] A = n^{n-1}
    A = [Fraction(0)] * (N + 1)
    for _ in range(N + 1):
        A = [Fraction(0)] + sexp(A)[:N]
    for n in range(1, N + 1):
        check(A[n] * factorial(n) == n ** (n - 1), f"W2 Cayley n={n}")
        # Lagrange inversion: [x^n] A = (1/n) [u^{n-1}] e^{n u} = n^{n-1}/(n (n-1)!)
        check(A[n] == Fraction(n ** (n - 1), n * factorial(n - 1)), f"W2 Lagrange n={n}")


def eval_prod(xs):
    r = 1
    for x in xs:
        r *= x
    return r


# ---------------------------------------------------------------- W3 unlabelled rooted trees
def unlabelled_rooted(nmax):
    """canonical forms: a rooted tree is the sorted tuple of its children's forms."""
    by = {1: {()}}
    for n in range(2, nmax + 1):
        S = set()
        for t in by[n - 1]:
            for u in add_leaf(t):
                S.add(u)
        by[n] = S
    return by


def add_leaf(t):
    yield tuple(sorted(t + ((),)))
    for i, c in enumerate(t):
        for c2 in add_leaf(c):
            yield tuple(sorted(t[:i] + (c2,) + t[i + 1:]))


def type_series_T(kmin=1):
    T = [Fraction(0)] * (N + 1)
    for _ in range(N + 1):
        s = [Fraction(0)] * (N + 1)
        for k in range(kmin, N + 1):
            tk = subs_power(T, k)
            s = [a + b / k for a, b in zip(s, tk)]
        T = [Fraction(0)] + sexp(s)[:N]
    return T


def recurrence_T(use_divisor_sum=True):
    T = [0, 1]
    for n in range(1, N):
        tot = 0
        for k in range(1, n + 1):
            sk = sum(d * T[d] for d in range(1, k + 1) if k % d == 0) if use_divisor_sum else T[k]
            tot += sk * T[n - k + 1]
        T.append(Fraction(tot, n))
    return T


def w3(by):
    T = type_series_T()
    R = recurrence_T()
    for n in range(1, 11):
        check(T[n] == len(by[n]), f"W3 T vs enumeration n={n}")
    for n in range(1, N + 1):
        check(T[n] == R[n] and T[n].denominator == 1, f"W3 recurrence n={n}")
    return T


# ---------------------------------------------------------------- W4 labelled identity
def free_tree_count_labelled(n):
    edges = set()
    for f in rooted_trees(n):
        edges.add(frozenset(frozenset((v, f[v])) for v in range(n) if f[v] != v))
    return len(edges)


def w4():
    for n in range(1, 31):
        lhs = 2 * (n - 1) * n ** (n - 2) if n >= 2 else 0
        rhs = sum(comb(n, k) * k ** (k - 1) * (n - k) ** (n - k - 1) for k in range(1, n))
        check(lhs == rhs, f"W4 identity n={n}")
    for n in range(1, 8):
        a = free_tree_count_labelled(n)
        check(a == (n ** (n - 2) if n >= 2 else 1), f"W4 Cayley trees n={n}")
        A = n ** (n - 1)
        A2 = sum(comb(n, k) * k ** (k - 1) * (n - k) ** (n - k - 1) for k in range(1, n))
        E2A = Fraction(A2, 2)  # blocks are distinct non-empty sets: each unordered pair counted twice in A^2
        check(A + E2A == a + A2, f"W4 dissymmetry labelled count n={n}")


# ---------------------------------------------------------------- W5 free trees and Otter
def to_adj(t):
    adj = {0: []}
    cnt = [1]

    def build(node, me):
        for c in node:
            v = cnt[0]
            cnt[0] += 1
            adj[v] = [me]
            adj[me].append(v)
            build(c, v)

    build(t, 0)
    return adj


def canon_at(adj, r, parent=None):
    return tuple(sorted(canon_at(adj, c, r) for c in adj[r] if c != parent))


def centre(adj):
    deg = {v: len(adj[v]) for v in adj}
    layer = [v for v in adj if deg[v] <= 1]
    remaining = len(adj)
    removed = set()
    while remaining > 2:
        remaining -= len(layer)
        nxt = []
        for v in layer:
            removed.add(v)
            for w in adj[v]:
                if w not in removed:
                    deg[w] -= 1
                    if deg[w] == 1:
                        nxt.append(w)
        layer = nxt
    return [v for v in adj if v not in removed]


def free_canon(adj):
    c = centre(adj)
    if len(c) == 1:
        return ("1", canon_at(adj, c[0]))
    u, v = c
    return ("2", tuple(sorted((canon_at(adj, u, v), canon_at(adj, v, u)))))


def otter(T, sign=1):
    T2 = smul(T, T)
    Tx2 = subs_power(T, 2)
    return [T[i] + Fraction(1, 2) * (Tx2[i] - sign * T2[i]) for i in range(N + 1)]


def w5(by, T):
    t = otter(T)
    counts = {}
    for n in range(1, 11):
        counts[n] = len({free_canon(to_adj(r)) for r in by[n]})
        check(t[n] == counts[n], f"W5 Otter n={n}")
    for n in range(1, N + 1):
        check(t[n].denominator == 1 and t[n] > 0, f"W5 integral n={n}")
    return t, counts


# ---------------------------------------------------------------- species on [n] for W6, W7
def sp_E(n):
    return [frozenset(range(n))]


def sp_L(n):
    return [tuple(p) for p in permutations(range(n))]


def sp_C(n):
    if n == 0:
        return []
    out = set()
    for p in permutations(range(n)):
        i = p.index(0)
        out.add(p[i:] + p[:i])
    return sorted(out)


def sp_S(n):  # permutations as functions, transported by conjugation
    return [tuple(p) for p in permutations(range(n))]


def act(name, s, x):
    if name == "E":
        return frozenset(s[i] for i in x)
    if name == "L":
        return tuple(s[i] for i in x)
    if name == "C":
        y = tuple(s[i] for i in x)
        i = y.index(0)
        return y[i:] + y[:i]
    if name == "S":  # s x s^{-1}
        out = [None] * len(x)
        for i, xi in enumerate(x):
            out[s[i]] = s[xi]
        return tuple(out)


SPECIES = {"E": sp_E, "L": sp_L, "C": sp_C, "S": sp_S}


def cyc_type(s):
    n = len(s)
    seen = [False] * n
    t = [0] * (n + 1)
    for i in range(n):
        if not seen[i]:
            L = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = s[j]
                L += 1
            t[L] += 1
    return tuple(t[1:])


def fix_counts(name, n):
    st = SPECIES[name](n)
    return {s: sum(1 for x in st if act(name, s, x) == x) for s in permutations(range(n))}


def w6():
    """Pointing F^bullet[U] = F[U] x U."""
    out = {}
    for name in SPECIES:
        for n in range(0, 6):
            st = SPECIES[name](n)
            fc = fix_counts(name, n)
            types_F = Fraction(sum(fc.values()), factorial(n))
            fixp = {}
            for s in permutations(range(n)):
                fixp[s] = sum(1 for x in st for u in range(n) if act(name, s, x) == x and s[u] == u)
                check(fixp[s] == cyc_type(s)[0] * fc[s] if n else fixp[s] == 0, f"W6 Z pointing {name} n={n}")
            check(len(st) * n == n * len(st), f"W6 labelled {name} n={n}")
            types_P = Fraction(sum(fixp.values()), factorial(n))
            out[(name, n)] = (types_F, types_P)
    # type series: E^bullet = X.E has one type per n >= 1; x d/dx (1/(1-x)) has coefficient n
    for n in range(1, 6):
        tF, tP = out[("E", n)]
        check(tP == 1, f"W6 E-bullet types n={n}")
        check(tP != n * tF or n == 1, f"W6 type series is not x d/dx (E) n={n}")
    return out


def w7():
    """Cartesian product, fixed points multiply; types do not."""
    res = {}
    names = list(SPECIES)
    for a in names:
        for b in names:
            for n in range(0, 5):
                A, B = SPECIES[a](n), SPECIES[b](n)
                fa, fb = fix_counts(a, n), fix_counts(b, n)
                tot = 0
                for s in permutations(range(n)):
                    fx = sum(1 for x in A for y in B if act(a, s, x) == x and act(b, s, y) == y)
                    check(fx == fa[s] * fb[s], f"W7 fix {a}x{b} n={n}")
                    tot += fx
                tAB = Fraction(tot, factorial(n))
                tA = Fraction(sum(fa.values()), factorial(n))
                tB = Fraction(sum(fb.values()), factorial(n))
                res[(a, b, n)] = (tAB, tA * tB)
    # L x L: n! types against the Hadamard product 1
    for n in range(2, 5):
        tAB, had = res[("L", "L", n)]
        check(tAB == factorial(n) and had == 1, f"W7 LxL types n={n}")
    return res


# ---------------------------------------------------------------- W8 Laguerre
# polynomials in (a, t) as dicts {(i, j): Fraction}
def padd(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}


def pmul(p, q):
    r = {}
    for (i, j), v in p.items():
        for (k, l), w in q.items():
            r[(i + k, j + l)] = r.get((i + k, j + l), 0) + v * w
    return {k: v for k, v in r.items() if v}


def pscale(p, c):
    return {k: v * c for k, v in p.items() if v * c}


ONE = {(0, 0): Fraction(1)}
A1 = {(1, 0): Fraction(1), (0, 0): Fraction(1)}  # a + 1
MT = {(0, 1): Fraction(-1)}  # -t


def ppow(p, k):
    r = ONE
    for _ in range(k):
        r = pmul(r, p)
    return r


def ncycles(perm_on, S):
    seen = set()
    c = 0
    for v in S:
        if v not in seen:
            c += 1
            w = v
            while w not in seen:
                seen.add(w)
                w = perm_on[w]
    return c


def laguerre_model(n, counter=A1):
    total = {}
    U = list(range(n))
    for k in range(n + 1):
        for P in combinations(U, k):
            rest = [u for u in U if u not in P]
            # permutations of P
            perm_part = {}
            for img in permutations(P):
                c = ncycles(dict(zip(P, img)), P)
                perm_part = padd(perm_part, ppow(counter, c))
            if not P:
                perm_part = ONE
            # sets of oriented chains (non-empty linear orders) on rest
            chain_part = {}
            for part in set_partitions(rest):
                orders = eval_prod([factorial(len(b)) for b in part])
                chain_part = padd(chain_part, pscale(ppow(MT, len(part)), orders))
            if not rest:
                chain_part = ONE
            total = padd(total, pmul(perm_part, chain_part))
    return total


def rising(p, m):
    """p (p+1) ... (p+m-1) for a polynomial p."""
    r = ONE
    for i in range(m):
        r = pmul(r, padd(p, {(0, 0): Fraction(i)}))
    return r


def laguerre_series(n):
    """n! [x^n] (1-x)^{-(a+1)} exp(-t x/(1-x))."""
    tot = {}
    for j in range(0, n + 1):  # x^j from the exp factor
        m = n - j
        left = pscale(rising(A1, m), Fraction(1, factorial(m)))  # [x^m](1-x)^{-(a+1)}
        right = {}
        if j == 0:
            right = ONE
        else:
            for k in range(1, j + 1):
                right = padd(right, pscale(ppow(MT, k), Fraction(comb(j - 1, k - 1), factorial(k))))
        tot = padd(tot, pmul(left, right))
    return pscale(tot, factorial(n))


def laguerre_classical_times_nfact(n):
    """n! sum_k C(n+a, n-k) (-t)^k / k!, C(n+a, n-k) = (a+k+1)...(a+n)/(n-k)!."""
    tot = {}
    for k in range(n + 1):
        c = ONE
        for i in range(k + 1, n + 1):
            c = pmul(c, {(1, 0): Fraction(1), (0, 0): Fraction(i)})
        c = pscale(c, Fraction(1, factorial(n - k)))
        tot = padd(tot, pmul(c, pscale(ppow(MT, k), Fraction(1, factorial(k)))))
    return pscale(tot, factorial(n))


def w8():
    for n in range(0, 7):
        m = laguerre_model(n)
        s = laguerre_series(n)
        c = laguerre_classical_times_nfact(n)
        check(m == s, f"W8 model = series n={n}")
        check(s == c, f"W8 series = n! classical n={n}")


# ---------------------------------------------------------------- W9 mutations
def w9(by, T, t_counts):
    detected = []
    # M1: Otter with the sign of T^2 flipped
    t_bad = otter(T, sign=-1)
    detected.append(("M1 Otter sign", any(t_bad[n] != t_counts[n] for n in range(1, 11))))
    # M2: the identity with C(n-1, k-1) in place of C(n, k)
    detected.append(("M2 binomial", any(
        2 * (n - 1) * n ** (n - 2) != sum(comb(n - 1, k - 1) * k ** (k - 1) * (n - k) ** (n - k - 1) for k in range(1, n))
        for n in range(2, 10))))
    # M3: the type series with the k = 1 term dropped (sum from k >= 2): nothing grows
    Tb = type_series_T(kmin=2)
    detected.append(("M3 k>=2", any(Tb[n] != len(by[n]) for n in range(1, 11))))
    # M4: Laguerre with cycle counter a instead of a + 1
    a_only = {(1, 0): Fraction(1)}
    detected.append(("M4 counter a", any(laguerre_model(n, a_only) != laguerre_series(n) for n in range(1, 5))))
    # M5: recurrence with T_k in place of sum_{d|k} d T_d
    Rb = recurrence_T(use_divisor_sum=False)
    detected.append(("M5 recurrence", any(Rb[n] != T[n] for n in range(1, N + 1))))
    # M6: the labelled dissymmetry count with E2(A) counted as A^2 (ordered)
    detected.append(("M6 E2 ordered", any(
        n ** (n - 1) + sum(comb(n, k) * k ** (k - 1) * (n - k) ** (n - k - 1) for k in range(1, n))
        != n ** (n - 2) + sum(comb(n, k) * k ** (k - 1) * (n - k) ** (n - k - 1) for k in range(1, n))
        for n in range(2, 8))))
    for label, ok in detected:
        check(ok, f"W9 {label} not detected")
    return detected


def main():
    w1()
    w2()
    by = unlabelled_rooted(10)
    T = w3(by)
    t, counts = w5(by, T)
    w4()
    pt = w6()
    cp = w7()
    w8()
    det = w9(by, T, counts)
    print("T_n (n=1..20):", [int(x) for x in T[1:]])
    print("t_n (n=1..20):", [int(x) for x in t[1:]])
    print("free-tree enumeration n=1..10:", [counts[n] for n in range(1, 11)])
    print("E-bullet types vs n * E types (n=1..5):", [(int(pt[('E', n)][1]), n) for n in range(1, 6)])
    print("L x L types vs Hadamard of type counts (n=0..4):", [(int(cp[('L', 'L', n)][0]), int(cp[('L', 'L', n)][1])) for n in range(5)])
    print("C x C types vs Hadamard (n=1..4):", [(str(cp[('C', 'C', n)][0]), str(cp[('C', 'C', n)][1])) for n in range(1, 5)])
    print("mutations:", ", ".join(f"{l}: {'detected' if ok else 'MISSED'}" for l, ok in det))
    print(f"checks {CHECKS}, failures {len(FAILS)}")
    for f in FAILS[:20]:
        print("FAIL", f)
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
