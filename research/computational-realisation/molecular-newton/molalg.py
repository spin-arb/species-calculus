"""Exact molecular algebra of (virtual) species, by group constructions alone.

A species concentrated in degree n is, up to isomorphism, a finite S_n-set, hence a
sum of transitive ones S_n/H, i.e. of molecular species X^n/H.  A virtual species is
an integer combination.  This module represents a (virtual) species truncated at
degree N as a dict {class id: integer multiplicity}, where a class id names the
S_n-conjugacy class of a subgroup H <= S_n.  The operations used:

  X^a/H . X^b/K   = X^(a+b)/(H x K)          (direct product, K shifted to a+1..a+b)
  E_k(X^d/H)      = X^(kd)/(H wr S_k)         (wreath product on k blocks of size d)
  E(F+G) = E(F)E(G),  E(-G) = E(G)^(-1)       (defines E on virtual species)
  L(F)   = sum_j F^j                           (F(0) = 0)

Subgroups are stored by generators and their element set; classes are identified
up to S_n-conjugacy by an invariant and an exhaustive conjugacy test.  Nothing
here enumerates labelled structures.  Standard library only.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations

# ---------------------------------------------------------------- permutations

def compose(p, q):          # (p o q)(i) = p(q(i))
    return tuple(p[i] for i in q)

def inverse(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)

def cycle_type(p):
    n, seen, ct = len(p), [False] * len(p), []
    for i in range(n):
        if not seen[i]:
            l, j = 0, i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            ct.append(l)
    return tuple(sorted(ct, reverse=True))

def closure(gens, n):
    e = tuple(range(n))
    elems, frontier = {e}, [e]
    gens = [g for g in gens if g != e]
    while frontier:
        nxt = []
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in elems:
                    elems.add(y)
                    nxt.append(y)
        frontier = nxt
    return frozenset(elems)

def orbits(gens, n):
    parent = list(range(n))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for g in gens:
        for i in range(n):
            a, b = find(i), find(g[i])
            if a != b:
                parent[a] = b
    c = Counter(find(i) for i in range(n))
    return tuple(sorted(c.values()))

# ---------------------------------------------------------------- class registry

class Registry:
    def __init__(self):
        self.classes = []        # id -> dict(n, gens, elems, inv)
        self.buckets = {}        # invariant -> [ids]
        self.by_elems = {}       # frozenset(elems) -> id
        self.conj_tests = 0
        self._perms = {}

    def perms(self, n):
        if n not in self._perms:
            self._perms[n] = list(permutations(range(n)))
        return self._perms[n]

    def invariant(self, n, gens, elems):
        cts = Counter(cycle_type(g) for g in elems)
        return (n, len(elems), tuple(sorted(cts.items())), orbits(gens, n))

    def conjugate(self, n, gensH, elemsK):
        """Return sigma with sigma H sigma^-1 = K (equal orders assumed), or None."""
        self.conj_tests += 1
        for s in self.perms(n):
            si = inverse(s)
            if all(compose(compose(s, g), si) in elemsK for g in gensH):
                return s
        return None

    def classify(self, n, gens):
        gens = [tuple(g) for g in gens]
        if not gens:
            gens = [tuple(range(n))]
        elems = closure(gens, n)
        if elems in self.by_elems:
            return self.by_elems[elems]
        inv = self.invariant(n, gens, elems)
        for cid in self.buckets.get(inv, []):
            if self.conjugate(n, gens, self.classes[cid]["elems"]) is not None:
                self.by_elems[elems] = cid
                return cid
        cid = len(self.classes)
        self.classes.append(dict(n=n, gens=gens, elems=elems, inv=inv))
        self.buckets.setdefault(inv, []).append(cid)
        self.by_elems[elems] = cid
        return cid

    def degree(self, cid):
        return self.classes[cid]["n"]

    def order(self, cid):
        return len(self.classes[cid]["elems"])

    def cycle_index(self, cid):
        """Z_{X^n/H} = (1/|H|) sum_{h in H} p_{cycle type of h}."""
        c = self.classes[cid]
        cnt = Counter(cycle_type(g) for g in c["elems"])
        return {ct: Fraction(m, len(c["elems"])) for ct, m in cnt.items()}

    def fixed_points(self, cid, sigma):
        """|Fix(sigma) on S_n/H| = #{cosets gH : sigma g H = g H}."""
        c = self.classes[cid]
        n, H = c["n"], c["elems"]
        seen, fix = set(), 0
        for g in self.perms(n):
            if g in seen:
                continue
            coset = {compose(g, h) for h in H}
            seen |= coset
            if compose(sigma, g) in coset:
                fix += 1
        return fix

R = Registry()

def shift(p, a, n):
    """Permutation p of [len(p)] placed on a..a+len(p)-1 inside [n]."""
    q = list(range(n))
    for i, j in enumerate(p):
        q[a + i] = a + j
    return tuple(q)

_prod_cache, _wr_cache = {}, {}

def prod_class(c1, c2):
    key = (c1, c2) if c1 <= c2 else (c2, c1)
    if key in _prod_cache:
        return _prod_cache[key]
    a, b = R.degree(c1), R.degree(c2)
    n = a + b
    gens = [shift(g, 0, n) for g in R.classes[c1]["gens"]] + \
           [shift(g, a, n) for g in R.classes[c2]["gens"]]
    cid = R.classify(n, gens)
    _prod_cache[key] = cid
    return cid

