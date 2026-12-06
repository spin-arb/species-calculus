#!/usr/bin/env python3
"""Finite checks for library/laws/species-powers.md.

A weighted species is given by explicit structures on [n] for small n, a
transport sigma.s along permutations of [n], a weight, and the list of its
connected components (as sets of points).  Weights are polynomials in two
line variables a, b (Remark 3.10 of bll-2013: psi_k raises them to the k-th
power) with rational coefficients.  The power F^(a) weighs s by a^{c(s)}.

Cycle index series are truncated at total degree N and stored as
{(m_1, ..., m_N): Poly}; psi_k is the Adams operation of Definition 3.9
(x_i -> x_{ki}, a -> a^k, b -> b^k).

Each check prints its range.  Finite checks are evidence, never proofs.
Run: python3 -I witness.py
"""
from fractions import Fraction
from itertools import permutations, product, combinations
from math import factorial

FAILS = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- polynomials in a, b

class Poly:
    __slots__ = ("t",)

    def __init__(self, t=None):
        self.t = {k: v for k, v in (t or {}).items() if v != 0}

    @staticmethod
    def const(c):
        return Poly({(0, 0): Fraction(c)})

    @staticmethod
    def mono(i, j, c=1):
        return Poly({(i, j): Fraction(c)})

    def __add__(self, o):
        r = dict(self.t)
        for k, v in o.t.items():
            r[k] = r.get(k, 0) + v
        return Poly(r)

    def __neg__(self):
        return Poly({k: -v for k, v in self.t.items()})

    def __sub__(self, o):
        return self + (-o)

    def __mul__(self, o):
        if not isinstance(o, Poly):
            o = Poly.const(o)
        r = {}
        for (i, j), v in self.t.items():
            for (k, l), w in o.t.items():
                r[(i + k, j + l)] = r.get((i + k, j + l), 0) + v * w
        return Poly(r)

    __rmul__ = __mul__

    def __pow__(self, e):
        r = Poly.const(1)
        for _ in range(e):
            r = r * self
        return r

    def __eq__(self, o):
        if not isinstance(o, Poly):
            o = Poly.const(o)
        return self.t == o.t

    def iszero(self):
        return not self.t

    def adams(self, k):
        return Poly({(i * k, j * k): v for (i, j), v in self.t.items()})

    def at(self, a, b=0):
        return sum((v * Fraction(a) ** i * Fraction(b) ** j for (i, j), v in self.t.items()), Fraction(0))

    def __repr__(self):
        return " + ".join(f"{v}*a^{i}b^{j}" for (i, j), v in sorted(self.t.items())) or "0"


A = Poly.mono(1, 0)
B = Poly.mono(0, 1)
ONE = Poly.const(1)


# ---------------------------------------------------------------- truncated cycle index series

N = 5  # truncation degree for series identities


def deg(key):
    return sum((i + 1) * m for i, m in enumerate(key))


def zero_key():
    return (0,) * N


