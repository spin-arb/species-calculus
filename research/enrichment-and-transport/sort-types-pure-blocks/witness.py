#!/usr/bin/env python3
"""Finite witness for library/laws/sort-types-substitution.md.

Two sorts X, Y; passage to types according to Y.  For an outer weighted
m-sort species F and inner weighted two-sort species G_j with G_j(0) = 0,
checks the explicit map

    tau_Y( F(G_1, ..., G_m) )  -->  F<A>( H_1^+, ..., H_m^+ ),

H_j = tau_Y G_j, A_j = H_j(0) (types of pure-Y structures), H_j^+ = H_j - A_j,
F<A> = F-structures with extra unlabelled points coloured by A (= E(A.D)F):
constant on S(V)-orbits, image equal (as a set) to an independent enumeration
of the right side, weights equal element by element, natural in U.  Also the
cycle-index shift Z_{F<A>} = Z_F(t_l + p_l[A]) against Burnside, and three
negative controls.

Pure Python.  Run: python3 witness.py
Finite checks corroborate the record's proofs; they do not prove laws.
"""
from fractions import Fraction
from itertools import permutations, product
from math import factorial
import sys

CHECKS = 0
FAILURES = []
CONTROLS = {}


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILURES.append(msg)


# ---------------------------------------------------------------- polynomials
def pmul(a, b):
    d = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            e = dict(m1)
            for v, k in m2:
                e[v] = e.get(v, 0) + k
            m = tuple(sorted((v, k) for v, k in e.items() if k))
            d[m] = d.get(m, 0) + c1 * c2
    return {m: c for m, c in d.items() if c}


def padd(a, b):
    d = dict(a)
    for m, c in b.items():
        d[m] = d.get(m, 0) + c
    return {m: c for m, c in d.items() if c}


def pconst(c):
    return {(): Fraction(c)} if c else {}


def pvar(v, e=1):
    return {((v, e),): Fraction(1)} if e else pconst(1)


def ppow(a, n):
    r = pconst(1)
    for _ in range(n):
        r = pmul(r, a)
    return r


def ptrunc(a, v, deg):
    return {m: c for m, c in a.items() if dict(m).get(v, 0) <= deg}


def pfreeze(a):
    return tuple(sorted(a.items()))


ONE = pconst(1)


# ------------------------------------------------------- generic relabelling
def rename(o, m):
    """Deep rename of point names (strings) inside nested tuples/frozensets."""
    if isinstance(o, str):
        return m.get(o, o)
    if isinstance(o, frozenset):
        return frozenset(rename(x, m) for x in o)
    if isinstance(o, tuple):
        return tuple(rename(x, m) for x in o)
    return o


def subst(o, m):
    """Replace whole sub-objects that are keys of m (labels may be frozensets)."""
    if o in m:
        return m[o]
    if isinstance(o, frozenset):
        return frozenset(subst(x, m) for x in o)
    if isinstance(o, tuple):
        return tuple(subst(x, m) for x in o)
    return o


def is_y(p):
    return isinstance(p, str) and p.startswith("y")


def is_x(p):
    return isinstance(p, str) and p.startswith("x")


def cyc_structs(L):
    L = list(L)
    if not L:
        return []
    first, rest = L[0], L[1:]
    out = []
    for perm in permutations(rest):
        seq = (first,) + perm
        out.append(frozenset((seq[k], seq[(k + 1) % len(seq)]) for k in range(len(seq))))
    return out


def n_cycles_of(succ_pairs):
    nxt = dict(succ_pairs)
    seen, c = set(), 0
    for a in nxt:
        if a not in seen:
            c += 1
            while a not in seen:
                seen.add(a)
                a = nxt[a]
    return c


# ------------------------------------------------------------ inner species
# A two-sort species on a block (set of points; sort read from the name).
class Inner:
    name = "?"

    def structures(self, B):
        raise NotImplementedError

    def weight(self, g):
        return ONE


