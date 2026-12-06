#!/usr/bin/env python3
"""Finite exhaustive witness for two-sort species (bll-2013 §3.2.1, Exercises 3.13-3.17, 3.19-3.27).

Every species is a pair (gen, tr): gen(U, V) lists all structures on the 2-set (U, V) as canonical
hashable values; tr(s, sig, th) transports along the bijective multifunction (sig, th), given as dicts.
Checks (frozen in log.md):
  * functoriality: F[id] = id and F[t o g] = F[t] o F[g] for every g in S(U) x S(V) and every adjacent
    transposition t (generators), which forces F to be a homomorphism on the whole group;
  * isomorphisms: phi bijective F[U,V] -> G[U,V] and phi o F[t] = G[t] o phi for generators t
    (enough, since both transports are homomorphisms);
  * series: Z_F from fixed points of F[sig, th] by cycle type (Definition 3.27), compared
    coefficientwise with closed forms expanded independently as truncated series over Q.
Run: python3 witness.py   (pure Python 3, no dependencies; prints counts and exits non-zero on failure)
"""
import sys
from fractions import Fraction as Q
from itertools import permutations, product, combinations
from math import factorial, comb
from collections import Counter

CHECKS = Counter()
FAIL = []


def ok(cond, what):
    CHECKS[__import__('re').sub(r'\[[^]]*\]', '', what.split(':')[0]).strip()] += 1
    if not cond:
        FAIL.append(what)
        print('rejected as expected:' if 'CONTROL' in what else 'FAIL', what)


def X_(i):
    return ('x', i)


def Y_(j):
    return ('y', j)


def box(n, k):
    return tuple(X_(i) for i in range(n)), tuple(Y_(j) for j in range(k))


# ---------------------------------------------------------------- set utilities
def subsets(S):
    S = list(S)
    for r in range(len(S) + 1):
        for c in combinations(S, r):
            yield frozenset(c)


def set_partitions(S):
    S = list(S)
    if not S:
        yield []
        return
    first, rest = S[0], S[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]
        yield p + [frozenset([first])]


def cyclic_orders(S):
    """oriented cycles on S as frozensets of successor pairs"""
    S = list(S)
    if not S:
        return
    a, rest = S[0], S[1:]
    for p in permutations(rest):
        seq = (a,) + p
        yield frozenset((seq[i], seq[(i + 1) % len(seq)]) for i in range(len(seq)))


def M(d, a):
    return d[a]


# ---------------------------------------------------------------- unisort species: (gen(U), tr(s, sig))
class Sp1:
    def __init__(self, name, gen, tr):
        self.name, self.gen, self.tr = name, gen, tr


E = Sp1('E', lambda U: ['E'], lambda s, g: s)
Eplus = Sp1('E+', lambda U: ['E'] if U else [], lambda s, g: s)
ONE = Sp1('1', lambda U: ['1'] if not U else [], lambda s, g: s)
X1 = Sp1('X', lambda U: ['X'] if len(U) == 1 else [], lambda s, g: s)
L = Sp1('L', lambda U: list(permutations(U)), lambda s, g: tuple(g[a] for a in s))
Lplus = Sp1('L+', lambda U: list(permutations(U)) if U else [], L.tr)
C = Sp1('C', lambda U: list(cyclic_orders(U)), lambda s, g: frozenset((g[a], g[b]) for a, b in s))
S = Sp1('S', lambda U: [frozenset(zip(U, p)) for p in permutations(U)],
        lambda s, g: frozenset((g[a], g[b]) for a, b in s))
EPS = Sp1('eps', lambda U: list(U), lambda s, g: g[s])            # species of elements
E2 = Sp1('E2', lambda U: ['E'] if len(U) == 2 else [], lambda s, g: s)


# ---------------------------------------------------------------- two-sort species
class Sp2:
    def __init__(self, name, gen, tr):
        self.name, self.gen, self.tr = name, gen, tr


def lift_x(F):
    return Sp2(F.name + '(X)', lambda U, V: F.gen(U) if not V else [], lambda s, g, h: F.tr(s, g))


def lift_y(F):
    return Sp2(F.name + '(Y)', lambda U, V: F.gen(V) if not U else [], lambda s, g, h: F.tr(s, h))


Xs = lift_x(X1)
Ys = lift_y(X1)
One2 = Sp2('1', lambda U, V: ['1'] if not U and not V else [], lambda s, g, h: s)


def swap(F):
    return Sp2(F.name + '(Y,X)', lambda U, V: F.gen(V, U), lambda s, g, h: F.tr(s, h, g))


def add(F, G):
    return Sp2(f'({F.name}+{G.name})',
               lambda U, V: [(0, s) for s in F.gen(U, V)] + [(1, t) for t in G.gen(U, V)],
               lambda s, g, h: (s[0], (F if s[0] == 0 else G).tr(s[1], g, h)))


def mul(F, G):
    def gen(U, V):
        out = []
        for U1 in subsets(U):
            for V1 in subsets(V):
                U2 = tuple(a for a in U if a not in U1)
                V2 = tuple(b for b in V if b not in V1)
                for s in F.gen(tuple(a for a in U if a in U1), tuple(b for b in V if b in V1)):
                    for t in G.gen(U2, V2):
                        out.append((U1, V1, s, t))
        return out

    def tr(st, g, h):
        U1, V1, s, t = st
        return (frozenset(g[a] for a in U1), frozenset(h[b] for b in V1), F.tr(s, g, h), G.tr(t, g, h))
    return Sp2(f'{F.name}.{G.name}', gen, tr)


def _blocks_gen(U, V, kinds):
    """partitions of U+V into blocks, each block carrying (kind index, structure of that kind)"""
    Uset = set(U)
    for p in set_partitions(list(U) + list(V)):
        choices = []
        for B in p:
            BU = tuple(a for a in U if a in B)
            BV = tuple(b for b in V if b in B)
            opts = [(B, ki, s) for ki, K in enumerate(kinds) for s in K.gen(BU, BV)]
            if not opts:
                break
            choices.append(opts)
        else:
            yield from product(*choices)


def comp1(F, G):
    """F(G) for unisort F, two-sort G with G(0,0) = 0"""
    def gen(U, V):
        out = []
        for cells in _blocks_gen(U, V, [G]):
            labels = tuple(B for B, _, _ in cells)
            for f in F.gen(labels):
                out.append((frozenset(cells), f))
        return out

    def tr(st, g, h):
        cells, f = st
        m = {**g, **h}
        bm = {B: frozenset(m[a] for a in B) for B, _, _ in cells}
        return (frozenset((bm[B], ki, G.tr(s, g, h)) for B, ki, s in cells), F.tr(f, bm))
    return Sp2(f'{F.name}({G.name})', gen, tr)


def comp2(F, G, H):
    """F(G, H) for two-sort F (Definition 3.25), G(0,0) = H(0,0) = 0"""
    kinds = [G, H]

    def gen(U, V):
        out = []
        for cells in _blocks_gen(U, V, kinds):
            BG = tuple(B for B, ki, _ in cells if ki == 0)
            BH = tuple(B for B, ki, _ in cells if ki == 1)
            for f in F.gen(BG, BH):
                out.append((frozenset(cells), f))
        return out

    def tr(st, g, h):
        cells, f = st
        m = {**g, **h}
        bm = {B: frozenset(m[a] for a in B) for B, _, _ in cells}
        return (frozenset((bm[B], ki, kinds[ki].tr(s, g, h)) for B, ki, s in cells), F.tr(f, bm, bm))
    return Sp2(f'{F.name}({G.name},{H.name})', gen, tr)


