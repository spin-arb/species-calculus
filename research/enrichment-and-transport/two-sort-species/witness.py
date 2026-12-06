#!/usr/bin/env python3
"""Finite witness for bll-2013 Exercises 3.14-3.17 and 3.23-3.26 (two-sort species).

Brute force: every species below is built as explicit finite sets of structures on
([n],[k]) with transport along pairs of bijections (sigma, theta) preserving sorts
(bll-2013 Definition 3.20).  Fixed points are counted for one representative of each
pair of cycle types, giving the cycle index Z_F (Definition 3.27) exactly up to total
degree N.  The claimed formulas are expanded independently by a truncated series engine
(plethysm p_k[f] = f(x_k, x_2k, ...; y_k, ...), weight variables raised to the k-th
power).  Every check compares exact rational coefficients.

Run from the repository root:  python3 research/enrichment-and-transport/two-sort-species/witness.py
Needs only the Python standard library.  Prints one line per check and a final count.
"""
import itertools
import math
import sys
from fractions import Fraction as Fr

N = 6  # total degree bound n + k (grade of x_i and y_i is i; grade of q is 1)

# ---------------------------------------------------------------- truncated series
# variables: x1..xN, y1..yN, z1..zN, q  (q: an ordinary counting variable of grade 1)
NV = 3 * N + 1
GR = [i + 1 for i in range(N)] * 3 + [1]


def var(name, i=None):
    off = {"x": 0, "y": N, "z": 2 * N}
    e = [0] * NV
    if name == "q":
        e[3 * N] = 1
    else:
        if i > N:
            return {}
        e[off[name] + i - 1] = 1
    return {tuple(e): Fr(1)}


def grade(e):
    return sum(a * g for a, g in zip(e, GR))


def add(*fs):
    r = {}
    for f in fs:
        for e, c in f.items():
            r[e] = r.get(e, 0) + c
    return {e: c for e, c in r.items() if c != 0}


def scal(c, f):
    return {e: c * v for e, v in f.items() if c * v != 0}


def mul(f, g):
    r = {}
    for e1, c1 in f.items():
        g1 = grade(e1)
        for e2, c2 in g.items():
            if g1 + grade(e2) > N:
                continue
            e = tuple(a + b for a, b in zip(e1, e2))
            r[e] = r.get(e, 0) + c1 * c2
    return {e: c for e, c in r.items() if c != 0}


ONE = {tuple([0] * NV): Fr(1)}


def const(c):
    return scal(Fr(c), ONE)


def powser(f, coeffs):
    """sum_m coeffs[m] f^m for f without constant term (truncation makes it finite)."""
    assert tuple([0] * NV) not in f
    r, p = {}, ONE
    for m in range(N + 1):
        if m < len(coeffs) and coeffs[m]:
            r = add(r, scal(Fr(coeffs[m]), p))
        p = mul(p, f)
        if not p:
            break
    return r


def exp_(f):
    return powser(f, [Fr(1, math.factorial(m)) for m in range(N + 1)])


def log1m_inv(f):  # log 1/(1-f)
    return powser(f, [0] + [Fr(1, m) for m in range(1, N + 1)])


def inv1m(f):  # 1/(1-f)
    return powser(f, [1] * (N + 1))


def log1p(f):  # log(1+f)
    return powser(f, [0] + [Fr((-1) ** (m + 1), m) for m in range(1, N + 1)])


def inv(f):  # 1/f for f with constant term c != 0
    z = tuple([0] * NV)
    c = f[z]
    rest = add(scal(Fr(-1) / c, {e: v for e, v in f.items() if e != z}))
    return scal(Fr(1) / c, inv1m(rest))


def pleth(k, f):
    """p_k[f]: x_i -> x_{ik}, y_i -> y_{ik}, z_i -> z_{ik}, q -> q^k (weights raised)."""
    r = {}
    for e, c in f.items():
        ne = [0] * NV
        ok = True
        for s in range(3):
            for i in range(N):
                a = e[s * N + i]
                if a:
                    j = (i + 1) * k
                    if j > N:
                        ok = False
                        break
                    ne[s * N + j - 1] += a
            if not ok:
                break
        if not ok:
            continue
        ne[3 * N] = e[3 * N] * k
        ne = tuple(ne)
        if grade(ne) <= N:
            r[ne] = r.get(ne, 0) + c
    return r


def Z_E_of(f):  # Z_E o f = exp(sum_k p_k[f]/k)
    return exp_(add(*[scal(Fr(1, k), pleth(k, f)) for k in range(1, N + 1)]))


def Z_C_of(f):  # Z_C o f = sum_k phi(k)/k log 1/(1 - p_k[f])
    return add(*[scal(Fr(phi(k), k), log1m_inv(pleth(k, f))) for k in range(1, N + 1)])


def Z_L_of(f):  # Z_L = 1/(1 - x1)
    return inv1m(f)


def Z_S_of(f):  # Z_S = prod_k 1/(1 - x_k)
    r = ONE
    for k in range(1, N + 1):
        r = mul(r, inv1m(pleth(k, f)))
    return r


def phi(n):
    return sum(1 for a in range(1, n + 1) if math.gcd(a, n) == 1)


X = lambda i=1: var("x", i)
Y = lambda i=1: var("y", i)
Zv = lambda i=1: var("z", i)
Q = var("q")


