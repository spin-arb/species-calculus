#!/usr/bin/env python3
"""Independent second-reading witness for library/laws/weighted-multisort-operations.md.

Written without reading or importing the first witness.  Method: weighted
two-sort species are built generically (structures on a 2-set (A, B) of
disjoint hashable labels, transport along a single relabelling dict, weights
in Z[a, b, r, s, t, u]); laws are checked (1) at the level of weighted
fixed-point inventories |Fix F[sigma]|_w for one representative of every
pair of cycle types, hence weighted cycle index series, a necessary
condition for weight-preserving isomorphism, and (2) by explicit natural
maps where the record states a new map (Ex. 2.44 b ii).  New checks: the
weighted two-sort plethysm (3.14 b') of bll-2013 p. 90, including
non-monomial weights; the insufficiency of counts in record §8.

Run: python3 witness.py [N]   (N = largest total size, default 4)
"""
from fractions import Fraction
from itertools import permutations, product, combinations
from math import factorial
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 4
WV = ('a', 'b', 'r', 's', 't', 'u')
NW = len(WV)
CHECKS = 0
FAILS = []


def ok(cond, what):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(what)
    return cond


# ------------------------------------------------------------ polynomials
# key = (weight exponents, x exponents, y exponents); x_i, y_i for i = 1..N
ZERO6 = (0,) * NW
ZEROX = (0,) * N


def P(d):
    return {k: c for k, c in d.items() if c}


def wm(c=1, **e):            # weight monomial as a polynomial
    return {(tuple(e.get(v, 0) for v in WV), ZEROX, ZEROX): c}


W1 = wm()


def add(p, q):
    o = dict(p)
    for k, c in q.items():
        o[k] = o.get(k, 0) + c
    return P(o)


def size(k):
    return sum((i + 1) * e for i, e in enumerate(k[1])) + sum((i + 1) * e for i, e in enumerate(k[2]))


def mul(p, q, trunc=None):
    o = {}
    for k1, c1 in p.items():
        for k2, c2 in q.items():
            k = tuple(tuple(x + y for x, y in zip(a, b)) for a, b in zip(k1, k2))
            if trunc is not None and size(k) > trunc:
                continue
            o[k] = o.get(k, 0) + c1 * c2
    return P(o)


def ppow(p, n, trunc=None):
    o = W1
    for _ in range(n):
        o = mul(o, p, trunc)
    return o


def scale(p, c):
    return P({k: v * c for k, v in p.items()})


# ------------------------------------------------------------ species
class Sp:
    """structs(A, B) -> list of (structure, weight polynomial); tr(s, sig)."""
    def __init__(self, structs, tr, name):
        self.structs, self.tr, self.name = structs, tr, name


def labels(n, m, tag=''):
    return (frozenset(('x' + tag, i) for i in range(n)), frozenset(('y' + tag, j) for j in range(m)))


# basic species ---------------------------------------------------------
def const(weights, name):              # structures only on the empty 2-set
    return Sp(lambda A, B: [(i, w) for i, w in enumerate(weights)] if not A and not B else [],
              lambda s, sig: s, name)


def single(sort, w=W1, name=None):     # X_w or Y_w
    def st(A, B):
        return [(None, w)] if (len(A), len(B)) == ((1, 0) if sort == 0 else (0, 1)) else []
    return Sp(st, lambda s, sig: s, name or ('XY'[sort]))


def eset(wx=W1, wy=W1, name='E'):       # E(X_wx + Y_wy): one structure, weight wx^|A| wy^|B|
    return Sp(lambda A, B: [(None, mul(ppow(wx, len(A)), ppow(wy, len(B))))],
              lambda s, sig: s, name)


def esort(sort, w=W1, name=None):      # E(X_w) or E(Y_w): one structure on 2-sets of one sort only
    def st(A, B):
        if (B if sort == 0 else A):
            return []
        return [(None, ppow(w, len(A if sort == 0 else B)))]
    return Sp(st, lambda s, sig: s, name or f'E({"XY"[sort]})')


