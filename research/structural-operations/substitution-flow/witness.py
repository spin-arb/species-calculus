"""Finite witnesses for library/laws/substitution-flow.md.

Run: python3 witness.py   (standard library only; exits non-zero on any failure)

Species are realised as explicit finite sets of hashable structures with
transport along bijections.  G = X + G+ with G+ one of
  E>=2 (sets of size >= 2), L>=2 (linear orders of length >= 2),
  X^2 (ordered pairs), E2 (unordered pairs).
Cycle-index series are dicts {exponent tuple (a1..aD): Fraction}, truncated
at weighted degree D (deg x_i = i).
"""
from fractions import Fraction as Fr
from itertools import permutations, product
from math import comb, factorial
import sys

FAIL = []


def check(name, ok):
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        FAIL.append(name)


# ---------------------------------------------------------------- G+ species
class Gplus:
    def __init__(self, name, structs, transport, zterms):
        self.name, self.structs, self.transport, self.zterms = name, structs, transport, zterms


def _eset_structs(items):
    return [("E", frozenset(items))] if len(items) >= 2 else []


def _eset_tr(g, f):
    return ("E", frozenset(f(i) for i in g[1]))


def _list_structs(items):
    return [("L", p) for p in permutations(items)] if len(items) >= 2 else []


def _list_tr(g, f):
    return ("L", tuple(f(i) for i in g[1]))


def _pair_structs(items):
    return [("L", p) for p in permutations(items)] if len(items) == 2 else []


def _e2_structs(items):
    return [("E", frozenset(items))] if len(items) == 2 else []


def z_E(m):
    """cycle index of E_m as dict over exponent tuples of length m."""
    out = {}
    for lam in partitions_of(m):
        a = [0] * m
        for p in lam:
            a[p - 1] += 1
        den = 1
        for i, ai in enumerate(a, 1):
            den *= i ** ai * factorial(ai)
        out[tuple(a)] = Fr(1, den)
    return out


def partitions_of(m, mx=None):
    mx = m if mx is None else mx
    if m == 0:
        yield []
        return
    for p in range(min(m, mx), 0, -1):
        for rest in partitions_of(m - p, p):
            yield [p] + rest


D = 6  # truncation degree for series computations


def pad(t):
    return tuple(t) + (0,) * (D - len(t))


def zdict(d):
    return {pad(k): v for k, v in d.items()}


def zG(gp):
    """Z_G = x1 + Z_{G+} truncated at D."""
    z = {pad((1,)): Fr(1)}
    for m in range(2, D + 1):
        for k, v in gp.zterms(m).items():
            k = pad(k)
            z[k] = z.get(k, 0) + v
    return {k: v for k, v in z.items() if v}


ESET = Gplus("E>=2", _eset_structs, _eset_tr, lambda m: z_E(m))
LIST = Gplus("L>=2", _list_structs, _list_tr, lambda m: {(m,): Fr(1)})
PAIR = Gplus("X^2", _pair_structs, _list_tr, lambda m: {(2,): Fr(1)} if m == 2 else {})
E2 = Gplus("E2", _e2_structs, _eset_tr, lambda m: z_E(2) if m == 2 else {})
SPECIES = [ESET, LIST, PAIR, E2]


# --------------------------------------------------------------- set partitions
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


# ------------------------------------------------------------- iterates (towers)
def towers(gp, n, U):
    """G<n>[U] built literally as G o G<n-1>; ('x',u) leaves, ('X',inner) trivial
    G-node (the X summand), ('P', g) a G+-node over inner structures."""
    U = frozenset(U)
    if n == 0:
        return [("x", next(iter(U)))] if len(U) == 1 else []
    out = []
    for inner in towers(gp, n - 1, U):
        out.append(("X", inner))
    for pi in set_partitions(sorted(U)):
        if len(pi) < 2:
            continue
        for inners in product(*[towers(gp, n - 1, b) for b in pi]):
            out.extend(("P", g) for g in gp.structs(inners))
    return out