def specialise(f, mode):
    """mode 'lab': x1->x, y1->y, others 0 (3.13); 'type': x_i->x^i, y_i->y^i (3.14).
    Result is a dict (a,b,c,qpow) -> coeff, on x-, y-, z- and q-degrees."""
    r = {}
    for e, c in f.items():
        xs, ys, zs = e[:N], e[N:2 * N], e[2 * N:3 * N]
        if mode == "lab" and (any(xs[1:]) or any(ys[1:]) or any(zs[1:])):
            continue
        key = (sum((i + 1) * a for i, a in enumerate(xs)),
               sum((i + 1) * a for i, a in enumerate(ys)),
               sum((i + 1) * a for i, a in enumerate(zs)), e[3 * N])
        r[key] = r.get(key, 0) + c
    return {k: v for k, v in r.items() if v != 0}


def ysub_q(f):
    """(3.15 a): y_i -> q^i (types according to Y with q counting Y-points)."""
    r = {}
    for e, c in f.items():
        ne = list(e)
        qq = sum((i + 1) * e[N + i] for i in range(N))
        for i in range(N):
            ne[N + i] = 0
        ne[3 * N] += qq
        ne = tuple(ne)
        r[ne] = r.get(ne, 0) + c
    return {k: v for k, v in r.items() if v != 0}


# ---------------------------------------------------------------- brute-force species
def partitions(n, m=None):
    if m is None:
        m = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, m), 0, -1):
        for rest in partitions(n - p, p):
            yield (p,) + rest


def perm_of_type(lam, base=0):
    """a permutation (dict) of range(base, base+|lam|) with cycle type lam."""
    s, i = {}, base
    for p in lam:
        cyc = list(range(i, i + p))
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            s[a] = b
        i += p
    return s


def zee(lam):
    r = 1
    for p in set(lam):
        m = lam.count(p)
        r *= p ** m * math.factorial(m)
    return r


def mono(lams):
    """power-sum monomial for a tuple of partitions (one per sort)."""
    e = [0] * NV
    for s, lam in enumerate(lams):
        for p in lam:
            e[s * N + p - 1] += 1
    return tuple(e)


class Species:
    """sorts: number of sorts (2 or 3). structs(sizes) -> list of hashable structures on
    the sorted sets U_s = {('s',i)}; act(struct, perms) -> transported structure, where
    perms maps each element to its image (sort-preserving).  weight(struct) -> q-power."""

    def __init__(self, name, sorts, structs, act, weight=lambda s: 0):
        self.name, self.sorts, self.structs, self.act, self.weight = name, sorts, structs, act, weight

    def Z(self, maxdeg=N):
        r = {}
        for sizes in itertools.product(range(maxdeg + 1), repeat=self.sorts):
            if sum(sizes) > maxdeg:
                continue
            ss = self.structs(sizes)
            if not ss:
                continue
            for lams in itertools.product(*[list(partitions(n)) for n in sizes]):
                perm = {}
                for s, lam in enumerate(lams):
                    for a, b in perm_of_type(lam).items():
                        perm[(s, a)] = (s, b)
                fix = {}
                for st in ss:
                    if self.act(st, perm) == st:
                        w = self.weight(st)
                        fix[w] = fix.get(w, 0) + 1
                if not fix:
                    continue
                den = 1
                for lam in lams:
                    den *= zee(lam)
                for w, c in fix.items():
                    e = list(mono(lams))
                    e[3 * N] += w
                    e = tuple(e)
                    r[e] = r.get(e, 0) + Fr(c, den)
        return r


def elems(s, n):
    return [(s, i) for i in range(n)]


def fset(it):
    return frozenset(it)


def ser(o):
    """canonical string of a nested structure (frozensets sorted, independent of hashing)."""
    if isinstance(o, frozenset):
        return "{" + ",".join(sorted(ser(a) for a in o)) + "}"
    if isinstance(o, tuple):
        return "(" + ",".join(ser(a) for a in o) + ")"
    return repr(o)


# functions U -> V as frozenset of pairs (u, f(u))
def funcs(sizes, cond=None):
    n, k = sizes[0], sizes[1]
    U, V = elems(0, n), elems(1, k)
    out = []
    for img in itertools.product(V, repeat=n):
        if cond and not cond(img, V):
            continue
        out.append(fset(zip(U, img)))
    return out


act_pairs = lambda st, p: fset((p[a], p[b]) for a, b in st)
Phi = Species("Phi", 2, lambda sz: funcs(sz), act_pairs)
Inj = Species("Inj", 2, lambda sz: funcs(sz, lambda img, V: len(set(img)) == len(img)), act_pairs)
Sur = Species("Sur", 2, lambda sz: funcs(sz, lambda img, V: set(img) == set(V)), act_pairs)
Bij = Species("Bij", 2, lambda sz: funcs(sz, lambda img, V: len(set(img)) == len(img) and set(img) == set(V)), act_pairs)


# functions with an R-structure on each fibre: R = L (linear orders) or C (cycles)
def fibre_structs(fib, R):
    if R == "L":
        return [tuple(p) for p in itertools.permutations(fib)]
    if R == "C":
        if not fib:
            return []
        f0 = min(fib)
        rest = [a for a in fib if a != f0]
        return [canon_cycle((f0,) + p) for p in itertools.permutations(rest)]


def canon_cycle(t):
    if not t:
        return t
    i = t.index(min(t))
    return t[i:] + t[:i]