def eset_sized(n, m, copies=1, name=None):   # copies * E_n(X) E_m(Y), trivial weights
    return Sp(lambda A, B: [(i, W1) for i in range(copies)] if (len(A), len(B)) == (n, m) else [],
              lambda s, sig: s, name or f'{copies}E{n}E{m}')


def lin_x2_y():                        # X^2 Y : a linear order of two X-points, one Y-point
    def st(A, B):
        if (len(A), len(B)) != (2, 1):
            return []
        return [(p, W1) for p in permutations(sorted(A))]
    return Sp(st, lambda s, sig: tuple(sig[v] for v in s), 'X^2Y')


def lin_x_y2():
    def st(A, B):
        if (len(A), len(B)) != (1, 2):
            return []
        return [(p, W1) for p in permutations(sorted(B))]
    return Sp(st, lambda s, sig: tuple(sig[v] for v in s), 'XY^2')


def cycles_t():                        # C(X + Y), weight t^(# X->Y successions)
    def st(A, B):
        pts = sorted(A | B)
        if not pts:
            return []
        out = []
        first = pts[0]
        for rest in permutations(pts[1:]):
            cyc = (first,) + rest
            succ = frozenset((cyc[i], cyc[(i + 1) % len(cyc)]) for i in range(len(cyc)))
            k = sum(1 for p, q in succ if p in A and q in B)
            out.append((succ, wm(t=k)))
        return out
    return Sp(st, lambda s, sig: frozenset((sig[p], sig[q]) for p, q in s), 'C_t')


def graphs_r():                        # graphs on X + Y, weight r^edges a^mixed edges
    def st(A, B):
        pts = sorted(A | B)
        pairs = list(combinations(pts, 2))
        out = []
        for mask in range(1 << len(pairs)):
            E = frozenset(frozenset(pairs[i]) for i in range(len(pairs)) if mask >> i & 1)
            mixed = sum(1 for e in E if len(e & A) == 1)
            out.append((E, wm(r=len(E), a=mixed)))
        return out
    return Sp(st, lambda s, sig: frozenset(frozenset(sig[v] for v in e) for e in s), 'Gr')


def phi_s():                           # functions A -> B, weight s^|image|
    def st(A, B):
        A, B = sorted(A), sorted(B)
        return [(frozenset(zip(A, img)), wm(s=len(set(img)))) for img in product(B, repeat=len(A))]
    return Sp(st, lambda s, sig: frozenset((sig[p], sig[q]) for p, q in s), 'Phi_s')


def nonmono():                         # X_(1+t) + X.Y_(2s): weights not monomials with coefficient 1
    def st(A, B):
        if (len(A), len(B)) == (1, 0):
            return [(0, add(W1, wm(t=1)))]
        if (len(A), len(B)) == (1, 1):
            return [(1, wm(2, s=1))]
        return []
    return Sp(st, lambda s, sig: s, 'X_(1+t)+XY_2s')


# operations --------------------------------------------------------------
def ssum(F, G):
    return Sp(lambda A, B: [((0, s), w) for s, w in F.structs(A, B)] + [((1, s), w) for s, w in G.structs(A, B)],
              lambda s, sig: (s[0], (F if s[0] == 0 else G).tr(s[1], sig)), f'({F.name}+{G.name})')


def subsets(S):
    S = sorted(S)
    for r in range(len(S) + 1):
        for c in combinations(S, r):
            yield frozenset(c)


def sprod(F, G):
    def st(A, B):
        out = []
        for VA in subsets(A):
            for VB in subsets(B):
                for f, w in F.structs(VA, VB):
                    for g, v in G.structs(A - VA, B - VB):
                        out.append(((VA | VB, f, g), mul(w, v)))
        return out
    return Sp(st, lambda s, sig: (frozenset(sig[p] for p in s[0]), F.tr(s[1], sig), G.tr(s[2], sig)),
              f'({F.name}.{G.name})')