class Z:
    """Truncated series in x_1..x_N with Poly coefficients."""

    def __init__(self, t=None):
        self.t = {k: v for k, v in (t or {}).items() if not v.iszero() and deg(k) <= N}

    @staticmethod
    def one():
        return Z({zero_key(): ONE})

    @staticmethod
    def var(i, c=ONE):
        k = [0] * N
        k[i - 1] = 1
        return Z({tuple(k): c})

    def __add__(self, o):
        r = dict(self.t)
        for k, v in o.t.items():
            r[k] = r.get(k, Poly()) + v
        return Z(r)

    def __neg__(self):
        return Z({k: -v for k, v in self.t.items()})

    def __sub__(self, o):
        return self + (-o)

    def scale(self, c):
        return Z({k: v * c for k, v in self.t.items()})

    def __mul__(self, o):
        r = {}
        for k1, v1 in self.t.items():
            for k2, v2 in o.t.items():
                k = tuple(x + y for x, y in zip(k1, k2))
                if deg(k) <= N:
                    r[k] = r.get(k, Poly()) + v1 * v2
        return Z(r)

    def __eq__(self, o):
        return self.t == o.t

    def const(self):
        return self.t.get(zero_key(), Poly())

    def adams(self, k):
        r = {}
        for key, v in self.t.items():
            if deg(key) * k > N:
                continue
            nk = [0] * N
            for i, m in enumerate(key):
                if m:
                    nk[(i + 1) * k - 1] += m
            r[tuple(nk)] = v.adams(k)
        return Z(r)

    def exp(self):
        assert self.const().iszero()
        r, term = Z.one(), Z.one()
        for j in range(1, N + 1):
            term = (term * self).scale(Poly.const(Fraction(1, j)))
            r = r + term
        return r

    def log(self):
        assert self.const() == ONE
        u = self - Z.one()
        r, term = Z(), Z.one()
        for j in range(1, N + 1):
            term = term * u
            r = r + term.scale(Poly.const(Fraction((-1) ** (j + 1), j)))
        return r

    def power(self, p):
        """self ** p for a Poly exponent p, via exp(p log self)."""
        return self.log().scale(p).exp()

    def specialise(self, kind):
        """'exp': Z(x,0,0,...) as {n: coeff}; 'type': Z(x,x^2,...) as {n: coeff}."""
        r = {}
        for key, v in self.t.items():
            if kind == "exp" and any(key[1:]):
                continue
            n = deg(key)
            r[n] = r.get(n, Poly()) + v
        return {n: v for n, v in r.items() if not v.iszero()}


# ---------------------------------------------------------------- permutations and cycle types