def wreath_class(c, k):
    """E_k(X^d/H) = X^(kd)/(H wr S_k)."""
    if (c, k) in _wr_cache:
        return _wr_cache[(c, k)]
    d = R.degree(c)
    n = k * d
    gens = [shift(g, 0, n) for g in R.classes[c]["gens"]]   # H on block 0
    if k >= 2:
        # swap blocks 0 and 1; cycle blocks 0 -> 1 -> ... -> k-1 -> 0
        sw = list(range(n))
        for i in range(d):
            sw[i], sw[d + i] = d + i, i
        cy = [((i // d + 1) % k) * d + i % d for i in range(n)]
        gens += [tuple(sw), tuple(cy)]
    cid = R.classify(n, gens)
    _wr_cache[(c, k)] = cid
    return cid

ONE = R.classify(0, [()])        # the species 1 (degree 0)
X_ = R.classify(1, [(0,)])       # X

# ---------------------------------------------------------------- virtual species

class V:
    """Virtual species truncated at degree N: dict class id -> int."""
    def __init__(self, d=None, N=8):
        self.N = N
        self.d = {k: v for k, v in (d or {}).items() if v and R.degree(k) <= N}

    def __add__(self, o):
        r = Counter(self.d)
        for k, v in o.d.items():
            r[k] += v
        return V(dict(r), min(self.N, o.N))

    def __neg__(self):
        return V({k: -v for k, v in self.d.items()}, self.N)

    def __sub__(self, o):
        return self + (-o)

    def scale(self, m):
        return V({k: m * v for k, v in self.d.items()}, self.N)

    def __mul__(self, o):
        N = min(self.N, o.N)
        r = Counter()
        for k1, v1 in self.d.items():
            d1 = R.degree(k1)
            for k2, v2 in o.d.items():
                if d1 + R.degree(k2) <= N:
                    r[prod_class(k1, k2)] += v1 * v2
        return V(dict(r), N)

    def deg(self, n):
        return V({k: v for k, v in self.d.items() if R.degree(k) == n}, self.N)

    def const(self):
        return self.d.get(ONE, 0)

    def order(self):
        """Least degree with a nonzero Burnside component (None if zero)."""
        ds = [R.degree(k) for k in self.d]
        return min(ds) if ds else None

    def is_genuine(self):
        return all(v > 0 for v in self.d.values())

    def cycle_index(self):
        z = Counter()
        for k, v in self.d.items():
            for ct, c in R.cycle_index(k).items():
                z[ct] += v * c
        return {ct: c for ct, c in z.items() if c}

    def z_order(self):
        ds = [sum(ct) for ct in self.cycle_index()]
        return min(ds) if ds else None

    def __eq__(self, o):
        return (self - o).d == {}

    def show(self):
        def name(k):
            c = R.classes[k]
            return f"X^{c['n']}/[|H|={len(c['elems'])},orb={c['inv'][3]}]#{k}"
        return " + ".join(f"{v}*{name(k)}" for k, v in sorted(self.d.items(),
                          key=lambda kv: (R.degree(kv[0]), kv[0])))


def one(N=8):
    return V({ONE: 1}, N)

def X(N=8):
    return V({X_: 1}, N)

def zero(N=8):
    return V({}, N)

def inv_unit(P):
    """(1 + U)^-1 = sum (-U)^j for P = 1 + U, U(0) = 0."""
    assert P.const() == 1
    U = P - one(P.N)
    r, term = one(P.N), one(P.N)
    for _ in range(P.N):
        term = term * (-U)
        r = r + term
    return r

def L(F):
    assert F.const() == 0
    r, term = one(F.N), one(F.N)
    for _ in range(F.N):
        term = term * F
        r = r + term
    return r

def E_graded(F):
    """Return list G with G[k] = E_k(F) for virtual F, F(0) = 0, k = 0..N."""
    N = F.N
    assert F.const() == 0
    def gmul(A, B):
        out = [zero(N) for _ in range(N + 1)]
        for i, a in enumerate(A):
            if not a.d:
                continue
            for j, b in enumerate(B):
                if i + j <= N and b.d:
                    out[i + j] = out[i + j] + a * b
        return out
    res = [one(N)] + [zero(N) for _ in range(N)]
    for k, m in F.d.items():
        d = R.degree(k)
        Em = [one(N)] + [V({wreath_class(k, j): 1}, N) if j * d <= N else zero(N)
                         for j in range(1, N + 1)]
        if m < 0:   # inverse of the graded unit Em
            Ui = [zero(N)] + Em[1:]
            inv = [one(N)] + [zero(N) for _ in range(N)]
            term = [one(N)] + [zero(N) for _ in range(N)]
            negU = [zero(N)] + [-u for u in Ui[1:]]
            for _ in range(N):
                term = gmul(term, negU)
                inv = [a + b for a, b in zip(inv, term)]
            Em = inv
        for _ in range(abs(m)):
            res = gmul(res, Em)
    return res

def E(F):
    G = E_graded(F)
    r = zero(F.N)
    for g in G:
        r = r + g
    return r

def Ek(F, k):
    return E_graded(F)[k]