def cart(F, G):
    def st(A, B):
        return [((f, g), mul(w, v)) for f, w in F.structs(A, B) for g, v in G.structs(A, B)]
    return Sp(st, lambda s, sig: (F.tr(s[0], sig), G.tr(s[1], sig)), f'({F.name}x{G.name})')


def set_partitions(el):
    el = list(el)
    if not el:
        yield []
        return
    f, rest = el[0], el[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [p[i] | {f}] + p[i + 1:]
        yield p + [frozenset([f])]


def subst(F, G, H):
    """F(G, H): F 2-sort; G, H 2-sort; classes coloured 0 (G) or 1 (H)."""
    def st(A, B):
        out = []
        for part in set_partitions(sorted(A | B)):
            part = [frozenset(c) for c in part]
            for col in product((0, 1), repeat=len(part)):
                inner = []
                for C, j in zip(part, col):
                    K = (G, H)[j]
                    inner.append([(C, j, g, v) for g, v in K.structs(C & A, C & B)])
                X0 = frozenset(C for C, j in zip(part, col) if j == 0)
                X1 = frozenset(C for C, j in zip(part, col) if j == 1)
                fs = F.structs(X0, X1)
                if not fs:
                    continue
                for choice in product(*inner):
                    wg = W1
                    for c in choice:
                        wg = mul(wg, c[3])
                    gam = frozenset((C, j, g) for C, j, g, v in choice)
                    for f, w in fs:
                        out.append(((gam, f), mul(w, wg)))
        return out

    def tr(s, sig):
        gam, f = s
        cmap = {C: frozenset(sig[p] for p in C) for C, j, g in gam}
        ng = frozenset((cmap[C], j, (G, H)[j].tr(g, sig)) for C, j, g in gam)
        return (ng, F.tr(f, cmap))
    return Sp(st, tr, f'{F.name}({G.name},{H.name})')


def fcomp(F, G1, G2):
    """F box (G1, G2), G1, G2 unweighted; labels of F tagged by their sort."""
    def st(A, B):
        L1 = frozenset((0, g) for g, _ in G1.structs(A, B))
        L2 = frozenset((1, g) for g, _ in G2.structs(A, B))
        return [(f, w) for f, w in F.structs(L1, L2)]

    def tr(f, sig):
        return F.tr(f, _LazyMap(sig, G1, G2))
    return Sp(st, tr, f'{F.name}[]({G1.name},{G2.name})')


class _LazyMap(dict):
    def __init__(self, sig, G1, G2):
        super().__init__()
        self.sig, self.G = sig, (G1, G2)

    def __missing__(self, key):
        j, g = key
        return (j, self.G[j].tr(g, self.sig))


def deriv(F, i):
    star = ('*', i)

    def st(A, B):
        return F.structs(A | {star}, B) if i == 0 else F.structs(A, B | {star})
    return Sp(st, lambda s, sig: F.tr(s, _Fix(sig, star)), f'd{"xy"[i]}{F.name}')


class _Fix(dict):
    def __init__(self, sig, star):
        super().__init__(sig)
        self[star] = star


def raised(F, k):                       # F with every weight raised to the power k
    return Sp(lambda A, B: [(s, ppow(w, k)) for s, w in F.structs(A, B)], F.tr, f'{F.name}^({k})')


# ------------------------------------------------------------ cycle index
def partitions_of(n, mx=None):
    if mx is None:
        mx = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, mx), 0, -1):
        for rest in partitions_of(n - k, k):
            yield (k,) + rest


def perm_of_type(lam, pts):
    sig, i = {}, 0
    for k in lam:
        cyc = pts[i:i + k]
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


def ptype(lam):
    e = [0] * N
    for k in lam:
        e[k - 1] += 1
    return tuple(e)


def fixinv(F, A, B, sig):
    tot = {}
    for s, w in F.structs(A, B):
        if F.tr(s, sig) == s:
            tot = add(tot, w)
    return tot


