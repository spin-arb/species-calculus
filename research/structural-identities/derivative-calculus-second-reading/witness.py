"""Second-reading witness for library/laws/derivative-calculus.md.

Written independently of research/structural-identities/derivative-calculus/witness.py
(nothing imported from it).  Checks, on every 2-sort box (n_X, n_Y) of total size <= N:

  S1  master A: the hole-block map phi is well defined, injective, onto the enumerated
      right-hand side sum_r F_r(G,H) . d_i G_r, natural under every multibijection, and
      weight-preserving, weights taken in the FREE commutative monoid (sorted words), so
      the check covers every commutative monoid or semiring of weights at once;
  S2  Theorem 7.1 (a): Z_{d_i F} = d/dx_{i,1} Z_F, for outer, inner and composite species;
  S3  Theorem 7.1 (b): d/dx_{i,1} Z_{F(G,H)} = sum_r Z_{F_r(G,H)} . d/dx_{i,1} Z_{G_r};
  S4  Theorem 7.1 (c): Z_{F_r(G,H)} = (d/dz_{r,1} Z_F) o (Z_G, Z_H), the weighted plethysm;
  M   mutations: phi without renaming the hole block; derivative in x_{i,2}; plethysm
      without raising weights; each must be detected.

Run from the repository root:  python3 research/structural-identities/derivative-calculus-second-reading/witness.py
"""

from collections import Counter, namedtuple
from fractions import Fraction
from itertools import permutations, product, combinations
from math import factorial
import sys

N = 4  # total size bound of the boxes

El = namedtuple("El", "name sort")          # a labelled point of sort 0 (X) or 1 (Y)
Blk = namedtuple("Blk", "content sort")     # a block of a substitution: a point of sort `sort` (its kind)

CHECKS = 0
FAILS = 0


def check(cond, msg):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        if FAILS <= 10:
            print("FAIL:", msg)


def wmul(*ws):
    out = []
    for w in ws:
        out.extend(w)
    return tuple(sorted(out))


def skey(x):
    """A canonical sort key for points and blocks (independent of hash order)."""
    if isinstance(x, El):
        return (0, x.sort, x.name)
    if isinstance(x, Blk):
        return (1, x.sort, tuple(sorted(skey(y) for y in x.content)))
    raise TypeError(x)


def relabel(s, m):
    """Transport by image: replace every point by its image under m (identity off m).
    Cycles are stored as ('C', c) / ('cy', c) with c rotated to start at its least point,
    and are re-normalised after transport."""
    if isinstance(s, tuple) and len(s) == 2 and s[0] in ("C", "cy"):
        return (s[0], canon_cycle(tuple(relabel(x, m) for x in s[1])))
    if isinstance(s, El):
        return m.get(s, s)
    if isinstance(s, Blk):
        if s in m:
            return m[s]
        return Blk(relabel(s.content, m), s.sort)
    if isinstance(s, frozenset):
        return frozenset(relabel(x, m) for x in s)
    if isinstance(s, tuple):
        return tuple(relabel(x, m) for x in s)
    return s


def subsets(xs):
    xs = list(xs)
    for k in range(len(xs) + 1):
        for c in combinations(xs, k):
            yield frozenset(c)


def set_partitions(xs):
    xs = list(xs)
    if not xs:
        yield []
        return
    first, rest = xs[0], xs[1:]
    for p in set_partitions(rest):
        yield [frozenset([first])] + p
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]


def cyclic_orders(xs):
    xs = sorted(xs, key=skey)
    if not xs:
        return []
    first = xs[0]
    return [(first,) + p for p in permutations(xs[1:])]


def canon_cycle(c):
    i = min(range(len(c)), key=lambda j: skey(c[j]))
    return c[i:] + c[:i]


# ---------------------------------------------------------------- species
# A species is a function U -> list of (structure, weight); U a frozenset of points.
# Transport is relabel(); every species below is defined by axioms naming no particular
# point, so transport by image is functorial and weight-preserving.


def of_sort(U, r):
    return frozenset(u for u in U if u.sort == r)


def Z1Z2(U):  # Z1 . Z2 (one point of each sort)
    if len(U) == 2 and len(of_sort(U, 0)) == 1:
        return [(("pair", U), ("f",))]
    return []


def EL(U):  # E(Z1) . L(Z2), weight p per Z2-point
    A, B = of_sort(U, 0), of_sort(U, 1)
    return [(("EL", A, p), ("p",) * len(B)) for p in permutations(sorted(B, key=skey))]