class XplusY(Inner):
    name = "X+Y"

    def structures(self, B):
        return [("pt", frozenset(B))] if len(B) == 1 else []


class Xplus2wY(Inner):
    """X + Y_2: a Y-singleton has weight the constant 2 (non-unit coefficient)."""
    name = "X+2Y(weight 2)"

    def structures(self, B):
        return [("pt", frozenset(B))] if len(B) == 1 else []

    def weight(self, g):
        (p,) = g[1]
        return pconst(2) if is_y(p) else ONE


class XplusYplusY(Inner):
    """X + Y + Y: two Y-singletons of weight 1 (same inventory as X + Y_2)."""
    name = "X+Y+Y"

    def structures(self, B):
        if len(B) != 1:
            return []
        (p,) = B
        if is_y(p):
            return [("pt", frozenset(B), "a"), ("pt", frozenset(B), "b")]
        return [("pt", frozenset(B), "a")]


class SetsU(Inner):
    """E_+(X + Y), weight u^{#X points}."""
    name = "E+(X+Y)_u"

    def structures(self, B):
        return [("E", frozenset(B))] if B else []

    def weight(self, g):
        return pvar("u", sum(1 for p in g[1] if is_x(p)))


class CycT(Inner):
    """C(X + Y), weight t^{#Y points}."""
    name = "C(X+Y)_t"

    def structures(self, B):
        return [("C", c) for c in cyc_structs(sorted(B))]

    def weight(self, g):
        return pvar("t", len({a for a, _ in g[1] if is_y(a)}))


class Mixed2(Inner):
    """L2(Y) + X.Y + E2(Y): two pure types of the same weight y^2."""
    name = "L2(Y)+XY+E2(Y)"

    def structures(self, B):
        ys = sorted(p for p in B if is_y(p))
        xs = sorted(p for p in B if is_x(p))
        out = []
        if len(ys) == 2 and not xs:
            out += [("L", (ys[0], ys[1])), ("L", (ys[1], ys[0])), ("E2", frozenset(ys))]
        if len(ys) == 1 and len(xs) == 1:
            out.append(("XY", frozenset(B)))
        return out


class OnlyX(Inner):
    """E_+(X): no pure-Y structures (Theorem 4.3's case)."""
    name = "E+(X)"

    def structures(self, B):
        return [("E", frozenset(B))] if B and all(is_x(p) for p in B) else []


# ------------------------------------------------------------ outer species
# An m-sort species on slots (tuple of label sets; labels arbitrary hashables).
class Outer:
    m = 1
    name = "?"

    def structures(self, slots):
        raise NotImplementedError

    def weight(self, f):
        return ONE


class OE(Outer):
    name = "E"

    def structures(self, slots):
        return [frozenset(slots[0])]


class OE2(Outer):
    name = "E2"

    def structures(self, slots):
        return [frozenset(slots[0])] if len(slots[0]) == 2 else []


class OL(Outer):
    name = "L"

    def structures(self, slots):
        return [tuple(p) for p in permutations(sorted(slots[0], key=repr))]


class OC(Outer):
    name = "C"

    def structures(self, slots):
        return cyc_structs(sorted(slots[0], key=repr))


class OSu(Outer):
    """Permutations weighted u^{#cycles}."""
    name = "S_u"

    def structures(self, slots):
        L = sorted(slots[0], key=repr)
        return [frozenset(zip(L, p)) for p in permutations(L)]

    def weight(self, f):
        return pvar("u", n_cycles_of(f))


class OC12(Outer):
    """C(T1 + T2), weight r^{#T2 points}: two slots."""
    m = 2
    name = "C(T1+T2)_r"

    def structures(self, slots):
        return [(c, frozenset(slots[1])) for c in cyc_structs(sorted(slots[0] | slots[1], key=repr))]

    def weight(self, f):
        return pvar("r", len(f[1]))


