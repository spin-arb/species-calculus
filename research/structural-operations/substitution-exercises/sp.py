"""Small exact toolkit for the substitution-exercises witness (standard library only).

Brute-force species: a species is a pair of functions
    structs(U) -> list of hashable structures on the finite label set U (a frozenset),
    transport(s, sig) -> the structure transported along sig (a dict, a bijection U -> V).
Labels may be integers or (nested) frozensets, so composites can put structures on blocks.

Cycle index series are dicts {exponent tuple (e_1, ..., e_N): Fraction}, truncated at
weighted degree sum k*e_k <= N. Nothing here encodes any source text.
"""
from fractions import Fraction
from itertools import permutations, combinations, product
from math import factorial, comb
import functools

# ---------------------------------------------------------------- labels and partitions

def key(x):
    """A total order on labels: ints, frozensets and tuples of labels."""
    if isinstance(x, int):
        return (0, x)
    if isinstance(x, frozenset):
        return (1, tuple(sorted(key(y) for y in x)))
    if isinstance(x, tuple):
        return (2, tuple(key(y) for y in x))
    raise TypeError(type(x))


def srt(xs):
    return sorted(xs, key=key)


def set_partitions(U):
    """All partitions of the finite set U into non-empty blocks (frozenset of frozensets)."""
    U = srt(U)
    if not U:
        yield frozenset()
        return
    first, rest = U[0], U[1:]
    for r in range(len(rest) + 1):
        for others in combinations(rest, r):
            block = frozenset((first,) + others)
            remaining = [x for x in rest if x not in block]
            for p in set_partitions(remaining):
                yield p | {block}


def subsets(U):
    U = srt(U)
    for r in range(len(U) + 1):
        for c in combinations(U, r):
            yield frozenset(c)


def bijections(U, V):
    U, V = srt(U), srt(V)
    for img in permutations(V):
        yield dict(zip(U, img))


def perms(n):
    return list(bijections(range(1, n + 1), range(1, n + 1)))


def cycle_type(sig):
    """Exponent vector (sigma_1, ..., sigma_n) of a permutation dict."""
    seen, ct = set(), [0] * len(sig)
    for x in sig:
        if x in seen:
            continue
        k, y = 0, x
        while y not in seen:
            seen.add(y)
            y = sig[y]
            k += 1
        ct[k - 1] += 1
    return tuple(ct)


def compose(t, s):
    """t after s."""
    return {x: t[s[x]] for x in s}


# ---------------------------------------------------------------- species

class Species:
    def __init__(self, name, structs, transport):
        self.name, self.structs, self.transport = name, structs, transport

    def on(self, n):
        return self.structs(frozenset(range(1, n + 1)))


def _setmap(s, sig):
    return frozenset(sig[x] for x in s)


X = Species("X", lambda U: [U] if len(U) == 1 else [], _setmap)
ONE = Species("1", lambda U: [U] if not U else [], _setmap)
ZERO = Species("0", lambda U: [], _setmap)
E = Species("E", lambda U: [U], _setmap)
Eplus = Species("E+", lambda U: [U] if U else [], _setmap)


def Ek(k):
    return Species(f"E{k}", lambda U: [U] if len(U) == k else [], _setmap)


def _lin(U):
    return [tuple(p) for p in permutations(srt(U))]


def _tup(s, sig):
    return tuple(sig[x] for x in s)


L = Species("L", _lin, _tup)
Lplus = Species("L+", lambda U: _lin(U) if U else [], _tup)
Lodd = Species("Lodd", lambda U: _lin(U) if len(U) % 2 == 1 else [], _tup)


def Lk(k):
    return Species(f"L{k}", lambda U: _lin(U) if len(U) == k else [], _tup)


def _cyc_canon(t):
    i = min(range(len(t)), key=lambda j: key(t[j]))
    return t[i:] + t[:i]


def _cycles(U):
    U = srt(U)
    if not U:
        return []
    first = U[0]
    return [(first,) + p for p in permutations(U[1:])]


C = Species("C", _cycles, lambda s, sig: _cyc_canon(tuple(sig[x] for x in s)))


def _pairs(s, sig):
    return frozenset((sig[a], sig[b]) for a, b in s)


def _perm_structs(U):
    U = srt(U)
    return [frozenset(zip(U, p)) for p in permutations(U)]


S = Species("S", _perm_structs, _pairs)


