#!/usr/bin/env python3
"""Second reader's witness for library/laws/cardinality-restriction.md.

Written without reading the first reader's witness.  Every species is a
finite set of explicit structures with transport; cycle indices come from
fixed-point counts of constructed structures.  Run: python3 witness.py
"""
import itertools, sys, cmath, random
from fractions import Fraction
from math import factorial

random.seed(20261208)
CHECKS = 0
FAILS = []


def check(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(label)


def ck(x):
    """Canonical sort key for nested labels."""
    if isinstance(x, frozenset):
        return (3, tuple(sorted(ck(e) for e in x)))
    if isinstance(x, tuple):
        return (4, tuple(ck(e) for e in x))
    if isinstance(x, int):
        return (0, x)
    if isinstance(x, str):
        return (1, x)
    raise TypeError(x)


def subsets(U):
    U = sorted(U, key=ck)
    for r in range(len(U) + 1):
        for c in itertools.combinations(U, r):
            yield frozenset(c)


def set_partitions(U):
    U = sorted(U, key=ck)
    if not U:
        yield []
        return
    first, rest = U[0], U[1:]
    for p in set_partitions(rest):
        yield [frozenset([first])] + p
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]


class Sp:
    def __init__(self, name, structs, tr):
        self.name, self._structs, self.tr = name, structs, tr
        self._memo = {}

    def structs(self, U):
        U = frozenset(U)
        if U not in self._memo:
            self._memo[U] = list(self._structs(U))
        return self._memo[U]


def tmap(sig, U):
    return frozenset(sig[u] for u in U)


X = Sp('X', lambda U: [('x', next(iter(U)))] if len(U) == 1 else [], lambda s, a: ('x', s[a[1]]))
E = Sp('E', lambda U: [U], lambda s, a: tmap(s, a))
L = Sp('L', lambda U: list(itertools.permutations(sorted(U, key=ck))), lambda s, a: tuple(s[u] for u in a))


def _rot(t):
    if not t:
        return t
    i = min(range(len(t)), key=lambda j: ck(t[j]))
    return t[i:] + t[:i]


def _cyc(U):
    if not U:
        return []
    u = sorted(U, key=ck)
    return [(u[0],) + p for p in itertools.permutations(u[1:])]


C = Sp('C', _cyc, lambda s, a: _rot(tuple(s[u] for u in a)))
P = Sp('P', lambda U: list(subsets(U)), lambda s, a: tmap(s, a))
Par = Sp('Par', lambda U: [frozenset(p) for p in set_partitions(U)],
         lambda s, a: frozenset(tmap(s, b) for b in a))
S = Sp('S', lambda U: [frozenset(zip(sorted(U, key=ck), p)) for p in itertools.permutations(sorted(U, key=ck))],
       lambda s, a: frozenset((s[x], s[y]) for x, y in a))


def _trees(U):
    out = []
    for r in sorted(U, key=ck):
        for p in set_partitions(U - {r}):
            for subs in itertools.product(*[A.structs(b) for b in p]):
                out.append((r, frozenset(subs)))
    return out


def _trtree(s, a):
    return (s[a[0]], frozenset(_trtree(s, b) for b in a[1]))


A = Sp('A', _trees, _trtree)


def restrict(F, pred, name):
    return Sp(F.name + '_' + name, lambda U: F.structs(U) if pred(len(U)) else [], F.tr)


def ssum(F, G):
    return Sp('(%s+%s)' % (F.name, G.name),
              lambda U: [(0, f) for f in F.structs(U)] + [(1, g) for g in G.structs(U)],
              lambda s, a: (a[0], (F if a[0] == 0 else G).tr(s, a[1])))


def prod(F, G):
    def st(U):
        return [(U1, f, g) for U1 in subsets(U) for f in F.structs(U1) for g in G.structs(U - U1)]
    return Sp('(%s.%s)' % (F.name, G.name), st, lambda s, a: (tmap(s, a[0]), F.tr(s, a[1]), G.tr(s, a[2])))


