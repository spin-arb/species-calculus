#!/usr/bin/env python3
"""Finite witness for library/laws/two-sort-function-species.md (bll-2013 §3.2.1, Ex. 3.14-3.17, 3.23-3.27).

Pure Python, exact rationals. Sections §1-§10 match the record's sections. Each two-sort species is built as explicit structures on ([n], [k]) with
transport along (sigma, tau). Fixed-point counts, orbit counts and explicit bijections are compared with
the series formulas of the record. Finite checks only: they never prove a general law.
Run: python3 witness.py   (about a minute)
"""
from fractions import Fraction as Q
from itertools import permutations, product, combinations
from math import factorial, comb
from collections import Counter
import sys

FAIL = []
NCHK = [0]


def check(cond, label):
    NCHK[0] += 1
    if not cond:
        FAIL.append(label)
        print("FAIL", label)


# ---------------------------------------------------------------- truncated series in x_1..x_D ; y_1..y_D
D = 5  # weighted degree bound per sort


class S:
    """dict: (a_1..a_D, b_1..b_D) -> Fraction; weighted degree sum i*a_i <= DX, sum i*b_i <= DY."""

    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0}

    @staticmethod
    def ok(e):
        return sum((i + 1) * e[i] for i in range(D)) <= D and sum((i + 1) * e[D + i] for i in range(D)) <= D

    @staticmethod
    def const(c):
        return S({(0,) * (2 * D): Q(c)})

    @staticmethod
    def var(sort, i):  # sort 0 = x, 1 = y ; i >= 1
        e = [0] * (2 * D)
        if i > D:
            return S()
        e[sort * D + i - 1] = 1
        return S({tuple(e): Q(1)})

    def __add__(s, o):
        o = o if isinstance(o, S) else S.const(o)
        d = dict(s.d)
        for k, v in o.d.items():
            d[k] = d.get(k, 0) + v
        return S(d)

    __radd__ = __add__

    def __neg__(s):
        return S({k: -v for k, v in s.d.items()})

    def __sub__(s, o):
        return s + (-(o if isinstance(o, S) else S.const(o)))

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if not isinstance(o, S):
            return S({k: v * Q(o) for k, v in s.d.items()})
        d = {}
        for k1, v1 in s.d.items():
            for k2, v2 in o.d.items():
                e = tuple(a + b for a, b in zip(k1, k2))
                if S.ok(e):
                    d[e] = d.get(e, 0) + v1 * v2
        return S(d)

    __rmul__ = __mul__

    def c0(s):
        return s.d.get((0,) * (2 * D), Q(0))

    def exp(s):
        assert s.c0() == 0
        r, t = S.const(1), S.const(1)
        for m in range(1, 2 * D + 1):
            t = t * s * Q(1, m)
            r = r + t
        return r

    def log1m(s):  # -log(1 - s)
        assert s.c0() == 0
        r, t = S(), S.const(1)
        for m in range(1, 2 * D + 1):
            t = t * s
            r = r + t * Q(1, m)
        return r

    def inv1m(s):  # 1/(1-s)
        return s.log1m().exp()

    def psi(s, k):  # x_i -> x_{ik}, y_i -> y_{ik}
        d = {}
        for e, v in s.d.items():
            f = [0] * (2 * D)
            good = True
            for srt in (0, 1):
                for i in range(D):
                    if e[srt * D + i]:
                        j = (i + 1) * k
                        if j > D:
                            good = False
                        else:
                            f[srt * D + j - 1] += e[srt * D + i]
            if good and S.ok(tuple(f)):
                d[tuple(f)] = d.get(tuple(f), 0) + v
        return S(d)


x = lambda i: S.var(0, i)
y = lambda i: S.var(1, i)


def Eplet(G):  # Z_{E(G)} = exp(sum_n psi_n Z_G / n)
    acc = S()
    for n in range(1, D + 1):
        acc = acc + G.psi(n) * Q(1, n)
    return acc.exp()


def phi(n):
    return sum(1 for a in range(1, n + 1) if __import__("math").gcd(a, n) == 1)


def Cplet(G):  # Z_{C(G)} = sum_d phi(d)/d * (-log(1 - psi_d Z_G))
    acc = S()
    for d in range(1, D + 1):
        acc = acc + G.psi(d).log1m() * Q(phi(d), d)
    return acc


ZE_x = Eplet(x(1))
ZE_y = Eplet(y(1))

# ---------------------------------------------------------------- permutations and cycle types


def cyc_type(p):
    n, seen, t = len(p), set(), Counter()
    for i in range(n):
        if i not in seen:
            j, l = i, 0
            while j not in seen:
                seen.add(j)
                j = p[j]
                l += 1
            t[l] += 1
    return t


def rep_perm(lam):  # a permutation with cycle type lam (Counter length->mult)
    p, i = [], 0
    for l in sorted(lam):
        for _ in range(lam[l]):
            p += [i + (j + 1) % l for j in range(l)]
            i += l
    return tuple(p)


def partitions(n, m=None):
    m = n if m is None else m
    if n == 0:
        yield Counter()
        return
    for f in range(min(n, m), 0, -1):
        for r in partitions(n - f, f):
            c = Counter(r)
            c[f] += 1
            yield c


def zlam(lam):
    z = 1
    for l, m in lam.items():
        z *= l ** m * factorial(m)
    return z