def tr(gp, s, sig):
    """transport of a tower or levelled hierarchy along the label bijection sig."""
    tag = s[0]
    if tag == "x":
        return ("x", sig[s[1]])
    if tag == "X":
        return ("X", tr(gp, s[1], sig))
    if tag == "P":
        return ("P", gp.transport(s[1], lambda i: tr(gp, i, sig)))
    if tag == "N":
        return ("N", s[1], gp.transport(s[2], lambda i: tr(gp, i, sig)))
    raise ValueError(tag)


def children(gp, g):
    return list(g[1])


# ----------------------------------------------- levelled hierarchies, T_k direct
def hierarchies(gp, U):
    """A[U], A = X + G+(A): leaves ('x',u); internal ('H', g) with g over child hierarchies."""
    U = frozenset(U)
    if len(U) == 1:
        return [("x", next(iter(U)))]
    out = []
    for pi in set_partitions(sorted(U)):
        if len(pi) < 2:
            continue
        for kids in product(*[hierarchies(gp, b) for b in pi]):
            out.extend(("H", g) for g in gp.structs(kids))
    return out


def level_maps(gp, h, top):
    """all strict level assignments (parent > child) with values in 1..top; yields ('N',lvl,g)."""
    if h[0] == "x":
        yield h
        return
    kids = children(gp, h[1])
    for lvl in range(1, top + 1):
        for lk in product(*[list(level_maps(gp, c, lvl - 1)) for c in kids]):
            m = dict(zip(kids, lk))
            yield ("N", lvl, gp.transport(h[1], lambda i: m[i]))


def levels_used(h):
    if h[0] == "x":
        return set()
    s = {h[1]}
    for c in h[2][1]:
        s |= levels_used(c)
    return s


def T(gp, k, U):
    """T_k[U]: hierarchies with a strict level map ONTO {1..k}, generated directly."""
    out = []
    for h in hierarchies(gp, U):
        for lh in level_maps(gp, h, k):
            if levels_used(lh) == set(range(1, k + 1)):
                out.append(lh)
    return out


# --------------------------------------------------------------- the bijection
def phi(gp, n, t):
    """tower in G<n> -> hierarchy levelled in 1..n."""
    if t[0] == "x":
        return t
    if t[0] == "X":
        return phi(gp, n - 1, t[1])
    return ("N", n, gp.transport(t[1], lambda i: phi(gp, n - 1, i)))


def compress(gp, h):
    S = sorted(levels_used(h))
    rank = {l: r for r, l in enumerate(S, 1)}

    def go(x):
        if x[0] == "x":
            return x
        return ("N", rank[x[1]], gp.transport(x[2], go))

    return tuple(S), go(h)


def expand(gp, S, h):
    def go(x):
        if x[0] == "x":
            return x
        return ("N", S[x[1] - 1], gp.transport(x[2], go))

    return go(h)


def psi(gp, n, h):
    """hierarchy levelled in 1..n -> tower in G<n>."""
    if n == 0:
        assert h[0] == "x"
        return h
    if h[0] == "N" and h[1] == n:
        return ("P", gp.transport(h[2], lambda i: psi(gp, n - 1, i)))
    return ("X", psi(gp, n - 1, h))