class OLE(Outer):
    """L(T1) . E(T2): two slots."""
    m = 2
    name = "L(T1).E(T2)"

    def structures(self, slots):
        return [(tuple(p), frozenset(slots[1])) for p in permutations(sorted(slots[0], key=repr))]


# ------------------------------------------------------------ set partitions
def set_partitions(xs):
    xs = list(xs)
    if not xs:
        yield []
        return
    first, rest = xs[0], xs[1:]
    for part in set_partitions(rest):
        for k in range(len(part)):
            yield part[:k] + [part[k] | {first}] + part[k + 1:]
        yield part + [frozenset({first})]


def all_bij(src, dst):
    for img in permutations(dst):
        yield dict(zip(src, img))


# ---------------------------------------------------------------- left side
def composite(F, Gs, U, V):
    """Structures of F(G_1..G_m) on (U, V): (frozenset{(B, j, g)}, f)."""
    pts = list(U) + list(V)
    out = []
    for part in set_partitions(pts):
        part = [frozenset(B) for B in part]
        for chi in product(range(F.m), repeat=len(part)):
            choices = [Gs[chi[a]].structures(B) for a, B in enumerate(part)]
            if any(not c for c in choices):
                continue
            slots = tuple(frozenset(B for a, B in enumerate(part) if chi[a] == j) for j in range(F.m))
            fs = F.structures(slots)
            for gs in product(*choices):
                blocks = frozenset((part[a], chi[a], gs[a]) for a in range(len(part)))
                for f in fs:
                    out.append((blocks, f))
    return out


def composite_weight(F, Gs, s, ny):
    blocks, f = s
    w = F.weight(f)
    for B, j, g in blocks:
        w = pmul(w, Gs[j].weight(g))
    return pmul(w, pvar("y", ny))


def ctype(g, B):
    """Type of a block structure according to Y: orbit under relabelling of its
    Y points onto canonical names ('c', k)."""
    ys = sorted(p for p in B if is_y(p))
    canon = [("c", k) for k in range(len(ys))]
    return frozenset(rename(g, m) for m in all_bij(ys, canon))


def fa_canon(fprime, colours, Npts):
    """Canonical F<A>-structure: orbit of (f, colouring) under relabelling of
    the unlabelled points Npts onto ('n', k)."""
    canon = [("n", k) for k in range(len(Npts))]
    orb = []
    for m in all_bij(Npts, canon):
        orb.append((subst(fprime, m), frozenset((m[p], colours[p]) for p in Npts)))
    return frozenset(orb)


def phi(s, U):
    """The map of Theorem 1 on one representative."""
    blocks, f = s
    Uset = set(U)
    xblocks = [(B, j, g) for B, j, g in blocks if B & Uset]
    pure = [(B, j, g) for B, j, g in blocks if not (B & Uset)]
    lab = {B: ("b", frozenset(B & Uset)) for B, j, g in xblocks}
    tmp = {B: ("q", k) for k, (B, j, g) in enumerate(sorted(pure, key=lambda e: repr(sorted(e[0]))))}
    fprime = subst(f, {**lab, **tmp})
    colours = {tmp[B]: (j, ctype(g, B)) for B, j, g in pure}
    outer = fa_canon(fprime, colours, list(tmp.values()))
    inner = frozenset((lab[B], j, ctype(g, B)) for B, j, g in xblocks)
    return (inner, outer)


def phi_control_labelled(s, U):
    """Control (b): pure blocks keep a label (their rank by least point)."""
    blocks, f = s
    Uset = set(U)
    xblocks = [(B, j, g) for B, j, g in blocks if B & Uset]
    pure = sorted([(B, j, g) for B, j, g in blocks if not (B & Uset)], key=lambda e: min(e[0]))
    lab = {B: ("b", frozenset(B & Uset)) for B, j, g in xblocks}
    tmp = {B: ("n", k) for k, (B, j, g) in enumerate(pure)}
    fprime = subst(f, {**lab, **tmp})
    colours = frozenset((tmp[B], j, ctype(g, B)) for B, j, g in pure)
    inner = frozenset((lab[B], j, ctype(g, B)) for B, j, g in xblocks)
    return (inner, (fprime, colours))