STAR_X, STAR_Y = ('x', '*'), ('y', '*')


def dX(F):
    return Sp2(f'dX {F.name}', lambda U, V: F.gen(U + (STAR_X,), V),
               lambda s, g, h: F.tr(s, {**g, STAR_X: STAR_X}, h))


def dY(F):
    return Sp2(f'dY {F.name}', lambda U, V: F.gen(U, V + (STAR_Y,)),
               lambda s, g, h: F.tr(s, g, {**h, STAR_Y: STAR_Y}))


def fcomp(F, G, H):
    """functorial composition F box (G, H): F[G[U,V], H[U,V]]; G, H unweighted"""
    def gen(U, V):
        return F.gen(tuple(('g', a) for a in G.gen(U, V)), tuple(('h', b) for b in H.gen(U, V)))

    def tr(f, g, h):
        # transport of F along (G[g,h], H[g,h]) on the tagged label sets; labels appearing in f are mapped
        class Lazy(dict):
            def __missing__(self, key):
                tag, x = key
                return (tag, (G if tag == 'g' else H).tr(x, g, h))
        lz = Lazy()
        return F.tr(f, lz, lz)
    return Sp2(f'{F.name}[]({G.name},{H.name})', gen, tr)


def subspecies(F, pred, name):
    return Sp2(name, lambda U, V: [s for s in F.gen(U, V) if pred(s, U, V)], F.tr)


# ---------------------------------------------------------------- the species of Exercise 3.14 (direct)
def fn_gen(U, V):
    return [frozenset(zip(U, img)) for img in product(V, repeat=len(U))]


def fn_tr(f, g, h):
    return frozenset((g[a], h[b]) for a, b in f)


Phi = Sp2('Phi', fn_gen, fn_tr)
Inj = subspecies(Phi, lambda f, U, V: len({b for _, b in f}) == len(f), 'Inj')
Sur = subspecies(Phi, lambda f, U, V: {b for _, b in f} == set(V), 'Sur')
Bij = subspecies(Phi, lambda f, U, V: len(U) == len(V) and {b for _, b in f} == set(V), 'Bij')


def PhiR(R):
    """direct form of functions with R-enriched fibres: (f, {v: R-structure on f^-1(v)})"""
    def gen(U, V):
        out = []
        for f in fn_gen(U, V):
            fib = {b: tuple(a for a, c in sorted(f, key=repr) if c == b) for b in V}
            for rs in product(*[R.gen(fib[b]) for b in V]):
                out.append((f, frozenset(zip(V, rs))))
        return out

    def tr(st, g, h):
        f, rs = st
        return (fn_tr(f, g, h), frozenset((h[b], R.tr(r, g)) for b, r in rs))
    return Sp2(f'Phi_{R.name}', gen, tr)


# ---------------------------------------------------------------- group machinery
def perms_of(T):
    return [dict(zip(T, p)) for p in permutations(T)]


def gens_of(T):
    out = []
    for i in range(len(T) - 1):
        d = {a: a for a in T}
        d[T[i]], d[T[i + 1]] = T[i + 1], T[i]
        out.append(d)
    return out


def idmap(T):
    return {a: a for a in T}


def compose(t, g):
    return {a: t[g[a]] for a in g}


def check_functorial(F, n, k):
    U, V = box(n, k)
    structs = F.gen(U, V)
    ok(len(set(structs)) == len(structs), f'distinct:{F.name}[{n},{k}]')
    sset = set(structs)
    iU, iV = idmap(U), idmap(V)
    ok(all(F.tr(s, iU, iV) == s for s in structs), f'identity:{F.name}[{n},{k}]')
    gensU, gensV = gens_of(U), gens_of(V)
    for g in perms_of(U):
        for h in perms_of(V):
            img = [F.tr(s, g, h) for s in structs]
            ok(set(img) == sset, f'bijective transport:{F.name}[{n},{k}]')
            for t in gensU:
                ok(all(F.tr(s, compose(t, g), h) == F.tr(i, t, iV) for s, i in zip(structs, img)),
                   f'functoriality:{F.name}[{n},{k}]')
            for t in gensV:
                ok(all(F.tr(s, g, compose(t, h)) == F.tr(i, iU, t) for s, i in zip(structs, img)),
                   f'functoriality:{F.name}[{n},{k}]')


def check_iso(F, G, phi, n, k, label):
    U, V = box(n, k)
    A, B = F.gen(U, V), G.gen(U, V)
    im = [phi(s, U, V) for s in A]
    ok(len(set(im)) == len(A) and set(im) == set(B), f'iso bijective:{label}[{n},{k}]')
    iU, iV = idmap(U), idmap(V)
    for t in gens_of(U):
        ok(all(phi(F.tr(s, t, iV), U, V) == G.tr(p, t, iV) for s, p in zip(A, im)), f'iso natural:{label}[{n},{k}]')
    for t in gens_of(V):
        ok(all(phi(F.tr(s, iU, t), U, V) == G.tr(p, iU, t) for s, p in zip(A, im)), f'iso natural:{label}[{n},{k}]')


def partitions_int(n, mx=None):
    mx = n if mx is None else mx
    if n == 0:
        yield ()
        return
    for p in range(min(n, mx), 0, -1):
        for r in partitions_int(n - p, p):
            yield (p,) + r


def perm_of_type(T, lam):
    d, i = {}, 0
    for p in lam:
        cyc = T[i:i + p]
        for j in range(p):
            d[cyc[j]] = cyc[(j + 1) % p]
        i += p
    return d


def ctype(lam, D):
    c = [0] * D
    for p in lam:
        c[p - 1] += 1
    return tuple(c)


def zee(lam):
    r = 1
    for p, m in Counter(lam).items():
        r *= p ** m * factorial(m)
    return r


def cycle_index(F, D, nmax=None, kmax=None):
    """Z_F truncated to x-degree <= nmax, y-degree <= kmax; keys (ctype x, ctype y)"""
    nmax = D if nmax is None else nmax
    kmax = D if kmax is None else kmax
    Z = {}
    for n in range(nmax + 1):
        for k in range(kmax + 1):
            U, V = box(n, k)
            structs = F.gen(U, V)
            for lam in partitions_int(n):
                g = perm_of_type(U, lam)
                for mu in partitions_int(k):
                    h = perm_of_type(V, mu)
                    fx = sum(1 for s in structs if F.tr(s, g, h) == s)
                    if fx:
                        Z[(ctype(lam, D), ctype(mu, D))] = Q(fx, zee(lam) * zee(mu))
    return Z


def orbit_count(structs, tr, gens):
    parent = {s: s for s in structs}

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for g, h in gens:
        for s in structs:
            a, b = find(s), find(tr(s, g, h))
            if a != b:
                parent[a] = b
    return len({find(s) for s in structs})