def cycles_of(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i not in seen:
            c, j = [], i
            while j not in seen:
                seen.add(j)
                c.append(j)
                j = p[j]
            out.append(tuple(c))
    return out


def ctype(p):
    key = [0] * N
    for c in cycles_of(p):
        key[len(c) - 1] += 1
    return tuple(key)


def zsym(key):
    r = 1
    for i, m in enumerate(key):
        r *= (i + 1) ** m * factorial(m)
    return r


def compose(p, q):  # apply q first
    return tuple(p[i] for i in q)


def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


# ---------------------------------------------------------------- species as explicit data
# A species is a function n -> list of (structure, components); structures are
# canonical hashable objects; act(sigma, s) transports.

def set_partitions(elems):
    elems = list(elems)
    if not elems:
        yield []
        return
    first, rest = elems[0], elems[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]
        yield p + [frozenset([first])]


def sp_E():
    def structs(n):
        return [((), [frozenset([i]) for i in range(n)])]

    def act(s, x):
        return x
    return "E", structs, act


def sp_S():
    def structs(n):
        out = []
        for p in permutations(range(n)):
            out.append((p, [frozenset(c) for c in cycles_of(p)]))
        return out

    def act(s, p):  # conjugation s p s^-1
        return compose(compose(s, p), inverse(s))
    return "S", structs, act


def sp_Par():
    def structs(n):
        out = []
        for p in set_partitions(range(n)):
            out.append((frozenset(frozenset(b) for b in p), [frozenset(b) for b in p]))
        return out

    def act(s, x):
        return frozenset(frozenset(s[i] for i in b) for b in x)
    return "Par", structs, act


def components_from_edges(n, edges):
    parent = list(range(n))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for (i, j) in edges:
        parent[find(i)] = find(j)
    comp = {}
    for i in range(n):
        comp.setdefault(find(i), set()).add(i)
    return [frozenset(c) for c in comp.values()]


def sp_G():
    def structs(n):
        pairs = list(combinations(range(n), 2))
        out = []
        for mask in range(1 << len(pairs)):
            e = frozenset(pairs[i] for i in range(len(pairs)) if mask >> i & 1)
            out.append((e, components_from_edges(n, e)))
        return out

    def act(s, e):
        return frozenset(tuple(sorted((s[i], s[j]))) for (i, j) in e)
    return "G", structs, act


def sp_Inv():
    def structs(n):
        out = []
        for p in permutations(range(n)):
            if all(p[p[i]] == i for i in range(n)):
                out.append((p, [frozenset(c) for c in cycles_of(p)]))
        return out
    return "Inv", structs, sp_S()[2]


def sp_End():
    def structs(n):
        out = []
        for f in product(range(n), repeat=n):
            out.append((f, components_from_edges(n, [(i, f[i]) for i in range(n)])))
        return out

    def act(s, f):  # s f s^-1
        si = inverse(s)
        return tuple(s[f[si[i]]] for i in range(len(f)))
    return "End", structs, act


SPECIES = [sp_E(), sp_S(), sp_Par(), sp_G(), sp_Inv(), sp_End()]
MAXN = {"E": 5, "S": 5, "Par": 5, "G": 5, "Inv": 5, "End": 4}


def perms(n):
    return list(permutations(range(n)))


def cycle_index(sp, weight, nmax):
    """Direct cycle index: (1/n!) sum_sigma |Fix F[sigma]|_w x^sigma, degrees <= nmax."""
    name, structs, act = sp
    t = {}
    for n in range(nmax + 1):
        ss = structs(n)
        for sg in perms(n):
            inv_ = Poly()
            for s, comps in ss:
                if act(sg, s) == s:
                    inv_ = inv_ + weight(s, comps, n)
            key = ctype(sg)
            t[key] = t.get(key, Poly()) + inv_ * Poly.const(Fraction(1, factorial(n)))
    return Z(t)


def lam(k, alpha):
    """lambda_k(alpha) = (1/k) sum_{d|k} mu(k/d) alpha^d, for Poly alpha."""
    r = Poly()
    for d in range(1, k + 1):
        if k % d == 0:
            r = r + (alpha ** d) * Poly.const(Fraction(mobius(k // d), k))
    return r


def mobius(n):
    r, p, m = 1, 2, n
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            r = -r
        p += 1
    if m > 1:
        r = -r
    return r


def truncate(z, nmax):
    return Z({k: v for k, v in z.t.items() if deg(k) <= nmax})


# ================================================================ §1 power formulas (Ex. 3.10 c, e; 3.12 b)
print("§1 F^(a) = E(X_a) o F^c : direct cycle index against the plethystic and product formulas")
for sp in SPECIES:
    name = sp[0]
    m = min(MAXN[name], N)
    Zpow = cycle_index(sp, lambda s, c, n: A ** len(c), m)
    Zc = cycle_index(sp, lambda s, c, n: ONE if (len(c) == 1 and n > 0) else Poly(), m)
    ZF = cycle_index(sp, lambda s, c, n: ONE, m)
    pleth = truncate(sum((Zc.adams(k).scale(A.adams(k) * Poly.const(Fraction(1, k)))
                          for k in range(1, N + 1)), Z()).exp(), m)
    prod_ = Z.one()
    for k in range(1, N + 1):
        prod_ = prod_ * ZF.adams(k).power(lam(k, A))
    prod_ = truncate(prod_, m)
    check(f"{name}: Z_F^(a) = exp(sum_k a^k psi_k Z_Fc / k), degrees <= {m}", Zpow == pleth)
    check(f"{name}: Z_F^(a) = prod_k (psi_k Z_F)^lambda_k(a), degrees <= {m}", Zpow == prod_)
    ex = Zpow.specialise("exp")
    # exponential series of F^(a) equals F(x)^a: compare via Z(x,0,0..)
    zf_exp = Z({k: v for k, v in ZF.t.items() if not any(k[1:])})
    check(f"{name}: F^(a)(x) = F(x)^a (exponential series), degrees <= {m}",
          ex == truncate(truncate(zf_exp, m).power(A), m).specialise("exp"))
    # Ex. 3.10 b iii: Z_Fc = sum_k mu(k)/k log psi_k Z_F
    rhs = sum((ZF.adams(k).log().scale(Poly.const(Fraction(mobius(k), k))) for k in range(1, N + 1)), Z())
    check(f"{name}: Z_Fc = sum_k mu(k)/k log psi_k Z_F (Ex. 3.10 b iii), degrees <= {m}", Zc == truncate(rhs, m))

# ================================================================ §2 lambda_n(-1) and Ex. 3.12 a
print("§2 lambda_n(-1) (Ex. 3.12 a as printed claims 0 for every n >= 2)")
vals = [lam(n, A).at(-1) for n in range(1, 41)]
check("lambda_1(-1) = -1, lambda_2(-1) = 1, lambda_n(-1) = 0 for 3 <= n <= 40",
      vals[0] == -1 and vals[1] == 1 and all(v == 0 for v in vals[2:]))
check("printed Ex. 3.12 a fails exactly at n = 2 within 1..40",
      [n for n in range(1, 41) if vals[n - 1] != (-1 if n == 1 else 0)] == [2])
from math import gcd
f = {n: -vals[n - 1] for n in range(1, 41)}
check("-lambda_n(-1) is multiplicative for coprime m, n with mn <= 40",
      all(f[m_ * n_] == f[m_] * f[n_] for m_ in range(1, 41) for n_ in range(1, 41)
          if m_ * n_ <= 40 and gcd(m_, n_) == 1))
# Ex. 3.12 b with the corrected values, for each species (weights trivial so w^2 = w)
for sp in SPECIES:
    name = sp[0]
    m = min(MAXN[name], N)
    Zneg = cycle_index(sp, lambda s, c, n: Poly.const((-1) ** len(c)), m)
    ZF = cycle_index(sp, lambda s, c, n: ONE, m)
    rhs = truncate(ZF.adams(2) * ZF.power(Poly.const(-1)), m)
    check(f"{name}: Z_F^(-1) = psi_2 Z_F / Z_F (Ex. 3.12 b iii), degrees <= {m}", Zneg == rhs)

# ================================================================ §3 F^(a) F^(b) versus F^(a+b)
print("§3 F^(a).F^(b) versus F^(a+b) (Ex. 3.10 d)")


def product_cycle_index(sp, nmax):
    """Z of F^(a).F^(b): pairs (s, t) on complementary subsets, weight a^c(s) b^c(t)."""
    name, structs, act = sp
    t = {}
    for n in range(nmax + 1):
        # structures of F^(a)F^(b) on [n]: choose subset S, F-structure on S and on complement.
        # Model them through F-structures u on [n] with a colouring of components: valid
        # because F = E(F^c) (each species here is E of its connected part).
        ss = structs(n)
        for sg in perms(n):
            inv_ = Poly()
            for s, comps in ss:
                if act(sg, s) != s:
                    continue
                # sigma-stable colourings of components: constant on sigma-orbits of components
                compset = [c for c in comps]
                img = {c: frozenset(sg[i] for i in c) for c in compset}
                seen, orbits = set(), []
                for c in compset:
                    if c in seen:
                        continue
                    o, d = [], c
                    while d not in seen:
                        seen.add(d)
                        o.append(d)
                        d = img[d]
                    orbits.append(len(o))
                term = ONE
                for L in orbits:
                    term = term * (A ** L + B ** L)
                inv_ = inv_ + term
            key = ctype(sg)
            t[key] = t.get(key, Poly()) + inv_ * Poly.const(Fraction(1, factorial(n)))
    return Z(t)


def brute_product_cycle_index(sp, nmax):
    """Same, by literally enumerating pairs (S, s on S, t on complement) -- for E, S, Par only."""
    name, structs, act = sp
    t = {}
    for n in range(nmax + 1):
        pairs = []
        for r in range(n + 1):
            for S in combinations(range(n), r):
                comp = [i for i in range(n) if i not in S]
                # relabel structures on S and comp from [r], [n-r]
                for s, cs in structs(r):
                    for u, cu in structs(n - r):
                        pairs.append((frozenset(S), relabel(sp, s, S), relabel(sp, u, comp), len(cs), len(cu)))
        for sg in perms(n):
            inv_ = Poly()
            for (S, s, u, cs, cu) in pairs:
                if frozenset(sg[i] for i in S) == S and transport(sp, sg, s) == s and transport(sp, sg, u) == u:
                    inv_ = inv_ + A ** cs * B ** cu
            key = ctype(sg)
            t[key] = t.get(key, Poly()) + inv_ * Poly.const(Fraction(1, factorial(n)))
    return Z(t)


def relabel(sp, s, img):
    """Push a structure on [r] to the subset img (tuple) of a larger set, as a dict-based structure."""
    name = sp[0]
    if name == "E":
        return frozenset(img)
    if name == "S":
        return frozenset((img[i], img[s[i]]) for i in range(len(s)))
    if name == "Par":
        return frozenset(frozenset(img[i] for i in b) for b in s)
    raise ValueError


def transport(sp, sg, s):
    name = sp[0]
    if name == "E":
        return frozenset(sg[i] for i in s)
    if name == "S":
        return frozenset((sg[i], sg[j]) for (i, j) in s)
    if name == "Par":
        return frozenset(frozenset(sg[i] for i in b) for b in s)
    raise ValueError


for sp in SPECIES:
    name = sp[0]
    m = min(MAXN[name], N)
    Zab = product_cycle_index(sp, m)
    Zpa = cycle_index(sp, lambda s, c, n: A ** len(c), m)
    Zpb = cycle_index(sp, lambda s, c, n: B ** len(c), m)
    Zsum = cycle_index(sp, lambda s, c, n: (A + B) ** len(c), m)
    check(f"{name}: Z_F^(a)F^(b) (orbit-colouring count) = Z_F^(a) Z_F^(b), degrees <= {m}",
          Zab == truncate(Zpa * Zpb, m))
    check(f"{name}: exponential series of F^(a)F^(b) and F^(a+b) agree, degrees <= {m}",
          Zab.specialise("exp") == Zsum.specialise("exp"))
    if True:
        tz = Zab.specialise("type")
        ts = Zsum.specialise("type")
        diff = {n: (tz.get(n, Poly()) - ts.get(n, Poly())) for n in range(m + 1)}
        first = min((n for n in diff if not diff[n].iszero()), default=None)
        check(f"{name}: type series of F^(a)F^(b) minus that of F^(a+b) is first nonzero in degree 2, equal to -ab there",
              first == 2 and diff[2] == -(A * B))
for sp in SPECIES[:3]:
    name = sp[0]
    m = 4 if name != "E" else 5
    check(f"{name}: brute-force pairs (S, s, t) give the same cycle index as the orbit-colouring count, degrees <= {m}",
          brute_product_cycle_index(sp, m) == product_cycle_index(sp, m))

# lowest-degree defect for a species whose connected part starts in degree d > 1: E(E_2) (perfect matchings)
print("§3b defect starts in degree 2d for connected part starting in degree d")


def sp_Match():
    def structs(n):
        out = []
        for p in permutations(range(n)):
            if all(p[i] != i and p[p[i]] == i for i in range(n)):
                out.append((p, [frozenset(c) for c in cycles_of(p)]))
        return out
    return "Match", structs, sp_S()[2]


Zab = product_cycle_index(sp_Match(), 5)
Zsum = cycle_index(sp_Match(), lambda s, c, n: (A + B) ** len(c), 5)
d_ = {n: Zab.specialise("type").get(n, Poly()) - Zsum.specialise("type").get(n, Poly()) for n in range(6)}
check("Match = E(E_2): type defect zero below degree 4 and equal to -ab in degree 4 (degrees <= 5)",
      all(d_[n].iszero() for n in range(4)) and d_[4] == -(A * B) and d_[5].iszero())

# ================================================================ §4 F^(-1).F
print("§4 F^(-1).F: Z = psi_2 Z_F, exponential series 1, no equivariant cancellation")
for sp in SPECIES:
    name = sp[0]
    m = min(MAXN[name], N)
    Zab = product_cycle_index(sp, m)
    Zprod = Z({k: Poly.const(v.at(-1, 1)) for k, v in Zab.t.items()})
    ZF = cycle_index(sp, lambda s, c, n: ONE, m)
    check(f"{name}: Z_F^(-1)F = psi_2 Z_F, degrees <= {m}", Zprod == truncate(ZF.adams(2), m))
    ex = Zprod.specialise("exp")
    check(f"{name}: exponential series of F^(-1)F is 1, degrees <= {m}", ex == {0: ONE})
    check(f"{name}: Z_F^(-1)F has a nonzero term in degree 2 (so no natural sign-reversing involution)",
          any(deg(k) == 2 and not v.iszero() for k, v in Zprod.t.items()))

# E in degree 2: P = {(empty,[2]), ([2],empty)} both fixed by the transposition; N swapped.
print("§4b explicit degree-2 obstruction for F = E")
pos = [(frozenset(), frozenset({0, 1})), (frozenset({0, 1}), frozenset())]
neg = [(frozenset({0}), frozenset({1})), (frozenset({1}), frozenset({0}))]
tau = (1, 0)


def tr(p):
    return (frozenset(tau[i] for i in p[0]), frozenset(tau[i] for i in p[1]))


check("E: transposition fixes both positive pairs and no negative pair, so no S_2-equivariant bijection P -> N",
      all(tr(p) == p for p in pos) and all(tr(p) != p for p in neg))

# ================================================================ §5 Ex. 3.12 c: centraliser identity
print("§5 sum over centraliser of sigma of (-1)^cyc(pi)")
ok = True
for n in range(0, 8):
    for sg in perms(n):
        cs = cycles_of(sg)
        lens = sorted(len(c) for c in cs)
        tot = 0
        for p in permutations(range(n)):
            if compose(sg, p) == compose(p, sg):
                tot += (-1) ** len(cycles_of(p))
        distinct_odd = all(L % 2 == 1 for L in lens) and len(set(lens)) == len(lens)
        prod_l = 1
        for L in lens:
            prod_l *= L
        want = (-1) ** len(lens) * prod_l if distinct_odd else 0
        if tot != want:
            ok = False
check("for all sigma in S_n, n <= 7: sum_{pi in C(sigma)} (-1)^cyc(pi) = (-1)^cyc(sigma) prod lengths if cycle lengths are distinct odd, else 0", ok)

# ================================================================ §6 Lyndon words: lambda_n(ab) = sum_{dk=n} lambda_d(a^k) lambda_k(b)
print("§6 Lyndon words over A x B")


def is_lyndon(w):
    n = len(w)
    return n > 0 and all(w < w[i:] + w[:i] for i in range(1, n))


def lyndon_words(alpha, n):
    return [w for w in product(alpha, repeat=n) if is_lyndon(w)]


def primitive_root_len(w):
    n = len(w)
    for k in range(1, n + 1):
        if n % k == 0 and w == w[:k] * (n // k):
            return k
    return n


def rotate_to_min(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


ok_count, ok_bij = True, True
for (na, nb) in [(2, 2), (2, 3), (3, 2)]:
    Aal, Bal = list(range(na)), list(range(nb))
    AB = [(x, y) for x in Aal for y in Bal]
    for n in range(1, 7 if na * nb <= 4 else 6):
        lw = lyndon_words(AB, n)
        # map: Lyndon word over AxB -> (Lyndon word over B of length k, Lyndon word over A^k of length d)
        images = set()
        for w in lw:
            v = tuple(y for (_, y) in w)
            k = primitive_root_len(v)
            # rotate the pair-word so its B-part is the Lyndon representative of v's root
            root = rotate_to_min(v[:k])
            shift = next(i for i in range(n) if (v[i:] + v[:i])[:k] == root)
            w2 = w[shift:] + w[:shift]
            u = tuple(x for (x, _) in w2)
            blocks = tuple(u[i * k:(i + 1) * k] for i in range(n // k))
            blocks_l = rotate_to_min(blocks)
            if not is_lyndon(blocks_l):
                ok_bij = False
            images.add((root, blocks_l))
        target = 0
        for k in range(1, n + 1):
            if n % k == 0:
                target += len(lyndon_words(Bal, k)) * len(lyndon_words(list(product(Aal, repeat=k)), n // k))
        if len(images) != len(lw) or len(lw) != target:
            ok_count = False
        if lam(n, Poly.const(na * nb)) != sum((lam(n // k, Poly.const(na ** k)) * lam(k, Poly.const(nb))
                                               for k in range(1, n + 1) if n % k == 0), Poly()):
            ok_count = False
check("Lyndon words over AxB of length n inject into pairs (Lyndon over B, length k; Lyndon over A^k, length n/k), and the counts agree (|A|,|B| in {(2,2),(2,3),(3,2)}, n <= 6 or 5)", ok_count and ok_bij)
# symbolic identity
ok = True
for n in range(1, 13):
    lhs = lam(n, A * B)
    rhs = sum((lam(n // k, A ** k) * lam(k, B) for k in range(1, n + 1) if n % k == 0), Poly())
    ok = ok and lhs == rhs
check("lambda_n(ab) = sum_{dk=n} lambda_d(a^k) lambda_k(b) as polynomials, n <= 12", ok)
ok = all(sum((k * lam(k, A) for k in range(1, n + 1) if n % k == 0), Poly()) == A ** n for n in range(1, 25))
check("necklace identity sum_{k|n} k lambda_k(a) = a^n, n <= 24", ok)

# ================================================================ §7 weighted substitution needs the Adams tower
print("§7 Z_{G_v} does not determine Z_{F o G_v}: X_(a+b) versus X_a + X_b")
ZX_ab = Z.var(1, A + B)
ZXa_Xb = Z.var(1, A) + Z.var(1, B)
check("Z of X_(a+b) equals Z of X_a + X_b", ZX_ab == ZXa_Xb)
# E o G: exp(sum_k psi_k Z_G / k) with psi_k applied to the structure weights
E_of_1 = sum((Z.var(k, (A + B) ** k).scale(Poly.const(Fraction(1, k))) for k in range(1, N + 1)), Z()).exp()
E_of_2 = sum((Z.var(k, A ** k + B ** k).scale(Poly.const(Fraction(1, k))) for k in range(1, N + 1)), Z()).exp()
t1, t2 = E_of_1.specialise("type"), E_of_2.specialise("type")
check("type series of E(X_(a+b)) and E(X_a + X_b) differ in degree 2: (a+b)^2 versus a^2+ab+b^2",
      t1[2] == (A + B) ** 2 and t2[2] == A * A + A * B + B * B)
check("their exponential series agree, degrees <= N", E_of_1.specialise("exp") == E_of_2.specialise("exp"))

# constant weight 2 on one structure versus two structures of weight 1
Z2X = Z.var(1, Poly.const(2))
check("Z of X_2 (one structure of weight 2) equals Z of 2X", Z2X == Z.var(1, ONE) + Z.var(1, ONE))
E_X2 = sum((Z.var(k, Poly.const(2 ** k)).scale(Poly.const(Fraction(1, k))) for k in range(1, N + 1)), Z()).exp()
E_2X = sum((Z.var(k, Poly.const(2)).scale(Poly.const(Fraction(1, k))) for k in range(1, N + 1)), Z()).exp()
check("E(X_2) and E(2X): exponential series agree (2^n), type inventories in degrees 0..5 are 2^n versus n+1",
      E_X2.specialise("exp") == E_2X.specialise("exp")
      and all(E_X2.specialise("type")[n] == Poly.const(2 ** n) and E_2X.specialise("type")[n] == Poly.const(n + 1)
              for n in range(N + 1)))

print("§8 F^(2) (weight 2^c) versus F.F")
for sp in SPECIES:
    name = sp[0]
    m = min(MAXN[name], N)
    Z2 = cycle_index(sp, lambda s, c, n: Poly.const(2 ** len(c)), m)
    ZF = cycle_index(sp, lambda s, c, n: ONE, m)
    ZFF = truncate(ZF * ZF, m)
    t2, tff = Z2.specialise("type"), ZFF.specialise("type")
    dif = {n: t2.get(n, Poly()) - tff.get(n, Poly()) for n in range(m + 1)}
    check(f"{name}: F^(2) and F.F have equal exponential series and type series differing first in degree 2 by +1, degrees <= {m}",
          Z2.specialise("exp") == ZFF.specialise("exp") and dif[0].iszero() and dif[1].iszero() and dif[2] == ONE)

# ================================================================ §9 the natural cancellation of F^(-1).F
print("§9 flip the least component type of odd multiplicity: natural, involutive, sign-reversing; residue")


def comp_type(sp, s, comp):
    """Isomorphism type of the connected substructure of s on comp (a canonical hashable)."""
    name = sp[0]
    m = len(comp)
    if name in ("E", "S", "Par", "Inv", "Match"):
        return m  # connected structures of each size are all isomorphic for these species
    cl = sorted(comp)
    best = None
    for p in permutations(range(m)):
        lab = {cl[i]: p[i] for i in range(m)}
        if name == "G":
            enc = tuple(sorted(tuple(sorted((lab[i], lab[j]))) for (i, j) in s if i in lab and j in lab))
        elif name == "End":
            enc = tuple(lab[s[cl[p.index(k)]]] for k in range(m))
        if best is None or enc < best:
            best = enc
    return (m, best)


def flip(sp, u, comps, kappa):
    """kappa: frozenset of components coloured s (the F^(-1) factor). Returns flipped kappa or None."""
    types = {}
    for c in comps:
        types.setdefault(comp_type(sp, u, c), []).append(c)
    odd = sorted(t for t, cs in types.items() if len(cs) % 2 == 1)
    if not odd:
        return None
    cls = frozenset(types[odd[0]])
    return kappa ^ cls


ok_nat = ok_inv = ok_sign = ok_res = ok_odd = True
for sp in SPECIES:
    name, structs, act = sp
    m = min(MAXN[name], 4 if name in ("G", "End") else 5)
    tz = {}
    for n in range(m + 1):
        gens = [tuple(range(n))] if n < 2 else [tuple([1, 0] + list(range(2, n))), tuple(list(range(1, n)) + [0])]
        res_count = 0
        for u, comps in structs(n):
            for r in range(len(comps) + 1):
                for K in combinations(comps, r):
                    kappa = frozenset(K)
                    f = flip(sp, u, comps, kappa)
                    if f is None:
                        res_count += 1
                        types = {}
                        for c in comps:
                            types[comp_type(sp, u, c)] = types.get(comp_type(sp, u, c), 0) + 1
                        if any(v % 2 for v in types.values()):
                            ok_res = False
                        continue
                    if flip(sp, u, comps, f) != kappa:
                        ok_inv = False
                    if (len(f) - len(kappa)) % 2 == 0:
                        ok_sign = False
                    for g in gens:
                        gu = act(g, u)
                        gcomps = [frozenset(g[i] for i in c) for c in comps]
                        gk = frozenset(frozenset(g[i] for i in c) for c in kappa)
                        gf = frozenset(frozenset(g[i] for i in c) for c in f)
                        if flip(sp, gu, gcomps, gk) != gf:
                            ok_nat = False
        if n % 2 == 1 and res_count:
            ok_odd = False
check("flip commutes with transport along generators of S_n (all six species, degrees <= 5; G, End <= 4)", ok_nat)
check("flip is an involution and changes the number of s-components by an odd number", ok_inv and ok_sign)
check("unflipped pairs are exactly those whose component types all have even multiplicity", ok_res)
check("no residue in odd degrees (so P_n = N_n naturally for odd n)", ok_odd)

# signed cycle index of the residue equals psi_2 Z_F
for sp in SPECIES:
    name, structs, act = sp
    m = min(MAXN[name], 4)
    t = {}
    for n in range(m + 1):
        resid = []
        for u, comps in structs(n):
            for r in range(len(comps) + 1):
                for K in combinations(comps, r):
                    if flip(sp, u, comps, frozenset(K)) is None:
                        resid.append((u, frozenset(K), (-1) ** r))
        for sg in perms(n):
            tot = 0
            for (u, kappa, sgn) in resid:
                if act(sg, u) == u and frozenset(frozenset(sg[i] for i in c) for c in kappa) == kappa:
                    tot += sgn
            key = ctype(sg)
            t[key] = t.get(key, Poly()) + Poly.const(Fraction(tot, factorial(n)))
    ZF = cycle_index(sp, lambda s, c, n: ONE, m)
    check(f"{name}: signed cycle index of the residue = psi_2 Z_F, degrees <= {m}", Z(t) == truncate(ZF.adams(2), m))

print()
print(f"{len(FAILS)} failure(s)")
raise SystemExit(1 if FAILS else 0)