def phiR_structs(sizes, R):
    n, k = sizes[0], sizes[1]
    U, V = elems(0, n), elems(1, k)
    out = []
    for img in itertools.product(V, repeat=n):
        fibs = {v: [u for u, w in zip(U, img) if w == v] for v in V}
        choices = []
        bad = False
        for v in V:
            if fibs[v]:
                cs = fibre_structs(fibs[v], R)
            else:
                cs = fibre_structs([], R)
            if not cs:
                bad = True
                break
            choices.append([(v, c) for c in cs])
        if bad:
            continue
        for ch in itertools.product(*choices):
            out.append(fset(ch))
    return out


def act_phiR(R):
    def act(st, p):
        if R == "L":
            return fset((p[v], tuple(p[a] for a in c)) for v, c in st)
        return fset((p[v], canon_cycle(tuple(p[a] for a in c))) for v, c in st)
    return act


PhiL = Species("Phi_L", 2, lambda sz: phiR_structs(sz, "L"), act_phiR("L"))
PhiC = Species("Phi_C", 2, lambda sz: phiR_structs(sz, "C"), act_phiR("C"))


# octopuses: cycles of nonempty lists (tentacles, head first) on U+V
def octopus_structs(sizes, alternating):
    els = elems(0, sizes[0]) + elems(1, sizes[1])
    out = set()
    m = len(els)
    if m == 0:
        return []
    for perm in itertools.permutations(els):
        for cuts in itertools.product([0, 1], repeat=m - 1):
            tents, cur = [], [perm[0]]
            for a, c in zip(perm[1:], cuts):
                if c:
                    tents.append(tuple(cur))
                    cur = [a]
                else:
                    cur.append(a)
            tents.append(tuple(cur))
            if alternating:
                ok = all(t[i][0] != t[i + 1][0] for t in tents for i in range(len(t) - 1))
                heads = [t[0][0] for t in tents]
                ok = ok and all(heads[i] != heads[(i + 1) % len(heads)] for i in range(len(heads)))
                if not ok:
                    continue
            out.add(canon_cycle(tuple(tents)))
    return list(out)


def act_oct(st, p):
    return canon_cycle(tuple(tuple(p[a] for a in t) for t in st))


OctAlt = Species("Oct_alt", 2, lambda sz: octopus_structs(sz, True), act_oct)


def octopus_alt_no_selfloop(sizes):
    """reading without self-adjacency of a lone head: alternating within tentacles, and
    cyclically consecutive heads differ only when there are >= 2 tentacles."""
    els = elems(0, sizes[0]) + elems(1, sizes[1])
    out = set()
    m = len(els)
    if m == 0:
        return []
    for perm in itertools.permutations(els):
        for cuts in itertools.product([0, 1], repeat=m - 1):
            tents, cur = [], [perm[0]]
            for a, c in zip(perm[1:], cuts):
                if c:
                    tents.append(tuple(cur))
                    cur = [a]
                else:
                    cur.append(a)
            tents.append(tuple(cur))
            ok = all(t[i][0] != t[i + 1][0] for t in tents for i in range(len(t) - 1))
            heads = [t[0][0] for t in tents]
            if len(heads) >= 2:
                ok = ok and all(heads[i] != heads[(i + 1) % len(heads)] for i in range(len(heads)))
            if ok:
                out.add(canon_cycle(tuple(tents)))
    return list(out)


OctAltLoose = Species("Oct_alt (no self-adjacency)", 2, octopus_alt_no_selfloop, act_oct)


# permutations on several sorts, as frozenset of canonical cycles
def perm_structs(els, cond=None):
    out = []
    for img in itertools.permutations(els):
        s = dict(zip(els, img))
        cycles, seen = [], set()
        for a in els:
            if a in seen:
                continue
            c, b = [], a
            while b not in seen:
                seen.add(b)
                c.append(b)
                b = s[b]
            cycles.append(canon_cycle(tuple(c)))
        if cond and not all(cond(c) for c in cycles):
            continue
        out.append(fset(cycles))
    return out


act_cycles = lambda st, p: fset(canon_cycle(tuple(p[a] for a in c)) for c in st)
mixed = lambda c: len({a[0] for a in c}) == 2
Smix = Species("S_mix", 2, lambda sz: perm_structs(elems(0, sz[0]) + elems(1, sz[1]), mixed), act_cycles)
SXY = Species("S(X+Y)", 2, lambda sz: perm_structs(elems(0, sz[0]) + elems(1, sz[1])), act_cycles)


# cycles C(X+Y)
def cyc_structs(els):
    if not els:
        return []
    e0 = min(els)
    return [canon_cycle((e0,) + p) for p in itertools.permutations([a for a in els if a != e0])]


CXY = Species("C(X+Y)", 2, lambda sz: cyc_structs(elems(0, sz[0]) + elems(1, sz[1])),
              lambda st, p: canon_cycle(tuple(p[a] for a in st)))


# graphs with labelled edges: injection / function V -> 2-subsets of U
def edge_structs(sizes, injective):
    n, k = sizes[0], sizes[1]
    U, V = elems(0, n), elems(1, k)
    pairs = [fset(c) for c in itertools.combinations(U, 2)]
    out = []
    for img in itertools.product(pairs, repeat=k):
        if injective and len(set(img)) < k:
            continue
        out.append(fset(zip(V, img)))
    return out


act_edges = lambda st, p: fset((p[v], fset(p[a] for a in e)) for v, e in st)
Gamma = Species("Gamma", 2, lambda sz: edge_structs(sz, True), act_edges)
GammaMult = Species("Gamma_mult", 2, lambda sz: edge_structs(sz, False), act_edges)