def Z(F, n_max=N):
    out = {}
    for n in range(n_max + 1):
        for m in range(n_max + 1 - n):
            A, B = labels(n, m)
            pa, pb = sorted(A), sorted(B)
            for lam in partitions_of(n):
                for mu in partitions_of(m):
                    sig = perm_of_type(lam, pa)
                    sig.update(perm_of_type(mu, pb))
                    fx = fixinv(F, A, B, sig)
                    co = Fraction(1, zlam(lam) * zlam(mu))
                    for (we, _, _), c in fx.items():
                        k = (we, ptype(lam), ptype(mu))
                        out[k] = out.get(k, 0) + c * co
    return P(out)


COEFFS = 0


def same_Z(F, G, what, n_max=N):
    global COEFFS
    a, b = Z(F, n_max), Z(G, n_max)
    COEFFS += len(set(a) | set(b))
    return ok(a == b, what)


# ------------------------------------------------------------ plethysm
def stretch(p, k):
    """x_i -> x_{ik}, y_i -> y_{ik}, dropping terms beyond N."""
    out = {}
    for (we, xe, ye), c in p.items():
        nx, ny = [0] * N, [0] * N
        good = True
        for i, e in enumerate(xe):
            if e:
                if (i + 1) * k > N:
                    good = False
                    break
                nx[(i + 1) * k - 1] += e
        for i, e in enumerate(ye):
            if e and good:
                if (i + 1) * k > N:
                    good = False
                    break
                ny[(i + 1) * k - 1] += e
        if good:
            key = (we, tuple(nx), tuple(ny))
            out[key] = out.get(key, 0) + c
    return P(out)


def subs_weightvars(p, k):              # Remark 3.10 style: a -> a^k for every weight variable
    return P({(tuple(e * k for e in we), xe, ye): c for (we, xe, ye), c in p.items()})


def plethysm(ZF, G, H, mode='raise'):
    """Z_F((Z_G)_1, (Z_G)_2, ...; (Z_H)_1, ...), truncated at size N.
    mode 'raise': (Z_G)_k = Z_{G_{v^k}}(x_k, x_2k, ...) as in Definition 3.9.
    mode 'vars': substitute weight variables a -> a^k instead (Remark 3.10; correct only for
    monomial weights with coefficient 1).  mode 'flat': no change of weights."""
    ZGk, ZHk = {}, {}
    for k in range(1, N + 1):
        if mode == 'raise':
            g, h = Z(raised(G, k)), Z(raised(H, k))
        elif mode == 'vars':
            g, h = subs_weightvars(Z(G), k), subs_weightvars(Z(H), k)
        else:
            g, h = Z(G), Z(H)
        ZGk[k], ZHk[k] = stretch(g, k), stretch(h, k)
    out = {}
    for (we, xe, ye), c in ZF.items():
        term = {(we, ZEROX, ZEROX): c}
        for i, e in enumerate(xe):
            if e:
                term = mul(term, ppow(ZGk[i + 1], e, N), N)
        for i, e in enumerate(ye):
            if e:
                term = mul(term, ppow(ZHk[i + 1], e, N), N)
        out = add(out, term)
    return out


# ------------------------------------------------------------ explicit maps (Ex. 2.44 b ii)
def check_iso(F, G, phi, what, n_max=N, tr_check=True):
    """phi: (A, B, s) -> structure of G; bijective, weight-preserving, natural."""
    good = True
    for n in range(n_max + 1):
        for m in range(n_max + 1 - n):
            A, B = labels(n, m)
            FS, GS = F.structs(A, B), G.structs(A, B)
            gw = {}
            for s, w in GS:
                gw[s] = w
            img = {}
            for s, w in FS:
                t = phi(A, B, s)
                good &= ok(t in gw, f'{what}: image not a structure at {(n, m)}')
                good &= ok(gw.get(t) == w, f'{what}: weight at {(n, m)}')
                img[t] = img.get(t, 0) + 1
            good &= ok(len(img) == len(GS) and all(v == 1 for v in img.values()),
                       f'{what}: not bijective at {(n, m)}')
            if not tr_check:
                continue
            pts = sorted(A) + sorted(B)
            for pa in permutations(sorted(A)):
                for pb in permutations(sorted(B)):
                    sig = dict(zip(sorted(A), pa))
                    sig.update(zip(sorted(B), pb))
                    for s, w in FS:
                        good &= ok(phi(A, B, F.tr(s, sig)) == G.tr(phi(A, B, s), sig),
                                   f'{what}: not natural at {(n, m)}')
    return good