def _endo_structs(U):
    U = srt(U)
    return [frozenset(zip(U, p)) for p in product(U, repeat=len(U))]


End = Species("End", _endo_structs, _pairs)
Par = Species("Par", lambda U: list(set_partitions(U)),
              lambda s, sig: frozenset(_setmap(b, sig) for b in s))


def _bal(U):
    out = []
    for p in set_partitions(U):
        for order in permutations(srt(p)):
            out.append(tuple(order))
    return out


Bal = Species("Bal", _bal, lambda s, sig: tuple(_setmap(b, sig) for b in s))


def _rooted_trees(U):
    """Rooted trees on U: (root, frozenset of (child, parent) edges)."""
    U = srt(U)
    out = []
    for r in U:
        rest = [x for x in U if x != r]
        for parents in product(U, repeat=len(rest)):
            par = dict(zip(rest, parents))
            ok = True
            for x in rest:  # every vertex must reach the root
                seen, y = set(), x
                while y != r:
                    if y in seen:
                        ok = False
                        break
                    seen.add(y)
                    y = par[y]
                if not ok:
                    break
            if ok:
                out.append((r, frozenset(par.items())))
    return out


A = Species("A", _rooted_trees, lambda s, sig: (sig[s[0]], _pairs(s[1], sig)))


@functools.lru_cache(maxsize=None)
def _posets_n(n):
    """Strict partial orders on {1..n} as frozensets of pairs (a, b) meaning a < b."""
    if n == 0:
        return [frozenset()]
    out = []
    old = list(range(1, n))
    for P in _posets_n(n - 1):
        below = {x: {a for a, b in P if b == x} for x in old}
        above = {x: {b for a, b in P if a == x} for x in old}
        downs = [D for D in subsets(old) if all(below[x] <= D for x in D)]
        ups = [W for W in subsets(old) if all(above[x] <= W for x in W)]
        for D in downs:
            for W in ups:
                if D & W:
                    continue
                if not all((d, w) in P for d in D for w in W):
                    continue
                out.append(P | {(d, n) for d in D} | {(n, w) for w in W})
    return out


def _posets(U):
    U = srt(U)
    sig = dict(zip(range(1, len(U) + 1), U))
    return [_pairs(P, sig) for P in _posets_n(len(U))]


Ord = Species("Ord", _posets, _pairs)


def is_reduced(P, U):
    """bll-2013 Ex. 2.28's condition (z <= x means z < x or z = x)."""
    le = lambda a, b: a == b or (a, b) in P
    down = {x: frozenset(z for z in U if le(z, x)) for x in U}
    up = {x: frozenset(z for z in U if le(x, z)) for x in U}
    for x in U:
        for y in U:
            if down[x] | {y} == down[y] and up[x] == up[y] | {x} and x != y:
                return False
    return True


Red = Species("Red", lambda U: [P for P in _posets(U) if is_reduced(P, U)], _pairs)


def _graphs(U):
    U = srt(U)
    edges = list(combinations(U, 2))
    out = []
    for r in range(len(edges) + 1):
        for es in combinations(edges, r):
            out.append(frozenset(frozenset(e) for e in es))
    return out


def connected(G, U):
    U = set(U)
    if not U:
        return False
    start = next(iter(U))
    seen, todo = {start}, [start]
    while todo:
        x = todo.pop()
        for e in G:
            if x in e:
                for y in e:
                    if y not in seen:
                        seen.add(y)
                        todo.append(y)
    return seen == U


_gmap = lambda s, sig: frozenset(_setmap(e, sig) for e in s)
Graph = Species("G", _graphs, _gmap)
ConnGraph = Species("Gc", lambda U: [g for g in _graphs(U) if connected(g, U)], _gmap)


def _chains(U):
    """Non-oriented chains (Ex. 1.5), with one chain on the empty set and on a singleton."""
    U = srt(U)
    if len(U) <= 1:
        return [frozenset([tuple(U)])]
    return list({frozenset([p, p[::-1]]) for p in permutations(U)})


Cha = Species("Cha", _chains, lambda s, sig: frozenset(_tup(t, sig) for t in s))


# ---------------------------------------------------------------- operations

def Sum(F, G):
    return Species(f"({F.name}+{G.name})",
                   lambda U: [(0, s) for s in F.structs(U)] + [(1, s) for s in G.structs(U)],
                   lambda s, sig: (s[0], (F if s[0] == 0 else G).transport(s[1], sig)))