def CYC(U):  # C(Z1 + Z2), weight q per Z1-point
    if not U:
        return []
    k = len(of_sort(U, 0))
    return [(("C", c), ("q",) * k) for c in cyclic_orders(U)]


def FUN(U):  # functions Z1 -> Z2, weight s per point of the image
    A, B = sorted(of_sort(U, 0), key=skey), sorted(of_sort(U, 1), key=skey)
    out = []
    for img in product(B, repeat=len(A)):
        out.append((("Fun", frozenset(zip(A, img))), ("s",) * len(set(img))))
    return out


def G_in(U):  # G = X_a + X . Y_b
    A, B = of_sort(U, 0), of_sort(U, 1)
    if len(A) == 1 and not B:
        return [(("x", U), ("a",))]
    if len(A) == 1 and len(B) == 1:
        return [(("xy", U), ("b",))]
    return []


def H_in(U):  # H = Y_c + E2(X)_d + C(Y)_e (cycles of length >= 2)
    A, B = of_sort(U, 0), of_sort(U, 1)
    out = []
    if len(B) == 1 and not A:
        out.append((("y", U), ("c",)))
    if len(A) == 2 and not B:
        out.append((("e2", U), ("d",)))
    if len(B) >= 2 and not A:
        out += [(("cy", c), ("e",)) for c in cyclic_orders(B)]
    return out


def deriv(F, i, tag):
    star = El(tag, i)

    def D(U):
        return F(U | {star})
    D.star = star
    return D


def times(F, G):
    def P(U):
        out = []
        for U1 in subsets(U):
            for f, wf in F(U1):
                for g, wg in G(U - U1):
                    out.append((("prod", f, g), wmul(wf, wg)))
        return out
    return P


def subst(F, inner):
    """F(G_0, G_1): partitions into non-empty blocks, each of a kind r with a G_r-structure;
    an F-structure on the blocks, a block of kind r being a point of sort r."""
    def S(U):
        out = []
        for p in set_partitions(sorted(U, key=skey)):
            choices = []
            for B in p:
                opts = []
                for r, G in enumerate(inner):
                    for g, wg in G(B):
                        opts.append((Blk(B, r), g, wg))
                choices.append(opts)
            for pick in product(*choices):
                blocks = frozenset(b for b, _, _ in pick)
                gam = frozenset((b, g) for b, g, _ in pick)
                wg = wmul(*[w for _, _, w in pick])
                for f, wf in F(blocks):
                    out.append((("sub", gam, f), wmul(wf, wg)))
        return out
    return S


def plus(*Fs):
    def S(U):
        out = []
        for j, F in enumerate(Fs):
            out += [(("in", j, s), w) for s, w in F(U)]
        return out
    return S


# ---------------------------------------------------------------- boxes and multibijections

def box(nx, ny):
    return frozenset([El("x%d" % j, 0) for j in range(nx)] + [El("y%d" % j, 1) for j in range(ny)])


def multibijections(nx, ny):
    xs = [El("x%d" % j, 0) for j in range(nx)]
    ys = [El("y%d" % j, 1) for j in range(ny)]
    for px in permutations(xs):
        for py in permutations(ys):
            m = dict(zip(xs, px))
            m.update(zip(ys, py))
            yield m


def cycle_type(m, pts):
    seen, t = set(), Counter()
    for p in pts:
        if p in seen:
            continue
        L, q = 0, p
        while q not in seen:
            seen.add(q)
            q = m[q]
            L += 1
        t[L] += 1
    return tuple(sorted(t.items()))


# ---------------------------------------------------------------- cycle index series
# A monomial key: (type_X, type_Y, weight); type a sorted tuple of (length, count).

def Z(F, nmax=N):
    out = Counter()
    for nx in range(nmax + 1):
        for ny in range(nmax + 1 - nx):
            U = box(nx, ny)
            S = F(U)
            norm = Fraction(1, factorial(nx) * factorial(ny))
            xs, ys = of_sort(U, 0), of_sort(U, 1)
            for m in multibijections(nx, ny):
                for s, w in S:
                    if relabel(s, m) == s:
                        out[(cycle_type(m, xs), cycle_type(m, ys), w)] += norm
    return +out


def tdeg(t):
    return sum(k * c for k, c in t)