def split_map(split):
    """F x (G.H) -> (F x G).(F x H): (f, (V, g, h)) -> (V, (f|V, g), (f|W, h))."""
    def phi(A, B, s):
        f, (V, g, h) = s
        f1, f2 = split(f, V, (A | B) - V)
        return (V, (f1, g), (f2, h))
    return phi


def colouring(pal_x, pal_y):
    """E(sum of X_w for w in pal_x + sum of Y_w for w in pal_y): a colour per point."""
    def st(A, B):
        A, B = sorted(A), sorted(B)
        out = []
        for cx in product(range(len(pal_x)), repeat=len(A)):
            for cy in product(range(len(pal_y)), repeat=len(B)):
                w = W1
                for c in cx:
                    w = mul(w, pal_x[c])
                for c in cy:
                    w = mul(w, pal_y[c])
                out.append((frozenset(zip(A, cx)) | frozenset(zip(B, cy)), w))
        return out
    return Sp(st, lambda s, sig: frozenset((sig[p], c) for p, c in s), 'Col')


def col_split(f, V, W):
    return (frozenset((p, c) for p, c in f if p in V), frozenset((p, c) for p, c in f if p in W))


# ------------------------------------------------------------ the checks
def main():
    s_, t_, a_, b_, u_ = wm(s=1), wm(t=1), wm(a=1), wm(b=1), wm(u=1)
    X, Y = single(0), single(1)
    Xs, Yt, Xa = single(0, s_, 'X_s'), single(1, t_, 'Y_t'), single(0, a_, 'X_a')
    C, Gr, Phi, Es = cycles_t(), graphs_r(), phi_s(), eset(s_, t_, 'E(X_s+Y_t)')
    report = []

    # 1. sums and products (Ex. 2.1, 2.4) at cycle-index level, and Z multiplicativity
    for F, G, H in ((C, Phi, Es), (Gr, Xs, const([a_, W1], '(a+1)'))):
        same_Z(ssum(ssum(F, G), H), ssum(F, ssum(G, H)), f'sum assoc {F.name}')
        same_Z(ssum(F, G), ssum(G, F), f'sum comm {F.name}')
        same_Z(sprod(sprod(F, G), H), sprod(F, sprod(G, H)), f'prod assoc {F.name}')
        same_Z(sprod(F, G), sprod(G, F), f'prod comm {F.name}')
        same_Z(sprod(F, ssum(G, H)), ssum(sprod(F, G), sprod(F, H)), f'distrib {F.name}')
        ok(Z(sprod(F, G)) == mul(Z(F), Z(G), N), f'Z multiplicative {F.name}')
    report.append('Ex. 2.1, 2.4 (+, .): cycle-index identities and Z_{F.G} = Z_F Z_G')

    # weighted constants: (a + 1).F = F_a + F
    Fa = Sp(lambda A, B: [(s, mul(w, a_)) for s, w in C.structs(A, B)], C.tr, 'C_a')
    same_Z(sprod(const([a_, W1], '(a+1)'), C), ssum(Fa, C), '(a+1).C = C_a + C')

    # 2. substitution (Ex. 2.14) at cycle-index level
    G1 = ssum(Xs, sprod(Xs, Yt))
    G2 = sprod(Yt, eset(W1, a_))         # Y_t E(Y_a) (sorts swapped deliberately: inner on X and Y)
    H1 = ssum(X, sprod(X, single(0, wm(r=1))))
    H2 = Yt
    n3 = 3 if N >= 3 else N
    same_Z(subst(subst(Phi, G1, G2), H1, H2), subst(Phi, subst(G1, H1, H2), subst(G2, H1, H2)),
           'subst assoc Phi(G)(H)', n3)
    same_Z(subst(C, X, Y), C, 'F(X, Y) = F')
    same_Z(subst(X, G1, G2), G1, 'X(G1, G2) = G1')
    same_Z(subst(sprod(C, Phi), G1, G2), sprod(subst(C, G1, G2), subst(Phi, G1, G2)), '(F.K)(G) = F(G).K(G)', n3)
    same_Z(subst(ssum(C, Phi), G1, G2), ssum(subst(C, G1, G2), subst(Phi, G1, G2)), '(F+K)(G)', n3)
    # G(0) = 0 idle at species level: F(G) = F(G - G(0))
    G1c = ssum(G1, const([b_], 'b'))
    ok(Z(subst(C, G1c, G2), n3) == Z(subst(C, G1, G2), n3), 'F(G) = F(G - G(0)) (C, G1 + b)')
    # E(1 + X) has one structure on every set
    E1X = subst(eset(), ssum(const([W1], '1'), X), Y)
    ok(all(len(E1X.structs(*labels(n, 0))) == 1 for n in range(N + 1)), 'E(1 + X) one structure per set')
    report.append('Ex. 2.14 (substitution): cycle-index identities; G(0) idle; E(1+X)')

    # 3. the weighted two-sort plethysm (3.14 b'), new
    G = ssum(Xs, sprod(X, Yt))           # G(0,0) = 0
    H = ssum(Yt, eset_sized(0, 2))
    NM = nonmono()
    cases = ((C, G, H), (Phi, G, H), (Gr, NM, H), (sprod(Xs, C), NM, ssum(Yt, sprod(Xa, Y))),
             (cart(C, Gr), G, Yt))
    for F, GG, HH in cases:
        global COEFFS
        lhs = Z(subst(F, GG, HH))
        COEFFS += len(lhs)
        ok(lhs == plethysm(Z(F), GG, HH, 'raise'), f'plethysm (3.14 b\') {F.name}({GG.name},{HH.name})')
    report.append(f"(3.14 b') weighted plethysm: {len(cases)} triples, total size <= {N}")
    # negative controls: the unweighted-style plethysm and Remark 3.10's substitution must both fail
    # on a non-monomial weight; the latter must agree on monomial weights
    lhs = Z(subst(Gr, NM, H))
    ok(lhs != plethysm(Z(Gr), NM, H, 'flat'), 'CONTROL: flat plethysm rejected')
    ok(lhs != plethysm(Z(Gr), NM, H, 'vars'), 'CONTROL: variable substitution rejected on 1+t, 2s')
    ok(Z(subst(C, G, H)) == plethysm(Z(C), G, H, 'vars'), 'Remark 3.10 agrees on monomial weights')
    report.append('controls: flat plethysm and weight-variable substitution rejected on non-monomial weights')

    # 4. Cartesian product (Ex. 2.44 a; b i) and functorial composition (Ex. 2.53)
    for F, G, H in ((C, Phi, Gr), (Es, Gr, Xs)):
        same_Z(cart(cart(F, G), H), cart(F, cart(G, H)), f'x assoc {F.name}')
        same_Z(cart(F, eset()), F, f'F x E = F {F.name}')
        same_Z(cart(F, ssum(G, H)), ssum(cart(F, G), cart(F, H)), f'x distrib {F.name}')
        for i in (0, 1):
            same_Z(deriv(cart(F, G), i), cart(deriv(F, i), deriv(G, i)), f'd(FxG) = dF x dG {F.name} {i}', 3)
        ok(Z(cart(F, G)) == P({k: c for k, c in hadamard(Z(F), Z(G)).items()}), f'Z_(FxG) Hadamard {F.name}')
    same_Z(cart(eset(), eset(wm(s=1), wm(s=1))), eset(wm(s=1), wm(s=1)), 'F x E_s = F_s pattern')
    report.append('Ex. 2.44 a, b i: cycle-index identities; Z_{FxG} Hadamard in both variable blocks')

    eX = sprod(X, eset())                # epsilon_X
    eY = sprod(Y, eset())
    unC = cycles_unweighted()
    Sub_s = Sp(lambda A, B: [(frozenset(c), wm(t=len(c))) for c in subsets(A | B)],
               lambda s, sig: frozenset(sig[p] for p in s), 'Sub_t')
    XY = sprod(X, Y)
    n3 = min(N, 3)
    same_Z(fcomp(Sub_s, eX, eY), Sub_s, 'F box (eps_X, eps_Y) = F', n3)
    same_Z(fcomp(eX, unC, XY), unC, 'eps_X box (G1, G2) = G1', n3)
    same_Z(fcomp(cart(Sub_s, C), unC, XY), cart(fcomp(Sub_s, unC, XY), fcomp(C, unC, XY)), '(FxK) box G', n3)
    # (e) unweighted: F x F = ((X + X^2).E) box F, one sort read in the first variable of a 2-sort F
    Q = Sp(lambda A, B: ([(('pt', p), W1) for p in A] + [(('pr', p, q), W1) for p in A for q in A if p != q])
           if not B else [], lambda s, sig: (s[0],) + tuple(sig[p] for p in s[1:]), '(X+X^2)E')
    for F in (unC, phi_unweighted()):
        same_Z(cart(F, F), fcomp(Q, F, const([], '0')), f'F x F = ((X+X^2)E) box F, {F.name}', n3)
    for i in (0, 1):
        same_Z(deriv(fcomp(Sub_s, unC, XY), i), fcomp(Sub_s, deriv(unC, i), deriv(XY, i)), f'd(F box G), {i}', 2)
    report.append('Ex. 2.53 a-c, e (unweighted), d(F box G): cycle-index identities, total size <= 3')

    # 5. Example 3.28 with m = 2, n = 1
    for F in (C, Phi):
        lhs = subst(F, ssum(Xs, Xs), Yt)
        same_Z(lhs, cart(F, colouring([s_, s_], [t_])), f'Ex. 3.28 F(2X_s, Y_t) = F x E(2X_s + Y_t), {F.name}')
        same_Z(lhs, cart(F, sprod(sprod(esort(0, s_), esort(0, s_)), esort(1, t_))), f'Ex. 3.28 second form, {F.name}')
    report.append('Example 3.28 (m = 2, n = 1): both forms')

    # 6. record §8: counts depending only on n1 + n2 are not sufficient
    Fc = ssum(ssum(eset_sized(3, 0, 2), lin_x2_y()), ssum(lin_x_y2(), eset_sized(0, 3, 2)))
    cnt = {(n, m): len(Fc.structs(*labels(n, m))) for n in range(4) for m in range(4 - n) if n + m == 3}
    ok(set(cnt.values()) == {2}, 'counts of the §8 counterexample depend on n + m only')
    Hc = subst(eset_sized(3, 0, 2), ssum(X, Y), const([], '0'))     # 2E_3(X + Y)
    ok(all(len(Fc.structs(*labels(n, m))) == len(Hc.structs(*labels(n, m))) for n in range(N + 1) for m in range(N + 1 - n)),
       '§8: F and 2E_3(X+Y) equipotent')
    ok(Z(Fc) != Z(Hc), '§8: F not isomorphic to 2E_3(X+Y) = F(X,0)(X+Y)')
    A, B = labels(2, 1)
    sw = {('x', 0): ('x', 1), ('x', 1): ('x', 0), ('y', 0): ('y', 0)}
    ok(fixinv(Fc, A, B, sw) == {} and fixinv(Hc, A, B, sw) == wm(2), '§8: Fix at the X-transposition on (2,1): 0 vs 2')
    report.append('§8: F = 2E3(X) + X^2Y + XY^2 + 2E3(Y) has counts 2 at total size 3 and is not H(X+Y)')

    # 7. Ex. 2.44 b ii in weighted multisort form, explicit maps
    Col = colouring([s_, u_], [t_])      # E(X_s + X_u + Y_t): weighted multiplicative
    for (GG, HH) in ((C, Phi), (Gr, Xs), (eset(), eset())):
        check_iso(cart(Col, sprod(GG, HH)), sprod(cart(Col, GG), cart(Col, HH)), split_map(col_split),
                  f'b ii: Col x ({GG.name}.{HH.name})')
    report.append('Ex. 2.44 b ii: explicit natural weight-preserving split for E(X_s + X_u + Y_t), 3 pairs, total size <= N')
    # negative control: recolour the V-part (s <-> u on X) before splitting; bijective but not weight-preserving
    def bad_split(f, V, W):
        f1, f2 = col_split(f, V, W)
        sw = {0: 1, 1: 0}
        return (frozenset((p, sw[c] if p[0] == 'x' else c) for p, c in f1), f2)
    before = len(FAILS)
    check_iso(cart(Col, sprod(C, Phi)), sprod(cart(Col, C), cart(Col, Phi)), split_map(bad_split), 'control', 2)
    rejected = len(FAILS) > before
    del FAILS[before:]
    ok(rejected, 'CONTROL: recoloured split rejected')
    report.append('control: a recolouring split (bijective, natural, not weight-preserving) rejected')
    # E_alpha (every structure weight a) is multiplicative unweighted but not weighted
    Ea = Sp(lambda A, B: [(None, a_)], lambda s, sig: s, 'E_a')
    one = const([W1], '1')
    ok(Z(cart(Ea, sprod(one, one))) != Z(sprod(cart(Ea, one), cart(Ea, one))), 'b ii fails for E_a with G = H = 1 (a vs a^2)')
    ok(Z(cart(Ea, sprod(eset(), eset()))) != Z(sprod(cart(Ea, eset()), cart(Ea, eset()))), 'b ii fails for E_a with G = H = E')
    report.append('b ii: E_a (weight a on every set) fails although E is multiplicative')

    return report