def mono(lam, mu):
    e = [0] * (2 * D)
    for l, m in lam.items():
        e[l - 1] = m
    for l, m in mu.items():
        e[D + l - 1] = m
    return tuple(e)


def inv(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def check_Z(name, structs, transport, Z, nmax, kmax, total=None):
    """compare |Fix F[sigma,tau]| with z_lam z_mu [x^lam y^mu] Z, for all cycle types with n<=nmax, k<=kmax."""
    for n in range(nmax + 1):
        for k in range(kmax + 1):
            if total is not None and n + k > total:
                continue
            ss = structs(n, k)
            for lam in partitions(n):
                for mu in partitions(k):
                    sg, tg = rep_perm(lam), rep_perm(mu)
                    fix = sum(1 for s in ss if transport(s, sg, tg) == s)
                    pred = Z.d.get(mono(lam, mu), Q(0)) * zlam(lam) * zlam(mu)
                    check(fix == pred, f"{name} Fix[{dict(lam)},{dict(mu)}] n={n} k={k}: {fix} vs {pred}")


def orbits(ss, group, transport):
    ss = set(ss)
    seen, cnt = set(), 0
    for s in ss:
        if s in seen:
            continue
        cnt += 1
        stack = [s]
        seen.add(s)
        while stack:
            t = stack.pop()
            for (sg, tg) in group:
                u = transport(t, sg, tg)
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
    return cnt


def gens(n, k, which="both"):
    g = []
    idn, idk = tuple(range(n)), tuple(range(k))
    if which in ("both", "x") and n >= 2:
        g += [(tuple([1, 0] + list(range(2, n))), idk), (tuple(list(range(1, n)) + [0]), idk)]
    if which in ("both", "y") and k >= 2:
        g += [(idn, tuple([1, 0] + list(range(2, k)))), (idn, tuple(list(range(1, k)) + [0]))]
    return g


# ================================================================ 1. functions, injections, surjections, bijections (Ex 3.14)
def funcs(n, k):
    return [f for f in product(range(k), repeat=n)]


def tr_f(f, s, t):  # Phi[s,t](f) = t o f o s^{-1}
    si = inv(s)
    return tuple(t[f[si[u]]] for u in range(len(f)))


INJ = lambda n, k: [f for f in funcs(n, k) if len(set(f)) == n]
SUR = lambda n, k: [f for f in funcs(n, k) if len(set(f)) == k]
BIJ = lambda n, k: [f for f in funcs(n, k) if len(set(f)) == n == k]

print("§1 functions and their subspecies")
ZPhi = Eplet(y(1) * ZE_x)
ZInj = Eplet(y(1) * (1 + x(1)))
ZSur = Eplet(y(1) * (ZE_x - 1))
ZBij = Eplet(x(1) * y(1))
for name, sp, Z in [("Phi", funcs, ZPhi), ("Inj", INJ, ZInj), ("Sur", SUR, ZSur), ("Bij", BIJ, ZBij)]:
    check_Z(name, sp, tr_f, Z, 4, 4)
# printed form of Z_Phi (Ex 3.14 c ii): exp(sum_n y_n/n * exp(sum_m x_{nm}/m))
pr = S()
for n in range(1, D + 1):
    inner = S()
    for m in range(1, D + 1):
        inner = inner + x(n * m) * Q(1, m)
    pr = pr + y(n) * Q(1, n) * inner.exp()
check(pr.exp().d == ZPhi.d, "Z_Phi printed form")


# type series: orbit counts vs coefficients of the predicted products
def coef_xy(f, n, k):  # f: dict (n,k)->Fraction from a function of bivariate
    return f.get((n, k), 0)


def biv_mul(a, b, N):
    c = {}
    for (i, j), u in a.items():
        for (p, q), v in b.items():
            if i + p <= N and j + q <= N:
                c[(i + p, j + q)] = c.get((i + p, j + q), 0) + u * v
    return c


def biv_geom(mono_nk, N, sign=1):  # 1/(1 - x^n y^k)
    n, k = mono_nk
    d = {}
    m = 0
    while m * max(n, k, 1) <= N and (n, k) != (0, 0):
        if m * n <= N and m * k <= N:
            d[(m * n, m * k)] = Q(1)
        m += 1
    return d


def biv_prod(factors, N):
    r = {(0, 0): Q(1)}
    for f in factors:
        r = biv_mul(r, f, N)
    return r


N4 = 4
PhiT = biv_prod([biv_geom((m, 1), N4) for m in range(0, N4 + 1)], N4)
InjT = biv_prod([biv_geom((0, 1), N4), biv_geom((1, 1), N4)], N4)
SurT = biv_prod([biv_geom((m, 1), N4) for m in range(1, N4 + 1)], N4)
BijT = biv_geom((1, 1), N4)
for name, sp, T in [("Phi", funcs, PhiT), ("Inj", INJ, InjT), ("Sur", SUR, SurT), ("Bij", BIJ, BijT)]:
    for n in range(N4 + 1):
        for k in range(N4 + 1):
            o = orbits(sp(n, k), gens(n, k), tr_f)
            check(o == coef_xy(T, n, k), f"{name} types n={n} k={k}: {o} vs {coef_xy(T, n, k)}")
# labelled counts k^n, falling factorial, k! S(n,k), [n=k] n!
for n in range(6):
    for k in range(6):
        check(len(funcs(n, k)) == k ** n, "Phi count")
        check(len(INJ(n, k)) == (factorial(k) // factorial(k - n) if n <= k else 0), "Inj count")

# Phi_R = E(R(X) Y) for R = C (cycles) and R = L (lists): cycle index vs brute force via fibre structures


def phiR_structs(Rstructs):
    def sp(n, k):
        out = []
        for f in funcs(n, k):
            fibres = [tuple(u for u in range(n) if f[u] == v) for v in range(k)]
            for choice in product(*[Rstructs(fb) for fb in fibres]):
                out.append((f, choice))
        return out
    return sp


def L_on(fb):
    return list(permutations(fb))


def C_on(fb):
    if not fb:
        return []
    m = min(fb)
    rest = [u for u in fb if u != m]
    return [(m,) + p for p in permutations(rest)]


def canon_cycle(c):
    if not c:
        return c
    i = c.index(min(c))
    return c[i:] + c[:i]


def tr_phiR(kind):
    def tr(s, sg, tg):
        f, choice = s
        f2 = tr_f(f, sg, tg)
        new = [None] * len(choice)
        for v, st in enumerate(choice):
            img = tuple(sg[u] for u in st)
            new[tg[v]] = canon_cycle(img) if kind == "C" else img
        return (f2, tuple(new))
    return tr


ZL = (x(1)).inv1m()
ZC = Cplet(x(1))
check_Z("Phi_L", phiR_structs(L_on), tr_phiR("L"), Eplet(y(1) * ZL), 3, 3)
check_Z("Phi_C", phiR_structs(C_on), tr_phiR("C"), Eplet(y(1) * ZC), 3, 3)


# explicit bijections of Ex 3.14 b; naturality: map(transport) == transport(map)
def all_bij(n, k):
    for sg in permutations(range(n)):
        for tg in permutations(range(k)):
            yield sg, tg


STAR = "*"


def ext(f, n):  # structures on U + {*}: we encode * as index n
    return f


def bij_check(name, dom, cod, fwd, tr_dom, tr_cod, nmax, kmax):
    for n in range(nmax + 1):
        for k in range(kmax + 1):
            A = dom(n, k)
            B = cod(n, k)
            img = [fwd(a, n, k) for a in A]
            check(len(set(img)) == len(A) and set(img) == set(B), f"{name} bijective n={n} k={k}")
            for sg, tg in all_bij(n, k):
                for a in A:
                    if fwd(tr_dom(a, sg, tg, n, k), n, k) != tr_cod(fwd(a, n, k), sg, tg, n, k):
                        check(False, f"{name} natural n={n} k={k}")
                        break
            NCHK[0] += 1


def sg_star(sg, n):  # extend sigma on [n] to [n]+{*} with * = index n fixed
    return tuple(sg) + (n,)


# (i) dX Phi = Y dY Phi : Phi[U+*,V] -> {(f, v)}
bij_check("3.14b(i)", lambda n, k: funcs(n + 1, k), lambda n, k: [(f, v) for f in funcs(n, k) for v in range(k)],
          lambda g, n, k: (g[:n], g[n]),
          lambda g, sg, tg, n, k: tr_f(g, sg_star(sg, n), tg),
          lambda b, sg, tg, n, k: (tr_f(b[0], sg, tg), tg[b[1]]), 3, 3)


# (ii) (1+X) dX Inj = Y dY Inj : codomain encoded on the Inj side; we map the pointed side to the left side
def inj_left(n, k):  # Inj[U+*,V] (tag 0)  +  sum_{u in U} Inj[U-u+*, V] (tag 1, u, g with g[u] := image of *)
    out = [(0, g) for g in INJ(n + 1, k)]
    for u in range(n):
        for g in INJ(n, k):  # g defined on U where position u stands for *
            out.append((1, u, g))
    return out


def inj_fwd(b, n, k):  # (f, v) -> left
    f, v = b
    if v not in f:
        return (0, f + (v,))
    u = f.index(v)
    return (1, u, f)  # same table: u is now X-point, * takes value v = f[u]


def tr_inj_left(a, sg, tg, n, k):
    if a[0] == 0:
        return (0, tr_f(a[1], sg_star(sg, n), tg))
    _, u, g = a
    return (1, sg[u], tr_f(g, sg, tg))


bij_check("3.14b(ii)", lambda n, k: [(f, v) for f in INJ(n, k) for v in range(k)], inj_left, inj_fwd,
          lambda b, sg, tg, n, k: (tr_f(b[0], sg, tg), tg[b[1]]), tr_inj_left, 3, 4)


# (iii) dX Sur = Y Sur + Y dY Sur
def sur_right(n, k):
    out = []
    for v in range(k):  # Y.Sur: v plus a surjection U -> V - v (encoded as function into V avoiding v, onto V-v)
        for f in funcs(n, k):
            if v not in f and set(f) == set(range(k)) - {v}:
                out.append((0, v, f))
    for f in SUR(n, k):
        for v in range(k):
            out.append((1, v, f))
    return out


def sur_fwd(g, n, k):
    v = g[n]
    f = g[:n]
    return (0, v, f) if v not in f else (1, v, f)


bij_check("3.14b(iii)", lambda n, k: SUR(n + 1, k), sur_right, sur_fwd,
          lambda g, sg, tg, n, k: tr_f(g, sg_star(sg, n), tg),
          lambda b, sg, tg, n, k: (b[0], tg[b[1]], tr_f(b[2], sg, tg)), 3, 3)
# (iv) dX Bij = Y Bij, dY Bij = X Bij, Bij(X,Y) = Bij(Y,X)
bij_check("3.14b(iv)a", lambda n, k: BIJ(n + 1, k), lambda n, k: [(v, f) for v in range(k) for f in funcs(n, k)
                                                                  if v not in f and len(set(f)) == n == k - 1],
          lambda g, n, k: (g[n], g[:n]),
          lambda g, sg, tg, n, k: tr_f(g, sg_star(sg, n), tg),
          lambda b, sg, tg, n, k: (tg[b[0]], tr_f(b[1], sg, tg)), 3, 4)
for n in range(5):
    A = BIJ(n, n)
    check(sorted(inv(f) for f in A) == sorted(BIJ(n, n)), "3.14b(v) inverse")
    for sg, tg in all_bij(n, n):
        for f in A[:6]:
            check(inv(tr_f(f, sg, tg)) == tr_f(inv(f), tg, sg), "3.14b(v) natural")

# ================================================================ 2. alternating octopuses (Ex 3.15)
print("§2 alternating octopuses")


def octopuses(elems):
    """cycles of nonempty lists on elems; canonical: tuple of tentacles rotated so that min tentacle first."""
    out = set()
    m = len(elems)
    if m == 0:
        return out
    for p in permutations(elems):
        for cuts in product([0, 1], repeat=m - 1):
            tent, cur = [], [p[0]]
            for i in range(1, m):
                if cuts[i - 1]:
                    tent.append(tuple(cur))
                    cur = [p[i]]
                else:
                    cur.append(p[i])
            tent.append(tuple(cur))
            out.add(canon_cycle(tuple(tent)))
    return out


def sort_of(e):
    return e[0]


def alternating(o, one_tentacle_ok):
    for t in o:
        for a, b in zip(t, t[1:]):
            if sort_of(a) == sort_of(b):
                return False
    r = len(o)
    if r == 1:
        return one_tentacle_ok
    for i in range(r):
        if sort_of(o[i][0]) == sort_of(o[(i + 1) % r][0]):
            return False
    return True


def oct_structs(conv):
    cache = {}

    def sp(n, k):
        if (n, k) not in cache:
            el = [("x", i) for i in range(n)] + [("y", j) for j in range(k)]
            cache[(n, k)] = [o for o in octopuses(el) if alternating(o, conv)]
        return cache[(n, k)]
    return sp


def tr_oct(o, sg, tg):
    f = lambda e: ("x", sg[e[1]]) if e[0] == "x" else ("y", tg[e[1]])
    return canon_cycle(tuple(tuple(f(e) for e in t) for t in o))


A_ = x(1) * (1 + y(1)) * (x(1) * y(1)).inv1m()
B_ = y(1) * (1 + x(1)) * (x(1) * y(1)).inv1m()
ZOct = Cplet(A_ * B_)
octS, octS1 = oct_structs(False), oct_structs(True)
check_Z("Oct_alt", octS, tr_oct, ZOct, 3, 3, total=6)
# EGF b i: log((1-xy)^2/(1-xy(3+x+y))) labelled counts; and the one-tentacle convention defect
first_defect = None
for n in range(4):
    for k in range(4):
        if n + k > 6:
            continue
        c = len(octS(n, k))
        pred = ZOct.d.get(mono(Counter({1: n}) if n else Counter(), Counter({1: k}) if k else Counter()), Q(0)) * factorial(n) * factorial(k)
        check(c == pred, f"Oct_alt labelled n={n} k={k}")
        extra = set(octS1(n, k)) - set(octS(n, k))
        check(all(len(o) == 1 for o in extra), "loose convention adds only one-tentacle octopuses")
        # one-tentacle alternating octopuses = alternating lists up to nothing: count them
        if extra and first_defect is None:
            first_defect = (n, k, len(extra))
print("  one-tentacle convention: first (n, k, extra structures)", first_defect)
check(first_defect == (0, 1, 1), "first defect: the single Y-point octopus")
# the printed closed forms (b i-iii) agree with Z_{C(A.B)}: compare -log(1-ab) with log((1-xy)^2/(1-xy(3+x+y)))
lhs = (A_ * B_).log1m()
rhs = (x(1) * y(1) * (3 + x(1) + y(1))).log1m() - (x(1) * y(1)).log1m() * 2
check(lhs.d == rhs.d, "Oct_alt closed form b i")

# ================================================================ 3. mixed permutations (Ex 3.16)
print("§3 mixed permutations")


def perms2(n, k):
    return list(permutations(range(n + k)))


def tr_perm2(n):
    def tr(p, sg, tg):
        m = len(p)
        full = tuple(sg) + tuple(n + t for t in tg)
        fi = inv(full)
        return tuple(full[p[fi[i]]] for i in range(m))
    return tr


def mix_structs(n, k):
    out = []
    for p in perms2(n, k):
        good = True
        seen = set()
        for i in range(n + k):
            if i in seen:
                continue
            cyc, j = [], i
            while j not in seen:
                seen.add(j)
                cyc.append(j)
                j = p[j]
            if all(c < n for c in cyc) or all(c >= n for c in cyc):
                good = False
                break
        if good:
            out.append(p)
    return out


cache_tr = {}


def tr_mix(p, sg, tg):
    return tr_perm2(len(sg))(p, sg, tg)


ZS = lambda v: (v).inv1m()  # only for psi-free use below
logZmix = S()
for nn in range(1, D + 1):
    logZmix = logZmix + (x(nn) + y(nn)).log1m() - x(nn).log1m() - y(nn).log1m()
ZSmix = logZmix.exp()
check_Z("S_mix", mix_structs, tr_mix, ZSmix, 3, 3, total=6)
# S(X)S(Y)S_mix(X,Y) = S(X+Y): explicit split and labelled count
for n in range(4):
    for k in range(4):
        tot = 0
        for a in range(n + 1):
            for b in range(k + 1):
                tot += comb(n, a) * comb(k, b) * factorial(a) * factorial(b) * len(mix_structs(n - a, k - b))
        check(tot == factorial(n + k), f"3.16a count n={n} k={k}")

# ================================================================ 4. graphs and multigraphs with labelled edges (Ex 3.17)
print("§4 graphs with labelled edges")


def mch(N, k):  # multisets of size k from N
    return 1 if k == 0 else (comb(N + k - 1, k) if N > 0 else 0)


def pairs(n):
    return list(combinations(range(n), 2))


def gamma(n, k, mult=False):
    P = pairs(n)
    return [f for f in product(range(len(P)), repeat=k) if mult or len(set(f)) == k]


def tr_gamma(n):
    P = pairs(n)
    idx = {p: i for i, p in enumerate(P)}

    def tr(f, sg, tg):
        ti = inv(tg)
        out = []
        for e in range(len(f)):
            a, b = P[f[ti[e]]]
            out.append(idx[tuple(sorted((sg[a], sg[b])))])
        return tuple(out)
    return tr


for n in range(5):
    N = comb(n, 2)
    for k in range(4):
        G = gamma(n, k)
        Gm = gamma(n, k, True)
        check(len(G) == comb(N, k) * factorial(k), "Gamma count")
        check(len(Gm) == N ** k, "Gamma_mult count")
        # t_Y orbits: simple graphs with k edges / multisets of k pairs
        og = orbits(G, gens(n, k, "y"), tr_gamma(n))
        om = orbits(Gm, gens(n, k, "y"), tr_gamma(n))
        check(og == comb(N, k), "t_Y Gamma = simple graphs, a i")
        check(om == mch(N, k), "t_Y Gamma_mult, a iii")
        # Y-freeness of Gamma: no tau != id fixes a structure (so Gamma(x,y) = t_{Y;y}Gamma(x))
        if k <= 3 and n <= 4:
            free = all(tr_gamma(n)(f, tuple(range(n)), tg) != f for f in G for tg in permutations(range(k)) if tg != tuple(range(k)))
            check(free, "Gamma is Y-free")
# Gamma_R for R = L: fibre-ordered multigraphs, count = sum over functions of prod fibre!, predicted k! C(N+k-1,k)
for n in range(5):
    N = comb(n, 2)
    for k in range(4):
        c = sum(eval("*".join(["1"] + [str(factorial(m)) for m in Counter(f).values()])) for f in gamma(n, k, True))
        check(c == factorial(k) * mch(N, k), "Gamma_L count (c) with R = L")

# ================================================================ 5. tri-chromatic graphs (Ex 3.23)
print("§5 tri-chromatic graphs")


def gchro_count(a, b, c):
    cols = [0] * a + [1] * b + [2] * c
    m = a + b + c
    allowed = [(i, j) for i, j in combinations(range(m), 2) if cols[i] != cols[j]]
    return 2 ** len(allowed)


check(gchro_count(1, 1, 0) == 2 and gchro_count(2, 0, 0) == 1, "3.23 witness: g(1,1,0)=2, g(2,0,0)=1")
check(gchro_count(0, 0, 0) == 1 and gchro_count(1, 0, 0) == 1, "3.23 boundary")

# ================================================================ 6. C(X+Y) = C(X) + C(Y L(X)) (Ex 3.24)
print("§6 cycles on two sorts")


def cycles_on(el):
    if not el:
        return []
    m = min(el)
    rest = [e for e in el if e != m]
    return [(m,) + p for p in permutations(rest)]


def cxy(n, k):
    return cycles_on([("x", i) for i in range(n)] + [("y", j) for j in range(k)])


def tr_c(c, sg, tg):
    f = lambda e: ("x", sg[e[1]]) if e[0] == "x" else ("y", tg[e[1]])
    return canon_cycle(tuple(f(e) for e in c))


def chains(c):  # cut a cycle containing some y into y-headed chains; return canonical cycle of chains
    i = next(i for i, e in enumerate(c) if e[0] == "y")
    c = c[i:] + c[:i]
    out, cur = [], [c[0]]
    for e in c[1:]:
        if e[0] == "y":
            out.append(tuple(cur))
            cur = [e]
        else:
            cur.append(e)
    out.append(tuple(cur))
    return canon_cycle(tuple(out))


def unchain(ch):
    return canon_cycle(tuple(e for t in ch for e in t))


def fwd_c(c, n, k):
    return ("CX", c) if all(e[0] == "x" for e in c) else ("CYL", chains(c))


def tr_cright(r, sg, tg, n, k):
    f = lambda e: ("x", sg[e[1]]) if e[0] == "x" else ("y", tg[e[1]])
    if r[0] == "CX":
        return ("CX", canon_cycle(tuple(f(e) for e in r[1])))
    return ("CYL", canon_cycle(tuple(tuple(f(e) for e in t) for t in r[1])))


for n in range(5):
    for k in range(5):
        if n + k > 6 or n + k == 0:
            continue
        A = cxy(n, k)
        img = [fwd_c(c, n, k) for c in A]
        check(len(set(img)) == len(A), f"3.24 injective n={n} k={k}")
        check(all(unchain(r[1]) == c for c, r in zip(A, img) if r[0] == "CYL"), "3.24 inverse")
        for r in img:  # image lands in C(X) + C(Y.L(X)): each chain = one y then only x's
            if r[0] == "CYL":
                check(all(t[0][0] == "y" and all(e[0] == "x" for e in t[1:]) for t in r[1]), "3.24 chain shape")
        if n + k <= 5:
            bad = 0
            for sg, tg in all_bij(n, k):
                for c in A:
                    if fwd_c(tr_c(c, sg, tg), n, k) != tr_cright(fwd_c(c, n, k), sg, tg, n, k):
                        bad += 1
            check(bad == 0, f"3.24 natural n={n} k={k}")
# the three series identities
ZCxy = Cplet(x(1) + y(1))
ZCx = Cplet(x(1))
ZCyl = Cplet(y(1) * x(1).inv1m())
check(ZCxy.d == (ZCx + ZCyl).d, "3.24 cycle index identity")
check_Z("C(X+Y)", cxy, tr_c, ZCxy, 3, 3, total=6)

# ================================================================ 7. surjections, Touchard, Dobinski (Ex 3.25)
print("§7 surjections, Touchard, Dobinski")


def stirling2(n, k):
    if n == k == 0:
        return 1
    if n == 0 or k == 0:
        return 0
    return k * stirling2(n - 1, k) + stirling2(n - 1, k - 1)


for n in range(6):
    for k in range(5):
        s = len(SUR(n, k))
        check(s == factorial(k) * stirling2(n, k), "S(n,k) = |Sur[n,k]|/k!")
        check(orbits(SUR(n, k), gens(n, k, "y"), tr_f) == stirling2(n, k), "t_Y Sur = Par_v")
        # Y-freeness of Sur
        if n <= 4 and k <= 3:
            check(all(tr_f(f, tuple(range(n)), tg) != f for f in SUR(n, k) for tg in permutations(range(k)) if tg != tuple(range(k))), "Sur Y-free")
        # Phi = Sur . E(Y): f -> (f onto image, unused) ; count k^n = sum_j C(k,j)|Sur[n,j]|
        check(k ** n == sum(comb(k, j) * len(SUR(n, j)) for j in range(k + 1)), "Phi = Sur.E(Y) count")


def bell(n):
    return sum(stirling2(n, k) for k in range(n + 1))


# Dobinski: sum_k k^n/k! = e B_n ; compare partial sums to 80 terms with exact rationals
e80 = sum(Q(1, factorial(j)) for j in range(80))
for n in range(11):
    lhs = sum(Q(k ** n, factorial(k)) for k in range(80))
    check(abs(lhs - e80 * bell(n)) < Q(1, 10 ** 30), f"Dobinski n={n}")

# ================================================================ 8. t_Y S for S(X+Y) (Ex 3.26)
print("§8 types of permutations according to Y")
# predicted: (t_{Y;y}S)(x) = (1-y)/(1-x-y) prod_j 1/(1-y^j); types: prod_j 1/(1-x^j-y^j); Z = prod_j 1/(1-x_j-y^j)
for n in range(4):
    for k in range(4):
        if n + k > 6:
            continue
        P = perms2(n, k)
        tr = tr_perm2(n)
        ylab = orbits(P, gens(n, k, "y"), tr)
        # coefficient of x^n y^k in (1-y)/(1-x-y) * prod 1/(1-y^j)  ->  n! * coef
        # (1-y)/(1-x-y) = sum_{a,b} C(a+b,a) x^a y^b (1-y)
        def c1(a, b):
            return comb(a + b, a) - (comb(a + b - 1, a) if b >= 1 else 0)
        pp = [0] * (k + 1)  # partition numbers
        for b in range(k + 1):
            pp[b] = sum(1 for _ in partitions(b))
        pred = factorial(n) * sum(c1(n, b) * pp[k - b] for b in range(k + 1))
        check(ylab == pred, f"t_Y S labelled n={n} k={k}: {ylab} vs {pred}")
        tt = orbits(P, gens(n, k), tr)
        # types of S(X+Y): coefficient of x^n y^k in prod 1/(1-x^j-y^j)
        # Z_{S(X+Y)} at x_i = x^i, y_i = y^i equals number of bicoloured multisets of cycles
        # count: pairs of partitions? use generating product directly
        prodser = {(0, 0): 1}
        for j in range(1, n + k + 1):
            # 1/(1 - x^j - y^j) = sum_m (x^j + y^j)^m
            fac = {}
            for m in range(0, (n + k) // j + 1):
                for a in range(m + 1):
                    key = (j * a, j * (m - a))
                    if key[0] <= n and key[1] <= k:
                        fac[key] = fac.get(key, 0) + comb(m, a)
            new = {}
            for (a, b), u in prodser.items():
                for (c, d), v in fac.items():
                    if a + c <= n and b + d <= k:
                        new[(a + c, b + d)] = new.get((a + c, b + d), 0) + u * v
            prodser = new
        check(tt == prodser.get((n, k), 0), f"S(X+Y) types n={n} k={k}")

# Z_{t_Y S}: |Fix t_Y S[sigma]| (S_k-orbits fixed by sigma) vs z_lam [x^lam y^k] prod_j 1/(1-x_j-y^j)
for n in range(4):
    for k in range(4):
        if n + k > 5:
            continue
        P = perms2(n, k)
        tr = tr_perm2(n)
        idn = tuple(range(n))
        orb_of = {}
        reps = []
        for p in P:
            if p in orb_of:
                continue
            reps.append(p)
            for tg in permutations(range(k)):
                orb_of[tr(p, idn, tg)] = len(reps) - 1
        for lam in partitions(n):
            sg = rep_perm(lam)
            fixed = sum(1 for i, p in enumerate(reps) if orb_of[tr(p, sg, tuple(range(k)))] == i)
            # predicted coefficient: expand prod_j 1/(1 - x_j - y^j) ; coefficient of x^lam y^k
            # = sum over ways: for each j, (x_j + y^j)^{m_j} with exactly lam_j x_j's, total y-degree k
            # choose m_j - lam_j = number of y^j factors c_j with sum j c_j = k
            def rec(j, rem, acc):
                if j > max(n, k, 1):
                    return acc if rem == 0 else 0
                s = 0
                for c in range(0, rem // j + 1):
                    a = lam.get(j, 0)
                    s += rec(j + 1, rem - j * c, acc * comb(a + c, a))
                return s
            tot = rec(1, k, 1)
            pred = tot * zlam(lam)  # z_lam times the coefficient of x^lam y^k
            check(fixed == pred, f"Z_tYS Fix lam={dict(lam)} k={k}: {fixed} vs {pred}")

# ================================================================ 9. B(X,T) and polynomiality (Ex 3.27)
print("§9 rooted trees with internal and leaf sorts")
NB = 7


def egf_mul(a, b):
    c = {}
    for (i, j), u in a.items():
        for (p, q), v in b.items():
            if i + p <= NB and j + q <= NB:
                c[(i + p, j + q)] = c.get((i + p, j + q), 0) + u * v
    return c


def egf_pow(a, m):
    r = {(0, 0): Q(1)}
    for _ in range(m):
        r = egf_mul(r, a)
    return r


def solve(lo, hi):  # B = T + X * sum_{j=lo}^{hi} B^j / j!
    Bs = {}
    for _ in range(2 * NB + 2):
        acc = {}
        for j in range(lo, min(hi, 2 * NB) + 1):
            pw = egf_pow(Bs, j)
            for key, v in pw.items():
                acc[key] = acc.get(key, 0) + v / factorial(j)
        new = {(0, 1): Q(1)}
        for (i, jj), v in acc.items():
            if i + 1 <= NB:
                new[(i + 1, jj)] = new.get((i + 1, jj), 0) + v
        Bs = {k: v for k, v in new.items() if v != 0}
    return {k: v * factorial(k[0]) * factorial(k[1]) for k, v in Bs.items()}


Bfull = solve(1, 99)


# brute force B on small sets: parent functions
def brute_B(n, k):
    nodes = list(range(n + k))  # 0..n-1 internal (X), n.. leaves (T)
    cnt = 0
    for par in product(range(-1, n + k), repeat=n + k):
        if sum(1 for p in par if p == -1) != 1 or any(par[i] == i for i in nodes):
            continue
        ok = True
        for i in nodes:  # acyclic: walk up
            j, steps = i, 0
            while par[j] != -1 and steps <= n + k:
                j = par[j]
                steps += 1
            if par[j] != -1:
                ok = False
                break
        if not ok:
            continue
        haschild = [False] * (n + k)
        for i in nodes:
            if par[i] != -1:
                haschild[par[i]] = True
        if all(haschild[i] == (i < n) for i in nodes):
            cnt += 1
    return cnt


for n in range(4):
    for k in range(4):
        if n + k <= 5:
            check(brute_B(n, k) == Bfull.get((n, k), 0), f"B recursion vs brute n={n} k={k}")
supp = sorted(kk for kk, v in Bfull.items() if v)
check(all(Bfull.get((n, 1), 0) > 0 for n in range(NB + 1)), "B not polynomial in X (k=1, all n<=7)")
check(all(Bfull.get((1, k), 0) > 0 for k in range(1, NB + 1)), "B not polynomial in T (n=1, all k)")
for kk in range(1, 4):
    F = solve(1, kk)
    G = solve(2, kk)
    for n in range(NB + 1):
        for k in range(NB + 1):
            if F.get((n, k), 0):
                check(k <= (kk - 1) * n + 1, f"F_{kk} leaf bound")
            if G.get((n, k), 0):
                check(k <= (kk - 1) * n + 1 and (n <= k - 1), f"G_{kk} bounds n={n} k={k}")
    check(all(F.get((n, 1), 0) > 0 for n in range(NB + 1)), f"F_{kk} not polynomial in X")
    if kk >= 2:
        check(G.get((1, 2), 0) > 0, f"G_{kk} nonempty")
print("  B labelled counts (n internal, k leaves), n,k<=4:",
      {kk: int(v) for kk, v in sorted(Bfull.items()) if kk[0] <= 4 and kk[1] <= 4})


# ================================================================ 10. reading checks
print("§10 Y-freeness, functorial-composition reading, degree reading")


def yfree(sp, tr, n, k):
    idn = tuple(range(n))
    return all(tr(f, idn, tg) != f for f in sp(n, k) for tg in permutations(range(k)) if tg != tuple(range(k)))


def tY_equals_labelled(sp, tr, n, k):  # orbit count of S_k times k! equals |F[n,k]|
    return orbits(sp(n, k), gens(n, k, "y"), tr) * factorial(k) == len(sp(n, k))


for name, sp, tr in [("Phi", funcs, tr_f), ("Inj", INJ, tr_f), ("Sur", SUR, tr_f), ("Bij", BIJ, tr_f),
                     ("S(X+Y)", perms2, None)]:
    for n in range(4):
        for k in range(4):
            if name == "S(X+Y)":
                tr = tr_perm2(n)
            fr = yfree(sp, tr, n, k)
            check(fr == tY_equals_labelled(sp, tr, n, k), f"Y-free iff t_Y count = labelled/k!: {name} n={n} k={k}")
# expected: Bij, Sur free everywhere; Phi, Inj, S(X+Y) not free somewhere
check(not yfree(funcs, tr_f, 0, 2) and not yfree(INJ, tr_f, 0, 2) and not yfree(perms2, tr_perm2(0), 0, 2), "Phi, Inj, S(X+Y) not Y-free at (0,2)")
check(all(yfree(BIJ, tr_f, n, k) and yfree(SUR, tr_f, n, k) for n in range(4) for k in range(4)), "Bij, Sur Y-free n,k<=3")


# Ex 3.17 b: Inj box (G1, G2) with G1[U,V], G2[U,V] two-sort species.
def eps_strict(n, k):  # eps(Y) = Y.E(Y) by substitution: structures only when U empty; eps[V] = V
    return list(range(k)) if n == 0 else []


def p2_strict(n, k):  # p2(X) by substitution: structures only when V empty
    return pairs(n) if k == 0 else []


def eps_cyl(n, k):  # E(X).eps(Y): ignore the X-sort
    return list(range(k))


def p2_cyl(n, k):  # p2(X).E(Y): ignore the Y-sort
    return pairs(n)


def box_inj_count(G1, G2, n, k, mult=False):
    a, b = len(G1(n, k)), len(G2(n, k))
    if mult:
        return b ** a
    return factorial(b) // factorial(b - a) if a <= b else 0


for n in range(5):
    for k in range(4):
        check(box_inj_count(eps_cyl, p2_cyl, n, k) == len(gamma(n, k)), "Gamma = Inj box (E(X)eps(Y), p2(X)E(Y))")
        check(box_inj_count(eps_cyl, p2_cyl, n, k, True) == len(gamma(n, k, True)), "Gamma_mult = Phi box (cyl)")
strict_diff = [(n, k) for n in range(5) for k in range(4) if box_inj_count(eps_strict, p2_strict, n, k) != len(gamma(n, k))]
print("  strict-substitution reading of Ex 3.17 b differs from Gamma at", strict_diff[:6], "...")
check((0, 0) not in strict_diff and (1, 1) in strict_diff and (2, 2) in strict_diff, "strict reading fails (e.g. at (1,1): Gamma 0, strict 1; at (2,2))")


# Ex 3.27 b under the graph-degree reading: root fan-out <= k, other internal vertices fan-out <= k-1
def solve_graphdeg(kk):
    Nn = solve(1, kk - 1) if kk >= 2 else {(0, 1): Q(1)}
    Ne = {key: v / (factorial(key[0]) * factorial(key[1])) for key, v in Nn.items()}
    acc = {}
    for j in range(1, kk + 1):
        for key, v in egf_pow(Ne, j).items():
            acc[key] = acc.get(key, 0) + v / factorial(j)
    R = {(0, 1): Q(1)}
    for (i, jj), v in acc.items():
        if i + 1 <= NB:
            R[(i + 1, jj)] = R.get((i + 1, jj), 0) + v
    return {key: v * factorial(key[0]) * factorial(key[1]) for key, v in R.items() if v}


g1 = solve_graphdeg(1)
check(sorted(g1) == [(0, 1), (1, 1)], "graph-degree reading, k=1: only T + X.T, polynomial in X")
check(any(key[0] >= 3 and key[1] == 1 for key in solve_graphdeg(2)), "graph-degree reading, k=2: chains exist")



# Ex 3.27 c under the incident-edge reading: root has 2..k children, non-root internal vertices 1..k-1 children
def solve_graphdeg_c(kk):
    Nn = solve(1, kk - 1) if kk >= 2 else {(0, 1): Q(1)}
    Ne = {key: v / (factorial(key[0]) * factorial(key[1])) for key, v in Nn.items()}
    acc = {}
    for j in range(2, kk + 1):
        for key, v in egf_pow(Ne, j).items():
            acc[key] = acc.get(key, 0) + v / factorial(j)
    R = {(0, 1): Q(1)}
    for (i, jj), v in acc.items():
        if i + 1 <= NB:
            R[(i + 1, jj)] = R.get((i + 1, jj), 0) + v
    return {key: v * factorial(key[0]) * factorial(key[1]) for key, v in R.items() if v}


for kk in range(2, 5):
    gc = solve_graphdeg_c(kk)
    check(all(gc.get((n, 2), 0) > 0 for n in range(1, NB + 1)), f"incident-edge reading, 3.27 c fails for k={kk}: two leaves, every n")

print(f"{NCHK[0]} checks, {len(FAIL)} failures")
sys.exit(1 if FAIL else 0)
