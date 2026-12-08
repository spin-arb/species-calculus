#!/usr/bin/env python3
"""Finite witness for library/laws/arithmetic-product.md.

Species are functions U (frozenset of hashable labels) -> list of structures;
a structure is a nested tuple/frozenset whose atoms are labels of U, so that
transport along a bijection is generic relabelling.  F ⊡ G is built
explicitly from rectangles; every series value is computed on explicit
structure sets, never from the formula under test.

Run:  python3 -I witness.py      (prints a summary; exits non-zero on failure)
"""
import itertools
import math
import sys
from collections import Counter
from fractions import Fraction

CHECKS = 0
FAILS = []


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(msg)


# ---------------------------------------------------------------- transport
def relabel(s, m):
    """Transport a structure along the label map m (a dict)."""
    if isinstance(s, frozenset):
        if s in m:
            return m[s]
        return frozenset(relabel(x, m) for x in s)
    if isinstance(s, tuple):
        return tuple(relabel(x, m) for x in s)
    return m.get(s, s)


def relabel_atoms(s, m):
    """Relabel atoms only (labels of U); blocks are rebuilt from atoms."""
    if isinstance(s, frozenset):
        return frozenset(relabel_atoms(x, m) for x in s)
    if isinstance(s, tuple):
        return tuple(relabel_atoms(x, m) for x in s)
    if isinstance(s, int):
        return m[s]
    return s  # tags such as "L", "R" are not labels


# ---------------------------------------------------------------- species
def sp_E(U):
    return [()]


def sp_X(U):
    return [()] if len(U) == 1 else []


def sp_one(U):
    return [()] if len(U) == 0 else []


def sp_Ek(k):
    return lambda U: [()] if len(U) == k else []


def sp_L(U):
    return [tuple(p) for p in itertools.permutations(sorted(U, key=repr))]


def sp_Lk(k):
    return lambda U: sp_L(U) if len(U) == k else []


def sp_S(U):
    U = sorted(U, key=repr)
    return [frozenset(zip(U, p)) for p in itertools.permutations(U)]


def sp_C(U):
    U = sorted(U, key=repr)
    if not U:
        return []
    out = []
    for p in itertools.permutations(U[1:]):
        cyc = (U[0],) + p
        out.append(frozenset((cyc[i], cyc[(i + 1) % len(cyc)]) for i in range(len(cyc))))
    return out


def sp_Pset(U):  # subsets, ℘ = E·E
    U = sorted(U, key=repr)
    return [frozenset(c) for r in range(len(U) + 1) for c in itertools.combinations(U, r)]


def sp_Pos(F):  # F_+ : F restricted to non-empty sets
    return lambda U: F(U) if len(U) > 0 else []


def sp_sum(F, G):
    return lambda U: [("L", s) for s in F(U)] + [("R", s) for s in G(U)]


def sp_point(F):
    return lambda U: [(s, u) for s in F(U) for u in sorted(U, key=repr)]


def sp_cart(F, G):
    return lambda U: [(s, t) for s in F(U) for t in G(U)]


# ---------------------------------------------------------------- rectangles
def set_partitions_equal(U, a, b):
    """Partitions of U into a blocks each of size b."""
    U = sorted(U, key=repr)
    if a == 0:
        if not U:
            yield frozenset()
        return
    first, rest = U[0], U[1:]
    for c in itertools.combinations(rest, b - 1):
        blk = frozenset((first,) + c)
        remaining = [x for x in rest if x not in blk]
        for p in set_partitions_equal(remaining, a - 1, b):
            yield p | {blk}


def rectangles(U):
    """All (pi, rho): pi has a blocks, rho b blocks, every pair meets once."""
    n = len(U)
    if n == 0:
        yield frozenset(), frozenset()
        return
    for a in range(1, n + 1):
        if n % a:
            continue
        b = n // a
        for pi in set_partitions_equal(U, a, b):
            blocks = sorted(pi, key=lambda B: sorted(map(repr, B)))
            P1 = sorted(blocks[0], key=repr)
            others = [sorted(B, key=repr) for B in blocks[1:]]
            for phis in itertools.product(*[list(itertools.permutations(B)) for B in others]):
                cols = []
                for j, x in enumerate(P1):
                    cols.append(frozenset([x] + [ph[j] for ph in phis]))
                yield pi, frozenset(cols)


