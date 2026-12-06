"""Exact, enumeration-based realisation of the three series of a species (bll-2013 §1.2).

A species is given by explicit structures on range(n) and an explicit transport; every series is
computed from fixed-point counts and orbit enumeration, never from a formula.  The closed forms of
the source are expanded separately by `Series` (truncated multivariate arithmetic) for comparison.

Conventions: a permutation p of range(n) is the tuple (p[0], ..., p[n-1]); act(p, s) is the
transport F[p](s).  A cycle type is the tuple (n_1, n_2, ...) of cycle counts with trailing zeros
removed; its degree is sum(i * n_i) and the degree-0 type is ().
"""
from fractions import Fraction
from itertools import permutations, combinations, product
from math import factorial


# ---------------------------------------------------------------- permutations

def compose(p, q):
    """(p o q)(i) = p[q[i]]."""
    return tuple(p[i] for i in q)


def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def cycle_type(p):
    seen = [False] * len(p)
    cnt = {}
    for i in range(len(p)):
        if not seen[i]:
            k, j = 0, i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                k += 1
            cnt[k] = cnt.get(k, 0) + 1
    m = max(cnt) if cnt else 0
    return tuple(cnt.get(k, 0) for k in range(1, m + 1))


def type_degree(t):
    return sum((i + 1) * c for i, c in enumerate(t))


def aut(t):
    r = 1
    for i, c in enumerate(t):
        r *= (i + 1) ** c * factorial(c)
    return r


