"""Second-reading witness for library/laws/sort-types.md and sort-types-substitution.md.

Written without opening either first witness. Pure Python, exact rationals.
Species are explicit structure sets with transport by relabelling. Two sorts
X (labels 'X0', 'X1', ...) and Y (labels 'Y0', ...); passage to types is
according to Y (i = Y). Run: python3 witness.py
"""
from fractions import Fraction
from itertools import permutations, product, combinations
from math import factorial, comb
import sys

# ---------------------------------------------------------------- polynomials
VARS = ['x1', 'x2', 'x3', 'x4', 'x5', 'y', 't', 'u', 's', 'y1', 'y2', 'y3', 'y4']
IX = {v: i for i, v in enumerate(VARS)}
NV = len(VARS)


class P:
    __slots__ = ('d',)

    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0}

    @staticmethod
    def c(a):
        return P({(0,) * NV: Fraction(a)})

    @staticmethod
    def v(name, e=1):
        k = [0] * NV
        k[IX[name]] = e
        return P({tuple(k): Fraction(1)})

    def __add__(self, o):
        o = o if isinstance(o, P) else P.c(o)
        d = dict(self.d)
        for k, v in o.d.items():
            d[k] = d.get(k, 0) + v
        return P(d)
    __radd__ = __add__

    def __neg__(self):
        return P({k: -v for k, v in self.d.items()})

    def __sub__(self, o):
        return self + (-(o if isinstance(o, P) else P.c(o)))

    def __mul__(self, o):
        o = o if isinstance(o, P) else P.c(o)
        d = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                d[k] = d.get(k, 0) + v1 * v2
        return P(d)
    __rmul__ = __mul__

    def __pow__(self, n):
        r = P.c(1)
        for _ in range(n):
            r = r * self
        return r

    def __eq__(self, o):
        o = o if isinstance(o, P) else P.c(o)
        return self.d == o.d

    def __hash__(self):
        return hash(frozenset(self.d.items()))

    def trunc(self, xmax=99, ymax=99):
        def xd(k):
            return sum((j + 1) * k[j] for j in range(5))
        return P({k: v for k, v in self.d.items() if xd(k) <= xmax and k[IX['y']] <= ymax})

    def subs(self, m):
        """substitute variables by polynomials (others unchanged)."""
        out = P()
        for k, v in self.d.items():
            term = P.c(v)
            rest = list(k)
            for name, poly in m.items():
                e = k[IX[name]]
                if e:
                    term = term * poly ** e
                    rest[IX[name]] = 0
            out = out + term * P({tuple(rest): Fraction(1)})
        return out

    def ydeg_min(self):
        return min((k[IX['y']] for k in self.d), default=99)

    def __repr__(self):
        if not self.d:
            return '0'
        parts = []
        for k, v in sorted(self.d.items()):
            mono = '*'.join(f'{VARS[i]}^{e}' if e > 1 else VARS[i] for i, e in enumerate(k) if e)
            parts.append(f'{v}' + ('*' + mono if mono else ''))
        return ' + '.join(parts)


ONE = P.c(1)
y, t, u, s = P.v('y'), P.v('t'), P.v('u'), P.v('s')

# ---------------------------------------------------------------- bookkeeping
CHECKS = 0
FAIL = []


NEG = {}


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if msg.startswith('NEG'):
        key = msg.split()[0]
        NEG[key] = NEG.get(key, 0) + 1
    if not cond:
        FAIL.append(msg)


def relabel(o, m):
    if isinstance(o, str):
        return m.get(o, o)
    if isinstance(o, tuple):
        return tuple(relabel(a, m) for a in o)
    if isinstance(o, frozenset):
        return frozenset(relabel(a, m) for a in o)
    return o


def perms_of(lst):
    for p in permutations(lst):
        yield dict(zip(lst, p))


def ctype(perm, lst):
    seen, c = set(), {}
    for a in lst:
        if a in seen:
            continue
        n, b = 0, a
        while b not in seen:
            seen.add(b)
            b = perm[b]
            n += 1
        c[n] = c.get(n, 0) + 1
    return c


def pmono(c, prefix='x'):
    r = ONE
    for l, e in c.items():
        if prefix == 'x' and l > 5:
            return P()
        r = r * P.v(f'{prefix}{l}', e)
    return r


def Xs(n):
    return [f'X{i}' for i in range(n)]


def Ys(k):
    return [f'Y{i}' for i in range(k)]


def isY(a):
    return a.startswith('Y')

# ---------------------------------------------------------------- unisort species on arbitrary points


def sp_E(P_):
    return [(frozenset(P_), ONE)]


def sp_E2(P_):
    return [(frozenset(P_), ONE)] if len(P_) == 2 else []


def sp_L(P_):
    return [(tuple(p), ONE) for p in permutations(P_)]