_star = itertools.count()


def deriv(F):
    star = '*%d' % next(_star)
    def tr(s, a):
        s2 = dict(s); s2[star] = star
        return F.tr(s2, a)
    return Sp(F.name + "'", lambda U: F.structs(U | {star}), tr)


def point(F):
    return Sp(F.name + '*', lambda U: [(f, u) for f in F.structs(U) for u in sorted(U, key=ck)],
              lambda s, a: (F.tr(s, a[0]), s[a[1]]))


def cart(F, G):
    return Sp('(%sx%s)' % (F.name, G.name), lambda U: [(f, g) for f in F.structs(U) for g in G.structs(U)],
              lambda s, a: (F.tr(s, a[0]), G.tr(s, a[1])))


def comp(F, G):
    def st(U):
        out = []
        for p in set_partitions(U):
            for gs in itertools.product(*[G.structs(b) for b in p]):
                blocks = frozenset(zip(p, gs))
                for f in F.structs(blocks):
                    out.append((blocks, f))
        return out
    def tr(s, a):
        bm = {b: (tmap(s, b[0]), G.tr(s, b[1])) for b in a[0]}
        return (frozenset(bm.values()), F.tr(bm, a[1]))
    return Sp('%s(%s)' % (F.name, G.name), st, tr)


def fcomp(F, G):
    def tr(s, a):
        U = set()
        # labels of a are G-structures; build induced map lazily
        return F.tr(_Induced(G, s), a)
    return Sp('%s[]%s' % (F.name, G.name), lambda U: F.structs(frozenset(G.structs(U))), tr)


class _Induced(dict):
    def __init__(self, G, s):
        super().__init__(); self.G, self.s = G, s
    def __missing__(self, k):
        v = self.G.tr(self.s, k); self[k] = v; return v


def const(k, name):
    """the species k·1 (k structures on the empty set)"""
    return Sp(name, lambda U: [('c', i) for i in range(k)] if not U else [], lambda s, a: a)


# ---------- permutations, cycle types, fixed points ----------

def partitions(n, mx=None):
    if mx is None:
        mx = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, mx), 0, -1):
        for p in partitions(n - k, k):
            yield (k,) + p


def perm_of_type(lam):
    sig, i = {}, 0
    for k in lam:
        cyc = list(range(i, i + k))
        for j in range(k):
            sig[cyc[j]] = cyc[(j + 1) % k]
        i += k
    return sig


def zlam(lam):
    z = 1
    for k in set(lam):
        m = lam.count(k)
        z *= k ** m * factorial(m)
    return z


def fix(F, sig, n):
    return sum(1 for a in F.structs(frozenset(range(n))) if F.tr(sig, a) == a)


def fixvec(F, N):
    return {lam: fix(F, perm_of_type(lam), sum(lam)) for n in range(N + 1) for lam in partitions(n)}


# ---------- polynomials in t, x1..xN: dict (tdeg, exps) -> Fraction/complex ----------

NMAX = 7


def exps_of(lam, N):
    e = [0] * N
    for k in lam:
        e[k - 1] += 1
    return tuple(e)


def deg(e):
    return sum((i + 1) * c for i, c in enumerate(e))


def Zpoly(fv, N):
    return {(0, exps_of(l, N)): Fraction(v, zlam(l)) for l, v in fv.items() if v and sum(l) <= N}


def padd(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + c * v
    return {k: v for k, v in r.items() if v != 0}


def pmul(p, q, N):
    r = {}
    for (t1, e1), v1 in p.items():
        d1 = deg(e1)
        for (t2, e2), v2 in q.items():
            if d1 + deg(e2) > N:
                continue
            k = (t1 + t2, tuple(a + b for a, b in zip(e1, e2)))
            r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}


def tau(p):
    return {(t + deg(e), e): v for (t, e), v in p.items()}