def sp_box(F, G):
    def H(U):
        out = []
        for pi, rho in rectangles(U):
            for f in F(pi):
                for g in G(rho):
                    out.append((pi, rho, f, g))
        return out
    return H


def transport(s, sigma):
    return relabel_atoms(s, sigma)


# ---------------------------------------------------------------- group tools
def perms(n):
    return [dict(zip(range(n), p)) for p in itertools.permutations(range(n))]


def gens(n):
    if n <= 1:
        return [dict((i, i) for i in range(n))]
    t = dict((i, i) for i in range(n)); t[0], t[1] = 1, 0
    c = dict((i, (i + 1) % n) for i in range(n))
    return [t, c]


def cycle_type(sigma, n):
    seen, ct = set(), []
    for i in range(n):
        if i in seen:
            continue
        j, l = i, 0
        while j not in seen:
            seen.add(j); j = sigma[j]; l += 1
        ct.append(l)
    return tuple(sorted(ct, reverse=True))


def partitions_of(n, maxp=None):
    if maxp is None:
        maxp = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxp), 0, -1):
        for rest in partitions_of(n - k, k):
            yield (k,) + rest


def perm_of_type(lam):
    sigma, i = {}, 0
    for l in lam:
        for j in range(l):
            sigma[i + j] = i + (j + 1) % l
        i += l
    return sigma


def z(lam):
    c = Counter(lam)
    r = 1
    for k, m in c.items():
        r *= k ** m * math.factorial(m)
    return r