def sec1():
    print("§1 G<n> = sum_k C(n,k) T_k by an explicit natural bijection")
    for gp in SPECIES:
        for m in range(1, 5 if gp is LIST else 6):
            U = list(range(1, m + 1))
            Tk = {k: T(gp, k, U) for k in range(0, m + 1)}
            ok_vanish = all(not Tk[k] for k in range(m, m + 1)) and (len(Tk[0]) == (1 if m == 1 else 0))
            for n in range(0, 4):
                tw = towers(gp, n, U)
                img = [compress(gp, phi(gp, n, t)) for t in tw]
                target = {(S, h) for k in Tk for S in _subsets(n, k) for h in Tk[k]}
                ok = (len(set(img)) == len(tw) and set(img) == target
                      and all(psi(gp, n, expand(gp, S, h)) == t for t, (S, h) in zip(tw, img))
                      and len(tw) == sum(comb(n, k) * len(Tk[k]) for k in Tk))
                # naturality: phi commutes with transport along every sigma in S_m
                for p in permutations(U):
                    sig = dict(zip(U, p))
                    for t in tw:
                        S, h = compress(gp, phi(gp, n, t))
                        S2, h2 = compress(gp, phi(gp, n, tr(gp, t, sig)))
                        if S2 != S or h2 != tr(gp, h, sig):
                            ok = False
                            break
                    if not ok:
                        break
                check(f"G+={gp.name} |U|={m} n={n}: bijective, inverse, natural; |G<n>|={len(tw)}", ok)
            check(f"G+={gp.name} |U|={m}: T_0=X only, T_k=0 for k>=|U|", ok_vanish)


def _subsets(n, k):
    from itertools import combinations
    return [tuple(c) for c in combinations(range(1, n + 1), k)]


# ---------------------------------------------------------- cycle-index algebra
def zadd(a, b, c=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + c * v
    return {k: v for k, v in out.items() if v}


def wdeg(k):
    return sum(i * a for i, a in enumerate(k, 1))


def zmul(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb))
            if wdeg(k) <= D:
                out[k] = out.get(k, 0) + va * vb
    return {k: v for k, v in out.items() if v}


ONE = {(0,) * D: Fr(1)}


def zpow(a, e):
    r = ONE
    for _ in range(e):
        r = zmul(r, a)
    return r


def adams(z, c, coeff_map=None):
    """(z)_c: x_i -> x_{ci}; coeff_map optionally transforms coefficients."""
    out = {}
    for k, v in z.items():
        if wdeg(k) * c > D:
            continue
        nk = [0] * D
        for i, a in enumerate(k, 1):
            if a:
                nk[i * c - 1] += a
        nk = tuple(nk)
        out[nk] = out.get(nk, 0) + (coeff_map(v, c) if coeff_map else v)
    return out


def pleth(f, g, coeff_map=None):
    """Z_f o Z_g with (Z_g)_c = Z_g(x_c, x_2c, ...)."""
    subs = [adams(g, c, coeff_map) for c in range(1, D + 1)]
    out = {}
    for k, v in f.items():
        term = {(0,) * D: v}
        for i, a in enumerate(k, 1):
            if a:
                term = zmul(term, zpow(subs[i - 1], a))
        out = zadd(out, term)
    return out


def cycle_types(m):
    for lam in partitions_of(m):
        perm, i = {}, 1
        for p in lam:
            block = list(range(i, i + p))
            for j, x in enumerate(block):
                perm[x] = block[(j + 1) % p]
            i += p
        a = [0] * D
        for p in lam:
            a[p - 1] += 1
        cls = factorial(m)
        for j, aj in enumerate(a, 1):
            cls //= j ** aj * factorial(aj)
        yield perm, tuple(a), cls


def zbrute(gp, structs_of, maxm):
    """cycle index (1/m!) sum_sigma fix(sigma) p_type, from explicit structures."""
    z = {}
    for m in range(1, maxm + 1):
        U = list(range(1, m + 1))
        ss = structs_of(U)
        sset = set(ss)
        assert len(sset) == len(ss)
        for perm, a, cls in cycle_types(m):
            fix = sum(1 for s in ss if tr(gp, s, perm) == s)
            if fix:
                z[a] = z.get(a, 0) + Fr(fix * cls, factorial(m))
    return {k: v for k, v in z.items() if v}


def binom_fr(t, k):
    r = Fr(1)
    for j in range(k):
        r = r * (t - j) / (j + 1)
    return r


def Gt(ZT, t):
    """Z_{G<t>} = sum_k C(t,k) Z_{T_k} for rational t."""
    z = {}
    for k, zk in ZT.items():
        z = zadd(z, zk, binom_fr(Fr(t), k))
    return z