def Prod(F, G):
    def structs(U):
        out = []
        for U1 in subsets(U):
            U2 = U - U1
            for f in F.structs(U1):
                for g in G.structs(U2):
                    out.append((U1, f, g))
        return out

    def transport(s, sig):
        U1, f, g = s
        return (_setmap(U1, sig), F.transport(f, {x: sig[x] for x in U1}),
                G.transport(g, {x: sig[x] for x in s_minus(sig, U1)}))
    return Species(f"({F.name}*{G.name})", structs, transport)


def s_minus(sig, U1):
    return [x for x in sig if x not in U1]


def Comp(F, G):
    """Partitional composite F(G) by bll-2013 (2.11), (2.12): (pi, phi, gamma)."""
    def structs(U):
        out = []
        for pi in set_partitions(U):
            blocks = srt(pi)
            gs = [G.structs(b) for b in blocks]
            if any(not g for g in gs):
                continue
            for phi in F.structs(pi):
                for choice in product(*gs):
                    out.append((pi, phi, frozenset(zip(blocks, choice))))
        return out

    def transport(s, sig):
        pi, phi, gamma = s
        bmap = {b: _setmap(b, sig) for b in pi}
        return (frozenset(bmap.values()), F.transport(phi, bmap),
                frozenset((bmap[b], G.transport(g, {x: sig[x] for x in b})) for b, g in gamma))
    return Species(f"{F.name}({G.name})", structs, transport)


def Restrict(F, pred, name):
    return Species(name, lambda U: [s for s in F.structs(U) if pred(s, U)], F.transport)


# ---------------------------------------------------------------- checks on species

def fix_counts(F, n):
    """{cycle type: fix F[sigma]} for one representative sigma of each cycle type on [n]."""
    out = {}
    structs = F.on(n)
    for sig in perms(n):
        ct = cycle_type(sig)
        if ct in out:
            continue
        out[ct] = sum(1 for s in structs if F.transport(s, sig) == s)
    return out


def z_coeffs(F, n):
    """Coefficients of Z_F in degree n, as {exponent tuple of length N: Fraction} with N = n."""
    out = {}
    for ct, fx in fix_counts(F, n).items():
        if fx:
            zl = 1
            for k, m in enumerate(ct, start=1):
                zl *= k ** m * factorial(m)
            out[ct] = Fraction(fx, zl)
    return out


def brute_Z(F, N):
    """Z_F truncated at weighted degree N, in the Poly representation below."""
    Z = {}
    for n in range(N + 1):
        for ct, c in z_coeffs(F, n).items():
            e = tuple(ct) + (0,) * (N - len(ct))
            Z[e[:N] if N else ()] = Z.get(e[:N] if N else (), 0) + c
    return {e: c for e, c in Z.items() if c}


def iso_check(F, G, phi, n, psi=None):
    """phi: F[U] -> G[U] a bijection commuting with transport on [n] for all of S_n.

    Returns the number of elementary checks; raises AssertionError on failure."""
    fs, gs = F.on(n), G.on(n)
    images = [phi(s, frozenset(range(1, n + 1))) for s in fs]
    assert len(set(images)) == len(fs), f"{F.name}->{G.name}: not injective on [{n}]"
    assert set(images) == set(gs), f"{F.name}->{G.name}: not onto on [{n}]"
    checks = 2
    if psi is not None:
        for s, t in zip(fs, images):
            assert psi(t, frozenset(range(1, n + 1))) == s, "psi is not the inverse"
            checks += 1
    U = frozenset(range(1, n + 1))
    for sig in perms(n):
        for s, t in zip(fs, images):
            assert phi(F.transport(s, sig), U) == G.transport(t, sig), \
                f"{F.name}->{G.name}: not natural"
            checks += 1
    return checks


def functorial_check(F, n):
    """F[id] = id and F[tau sigma] = F[tau] F[sigma] on [n]; returns check count."""
    ps = perms(n)
    ident = ps[0]
    checks = 0
    for s in F.on(n):
        assert F.transport(s, ident) == s
        checks += 1
        for sig in ps:
            t = F.transport(s, sig)
            for tau in ps:
                assert F.transport(t, tau) == F.transport(s, compose(tau, sig))
                checks += 1
    return checks