def adams(p, k, N, raise_t=True):
    r = {}
    for (t, e), v in p.items():
        if deg(e) * k > N:
            continue
        e2 = [0] * N
        for i, c in enumerate(e):
            if c:
                e2[(i + 1) * k - 1] += c
        key = (t * k if raise_t else t, tuple(e2))
        r[key] = r.get(key, 0) + v
    return r


def ppow(p, m, N, cache):
    if (id(p), m) in cache:
        return cache[(id(p), m)]
    r = {(0, (0,) * N): Fraction(1)}
    for _ in range(m):
        r = pmul(r, p, N)
    cache[(id(p), m)] = r
    return r


def pleth(zf, gs, N):
    """zf(g_1, g_2, ...) ; gs[k] polynomial for x_k."""
    out, cache = {}, {}
    for (t, e), v in zf.items():
        term = {(t, (0,) * N): v}
        for i, c in enumerate(e):
            if c:
                term = pmul(term, ppow(gs[i + 1], c, N, cache), N)
        out = padd(out, term)
    return out


def evalt(p, t):
    r = {}
    for (td, e), v in p.items():
        r[e] = r.get(e, 0) + complex(v) * t ** td
    return r


def close(a, b, eps=1e-9):
    keys = set(a) | set(b)
    return all(abs(complex(a.get(k, 0)) - complex(b.get(k, 0))) < eps for k in keys)


def drop_t(p):
    r = {}
    for (t, e), v in p.items():
        r[e] = r.get(e, 0) + v
    return {k: v for k, v in r.items() if v != 0}


def deg_filter(p, pred):
    return {(t, e): v for (t, e), v in p.items() if pred(deg(e))}


# ---------- natural isomorphism checker ----------

def check_iso(F, H, phi, nmax, label, sample5=0):
    for n in range(nmax + 1):
        U = frozenset(range(n))
        src, tgt = F.structs(U), H.structs(U)
        img = [phi(U, a) for a in src]
        check(len(set(img)) == len(img) and set(img) == set(tgt), '%s bij n=%d' % (label, n))
        perms = list(itertools.permutations(range(n))) if n <= 4 else []
        for p in perms:
            sig = dict(zip(range(n), p))
            ok = all(phi(U, F.tr(sig, a)) == H.tr(sig, phi(U, a)) for a in src)
            check(ok, '%s nat n=%d %s' % (label, n, p))
    if sample5:
        n = nmax + 1
        U = frozenset(range(n))
        src, tgt = F.structs(U), H.structs(U)
        img = [phi(U, a) for a in src]
        check(len(set(img)) == len(img) and set(img) == set(tgt), '%s bij n=%d' % (label, n))
        for _ in range(sample5):
            p = list(range(n)); random.shuffle(p)
            sig = dict(zip(range(n), p))
            check(all(phi(U, F.tr(sig, a)) == H.tr(sig, phi(U, a)) for a in src), '%s nat n=%d' % (label, n))


def fv_equal(F, G, N, label):
    for n in range(N + 1):
        for lam in partitions(n):
            sig = perm_of_type(lam)
            check(fix(F, sig, n) == fix(G, sig, n), '%s fix %s' % (label, lam))


# ======================= the checks =======================
section_counts = {}


def sec(name):
    section_counts[name] = CHECKS


BASE = {'E': E, 'L': L, 'C': C, 'Par': Par, 'P': P, 'S': S}
SETS = {
    'even': lambda n: n % 2 == 0, 'odd': lambda n: n % 2 == 1, '1mod3': lambda n: n % 3 == 1,
    'ge2': lambda n: n >= 2, 'empty': lambda n: False, '{0,3}': lambda n: n in (0, 3),
}
EA = {k: restrict(E, p, k) for k, p in SETS.items()}

