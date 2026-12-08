#!/usr/bin/env python3
"""Finite witness for library/laws/cardinality-restriction.md.

Every species is implemented by explicit structures on arbitrary finite label
sets with transport along bijections. Isomorphisms are checked as bijections on
[n] and for naturality against permutations; cycle indices are computed from
fixed-point counts of the constructed structures. Run: python3 witness.py
[--mutate NAME] (a mutation must produce failures).
"""
import itertools
import random
import sys
from fractions import Fraction
from math import factorial, gcd

random.seed(20261208)
MUT = sys.argv[sys.argv.index("--mutate") + 1] if "--mutate" in sys.argv else None
STAR = ("*",)  # the extra point of the derivative

FAIL = []
COUNT = {}


def check(group, cond, msg=""):
    COUNT[group] = COUNT.get(group, 0) + 1
    if not cond:
        FAIL.append((group, msg))


# ---------------------------------------------------------------- species ---
class Sp:
    def __init__(self, name, structs, transport, constant=False):
        self.name, self._s, self._t = name, structs, transport

    def structs(self, U):
        return self._s(frozenset(U))

    def tr(self, s, sig):
        return self._t(s, sig)


def set_partitions(U):
    U = list(U)
    if not U:
        yield []
        return
    first, rest = U[0], U[1:]
    for p in set_partitions(rest):
        yield [frozenset([first])] + p
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]


def subsets(U):
    U = list(U)
    for k in range(len(U) + 1):
        for c in itertools.combinations(U, k):
            yield frozenset(c)


ONE = Sp("1", lambda U: [()] if not U else [], lambda s, g: ())
X = Sp("X", lambda U: [next(iter(U))] if len(U) == 1 else [], lambda s, g: g[s])
E = Sp("E", lambda U: [U], lambda s, g: frozenset(g[x] for x in s))
L = Sp("L", lambda U: [p for p in itertools.permutations(U)],
       lambda s, g: tuple(g[x] for x in s))
PSET = Sp("P", lambda U: list(subsets(U)), lambda s, g: frozenset(g[x] for x in s))


def _cycles(U):
    U = list(U)
    if not U:
        return []
    a, rest = U[0], U[1:]
    out = []
    for p in itertools.permutations(rest):
        seq = (a,) + p
        out.append(frozenset((seq[i], seq[(i + 1) % len(seq)]) for i in range(len(seq))))
    return out


C = Sp("C", _cycles, lambda s, g: frozenset((g[a], g[b]) for a, b in s))
PERM = Sp("S", lambda U: [frozenset(zip(U_l, p)) for U_l in [list(U)] for p in itertools.permutations(U_l)],
          lambda s, g: frozenset((g[a], g[b]) for a, b in s))
PAR = Sp("Par", lambda U: [frozenset(p) for p in set_partitions(U)],
         lambda s, g: frozenset(frozenset(g[x] for x in b) for b in s))


def _rooted(U):
    out = []
    for r in U:
        for sub in _forests(U - {r}):
            out.append((r, sub))
    return out


def _forests(U):
    out = []
    for p in set_partitions(U):
        for choice in itertools.product(*[_rooted(b) for b in p]):
            out.append(frozenset(choice))
    return out


def _tr_tree(t, g):
    r, sub = t
    return (g[r], frozenset(_tr_tree(x, g) for x in sub))


A = Sp("A", _rooted, _tr_tree)  # rooted trees, A = X.E(A)


def tree_labels(t):
    r, sub = t
    out = {r}
    for x in sub:
        out |= tree_labels(x)
    return frozenset(out)


# ------------------------------------------------------------- operations ---
def restrict(F, pred, name=None):
    return Sp(name or F.name + "_A", lambda U: F.structs(U) if pred(len(U)) else [], F.tr)


def ssum(*Fs):
    return Sp("+".join(F.name for F in Fs),
              lambda U: [(i, s) for i, F in enumerate(Fs) for s in F.structs(U)],
              lambda s, g: (s[0], Fs[s[0]].tr(s[1], g)))