def orbits_count(structs, n):
    idx = {s: i for i, s in enumerate(structs)}
    parent = list(range(len(structs)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for g in gens(n):
        for s in structs:
            t = transport(s, g)
            a, b = find(idx[s]), find(idx[t])
            if a != b:
                parent[a] = b
    return len({find(i) for i in range(len(structs))})


def fixcount(F, lam):
    n = sum(lam)
    U = frozenset(range(n))
    sig = perm_of_type(lam)
    return sum(1 for s in F(U) if transport(s, sig) == s)


def cycle_index(F, nmax):
    """Z_F as {partition: coefficient}, computed from fixed points."""
    Z = {}
    for n in range(nmax + 1):
        for lam in partitions_of(n):
            c = fixcount(F, lam)
            if c:
                Z[lam] = Fraction(c, z(lam))
    return Z


def box_monomial(lam, mu, rule="lcm^gcd"):
    out = []
    for i in lam:
        for j in mu:
            g, l = math.gcd(i, j), i * j // math.gcd(i, j)
            if rule == "lcm^gcd":
                out += [l] * g
            elif rule == "gcd^lcm":  # mutation
                out += [g] * l
            elif rule == "max":  # mutation
                out += [max(i, j)] * (i * j // max(i, j))
    return tuple(sorted(out, reverse=True))


def box_Z(ZF, ZG, nmax, rule="lcm^gcd"):
    out = Counter()
    for lam, c in ZF.items():
        for mu, d in ZG.items():
            if sum(lam) * sum(mu) > nmax:
                continue
            if sum(lam) == 0 or sum(mu) == 0:
                if sum(lam) == 0 and sum(mu) == 0:
                    out[()] += c * d
                continue
            out[box_monomial(lam, mu, rule)] += c * d
    return out


# ================================================================ checks
SPECIES = {
    "X": sp_X, "E": sp_E, "E2": sp_Ek(2), "L": sp_L, "C": sp_C, "S": sp_S,
    "P": sp_Pset, "1": sp_one, "E+": sp_Pos(sp_E),
}
NMAX = 6


def sec1_transport():
    """Rectangles: count n!/(a!b!), the orthogonality condition, functoriality."""
    for n in range(0, 8):
        U = frozenset(range(n))
        R = list(rectangles(U))
        check(len(R) == len(set(R)), f"rect dup n={n}")
        expect = 1 if n == 0 else sum(math.factorial(n) // (math.factorial(a) * math.factorial(n // a))
                                      for a in range(1, n + 1) if n % a == 0)
        check(len(R) == expect, f"rect count n={n}: {len(R)} vs {expect}")
        for pi, rho in R:
            check(all(len(P & Q) == 1 for P in pi for Q in rho), "orthogonality")
            check(len(pi) * len(rho) == n, "shape")
        # brute: all pairs of partitions which are orthogonal
        if n <= 6:
            Rs = set(R)
            for g in gens(n):
                for r in R:
                    check(transport(r, g) in Rs, "rectangles closed under transport")
    for name in ["E", "L", "C", "S"]:
        H = sp_box(SPECIES[name], SPECIES[name])
        for n in range(0, 6):
            U = frozenset(range(n))
            Hs = H(U)
            Hset = set(Hs)
            check(len(Hs) == len(Hset), "no dup")
            for g in gens(n):
                img = {transport(s, g) for s in Hs}
                check(img == Hset, f"transport bijective {name} n={n}")
            # functoriality: (g∘h) = g after h
            if n >= 2:
                g, h = gens(n)
                gh = {i: g[h[i]] for i in range(n)}
                for s in Hs[:50]:
                    check(transport(s, gh) == transport(transport(s, h), g), "functorial")


def labelled_counts(F, nmax):
    return [len(F(frozenset(range(n)))) for n in range(nmax + 1)]


def type_counts(F, nmax):
    return [orbits_count(F(frozenset(range(n))), n) for n in range(nmax + 1)]


def sec2_series():
    """Labelled: Dirichlet on f_n/n!; types: Dirichlet on f~_n; cycle index rule."""
    pairs = [("E", "E"), ("L", "L"), ("C", "E"), ("S", "C"), ("E2", "L"),
             ("P", "E"), ("X", "S"), ("1", "L"), ("E", "1"), ("E+", "C")]
    cache_l, cache_t, cache_z = {}, {}, {}
    for nm in SPECIES:
        cache_l[nm] = labelled_counts(SPECIES[nm], NMAX)
        cache_t[nm] = type_counts(SPECIES[nm], NMAX)
        cache_z[nm] = cycle_index(SPECIES[nm], NMAX)
    mutants = {"gcd^lcm": 0, "max": 0}
    for A, B in pairs:
        H = sp_box(SPECIES[A], SPECIES[B])
        lab = labelled_counts(H, NMAX)
        typ = type_counts(H, NMAX)
        fa, fb = cache_l[A], cache_l[B]
        ta, tb = cache_t[A], cache_t[B]
        for n in range(NMAX + 1):
            if n == 0:
                pl = fa[0] * fb[0]
                pt = ta[0] * tb[0]
            else:
                pl = sum(Fraction(fa[a], math.factorial(a)) * Fraction(fb[n // a], math.factorial(n // a))
                         for a in range(1, n + 1) if n % a == 0) * math.factorial(n)
                pt = sum(ta[a] * tb[n // a] for a in range(1, n + 1) if n % a == 0)
            check(lab[n] == pl, f"labelled {A}⊡{B} n={n}: {lab[n]} vs {pl}")
            check(typ[n] == pt, f"types {A}⊡{B} n={n}: {typ[n]} vs {pt}")
        ZH = box_Z(cache_z[A], cache_z[B], NMAX)
        for n in range(NMAX + 1):
            for lam in partitions_of(n):
                direct = fixcount(H, lam)
                pred = ZH.get(lam, 0) * z(lam)
                check(direct == pred, f"cycle index {A}⊡{B} at {lam}: {direct} vs {pred}")
        for rule in mutants:
            ZM = box_Z(cache_z[A], cache_z[B], NMAX, rule)
            if any(fixcount(H, lam) != ZM.get(lam, 0) * z(lam)
                   for n in range(NMAX + 1) for lam in partitions_of(n)):
                mutants[rule] += 1
    return mutants


def nat_iso(F, G, phi, n, psi=None):
    """phi : F[U] -> G[U]; check image, bijectivity, naturality, inverse."""
    U = frozenset(range(n))
    Fs, Gs = F(U), set(G(U))
    img = [phi(s) for s in Fs]
    check(all(t in Gs for t in img), f"image n={n}")
    check(len(set(img)) == len(Fs) == len(Gs), f"bijective n={n} {len(set(img))} {len(Fs)} {len(Gs)}")
    for g in gens(n):
        for s in Fs:
            check(phi(transport(s, g)) == transport(phi(s), g), f"natural n={n}")
    if psi is not None:
        check(all(psi(phi(s)) == s for s in Fs), f"inverse n={n}")


def sec3_laws():
    E, L, C, S, X = sp_E, sp_L, sp_C, sp_S, sp_X
    # commutativity
    for (A, B) in [(L, C), (E, S), (sp_Ek(2), L)]:
        for n in range(0, 7):
            nat_iso(sp_box(A, B), sp_box(B, A), lambda s: (s[1], s[0], s[3], s[2]), n,
                    lambda s: (s[1], s[0], s[3], s[2]))
    # unit: X ⊡ F ≅ F_+ via singleton blocks {u} -> u (X ⊡ F has nothing on ∅)
    def unit(s):
        pi, rho, x, f = s
        return relabel(f, {Q: next(iter(Q)) for Q in rho})

    def unit_inv_for(U):
        def inv(f):
            rho = frozenset(frozenset([u]) for u in U)
            return (frozenset([frozenset(U)]), rho, (), relabel(f, {u: frozenset([u]) for u in U}))
        return inv
    for Fn in [L, C, S, sp_Pset]:
        for n in range(0, 7):
            U = frozenset(range(n))
            nat_iso(sp_box(X, Fn), sp_Pos(Fn), unit, n, unit_inv_for(U))
        check(len(sp_box(X, Fn)(frozenset())) == 0 and len(Fn(frozenset())) == (0 if Fn is C else 1),
              "X ⊡ F is not F when F[∅] ≠ ∅")
    # zero and constants: 1 ⊡ F = |F[∅]|·1, and degree-0 part
    for Fn in [L, E, C]:
        for n in range(0, 7):
            U = frozenset(range(n))
            got = len(sp_box(sp_one, Fn)(U))
            check(got == (len(Fn(frozenset())) if n == 0 else 0), "1 ⊡ F")
    # distributivity: (F + G) ⊡ H ≅ F ⊡ H + G ⊡ H
    def dist(s):
        pi, rho, (tag, f), h = s
        return (tag, (pi, rho, f, h))
    for n in range(0, 7):
        nat_iso(sp_box(sp_sum(L, C), S), sp_sum(sp_box(L, S), sp_box(C, S)), dist, n)
    # pointing: (F ⊡ G)• ≅ F• ⊡ G•
    def point(s):
        (pi, rho, f, g), u = s
        P = next(B for B in pi if u in B)
        Q = next(B for B in rho if u in B)
        return (pi, rho, (f, P), (g, Q))

    def unpoint(t):
        pi, rho, (f, P), (g, Q) = t
        (u,) = tuple(P & Q)
        return ((pi, rho, f, g), u)
    for (A, B) in [(L, C), (E, E), (S, sp_Ek(2)), (sp_one, L)]:
        for n in range(0, 7):
            nat_iso(sp_point(sp_box(A, B)), sp_box(sp_point(A), sp_point(B)), point, n, unpoint)


def box3(F, G, H):
    """The box species: (π1, π2, π3) with every triple of blocks meeting once."""
    def B(U):
        out = []
        n = len(U)
        # direct enumeration: bijections U -> [a]x[b]x[c] modulo S_a x S_b x S_c
        seen = set()
        Ul = sorted(U)
        for a in range(1, n + 1):
            if n % a:
                continue
            for b in range(1, n // a + 1):
                if (n // a) % b:
                    continue
                c = n // (a * b)
                cells = list(itertools.product(range(a), range(b), range(c)))
                for p in itertools.permutations(Ul):
                    pos = dict(zip(p, cells))
                    parts = []
                    for k, m in enumerate((a, b, c)):
                        parts.append(frozenset(frozenset(u for u in Ul if pos[u][k] == i) for i in range(m)))
                    key = tuple(parts)
                    if key in seen:
                        continue
                    seen.add(key)
        if n == 0:
            seen.add((frozenset(), frozenset(), frozenset()))
        for p1, p2, p3 in seen:
            for f in F(p1):
                for g in G(p2):
                    for h in H(p3):
                        out.append((p1, p2, p3, f, g, h))
        return out
    return B


def sec4_assoc():
    """((F⊡G)⊡H) ≅ box(F,G,H) ≅ (F⊡(G⊡H)), both maps explicit."""
    F, G, H = sp_L, sp_C, sp_E

    def left(s):
        Pi, theta, (alpha, beta, f, g), h = s
        pi1 = frozenset(frozenset().union(*A) for A in alpha)
        pi2 = frozenset(frozenset().union(*B) for B in beta)
        f2 = relabel(f, {A: frozenset().union(*A) for A in alpha})
        g2 = relabel(g, {B: frozenset().union(*B) for B in beta})
        return (pi1, pi2, theta, f2, g2, h)

    def right(s):
        Pi, theta, f, (beta, gamma, g, h) = s
        pi2 = frozenset(frozenset().union(*B) for B in beta)
        pi3 = frozenset(frozenset().union(*Cc) for Cc in gamma)
        g2 = relabel(g, {B: frozenset().union(*B) for B in beta})
        h2 = relabel(h, {Cc: frozenset().union(*Cc) for Cc in gamma})
        return (Pi, pi2, pi3, f, g2, h2)
    for n in range(0, 9):
        if n == 7 or n == 5:
            continue  # primes add nothing beyond 1×1×n shapes; keep runtime bounded
        nat_iso(sp_box(sp_box(F, G), H), box3(F, G, H), left, n)
        nat_iso(sp_box(F, sp_box(G, H)), box3(F, G, H), right, n)
        if n == 8:
            break


def stabiliser(s, n):
    return [g for g in perms(n) if transport(s, g) == s]


def sec5_molecular():
    """E2 ⊡ E2 = X^4 / V4 (normal Klein four); L ⊡ L = sum_{d|n} X^n; E ⊡ E counts."""
    H = sp_box(sp_Ek(2), sp_Ek(2))
    Hs = H(frozenset(range(4)))
    check(len(Hs) == 6, "E2⊡E2 has 6 structures on 4 points (ordered pairs of distinct 2|2 partitions)")
    V4 = {(0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)}
    for s in Hs:
        st = stabiliser(s, 4)
        check(len(st) == 4, "|stab| = 4")
        check(all(cycle_type(g, 4) in [(1, 1, 1, 1), (2, 2)] for g in st), "stab = V4")
    check(orbits_count(Hs, 4) == 1, "transitive")
    # L ⊡ L: free in each degree, d(n) orbits
    for n in range(1, 7):
        Ls = sp_box(sp_L, sp_L)(frozenset(range(n)))
        d = sum(1 for a in range(1, n + 1) if n % a == 0)
        check(len(Ls) == d * math.factorial(n), f"L⊡L count n={n}")
        if n <= 5:
            check(all(len(stabiliser(s, n)) == 1 for s in Ls), "L⊡L asymmetric")
    # product action of H × K: stabiliser of (π,ρ,f,g) for E_a ⊡ E_b is S_a × S_b, order a! b!
    for a, b in [(2, 3), (3, 2), (1, 4), (2, 2)]:
        n = a * b
        Hs = sp_box(sp_Ek(a), sp_Ek(b))(frozenset(range(n)))
        if n <= 6:
            for s in Hs[:3]:
                check(len(stabiliser(s, n)) == math.factorial(a) * math.factorial(b), "E_a⊡E_b stab")


# ---------------- cancellation: Y -> Ind(A ⊠ Y) on Burnside groups (small)
def compose(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def closure(gs, n):
    e = tuple(range(n))
    G = {e}
    frontier = [e]
    while frontier:
        new = []
        for x in frontier:
            for g in gs:
                y = compose(g, x)
                if y not in G:
                    G.add(y); new.append(y)
        frontier = new
    return frozenset(G)


def subgroups(n):
    allp = list(itertools.permutations(range(n)))
    subs = set()
    for g in allp:
        for h in allp:
            subs.add(closure([g, h], n))
    return subs


def conj_canon(Hg, n, allp=None):
    if allp is None:
        allp = list(itertools.permutations(range(n)))
    best = None
    for g in allp:
        ginv = [0] * n
        for i, x in enumerate(g):
            ginv[x] = i
        c = tuple(sorted(tuple(g[h[ginv[i]]] for i in range(n)) for h in Hg))
        if best is None or c < best:
            best = c
    return best


def class_reps(n):
    allp = list(itertools.permutations(range(n)))
    reps = {}
    for Hg in subgroups(n):
        reps.setdefault(conj_canon(Hg, n, allp), Hg)
    return list(reps.values())


def product_action(K, L, a, b):
    """K ≤ S_a, L ≤ S_b acting on [a]×[b], cell (i,j) -> i*b + j."""
    out = set()
    for k in K:
        for l in L:
            out.add(tuple(k[(c // b)] * b + l[c % b] for c in range(a * b)))
    return frozenset(out)


def invariant(Hg, n):
    """A conjugation invariant (coarse): order, cycle types, orbit sizes, and
    the same for the centraliser-free data of squares."""
    ct = Counter(cycle_type(dict(enumerate(h)), n) for h in Hg)
    # orbit sizes
    seen, orbs = set(), []
    for i in range(n):
        if i in seen:
            continue
        o = {h[i] for h in Hg}
        seen |= o
        orbs.append(len(o))
    # pair-orbit structure: sizes of orbits on unordered pairs
    pairs = set()
    porb = []
    for i in range(n):
        for j in range(i + 1, n):
            if (i, j) in pairs:
                continue
            o = {tuple(sorted((h[i], h[j]))) for h in Hg}
            pairs |= o
            porb.append(len(o))
    return (len(Hg), tuple(sorted(ct.items())), tuple(sorted(orbs)), tuple(sorted(porb)))


def rank(rows):
    M = [list(map(Fraction, r)) for r in rows]
    r = 0
    cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r


def sec6_cancellation():
    """For transitive A = S_a/K: is L -> [K × L] (product action in S_ab)
    injective on conjugacy classes of L ≤ S_b?  Distinctness under a coarse
    conjugation invariant implies distinctness of classes.  For A a sum of
    transitive sets, images are linear combinations; check rank."""
    results = []
    for a, b in [(2, 2), (2, 3), (3, 2), (2, 4), (4, 2), (3, 3)]:
        Ka = class_reps(a)
        Lb = class_reps(b)
        n = a * b
        inv_by = {}
        for K in Ka:
            row = []
            for L in Lb:
                row.append(invariant(product_action(K, L, a, b), n))
            inv_by[K] = row
            injective = len(set(row)) == len(row)
            check(injective, f"L -> [K×L] separated by invariant, a={a} b={b} |K|={len(K)}")
        # all sums of distinct transitive A (multiplicity 1): rank of images
        keys = sorted({x for r in inv_by.values() for x in r})
        for r in range(1, len(Ka) + 1):
            for combo in itertools.combinations(Ka, r):
                rows = []
                for j in range(len(Lb)):
                    v = [0] * len(keys)
                    for K in combo:
                        v[keys.index(inv_by[K][j])] += 1
                    rows.append(v)
                check(rank(rows) == len(Lb), f"rank a={a} b={b} combo={len(combo)}")
        results.append((a, b, len(Ka), len(Lb)))
    return results


def sec7_cycle_index_blind():
    """Z_{F⊡G} depends only on Z_F, Z_G; yet E2⊡A ≇ E2⊡B for the cycle-index
    twins A = X^3 + 2E3, B = 2X·E2 + C3 (stabiliser classes differ)."""
    # A orbits: stabilisers 1, S3, S3 ; B orbits: S2 (on {1,2}) , S2, C3
    S3 = closure([(1, 0, 2), (1, 2, 0)], 3)
    S2 = closure([(1, 0, 2)], 3)
    C3 = closure([(1, 2, 0)], 3)
    T1 = closure([(0, 1, 2)], 3)
    K = closure([(1, 0)], 2)  # E2 = S_2/S_2
    A = [T1, S3, S3]
    B = [S2, S2, C3]
    invA = Counter(invariant(product_action(K, L, 2, 3), 6) for L in A)
    invB = Counter(invariant(product_action(K, L, 2, 3), 6) for L in B)
    check(invA != invB, "E2⊡A ≇ E2⊡B")
    # and the cycle indices of A and B agree (so Z of the products agree)
    def Zgroup(Hs):
        c = Counter()
        for Hg in Hs:
            for h in Hg:
                c[cycle_type(dict(enumerate(h)), 3)] += Fraction(1, len(Hg))
        return c
    check(Zgroup(A) == Zgroup(B), "Z_A = Z_B")


def main():
    sec1_transport()
    mut = sec2_series()
    sec3_laws()
    sec4_assoc()
    sec5_molecular()
    canc = sec6_cancellation()
    sec7_cycle_index_blind()
    print(f"checks: {CHECKS}, failures: {len(FAILS)}")
    for m in FAILS[:20]:
        print("FAIL", m)
    print("cycle-index mutations detected (pairs of 10 that expose each):", mut)
    print("cancellation ranges (a, b, #classes S_a, #classes S_b):", canc)
    return 1 if FAILS or min(mut.values()) == 0 else 0


if __name__ == "__main__":
    sys.exit(main())