# Gamma_L: multigraphs whose parallel edges between the same endpoints are linearly ordered
def gammaL_structs(sizes):
    n, k = sizes[0], sizes[1]
    U, V = elems(0, n), elems(1, k)
    pairs = [fset(c) for c in itertools.combinations(U, 2)]
    out = []
    for img in itertools.product(pairs, repeat=k):
        groups = {}
        for v, e in zip(V, img):
            groups.setdefault(e, []).append(v)
        opts = [[(e, t) for t in itertools.permutations(vs)] for e, vs in groups.items()]
        for ch in itertools.product(*opts):
            out.append(fset(ch))
    return out


GammaL = Species("Gamma_L", 2, gammaL_structs,
                 lambda st, p: fset((fset(p[a] for a in e), tuple(p[v] for v in t)) for e, t in st))


# tri-chromatic graphs: graphs on U1+U2+U3 whose edges join different sorts
def trichro_structs(sizes):
    els = elems(0, sizes[0]) + elems(1, sizes[1]) + elems(2, sizes[2])
    allowed = [fset(c) for c in itertools.combinations(els, 2) if c[0][0] != c[1][0]]
    out = []
    for bits in itertools.product([0, 1], repeat=len(allowed)):
        out.append(fset(e for e, b in zip(allowed, bits) if b))
    return out


Gchro = Species("G_chro", 3, trichro_structs, lambda st, p: fset(fset(p[a] for a in e) for e in st))


# ---------------------------------------------------------------- types according to Y, directly
def types_by_Y(sp, maxdeg=N):
    """Z of t_{Y;q} F computed from Definition 3.30 directly: classes of F[U,V] under
    transport along Id + theta, theta in S_V, weight q^|V|; fixed classes counted for each
    cycle type of sigma in S_U."""
    r = {}
    for n in range(maxdeg + 1):
        for k in range(maxdeg + 1 - n):
            ss = sp.structs((n, k))
            if not ss:
                continue
            thetas = []
            for img in itertools.permutations(range(k)):
                thetas.append({(1, i): (1, img[i]) for i in range(k)})
            ident_U = {(0, i): (0, i) for i in range(n)}

            def canon(st):
                best = None
                for th in thetas:
                    p = dict(ident_U)
                    p.update(th)
                    t = sp.act(st, p)
                    key = ser(t)
                    if best is None or key < best:
                        best = key
                return best

            cls = {}
            for st in ss:
                cls.setdefault(canon(st), st)
            for lam in partitions(n):
                perm = {(0, a): (0, b) for a, b in perm_of_type(lam).items()}
                perm.update({(1, i): (1, i) for i in range(k)})
                fixed = sum(1 for key, st in cls.items() if canon(sp.act(st, perm)) == key)
                if fixed:
                    e = list(mono((lam,)))
                    e[3 * N] += k
                    e = tuple(e)
                    r[e] = r.get(e, 0) + Fr(fixed, zee(lam))
    return r


# ---------------------------------------------------------------- harness
RESULTS = []


def check(label, a, b, cut=None):
    """compare two truncated series; cut: optional predicate on exponent to restrict."""
    if cut:
        a = {e: c for e, c in a.items() if cut(e)}
        b = {e: c for e, c in b.items() if cut(e)}
    d = add(a, scal(-1, b))
    ok = not d
    RESULTS.append((label, ok))
    print(("PASS " if ok else "FAIL ") + label + ("" if ok else f"   first diffs: {list(d.items())[:3]}"))
    return ok


def check_eq(label, ok, info=""):
    RESULTS.append((label, ok))
    print(("PASS " if ok else "FAIL ") + label + (f"  {info}" if info else ""))
    return ok


def dx(f, s=0, i=1):
    """partial derivative with respect to power-sum variable x_i (s=0) or y_i (s=1)."""
    j = s * N + i - 1
    r = {}
    for e, c in f.items():
        if e[j]:
            ne = list(e)
            ne[j] -= 1
            r[tuple(ne)] = r.get(tuple(ne), 0) + c * e[j]
    return r


def no_z(e):
    return not any(e[2 * N:3 * N])