# ---------------------------------------------------------------- truncated series over Q in x1..xD, y1..yD
class PS:
    """dict: (ax tuple, ay tuple) -> Q; weighted x-degree and y-degree each <= D"""

    def __init__(self, D, d=None):
        self.D, self.d = D, {k: v for k, v in (d or {}).items() if v != 0}

    @staticmethod
    def deg(a):
        return sum((i + 1) * e for i, e in enumerate(a))

    def __add__(s, o):
        o = o if isinstance(o, PS) else PS.const(s.D, o)
        d = dict(s.d)
        for k, v in o.d.items():
            d[k] = d.get(k, 0) + v
        return PS(s.D, d)

    __radd__ = __add__

    def __neg__(s):
        return PS(s.D, {k: -v for k, v in s.d.items()})

    def __sub__(s, o):
        return s + (-(o if isinstance(o, PS) else PS.const(s.D, o)))

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if not isinstance(o, PS):
            return PS(s.D, {k: v * o for k, v in s.d.items()})
        d = {}
        for (a1, b1), v1 in s.d.items():
            for (a2, b2), v2 in o.d.items():
                a = tuple(x + y for x, y in zip(a1, a2))
                b = tuple(x + y for x, y in zip(b1, b2))
                if PS.deg(a) <= s.D and PS.deg(b) <= s.D:
                    d[(a, b)] = d.get((a, b), 0) + v1 * v2
        return PS(s.D, d)

    __rmul__ = __mul__

    @staticmethod
    def const(D, c):
        z = (0,) * D
        return PS(D, {(z, z): Q(c)})

    @staticmethod
    def var(D, which, i):
        z = [0] * D
        if i > D:
            return PS(D)
        z[i - 1] = 1
        a = tuple(z)
        zz = (0,) * D
        return PS(D, {(a, zz) if which == 'x' else (zz, a): Q(1)})

    def c0(s):
        z = (0,) * s.D
        return s.d.get((z, z), 0)

    def powers(s, mx):
        out, p = [PS.const(s.D, 1)], PS.const(s.D, 1)
        for _ in range(mx):
            p = p * s
            out.append(p)
        return out

    def exp(s):
        assert s.c0() == 0
        return sum((p * Q(1, factorial(m)) for m, p in enumerate(s.powers(2 * s.D))), PS(s.D))

    def log1p(s):
        assert s.c0() == 0
        return sum((p * Q((-1) ** (m + 1), m) for m, p in enumerate(s.powers(2 * s.D)) if m), PS(s.D))

    def geom(s):  # 1/(1-s)
        assert s.c0() == 0
        return sum(s.powers(2 * s.D), PS(s.D))

    def pleth(s, n):  # p_n o s : x_i -> x_{ni}, y_i -> y_{ni}
        d = {}
        D = s.D
        for (a, b), v in s.d.items():
            na, nb = [0] * D, [0] * D
            good = True
            for i, e in enumerate(a):
                if e:
                    if (i + 1) * n > D:
                        good = False
                        break
                    na[(i + 1) * n - 1] += e
            for i, e in enumerate(b):
                if e and good:
                    if (i + 1) * n > D:
                        good = False
                        break
                    nb[(i + 1) * n - 1] += e
            if good:
                d[(tuple(na), tuple(nb))] = d.get((tuple(na), tuple(nb)), 0) + v
        return PS(D, d)

    def trunc(s, nmax, kmax):
        return PS(s.D, {(a, b): v for (a, b), v in s.d.items() if PS.deg(a) <= nmax and PS.deg(b) <= kmax})

    def gen_series(s):  # x1=x, y1=y, others 0  -> dict (n,k)-> coefficient of x^n y^k
        out = {}
        for (a, b), v in s.d.items():
            if all(e == 0 for e in a[1:]) and all(e == 0 for e in b[1:]):
                out[(a[0], b[0])] = out.get((a[0], b[0]), 0) + v
        return {k: v for k, v in out.items() if v}

    def type_series(s):  # x_i = x^i, y_i = y^i
        out = {}
        for (a, b), v in s.d.items():
            key = (PS.deg(a), PS.deg(b))
            out[key] = out.get(key, 0) + v
        return {k: v for k, v in out.items() if v}

    def y_to_powers(s):  # y_i -> y^i, keep x_i : returns dict (ax, k) -> coefficient
        out = {}
        for (a, b), v in s.d.items():
            key = (a, PS.deg(b))
            out[key] = out.get(key, 0) + v
        return {k: v for k, v in out.items() if v}


def ps_of(Z, D):
    return PS(D, dict(Z))


def ZE(D, arg):
    """Z_E o arg (plethysm): exp(sum_n p_n[arg]/n)"""
    return sum((arg.pleth(n) * Q(1, n) for n in range(1, D + 1)), PS(D)).exp()


def phi_euler(n):
    return sum(1 for i in range(1, n + 1) if __import__('math').gcd(i, n) == 1)


def ZC(D, arg):
    """Z_C o arg: sum_k phi(k)/k log 1/(1 - p_k[arg])"""
    return sum(((-arg.pleth(k)).log1p() * Q(-phi_euler(k), k) for k in range(1, D + 1)), PS(D))


def ZS(D, arg):
    """Z_S o arg: prod_k 1/(1 - p_k[arg])"""
    r = PS.const(D, 1)
    for k in range(1, D + 1):
        r = r * arg.pleth(k).geom()
    return r


def ZL(D, arg):
    return arg.geom()


def same(A, B, label):
    keys = set(A) | set(B)
    bad = [k for k in keys if A.get(k, 0) != B.get(k, 0)]
    ok(not bad, f'series:{label}' + (f' first mismatch {bad[0]}: {A.get(bad[0], 0)} vs {B.get(bad[0], 0)}' if bad else ''))


def expected_trunc(P, nmax, kmax):
    return {k: v for k, v in P.trunc(nmax, kmax).d.items()}