def sp_C(P_):
    P_ = list(P_)
    if not P_:
        return []
    out = []
    for p in permutations(P_[1:]):
        cyc = [P_[0]] + list(p)
        out.append((frozenset((cyc[i], cyc[(i + 1) % len(cyc)]) for i in range(len(cyc))), ONE))
    return out


def sp_Su(P_):
    P_ = list(P_)
    out = []
    for p in permutations(P_):
        m = dict(zip(P_, p))
        out.append((frozenset(m.items()), u ** sum(ctype(m, P_).values())))
    return out


UNISORT = {'E': sp_E, 'E2': sp_E2, 'L': sp_L, 'C': sp_C, 'S_u': sp_Su}


def Z_unisort(F, N):
    """brute-force cycle index of a unisort species, degree <= N, in x1..x5."""
    Z = P()
    for n in range(N + 1):
        lab = [f'P{i}' for i in range(n)]
        st = F(lab)
        for m in perms_of(lab):
            fw = P()
            for f, w in st:
                if relabel(f, m) == f:
                    fw = fw + w
            Z = Z + fw * pmono(ctype(m, lab)) * Fraction(1, factorial(n))
    return Z


def eval_Z(Z, T):
    """Z_F(T_1, T_2, ...) with x_l := T[l]."""
    return Z.subs({f'x{l}': T[l] for l in range(1, 6)})

# ---------------------------------------------------------------- two-sort species: enumerators (U, V) -> [(s, w)]