# --------------------------------------------------------------- right side
def type_table(G, xs, maxy):
    """Types of G on (xs, n Y-points), n <= maxy: list of (n, ctype, weight)."""
    out = []
    for n in range(maxy + 1):
        ys = [f"yq{k}" for k in range(n)]
        B = frozenset(xs) | frozenset(ys)
        if not B:
            continue
        seen = {}
        for g in G.structures(B):
            t = ctype(g, B)
            if t not in seen:
                seen[t] = pmul(G.weight(g), pvar("y", n))
        out += [(n, t, w) for t, w in seen.items()]
    return out


def fa_structures(F, slots, A, budget):
    """F<A> on labelled slots with total pure size exactly `budget`.
    A[j] = list of (size, colour, weight).  Returns dict canon -> weight."""
    out = {}

    def rec(j, rem, picks):
        if j == F.m:
            if rem:
                return
            Npts, colours, ext, wcol = [], {}, [], ONE
            for jj, lst in enumerate(picks):
                pts = []
                for (sz, col, w) in lst:
                    p = ("q", len(Npts))
                    Npts.append(p)
                    pts.append(p)
                    colours[p] = (jj, col)
                    wcol = pmul(wcol, w)
                ext.append(frozenset(slots[jj]) | frozenset(pts))
            for f in F.structures(tuple(ext)):
                c = fa_canon(f, colours, Npts)
                w = pmul(F.weight(f), wcol)
                if c in out:
                    check(out[c] == w, "F<A> weight not constant on an orbit")
                out[c] = w
            return
        # choose a multiset of colours for slot j (as a sorted list, order irrelevant)
        Aj = sorted(A[j], key=lambda e: (e[0], repr(e[1])))

        def ms(start, rem2, acc):
            yield rem2, acc
            for k in range(start, len(Aj)):
                if Aj[k][0] <= rem2:
                    yield from ms(k, rem2 - Aj[k][0], acc + [Aj[k]])

        for rem2, acc in ms(0, rem, []):
            rec(j + 1, rem2, picks + [acc])

    rec(0, budget, [])
    return out


def rhs(F, Gs, U, ny):
    """Independent enumeration of F<A>(H^+) on U with y-size exactly ny."""
    A = [[(n, t, w) for n, t, w in type_table(G, [], ny)] for G in Gs]
    out = {}
    for part in set_partitions(list(U)):
        part = [frozenset(B) for B in part]
        for chi in product(range(F.m), repeat=len(part)):
            tabs = [type_table(Gs[chi[a]], sorted(B), ny) for a, B in enumerate(part)]
            if any(not t for t in tabs):
                continue
            for choice in product(*tabs):
                used = sum(c[0] for c in choice)
                if used > ny:
                    continue
                inner = frozenset((("b", part[a]), chi[a], choice[a][1]) for a in range(len(part)))
                win = ONE
                for c in choice:
                    win = pmul(win, c[2])
                slots = tuple(frozenset(("b", part[a]) for a in range(len(part)) if chi[a] == j)
                              for j in range(F.m))
                for c, w in fa_structures(F, slots, A, ny - used).items():
                    key = (inner, c)
                    check(key not in out, "right side enumerated twice")
                    out[key] = pmul(w, win)
    return out


def rhs_control_naive(F, Gs, U, ny):
    """Control (a): Definition 3.25's convention F(H - H(0)), i.e. A := empty."""
    Gp = []
    for G in Gs:
        class Plus(Inner):
            def __init__(self, G):
                self.G = G

            def structures(self, B):
                return self.G.structures(B) if any(is_x(p) for p in B) else []

            def weight(self, g):
                return self.G.weight(g)
        Gp.append(Plus(G))
    return rhs(F, Gp, U, ny)