def prod(F, G):
    def st(U):
        return [(U1, f, g) for U1 in subsets(U) for f in F.structs(U1) for g in G.structs(U - U1)]
    return Sp(F.name + "." + G.name, st,
              lambda s, g: (frozenset(g[x] for x in s[0]), F.tr(s[1], g), G.tr(s[2], g)))


def comp(F, G):
    """F o G, G[empty] = empty: an F-structure on the set of blocks, a G-structure per block."""
    def st(U):
        out = []
        for p in set_partitions(U):
            blocks = frozenset(p)
            for gs in itertools.product(*[G.structs(b) for b in p]):
                for f in F.structs(blocks):
                    out.append((f, frozenset(zip(p, gs))))
        return out

    def tr(s, g):
        f, bg = s
        bmap = {b: frozenset(g[x] for x in b) for b, _ in bg}
        return (F.tr(f, bmap), frozenset((bmap[b], G.tr(gs, g)) for b, gs in bg))
    return Sp(F.name + "o" + G.name, st, tr)


def deriv(F):
    def tr(s, g):
        g2 = dict(g)
        g2[STAR] = STAR
        return F.tr(s, g2)
    return Sp(F.name + "'", lambda U: F.structs(U | {STAR}), tr)


def point(F):
    return Sp(F.name + "*", lambda U: [(f, u) for f in F.structs(U) for u in U],
              lambda s, g: (F.tr(s[0], g), g[s[1]]))


def cart(F, G):
    return Sp(F.name + "x" + G.name, lambda U: [(f, h) for f in F.structs(U) for h in G.structs(U)],
              lambda s, g: (F.tr(s[0], g), G.tr(s[1], g)))


def fcomp(F, G):
    """Functorial composition: (F box G)[U] = F[G[U]], transport F[G[sigma]]."""
    def tr(s, g):
        return F.tr(s, _gmap(G, g))
    return Sp(F.name + "[]" + G.name, lambda U: F.structs(frozenset(G.structs(U))), tr)


_GMAP = {}


def _gmap(G, g):
    key = (G, frozenset(g.items()))  # holds G, so no id reuse
    if key not in _GMAP:
        dom = frozenset(g.keys())
        _GMAP[key] = {t: G.tr(t, g) for t in G.structs(dom)}
    return _GMAP[key]


# ---------------------------------------------------------------- checking ---
def perms_of(n, sample=None):
    U = list(range(1, n + 1))
    allp = list(itertools.permutations(U))
    if sample is not None and len(allp) > sample:
        allp = random.sample(allp, sample)
    return [dict(zip(U, p)) for p in allp]


def check_iso(group, Fl, Fr, phi, N, sample_at=5, sample=40):
    """phi_U : Fl[U] -> Fr[U]; checks bijection on [n] and naturality."""
    for n in range(N + 1):
        U = frozenset(range(1, n + 1))
        L_ = Fl.structs(U)
        R_ = Fr.structs(U)
        img = [phi(s, U) for s in L_]
        check(group, all(x is not None for x in img) and len(set(img)) == len(L_) == len(set(R_)) and set(img) == set(R_),
              f"{Fl.name}->{Fr.name} not bijective at n={n}: {len(L_)} vs {len(R_)}")
        ps = perms_of(n, sample if n >= sample_at else None)
        for g in ps:
            for s in L_:
                check(group, phi(Fl.tr(s, g), U) == Fr.tr(phi(s, U), g),
                      f"naturality {Fl.name} n={n}")


def partitions(n, m=None):
    if m is None:
        m = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, m), 0, -1):
        for p in partitions(n - k, k):
            yield (k,) + p


def perm_of_type(lam):
    g, i = {}, 1
    for k in lam:
        cyc = list(range(i, i + k))
        for j, x in enumerate(cyc):
            g[x] = cyc[(j + 1) % k]
        i += k
    return g