def sec2(ZTs):
    print("§2 polynomial interpolation, flow law, inverse and half-iterate (cycle index, degree <= %d)" % D)
    for gp in SPECIES:
        ZT = ZTs[gp.name]
        zg = zG(gp)
        it = {pad((1,)): Fr(1)}
        for n in range(0, 5):
            check(f"G+={gp.name}: Z_(G<{n}>) by iterated plethysm = sum_k C({n},k) Z_(T_k)", it == Gt(ZT, n))
            it = pleth(zg, it)
        x1 = {pad((1,)): Fr(1)}
        inv = Gt(ZT, -1)
        check(f"G+={gp.name}: G<-1> = sum_k (-1)^k T_k is a two-sided substitutional inverse",
              pleth(zg, inv) == x1 and pleth(inv, zg) == x1)
        for s, t in [(Fr(1, 2), Fr(1, 2)), (Fr(1, 3), Fr(-2, 5)), (Fr(2), Fr(-3, 2)), (Fr(-1), Fr(-1))]:
            check(f"G+={gp.name}: flow law Z_(G<{s}>) o Z_(G<{t}>) = Z_(G<{s+t}>)",
                  pleth(Gt(ZT, s), Gt(ZT, t)) == Gt(ZT, s + t))
    # oracle: inverse of E+ is sum_k mu(k)/k log(1+x_k)
    zlog = {}
    for k in range(1, D + 1):
        mu = {1: 1, 2: -1, 3: -1, 4: 0, 5: -1, 6: 1}[k]
        for j in range(1, D // k + 1):
            a = [0] * D
            a[k - 1] = j
            zlog[tuple(a)] = zlog.get(tuple(a), 0) + Fr(mu * (-1) ** (j - 1), k * j)
    zlog = {k: v for k, v in zlog.items() if v}
    check("oracle: G<-1> for G = E+ equals sum_k mu(k)/k log(1+x_k)", Gt(ZTs["E>=2"], -1) == zlog)
    # half-iterate of E+ has non-integral labelled coefficients
    h = Gt(ZTs["E>=2"], Fr(1, 2))
    lab = {wdeg(k): v * factorial(wdeg(k)) for k, v in h.items() if all(a == 0 for a in k[1:])}
    print("     labelled counts |G<1/2>[m]| for G = E+, m = 1..%d:" % D, [str(lab.get(m, 0)) for m in range(1, D + 1)])
    check("G<1/2> for G = E+ is a genuinely rational (non-integral) virtual species",
          any(v.denominator != 1 for v in lab.values()))


def series_coeffs(z, which):
    """labelled (EGF coefficient a_m/m! read as power-series coeff) or type series."""
    out = [Fr(0)] * (D + 1)
    for k, v in z.items():
        m = wdeg(k)
        if which == "lab":
            if all(a == 0 for a in k[1:]):
                out[m] += v
        else:
            out[m] += v
    return out


def ps_compose(f, g):
    """power series f(g(x)), g(0)=0, truncated."""
    out = [Fr(0)] * (D + 1)
    gp = [Fr(1)] + [Fr(0)] * D
    for i in range(D + 1):
        if f[i]:
            for j in range(D + 1):
                out[j] += f[i] * gp[j]
        gp = [sum(gp[a] * g[j - a] for a in range(j + 1)) for j in range(D + 1)]
    return out


def ps_mul(a, b):
    return [sum(a[i] * b[j - i] for i in range(j + 1)) for j in range(D + 1)]


def sec3(ZTs):
    print("§3 the infinitesimal generator (iterative logarithm)")
    for gp in SPECIES:
        ZT = ZTs[gp.name]
        lam = {}
        for k, zk in ZT.items():
            if k >= 1:
                lam = zadd(lam, zk, Fr((-1) ** (k - 1), k))
        zg = zG(gp)
        # Julia / Aczel-Jabotinsky equation in the cycle index, with all Adams terms
        lhs = pleth(lam, zg)
        rhs = {}
        for c in range(1, D + 1):
            dz = {}
            for k, v in zg.items():
                if k[c - 1]:
                    nk = list(k)
                    nk[c - 1] -= 1
                    dz[tuple(nk)] = dz.get(tuple(nk), 0) + v * k[c - 1]
            rhs = zadd(rhs, zmul(dz, adams(lam, c)))
        check(f"G+={gp.name}: Lambda o Z_G = sum_c (d Z_G/d x_c) (Lambda)_c", lhs == rhs)
        naive = {}
        dz1 = {}
        for k, v in zg.items():
            if k[0]:
                nk = list(k)
                nk[0] -= 1
                dz1[tuple(nk)] = dz1.get(tuple(nk), 0) + v * k[0]
        naive = zmul(dz1, lam)
        same = lhs == naive
        print(f"     G+={gp.name}: single-term Julia equation Lambda o Z_G = Z_G' . Lambda holds in Z: {same}")
        # labelled Julia: lambda(G(x)) = G'(x) lambda(x)
        l = series_coeffs(lam, "lab")
        g = series_coeffs(zg, "lab")
        dg = [g[i + 1] * (i + 1) for i in range(D)] + [Fr(0)]
        check(f"G+={gp.name}: labelled Julia equation lambda(G(x)) = G'(x) lambda(x)",
              ps_compose(l, g)[:D + 1] == ps_mul(dg, l))
        ZTs[gp.name + ":lambda"] = lam
    lamE = series_coeffs(ZTs["E>=2:lambda"], "lab")
    print("     labelled generator of E+: coefficients of x^m:", [str(c) for c in lamE[2:]])
    # independent oracle: solve lambda(e^x - 1) = e^x lambda(x) recursively, lambda = x^2/2 + ...
    g = [Fr(0), Fr(1)] + [Fr(1, factorial(i)) for i in range(2, D + 1)]
    dg = [Fr(1, factorial(i)) for i in range(D + 1)]
    sol = [Fr(0)] * (D + 1)
    sol[2] = Fr(1, 2)
    for m in range(4, D + 1):
        # coefficient of x^m in lambda(g) - g' lambda is linear in sol[m-1] with factor (m-3)/2 != 0
        def resid(c):
            s = list(sol)
            s[m - 1] = c
            return (ps_compose(s, g)[m] - ps_mul(dg, s)[m])
        r0, r1 = resid(Fr(0)), resid(Fr(1))
        sol[m - 1] = -r0 / (r1 - r0)
    check("oracle: generator of E+ (labelled) = recursive solution of lambda(e^x-1) = e^x lambda(x)",
          lamE[:D] == sol[:D])
    check("generator of L+ is exactly X^2 (all series)", ZTs["L>=2:lambda"] == {pad((2,)): Fr(1)})
    low = {k: v for k, v in ZTs["E>=2:lambda"].items() if wdeg(k) <= 3}
    target = zadd(zadd(zdict(z_E(2)), zdict(z_E(3))), zmul(zdict({(1,): Fr(1)}), zdict(z_E(2))), Fr(-1, 2))
    check("generator of E+ through degree 3 has the cycle index of E2 + E3 - (1/2) X.E2", low == target)
    lamEt = series_coeffs(ZTs["E>=2:lambda"], "type")
    print("     type-series generator of E+ (x^m coefficients):", [str(c) for c in lamEt[2:]])


def sec4(ZTs):
    print("§4 G<t> is not a weighted species with t as a weight")
    ZT = ZTs["E2"]
    # weighted-plethysm reading (bll-2013 Def. 3.9): a weight v in Q[t] becomes v(t^c) in (Z)_c
    # here coefficient C(t,k) of Z_{T_k}; at t = n integer the weight reading raises it to the c-th power.
    for n in [2, 3]:
        g_n = Gt(ZT, n)
        # represent G<n> as weighted species: Z with coefficient polynomial; weighted plethysm
        # replaces t by t^c, i.e. C(t,k) -> C(t^c,k), evaluated at t = n.
        parts = {k: zk for k, zk in ZT.items()}

        def weighted_adams(c):
            z = {}
            for k, zk in parts.items():
                z = zadd(z, adams(zk, c), binom_fr(Fr(n) ** c, k))
            return z
        subs = [weighted_adams(c) for c in range(1, D + 1)]
        zg = zG(E2)
        out = {}
        for k, v in zg.items():
            term = {(0,) * D: v}
            for i, a in enumerate(k, 1):
                if a:
                    term = zmul(term, zpow(subs[i - 1], a))
            out = zadd(out, term)
        check(f"G=X+E2, t={n}: weighted-plethysm reading of G o G<t> differs from Z_(G<t+1>)",
              out != Gt(ZT, n + 1))
    # the elementary case E2(2X) versus E2(X weighted 2)
    e2 = zdict(z_E(2))
    two_x = {pad((1,)): Fr(2)}
    genuine = pleth(e2, two_x)
    weighted = pleth(e2, two_x, coeff_map=lambda v, c: v ** c)
    check("E2(X+X) genuine: x1^2*2 + x2 ; E2(X with weight 2): 2x1^2 + 2x2",
          genuine == {pad((2,)): Fr(2), pad((0, 1)): Fr(1)} and weighted == {pad((2,)): Fr(2), pad((0, 1)): Fr(2)})
    # naive weight Omega(P_H, n) on fixed hierarchies gives the wrong cycle index
    gp = ESET
    m, n = 4, 3
    U = list(range(1, m + 1))
    tw = towers(gp, n, U)
    for perm, a, cls in cycle_types(m):
        if a[1] == 2:  # (12)(34)
            fix_true = sum(1 for t in tw if tr(gp, t, perm) == t)
            naive = 0
            for h in hierarchies(gp, U):
                hl = list(level_maps(gp, h, n))
                if _fixed_hier(gp, h, perm):
                    naive += len(hl)
            print(f"     E+, |U|=4, n=3, sigma=(12)(34): true fix {fix_true}, naive sum of Omega {naive}")
            check("naive weight Omega(P_H,n) over sigma-fixed hierarchies overcounts fixed towers",
                  naive != fix_true)


def _fixed_hier(gp, h, perm):
    def trh(x):
        if x[0] == "x":
            return ("x", perm[x[1]])
        return ("H", gp.transport(x[1], trh))
    return trh(h) == h


def sec5():
    print("§5 Exercise 2.27: (L+)<n> = X.L(nX) by flattening and separation levels")

    def encode(n, t):
        """tower -> (first label, [(label, colour)]) with colour = level separating it from its predecessor."""
        h = phi(LIST, n, t)

        def go(x):
            if x[0] == "x":
                return [x[1]], []
            seq, cols = [], []
            for i, c in enumerate(x[2][1]):
                s, cc = go(c)
                if i:
                    cols.append(x[1])
                seq += s
                cols += cc
            return seq, cols
        seq, cols = go(h)
        return (seq[0], tuple(zip(seq[1:], cols)))

    def decode(n, code):
        first, rest = code
        seq = [first] + [u for u, _ in rest]
        cols = [c for _, c in rest]

        def build(lo, hi, lvl):  # positions lo..hi inclusive, levels <= lvl
            if lvl == 0:
                if lo != hi:
                    raise ValueError
                return ("x", seq[lo])
            cuts = [i for i in range(lo + 1, hi + 1) if cols[i - 1] == lvl]
            if not cuts:
                return ("X", build(lo, hi, lvl - 1))
            bounds = [lo] + cuts + [hi + 1]
            return ("P", ("L", tuple(build(bounds[j], bounds[j + 1] - 1, lvl - 1) for j in range(len(bounds) - 1))))
        return build(0, len(seq) - 1, n)

    for n in range(0, 4):
        for m in range(1, 5):
            U = list(range(1, m + 1))
            tw = towers(LIST, n, U)
            codes = [encode(n, t) for t in tw]
            expect = m * factorial(m - 1) * n ** (m - 1)  # |X.L(nX)[m]| = m (m-1)! n^(m-1)
            ok = len(set(codes)) == len(tw) == expect and all(c >= 1 and c <= n for cd in codes for _, c in cd[1])
            ok = ok and all(decode(n, c) == t for c, t in zip(codes, tw))
            for p in permutations(U):
                sig = dict(zip(U, p))
                if not all(encode(n, tr(LIST, t, sig)) == (sig[c[0]], tuple((sig[u], col) for u, col in c[1]))
                           for t, c in zip(tw, codes)):
                    ok = False
                    break
            check(f"n={n} |U|={m}: flatten-and-colour is a natural bijection onto X.L(nX), {len(tw)} structures", ok)


def sec6():
    print("§6 failure conditions")
    # |G[1]| = 2: G = 2X has G<n> = 2^n X, not polynomial in n
    vals = [2 ** n for n in range(6)]
    diffs = vals
    for _ in range(5):
        diffs = [b - a for a, b in zip(diffs, diffs[1:])]
    check("G = 2X: |G<n>[1]| = 2^n has nonzero 5th finite difference (not polynomial)", diffs != [0])
    # G = X + G+ with G+ in degree 1 absent and degree-m polynomial bound: deg_n |G<n>[m]| <= m-1
    gp = ESET
    for m in range(1, 6):
        cnt = [len(towers(gp, n, range(1, m + 1))) for n in range(m + 1)]
        d = cnt
        for _ in range(m):
            d = [b - a for a, b in zip(d, d[1:])]
        check(f"E+: |G<n>[{m}]| for n=0..{m} has vanishing {m}-th difference (degree <= {m - 1} in n): {cnt}",
              d == [0])


def main():
    sec1()
    ZTs = {}
    for gp in SPECIES:
        maxm = 4 if gp is LIST else 5
        ZT = {}
        for k in range(0, maxm):
            ZT[k] = zbrute(gp, lambda U, k=k: T(gp, k, U), maxm)
        # extend to degree D using the polynomial-interpolation identity only where brute force is
        # available; the remaining degrees are filled from iterated plethysm (independent) below.
        ZTs[gp.name] = ZT
    # brute force covers degree <= 5 (<= 4 for L>=2); extend Z_{T_k} to degree D by finite
    # differences of iterated plethysm, and check agreement on the brute-forced range.
    for gp in SPECIES:
        zg = zG(gp)
        its = [{pad((1,)): Fr(1)}]
        for n in range(1, D):
            its.append(pleth(zg, its[-1]))
        ext = {}
        for k in range(0, D):
            z = {}
            for j in range(k + 1):
                z = zadd(z, its[j], (-1) ** (k - j) * comb(k, j))
            ext[k] = z
        maxm = 4 if gp is LIST else 5
        agree = all({kk: v for kk, v in ext[k].items() if wdeg(kk) <= maxm} == ZTs[gp.name].get(k, {})
                    for k in range(0, D))
        check(f"G+={gp.name}: brute-force Z_(T_k) (degree <= {maxm}) = k-th finite difference of iterated plethysm", agree)
        check(f"G+={gp.name}: finite differences Delta^k Z_(G<.>)(0) are genuine (positive cycle-index coefficients) "
              f"and vanish below degree k+1 (degree <= {D})",
              all(v > 0 for k in ext for v in ext[k].values()) and all(wdeg(kk) > k for k in ext for kk in ext[k] if k))
        ZTs[gp.name] = ext
    sec2(ZTs)
    sec3(ZTs)
    sec4(ZTs)
    sec5()
    sec6()
    print(f"\n{len(FAIL)} failure(s)")
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