def types_of_degree(n):
    """All cycle types of degree n, as trimmed tuples."""
    out = []

    def rec(k, rem, cur):
        if rem == 0:
            t = list(cur)
            while t and t[-1] == 0:
                t.pop()
            out.append(tuple(t))
            return
        if k > rem:
            return
        for c in range(rem // k + 1):
            rec(k + 1, rem - k * c, cur + [c])

    rec(1, n, [])
    return sorted(set(out))


def representative(t):
    """A permutation of range(degree) of cycle type t."""
    p, base = [], 0
    for i, c in enumerate(t):
        k = i + 1
        for _ in range(c):
            p += [base + (j + 1) % k for j in range(k)]
            base += k
    return tuple(p)


def partitions_count(n):
    return len(types_of_degree(n))


# ---------------------------------------------------------------- species

class Species:
    def __init__(self, name, structs, act):
        self.name, self._structs, self.act = name, structs, act
        self._cache = {}

    def structs(self, n):
        if n not in self._cache:
            self._cache[n] = list(self._structs(n))
        return self._cache[n]


def _conj(p, s):  # p s p^-1 for s a permutation or an endofunction
    r = [0] * len(s)
    for i in range(len(s)):
        r[p[i]] = p[s[i]]
    return tuple(r)


def zero():
    return Species("0", lambda n: [], lambda p, s: s)


def one():
    return Species("1", lambda n: [()] if n == 0 else [], lambda p, s: s)


def X():
    return Species("X", lambda n: ["x"] if n == 1 else [], lambda p, s: s)


def E():
    return Species("E", lambda n: [()], lambda p, s: s)


def eps():
    return Species("eps", lambda n: list(range(n)), lambda p, s: p[s])


def L():
    return Species("L", lambda n: list(permutations(range(n))), lambda p, s: tuple(p[i] for i in s))


def S():
    return Species("S", lambda n: list(permutations(range(n))), _conj)


def C():
    def structs(n):
        out = []
        if n == 0:
            return out
        for rest in permutations(range(1, n)):
            order = (0,) + rest
            s = [0] * n
            for a, b in zip(order, order[1:] + (0,)):
                s[a] = b
            out.append(tuple(s))
        return out
    return Species("C", structs, _conj)


def powerset():
    def structs(n):
        return [frozenset(c) for k in range(n + 1) for c in combinations(range(n), k)]
    return Species("P", structs, lambda p, s: frozenset(p[i] for i in s))


def _set_partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for part in _set_partitions(rest):
        yield [[first]] + part
        for i in range(len(part)):
            yield part[:i] + [[first] + part[i]] + part[i + 1:]


def Par():
    return Species("Par",
                   lambda n: [frozenset(frozenset(b) for b in part) for part in _set_partitions(list(range(n)))],
                   lambda p, s: frozenset(frozenset(p[i] for i in b) for b in s))


def Inv():
    return Species("Inv",
                   lambda n: [s for s in permutations(range(n)) if all(s[s[i]] == i for i in range(n))],
                   _conj)


def End():
    return Species("End", lambda n: list(product(range(n), repeat=n)), _conj)


def graphs():
    def structs(n):
        pairs = list(combinations(range(n), 2))
        return [frozenset(pr for pr, b in zip(pairs, bits) if b) for bits in product((0, 1), repeat=len(pairs))]
    return Species("G", structs,
                   lambda p, s: frozenset(tuple(sorted((p[a], p[b]))) for a, b in s))


def digraphs():
    def structs(n):
        pairs = [(a, b) for a in range(n) for b in range(n)]
        return [frozenset(pr for pr, b in zip(pairs, bits) if b) for bits in product((0, 1), repeat=len(pairs))]
    return Species("D", structs, lambda p, s: frozenset((p[a], p[b]) for a, b in s))


def trees():
    def structs(n):
        if n == 0:
            return []
        pairs = list(combinations(range(n), 2))
        out = []
        for es in combinations(pairs, n - 1):
            par = list(range(n))

            def find(x):
                while par[x] != x:
                    par[x] = par[par[x]]
                    x = par[x]
                return x
            ok = True
            for a, b in es:
                ra, rb = find(a), find(b)
                if ra == rb:
                    ok = False
                    break
                par[ra] = rb
            if ok:
                out.append(frozenset(es))
        return out
    return Species("a", structs, lambda p, s: frozenset(tuple(sorted((p[a], p[b]))) for a, b in s))


# combinators --------------------------------------------------------------

def restrict(F, degrees, name=None):
    degrees = set(degrees)
    return Species(name or f"{F.name}|{sorted(degrees)}",
                   lambda n: F.structs(n) if n in degrees else [], F.act)


def truncate(F, N):
    return restrict(F, range(N + 1), f"{F.name}<={N}")


def plus(*Fs, name=None):
    def structs(n):
        return [(i, s) for i, F in enumerate(Fs) for s in F.structs(n)]
    return Species(name or "+".join(F.name for F in Fs), structs,
                   lambda p, t: (t[0], Fs[t[0]].act(p, t[1])))


def scale(k, F):
    return plus(*([F] * k), name=f"{k}.{F.name}")


# ---------------------------------------------------------------- the three series

def all_perms(n):
    return list(permutations(range(n)))


def fix_count(F, n, sigma):
    return sum(1 for s in F.structs(n) if F.act(sigma, s) == s)


def cycle_index_coeffs(F, n):
    """{type: fix F[sigma] / aut(type)} for the degree-n part, from fixed-point counts of one
    representative of each cycle type (valid by Exercise 1.15; that is checked separately)."""
    return {t: Fraction(fix_count(F, n, representative(t)), aut(t)) for t in types_of_degree(n)}


def cycle_index_coeffs_full(F, n):
    """The defining sum (1/n!) sum over ALL sigma in S_n, regrouped by cycle type; independent of
    Exercise 1.15."""
    acc = {}
    for sigma in all_perms(n):
        t = cycle_type(sigma)
        acc[t] = acc.get(t, 0) + fix_count(F, n, sigma)
    return {t: Fraction(v, factorial(n)) for t, v in acc.items()}


def orbit_partition(F, n):
    """Orbits of S_n on F[n] by direct closure under the transposition/cycle generators."""
    structs = F.structs(n)
    index = {s: i for i, s in enumerate(structs)}
    if n >= 2:
        gens = [tuple([1, 0] + list(range(2, n))), tuple(list(range(1, n)) + [0])]
    else:
        gens = [tuple(range(n))]
    seen = [-1] * len(structs)
    orbits = []
    for i in range(len(structs)):
        if seen[i] >= 0:
            continue
        orb, stack = [i], [i]
        seen[i] = len(orbits)
        while stack:
            j = stack.pop()
            for g in gens:
                k = index[F.act(g, structs[j])]
                if seen[k] < 0:
                    seen[k] = len(orbits)
                    orb.append(k)
                    stack.append(k)
        orbits.append(orb)
    return orbits


def labelled(F, n):
    return len(F.structs(n))


def typecount(F, n):
    return len(orbit_partition(F, n))


# ---------------------------------------------------------------- truncated multivariate series

class Series:
    """Series in x_1, x_2, ... truncated at weight N (weight of x_i is i); keys are cycle types."""

    def __init__(self, N, terms=None):
        self.N, self.t = N, {k: v for k, v in (terms or {}).items() if v != 0}

    @staticmethod
    def const(N, c):
        return Series(N, {(): Fraction(c)})

    @staticmethod
    def var(N, i):
        t = tuple([0] * (i - 1) + [1])
        return Series(N, {t: Fraction(1)}) if i <= N else Series(N)

    def __add__(self, o):
        r = dict(self.t)
        for k, v in o.t.items():
            r[k] = r.get(k, 0) + v
        return Series(self.N, r)

    def scale(self, c):
        return Series(self.N, {k: v * c for k, v in self.t.items()})

    def __mul__(self, o):
        r = {}
        for a, u in self.t.items():
            for b, v in o.t.items():
                m = max(len(a), len(b))
                k = tuple((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(m))
                if type_degree(k) <= self.N:
                    r[k] = r.get(k, 0) + u * v
        return Series(self.N, r)

    def exp(self):
        """exp of a series with zero constant term."""
        assert self.t.get((), 0) == 0
        res, term = Series.const(self.N, 1), Series.const(self.N, 1)
        for m in range(1, self.N + 1):
            term = (term * self).scale(Fraction(1, m))
            res = res + term
        return res

    def geometric(self):
        """1/(1-u) for u with zero constant term."""
        assert self.t.get((), 0) == 0
        res, term = Series.const(self.N, 1), Series.const(self.N, 1)
        for _ in range(self.N):
            term = term * self
            res = res + term
        return res

    def degree_part(self, n):
        return {k: v for k, v in self.t.items() if type_degree(k) == n}

    def specialise_labelled(self, n):
        """Z(x, 0, 0, ...) coefficient at x^n, as the exponential coefficient n! [x^n]."""
        return self.t.get(tuple([n]) if n else (), Fraction(0)) * factorial(n)

    def specialise_type(self, n):
        """Z(x, x^2, x^3, ...) coefficient at x^n: the sum of all coefficients of degree n."""
        return sum(self.degree_part(n).values())


# ---------------------------------------------------------------- subgroups of S_n, marks

def _closure(gens, n):
    idp = tuple(range(n))
    group = {idp}
    frontier = [idp]
    gens = list(gens)
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in group:
                    group.add(y)
                    new.append(y)
        frontier = new
    return frozenset(group)


def subgroup_classes(n):
    """Conjugacy classes of subgroups of S_n: list of (representative frozenset, class size)."""
    G = all_perms(n)
    idp = tuple(range(n))
    subs = {frozenset([idp])}
    todo = [frozenset([idp])]
    while todo:
        H = todo.pop()
        for g in G:
            if g in H:
                continue
            K = _closure(list(H) + [g], n) if len(H) < 8 else _closure(_gens(H) + [g], n)
            if K not in subs:
                subs.add(K)
                todo.append(K)
    classes, seen = [], set()
    for H in sorted(subs, key=lambda h: (len(h), sorted(h))):
        if H in seen:
            continue
        conj = {frozenset(compose(compose(g, h), inverse(g)) for h in H) for g in G}
        seen |= conj
        classes.append((H, len(conj)))
    return classes


def _gens(H):
    """A small generating set of H (greedy)."""
    n = len(next(iter(H)))
    gens, cur = [], frozenset([tuple(range(n))])
    for h in sorted(H):
        if h not in cur:
            gens.append(h)
            cur = _closure(gens, n)
            if len(cur) == len(H):
                break
    return gens


def coset_fixed_points(H, sigma):
    """Number of fixed points of sigma on S_n/H: #{g : g^-1 sigma g in H}/|H|."""
    n = len(sigma)
    c = sum(1 for g in all_perms(n) if compose(compose(inverse(g), sigma), g) in H)
    return c // len(H)


def rank_over_Q(rows):
    m = [[Fraction(x) for x in r] for r in rows]
    rank, col = 0, 0
    ncols = len(m[0]) if m else 0
    for col in range(ncols):
        piv = next((i for i in range(rank, len(m)) if m[i][col] != 0), None)
        if piv is None:
            continue
        m[rank], m[piv] = m[piv], m[rank]
        for i in range(len(m)):
            if i != rank and m[i][col] != 0:
                f = m[i][col] / m[rank][col]
                m[i] = [a - f * b for a, b in zip(m[i], m[rank])]
        rank += 1
    return rank


def stabiliser_invariant(F, n):
    """Complete invariant of the S_n-set F[n]: sorted list of orbit sizes with the conjugacy class
    index (in subgroup_classes(n)) of the stabiliser of each orbit's first structure."""
    classes = subgroup_classes(n)
    G = all_perms(n)
    structs = F.structs(n)
    out = []
    for orb in orbit_partition(F, n):
        s = structs[orb[0]]
        stab = frozenset(g for g in G if F.act(g, s) == s)
        for ci, (H, _) in enumerate(classes):
            if len(H) == len(stab) and any(frozenset(compose(compose(g, h), inverse(g)) for h in H) == stab for g in G):
                out.append((len(orb), ci))
                break
    return sorted(out)


def count_equivariant_bijections_bruteforce(F, G, n):
    """All |F[n]|! bijections, tested for equivariance on every sigma in S_n (no shortcuts)."""
    A, B = F.structs(n), G.structs(n)
    m = len(A)
    if m != len(B):
        return 0
    ib = {s: i for i, s in enumerate(B)}
    perms = all_perms(n)
    ta = [[A.index(F.act(p, s)) for s in A] for p in perms]
    tb = [[ib[G.act(p, s)] for s in B] for p in perms]
    count = 0
    for alpha in permutations(range(m)):
        if all(alpha[ta[k][i]] == tb[k][alpha[i]] for k in range(len(perms)) for i in range(m)):
            count += 1
    return count