# ------------------------------------------------------------ main check W1
def W1(F, Gs, boxes, stats):
    for nx, ny in boxes:
        U = [f"x{k}" for k in range(nx)]
        V = [f"y{k}" for k in range(ny)]
        structs = composite(F, Gs, U, V)
        image = {}
        seen = set()
        for s in structs:
            if s in seen:
                continue
            orbit = {rename(s, m) for m in all_bij(V, V)}
            seen |= orbit
            imgs = {phi(t, U) for t in orbit}
            check(len(imgs) == 1, f"phi not constant on an orbit {F.name} {[G.name for G in Gs]} {nx},{ny}")
            (im,) = imgs if len(imgs) == 1 else (next(iter(imgs)),)
            w = composite_weight(F, Gs, s, ny)
            check(im not in image, f"phi not injective {F.name} {[G.name for G in Gs]} {nx},{ny}")
            image[im] = w
            # naturality in U
            for rho in all_bij(U, U):
                check(phi(rename(s, rho), U) == rename(im, rho), "phi not natural")
        R = rhs(F, Gs, U, ny)
        check(set(image) == set(R), f"image != right side {F.name} {[G.name for G in Gs]} {nx},{ny}: "
                                    f"{len(image)} vs {len(R)}")
        for k in image:
            if k in R:
                check(pfreeze(image[k]) == pfreeze(R[k]), f"weight mismatch {F.name} {nx},{ny}")
        stats.append((F.name, tuple(G.name for G in Gs), nx, ny, len(structs), len(image)))
        # control (a): naive F(H^+) differs somewhere
        if any(G.structures(frozenset({"y0"})) or G.structures(frozenset({"y0", "y1"})) for G in Gs):
            N = rhs_control_naive(F, Gs, U, ny)
            if set(N) != set(R) or len(N) != len(R):
                CONTROLS["a"] = CONTROLS.get("a", 0) + 1
        # control (b): labelled pure blocks not constant on orbits
        for s in structs:
            orbit = {rename(s, m) for m in all_bij(V, V)}
            if len({phi_control_labelled(t, U) for t in orbit}) > 1:
                CONTROLS["b"] = CONTROLS.get("b", 0) + 1
                break


# ------------------------------------------------------- W2: series of F<A>
def cycle_type(perm, L):
    seen, ct = set(), {}
    for a in L:
        if a not in seen:
            ln = 0
            while a not in seen:
                seen.add(a)
                a = perm[a]
                ln += 1
            ct[ln] = ct.get(ln, 0) + 1
    return ct


def ZF(F, N):
    """Burnside cycle index of unisort F up to size N: list of (n, cycletype, coeff poly)."""
    terms = []
    for n in range(N + 1):
        L = [f"l{k}" for k in range(n)]
        fs = F.structures((frozenset(L),))
        acc = {}
        for img in permutations(L):
            sigma = dict(zip(L, img))
            fix = pconst(0)
            for f in fs:
                if rename(f, sigma) == f:
                    fix = padd(fix, F.weight(f))
            ct = tuple(sorted(cycle_type(sigma, L).items()))
            acc[ct] = padd(acc.get(ct, {}), fix)
        for ct, c in acc.items():
            if c:
                terms.append((n, ct, {m: v / factorial(n) for m, v in c.items()}))
    return terms