# ---------------------------------------------------------------- series (Poly)

class Ring:
    """Truncated power series in x_1..x_N with weighted degree sum k e_k <= N."""

    def __init__(self, N):
        self.N = N

    def wt(self, e):
        return sum((k + 1) * a for k, a in enumerate(e))

    def zero(self):
        return {}

    def const(self, c):
        return {(0,) * self.N: Fraction(c)} if c else {}

    def var(self, k):
        if k > self.N:
            return {}
        e = [0] * self.N
        e[k - 1] = 1
        return {tuple(e): Fraction(1)}

    def add(self, *ps):
        out = {}
        for p in ps:
            for e, c in p.items():
                out[e] = out.get(e, 0) + c
        return {e: c for e, c in out.items() if c}

    def scale(self, p, c):
        return {e: c * v for e, v in p.items() if c * v}

    def mul(self, p, q):
        out = {}
        for e1, c1 in p.items():
            w1 = self.wt(e1)
            for e2, c2 in q.items():
                if w1 + self.wt(e2) > self.N:
                    continue
                e = tuple(a + b for a, b in zip(e1, e2))
                out[e] = out.get(e, 0) + c1 * c2
        return {e: c for e, c in out.items() if c}

    def pow(self, p, m):
        out = self.const(1)
        for _ in range(m):
            out = self.mul(out, p)
        return out

    def const_term(self, p):
        return p.get((0,) * self.N, Fraction(0))

    def adams(self, p, k):
        """p_k = p(x_k, x_{2k}, ...) (bll-2013 (2.14))."""
        out = {}
        for e, c in p.items():
            if self.wt(e) * k > self.N:
                continue
            ne = [0] * self.N
            for j, a in enumerate(e, start=1):
                if a:
                    ne[j * k - 1] += a
            out[tuple(ne)] = out.get(tuple(ne), 0) + c
        return out

    def subst(self, f, gs):
        """f(g_1, g_2, ...) with gs a function k -> series substituted for x_k."""
        out = {}
        cache = {}
        for e, c in f.items():
            term = self.const(c)
            for k, a in enumerate(e, start=1):
                if a:
                    if (k, a) not in cache:
                        cache[(k, a)] = self.pow(gs(k), a)
                    term = self.mul(term, cache[(k, a)])
            out = self.add(out, term)
        return out

    def pleth(self, f, g):
        """Plethystic substitution f o g (bll-2013 Def. 2.16); g has zero constant term."""
        assert not self.const_term(g)
        return self.subst(f, lambda k: self.adams(g, k))

    def exp(self, g):
        assert not self.const_term(g)
        out, term = self.const(1), self.const(1)
        for m in range(1, self.N + 1):
            term = self.scale(self.mul(term, g), Fraction(1, m))
            out = self.add(out, term)
        return out

    def log1p(self, g):
        """log(1 + g) for g with zero constant term."""
        assert not self.const_term(g)
        out, term = {}, self.const(1)
        for m in range(1, self.N + 1):
            term = self.mul(term, g)
            out = self.add(out, self.scale(term, Fraction((-1) ** (m + 1), m)))
        return out

    def log(self, f):
        c = self.const_term(f)
        assert c == 1, "log needs constant term 1"
        return self.log1p(self.add(f, self.const(-1)))

    def inv(self, f):
        """1/f for f with constant term 1."""
        assert self.const_term(f) == 1
        g = self.add(self.const(1), self.scale(f, -1))  # 1 - f, zero constant term
        out, term = self.const(1), self.const(1)
        for _ in range(self.N):
            term = self.mul(term, g)
            out = self.add(out, term)
        return out

    def spec_types(self, p):
        """x_k -> x^k: the coefficient list of p(x, x^2, ...) up to degree N."""
        out = [Fraction(0)] * (self.N + 1)
        for e, c in p.items():
            out[self.wt(e)] += c
        return out

    def spec_egf(self, p):
        """x_1 -> x, x_k -> 0 (k >= 2): coefficient list of p(x, 0, 0, ...)."""
        out = [Fraction(0)] * (self.N + 1)
        for e, c in p.items():
            if all(a == 0 for a in e[1:]):
                out[e[0] if e else 0] += c
        return out


def mobius(n):
    m, p, res = n, 2, 1
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            res = -res
        p += 1
    return -res if m > 1 else res


def phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]