def set_partitions(lst):
    if not lst:
        yield []
        return
    first, rest = lst[0], lst[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


def composite(F, G):
    """F(G) for unisort F and two-sort G given on a block (labels of both sorts)."""
    def enum(U, V):
        W = list(U) + list(V)
        out = []
        for pi in set_partitions(W):
            blocks = [frozenset(B) for B in pi]
            gch = [G(B) for B in blocks]
            if any(not g for g in gch):
                continue
            for gs in product(*gch):
                inner = frozenset((B, g[0]) for B, g in zip(blocks, gs))
                wi = ONE
                for g in gs:
                    wi = wi * g[1]
                for f, wf in F(blocks):
                    out.append(((inner, f), wi * wf))
        return out
    return enum

# inner species on a block (a frozenset of labels)


def g_X_plus_Y(B):
    return [((0, next(iter(B))), ONE)] if len(B) == 1 else []


def g_X_plus_2Y(B):  # X + Y_2 : Y-singleton of weight 2
    if len(B) != 1:
        return []
    a = next(iter(B))
    return [((0, a), 2 * ONE if isY(a) else ONE)]


def g_X_plus_Y_plus_Y(B):
    if len(B) != 1:
        return []
    a = next(iter(B))
    return [((1, a), ONE), ((2, a), ONE)] if isY(a) else [((0, a), ONE)]


def g_XY_plus_Y2(B):  # X·Y + E2(Y), weighted t per X-point (pure blocks: E2(Y))
    if len(B) != 2:
        return []
    nx = sum(1 for a in B if not isY(a))
    if nx == 1:
        return [((3, B), t)]
    if nx == 0:
        return [((4, B), ONE)]
    return []


def g_Lplus_s(B):  # nonempty linear orders of X+Y, weight s^{#Y-points}, at most 2 points
    if len(B) > 2:
        return []
    k = sum(1 for a in B if isY(a))
    return [((5, p), s ** k) for p in permutations(sorted(B))]


def g_X_EY(B):  # X·E(Y): exactly one X-point, any Y-points (no pure blocks: sort-types Thm 4.3 hypothesis)
    nx = sum(1 for a in B if not isY(a))
    return [((6, B), ONE)] if nx == 1 else []


INNER = {'X+Y': g_X_plus_Y, 'X+Y2': g_X_plus_2Y, 'X+Y+Y': g_X_plus_Y_plus_Y,
         'tXY+E2(Y)': g_XY_plus_Y2, 'L+_s(<=2)': g_Lplus_s}


def as_species_on_box(G):
    """a two-sort species from a block-species G: G[U,V] = G(U+V)."""
    def enum(U, V):
        return G(frozenset(list(U) + list(V)))
    return enum


# two-sort species for sort-types


def sp_inj_s(U, V):
    """injections V -> X, weight s^{#X-points outside the image}."""
    out = []
    for img in permutations(U, len(V)):
        out.append((frozenset(zip(V, img)), s ** (len(U) - len(V))))
    return out


def sp_multigraph(U, V):
    """Gamma_mult: each Y-point is an edge, an unordered pair of distinct X-points (multiple edges allowed)."""
    pairs = [frozenset(p) for p in combinations(U, 2)]
    out = []
    for ch in product(pairs, repeat=len(V)):
        out.append((frozenset(zip(V, ch)), ONE))
    return out


def sp_lin_t(U, V):
    """linear orders on U+V, weight t^{#adjacent pairs of different sorts}."""
    out = []
    for p in permutations(list(U) + list(V)):
        mix = sum(1 for a, b in zip(p, p[1:]) if isY(a) != isY(b))
        out.append((p, t ** mix))
    return out


def sp_part_s(U, V):
    """set partitions of U+V, weight s^{#blocks meeting both sorts}."""
    out = []
    for pi in set_partitions(list(U) + list(V)):
        both = sum(1 for B in pi if any(isY(a) for a in B) and any(not isY(a) for a in B))
        out.append((frozenset(frozenset(B) for B in pi), s ** both))
    return out


def sp_perm(U, V):
    W = list(U) + list(V)
    return [(frozenset(zip(W, p)), ONE) for p in permutations(W)]


def sp_EY_u(U, V):
    return [('E', u ** len(V))] if not U else []


def sp_YY(U, V):
    return [(tuple(p), ONE) for p in permutations(V)] if (not U and len(V) == 2) else []


def sp_L2Y(U, V):
    return sp_YY(U, V)


def sp_E2Y(U, V):
    return [(frozenset(V), ONE)] if (not U and len(V) == 2) else []

# ---------------------------------------------------------------- passage to types according to Y


def types_Y(enum, U, V):
    """S(V)-orbits of enum(U, V): list of (orbit frozenset, rep, weight)."""
    st = enum(U, V)
    wt = {}
    for f, w in st:
        wt[f] = w
    seen, out = set(), []
    perms = list(perms_of(V))
    for f, w in st:
        if f in seen:
            continue
        orb = frozenset(relabel(f, m) for m in perms)
        seen |= orb
        out.append((orb, f, w))
    return out, wt


def Z_tau(enum, nmax, kmax, power=1, extra_k=None):
    """cycle index (in x1..) of tau_{Y;y} of a two-sort species, |U|<=nmax, |V|<=kmax,
    every type weight (w*y^k) raised to `power` and x_m -> x_{m*power}."""
    Z = P()
    for n in range(nmax + 1):
        U = Xs(n)
        for k in range(kmax + 1):
            V = Ys(k)
            tys, _ = types_Y(enum, U, V)
            for m in perms_of(U):
                fw = P()
                for orb, rep, w in tys:
                    if relabel(rep, m) in orb:
                        fw = fw + (w * y ** k) ** power
                c = ctype(m, U)
                Z = Z + fw * pmono({l * power: e for l, e in c.items()}) * Fraction(1, factorial(n))
    return Z


def Z_twosort(enum, nmax, kmax):
    """brute-force two-sort cycle index in x1.., y1.."""
    Z = P()
    for n in range(nmax + 1):
        U = Xs(n)
        for k in range(kmax + 1):
            V = Ys(k)
            st = enum(U, V)
            for m in perms_of(U):
                for th in perms_of(V):
                    mm = {**m, **th}
                    fw = P()
                    for f, w in st:
                        if relabel(f, mm) == f:
                            fw = fw + w
                    Z = Z + fw * pmono(ctype(m, U)) * pmono(ctype(th, V), 'y') * Fraction(1, factorial(n) * factorial(k))
    return Z


# ================================================================ A. sort-types.md
SECTION = {}


def section(name):
    SECTION[name] = CHECKS


TWO = {'inj_s': sp_inj_s, 'Gamma_mult': sp_multigraph, 'lin_t': sp_lin_t, 'part_s': sp_part_s, 'S(X+Y)': sp_perm}

# A1. Lemma 2.1 (weighted fixed-type identity), for every rho, n, k
section('A1 Lemma 2.1')
for name, F in TWO.items():
    for n in range(3):
        U = Xs(n)
        for k in range(4 if name != 'S(X+Y)' else 3):
            V = Ys(k)
            tys, _ = types_Y(F, U, V)
            st = F(U, V)
            for m in perms_of(U):
                lhs = P()
                for orb, rep, w in tys:
                    if relabel(rep, m) in orb:
                        lhs = lhs + w
                rhs = P()
                for th in perms_of(V):
                    mm = {**m, **th}
                    for f, w in st:
                        if relabel(f, mm) == f:
                            rhs = rhs + w
                rhs = rhs * Fraction(1, factorial(k))
                check(lhs == rhs, f'Lemma 2.1 {name} n={n} k={k} rho={m}')

# A2. Theorem 2.2 / (3.15 a): Z_tau = Z_F(x; y_m := y^m)
section('A2 Thm 2.2')
for name, F in TWO.items():
    km = 3 if name != 'S(X+Y)' else 2
    lhs = Z_tau(F, 2, km)
    rhs = Z_twosort(F, 2, km).subs({f'y{m}': y ** m for m in range(1, 5)})
    check(lhs == rhs, f'Thm 2.2 {name}')
    # negative control (a): y_m := y for every m must fail on species with Y-symmetry
    bad = Z_twosort(F, 2, km).subs({f'y{m}': y for m in range(1, 5)})
    if name in ('Gamma_mult', 'part_s', 'S(X+Y)'):
        check(lhs != bad, f'NEG(a) y_m:=y accepted for {name}')

# A3. Source series: Ex. 3.17 a iii (types of multigraphs) and Ex. 3.26 b (types of permutations)
section('A3 source series')
for n in range(4):
    for k in range(4):
        tys, _ = types_Y(sp_multigraph, Xs(n), Ys(k))
        # coefficient of y^k x^n/n! in sum (1/(1-y))^{C(n,2)} x^n/n!
        e = comb(n, 2)
        want = comb(e + k - 1, k) if e > 0 else (1 if k == 0 else 0)
        check(len(tys) == want, f'Ex 3.17 a iii n={n} k={k}: {len(tys)} vs {want}')
# Ex. 3.26 b: Z_{t_Y S} = prod_k 1/(1 - x_k - y^k); labelled: 1/(1-x-y) prod_{k>=2} 1/(1-y^k); types: prod 1/(1-x^k-y^k)


def series_inv(p, xmax, ymax):
    """1/(1-p) truncated (p has no constant term)."""
    r, term = ONE, ONE
    for _ in range(xmax + ymax + 1):
        term = (term * p).trunc(xmax, ymax)
        r = r + term
    return r.trunc(xmax, ymax)


target = ONE
for kk in range(1, 5):
    target = (target * series_inv(P.v(f'x{kk}') + y ** kk, 2, 3)).trunc(2, 3)
check(Z_tau(sp_perm, 2, 3).trunc(2, 3) == target, 'Ex 3.26 b cycle index of t_{Y;y}S')
# labelled series: x1:=x, x_m:=0 ; we compare coefficients n! [x^n y^k] with number of types
for n in range(3):
    for k in range(4):
        tys, _ = types_Y(sp_perm, Xs(n), Ys(k))
        # coefficient of x^n y^k in 1/(1-x-y) * prod_{j>=2} 1/(1-y^j), times n!
        # = sum_{j<=k} C(n+j, n) * p_{>=2-parts... } computed directly:
        def parts_ge2(m):  # partitions of m into parts >= 2
            cnt = [1] + [0] * m
            for part in range(2, m + 1):
                for i in range(part, m + 1):
                    cnt[i] += cnt[i - part]
            return cnt[m]
        want = factorial(n) * sum(comb(n + j, n) * parts_ge2(k - j) for j in range(k + 1))
        check(len(tys) == want, f'Ex 3.26 b labelled n={n} k={k}: {len(tys)} vs {want}')

# A4. Prop 3.1: iterated passage on a three-sort species, as explicit maps
section('A4 Prop 3.1')


def sp_fun3(U, V, W):
    """functions W -> U + V (a third sort Z, labels 'Z..')."""
    return [frozenset(zip(W, img)) for img in product(list(U) + list(V), repeat=len(W))]


for n in range(3):
    for k in range(3):
        for z in range(3):
            U, V, W = Xs(n), Ys(k), [f'Z{i}' for i in range(z)]
            st = sp_fun3(U, V, W)
            pV, pW = list(perms_of(V)), list(perms_of(W))
            orbY = {f: frozenset(relabel(f, m) for m in pV) for f in st}
            # S(W) acts on Y-orbits
            orbYZ = {}
            for f in st:
                o = orbY[f]
                orbYZ[o] = frozenset(frozenset(relabel(g, m) for g in o) for m in pW)
            prod_orb = {f: frozenset(relabel(f, {**a, **b}) for a in pV for b in pW) for f in st}
            # map: orbit of orbits -> product orbit of any representative
            img = {}
            ok = True
            for f in st:
                key = orbYZ[orbY[f]]
                if key in img and img[key] != prod_orb[f]:
                    ok = False
                img[key] = prod_orb[f]
            check(ok, f'Prop 3.1 well defined {n,k,z}')
            check(len(set(img.values())) == len(img) == len(set(prod_orb.values())), f'Prop 3.1 bijective {n,k,z}')
            # other order
            orbZ = {f: frozenset(relabel(f, m) for m in pW) for f in st}
            orbZY = {orbZ[f]: frozenset(frozenset(relabel(g, m) for g in orbZ[f]) for m in pV) for f in st}
            check(len(set(orbZY.values())) == len(set(prod_orb.values())), f'Prop 3.1 other order {n,k,z}')

# A5. Prop 4.1, 4.2 at the level of fixed-type inventories (cycle indices)
section('A5 Prop 4.1-4.2')


def product2(F, G):
    def enum(U, V):
        out = []
        for maskU in product([0, 1], repeat=len(U)):
            for maskV in product([0, 1], repeat=len(V)):
                U1 = [a for a, b in zip(U, maskU) if not b]
                U2 = [a for a, b in zip(U, maskU) if b]
                V1 = [a for a, b in zip(V, maskV) if not b]
                V2 = [a for a, b in zip(V, maskV) if b]
                for f, wf in F(U1, V1):
                    for g, wg in G(U2, V2):
                        out.append(((frozenset(U1 + V1), f, frozenset(U2 + V2), g), wf * wg))
        return out
    return enum


def dX(F):
    def enum(U, V):
        return F(list(U) + ['X*'], V)
    return enum


def pointX(F):
    def enum(U, V):
        return [((f, a), w) for f, w in F(U, V) for a in U]
    return enum


for (n1, F1), (n2, F2) in [(('lin_t', sp_lin_t), ('part_s', sp_part_s)), (('inj_s', sp_inj_s), ('Gamma_mult', sp_multigraph))]:
    lhs = Z_tau(product2(F1, F2), 2, 3).trunc(2, 3)
    rhs = (Z_tau(F1, 2, 3) * Z_tau(F2, 2, 3)).trunc(2, 3)
    check(lhs == rhs, f'Prop 4.1 product {n1}.{n2}')
for name in ('lin_t', 'part_s', 'Gamma_mult'):
    F = TWO[name]
    # derivative in X: x1-derivative of Z_tau F (cycle index of F' is dZ/dx1)
    ZF = Z_tau(F, 3, 3)
    dZ = P()
    for k_, v_ in ZF.d.items():
        e = k_[IX['x1']]
        if e:
            kk = list(k_)
            kk[IX['x1']] -= 1
            dZ = dZ + P({tuple(kk): v_ * e})
    check(Z_tau(dX(F), 2, 3) == dZ.trunc(2, 3), f'Prop 4.2 derivative {name}')
    # pointing in X: x1 d/dx1
    check(Z_tau(pointX(F), 2, 3) == (dZ * P.v('x1')).trunc(2, 3), f'Prop 4.2 pointing {name}')

# A6. Theorem 4.3: tau_Y(F(G, Y)) with no pure blocks, cycle-index level; and E(X+Y)
section('A6 Thm 4.3')


def g_or_Y(G):
    """G + Y (the extra T-sort of F is substituted by X_i = Y)."""
    def g(B):
        if len(B) == 1 and isY(next(iter(B))):
            return [(('T', next(iter(B))), ONE)]
        return G(B)
    return g


for Fn in ('E', 'C', 'L'):
    Fz = Z_unisort(UNISORT[Fn], 5)
    for Gn, G in (('X·E(Y)', g_X_EY),):
        # F(T1 + T) with T1 := G and T := Y: unisort F on blocks; right side (tau_T F)(tau G) is Z_F(Z_tauG_l + y^l)
        lhs = Z_tau(composite(UNISORT[Fn], g_or_Y(G)), 2, 3).trunc(2, 3)
        T = {l: Z_tau(as_species_on_box(G), 2 // l, 3 // l, power=l).trunc(2, 3) + y ** l for l in range(1, 6)}
        rhs = eval_Z(Fz, T).trunc(2, 3)
        check(lhs == rhs, f'Thm 4.3 {Fn}({Gn} + Y)')
# E(X+Y): tau_Y E(X+Y) = E(X) * sum y^n
lhs = Z_tau(composite(sp_E, g_X_plus_Y), 2, 3).trunc(2, 3)
EX = ONE + P.v('x1') + (P.v('x1') ** 2 + P.v('x2')) * Fraction(1, 2)
check(lhs == (EX * (ONE + y + y ** 2 + y ** 3)).trunc(2, 3), 'E(X+Y) counterexample value')

# A7. Prop 5.1 separations and Sec. 6
section('A7 Prop 5.1, Sec 6')


def n_types_on_empty(enum, k):
    tys, _ = types_Y(enum, [], Ys(k))
    return tys


def cart(F, G):
    def enum(U, V):
        return [((f, g), wf * wg) for f, wf in F(U, V) for g, wg in G(U, V)]
    return enum


def dY(F):
    def enum(U, V):
        return F(U, list(V) + ['Y*'])
    return enum


def pointY(F):
    def enum(U, V):
        return [((f, a), w) for f, w in F(U, V) for a in V]
    return enum


check(len(n_types_on_empty(sp_L2Y, 2)) == len(n_types_on_empty(sp_E2Y, 2)) == 1, 'tau_Y L2 = tau_Y E2')
check(len(n_types_on_empty(cart(sp_L2Y, sp_L2Y), 2)) == 2 and len(n_types_on_empty(cart(sp_E2Y, sp_L2Y), 2)) == 1, 'x L2 separates')
check(len(n_types_on_empty(dY(sp_L2Y), 1)) == 2 and len(n_types_on_empty(dY(sp_E2Y), 1)) == 1, 'd/dY separates')
check(len(n_types_on_empty(pointY(sp_L2Y), 2)) == 2 and len(n_types_on_empty(pointY(sp_E2Y), 2)) == 1, 'Y-pointing separates')
# Thm 6.1: E_u(Y) satisfies (B) (weight u^n on the unique type of size n) and is not polynomial
for k in range(5):
    tys = n_types_on_empty(sp_EY_u, k)
    check(len(tys) == 1 and tys[0][2] == u ** k, f'E_u(Y) type {k}')
# Gamma_mult fails (B) at |U| = 2: a type of every size k with weight 1
for k in range(6):
    tys, _ = types_Y(sp_multigraph, Xs(2), Ys(k))
    check(len(tys) == 1 and tys[0][2] == ONE, f'Gamma_mult on 2 vertices k={k}')
# Y.Y: one type on the empty X-set, while Y.Y has no structure with V empty (F(X,0) = 0)
check(len(n_types_on_empty(sp_YY, 2)) == 1 and sp_YY([], []) == [], 'Y.Y: t_Y = 1, F(X,0) = 0')

# ================================================================ B. sort-types-substitution.md
# B1. Theorem 3 (the shift) against F<A> built from Definition 1


def F_shift_Z(F, A, lmax, ymax):
    """cycle index (x1..) of F<A> from the definition: S(N)-orbits of (f, c), weighted, fixed under lambda."""
    Z = P()
    for l in range(lmax + 1):
        L = Xs(l)
        for n in range(ymax + 1):
            N = [f'N{i}' for i in range(n)]
            pts = L + N
            fs = F(pts)
            pairs = []
            for f, wf in fs:
                for col in product(range(len(A)), repeat=n):
                    w = wf
                    for ci in col:
                        w = w * A[ci]
                    if w.ydeg_min() > ymax:
                        continue
                    pairs.append(((f, frozenset(zip(N, col))), w))
            pN = list(perms_of(N))
            seen, orbs = set(), []
            for pr, w in pairs:
                if pr in seen:
                    continue
                o = frozenset(relabel(pr, m) for m in pN)
                seen |= o
                orbs.append((o, pr, w))
            for lam in perms_of(L):
                fw = P()
                for o, pr, w in orbs:
                    if relabel(pr, lam) in o:
                        fw = fw + w
                Z = Z + fw * pmono(ctype(lam, L)) * Fraction(1, factorial(l))
    return Z.trunc(lmax, ymax)


section('B1 Thm 3')
COLOURS = {'{y}': [y], '{2y}': [2 * y], '{y,y}': [y, y], '{ty,y^2,y^2}': [t * y, y ** 2, y ** 2], '{(1+t)y}': [(ONE + t) * y], '{y,y^2}': [y, y ** 2]}
ZU = {Fn: Z_unisort(F, 5) for Fn, F in UNISORT.items()}
for Fn, F in UNISORT.items():
    for An, A in COLOURS.items():
        ymax = 3 if Fn in ('E', 'E2', 'C') else 2
        lhs = F_shift_Z(F, A, 2, ymax)
        T = {l: P.v(f'x{l}') + sum((a ** l for a in A), P()) for l in range(1, 6)}
        rhs = eval_Z(ZU[Fn], T).trunc(2, ymax)
        check(lhs == rhs, f'Thm 3 {Fn} A={An}')
        # negative control (c): Remark 3.10 shortcut p_l[A] := (sum of A)(y -> y^l, t -> t^l)
        Tbad = {l: P.v(f'x{l}') + sum(A, P()).subs({'y': y ** l, 't': t ** l}) for l in range(1, 6)}
        bad = eval_Z(ZU[Fn], Tbad).trunc(2, ymax)
        if An in ('{2y}', '{(1+t)y}') and Fn != 'L':
            check(lhs != bad, f'NEG(c) Remark 3.10 shortcut accepted {Fn} {An}')

# B2. Theorem 2 via Corollary 3.1 at the cycle-index level, every rho of U


def A_of(G, kmax):
    """the weighted set H(0): types of pure G-structures, weight w*y^k."""
    out = []
    for k in range(1, kmax + 1):
        tys, _ = types_Y(as_species_on_box(G), [], Ys(k))
        out += [w * y ** k for _, _, w in tys]
    return out


def Hplus(G):
    def enum(U, V):
        return as_species_on_box(G)(U, V) if U else []
    return enum


section('B2 Thm 2 / Cor 3.1')
for Fn in ('E', 'E2', 'C', 'L', 'S_u'):
    for Gn, G in INNER.items():
        lhs = Z_tau(composite(UNISORT[Fn], G), 2, 3).trunc(2, 3)
        A = A_of(G, 3)
        T = {l: Z_tau(Hplus(G), 2 // l, 3 // l, power=l).trunc(2, 3) + sum((a ** l for a in A), P()) for l in range(1, 6)}
        rhs = eval_Z(ZU[Fn], {l: T[l].trunc(2, 3) for l in T}).trunc(2, 3)
        check(lhs == rhs, f'Cor 3.1 {Fn}({Gn})')
        # negative control (a): drop the constant term (Definition 3.25 applied to H)
        T0 = {l: Z_tau(Hplus(G), 2 // l, 3 // l, power=l).trunc(2, 3) for l in range(1, 6)}
        if A:
            check(lhs != eval_Z(ZU[Fn], T0).trunc(2, 3), f'NEG(a2) constant term dropped accepted {Fn}({Gn})')
        # negative control (b): plethysm without raising weights ((Z_H)_l computed with power 1 then x_m->x_{ml}, y kept)
        if Gn in ('X+Y2', 'tXY+E2(Y)', 'L+_s(<=2)') and Fn in ('E', 'C', 'S_u'):
            Tb = {}
            for l in range(1, 6):
                base = Z_tau(Hplus(G), 2, 3, power=1)
                Tb[l] = base.subs({f'x{m}': P.v(f'x{m * l}') if m * l <= 5 else P() for m in range(1, 6)}).trunc(2, 3) + sum(A, P())
            check(lhs != eval_Z(ZU[Fn], Tb).trunc(2, 3), f'NEG(b) unraised weights accepted {Fn}({Gn})')

# B3. Theorem 2 as an explicit map: composite Y-orbits -> (inner part, outer F<A> class)


def ytype_canon(g, B):
    """canonical form of the Y-type of an inner structure g on block B: keep X-labels, rename Y-labels."""
    Yb = sorted(a for a in B if isY(a))
    best = None
    for p in permutations(range(len(Yb))):
        m = {a: f'C{p[i]}' for i, a in enumerate(Yb)}
        r = repr(sorted_repr(relabel(g, m)))
        if best is None or r < best:
            best = r
    return best


def theorem2_image(s):
    inner, f = s
    pos, pure = [], []
    for B, g in inner:
        Bo = frozenset(a for a in B if not isY(a))
        (pos if Bo else pure).append((B, Bo, g))
    inner_part = frozenset((Bo, ytype_canon(g, B)) for B, Bo, g in pos)
    ren = {B: ('blk', Bo) for B, Bo, g in pos}
    col = {B: ytype_canon(g, B) for B, Bo, g in pure}
    tokens = [B for B, _, _ in pure]
    best = None
    for p in permutations(range(len(tokens))):
        m = dict(ren)
        for i, B in enumerate(tokens):
            m[B] = ('tok', p[i])
        fr = rename_points(f, m)
        cl = tuple(sorted((p[i], col[B]) for i, B in enumerate(tokens)))
        r = repr((sorted_repr(fr), cl))
        if best is None or r < best:
            best = r
    return (inner_part, best)


def rename_points(o, m):
    if isinstance(o, frozenset) and o in m:
        return m[o]
    if isinstance(o, tuple):
        return tuple(rename_points(a, m) for a in o)
    if isinstance(o, frozenset):
        return frozenset(rename_points(a, m) for a in o)
    return o


def sorted_repr(o):
    if isinstance(o, frozenset):
        return ('set', tuple(sorted(sorted_repr(a) for a in o)))
    if isinstance(o, tuple):
        return tuple(sorted_repr(a) for a in o)
    return repr(o)


section('B3 Thm 2 map')
MAPCASES = 0
for Fn in ('E', 'C', 'L', 'S_u'):
    for Gn, G in INNER.items():
        enum = composite(UNISORT[Fn], G)
        for n in range(3):
            for k in range(4):
                if n + k > 4 and Fn in ('L', 'S_u', 'C'):
                    continue
                U, V = Xs(n), Ys(k)
                tys, _ = types_Y(enum, U, V)
                imgs = {}
                okc = True
                for orb, rep, w in tys:
                    ims = {theorem2_image(x) for x in orb}
                    okc &= len(ims) == 1
                    imgs[orb] = ims.pop()
                check(okc, f'Thm 2 map constant on orbits {Fn}({Gn}) {n,k}')
                check(len(set(imgs.values())) == len(imgs), f'Thm 2 map injective {Fn}({Gn}) {n,k}')
                MAPCASES += 1
# onto: injective + weight-preserving + equal inventories (B2 at rho = id, non-negative coefficients)

# Naturality of the map, separately: rename X-labels inside the image and compare
section('B3b naturality')
for Fn in ('C', 'S_u'):
    for Gn in ('tXY+E2(Y)', 'L+_s(<=2)'):
        enum = composite(UNISORT[Fn], INNER[Gn])
        U, V = Xs(2), Ys(2)
        tys, _ = types_Y(enum, U, V)
        for m in perms_of(U):
            images = {theorem2_image(rep) for _, rep, _ in tys}
            images_m = {theorem2_image(relabel(rep, m)) for _, rep, _ in tys}
            check(images == images_m, f'Thm 2 map: rho permutes the image set {Fn}({Gn}) {m}')

# B4. Proposition 4: F<A><B> = F<A+B> (inventories on L = empty and |L| = 1)
section('B4 Prop 4')
for Fn in ('E', 'C', 'S_u'):
    F = UNISORT[Fn]
    A, Bc = [y], [t * y, y ** 2]
    for l in range(2):
        L = Xs(l)
        tot_nested, tot_joint = P(), P()
        for na in range(3):
            for nb in range(3 - na):
                NA = [f'A{i}' for i in range(na)]
                NB = [f'B{i}' for i in range(nb)]
                pairs = []
                for f, wf in F(L + NA + NB):
                    for ca in product(range(len(A)), repeat=na):
                        for cb in product(range(len(Bc)), repeat=nb):
                            w = wf
                            for i in ca:
                                w = w * A[i]
                            for i in cb:
                                w = w * Bc[i]
                            pairs.append(((f, frozenset(zip(NA, ca)), frozenset(zip(NB, cb))), w))
                pA, pB = list(perms_of(NA)), list(perms_of(NB))
                inner = {}
                for pr, w in pairs:
                    inner[pr] = frozenset(relabel(pr, m) for m in pA)
                outer = {}
                for pr, w in pairs:
                    o = inner[pr]
                    outer[frozenset(frozenset(relabel(x, m) for x in o) for m in pB)] = w
                joint = {}
                for pr, w in pairs:
                    joint[frozenset(relabel(pr, {**a, **b}) for a in pA for b in pB)] = w
                tot_nested = tot_nested + sum(outer.values(), P())
                tot_joint = tot_joint + sum(joint.values(), P())
                check(len(outer) == len(joint), f'Prop 4 counts {Fn} l={l} {na},{nb}')
        check(tot_nested == tot_joint, f'Prop 4 inventory {Fn} l={l}')


# B6. Lemma 9.2 (second reading): Q<A,{z}>(H, 0) = (tau_{T;z} Q)<A>(H), at H = 0 on labelled T1-sets L, |L| <= 1
section('B6 Lemma 9.2')
for Qn, Q in (('lin_t', sp_lin_t), ('part_s', sp_part_s), ('S(X+Y)', sp_perm)):
    A = [y, 2 * y]
    for l in range(2):
        L = Xs(l)
        for n1 in range(3):
            N1 = [f'N{i}' for i in range(n1)]
            for nt in range(3):
                NT = Ys(nt)
                st = Q(L + N1, NT)
                p1, pT = list(perms_of(N1)), list(perms_of(NT))
                lhs = {}
                for q, w in st:
                    for col in product(range(len(A)), repeat=n1):
                        pr = (q, frozenset(zip(N1, col)))
                        ww = w * u ** nt
                        for ci in col:
                            ww = ww * A[ci]
                        lhs[frozenset(relabel(pr, {**a, **b}) for a in p1 for b in pT)] = ww
                # right: T-types first, then S(N1)-orbits of (type, colouring)
                tys = {}
                for q, w in st:
                    tys[frozenset(relabel(q, b) for b in pT)] = w * u ** nt
                rhs = {}
                for ty, w in tys.items():
                    for col in product(range(len(A)), repeat=n1):
                        pr = (ty, frozenset(zip(N1, col)))
                        ww = w
                        for ci in col:
                            ww = ww * A[ci]
                        rhs[frozenset(relabel(pr, a) for a in p1)] = ww
                check(len(lhs) == len(rhs) and sum(lhs.values(), P()) == sum(rhs.values(), P()), f'Lemma 9.2 {Qn} {l},{n1},{nt}')

# B5. Examples 5.3, 5.5 and Proposition 6 on the empty X-set
section('B5 examples')


def empty_inventory(enum, kmax):
    tot = P()
    for k in range(kmax + 1):
        tys, _ = types_Y(enum, [], Ys(k))
        tot = tot + sum((w * y ** k for _, _, w in tys), P())
    return tot


check(empty_inventory(composite(sp_E, g_X_plus_Y), 4) == ONE + y + y ** 2 + y ** 3 + y ** 4, 'Ex 5.3 on empty X-set')
part = [1, 1, 2, 3, 5]
check(empty_inventory(sp_perm, 4) == sum((part[k] * y ** k for k in range(5)), P()), 'Ex 5.5: Y-part of a permutation type is a partition')
check(empty_inventory(composite(sp_E, g_X_plus_2Y), 3) == ONE + 2 * y + 4 * y ** 2 + 8 * y ** 3, 'Prop 6: X + Y_2 gives 1/(1-2y)')
check(empty_inventory(composite(sp_E, g_X_plus_Y_plus_Y), 3) == ONE + 2 * y + 3 * y ** 2 + 4 * y ** 3, 'Prop 6: X + Y + Y gives 1/(1-y)^2')
# same inventory of tau_Y G
check(Z_tau(as_species_on_box(g_X_plus_2Y), 1, 1) == Z_tau(as_species_on_box(g_X_plus_Y_plus_Y), 1, 1), 'Prop 6: equal tau_Y G inventories')

# ---------------------------------------------------------------- report
prev = None
names = list(SECTION.items())
print('sections (cumulative check counter at start):')
for nm, c in names:
    print(f'  {nm}: {c}')
print('negative controls rejected (variant: cases):', ', '.join(f'{k}: {v}' for k, v in sorted(NEG.items())))
print(f'checks: {CHECKS}, failures: {len(FAIL)}')
for f in FAIL[:30]:
    print('FAIL', f)
sys.exit(1 if FAIL else 0)