def zmul(A, B, nmax=N):
    out = Counter()
    for (ax, ay, aw), ca in A.items():
        for (bx, by, bw), cb in B.items():
            if tdeg(ax) + tdeg(bx) + tdeg(ay) + tdeg(by) > nmax:
                continue
            tx = Counter(dict(ax)); tx.update(dict(bx))
            ty = Counter(dict(ay)); ty.update(dict(by))
            out[(tuple(sorted(tx.items())), tuple(sorted(ty.items())), wmul(aw, bw))] += ca * cb
    return +out


def zd(A, sort, k=1):
    """d/dx_{sort,k}."""
    out = Counter()
    for (tx, ty, w), c in A.items():
        t = dict(tx if sort == 0 else ty)
        e = t.get(k, 0)
        if e == 0:
            continue
        t[k] = e - 1
        if t[k] == 0:
            del t[k]
        nt = tuple(sorted(t.items()))
        key = (nt, ty, w) if sort == 0 else (tx, nt, w)
        out[key] += c * e
    return +out


def ztrunc(A, nmax):
    return +Counter({k: v for k, v in A.items() if tdeg(k[0]) + tdeg(k[1]) <= nmax})


def adams(A, k, raise_weights=True):
    """(Z_G)_k: x_{s,j} -> x_{s,jk}, weight w -> w^k."""
    out = Counter()
    for (tx, ty, w), c in A.items():
        nx = tuple((j * k, e) for j, e in tx)
        ny = tuple((j * k, e) for j, e in ty)
        nw = tuple(sorted(w * k)) if raise_weights else w
        out[(nx, ny, nw)] += c
    return +out


def plethysm(ZF, inner, nmax, raise_weights=True):
    """Z_F(z_{0,j} := (Z_G)_j, z_{1,j} := (Z_H)_j), truncated at total degree nmax."""
    cache = {}

    def power(r, j, e):
        key = (r, j, e)
        if key not in cache:
            base = adams(inner[r], j, raise_weights)
            acc = Counter({((), (), ()): Fraction(1)})
            for _ in range(e):
                acc = zmul(acc, base, nmax)
            cache[key] = acc
        return cache[key]

    out = Counter()
    for (tx, ty, w), c in ZF.items():
        term = Counter({((), (), w): c})
        for r, t in ((0, tx), (1, ty)):
            for j, e in t:
                term = zmul(term, power(r, j, e), nmax)
        out.update(term)
    return +out


# ---------------------------------------------------------------- S1: the explicit map

def phi(s, star_i, tags, rename=True):
    """LHS structure ('sub', gam, f) on U + {*_i}  ->  (r, F_r(G) structure, d_i G_r structure)."""
    _, gam, f = s
    (B, gB), = [(b, g) for b, g in gam if star_i in b.content]
    r = B.sort
    starZ = El(tags[r], r)
    fhat = relabel(f, {B: starZ}) if rename else f
    rest = frozenset((b, g) for b, g in gam if b != B)
    return ("in", r, ("prod", ("sub", rest, fhat), gB))


def run_S1(name, F, inner, i, mutate=False):
    tags = ("*Z0", "*Z1")
    Fr = [deriv(F, r, tags[r]) for r in (0, 1)]
    lhs_sp = deriv(subst(F, inner), i, "*i")
    star_i = lhs_sp.star
    rhs_sp = plus(*[times(subst(Fr[r], inner), deriv(inner[r], i, "*i")) for r in (0, 1)])
    detected = 0
    total = 0
    for nx in range(N + 1):
        for ny in range(N + 1 - nx):
            U = box(nx, ny)
            L = lhs_sp(U)
            R = dict(rhs_sp(U))
            img = {}
            for s, w in L:
                t = phi(s, star_i, tags, rename=not mutate)
                total += 1
                ok = t in R and R[t] == w
                if mutate:
                    detected += (not ok)
                    continue
                check(t in R, "%s: phi(s) not in RHS on %s" % (name, (nx, ny)))
                check(t in R and R[t] == w, "%s: weight changed" % name)
                img[t] = s
            if mutate:
                continue
            check(len(img) == len(L), "%s: phi not injective on %s" % (name, (nx, ny)))
            check(set(img) == set(R), "%s: phi not onto on %s" % (name, (nx, ny)))
            for m in multibijections(nx, ny):
                for s, _ in L:
                    check(phi(relabel(s, m), star_i, tags) == relabel(phi(s, star_i, tags), m),
                          "%s: phi not natural" % name)
    return total, detected


OUTERS = [("Z1.Z2", Z1Z2), ("E(Z1).L(Z2)_p", EL), ("C(Z1+Z2)_q", CYC), ("Fun(Z1->Z2)_s", FUN)]
INNER = [G_in, H_in]