# --- §1 Proposition 1.1
c0 = CHECKS
for fn, F in BASE.items():
    for an, pa in SETS.items():
        FA = restrict(F, pa, an)
        check_iso(FA, cart(F, EA[an]), lambda U, a: (a, U), 4, '1.1a %s %s' % (fn, an), sample5=5)
        Fc = restrict(F, lambda n, pa=pa: not pa(n), 'c' + an)
        S_ = ssum(FA, Fc)
        check_iso(F, S_, lambda U, a, pa=pa: (0, a) if pa(len(U)) else (1, a), 4, '1.1c %s %s' % (fn, an))
        # (b) (F_A)_B = F_{A∩B} with B = odd: identical structure sets
        for n in range(6):
            U = frozenset(range(n))
            check(restrict(FA, SETS['odd'], 'odd').structs(U) == (F.structs(U) if pa(n) and n % 2 else []),
                  '1.1b %s %s %d' % (fn, an, n))
s1 = CHECKS - c0

# --- §2 Theorem 2.2 (multisection) and Exercise 2.3
N2 = 6
c0 = CHECKS
ZS = {}
for fn, F in list(BASE.items()) + [('A', A)]:
    N = 5 if fn == 'A' else N2
    if fn in ('S', 'Par', 'P', 'L'):
        N = 6
    zf = Zpoly(fixvec(F, N), NMAX)
    ZS[fn] = zf
    tz = tau(zf)
    for m in range(1, 5):
        w = cmath.exp(2j * cmath.pi / m)
        for r in range(m):
            lhs = Zpoly(fixvec(restrict(F, lambda n, m=m, r=r: n % m == r, ''), N), NMAX)
            rhs = {}
            for j in range(m):
                ev = evalt(tz, w ** j)
                for k, v in ev.items():
                    rhs[k] = rhs.get(k, 0) + w ** (-j * r) * v / m
            check(close(drop_t(lhs), rhs), '2.2 %s m=%d r=%d' % (fn, m, r))
            # mutation: twist x1 only must fail somewhere (recorded, not a check)
    # Exercise 2.3 literal form
    ze = Zpoly(fixvec(restrict(F, SETS['even'], ''), N), NMAX)
    neg = {(t, e): v * (-1) ** sum(c for i, c in enumerate(e) if i % 2 == 0) for (t, e), v in zf.items()}
    check(drop_t(ze) == drop_t({k: v / 2 for k, v in padd(zf, neg).items()}), 'Ex2.3 %s' % fn)
# example: E~_{≡r (m)}(x) = x^r/(1-x^m)
for m in range(1, 5):
    for r in range(m):
        fv = fixvec(restrict(E, lambda n, m=m, r=r: n % m == r, ''), 6)
        # type series: sum over n of Z(x, x^2, ...) coefficient = number of types = fix-average
        types = [sum(Fraction(fv[l], zlam(l)) for l in partitions(n)) for n in range(7)]
        check(types == [1 if n % m == r else 0 for n in range(7)], 'E~ multisection m=%d r=%d' % (m, r))
s2 = CHECKS - c0