def W2(F, A, D, nmax, adams_only=False):
    """Check sum_{F<A>[n]} w = n! [x^n] Z_F(t_1 = x + p_1, t_l = p_l), y-degree <= D."""
    ok = True
    p = {}
    for l in range(1, nmax + D + 1):
        acc = {}
        for (sz, col, w) in A:
            if adams_only:
                # raise only the variables to the l-th power, keep coefficients
                term = {tuple((v, e * l) for v, e in m): c for m, c in w.items()}
            else:
                term = ppow(w, l)
            acc = padd(acc, term)
        p[l] = ptrunc(acc, "y", D)
    terms = ZF(F, nmax + D)
    for n in range(nmax + 1):
        # coefficient of x^n: choose n of the t_1 factors to be x
        lhs = {}
        for (N, ct, c) in terms:
            ctd = dict(ct)
            k1 = ctd.get(1, 0)
            if k1 < n:
                continue
            # binom(k1, n) * x^n * p_1^{k1-n} * prod_{l>=2} p_l^{c_l}
            from math import comb
            term = pmul(c, pconst(comb(k1, n)))
            term = pmul(term, ppow(p[1], k1 - n))
            for l, cl in ctd.items():
                if l >= 2:
                    term = ptrunc(pmul(term, ppow(p[l], cl)), "y", D)
            lhs = padd(lhs, ptrunc(term, "y", D))
        lhs = {m: v * factorial(n) for m, v in lhs.items()}
        rhsw = {}
        L = frozenset(("b", k) for k in range(n))
        for b in range(D + 1):
            for c, w in fa_structures(F, (L,), [A], b).items():
                rhsw = padd(rhsw, w)
        rhsw = ptrunc(rhsw, "y", D)
        if adams_only:
            if pfreeze(lhs) != pfreeze(rhsw):
                ok = False
        else:
            check(pfreeze(lhs) == pfreeze(rhsw), f"series shift fails for {F.name} n={n}: {lhs} vs {rhsw}")
    return ok


# --------------------------------------------- W3: F<A><B> = F<A+B> (counts)
def W3(F, A, B, nmax, D):
    for n in range(nmax + 1):
        L = frozenset(("b", k) for k in range(n))
        for b in range(D + 1):
            tot_ab = {}
            for c, w in fa_structures(F, (L,), [A + B], b).items():
                tot_ab = padd(tot_ab, w)
            # F<A><B>: B-coloured unlabelled points added to F<A> on L:
            # structure = F<A> on L + Nb, coloured by B, quotient by S(Nb); equal to
            # quotient of (f, A-colours, B-colours) by S(Na) x S(Nb) -- enumerate directly
            tot_seq = {}
            for bb in range(b + 1):
                for nb_pick in multisets(B, bb):
                    Nb = [("p", k) for k in range(len(nb_pick))]
                    seen = set()
                    for c, w in fa_structures(F, (L | frozenset(Nb),), [A], b - bb).items():
                        # orbit under relabelling of Nb respecting the B-colours
                        orb = frozenset(
                            (subst(c, m), frozenset((m[q], nb_pick[i][1]) for i, q in enumerate(Nb)))
                            for m in all_bij(Nb, Nb))
                        if orb in seen:
                            continue
                        seen.add(orb)
                        wb = w
                        for e in nb_pick:
                            wb = pmul(wb, e[2])
                        tot_seq = padd(tot_seq, wb)
            check(pfreeze(tot_ab) == pfreeze(tot_seq), f"F<A><B> != F<A+B> for {F.name} n={n} b={b}")


def multisets(A, size):
    A = sorted(A, key=lambda e: (e[0], repr(e[1])))
    out = []

    def rec(start, rem, acc):
        if rem == 0:
            out.append(acc)
            return
        for k in range(start, len(A)):
            if A[k][0] <= rem:
                rec(k, rem - A[k][0], acc + [A[k]])
    rec(0, size, [])
    return out


# --------------------------------------------------------------------- main
def section(t):
    print(f"\n== {t}")