def main():
    print("S1  master A, explicit map, free commutative weights, boxes of total size <= %d" % N)
    for name, F in OUTERS:
        for i in (0, 1):
            tot, _ = run_S1(name, F, INNER, i)
            print("  %-16s d/dX_%d  %5d structures" % (name, i + 1, tot))
    tot, det = run_S1("C(Z1+Z2)_q", CYC, INNER, 0, mutate=True)
    check(det > 0, "mutation (no renaming) not detected")
    print("  mutation (hole block not renamed): detected on %d of %d structures" % (det, tot))

    print("S2  Z_{d_i F} = d/dx_{i,1} Z_F")
    tags = ("*Z0", "*Z1")
    comp = [("F(G,H) " + n, subst(F, INNER)) for n, F in OUTERS]
    allsp = OUTERS + [("G", G_in), ("H", H_in)] + comp
    mutation_hit = False
    for name, F in allsp:
        ZF = Z(F, N + 1)
        for i in (0, 1):
            lhs = Z(deriv(F, i, tags[i]), N)
            rhs = ztrunc(zd(ZF, i, 1), N)
            check(lhs == rhs, "S2 %s d%d" % (name, i))
            if ztrunc(zd(ZF, i, 2), N) != lhs:
                mutation_hit = True
        print("  %-22s ok" % name)
    check(mutation_hit, "mutation d/dx_{i,2} not detected")
    print("  mutation (d/dx_{i,2}): detected")

    print("S3/S4  cycle-index chain rule and the plethysm form of Z_{F_r(G,H)}")
    ZG = [Z(G, N + 1) for G in INNER]
    for name, F in OUTERS:
        ZFfull = Z(F, N + 1)
        for i in (0, 1):
            lhs = ztrunc(zd(Z(subst(F, INNER), N + 1), i, 1), N)
            rhs = Counter()
            for r in (0, 1):
                ZFr = Z(subst(deriv(F, r, tags[r]), INNER), N)
                rhs.update(zmul(ZFr, zd(ZG[r], i, 1), N))
            check(lhs == +rhs, "S3 %s d%d" % (name, i))
        for r in (0, 1):
            ZFr = Z(subst(deriv(F, r, tags[r]), INNER), N)
            pl = plethysm(ztrunc(zd(ZFfull, r, 1), N), ZG, N)
            check(ZFr == pl, "S4 %s r=%d" % (name, r))
            bad = plethysm(ztrunc(zd(ZFfull, r, 1), N), ZG, N, raise_weights=False)
            if bad != ZFr:
                mutation_hit = "pleth"
        print("  %-16s ok" % name)
    check(mutation_hit == "pleth", "mutation (weights not raised) not detected")
    print("  mutation (plethysm without raising weights): detected")

    print("S5  sum and Leibniz rules when G(0) != 0: outside master A, recovered by G = G(0) + G_+")
    def G0(U):  # 1_u + X_a + X.Y_b : one weighted structure on the empty 2-set
        return ([(("one",), ("u",))] if not U else []) + G_in(U)
    def H0(U):  # 1_v + H
        return ([(("one",), ("v",))] if not U else []) + H_in(U)
    def inv(F, U):
        return Counter(w for _, w in F(U))
    sub_prod = subst(Z1Z2, [G0, H0])
    direct = times(G0, H0)
    gap = False
    for nx in range(N + 1):
        for ny in range(N + 1 - nx):
            U = box(nx, ny)
            if inv(sub_prod, U) != inv(direct, U):
                gap = True
            for i in (0, 1):
                lhs = inv(deriv(direct, i, "*i"), U)
                rhs = inv(times(deriv(G0, i, "*i"), H0), U) + inv(times(G0, deriv(H0, i, "*i")), U)
                check(lhs == rhs, "S5 Leibniz with constants, box %s, d%d" % ((nx, ny), i))
                lhs = inv(deriv(plus(G0, H0), i, "*i"), U)
                rhs = inv(plus(deriv(G0, i, "*i"), deriv(H0, i, "*i")), U)
                check(lhs == rhs, "S5 sum rule with constants")
    check(gap, "Z1.Z2 evaluated at (G, H) with G(0) != 0 should differ from G.H")
    print("  (Z1.Z2)(G, H) differs from G.H when G(0), H(0) != 0: %s; Leibniz and sum rules hold by inventory: ok" % gap)

    print("%d checks, %d failures" % (CHECKS, FAILS))
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