# --- §3 sum, product, derivative, pointing, Cartesian
c0 = CHECKS
PAIRS = [('L', 'C'), ('E', 'Par'), ('P', 'X'), ('C', 'E')]
BX = dict(BASE); BX['X'] = X
for fn, gn in PAIRS:
    F, G = BX[fn], BX[gn]
    for an in ('even', 'odd', 'ge2', '{0,3}'):
        pa = SETS[an]
        # 3.1 identity
        for n in range(5):
            U = frozenset(range(n))
            check(restrict(ssum(F, G), pa, '').structs(U) == ssum(restrict(F, pa, ''), restrict(G, pa, '')).structs(U), '3.1')
        # 3.3 (F_A)' = (F')_{A-1}: fixed points per cycle type
        fv_equal(deriv(restrict(F, pa, '')), restrict(deriv(F), lambda n, pa=pa: pa(n + 1), ''), 4, "3.3 %s %s" % (fn, an))
        # 3.4, 3.5
        for n in range(5):
            U = frozenset(range(n))
            check(restrict(point(F), pa, '').structs(U) == point(restrict(F, pa, '')).structs(U), '3.4')
            a = restrict(cart(F, G), pa, '').structs(U)
            check(a == cart(restrict(F, pa, ''), G).structs(U) == cart(F, restrict(G, pa, '')).structs(U)
                  == cart(restrict(F, pa, ''), restrict(G, pa, '')).structs(U), '3.5')
    # 3.2 residue form, explicit iso: (F.G)_{≡r (3)} ≅ Σ_s F_{≡s}.G_{≡r-s}
    for m in (2, 3):
        for r in range(m):
            lhs = restrict(prod(F, G), lambda n, m=m, r=r: n % m == r, '')
            terms = [prod(restrict(F, lambda n, m=m, s=s: n % m == s, ''),
                          restrict(G, lambda n, m=m, s=s, r=r: n % m == (r - s) % m, '')) for s in range(m)]
            tgt = terms[0]
            for tm in terms[1:]:
                tgt = ssum(tgt, tm)
            def phi(U, a, m=m):
                s = len(a[0]) % m
                # nested sums: ((t0 + t1) + t2): encode
                v = a
                code = None
                if m == 2:
                    return (s, v)
                return (0, (s, v)) if s < 2 else (1, v)
            check_iso(lhs, tgt, phi, 4, '3.2 %s.%s m=%d r=%d' % (fn, gn, m, r))
# 3.3 iterated: (F_A)'' = (F'')_{A-2} via fix counts, and derivative of a restriction via fixed points
for fn in ('L', 'C', 'P'):
    F = BASE[fn]
    for an in ('even', '1mod3', '{0,3}'):
        pa = SETS[an]
        fv_equal(deriv(deriv(restrict(F, pa, ''))), restrict(deriv(deriv(F)), lambda n, pa=pa: pa(n + 2), ''), 4,
                 '3.3 iter %s %s' % (fn, an))
s3 = CHECKS - c0

# --- §4 substitution
c0 = CHECKS
Pp = restrict(P, lambda n: n >= 1, '+')
Lp = restrict(L, lambda n: n >= 1, '+')
E2 = restrict(E, lambda n: n == 2, '2')
SUBS = [('E', E, 'C', C, 6), ('L', L, 'P+', Pp, 5), ('C', C, 'L+', Lp, 5), ('E', E, 'A', A, 5),
        ('Par', Par, 'X+E2', ssum(X, E2), 6), ('E', E, 'X', X, 6)]
naive_fail = 0
for fn, F, gn, G, N in SUBS:
    zfg = Zpoly(fixvec(comp(F, G), N), N)
    zf = Zpoly(fixvec(F, N), N)
    zg = Zpoly(fixvec(G, N), N)
    tg = tau(zg)
    gs = {k: adams(tg, k, N) for k in range(1, N + 1)}
    rhs = pleth(zf, gs, N)
    check(tau(zfg) == rhs, '4.1 %s(%s)' % (fn, gn))
    # same identity read as plain plethysm Z_F o (tau Z_G) with t a plethystic variable (p_k[t] = t^k):
    # i.e. tau commutes with plethysm.  (identical computation; recorded as the reading)
    naive = pleth(zf, {k: adams(tg, k, N, raise_t=False) for k in range(1, N + 1)}, N)
    only_x1 = all(sum(e[1:]) == 0 for (_, e) in zf)
    if naive != tau(zfg):
        naive_fail += 1
    else:
        print('naive twist agrees for %s(%s) to degree %d' % (fn, gn, N))
    # observation after the first run: the naive rule is wrong exactly when Z_F involves some x_k, k >= 2
    check((naive == tau(zfg)) == only_x1, '4.1 naive agrees iff Z_F involves x1 only: %s(%s)' % (fn, gn))
    # Corollary 4.2 at m = 2, 3: residue filter of composite = formula
    for m in (2, 3):
        w = cmath.exp(2j * cmath.pi / m)
        for r in range(m):
            lhs = Zpoly(fixvec(restrict(comp(F, G), lambda n, m=m, r=r: n % m == r, ''), N), N)
            acc = {}
            for j in range(m):
                ev = evalt(rhs, w ** j)
                for k, v in ev.items():
                    acc[k] = acc.get(k, 0) + w ** (-j * r) * v / m
            check(close(drop_t(lhs), acc), '4.2 %s(%s) m=%d r=%d' % (fn, gn, m, r))