def hadamard(p, q):
    """Coefficientwise product in the x and y blocks, scaled by aut: Z_{FxG} = sum fixF fixG p/z."""
    # recover |Fix| = z_lam z_mu * coefficient, multiply, divide again
    def zof(e):
        z = 1
        for i, m in enumerate(e):
            z *= (i + 1) ** m * factorial(m)
        return z
    byp, byq = {}, {}
    for (we, xe, ye), c in p.items():
        byp.setdefault((xe, ye), {})[(we, ZEROX, ZEROX)] = c * zof(xe) * zof(ye)
    for (we, xe, ye), c in q.items():
        byq.setdefault((xe, ye), {})[(we, ZEROX, ZEROX)] = c * zof(xe) * zof(ye)
    out = {}
    for key in set(byp) & set(byq):
        prod_ = mul(byp[key], byq[key])
        for (we, _, _), c in prod_.items():
            out[(we, key[0], key[1])] = out.get((we, key[0], key[1]), 0) + Fraction(c, zof(key[0]) * zof(key[1]))
    return P(out)


def cycles_unweighted():
    C = cycles_t()
    return Sp(lambda A, B: [(s, W1) for s, _ in C.structs(A, B)], C.tr, 'C')


def phi_unweighted():
    F = phi_s()
    return Sp(lambda A, B: [(s, W1) for s, _ in F.structs(A, B)], F.tr, 'Phi')


if __name__ == '__main__':
    rep = main()
    for line in rep:
        print('-', line)
    print(f'N = {N}; checks: {CHECKS} (cycle-index coefficients compared: {COEFFS}), failures: {len(FAILS)}')
    for f in FAILS:
        print('FAIL', f)
    sys.exit(1 if FAILS else 0)