def main():
    two = no_z
    x1, y1 = X(), Y()
    EX = Z_E_of(x1)

    print("== Exercise 3.14: functions, injections, surjections, bijections ==")
    ZPhi, ZInj, ZSur, ZBij = Phi.Z(), Inj.Z(), Sur.Z(), Bij.Z()
    check("3.14 a i   Z_Phi = Z_E o (Z_E(X) . y1)", ZPhi, Z_E_of(mul(EX, y1)))
    check("3.14 a ii  Z_Inj = Z_E o ((1+x1) . y1)", ZInj, Z_E_of(mul(add(ONE, x1), y1)))
    check("3.14 a iii Z_Sur = Z_E o ((Z_E(X)-1) . y1)", ZSur, Z_E_of(mul(add(EX, const(-1)), y1)))
    check("3.14 a iv  Z_Bij = Z_E o (x1 . y1)", ZBij, Z_E_of(mul(x1, y1)))
    lowX = lambda e: grade(e) <= N - 1
    check("3.14 b i   dZ/dx1 = y1 dZ/dy1 (Phi)", dx(ZPhi, 0), mul(y1, dx(ZPhi, 1)), lowX)
    check("3.14 b ii  (1+x1) dZ/dx1 = y1 dZ/dy1 (Inj)", mul(add(ONE, x1), dx(ZInj, 0)), mul(y1, dx(ZInj, 1)), lowX)
    check("3.14 b iii dZ/dx1 = y1 (1 + d/dy1) Z (Sur)", dx(ZSur, 0), mul(y1, add(ZSur, dx(ZSur, 1))), lowX)
    check("3.14 b iv  dZ/dx1 = y1 Z (Bij)", dx(ZBij, 0), mul(y1, ZBij), lowX)
    check("3.14 b iv' dZ/dy1 = x1 Z (Bij)", dx(ZBij, 1), mul(x1, ZBij), lowX)
    swapped = {}
    for e, c in ZBij.items():
        ne = tuple(e[N:2 * N]) + tuple(e[:N]) + tuple(e[2 * N:])
        swapped[ne] = c
    check("3.14 b v   Z_Bij(x;y) = Z_Bij(y;x)", ZBij, swapped)
    # c: closed forms
    ZPhi_closed = exp_(add(*[scal(Fr(1, n), mul(Y(n), exp_(add(*[scal(Fr(1, m), X(m * n)) for m in range(1, N + 1) if m * n <= N]))))
                             for n in range(1, N + 1)]))
    check("3.14 c ii  Z_Phi = exp(sum_n y_n/n exp(sum_m x_mn/m))", ZPhi, ZPhi_closed)
    # type series as ordinary series in (x,y): build prod_k 1/(1 - x^k y) by using x_1 and y_1 only
    def tseries(f):
        return specialise(f, "type")
    prod = ONE
    for kk in range(0, N):
        prod = mul(prod, inv1m(mul(powx(kk), y1)))
    check("3.14 c i   Phi~ = prod_{k>=0} 1/(1 - x^k y)", tseries(ZPhi), specialise(prod, "lab"))
    # d: the six other series (closed forms derived in the record)
    ZInj_closed = exp_(add(*[scal(Fr(1, n), mul(Y(n), add(ONE, X(n)))) for n in range(1, N + 1)]))
    ZSur_closed = exp_(add(*[scal(Fr(1, n), mul(Y(n), add(exp_(add(*[scal(Fr(1, m), X(m * n)) for m in range(1, N + 1) if m * n <= N])), const(-1))))
                             for n in range(1, N + 1)]))
    ZBij_closed = exp_(add(*[scal(Fr(1, n), mul(X(n), Y(n))) for n in range(1, N + 1)]))
    check("3.14 d     Z_Inj = exp(sum_n y_n(1+x_n)/n)", ZInj, ZInj_closed)
    check("3.14 d     Z_Sur = exp(sum_n y_n(exp(sum_m x_mn/m)-1)/n)", ZSur, ZSur_closed)
    check("3.14 d     Z_Bij = exp(sum_n x_n y_n/n)", ZBij, ZBij_closed)
    lab = lambda f: specialise(f, "lab")
    check("3.14 d     Inj(x,y) = exp(y(1+x))", lab(ZInj), lab(exp_(mul(y1, add(ONE, x1)))))
    check("3.14 d     Sur(x,y) = exp(y(e^x - 1))", lab(ZSur), lab(exp_(mul(y1, add(exp_(x1), const(-1))))))
    check("3.14 d     Bij(x,y) = exp(xy)", lab(ZBij), lab(exp_(mul(x1, y1))))
    check("3.14 d     Inj~ = 1/((1-y)(1-xy))", tseries(ZInj), specialise(mul(inv1m(y1), inv1m(mul(x1, y1))), "lab"))
    sprod = ONE
    for kk in range(1, N):
        sprod = mul(sprod, inv1m(mul(powx(kk), y1)))
    check("3.14 d     Sur~ = prod_{k>=1} 1/(1 - x^k y)", tseries(ZSur), specialise(sprod, "lab"))
    check("3.14 d     Bij~ = 1/(1-xy)", tseries(ZBij), specialise(inv1m(mul(x1, y1)), "lab"))
    # e: Phi_R for R = L and R = C
    ZL = inv1m(x1)
    ZC = Z_C_of(x1)
    for nm, sp, ZR in (("L", PhiL, ZL), ("C", PhiC, add(ONE, ZC))):
        # R-enriched fibres: empty fibre allowed iff R[0] nonempty; for C, R = C has no empty
        # structure, so Phi_C counts functions with all fibres nonempty (surjections onto V)
        # carrying a cycle: E(C(X) . Y).  For L: E(L(X) . Y).
        Rser = ZL if nm == "L" else ZC
        Zsp = sp.Z(N)
        check(f"3.14 e     Z_Phi_{nm} = Z_E o (Z_{nm} . y1) = exp(sum_n y_n (Z_{nm})_n / n)", Zsp, Z_E_of(mul(Rser, y1)))
    # type series of Phi_R: prod_k (1 - x^k y)^(-r_k), r_k = number of R-types on k points
    for nm, sp, rk in (("L", PhiL, lambda k: 1), ("C", PhiC, lambda k: 1 if k >= 1 else 0)):
        Zsp = sp.Z(N)
        pr = ONE
        for kk in range(0, N):
            if rk(kk):
                pr = mul(pr, inv1m(mul(powx(kk), y1)))
        check(f"3.14 e     Phi_{nm}~ = prod_k (1 - x^k y)^(-r_k)", tseries(Zsp), specialise(pr, "lab"))

    print("== Exercise 3.15: alternating octopuses ==")
    ZO = OctAlt.Z()
    A = mul(mul(x1, Z_L_of(mul(y1, x1))), add(ONE, y1))
    B = mul(mul(y1, Z_L_of(mul(x1, y1))), add(ONE, x1))
    check("3.15 a     Z_Oct_alt = Z_C o (A . B), A = X L(YX)(1+Y), B = Y L(XY)(1+X)", ZO, Z_C_of(mul(A, B)))
    xy = mul(x1, y1)
    lhs_i = log1p(add(scal(-1, mul(xy, add(add(const(3), x1), y1))), const(0)))  # log(1 - xy(3+x+y))
    rhs_i = add(scal(2, log1p(scal(-1, xy))), scal(-1, lhs_i))
    check("3.15 b i   Oct_alt(x,y) = log((1-xy)^2/(1-xy(3+x+y)))", lab(ZO), lab(rhs_i))
    zi = {}
    for n in range(1, N + 1):
        xyn = mul(X(n), Y(n))
        den = log1p(scal(-1, mul(xyn, add(add(const(3), X(n)), Y(n)))))
        num = scal(2, log1p(scal(-1, xyn)))
        zi = add(zi, scal(Fr(phi(n), n), add(num, scal(-1, den))))
    check("3.15 b iii Z_Oct_alt = sum_n phi(n)/n log((1-x_n y_n)^2/(1-x_n y_n(3+x_n+y_n)))", ZO, zi)
    check("3.15 b ii  type series = (b iii) at x_i -> x^i, y_i -> y^i", tseries(ZO), tseries(zi))
    ZOl = OctAltLoose.Z()
    extra = add(A, B)  # the one-tentacle alternating octopuses
    check("3.15 note  without self-adjacency: Z = Z_C o (A.B) + A + B (so 3.15 a fails)", ZOl, add(Z_C_of(mul(A, B)), extra))

    print("== Exercise 3.16: mixed permutations ==")
    ZSm, ZSxy = Smix.Z(), SXY.Z()
    SX, SY = Z_S_of(x1), Z_S_of(y1)
    check("3.16 a     Z_S(X) Z_S(Y) Z_Smix = Z_S(X+Y) (brute force both sides)", mul(mul(SX, SY), ZSm), ZSxy)
    check("3.16 a'    Z_S(X+Y) = Z_S o (x1 + y1)", ZSxy, Z_S_of(add(x1, y1)))
    pr = ONE
    for n in range(1, N + 1):
        pr = mul(pr, mul(mul(add(ONE, scal(-1, X(n))), add(ONE, scal(-1, Y(n)))), inv1m(add(X(n), Y(n)))))
    check("3.16 b iii Z_Smix = prod_n (1-x_n)(1-y_n)/(1-x_n-y_n)", ZSm, pr)
    check("3.16 b i   Smix(x,y) = (1-x)(1-y)/(1-x-y)", lab(ZSm),
          lab(mul(mul(add(ONE, scal(-1, x1)), add(ONE, scal(-1, y1))), inv1m(add(x1, y1)))))
    check("3.16 b ii  Smix~ = prod_n (1-x^n)(1-y^n)/(1-x^n-y^n)", tseries(ZSm), tseries(pr))

    print("== Exercise 3.17: graphs and multigraphs with labelled edges ==")
    ZG, ZGm, ZGL = Gamma.Z(), GammaMult.Z(), GammaL.Z()
    def egf_edges(Rcoef):
        """sum_n R(y)^C(n,2) x^n/n! as (a,b,0,0) -> coeff, where Rcoef(b, m) = [y^b] R(y)^m."""
        r = {}
        for n in range(N + 1):
            m = n * (n - 1) // 2
            for b in range(N + 1 - n):
                c = Rcoef(b, m)
                if c:
                    r[(n, b, 0, 0)] = Fr(c) / math.factorial(n) / math.factorial(b)
        return r
    # Gamma(x,y) labelled in both sorts: [x^n y^b/(n! b!)] = (C(n,2))_b falling factorial
    binom_lab = lambda b, m: math.perm(m, b)
    mult_lab = lambda b, m: m ** b            # e^{y m}: b! [y^b] = m^b
    L_lab = lambda b, m: math.factorial(b) * math.comb(m + b - 1, b) if m else (1 if b == 0 else 0)
    check("3.17 a i   Gamma(x,y) = sum (1+y)^C(n,2) x^n/n!", lab(ZG), egf_edges(binom_lab))
    check("3.17 a ii  Gamma_mult(x,y) = sum (e^y)^C(n,2) x^n/n!", lab(ZGm), egf_edges(mult_lab))
    check("3.17 c     Gamma_L(x,y) = sum L(y)^C(n,2) x^n/n!  (R = L)", lab(ZGL), egf_edges(L_lab))
    # types according to Y, directly from Definition 3.30, against (3.15 a) and a i / a iii
    tG, tGm = types_by_Y(Gamma), types_by_Y(GammaMult)
    check("3.15 a     Z_{t_Y Gamma} (direct) = Z_Gamma(x; q, q^2, ...)", tG, ysub_q(ZG))
    check("3.15 a     Z_{t_Y Gamma_mult} (direct) = Z_Gamma_mult(x; q, q^2, ...)", tGm, ysub_q(ZGm))
    def qegf(f):
        return {(a, 0, 0, w): c for (a, b, cz, w), c in specialise(f, "lab").items()}
    def egf_q(R):
        r = {}
        for n in range(N + 1):
            m = n * (n - 1) // 2
            for w in range(N + 1 - n):
                c = R(w, m)
                if c:
                    r[(n, 0, 0, w)] = Fr(c, math.factorial(n))
        return r
    check("3.17 a i   t_{Y;y} Gamma(x) = sum (1+y)^C(n,2) x^n/n!", qegf(tG), egf_q(lambda w, m: math.comb(m, w)))
    check("3.17 a iii t_{Y;y} Gamma_mult(x) = sum (1/(1-y))^C(n,2) x^n/n!", qegf(tGm),
          egf_q(lambda w, m: math.comb(m + w - 1, w) if m else (1 if w == 0 else 0)))

    # 3.17 b: functorial composition, literal against cylindrical reading of eps(Y), P2(X)
    def fc_count(n, k, injective, cylindrical):
        """|F[eps(Y)[U,V], P2(X)[U,V]]| for F = Inj (injective) or Phi, |U| = n, |V| = k.
        literal: eps(Y)[U,V] = V if U is empty else empty; P2(X)[U,V] = P2(U) if V is empty else empty.
        cylindrical: eps(Y)[U,V] = V and P2(X)[U,V] = P2(U) always."""
        A = k if (cylindrical or n == 0) else 0
        B = math.comb(n, 2) if (cylindrical or k == 0) else 0
        return math.perm(B, A) if injective else B ** A
    lit_ok, cyl_ok = True, True
    for n in range(5):
        for k in range(5 - n):
            for inj, sp in ((True, Gamma), (False, GammaMult)):
                direct = len(sp.structs((n, k)))
                cyl_ok &= fc_count(n, k, inj, True) == direct
                lit_ok &= fc_count(n, k, inj, False) == direct
    check_eq("3.17 b     Gamma, Gamma_mult = Inj, Phi functorially composed with (E(X).eps(Y), P2(X).E(Y)), n+k <= 4", cyl_ok)
    check_eq("3.17 b     literal reading (eps(Y)[U,V] empty unless U empty) fails, e.g. 1 structure on ({u},{e})",
             (not lit_ok) and fc_count(1, 1, True, False) == 1 and len(Gamma.structs((1, 1))) == 0)

    print("== Exercise 3.23: tri-chromatic graphs ==")
    ZT = Gchro.Z(4)
    # if G_chro = F(X+Y+Z), setting Y = Z = 0 gives F = G_chro(X,0,0) = E(X); compare at (1,1,0)
    lab3 = specialise(ZT, "lab")
    c110 = lab3.get((1, 1, 0, 0), 0)
    check_eq("3.23      |G_chro[1,1,0]| = 2 but |E(X+Y+Z)[1,1,0]| = 1", c110 == 2,
             f"(labelled coefficient {c110})")
    onlyX = all(v == Fr(1, math.factorial(a)) for (a, b, c, w), v in lab3.items() if b == 0 and c == 0)
    check_eq("3.23      G_chro(X,0,0) = E(X): one structure on each X-set (degree <= 4)", onlyX)

    print("== Exercise 3.24: C(X+Y) = C(X) + C(Y L(X)) ==")
    ZCxy = CXY.Z()
    rhs = add(Z_C_of(x1), Z_C_of(mul(y1, Z_L_of(x1))))
    check("3.24 Z     Z_C(x_i + y_i) = Z_C(x_i) + Z_C(y_i/(1-x_i))", ZCxy, rhs)
    check("3.24 Z'    brute-force Z_C(X+Y) = Z_C o (x1 + y1)", ZCxy, Z_C_of(add(x1, y1)))
    check("3.24 lab   log 1/(1-x-y) = log 1/(1-x) + log 1/(1-y/(1-x))", lab(ZCxy), lab(rhs))
    check("3.24 type  sum phi(k)/k log 1/(1-x^k-y^k) = sum phi(k)/k [log 1/(1-x^k) + log 1/(1-y^k/(1-x^k))]",
          tseries(ZCxy), tseries(rhs))

    print("== Exercise 3.25: surjections, Stirling, Touchard, Dobinski ==")
    tS = types_by_Y(Sur)
    # Par_v(X) with v = y^{blocks}: Z = Z_E o (q (Z_E(X) - 1)) with q counting blocks (q^k on p_k)
    ZParv = Z_E_of(mul(Q, add(EX, const(-1))))
    check("3.25 a     t_{Y;y} Sur = Par_v, v = y^blocks (cycle index, direct)", tS, ZParv)
    stirling_ok = True
    for n in range(0, 7):
        for k in range(0, n + 1):
            surs = sum(1 for img in itertools.product(range(k), repeat=n) if set(img) == set(range(k)))
            S2 = stirling2(n, k)
            stirling_ok &= (surs == math.factorial(k) * S2)
    check_eq("3.25 b     |Sur[n,k]| = k! S(n,k), n <= 6", stirling_ok)
    check("3.25 c     Z_Phi = Z_Sur . Z_E(Y)", ZPhi, mul(ZSur, Z_E_of(y1)))
    tou = True
    for n in range(0, N + 1):
        for k in range(0, N + 1 - n):
            lhs = Fr(k ** n, math.factorial(n) * math.factorial(k))
            rhs_ = sum(Fr(stirling2(n, j), math.factorial(n)) * Fr(1, math.factorial(k - j)) for j in range(0, k + 1))
            tou &= (lhs == rhs_)
    check_eq("3.25 c     Touchard: [x^n y^k] both sides, n + k <= N", tou)
    # Dobinski: e B_n = sum_k k^n / k!  checked to 60 decimal digits for n <= 12
    from decimal import Decimal, getcontext
    getcontext().prec = 80
    e = sum(Decimal(1) / math.factorial(j) for j in range(120))
    dob = True
    for n in range(0, 13):
        s = sum(Decimal(k ** n) / math.factorial(k) for k in range(160))
        dob &= abs(s / e - bell(n)) < Decimal(10) ** -60
    check_eq("3.25 d     Dobinski: (1/e) sum_k k^n/k! = B_n, n <= 12 (to 1e-60)", dob)

    print("== Exercise 3.26: permutations on two sorts, types according to Y ==")
    tSxy = types_by_Y(SXY)
    ZE_q = ONE
    for n in range(1, N + 1):
        ZE_q = mul(ZE_q, inv1m(powq(n)))
    # claimed: Z_{t_Y S} = prod_n 1/(1 - x_n - q^n)
    pr = ONE
    for n in range(1, N + 1):
        pr = mul(pr, inv1m(add(X(n), powq(n))))
    check("3.26 b     Z_{t_{Y;y} S}(x) = prod_n 1/(1 - x_n - y^n) (direct types)", tSxy, pr)
    # structural reading: t_{Y;y} S(X+Y) = S(X weighted 1/(1-y)) . P(y)
    weighted_S = ONE
    for n in range(1, N + 1):
        weighted_S = mul(weighted_S, inv1m(mul(X(n), inv1m(powq(n)))))
    check("3.26 a     t_{Y;y} S = S(X_{1/(1-y)}) . prod_n 1/(1-y^n)", tSxy, mul(weighted_S, ZE_q))
    qs = lambda f: {(a, 0, 0, w): c for (a, b, cz, w), c in specialise(f, "lab").items()}
    tt = lambda f: {(a, 0, 0, w): c for (a, b, cz, w), c in specialise(f, "type").items()}
    lab_claim = mul(inv1m(add(x1, Q)), ONE)
    for n in range(2, N + 1):
        lab_claim = mul(lab_claim, inv1m(powq(n)))
    check("3.26 b     (t_{Y;y} S)(x) = 1/(1-x-y) prod_{n>=2} 1/(1-y^n)", qs(tSxy), qs(lab_claim))
    typ = ONE
    for n in range(1, N + 1):
        typ = mul(typ, inv1m(add(powx(n), powq(n))))
    check("3.26 b     (t_{Y;y} S)~(x) = prod_n 1/(1 - x^n - y^n)", tt(tSxy), qs(typ))

    print("== Negative controls (each must differ, showing the comparisons discriminate) ==")
    for label, a, b in (
        ("Z_Inj against exp((1+x1) y1) (plethysm omitted)", ZInj, exp_(mul(add(ONE, x1), y1))),
        ("Z_Phi against Z_Sur (empty fibres dropped)", ZPhi, ZSur),
        ("Z_S(X+Y) against Z_S(X) Z_S(Y) (mixed cycles dropped)", ZSxy, mul(SX, SY)),
        ("Z_Oct_alt against Z_C o (A + B)", ZO, Z_C_of(add(A, B))),
    ):
        d = add(a, scal(-1, b))
        check_eq("control   " + label + " differ", bool(d), f"({len(d)} differing monomials)")

    print("== Section 3.2.2 formulas (3.13), (3.14) on the brute-force species ==")
    ok = True
    for sp in (Phi, Inj, Sur, Bij, Smix, OctAlt, Gamma):
        Zs = sp.Z(5)
        labd, typd = {}, {}
        for nk in itertools.product(range(6), repeat=2):
            if sum(nk) > 5:
                continue
            ss = sp.structs(nk)
            if ss:
                labd[(nk[0], nk[1], 0, 0)] = Fr(len(ss), math.factorial(nk[0]) * math.factorial(nk[1]))
                typd[(nk[0], nk[1], 0, 0)] = Fr(orbit_count(sp, nk, ss))
        cut5 = lambda d: {k: v for k, v in d.items() if k[0] + k[1] <= 5}
        ok &= cut5(lab(Zs)) == labd and cut5(tseries(Zs)) == typd
    check_eq("(3.13),(3.14) labelled and type series from Z agree with direct counts, 7 species, n+k <= 5", ok)

    npass = sum(1 for _, o in RESULTS if o)
    print(f"\n{npass} of {len(RESULTS)} checks pass (N = {N})")
    return 0 if npass == len(RESULTS) else 1


def powx(k):
    """x1^k as a series (labelled specialisation reads it as x^k)."""
    r = ONE
    for _ in range(k):
        r = mul(r, X())
    return r


def powq(k):
    r = ONE
    for _ in range(k):
        r = mul(r, Q)
    return r


def stirling2(n, k):
    if n == k:
        return 1
    if k == 0 or k > n:
        return 0
    return k * stirling2(n - 1, k) + stirling2(n - 1, k - 1)


def bell(n):
    return sum(stirling2(n, k) for k in range(n + 1))


def orbit_count(sp, nk, ss):
    """number of S_n x S_k orbits on ss, directly by union of orbits."""
    seen, orbits = set(), 0
    perms = []
    for a in itertools.permutations(range(nk[0])):
        for b in itertools.permutations(range(nk[1])):
            p = {(0, i): (0, a[i]) for i in range(nk[0])}
            p.update({(1, i): (1, b[i]) for i in range(nk[1])})
            perms.append(p)
    for st in ss:
        if st in seen:
            continue
        orbits += 1
        for p in perms:
            seen.add(sp.act(st, p))
    return orbits


if __name__ == "__main__":
    sys.exit(main())