def ctype(lam, N):
    v = [0] * N
    for k in lam:
        v[k - 1] += 1
    return tuple(v)


def zcoef(lam):
    z = 1
    for k in set(lam):
        c = lam.count(k)
        z *= k ** c * factorial(c)
    return z


def cycle_index(F, N):
    """Z_F truncated at degree N, from fixed-point counts: {exponent vector: Fraction}."""
    Z = {}
    for n in range(N + 1):
        U = frozenset(range(1, n + 1))
        S = F.structs(U)
        for lam in partitions(n):
            g = perm_of_type(lam)
            fix = sum(1 for s in S if F.tr(s, g) == s)
            if fix:
                Z[ctype(lam, N)] = Fraction(fix, zcoef(lam))
    return Z


def deg(v):
    return sum((k + 1) * e for k, e in enumerate(v))


# polynomials in x_1..x_N and a formal t: dict (t_exp, exponent vector) -> Fraction
def padd(a, b, c=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + c * v
        if out[k] == 0:
            del out[k]
    return out


def pmul(a, b, N):
    out = {}
    for (ta, va), ca in a.items():
        for (tb, vb), cb in b.items():
            v = tuple(x + y for x, y in zip(va, vb))
            if deg(v) > N:
                continue
            k = (ta + tb, v)
            out[k] = out.get(k, 0) + ca * cb
    return {k: v for k, v in out.items() if v != 0}


def ppow(a, e, N):
    out = {(0, (0,) * N): Fraction(1)}
    for _ in range(e):
        out = pmul(out, a, N)
    return out


def lift(Z):
    return {(0, v): c for v, c in Z.items()}


def twist(P, N, power=1):
    """x_k -> t^(power*k) x_k, i.e. weight t^(power*size)."""
    return {(t + power * deg(v), v): c for (t, v), c in P.items()}


def stretch(P, k, N, t_power=True):
    """x_i -> x_{ik}; the formal weight t -> t^k (power sums act on weights) unless t_power=False."""
    out = {}
    for (t, v), c in P.items():
        w = [0] * N
        ok = True
        for i, e in enumerate(v):
            if e:
                j = (i + 1) * k
                if j > N:
                    ok = False
                    break
                w[j - 1] += e
        if ok:
            key = (t * k if t_power else t, tuple(w))
            out[key] = out.get(key, 0) + c
    return out


def plethysm(f, g, N, t_power=True):
    """f(g_1, g_2, ...) with g_k = p_k o g; f, g in lifted form; f has no t."""
    gs = {k: stretch(g, k, N, t_power) for k in range(1, N + 1)}
    out = {}
    for (tf, v), c in f.items():
        term = {(tf, (0,) * N): c}
        for i, e in enumerate(v):
            if e:
                term = pmul(term, ppow(gs[i + 1], e, N), N)
        out = padd(out, term)
    return out


def section_t(P, r, m):
    """Keep t-exponents congruent to r mod m, then set t = 1 (the root-of-unity filter)."""
    out = {}
    for (t, v), c in P.items():
        if t % m == r % m:
            out[(0, v)] = out.get((0, v), 0) + c
    return {k: v for k, v in out.items() if v != 0}


def zeq(group, a, b, msg):
    check(group, {k: v for k, v in a.items() if v} == {k: v for k, v in b.items() if v}, msg)


def resid(r, m):
    return lambda n: n % m == r % m


# ------------------------------------------------------------------ checks ---
def s1_presentation(N=5):
    g = "s1"
    for F in (E, L, C, PAR, PSET, PERM):
        for name, pred in (("even", resid(0, 2)), ("1mod3", resid(1, 3)), ("ge2", lambda n: n >= 2),
                           ("empty", lambda n: False), ("{0,3}", lambda n: n in (0, 3))):
            EA = restrict(E, pred)
            FA = restrict(F, pred)
            check_iso(g, FA, cart(F, EA), lambda s, U: (s, U), N)
            # inverse: projection
            check_iso(g, cart(F, EA), FA, lambda s, U: s[0], N)
            # idempotence and intersection: (F_A)_B = F_{A cap B}
            pB = resid(1, 2)
            FAB = restrict(FA, pB)
            FAcapB = restrict(F, lambda n, p=pred: p(n) and pB(n))
            check_iso(g, FAB, FAcapB, lambda s, U: s, N)
            # complement: F = F_A + F_{N minus A}
            Fc = restrict(F, lambda n, p=pred: not p(n))
            check_iso(g, F, ssum(FA, Fc), lambda s, U, p=pred: (0, s) if p(len(U)) else (1, s), N)


def s2_series(N=6):
    g = "s2"
    for F in (E, L, C, PAR, PSET, PERM, A):
        NN = N if F is not A else 5
        Z = lift(cycle_index(F, NN))
        for m in (1, 2, 3, 4):
            for r in range(m):
                FA = restrict(F, resid(r, m))
                Zr = lift(cycle_index(FA, NN))
                # multisection: the root-of-unity filter on the twist x_k -> t^k x_k
                tw = twist(Z, NN)
                if MUT == "twist-x1-only":
                    tw = {(t if v[0] == 0 else t + v[0], v): c for (t, v), c in Z.items()}
                zeq(g, section_t(tw, r, m), Zr, f"multisection {F.name} r={r} m={m}")
                # Exercise 2.3 at m = 2: Z_F(-x1, x2, -x3, ...) form
                if m == 2:
                    neg = {}
                    for (t, v), c in Z.items():
                        sgn = (-1) ** sum(e for k, e in enumerate(v) if (k + 1) % 2 == 1)
                        neg[(0, v)] = neg.get((0, v), 0) + sgn * c
                    half = padd(Z, neg, 1 if r == 0 else -1)
                    zeq(g, {k: v / 2 for k, v in half.items()}, Zr, f"Ex2.3 {F.name} r={r}")
                # type and labelled series as specialisations (deg-based, check counts directly)
                for n in range(NN + 1):
                    U = frozenset(range(1, n + 1))
                    check(g, len(FA.structs(U)) == (len(F.structs(U)) if n % m == r else 0))


def s3_interactions(N=4):
    g = "s3"
    preds = {"even": resid(0, 2), "odd": resid(1, 2), "0mod3": resid(0, 3), "ge2": lambda n: n >= 2,
             "{0,2,3}": lambda n: n in (0, 2, 3)}
    pairs = [(L, C), (E, PAR), (PSET, X), (C, E)]
    for pn, pA in preds.items():
        for F, G in pairs:
            # sum
            check_iso(g + "+", restrict(ssum(F, G), pA), ssum(restrict(F, pA), restrict(G, pA)),
                      lambda s, U: s, N)
            # product: (F.G)_A = sum over (i, j), i + j in A, of F_i . G_j  (finite here)
            terms = [(i, j) for i in range(N + 1) for j in range(N + 1 - i) if pA(i + j)]
            rhs = ssum(*[prod(restrict(F, lambda n, i=i: n == i), restrict(G, lambda n, j=j: n == j))
                         for i, j in terms]) if terms else Sp("0", lambda U: [], None)
            idx = {t: k for k, t in enumerate(terms)}
            check_iso(g + ".", restrict(prod(F, G), pA), rhs,
                      lambda s, U: (idx[(len(s[0]), len(U) - len(s[0]))], s), N)
            # pointing and Cartesian
            check_iso(g + "*", restrict(point(F), pA), point(restrict(F, pA)), lambda s, U: s, N)
            for lhs, r in ((cart(restrict(F, pA), G), "AxG"), (cart(F, restrict(G, pA)), "FxA"),
                           (cart(restrict(F, pA), restrict(G, pA)), "AxA")):
                check_iso(g + "x", restrict(cart(F, G), pA), lhs, lambda s, U: s, N)
            # derivative: (F_A)' = (F')_{A-1}
            shift = 1 if MUT != "deriv-shift" else 0
            check_iso(g + "'", deriv(restrict(F, pA)),
                      restrict(deriv(F), lambda n, p=pA, sh=shift: p(n + sh)), lambda s, U: s, N)
        # residue law for products, m = 3
    for F, G in pairs:
        for r in range(3):
            terms = [(a, (r - a) % 3) for a in range(3)]
            rhs = ssum(*[prod(restrict(F, resid(a, 3)), restrict(G, resid(b, 3))) for a, b in terms])
            check_iso(g + ".", restrict(prod(F, G), resid(r, 3)), rhs,
                      lambda s, U: (len(s[0]) % 3, s), N)


def s4_substitution(N=6):
    g = "s4"
    for F, G in ((E, C), (L, PSET_plus()), (C, L_plus()), (E, A), (PAR, X_plus_E2())):
        NN = N if G is not A else 5
        ZF = lift(cycle_index(F, NN))
        ZG = lift(cycle_index(G, NN))
        ZFG = lift(cycle_index(comp(F, G), NN))
        # untwisted plethysm reproduces Z_{F o G} (sanity of the implementation)
        zeq(g, plethysm(ZF, ZG, NN), ZFG, f"plethysm {F.name}o{G.name}")
        # twisted: Z_{FoG}(t x1, t^2 x2, ...) = Z_F(g^(1), g^(2), ...), g^(k) = Z_G(t^k x_k, ...)
        lhs = twist(ZFG, NN)
        rhs = plethysm(ZF, twist(ZG, NN), NN, t_power=(MUT != "naive-twist"))
        zeq(g, lhs, rhs, f"twisted plethysm {F.name}o{G.name}")
        for m in (2, 3):
            for r in range(m):
                zeq(g, section_t(rhs, r, m), lift(cycle_index(restrict(comp(F, G), resid(r, m)), NN)),
                    f"multisection of F o G {F.name} {G.name} r={r} m={m}")
    # G concentrated on cardinality d: (F o G_d)_n = F_{n/d} o G_d
    for F, G, d in ((E, C, 2), (L, PSET, 2), (C, E, 3)):
        Gd = restrict(G, lambda n, d=d: n == d)
        for n in range(0, N + 1):
            lhs = restrict(comp(F, Gd), lambda k, n=n: k == n)
            if n % d:
                check_iso(g + "d", lhs, Sp("0", lambda U: [], None), lambda s, U: s, N)
            else:
                rhs = comp(restrict(F, lambda k, q=n // d: k == q), Gd)
                check_iso(g + "d", lhs, rhs, lambda s, U: s, min(N, 6))


def PSET_plus():
    return restrict(PSET, lambda n: n >= 1, "P+")


def L_plus():
    return restrict(L, lambda n: n >= 1, "L+")


def X_plus_E2():
    return ssum(X, restrict(E, lambda n: n == 2, "E2"))


def s5_functorial(N0=4):
    g = "s5"
    E2 = restrict(E, lambda n: n == 2, "E2")
    cases = [(PSET, E2), (PSET, PSET), (E, L), (L, E2), (PSET, C), (restrict(PSET, lambda n: n % 2 == 0), PSET)]
    for F, G in cases:
        N = 3 if (F is PSET and G is PSET) else N0
        gn = {n: len(G.structs(frozenset(range(1, n + 1)))) for n in range(N + 1)}
        for bn, pB in (("even", resid(0, 2)), ("ge3", lambda n: n >= 3), ("{1}", lambda n: n == 1),
                       ("empty", lambda n: False)):
            # F_B box G = (F box G)_{n : g_n in B}
            check_iso(g + "outer", fcomp(restrict(F, pB), G),
                      restrict(fcomp(F, G), lambda n, p=pB: p(gn[n])), lambda s, U: s, N)
            # F box G_A = (F box G)_A + F(0) . E_{N minus A}
            pA = pB
            F0 = F.structs(frozenset())
            lhs = fcomp(F, restrict(G, pA))
            extra = [cart(Sp("F0", lambda U, f0=f0: [f0], lambda s, gg: s), restrict(E, lambda n, p=pA: not p(n)))
                     for f0 in F0]
            if MUT == "fcomp-no-boundary":
                extra = []
            rhs = ssum(restrict(fcomp(F, G), pA), *extra)

            def phi(s, U, p=pA, F0=F0):
                if p(len(U)) or MUT == "fcomp-no-boundary":
                    return (0, s)
                return (1 + F0.index(s), (s, U))
            check_iso(g + "inner", lhs, rhs, phi, N)
        # (F box G)_n depends only on F restricted to g_n
        for n in range(N + 1):
            check_iso(g + "dep", restrict(fcomp(F, G), lambda k, n=n: k == n),
                      restrict(fcomp(restrict(F, lambda k, q=gn[n]: k == q), G), lambda k, n=n: k == n),
                      lambda s, U: s, N)
    # (2.27): graphs = P box P^[2], P^[2] = E2 . E restricted; P^[2] box P is pairs of subsets? sanity counts
    G_ = fcomp(PSET, restrict(PSET, lambda n: True))
    for n in range(5):
        U = frozenset(range(1, n + 1))
        graphs = fcomp(PSET, Sp("P2", lambda V: [s for s in subsets(V) if len(s) == 2], PSET._t))
        check(g, len(graphs.structs(U)) == 2 ** (n * (n - 1) // 2))


def s6_graded_trees(N=6):
    """Rooted trees A = X.E(A) restricted to sizes mod m: the graded system."""
    g = "s6"
    NN = 5
    for m in (2, 3):
        Ar = [restrict(A, resid(s, m), f"A{s}") for s in range(m)]
        # E(A)_{=t mod m} ~ sum over c of prod_s E_{= c_s mod m_s}(A_s), sum_s s c_s = t mod m
        ms = [m // gcd(s, m) for s in range(m)]
        cs = [c for c in itertools.product(*[range(q) for q in ms])]
        EA = comp(E, A)
        for t in range(m):
            good = [c for c in cs if sum(s * c[s] for s in range(m)) % m == t]
            summands = []
            for c in good:
                fac = comp(restrict(E, resid(c[0], ms[0])), Ar[0])
                for s in range(1, m):
                    fac = prod(fac, comp(restrict(E, resid(c[s], ms[s])), Ar[s]))
                summands.append(fac)
            rhs = ssum(*summands)
            idx = {c: k for k, c in enumerate(good)}

            def phi(st, U, m=m, ms=ms, idx=idx):
                _, bg = st  # E-structure on blocks, block -> tree
                groups = [[] for _ in range(m)]
                for b, tr in bg:
                    groups[len(b) % m].append((b, tr))
                c = tuple(len(groups[s]) % ms[s] for s in range(m))

                def factor(s):
                    bl = frozenset(b for b, _ in groups[s])
                    return (bl, frozenset(groups[s]))
                cur = factor(0)
                curU = frozenset().union(*[b for b, _ in groups[0]]) if groups[0] else frozenset()
                for s in range(1, m):
                    nxt = factor(s)
                    cur = (curU, cur, nxt)
                    curU = curU | (frozenset().union(*[b for b, _ in groups[s]]) if groups[s] else frozenset())
                return (idx[c], cur)
            check_iso(g, restrict(EA, resid(t, m)), rhs, phi, NN, sample_at=5, sample=10)
        # A_{=r} ~ X . E(A)_{=r-1}: (root, subtrees)
        for r in range(m):
            rhs = prod(X, restrict(EA, resid(r - 1, m)))
            check_iso(g, Ar[r], rhs,
                      lambda t, U: (frozenset([t[0]]), t[0], (frozenset(tree_labels(x) for x in t[1]),
                                                              frozenset((tree_labels(x), x) for x in t[1]))), NN,
                      sample_at=5, sample=10)
        # solve the graded system on cycle indices by iteration; compare with restriction of Z_A
        NZ = 7
        Ez = {q: {c: lift(cycle_index_E_res(c, q, NZ)) for c in range(q)} for q in set(ms)}
        sol = [dict() for _ in range(m)]
        one = {(0, (0,) * NZ): Fraction(1)}
        x1 = {(0, tuple([1] + [0] * (NZ - 1))): Fraction(1)}
        for _ in range(NZ + 1):
            EAt = []
            for t in range(m):
                tot = {}
                for c in itertools.product(*[range(q) for q in ms]):
                    if sum(s * c[s] for s in range(m)) % m != t:
                        continue
                    term = one
                    for s in range(m):
                        term = pmul(term, plethysm(Ez[ms[s]][c[s]], sol[s], NZ), NZ)
                    tot = padd(tot, term)
                EAt.append(tot)
            sol = [pmul(x1, EAt[(r - 1) % m], NZ) for r in range(m)]
        ZA = lift(cycle_index_trees(NZ))
        for r in range(m):
            filt = {k: v for k, v in ZA.items() if deg(k[1]) % m == r}
            zeq(g, sol[r], filt, f"graded system m={m} r={r}")
        # unlabelled counts of A_{=r}: type series, from the solution
        for r in range(m):
            types = [sum(c * 1 for (t, v), c in sol[r].items() if deg(v) == n) for n in range(NZ + 1)]
            print(f"  unlabelled rooted trees of size = {r} mod {m}, n = 0..{NZ}: {[int(x) for x in types]}")


def cycle_index_E_res(c, q, N):
    """Z of E restricted to sizes = c mod q, as the degree filter of Z_E = sum_n h_n."""
    out = {}
    for n in range(N + 1):
        if n % q == c % q:
            for lam in partitions(n):
                out[ctype(lam, N)] = Fraction(1, zcoef(lam))
    return out


def cycle_index_trees(N):
    """Z_A by iterating A = X . E(A) on cycle indices (independent of the structure enumeration)."""
    ZE = lift(cycle_index_E_res(0, 1, N))
    x1 = {(0, tuple([1] + [0] * (N - 1))): Fraction(1)}
    Z = {}
    for _ in range(N + 1):
        Z = pmul(x1, plethysm(ZE, Z, N), N)
    return {v: c for (t, v), c in Z.items()}


def s7_trees_consistency():
    g = "s7"
    Zs = lift(cycle_index(A, 5))
    Zi = lift(cycle_index_trees(5))
    zeq(g, Zs, {k: v for k, v in Zi.items() if deg(k[1]) <= 5}, "Z_A enumeration vs iteration")


def type_counts_graded():
    """Unlabelled rooted trees by size and residue: from Z_A(x, x^2, ...)."""
    Z = cycle_index_trees(10)
    counts = [0] * 11
    for v, c in Z.items():
        counts[deg(v)] += c
    return counts


def main():
    for f in (s1_presentation, s2_series, s3_interactions, s4_substitution, s5_functorial,
              s6_graded_trees, s7_trees_consistency):
        f()
    tc = type_counts_graded()
    print("unlabelled rooted trees, n = 0..10:", [int(x) for x in tc])
    tot = sum(COUNT.values())
    for k in sorted(COUNT):
        print(f"{k}: {COUNT[k]} checks")
    print(f"total {tot} checks, {len(FAIL)} failures" + (f" (mutation {MUT})" if MUT else ""))
    for f in FAIL[:10]:
        print("  FAIL", f)
    return 1 if FAIL and not MUT else 0


if __name__ == "__main__":
    sys.exit(main())