def main():
    stats = []
    inners = [XplusY(), Xplus2wY(), XplusYplusY(), SetsU(), CycT(), Mixed2(), OnlyX()]
    outers1 = [OE(), OE2(), OL(), OC(), OSu()]
    boxes = [(nx, ny) for nx in range(0, 4) for ny in range(0, 5) if 1 <= nx + ny <= 5]

    section("W1: tau_Y(F(G)) -> F<A>(H+), unisort outer")
    for F in outers1:
        for G in inners:
            W1(F, [G], boxes, stats)
    section("W1: two-slot outer")
    small = [(nx, ny) for nx, ny in boxes if nx + ny <= 3]
    for F in [OC12(), OLE()]:
        for G1, G2 in [(XplusY(), CycT()), (Mixed2(), SetsU()), (OnlyX(), XplusY()), (Xplus2wY(), Mixed2())]:
            W1(F, [G1, G2], small, stats)
    tot_s = sum(r[4] for r in stats)
    tot_o = sum(r[5] for r in stats)
    print(f"  {len(stats)} (F, G, box) cases; {tot_s} composite structures in {tot_o} Y-types")
    print(f"  checks so far: {CHECKS}, failures: {len(FAILURES)}")

    section("W2: Z_{F<A>} = Z_F(t_l + p_l[A]) against Burnside")
    As = {
        "{y}": [(1, "a", pvar("y"))],
        "{2y}": [(1, "a", pmul(pconst(2), pvar("y")))],
        "{y,y}": [(1, "a", pvar("y")), (1, "b", pvar("y"))],
        "{ty, y^2, y^2}": [(1, "a", pmul(pvar("t"), pvar("y"))), (2, "b", pvar("y", 2)), (2, "c", pvar("y", 2))],
        "{(1+t)y}": [(1, "a", padd(pvar("y"), pmul(pvar("t"), pvar("y"))))],
    }
    for F in outers1:
        for nm, A in As.items():
            W2(F, A, D=3 if F.name not in ("S_u", "L", "C") else 2, nmax=2)
    print(f"  checks so far: {CHECKS}, failures: {len(FAILURES)}")
    # control (c): Remark 3.10's shortcut is wrong for non-unit coefficients
    rej = 0
    for F in outers1:
        for nm in ("{2y}", "{(1+t)y}"):
            if not W2(F, As[nm], D=2, nmax=1, adams_only=True):
                rej += 1
    CONTROLS["c"] = rej

    section("W3: F<A><B> = F<A+B>")
    for F in outers1:
        B = [(sz, ("B", col), w) for sz, col, w in As["{ty, y^2, y^2}"]]
        W3(F, As["{y}"], B, nmax=2, D=2)
    print(f"  checks so far: {CHECKS}, failures: {len(FAILURES)}")

    section("Worked values")
    # E(X+Y): tau_Y = E(X) / (1 - y); S(X+Y) = E(C(X+Y)): pure part partitions
    for F, G, nm in [(OE(), XplusY(), "E(X+Y)"), (OE(), CycT(), "E(C_t(X+Y)) = S(X+Y)"),
                     (OE(), Xplus2wY(), "E(X + 2Y)"), (OE(), XplusYplusY(), "E(X + Y + Y)")]:
        row = []
        for ny in range(4):
            tot = {}
            for s in composite(F, [G], [], [f"y{k}" for k in range(ny)]):
                pass
            R = rhs(F, [G], [], ny)
            for w in R.values():
                tot = padd(tot, w)
            row.append(tot)
        print(f"  {nm}, empty X-set, |V| = 0..3: " + "; ".join(
            " + ".join(f"{c}*" + "*".join(f"{v}^{e}" for v, e in m) for m, c in sorted(t.items())) or "0"
            for t in row))

    section("Negative controls (must be rejected)")
    print(f"  (a) F(H - H(0)) in place of F<A>(H+): rejected in {CONTROLS.get('a', 0)} cases")
    print(f"  (b) labelled pure blocks: not constant on an orbit in {CONTROLS.get('b', 0)} cases")
    print(f"  (c) Remark 3.10 shortcut for p_l[A] with non-unit coefficients: rejected in {CONTROLS.get('c', 0)} cases")
    for c in "abc":
        check(CONTROLS.get(c, 0) > 0, f"control {c} not rejected")

    print(f"\nTOTAL checks: {CHECKS}, failures: {len(FAILURES)}")
    for f in FAILURES[:20]:
        print("  FAIL:", f)
    sys.exit(1 if FAILURES else 0)


if __name__ == "__main__":
    main()