# ================================================================= the checks
def main():
    D = 4
    x = lambda i: PS.var(D, 'x', i)
    y = lambda i: PS.var(D, 'y', i)

    # --- §3.2.1: functoriality of every species used (Definition 3.20) --------------------------
    basic = [Phi, Inj, Sur, Bij, Xs, Ys, mul(Xs, Ys)]
    for F in basic:
        for n in range(4):
            for k in range(4):
                check_functorial(F, n, k)

    # --- Exercise 3.14 a): Phi = E(E(X) Y), Inj = E((1+X) Y), Sur = E(E+(X) Y), Bij = E(X Y) -------
    def via_fibres(Rx):
        return comp1(E, mul(Rx, Ys))
    targets = {'Phi': (Phi, lift_x(E)), 'Inj': (Inj, add(One2, Xs)), 'Sur': (Sur, lift_x(Eplus)), 'Bij': (Bij, Xs)}

    def fibre_map(Rx):
        def phi(f, U, V):
            cells = []
            for b in V:
                fib = tuple(a for a in U if (a, b) in f)
                # the R(X).Y-structure on block fib+{b}: product structure (U1, V1, r, 'X')
                rx = Rx.gen(fib, ())
                assert len(rx) == 1
                cells.append((frozenset(fib) | {b}, 0, (frozenset(fib), frozenset(), rx[0], 'X')))
            return (frozenset(cells), 'E')
        return phi
    for name, (F, Rx) in targets.items():
        G = via_fibres(Rx)
        for n in range(4):
            for k in range(4):
                check_functorial(G, n, k) if n + k <= 5 else None
                check_iso(F, G, fibre_map(Rx), n, k, f'Ex3.14a {name}=E(R(X)Y)')

    # --- Exercise 3.14 b): derivative identities as explicit natural isomorphisms ----------------
    # i) dX Phi = Y . dY Phi : f on U+*x  ->  (v = f(*x), f|U with v renamed *y)
    def b1(f, U, V):
        v = dict(f)[STAR_X]
        g = frozenset((a, STAR_Y if b == v else b) for a, b in f if a != STAR_X)
        return (frozenset(), frozenset([v]), 'X', g)
    # ii) (1+X) dX Inj = Y dY Inj ; forward from the right-hand side for readability, so phi: RHS -> LHS
    def b2(st, U, V):
        _, V1, _, g = st
        (v,) = tuple(V1)
        gd = dict(g)
        pre = [a for a, b in g if b == STAR_Y]
        if not pre:
            f = frozenset(list(g) + [(STAR_X, v)])
            return (frozenset(), frozenset(), (0, '1'), f)
        (u,) = pre
        f = frozenset([(a, b) for a, b in g if a != u] + [(STAR_X, v)])
        return (frozenset([u]), frozenset(), (1, 'X'), f)
    # iii) dX Sur = Y . Sur + Y . dY Sur
    def b3(f, U, V):
        fd = dict(f)
        v = fd[STAR_X]
        rest = frozenset((a, b) for a, b in f if a != STAR_X)
        if v not in {b for _, b in rest}:
            return (0, (frozenset(), frozenset([v]), 'X', rest))
        g = frozenset((a, STAR_Y if b == v else b) for a, b in rest)
        return (1, (frozenset(), frozenset([v]), 'X', g))
    # iv) dX Bij = Y Bij, dY Bij = X Bij ; v) Bij(X,Y) = Bij(Y,X) by inversion
    def b4(f, U, V):
        v = dict(f)[STAR_X]
        return (frozenset(), frozenset([v]), 'X', frozenset((a, b) for a, b in f if a != STAR_X))

    def b4y(f, U, V):
        u = [a for a, b in f if b == STAR_Y][0]
        return (frozenset([u]), frozenset(), 'X', frozenset((a, b) for a, b in f if a != u))

    def b5(f, U, V):
        return frozenset((b, a) for a, b in f)
    for n in range(4):
        for k in range(4):
            check_iso(dX(Phi), mul(Ys, dY(Phi)), b1, n, k, 'Ex3.14b-i dX Phi = Y dY Phi')
            check_iso(mul(Ys, dY(Inj)), mul(add(One2, Xs), dX(Inj)), b2, n, k, 'Ex3.14b-ii (1+X)dX Inj = Y dY Inj')
            check_iso(dX(Sur), add(mul(Ys, Sur), mul(Ys, dY(Sur))), b3, n, k, 'Ex3.14b-iii dX Sur = Y(1+dY)Sur')
            check_iso(dX(Bij), mul(Ys, Bij), b4, n, k, 'Ex3.14b-iv dX Bij = Y Bij')
            check_iso(dY(Bij), mul(Xs, Bij), b4y, n, k, 'Ex3.14b-iv dY Bij = X Bij')
            check_iso(Bij, swap(Bij), b5, n, k, 'Ex3.14b-v Bij(X,Y) = Bij(Y,X)')

    # --- Exercise 3.14 c), d), e): series ---------------------------------------------------------
    one = PS.const(D, 1)
    ZE_X = ZE(D, x(1))
    expect = {
        'Phi': ZE(D, ZE_X * y(1)),
        'Inj': ZE(D, (one + x(1)) * y(1)),
        'Sur': ZE(D, (ZE_X - one) * y(1)),
        'Bij': ZE(D, x(1) * y(1)),
    }
    # the printed closed form of Z_Phi: exp(sum_n y_n/n exp(sum_m x_{nm}/m))
    printed = sum((y(n) * Q(1, n) * sum((x(n * m) * Q(1, m) for m in range(1, D + 1)), PS(D)).exp()
                   for n in range(1, D + 1)), PS(D)).exp()
    Zs = {name: ps_of(cycle_index(F, D), D) for name, F in [('Phi', Phi), ('Inj', Inj), ('Sur', Sur), ('Bij', Bij)]}
    same(Zs['Phi'].d, printed.d, 'Ex3.14c-ii Z_Phi printed form')
    for name in expect:
        same(Zs[name].d, expect[name].d, f'Ex3.14d Z_{name} = Z_E o (Z_R(X) y1)')
    # c-i: type series of Phi = 1/prod_{j>=0}(1 - x^j y)
    tp = Zs['Phi'].type_series()
    prod_ = {(0, 0): Q(1)}
    for j in range(D + 1):  # multiply by 1/(1 - x^j y) truncated
        new = {}
        for (a, b), v in prod_.items():
            for r in range(D + 1 - b):
                if a + j * r <= D:
                    new[(a + j * r, b + r)] = new.get((a + j * r, b + r), 0) + v
        prod_ = new
    same(tp, prod_, 'Ex3.14c-i type series of Phi')
    # d: the closed type series of Inj, Sur, Bij (derived here; see record §3)
    def prodseries(factors):
        r = {(0, 0): Q(1)}
        for (i, j) in factors:  # 1/(1 - x^i y^j)
            new = {}
            for (a, b), v in r.items():
                t = 0
                while a + i * t <= D and b + j * t <= D:
                    new[(a + i * t, b + j * t)] = new.get((a + i * t, b + j * t), 0) + v
                    t += 1
                    if i == 0 and j == 0:
                        break
            r = new
        return r
    same(Zs['Inj'].type_series(), prodseries([(0, 1), (1, 1)]), 'Ex3.14d type series Inj = 1/((1-y)(1-xy))')
    same(Zs['Sur'].type_series(), prodseries([(i, 1) for i in range(1, D + 1)]), 'Ex3.14d type series Sur = prod_{i>=1} 1/(1-x^i y)')
    same(Zs['Bij'].type_series(), prodseries([(1, 1)]), 'Ex3.14d type series Bij = 1/(1-xy)')
    # types by orbit counting agree with Burnside
    for name, F in [('Phi', Phi), ('Inj', Inj), ('Sur', Sur), ('Bij', Bij)]:
        for n in range(D + 1):
            for k in range(D + 1):
                U, V = box(n, k)
                gens = [(t, idmap(V)) for t in gens_of(U)] + [(idmap(U), t) for t in gens_of(V)]
                oc = orbit_count(F.gen(U, V), F.tr, gens)
                ok(oc == Zs[name].type_series().get((n, k), 0), f'Burnside two-sort:{name}[{n},{k}]')
    # e: Phi_R = E(R(X) Y) for R in {C, L, E2}: direct (fibre-enriched functions) vs composite, and Z
    for R, ZR in [(C, ZC(D, x(1))), (L, ZL(D, x(1))), (E2, (x(1) * x(1) + x(2)) * Q(1, 2))]:
        P = PhiR(R)
        G = comp1(E, mul(lift_x(R), Ys))

        def phiR(st, U, V, R=R):
            f, rs = st
            rd = dict(rs)
            cells = []
            for b in V:
                fib = tuple(a for a in U if (a, b) in f)
                cells.append((frozenset(fib) | {b}, 0, (frozenset(fib), frozenset(), rd[b], 'X')))
            return (frozenset(cells), 'E')
        for n in range(4):
            for k in range(3):
                check_functorial(P, n, k)
                check_iso(P, G, phiR, n, k, f'Ex3.14e Phi_{R.name} = E({R.name}(X)Y)')
        same(ps_of(cycle_index(P, D, 4, 3), D).d, ZE(D, ZR * y(1)).trunc(4, 3).d, f'Ex3.14e Z_Phi_{R.name}')

    # --- Exercise 3.16: S(X) S(Y) S^mix(X,Y) = S(X+Y) ------------------------------------------
    SXY = comp1(S, add(Xs, Ys))   # S(X+Y): permutation of blocks that are singletons of either sort

    def perm_direct():
        def gen(U, V):
            W = U + V
            return [frozenset(zip(W, p)) for p in permutations(W)]
        return Sp2('S(X+Y) direct', gen, lambda s, g, h: frozenset(({**g, **h}[a], {**g, **h}[b]) for a, b in s))
    Sdir = perm_direct()

    def cycles(p):
        d = dict(p)
        seen, out = set(), []
        for a in d:
            if a in seen:
                continue
            c, b = [], a
            while b not in seen:
                seen.add(b)
                c.append(b)
                b = d[b]
            out.append(c)
        return out
    Smix = Sp2('Smix', lambda U, V: [s for s in Sdir.gen(U, V)
                                     if all(any(a[0] == 'x' for a in c) and any(a[0] == 'y' for a in c) for c in cycles(s))],
               Sdir.tr)
    SX, SY = lift_x(S), lift_y(S)
    lhs = mul(mul(SX, SY), Smix)

    # product structure is ((U1,V1,s,t) of SX.SY) then Smix; build matching canonical form
    def split2(s, U, V):
        cs = cycles(s)
        px = frozenset(p for p in s if all(a[0] == 'x' for a in next(c for c in cs if p[0] in c)))
        py = frozenset(p for p in s if all(a[0] == 'y' for a in next(c for c in cs if p[0] in c)))
        pm = frozenset(p for p in s if p not in px and p not in py)
        Ux = frozenset(a for a, _ in px)
        Vy = frozenset(a for a, _ in py)
        inner = (Ux, frozenset(), px, py)
        return (Ux, Vy, inner, pm)
    for n in range(4):
        for k in range(4):
            check_functorial(Smix, n, k) if n + k <= 5 else None
            check_iso(Sdir, lhs, split2, n, k, 'Ex3.16a S(X)S(Y)Smix = S(X+Y)')
    ZSmix = ps_of(cycle_index(Smix, D), D)
    expectSmix = PS.const(D, 1)
    for nn in range(1, D + 1):
        expectSmix = expectSmix * (one - x(nn)) * (one - y(nn)) * (x(nn) + y(nn)).geom()
    same(ZSmix.d, expectSmix.d, 'Ex3.16b-iii Z_Smix = prod (1-x_n)(1-y_n)/(1-x_n-y_n)')
    gS = ZSmix.gen_series()
    egs = {}
    for (a, b), v in ((one - x(1)) * (one - y(1)) * (x(1) + y(1)).geom()).gen_series().items():
        egs[(a, b)] = v
    same(gS, egs, 'Ex3.16b-i Smix(x,y) = (1-x)(1-y)/(1-x-y)')
    tS = ZSmix.type_series()
    et = {(0, 0): Q(1)}
    # prod_n (1-x^n)(1-y^n)/(1-x^n-y^n) as bivariate series
    def bmul(A, B):
        r = {}
        for (a1, b1), v1 in A.items():
            for (a2, b2), v2 in B.items():
                if a1 + a2 <= D and b1 + b2 <= D:
                    r[(a1 + a2, b1 + b2)] = r.get((a1 + a2, b1 + b2), 0) + v1 * v2
        return r

    def bgeom(A):
        r, p = {(0, 0): Q(1)}, {(0, 0): Q(1)}
        for _ in range(2 * D):
            p = bmul(p, A)
            for kk, v in p.items():
                r[kk] = r.get(kk, 0) + v
        return r
    for nn in range(1, D + 1):
        et = bmul(et, {(0, 0): Q(1), (nn, 0): Q(-1)})
        et = bmul(et, {(0, 0): Q(1), (0, nn): Q(-1)})
        et = bmul(et, bgeom({(nn, 0): Q(1), (0, nn): Q(1)}))
    same({k: v for k, v in tS.items() if v}, {k: v for k, v in et.items() if v}, 'Ex3.16b-ii type series Smix')

    # --- Exercise 3.24 and Example 3.29: C(X+Y) = C(X) + C(Y L(X)) ; Calt = C(XY) ---------------
    Cdir = Sp2('C(X+Y) direct', lambda U, V: list(cyclic_orders(U + V)),
               lambda s, g, h: frozenset(({**g, **h}[a], {**g, **h}[b]) for a, b in s))
    rhs = add(lift_x(C), comp1(C, mul(Ys, lift_x(L))))

    def chains(s, U, V):
        """a cycle with at least one Y-element is cut before each Y-element into chains y x1 ... xm"""
        d = dict(s)
        if not V:
            return (0, s)
        blk, nxt, cells = {}, {}, []
        for b in V:
            ch, a = [], d[b]
            while a[0] == 'x':
                ch.append(a)
                a = d[a]
            blk[b] = frozenset([b] + ch)
            nxt[b] = a
            cells.append((blk[b], 0, (frozenset(), frozenset([b]), 'X', tuple(ch))))
        return (1, (frozenset(cells), frozenset((blk[b], blk[nxt[b]]) for b in V)))
    for n in range(4):
        for k in range(4):
            check_functorial(rhs, n, k) if n + k <= 5 else None
            check_iso(Cdir, rhs, chains, n, k, 'Ex3.24 C(X+Y) = C(X) + C(Y L(X))')
    ZCxy = ps_of(cycle_index(Cdir, D), D)
    same(ZCxy.d, ZC(D, x(1) + y(1)).d, 'Ex3.24 Z_C(X+Y) = Z_C(x+y)')
    rhsZ = ZC(D, x(1)) + ZC(D, y(1) * ZL(D, x(1)))
    same(ZCxy.d, rhsZ.d, 'Ex3.24 cycle index identity')
    same(ZCxy.gen_series(), rhsZ.gen_series(), 'Ex3.24 generating series identity')
    same(ZCxy.type_series(), rhsZ.type_series(), 'Ex3.24 type series identity')
    Calt = comp1(C, mul(Xs, Ys))
    Caltdir = Sp2('Calt direct', lambda U, V: [s for s in cyclic_orders(U + V) if all(a[0] != b[0] for a, b in s)], Cdir.tr)

    def pairs(s, U, V):
        d = dict(s)
        cells = {}
        for a in U:
            b = d[a]
            cells[a] = (frozenset([a, b]), 0, (frozenset([a]), frozenset(), 'X', 'X'))
        cyc = frozenset((cells[a][0], cells[d[d[a]]][0]) for a in U)
        return (frozenset(cells.values()), cyc)
    for n in range(4):
        for k in range(4):
            check_iso(Caltdir, Calt, pairs, n, k, 'Ex3.29 Calt = C(X.Y) (x followed by its successor)')
    ZCalt = ps_of(cycle_index(Caltdir, D), D)
    same(ZCalt.d, ZC(D, x(1) * y(1)).d, 'Ex3.29 Z_Calt = sum phi(k)/k log 1/(1-x_k y_k)')

    # --- Exercise 3.23 (and Example 3.29): not of the form F(X+Y+...) ---------------------------
    # three-sort Gchro: encode the third sort inside the two-sort engine by counting directly
    def gchro(n1, n2, n3):
        V = [(1, i) for i in range(n1)] + [(2, i) for i in range(n2)] + [(3, i) for i in range(n3)]
        allowed = [e for e in combinations(V, 2) if e[0][0] != e[1][0]]
        return 2 ** len(allowed)
    ok(gchro(2, 0, 0) == 1 and gchro(1, 1, 0) == 2, 'Ex3.23 |Gchro[2,0,0]| = 1 != 2 = |Gchro[1,1,0]|')
    for tot in range(5):
        vals = {gchro(a, b, tot - a - b) for a in range(tot + 1) for b in range(tot + 1 - a)}
        ok(tot < 2 or len(vals) > 1, f'Ex3.23 counts not a function of total size:{tot}')
    ok(all(len(Caltdir.gen(*box(n, 0))) == 0 for n in range(5)) and len(Caltdir.gen(*box(1, 1))) == 1,
       'Ex3.29 Calt(X,0) = 0 but Calt != 0')

    # --- Exercise 3.17: graphs with labelled edges --------------------------------------------
    P2 = Sp2('P2(X)', lambda U, V: [frozenset(c) for c in combinations(U, 2)] if not V else [],
             lambda s, g, h: frozenset(g[a] for a in s))
    epsY = Sp2('eps(Y)', lambda U, V: list(V), lambda s, g, h: h[s])
    P2all = Sp2('P2[U]', lambda U, V: [frozenset(c) for c in combinations(U, 2)], lambda s, g, h: frozenset(g[a] for a in s))
    Gam = Sp2('Gamma', lambda U, V: [frozenset(zip(V, im)) for im in permutations([frozenset(c) for c in combinations(U, 2)], len(V))],
              lambda s, g, h: frozenset((h[e], frozenset(g[a] for a in p)) for e, p in s))
    Gmult = Sp2('Gmult', lambda U, V: [frozenset(zip(V, im)) for im in product([frozenset(c) for c in combinations(U, 2)], repeat=len(V))],
                Gam.tr)
    InjBox = fcomp(Inj, epsY, P2all)
    PhiBox = fcomp(Phi, epsY, P2all)

    def untag(f, U, V):
        return frozenset(((('g', e)), ('h', p)) for e, p in f)
    for n in range(5):
        for k in range(4):
            if n * (n - 1) // 2 >= 0:
                check_functorial(Gam, n, k) if n <= 4 and k <= 3 else None
                check_iso(Gam, InjBox, untag, n, k, 'Ex3.17b-i Gamma = Inj box (eps(Y), P2(X))')
                check_iso(Gmult, PhiBox, untag, n, k, 'Ex3.17b-ii Gmult = Phi box (eps(Y), P2(X))')
    D5 = 4
    ZG = ps_of(cycle_index(Gam, D5, 4, 4), D5)
    gG = ZG.gen_series()
    for n in range(5):
        m = n * (n - 1) // 2
        for k in range(5):
            # i) Gamma(x,y) coefficient of x^n y^k : C(m,k)/n!  ; t_{Y;y}Gamma(x) gives the same
            ok(gG.get((n, k), 0) == Q(comb(m, k), factorial(n)), f'Ex3.17a-i Gamma(x,y)[{n},{k}]')
    ZGm = ps_of(cycle_index(Gmult, D5, 4, 3), D5)
    gGm = ZGm.gen_series()
    for n in range(5):
        m = n * (n - 1) // 2
        for k in range(4):
            ok(gGm.get((n, k), 0) == Q(m ** k, factorial(n) * factorial(k)), f'Ex3.17a-ii Gmult(x,y)[{n},{k}]')

    # --- types according to Y: formula (3.15) and Exercises 3.17a-i,iii, 3.25, 3.26 ---------------
    def types_Y(F, n, kmax):
        """t_{Y;y}F on U = [n]: the orbits of S(V) on F[U,V], k <= kmax, as {k: list of orbit sets}"""
        U = box(n, 0)[0]
        out = {}
        for k in range(kmax + 1):
            V = box(0, k)[1]
            structs = F.gen(U, V)
            seen, orbs = set(), []
            for s in structs:
                if s in seen:
                    continue
                orb = {F.tr(s, idmap(U), h) for h in perms_of(V)}
                seen |= orb
                orbs.append(frozenset(orb))
            out[k] = orbs
        return out

    def tY_cycle_index(F, nmax, kmax):
        """Z of t_{Y;y}F computed directly: sigma fixes a Y-type iff it maps the orbit to itself"""
        Z = {}
        for n in range(nmax + 1):
            U = box(n, 0)[0]
            T = types_Y(F, n, kmax)
            for lam in partitions_int(n):
                g = perm_of_type(U, lam)
                for k, orbs in T.items():
                    V = box(0, k)[1]
                    fx = sum(1 for O in orbs if F.tr(next(iter(O)), g, idmap(V)) in O)
                    if fx:
                        Z[(ctype(lam, D), k)] = Z.get((ctype(lam, D), k), 0) + Q(fx, zee(lam))
        return Z
    for F, nm, km in [(Phi, 4, 3), (Sur, 4, 4), (Gam, 4, 4), (Gmult, 4, 3), (Sdir, 3, 3)]:
        direct = tY_cycle_index(F, nm, km)
        via = ps_of(cycle_index(F, D, nm, km), D).y_to_powers()
        same(direct, via, f'(3.15a) Z_tY F = Z_F(x; y, y^2, ...) for {F.name}')
    # 3.17 a-i, a-iii as types
    for n in range(5):
        m = n * (n - 1) // 2
        T = types_Y(Gam, n, 4)
        ok(all(len(T[k]) == comb(m, k) for k in T), f'Ex3.17a-i t_Y Gamma = simple graphs with y^edges:{n}')
        T = types_Y(Gmult, n, 3)
        ok(all(len(T[k]) == (comb(m + k - 1, k) if m else int(k == 0)) for k in T), f'Ex3.17a-iii t_Y Gmult coefficient (1/(1-y))^m:{n}')
    # 3.17 c: Gamma_R = Phi_R box (eps(Y), P2(X)), series sum R(y)^{C(n,2)} x^n/n!, R in {1+X, E, C, L}
    for R, Rgen in [(C, lambda kk: factorial(kk - 1) if kk else 0), (L, lambda kk: factorial(kk)), (E, lambda kk: 1)]:
        GR = fcomp(PhiR(R), epsY, P2all)
        for n in range(4):
            m = n * (n - 1) // 2
            for k in range(4):
                # coefficient of y^k/k! in R(y)^m : number of (functions V->m pairs with R on fibres)
                U, V = box(n, k)
                cnt = len(GR.gen(U, V))
                # independent count: sum over compositions of k into m labelled fibres
                tot = 0
                for f in product(range(m), repeat=k) if m else ([()] if k == 0 else []):
                    sz = Counter(f)
                    t = 1
                    for i in range(m):
                        t *= Rgen(sz.get(i, 0))
                    tot += t
                ok(cnt == tot, f'Ex3.17c Gamma_{R.name}[{n},{k}] = [y^k/k!] {R.name}(y)^C(n,2)')
                if n <= 3 and k <= 2:
                    check_functorial(GR, n, k)

    # 3.25: t_Y Sur = Par weighted y^blocks ; S(n,k) = |Sur[n,k]|/k! ; Phi = Sur . E(Y) ; Touchard, Dobinski
    for n in range(5):
        T = types_Y(Sur, n, 4)
        U = box(n, 0)[0]
        for k, orbs in T.items():
            parts = {frozenset(frozenset(a for a, b in next(iter(O)) if b == v) for v in box(0, k)[1]) for O in orbs}
            byblocks = sum(1 for p in set_partitions(U) if len(p) == k)
            ok(len(orbs) == byblocks and len(parts) == len(orbs), f'Ex3.25a t_Y Sur = Par_v (y^blocks):{n},{k}')
            ok(Q(len(Sur.gen(U, box(0, k)[1])), factorial(k)) == byblocks, f'Ex3.25b S(n,k) = |Sur[n,k]|/k!:{n},{k}')

    def image_split(f, U, V):
        im = frozenset(b for _, b in f)
        return (frozenset(U), im, f, 'E')
    for n in range(4):
        for k in range(4):
            check_iso(Phi, mul(Sur, lift_y(E)), image_split, n, k, 'Ex3.25c Phi = Sur . E(Y)')
    for n in range(7):
        for k in range(7):
            st = sum(1 for p in set_partitions(range(n)) if len(p) == k) if n else (1 if k == 0 else 0)
            # Touchard coefficient of x^n y^k / (n! k!): k^n = sum_j C(k,j) S(n,j) j!  (e^y factor)
            rhs_ = sum(comb(k, j) * factorial(j) * (sum(1 for p in set_partitions(range(n)) if len(p) == j) if n else (1 if j == 0 else 0)) for j in range(k + 1))
            ok(k ** n == rhs_, f'Ex3.25c Touchard coefficient:{n},{k}')
    from math import e as _e
    for n in range(8):
        Bn = sum(1 for _ in set_partitions(range(n)))
        approx = sum(Q(kk ** n, factorial(kk)) for kk in range(60))
        ok(abs(float(approx) / _e - Bn) < 1e-9, f'Ex3.25d Dobinski B_{n}')

    # 3.26: t_Y S(X+Y): series derived here (record §6), checked directly
    ZtS = tY_cycle_index(Sdir, 3, 3)
    Zpred = PS.const(D, 1)
    for nn in range(1, D + 1):
        Zpred = Zpred * (x(nn) + y(nn)).geom()
    same(ZtS, {k: v for k, v in Zpred.trunc(3, 3).y_to_powers().items()}, 'Ex3.26b Z_tY S(X+Y) = prod_k 1/(1-x_k-y^k)')

    # --- Exercise 3.21: Leibniz, sum rule, symmetry of mixed partials; chain rule as series -------
    pairs_ = [(Phi, Sur), (Inj, mul(Xs, Ys)), (Calt, Bij)]
    for F, G in pairs_:
        for n in range(3):
            for k in range(3):
                # sum rule: dX(F+G) and dX F + dX G have literally the same structures and transports
                A, B = dX(add(F, G)), add(dX(F), dX(G))
                check_iso(A, B, lambda s, U, V: s, n, k, f'Ex3.21a-i sum rule {F.name},{G.name}')
                # Leibniz: (U1+*, V1, s, t) goes left or right according to where * lies
                def leib(st, U, V):
                    U1, V1, s, t = st
                    if STAR_X in U1:
                        return (0, (U1 - {STAR_X}, V1, s, t))
                    return (1, (U1, V1, s, t))
                check_iso(dX(mul(F, G)), add(mul(dX(F), G), mul(F, dX(G))), leib, n, k, f'Ex3.21a-ii Leibniz {F.name}.{G.name}')
                check_iso(dY(dX(F)), dX(dY(F)), lambda s, U, V: s, n, k, f'Ex3.21a-iii mixed partials {F.name}')
    # chain rule, series level: d/dX F(G,H) against F_X(G,H) dG/dX + F_Y(G,H) dH/dX, with G(0,0) = H(0,0) = 0
    Fch, Gch, Hch = Phi, add(Xs, mul(Xs, Ys)), add(Ys, mul(Xs, Xs))
    left = dX(comp2(Fch, Gch, Hch))
    right = add(mul(comp2(dX(Fch), Gch, Hch), dX(Gch)), mul(comp2(dY(Fch), Gch, Hch), dX(Hch)))
    Zl = cycle_index(left, D, 3, 3)
    Zr = cycle_index(right, D, 3, 3)
    same(Zl, Zr, 'Ex3.21b chain rule, cycle index (F=Phi, G=X+XY, H=Y+X^2)')

    # --- Exercise 3.22: Euler operator = total pointing; X2 d/dX1 = recolouring one Y as X ---------
    for F in [Phi, Sur, Calt]:
        for n in range(4):
            for k in range(4):
                U, V = box(n, k)
                euler = add(mul(Xs, dX(F)), mul(Ys, dY(F)))
                ok(len(euler.gen(U, V)) == (n + k) * len(F.gen(U, V)), f'Ex3.22a sum X_i dF/dX_i = pointed F:{F.name}[{n},{k}]')
                rec = mul(Ys, dX(F))
                # direct: structures of F on (U+{v}, V-{v}) for a chosen v in V
                direct = sum(len(F.gen(U + (v,), tuple(b for b in V if b != v))) for v in V)
                ok(len(rec.gen(U, V)) == direct, f'Ex3.22b Y dF/dX = F with one Y recoloured as X:{F.name}[{n},{k}]')

    # --- Exercise 3.27 (and 3.18's B): polynomiality of rooted trees with leaves of sort T ----------
    def trees_count(n, t, lo=1, hi=10 ** 9):
        """rooted trees on n internal (sort X) + t leaf (sort T) labelled vertices; leaves = vertices without
        children; internal out-degrees in [lo, hi]"""
        N = n + t
        if N == 0:
            return 0
        cnt = 0
        verts = list(range(N))   # 0..n-1 internal, n..N-1 leaves
        for root in verts:
            others = [v for v in verts if v != root]
            for par in product(verts, repeat=len(others)):
                P = dict(zip(others, par))
                if any(P[v] == v for v in others):
                    continue
                okk = True
                for v in others:          # acyclic: reaches root
                    seen, w = set(), v
                    while w != root:
                        if w in seen:
                            okk = False
                            break
                        seen.add(w)
                        w = P[w]
                    if not okk:
                        break
                if not okk:
                    continue
                ch = Counter(P.values())
                if all((ch.get(v, 0) == 0) == (v >= n) for v in verts) and all(lo <= ch.get(v, 0) <= hi for v in range(n)):
                    cnt += 1
        return cnt
    tab = {(n, t): trees_count(n, t) for n in range(4) for t in range(4) if n + t <= 5}
    ok(all(tab[(n, 1)] > 0 for n in range(4)), 'Ex3.27a B not polynomial in X: a path with one leaf for every n')
    ok(all(tab[(1, t)] > 0 for t in range(1, 4)), 'Ex3.27a B not polynomial in T: a root with t leaves for every t')
    ok(tab[(1, 1)] == 1 and tab[(0, 1)] == 1 and tab[(2, 1)] == 2 and tab[(1, 2)] == 1, 'Ex3.27 small values of B')
    for kdeg in (1, 2, 3):
        F = {(n, t): trees_count(n, t, 1, kdeg) for n in range(4) for t in range(5) if n + t <= 5}
        ok(all(F[(n, 1)] > 0 for n in range(4)), f'Ex3.27b degree<=k trees not polynomial in X (paths):{kdeg}')
        ok(all(F[(n, t)] == 0 for (n, t) in F if t > max(1, n * (kdeg - 1) + 1) or (n == 0 and t > 1)),
           f'Ex3.27b degree<=k: leaves <= n(k-1)+1:{kdeg}')
        Gk = {(n, t): trees_count(n, t, 2, max(2, kdeg)) for n in range(4) for t in range(5) if n + t <= 5}
        ok(all(Gk[(n, t)] == 0 for (n, t) in Gk if (n > 0 and n > t - 1) or t > n * (max(2, kdeg) - 1) + 1),
           f'Ex3.27c degree in [2,k]: n <= t-1 and t <= n(k-1)+1:{kdeg}')

    # --- Exercise 3.13: weighted subsets ------------------------------------------------------
    # P_w = E . E(X_y): direct subsets with weight y^|A| vs pairs (complement, A); series coefficients
    for n in range(7):
        U = tuple(range(n))
        subs = list(subsets(U))
        wgen = Counter(len(A) for A in subs)              # coefficient of y^j in |P_w[n]|_w
        ok(all(wgen[j] == comb(n, j) for j in range(n + 1)), f'Ex3.13b |P_w[n]| = (1+y)^n:{n}')
        # types by union-find under transpositions: one per size j, weight y^j, so 1+y+...+y^n
        oc = orbit_count(subs, lambda A, g, h: frozenset(g[a] for a in A), [(t, None) for t in gens_of(U)])
        ok(oc == n + 1, f'Ex3.13c types (1-y^(n+1))/(1-y):{n}')
        for lam in partitions_int(n):
            g = perm_of_type(U, lam)
            fixed = Counter(len(A) for A in subs if frozenset(g[a] for a in A) == A)
            # (1+y)^s1 (1+y^2)^s2 ... : coefficient extraction
            poly = Counter({0: 1})
            for p in lam:
                new = Counter()
                for e, c in poly.items():
                    new[e] += c
                    new[e + p] += c
                poly = new
            ok(fixed == poly, f'Ex3.13e |Fix P_w[sigma]| = prod (1+y^k)^sigma_k:{n},{lam}')

    # --- Exercise 3.19: B^k equivalent to Phi(B,[k]) (finite check of the unit/counit on small objects) ---
    for sizes in [(0, 0), (1, 2), (2, 1), (2, 2), (3, 1)]:
        Us = [tuple((i, j) for j in range(m)) for i, m in enumerate(sizes)]
        R = (tuple(a for Ui in Us for a in Ui), {a: i for i, Ui in enumerate(Us) for a in Ui})
        Sback = [tuple(a for a in R[0] if R[1][a] == i) for i in range(len(sizes))]
        ok(Sback == Us, f'Ex3.19a S o R = Id on objects:{sizes}')
        # a sort-preserving bijection of R(U) is exactly a tuple of bijections of the U_i
        nsp = sum(1 for p in permutations(R[0]) if all(R[1][a] == R[1][b] for a, b in zip(R[0], p)))
        tot = 1
        for m in sizes:
            tot *= factorial(m)
        ok(nsp == tot, f'Ex3.19a Hom bijection Aut_{{Phi(B,[k])}}(R U) = prod S(U_i):{sizes}')

    # --- formulas (3.13), (3.14) for all computed cycle indices (Exercise 3.20 c) ------------------
    for name, F in [('Phi', Phi), ('Sur', Sur), ('Smix', Smix), ('Calt', Caltdir), ('C(X+Y)', Cdir)]:
        Zf = ps_of(cycle_index(F, D, 3, 3), D)
        g = Zf.gen_series()
        for n in range(4):
            for k in range(4):
                U, V = box(n, k)
                ok(g.get((n, k), 0) == Q(len(F.gen(U, V)), factorial(n) * factorial(k)), f'(3.13) F(x,y) = Z_F(x,0..;y,0..):{name}[{n},{k}]')
                gens = [(t, idmap(V)) for t in gens_of(U)] + [(idmap(U), t) for t in gens_of(V)]
                ok(Zf.type_series().get((n, k), 0) == orbit_count(F.gen(U, V), F.tr, gens), f'(3.14) types = Z_F(x,x^2..;y,y^2..):{name}[{n},{k}]')

    # --- Exercise 3.15: alternating octopuses ---------------------------------------------------
    Oct = comp1(C, add(Xs, Ys) if False else Sp2('L+(X+Y)', lambda U, V: [p for p in permutations(U + V)] if U or V else [],
                                              lambda s, g, h: tuple({**g, **h}[a] for a in s)))

    def alt_oct(st):
        cells, cyc = st
        for B, _, lst in cells:
            if any(a[0] == b[0] for a, b in zip(lst, lst[1:])):
                return False
        head = {B: lst[0] for B, _, lst in cells}
        return all(head[a][0] != head[b][0] for a, b in cyc)
    Octalt = Sp2('Octalt', lambda U, V: [s for s in Oct.gen(U, V) if alt_oct(s)], Oct.tr)
    for n in range(4):
        for k in range(4):
            if n + k <= 6:
                check_functorial(Octalt, n, k) if n + k <= 4 else None
    ZO = ps_of(cycle_index(Octalt, D, 3, 3), D)
    num = (one - x(1) * y(1))
    target_g = (((num * num) * (x(1) * y(1) * (3 + x(1) + y(1))).geom()) - 1).log1p()
    same(ZO.gen_series(), {kk: v for kk, v in target_g.trunc(3, 3).gen_series().items()},
         'Ex3.15b-i Octalt(x,y) = log (1-xy)^2/(1-xy(3+x+y))')
    tz = PS(D)
    for nn in range(1, D + 1):
        xn, yn = x(nn), y(nn)
        nm = one - xn * yn
        tz = tz + (((nm * nm) * (xn * yn * (3 + xn + yn)).geom()) - 1).log1p() * Q(phi_euler(nn), nn)
    same(ZO.d, tz.trunc(3, 3).d, 'Ex3.15b-iii Z_Octalt = sum phi(n)/n log (1-x_n y_n)^2/(1-x_n y_n(3+x_n+y_n))')
    same(ZO.type_series(), tz.trunc(3, 3).type_series(), 'Ex3.15b-ii type series of Octalt')
    # a) Octalt = Calt(X.L(YX).(1+Y), Y.L(XY).(1+X)) : compare cycle indices (series level)
    A_ = mul(mul(Xs, comp1(L, mul(Ys, Xs))), add(One2, Ys))
    B_ = mul(mul(Ys, comp1(L, mul(Xs, Ys))), add(One2, Xs))
    CaltF = comp1(C, mul(Xs, Ys))
    rhsO = comp2(CaltF, A_, B_)
    same(cycle_index(rhsO, D, 3, 3), cycle_index(Octalt, D, 3, 3), 'Ex3.15a Octalt = Calt(A,B), cycle index n,k<=3')
    for n in range(5):
        for k in range(5):
            if n + k <= 7:
                U, V = box(n, k)
                ok(len(rhsO.gen(U, V)) == len(Octalt.gen(U, V)), f'Ex3.15a |Octalt[n,k]| = |Calt(A,B)[n,k]|:[{n},{k}]')

    # --- negative controls: the harness must reject a bijection that is not natural and a wrong series ---
    before = len(FAIL)

    def twisted(f, U, V):
        """inverse of f followed by swapping the first two Y-labels: bijective, not natural"""
        sw = {b: b for b in V}
        if len(V) >= 2:
            sw[V[0]], sw[V[1]] = V[1], V[0]
        return frozenset((sw[b], a) for a, b in f)
    check_iso(Bij, swap(Bij), twisted, 3, 3, 'CONTROL non-natural bijection')
    same(ps_of(cycle_index(Sur, D), D).d, expect['Phi'].d, 'CONTROL Z_Sur against Z_Phi')
    caught = len(FAIL) - before
    del FAIL[before:]
    ok(caught >= 2, f'negative controls rejected:{caught}')

    total = sum(CHECKS.values())
    print(f'{total} checks, {len(FAIL)} failures')
    for kname, v in sorted(CHECKS.items()):
        print(f'  {v:7d}  {kname}')
    return 1 if FAIL else 0


if __name__ == '__main__':
    sys.exit(main())