# Proposition 4.3
for fn, F, gn, G, d in [('E', E, 'C2', restrict(C, lambda n: n == 2, ''), 2), ('L', L, 'P2', restrict(P, lambda n: n == 2, ''), 2),
                        ('C', C, 'E3', restrict(E, lambda n: n == 3, ''), 3), ('S', S, 'L2', restrict(L, lambda n: n == 2, ''), 2)]:
    for n in range(7):
        U = frozenset(range(n))
        lhs = comp(F, G).structs(U)
        if n % d:
            check(lhs == [], '4.3 zero %s %d' % (fn, n))
        else:
            rhs = comp(restrict(F, lambda k, q=n // d: k == q, ''), G).structs(U)
            check(lhs == rhs, '4.3 %s(%s) n=%d' % (fn, gn, n))
# closing sentence of 4.3: (E o (X+E2))_2 is not of the form F_B o G_C (F = E, G = X+E2)
G = ssum(X, E2)
target = [len(comp(E, G).structs(frozenset(range(n)))) if n == 2 else 0 for n in range(5)]
found = []
for B in subsets(range(5)):
    for Cc in subsets(range(1, 5)):
        cnt = [len(comp(restrict(E, lambda k, B=B: k in B, ''), restrict(G, lambda k, Cc=Cc: k in Cc, '')).structs(frozenset(range(n))))
               for n in range(5)]
        if cnt == target:
            found.append((B, Cc))
check(found == [], '4.3 closing: no F_B o G_C equals (E(X+E2))_2 on sizes <= 4 (B ⊆ [0,4], C ⊆ [1,4])')
s4 = CHECKS - c0

# --- §5 functorial composition
c0 = CHECKS
Peven = restrict(P, SETS['even'], 'even')
FC_PAIRS = [('P', P, 'E2', E2, 4), ('P', P, 'P', P, 3), ('E', E, 'L', L, 4), ('L', L, 'E2', E2, 4),
            ('P', P, 'C', C, 4), ('Peven', Peven, 'P', P, 3)]
for fn, F, gn, G, N in FC_PAIRS:
    gcount = [len(G.structs(frozenset(range(n)))) for n in range(N + 1)]
    k0 = len(F.structs(frozenset()))
    for bn in ('even', 'ge2', 'empty'):
        pb = SETS[bn]
        # (a) F_B [] G = (F [] G)_{n : g_n in B}  -- identical structure sets
        for n in range(N + 1):
            U = frozenset(range(n))
            lhs = fcomp(restrict(F, pb, ''), G).structs(U)
            rhs = fcomp(F, G).structs(U) if pb(gcount[n]) else []
            check(lhs == rhs, '5.1a %s[]%s %s %d' % (fn, gn, bn, n))
    for an in ('even', 'ge2', 'empty', 'odd'):
        pa = SETS[an]
        lhs = fcomp(F, restrict(G, pa, ''))
        rhs = ssum(restrict(fcomp(F, G), pa, ''), prod(const(k0, 'F[0]'), restrict(E, lambda n, pa=pa: not pa(n), '')))
        fv_equal(lhs, rhs, N, '5.1b %s[]%s_%s' % (fn, gn, an))
        # explicit iso
        def phi(U, a, pa=pa):
            if pa(len(U)):
                return (0, a)
            return (1, (frozenset(), ('c', F_index[a]), U))
        F_index = {s: i for i, s in enumerate(F.structs(frozenset()))}
        check_iso(lhs, rhs, phi, N, '5.1b iso %s[]%s_%s' % (fn, gn, an))
    # (c) (F [] G)_n = (F_{g_n} [] G)_n
    for n in range(N + 1):
        U = frozenset(range(n))
        check(fcomp(F, G).structs(U) == fcomp(restrict(F, lambda k, q=gcount[n]: k == q, ''), G).structs(U), '5.1c')
# example P [] E2 = E + E2, and (P [] E)_2 = 2 E2
fv_equal(fcomp(P, E2), ssum(E, E2), 5, '5.1 example')
fv_equal(restrict(fcomp(P, E), lambda n: n == 2, ''), ssum(E2, E2), 4, '5.1 example b')
# graph count via P [] P^[2], P^[2] = E2.E
P2 = prod(E2, E)
for n in range(5):
    check(len(fcomp(P, P2).structs(frozenset(range(n)))) == 2 ** (n * (n - 1) // 2), 'graphs %d' % n)
s5 = CHECKS - c0

# --- §6 residue-graded recursion for rooted trees
c0 = CHECKS
N6 = 6
fvA = fixvec(A, N6)
for m in (2, 3):
    Ar = [restrict(A, lambda n, m=m, r=r: n % m == r, '') for r in range(m)]
    EA_ = comp(E, A)
    for r in range(m):
        # (i) A_r ≅ X . E(A)_{≡ r-1}
        rhs = prod(X, restrict(EA_, lambda n, m=m, r=r: n % m == (r - 1) % m, ''))
        fv_equal(Ar[r], rhs, 5, '6.1(i) m=%d r=%d' % (m, r))
    # (ii) E(A)_{≡t} ≅ Σ_c Π_s E_{≡c_s (m_s)}(A_s)
    from math import gcd
    ms = [m // gcd(s, m) for s in range(m)]
    for t in range(m):
        tot = None
        for c in itertools.product(*[range(x) for x in ms]):
            if sum(s * c[s] for s in range(m)) % m != t:
                continue
            term = None
            for s in range(m):
                f = comp(restrict(E, lambda n, q=ms[s], cs=c[s]: n % q == cs, ''), Ar[s])
                term = f if term is None else prod(term, f)
            tot = term if tot is None else ssum(tot, term)
        fv_equal(restrict(EA_, lambda n, m=m, t=t: n % m == t, ''), tot, 5, '6.1(ii) m=%d t=%d' % (m, t))
# graded system solved on cycle indices by iteration, compared with residue filter of Z_A
NI = 7


def Zset_res(q, c, N):
    """cycle index of E_{≡c (q)} to degree N, from constructed structures."""
    return Zpoly(fixvec(restrict(E, lambda n: n % q == c, ''), N), N)


ZA_constructed = Zpoly(fvA, NI)
for m in (2, 3):
    from math import gcd
    ms = [m // gcd(s, m) for s in range(m)]
    ZE = {(q, c): Zset_res(q, c, NI) for q in set(ms) for c in range(q)}
    x1 = {(0, exps_of((1,), NI)): Fraction(1)}
    Z = [dict() for _ in range(m)]
    for it in range(NI + 1):
        ad = [{k: adams(Z[s], k, NI) for k in range(1, NI + 1)} for s in range(m)]
        newZ = []
        for r in range(m):
            acc = {}
            for c in itertools.product(*[range(x) for x in ms]):
                if (1 + sum(s * c[s] for s in range(m))) % m != r % m:
                    continue
                term = dict(x1)
                for s in range(m):
                    term = pmul(term, pleth(ZE[(ms[s], c[s])], ad[s], NI), NI)
                acc = padd(acc, term)
            newZ.append(acc)
        Z = newZ
    # independent Z_A to degree 7 by iterating Z_A = x1 . Z_E o Z_A
    ZEfull = Zset_res(1, 0, NI)
    ZA = {}
    for it in range(NI + 1):
        ZA = pmul(x1, pleth(ZEfull, {k: adams(ZA, k, NI) for k in range(1, NI + 1)}, NI), NI)
    check(deg_filter(ZA, lambda n: n <= 6) == {k: v for k, v in ZA_constructed.items() if deg(k[1]) <= 6}, 'Z_A iterate = constructed (deg<=6)')
    for r in range(m):
        check(Z[r] == deg_filter(ZA, lambda n, r=r, m=m: n % m == r), '6.1 system m=%d r=%d' % (m, r))


def types(p, N):
    out = [Fraction(0)] * (N + 1)
    for (t, e), v in p.items():
        out[deg(e)] += v
    return out


ty = types(ZA, NI)
check([int(v) for v in ty[1:8]] == [1, 1, 2, 4, 9, 20, 48], 'A000081 to 7')
check([int(ty[n]) for n in (1, 3, 5, 7)] == [1, 2, 9, 48] and [int(ty[n]) for n in (2, 4, 6)] == [1, 4, 20], 'odd/even tree counts')
# beyond 7 via the classical recurrence, independent of species code
a = [0, 1]
for n in range(1, 10):
    s_ = sum(sum(d * a[d] for d in range(1, k + 1) if k % d == 0) * a[n - k + 1] for k in range(1, n + 1))
    a.append(s_ // n)
check(a[1:11] == [1, 1, 2, 4, 9, 20, 48, 115, 286, 719], 'A000081 to 10')
s6 = CHECKS - c0

# --- open item: virtual substitution F(-X)
c0 = CHECKS
for fn, zf in ZS.items():
    N = max(deg(e) for (_, e) in zf)
    neg = {(t, e): v * (-1) ** sum(e) for (t, e), v in zf.items()}          # Z_{F(-X)}
    tneg = {(t, e): v * (-1) ** deg(e) for (t, e), v in zf.items()}         # tau_{-1} Z_F
    # (a) Z_{F(-X)} = Σ_n (-1)^n sgn-twisted Z_{F_n}: ratio is sgn = (-1)^{n - cyc}
    check(all(neg[k] == tneg[k] * (-1) ** (deg(k[1]) - sum(k[1])) for k in zf), 'F(-X) sign %s' % fn)
    # (b) restriction commutes: Z_{F_A(-X)} = deg-A part of Z_{F(-X)}; multisection holds verbatim
    for m in range(1, 4):
        w = cmath.exp(2j * cmath.pi / m)
        for r in range(m):
            lhs = {(t, e): v for (t, e), v in neg.items() if deg(e) % m == r}
            acc = {}
            for j in range(m):
                for k, v in evalt(tau(neg), w ** j).items():
                    acc[k] = acc.get(k, 0) + w ** (-j * r) * v / m
            check(close(drop_t(lhs), acc), 'F(-X) multisection %s m=%d r=%d' % (fn, m, r))
    # (c) (Z_F + Z_{F(-X)})/2 is the even-cycle-count part; equals Z_{F_even} after x_k := 0 (k>=2)
    half = {k: v / 2 for k, v in padd(zf, neg).items()}
    ev = {k: v for k, v in zf.items() if deg(k[1]) % 2 == 0}
    egf = lambda p: {deg(e): v for (t, e), v in p.items() if sum(e[1:]) == 0}
    check(egf(half) == egf(ev), 'F(-X) parity agrees on F(x) %s' % fn)
# (c') ... but not on type series: E gives (1/(1-x) + (1-x))/2 != 1/(1-x^2)
negE = {(t, e): v * (-1) ** sum(e) for (t, e), v in ZS['E'].items()}
half = {k: v / 2 for k, v in padd(ZS['E'], negE).items()}
tyh = types(half, 6)
check(tyh == [1, 0, Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)], 'E: F(-X) parity type series')
s7 = CHECKS - c0

print('sections: s1 %d, s2 %d, s3 %d, s4 %d, s5 %d, s6 %d, open %d' % (s1, s2, s3, s4, s5, s6, s7))
print('naive-twist failures: %d of %d pairs' % (naive_fail, len(SUBS)))
print('checks %d, failures %d' % (CHECKS, len(FAILS)))
for f in FAILS[:40]:
    print('FAIL', f)
sys.exit(1 if FAILS else 0)
