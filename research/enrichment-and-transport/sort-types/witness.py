#!/usr/bin/env python3
"""Finite witness for library/laws/sort-types.md (bll-2013 Ex. 3.28).

Types according to a sort for R-weighted k-sort species: transport of
tau_{X_i;x_i}F, the weighted fixed-type identity behind (3.15) in k sorts,
iterated passage, compatibility with product, other-sort derivative,
other-sort pointing and substitution in another sort, failures for the
cartesian product and the derivative in the passed sort, summability.

Pure Python. Exhaustive on every box of the stated bounds. Run:
    python3 witness.py
Finite checks corroborate the record's proofs; they do not prove laws.
"""
from fractions import Fraction
from itertools import permutations, product, combinations
from math import factorial
import sys

CHECKS = 0
FAILURES = []


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILURES.append(msg)


# ---------------------------------------------------------------- polynomials
class P:
    """Polynomial with Fraction coefficients; monomial = sorted tuple of (var, exp)."""

    __slots__ = ("d",)

    def __init__(self, d=None):
        self.d = {m: c for m, c in (d or {}).items() if c != 0}

    @staticmethod
    def const(c):
        return P({(): Fraction(c)})

    @staticmethod
    def var(v, e=1):
        return P({((v, e),): Fraction(1)}) if e else P.const(1)

    def __add__(self, o):
        d = dict(self.d)
        for m, c in o.d.items():
            d[m] = d.get(m, 0) + c
        return P(d)

    def __mul__(self, o):
        if not isinstance(o, P):
            return P({m: c * o for m, c in self.d.items()})
        d = {}
        for m1, c1 in self.d.items():
            for m2, c2 in o.d.items():
                e = dict(m1)
                for v, k in m2:
                    e[v] = e.get(v, 0) + k
                m = tuple(sorted(e.items()))
                d[m] = d.get(m, 0) + c1 * c2
        return P(d)

    def __eq__(self, o):
        return self.d == o.d

    def __hash__(self):
        return hash(tuple(sorted(self.d.items())))

    def __repr__(self):
        if not self.d:
            return "0"
        return " + ".join(
            f"{c}*" + "*".join(f"{v}^{e}" for v, e in m) if m else f"{c}"
            for m, c in sorted(self.d.items())
        )

    def subs1(self, v):
        """Set variable v := 1."""
        d = {}
        for m, c in self.d.items():
            m2 = tuple((w, e) for w, e in m if w != v)
            d[m2] = d.get(m2, 0) + c
        return P(d)


ZERO = P()
ONE = P.const(1)


def psum(it):
    s = P()
    for p in it:
        s = s + p
    return s


# ------------------------------------------------------------ canonical keys
def key(o):
    if isinstance(o, frozenset):
        return ("S", tuple(sorted(key(x) for x in o)))
    if isinstance(o, tuple):
        return ("T", tuple(key(x) for x in o))
    return ("A", repr(o))


# --------------------------------------------------------- k-sets, bijections
def kset(sizes, tag=""):
    return tuple(tuple(f"{'xyzw'[j]}{tag}{m}" for m in range(n)) for j, n in enumerate(sizes))


def all_bij(src, dst):
    for img in permutations(dst):
        yield dict(zip(src, img))


def all_multibij(U, V):
    for parts in product(*[list(all_bij(a, b)) for a, b in zip(U, V)]):
        yield tuple(parts)


def ident(U):
    return tuple({a: a for a in Ui} for Ui in U)


def compose(s1, s2):
    """s1 after s2."""
    return tuple({a: f1[f2[a]] for a in f2} for f1, f2 in zip(s1, s2))


# ------------------------------------------------------------------- species
class Species:
    """k-sort R-weighted species given by explicit structures and transports."""

    def __init__(self, k, name):
        self.k, self.name = k, name

    def structures(self, U):  # list of hashable structures
        raise NotImplementedError

    def weight(self, s, U):
        raise NotImplementedError

    def transport(self, sig, s, U):
        raise NotImplementedError

    def fixw(self, sig, U):
        return psum(self.weight(s, U) for s in self.structures(U) if self.transport(sig, s, U) == s)


class Phi(Species):
    """Functions U_X -> U_Y, weight t^{|image|}."""

    def __init__(self):
        super().__init__(2, "Phi_t")

    def structures(self, U):
        X, Y = U
        return [frozenset(zip(X, img)) for img in product(Y, repeat=len(X))]

    def weight(self, s, U):
        return P.var("t", len({b for _, b in s}))

    def transport(self, sig, s, U):
        return frozenset((sig[0][a], sig[1][b]) for a, b in s)


class Perm(Species):
    """Permutations of U_X + U_Y, weight u^{#cycles}."""

    def __init__(self):
        super().__init__(2, "S_u(X+Y)")

    def structures(self, U):
        pts = U[0] + U[1]
        return [frozenset(zip(pts, img)) for img in permutations(pts)]

    def weight(self, s, U):
        pi = dict(s)
        seen, c = set(), 0
        for a in pi:
            if a not in seen:
                c += 1
                while a not in seen:
                    seen.add(a)
                    a = pi[a]
        return P.var("u", c)

    def transport(self, sig, s, U):
        m = {**sig[0], **sig[1]}
        return frozenset((m[a], m[b]) for a, b in s)


class Graph(Species):
    """Simple graphs on U_X whose edges are labelled bijectively by U_Y; weight t^{#isolated}."""

    def __init__(self):
        super().__init__(2, "Gamma_t")

    def structures(self, U):
        X, Y = U
        edges = [frozenset(e) for e in combinations(X, 2)]
        out = []
        for es in combinations(edges, len(Y)):
            for img in permutations(es):
                out.append(frozenset(zip(Y, img)))
        return out

    def weight(self, s, U):
        used = set().union(*[e for _, e in s]) if s else set()
        return P.var("t", len([a for a in U[0] if a not in used]))

    def transport(self, sig, s, U):
        return frozenset((sig[1][l], frozenset(sig[0][a] for a in e)) for l, e in s)


class H3(Species):
    """Three sorts: (f : U_Z -> U_X, relation R in U_X x U_Y), weight t^{|R|}."""

    def __init__(self):
        super().__init__(3, "H3_t")

    def structures(self, U):
        X, Y, Z = U
        pairs = list(product(X, Y))
        out = []
        for img in product(X, repeat=len(Z)):
            f = frozenset(zip(Z, img))
            for r in range(len(pairs) + 1):
                for R in combinations(pairs, r):
                    out.append((f, frozenset(R)))
        return out

    def weight(self, s, U):
        return P.var("t", len(s[1]))

    def transport(self, sig, s, U):
        f, R = s
        return (frozenset((sig[2][c], sig[0][a]) for c, a in f),
                frozenset((sig[0][a], sig[1][b]) for a, b in R))


class OnlyY(Species):
    """Two-sort species with structures only when U_X is empty: L2(Y), E2(Y), Y*Y, E_u(Y)."""

    def __init__(self, kind):
        super().__init__(2, kind)
        self.kind = kind

    def structures(self, U):
        X, Y = U
        if X:
            return []
        if self.kind in ("L2", "YY"):
            return [tuple(p) for p in permutations(Y)] if len(Y) == 2 else []
        if self.kind == "E2":
            return [frozenset(Y)] if len(Y) == 2 else []
        if self.kind == "Eu":
            return [frozenset(Y)]
        raise ValueError

    def weight(self, s, U):
        return P.var("u", len(U[1])) if self.kind == "Eu" else ONE

    def transport(self, sig, s, U):
        if isinstance(s, tuple):
            return tuple(sig[1][b] for b in s)
        return frozenset(sig[1][b] for b in s)


# Y*Y as a product of singletons is the same set of structures as L2(Y) on two
# points (ordered pair (first factor, second factor)); kept as one class.


class Product(Species):
    def __init__(self, F, G):
        super().__init__(F.k, f"({F.name}).({G.name})")
        self.F, self.G = F, G

    def dissections(self, U):
        per = []
        for Ui in U:
            opts = []
            for r in range(len(Ui) + 1):
                for A in combinations(Ui, r):
                    opts.append((A, tuple(a for a in Ui if a not in A)))
            per.append(opts)
        for choice in product(*per):
            yield tuple(c[0] for c in choice), tuple(c[1] for c in choice)

    def structures(self, U):
        out = []
        for V, W in self.dissections(U):
            for f in self.F.structures(V):
                for g in self.G.structures(W):
                    out.append((tuple(frozenset(a) for a in V), tuple(frozenset(b) for b in W), f, g))
        return out

    def _sub(self, sig, A):
        return tuple({a: s[a] for a in Ai} for s, Ai in zip(sig, A))

    def weight(self, s, U):
        V, W, f, g = s
        V = tuple(tuple(sorted(a)) for a in V)
        W = tuple(tuple(sorted(b)) for b in W)
        return self.F.weight(f, V) * self.G.weight(g, W)

    def transport(self, sig, s, U):
        V, W, f, g = s
        Vt = tuple(tuple(sorted(a)) for a in V)
        Wt = tuple(tuple(sorted(b)) for b in W)
        return (tuple(frozenset(sg[a] for a in Ai) for sg, Ai in zip(sig, V)),
                tuple(frozenset(sg[b] for b in Bi) for sg, Bi in zip(sig, W)),
                self.F.transport(self._sub(sig, Vt), f, Vt),
                self.G.transport(self._sub(sig, Wt), g, Wt))


class Cartesian(Species):
    def __init__(self, F, G):
        super().__init__(F.k, f"({F.name})x({G.name})")
        self.F, self.G = F, G

    def structures(self, U):
        return [(f, g) for f in self.F.structures(U) for g in self.G.structures(U)]

    def weight(self, s, U):
        return self.F.weight(s[0], U) * self.G.weight(s[1], U)

    def transport(self, sig, s, U):
        return (self.F.transport(sig, s[0], U), self.G.transport(sig, s[1], U))


STAR = "*"


class Deriv(Species):
    """Partial derivative in sort j: F[U + {*}_j]."""

    def __init__(self, F, j):
        super().__init__(F.k, f"d_{j}({F.name})")
        self.F, self.j = F, j

    def ext(self, U):
        return tuple(Ui + (STAR,) if i == self.j else Ui for i, Ui in enumerate(U))

    def ext_sig(self, sig):
        return tuple({**s, STAR: STAR} if i == self.j else s for i, s in enumerate(sig))

    def structures(self, U):
        return self.F.structures(self.ext(U))

    def weight(self, s, U):
        return self.F.weight(s, self.ext(U))

    def transport(self, sig, s, U):
        return self.F.transport(self.ext_sig(sig), s, self.ext(U))


class Point(Species):
    """Pointing in sort j: F[U] x U_j."""

    def __init__(self, F, j):
        super().__init__(F.k, f"p_{j}({F.name})")
        self.F, self.j = F, j

    def structures(self, U):
        return [(f, a) for f in self.F.structures(U) for a in U[self.j]]

    def weight(self, s, U):
        return self.F.weight(s[0], U)

    def transport(self, sig, s, U):
        return (self.F.transport(sig, s[0], U), sig[self.j][s[1]])


# --------------------------------------------- passage to types (the object)
class Types(Species):
    """tau_{X_I; x_I} F, truncated to |U_i| <= N for i in I.

    Structures on a (k - |I|)-set W: canonical representatives (min key) of
    orbits of prod_{i in I} S(V_i) on F[W (+) V], V_i = (v_i0, ..., v_i(n-1)).
    Weight v(s) * prod x_i^{n_i}; transport along rho: canon(F[rho (+) Id](s)).
    """

    def __init__(self, F, I, N, names=None):
        I = tuple(sorted(I))
        super().__init__(F.k - len(I), f"tau_{I}({F.name})")
        self.F, self.I, self.N = F, I, N
        self.names = names or tuple(f"x{i}" for i in I)
        self.others = [j for j in range(F.k) if j not in I]
        self._cache = {}

    def full(self, W, ns):
        U, it = [], iter(W)
        for j in range(self.F.k):
            if j in self.I:
                U.append(tuple(f"v{j}_{m}" for m in range(ns[self.I.index(j)])))
            else:
                U.append(next(it))
        return tuple(U)

    def groups(self, U):
        """All multibijections fixing the non-I sorts and permuting the I sorts."""
        per = []
        for j in range(self.F.k):
            if j in self.I:
                per.append(list(all_bij(U[j], U[j])))
            else:
                per.append([{a: a for a in U[j]}])
        return [tuple(c) for c in product(*per)]

    def canon(self, s, U):
        return min((self.F.transport(g, s, U) for g in self.groups(U)), key=key)

    def boxes(self):
        return list(product(range(self.N + 1), repeat=len(self.I)))

    def structures(self, W):
        ck = tuple(W)
        if ck in self._cache:
            return self._cache[ck]
        out = []
        base = sum(len(Wj) for Wj in W)
        for ns in self.boxes():
            if base + sum(ns) > self.N:
                continue  # the total-size bound of the witness
            U = self.full(W, ns)
            reps = {}
            for s in self.F.structures(U):
                c = self.canon(s, U)
                reps[key(c)] = c
            out.extend((ns, reps[kk]) for kk in sorted(reps))
        self._cache[ck] = out
        return out

    def weight(self, st, W):
        ns, s = st
        w = self.F.weight(s, self.full(W, ns))
        for nm, n in zip(self.names, ns):
            w = w * P.var(nm, n)
        return w

    def lift(self, rho, W, ns):
        U = self.full(W, ns)
        sig, it = [], iter(rho)
        for j in range(self.F.k):
            sig.append({a: a for a in U[j]} if j in self.I else next(it))
        return tuple(sig), U

    def transport(self, rho, st, W):
        ns, s = st
        sig, U = self.lift(rho, W, ns)
        Ut = tuple(tuple(sig[j][a] for a in U[j]) for j in range(self.F.k))
        return (ns, self.canon(self.F.transport(sig, s, U), self._img(Ut, U, sig)))

    def _img(self, Ut, U, sig):
        # the image k-set, with the I sorts unchanged
        return tuple(tuple(sorted(sig[j][a] for a in U[j])) for j in range(self.F.k))


def other_boxes(k, total):
    return [b for b in product(range(total + 1), repeat=k) if sum(b) <= total]


# ===================================================================== checks
def section(title):
    print(f"\n== {title}")


def W1_transport(F, i, total):
    """tau's transport: constant on classes, functorial, weight-preserving."""
    T = Types(F, (i,), total)
    for ob in other_boxes(F.k - 1, total):
        W = kset(ob)
        maxn = total - sum(ob)
        sts = [st for st in T.structures(W) if st[0][0] <= maxn]
        rhos = list(all_multibij(W, W))
        # a relabelling to a different k-set as well
        W2 = kset(ob, tag="r")
        ren = tuple(dict(zip(a, b)) for a, b in zip(W, W2))
        for st in sts:
            ns, s = st
            check(T.weight(st, W) == T.weight(T.transport(ren, st, W), W2), f"W1 weight ren {F.name}")
        for rho in rhos:
            for ns in T.boxes():
                if ns[0] > maxn:
                    continue
                sig, U = T.lift(rho, W, ns)
                for s in F.structures(U):
                    a = T.transport(rho, (ns, T.canon(s, U)), W)
                    b = (ns, T.canon(F.transport(sig, s, U), U))
                    check(a == b, f"W1 well-defined {F.name} i={i} {ob}")
            for st in sts:
                check(T.weight(T.transport(rho, st, W), W) == T.weight(st, W), f"W1 weight {F.name}")
        if len(rhos) <= 24:
            for r1 in rhos:
                for r2 in rhos:
                    r12 = compose(r1, r2)
                    for st in sts:
                        check(T.transport(r12, st, W) == T.transport(r1, T.transport(r2, st, W), W),
                              f"W1 functorial {F.name}")
        for st in sts:
            check(T.transport(ident(W), st, W) == st, f"W1 identity {F.name}")


def W2_fixed_types(F, i, total, controls):
    """Weighted fixed-type identity behind (3.15), each rho and each n_i:
    sum_{tau-types t, |V| = n, rho t = t} v(t) = (1/n!) sum_theta |Fix F[rho (+) theta]|_v.
    Summed against x_i^n this is Z_{tau F} = Z_F(..., x_{i,m} := x_i^m, ...)."""
    T = Types(F, (i,), total)
    for ob in other_boxes(F.k - 1, total):
        W = kset(ob)
        for rho in all_multibij(W, W):
            for n in range(total - sum(ob) + 1):
                ns = (n,)
                sig, U = T.lift(rho, W, ns)
                lhs = psum(T.F.weight(s, U) for (m, s) in T.structures(W)
                           if m == ns and T.transport(rho, (m, s), W) == (m, s))
                thetas = list(all_bij(U[i], U[i]))
                rhs = P()
                wrong_a = P()
                for th in thetas:
                    full = tuple(th if j == i else sig[j] for j in range(F.k))
                    fw = F.fixw(full, U)
                    rhs = rhs + fw
                    # control (a): x_{i,m} := x_i  ->  weight x_i^{#cycles(theta)} instead of x_i^n
                    cyc = n_cycles(th)
                    wrong_a = wrong_a + fw * P.var("x", cyc)
                rhs = rhs * Fraction(1, factorial(n))
                wrong_a = wrong_a * Fraction(1, factorial(n))
                check(lhs == rhs, f"W2 {F.name} i={i} ob={ob} n={n} rho={rho}")
                ident_i = tuple({a: a for a in U[i]} if j == i else sig[j] for j in range(F.k))
                wrong_b = F.fixw(ident_i, U)
                controls["b"].append(wrong_b == lhs)
                controls["a"].append(wrong_a == lhs * P.var("x", n))


def n_cycles(perm):
    seen, c = set(), 0
    for a in perm:
        if a not in seen:
            c += 1
            while a not in seen:
                seen.add(a)
                a = perm[a]
    return c


def W3_iterated(F, total, controls):
    """tau_Y tau_Z H ~ tau_{Y,Z} H ~ tau_Z tau_Y H, natural in X, weight-preserving."""
    TYZ = Types(F, (1, 2), total, names=("y", "z"))
    TZ = Types(F, (2,), total, names=("z",))
    TY_TZ = Types(TZ, (1,), total, names=("y",))   # TZ has sorts (X, Y): Y is its index 1
    TY = Types(F, (1,), total, names=("y",))
    TZ_TY = Types(TY, (1,), total, names=("z",))   # TY has sorts (X, Z): Z is its index 1

    def cmap(T2, order, W, st):
        ns_outer, (ns_inner, s) = st
        nY, nZ = (ns_outer[0], ns_inner[0]) if order == "YZ" else (ns_inner[0], ns_outer[0])
        Uin = T2.F.full(T2.full(W, ns_outer), ns_inner)
        U = TYZ.full(W, (nY, nZ))
        sig = tuple(dict(zip(a, b)) for a, b in zip(Uin, U))
        return ((nY, nZ), TYZ.canon(F.transport(sig, s, Uin), U))

    for nx in range(total + 1):
        W = kset((nx,))
        budget = total - nx
        direct = {}
        for (ns, s) in TYZ.structures(W):
            if sum(ns) <= budget:
                direct[key((ns, s))] = TYZ.weight((ns, s), W)
        for order, T2 in (("YZ", TY_TZ), ("ZY", TZ_TY)):
            image = {}
            sts = [st for st in T2.structures(W) if st[0][0] + st[1][0][0] <= budget]
            for st in sts:
                kk = key(cmap(T2, order, W, st))
                check(kk not in image, f"W3 injective {order}")
                image[kk] = T2.weight(st, W)
            check(set(image) == set(direct), f"W3 bijective {order} nx={nx}")
            for kk, w in image.items():
                if kk in direct:
                    check(w == direct[kk], f"W3 weight {order}")
            for rho in all_multibij(W, W):
                for st in sts:
                    lhs = cmap(T2, order, W, T2.transport(rho, st, W))
                    rhs = TYZ.transport(rho, cmap(T2, order, W, st), W)
                    check(lhs == rhs, f"W3 natural {order}")


def W3c_control(F, total, controls):
    """Control (c): sum over |U_Z| of |tau_Y H[U_X, U_Z]| in place of |tau_{Y,Z} H[U_X]|."""
    TYZ = Types(F, (1, 2), total, names=("y", "z"))
    TY = Types(F, (1,), total, names=("y",))
    for nx in range(total + 1):
        W = kset((nx,))
        budget = total - nx
        direct = sum(1 for (ns, s) in TYZ.structures(W) if sum(ns) <= budget)
        single = 0
        for nz in range(budget + 1):
            Wz = (W[0], kset((0, 0, nz))[2])
            single += sum(1 for (ns, s) in TY.structures(Wz) if ns[0] + nz <= budget)
        controls["c"].append(single == direct)


def W4_product(F, G, total):
    """tau_Y(F.G) ~ tau_Y F . tau_Y G by (class of (D, f, g)) -> (U-dissection, class f, class g)."""
    FG = Product(F, G)
    T = Types(FG, (1,), total)
    TF, TG = Types(F, (1,), total), Types(G, (1,), total)
    PT = Product(TF, TG)
    for nx in range(total + 1):
        W = kset((nx,))
        budget = total - nx
        image = {}
        for (ns, s) in T.structures(W):
            if ns[0] > budget:
                continue
            U = T.full(W, ns)
            V, Wd, f, g = s
            VU = tuple(tuple(sorted(a)) for a in V)
            WU = tuple(tuple(sorted(b)) for b in Wd)
            # every member of the class maps to the same triple
            imgs = set()
            for gamma in T.groups(U):
                s2 = FG.transport(gamma, s, U)
                V2, W2, f2, g2 = s2
                V2U = tuple(tuple(sorted(a)) for a in V2)
                W2U = tuple(tuple(sorted(b)) for b in W2)
                cf = canon_relabel(TF, F, f2, V2U)
                cg = canon_relabel(TG, G, g2, W2U)
                imgs.add((frozenset(V2[0]), cf, cg))
            check(len(imgs) == 1, "W4 well-defined")
            (img,) = imgs
            check(img not in image, "W4 injective")
            image[img] = T.weight((ns, s), W)
        # target: pairs (X-dissection, tau F structure, tau G structure)
        target = {}
        for (A, B) in [(A, tuple(a for a in W[0] if a not in A)) for r in range(nx + 1)
                       for A in combinations(W[0], r)]:
            for stf in TF.structures((A,)):
                for stg in TG.structures((B,)):
                    if stf[0][0] + stg[0][0] > budget:
                        continue
                    target[(frozenset(A), (stf[0], key(stf[1])), (stg[0], key(stg[1])))] = \
                        TF.weight(stf, (A,)) * TG.weight(stg, (B,))
        check(set(image) == set(target), f"W4 bijective nx={nx}")
        for kk in image:
            if kk in target:
                check(image[kk] == target[kk], "W4 weight")


def canon_relabel(TF, F, f, VU):
    """Class of an F-structure on (A, V1) in TF's canonical labels: (ns, key(canon))."""
    n = len(VU[1])
    U = TF.full((VU[0],), (n,))
    sig = (dict(zip(VU[0], U[0])), dict(zip(VU[1], U[1])))
    return ((n,), key(TF.canon(F.transport(sig, f, VU), U)))


def W5_other_sort(F, total):
    """tau_Y(d_X F) = d_X(tau_Y F) and tau_Y(F^{.X}) ~ (tau_Y F)^{.X}, as species, with transport."""
    T1 = Types(Deriv(F, 0), (1,), total)
    T2 = Deriv(Types(F, (1,), total + 1), 0)
    for nx in range(total):
        W = kset((nx,))
        A = [st for st in T1.structures(W) if st[0][0] <= total - nx - 1]
        B = [st for st in T2.structures(W) if st[0][0] <= total - nx - 1]
        check(sorted(map(key, A)) == sorted(map(key, B)), f"W5 deriv sets nx={nx}")
        for st in A:
            check(T1.weight(st, W) == T2.weight(st, W), "W5 deriv weight")
            for rho in all_multibij(W, W):
                check(T1.transport(rho, st, W) == T2.transport(rho, st, W), "W5 deriv transport")
    T3 = Types(Point(F, 0), (1,), total)
    T4 = Point(Types(F, (1,), total), 0)
    for nx in range(total + 1):
        W = kset((nx,))
        A = [st for st in T3.structures(W) if st[0][0] <= total - nx]
        B = [st for st in T4.structures(W) if st[0][0][0] <= total - nx]
        # map: class of (f, a) -> (class of f, a); a is of sort X, untouched by S(V)
        img = {}
        for (ns, (f, a)) in A:
            U = T3.full(W, ns)
            k = ((ns, Types(F, (1,), total).canon(f, U)), a)
            check(key(k) not in img, "W5 point injective")
            img[key(k)] = T3.weight((ns, (f, a)), W)
        check(set(img) == {key(b) for b in B}, f"W5 point bijective nx={nx}")
        for b in B:
            check(img.get(key(b)) == T4.weight(b, W), "W5 point weight")


class SubstX(Species):
    """F(G(X), Y): F two-sort (X, Y) outer, G one-sort weighted in X; Y kept."""

    def __init__(self, F, G):
        super().__init__(2, f"{F.name}(G,Y)")
        self.F, self.G = F, G

    def structures(self, U):
        X, Y = U
        out = []
        for pi in set_partitions(X):
            blocks = [tuple(b) for b in pi]
            for gs in product(*[self.G.structures((b,)) for b in blocks]):
                cls = tuple(frozenset(b) for b in blocks)
                for f in self.F.structures((cls, Y)):
                    out.append((frozenset(zip(cls, gs)), f))
        return out

    def weight(self, s, U):
        gs, f = s
        w = self.F.weight(f, (tuple(b for b, _ in gs), U[1]))
        for b, g in gs:
            w = w * self.G.weight(g, (tuple(sorted(b)),))
        return w

    def transport(self, sig, s, U):
        gs, f = s
        bmap = {b: frozenset(sig[0][a] for a in b) for b, _ in gs}
        newgs = frozenset((bmap[b], self.G.transport(({a: sig[0][a] for a in b},), g, (tuple(sorted(b)),)))
                          for b, g in gs)
        cls = tuple(b for b, _ in gs)
        return (newgs, self.F.transport((bmap, sig[1]), f, (cls, U[1])))


class Subst1(Species):
    """One-sort substitution A(G): A one-sort (tau_Y F), G one-sort."""

    def __init__(self, A, G):
        super().__init__(1, f"{A.name}o{G.name}")
        self.A, self.G = A, G

    def structures(self, U):
        (X,) = U
        out = []
        for pi in set_partitions(X):
            blocks = [tuple(b) for b in pi]
            for gs in product(*[self.G.structures((b,)) for b in blocks]):
                cls = tuple(frozenset(b) for b in blocks)
                for a in self.A.structures((cls,)):
                    out.append((frozenset(zip(cls, gs)), a))
        return out

    def weight(self, s, U):
        gs, a = s
        w = self.A.weight(a, (tuple(b for b, _ in gs),))
        for b, g in gs:
            w = w * self.G.weight(g, (tuple(sorted(b)),))
        return w

    def transport(self, sig, s, U):
        gs, a = s
        bmap = {b: frozenset(sig[0][x] for x in b) for b, _ in gs}
        newgs = frozenset((bmap[b], self.G.transport(({x: sig[0][x] for x in b},), g, (tuple(sorted(b)),)))
                          for b, g in gs)
        return (newgs, self.A.transport((bmap,), a, (tuple(b for b, _ in gs),)))


def set_partitions(xs):
    xs = list(xs)
    if not xs:
        yield []
        return
    first, rest = xs[0], xs[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


class CycW(Species):
    """One-sort cyclic orders, weight s^{|U|}  (a non-trivially weighted inner species, G(0) = 0)."""

    def __init__(self):
        super().__init__(1, "C_s")

    def structures(self, U):
        (X,) = U
        if not X:
            return []
        first, rest = X[0], X[1:]
        return [frozenset(zip((first,) + p, p + (first,))) for p in permutations(rest)]

    def weight(self, c, U):
        return P.var("s", len(U[0]))

    def transport(self, sig, c, U):
        return frozenset((sig[0][a], sig[0][b]) for a, b in c)


def W6_subst(F, G, total):
    """tau_Y(F(G(X), Y)) ~ (tau_Y F)(G(X)) by class of (pi, (g_B), f) -> (pi, (g_B), class of f)."""
    S = SubstX(F, G)
    T = Types(S, (1,), total)
    TF = Types(F, (1,), total)
    R = Subst1(TF, G)

    def cmap(W, ns, s):
        U = T.full(W, ns)
        gs, f = s
        cls = tuple(sorted((b for b, _ in gs), key=key))
        Ucls = TF.full((cls,), ns)
        fc = TF.canon(F.transport((dict(zip(cls, cls)), dict(zip(U[1], Ucls[1]))), f, (cls, U[1])), Ucls)
        return (gs, (ns, fc))

    for nx in range(total + 1):
        W = kset((nx,))
        budget = total - nx
        img = {}
        sts = [(ns, s) for (ns, s) in T.structures(W) if ns[0] <= budget]
        for (ns, s) in sts:
            U = T.full(W, ns)
            outs = {key(cmap(W, ns, S.transport(g, s, U))) for g in T.groups(U)}
            check(len(outs) == 1, "W6 well-defined")
            o = key(cmap(W, ns, s))
            check(o not in img, "W6 injective")
            img[o] = T.weight((ns, s), W)
        tgt = {}
        for st in R.structures(W):
            if st[1][0][0] <= budget:
                tgt[key(st)] = R.weight(st, W)
        check(set(img) == set(tgt), f"W6 bijective nx={nx}")
        for kk, w in img.items():
            if kk in tgt:
                check(tgt[kk] == w, "W6 weight")
        for rho in all_multibij(W, W):
            for (ns, s) in sts:
                a = cmap(W, ns, T.transport(rho, (ns, s), W)[1])
                b = R.transport(rho, cmap(W, ns, s), W)
                check(key(a) == key(b), "W6 natural")


class PhiPlus(Phi):
    """Phi_t restricted to a non-empty X-part, so that tau_Y PhiPlus has no structure on the empty set."""

    def __init__(self):
        Species.__init__(self, 2, "Phi_t+")

    def structures(self, U):
        return Phi.structures(self, U) if U[0] else []


class PermPlus(Perm):
    """S_u(X+Y) restricted to a non-empty X-part."""

    def __init__(self):
        Species.__init__(self, 2, "S_u(X+Y)+")

    def structures(self, U):
        return Perm.structures(self, U) if U[0] else []


class SetW(Species):
    """One-sort sets, weight 1."""

    def __init__(self):
        super().__init__(1, "E")

    def structures(self, U):
        return [frozenset(U[0])]

    def weight(self, s, U):
        return ONE

    def transport(self, sig, s, U):
        return frozenset(sig[0][a] for a in s)


class SubstOuter(Species):
    """A(G): A one-sort outer, G two-sort (X, Y) with no structure whose X-part is empty.
    Blocks are labelled by their full point sets; transport maps a block to its image."""

    def __init__(self, A, G):
        super().__init__(2, f"{A.name}o{G.name}")
        self.A, self.G = A, G

    def structures(self, U):
        X, Y = U
        out = []
        for pi in set_partitions(X):
            pi = [tuple(b) for b in pi]
            for assign in product(range(len(pi)), repeat=len(Y)):
                parts = [(b, tuple(y for y, a in zip(Y, assign) if a == j)) for j, b in enumerate(pi)]
                for gs in product(*[self.G.structures(p) for p in parts]):
                    labels = tuple(frozenset(bu + bv) for bu, bv in parts)
                    for a in self.A.structures((labels,)):
                        out.append((frozenset(zip(labels, gs)), a))
        return out

    @staticmethod
    def split(lab, U):
        return (tuple(sorted(a for a in lab if a in U[0])), tuple(sorted(a for a in lab if a in U[1])))

    def weight(self, s, U):
        gs, a = s
        w = self.A.weight(a, (tuple(l for l, _ in gs),))
        for l, g in gs:
            w = w * self.G.weight(g, self.split(l, U))
        return w

    def transport(self, sig, s, U):
        gs, a = s
        m = {**sig[0], **sig[1]}
        lmap = {l: frozenset(m[p] for p in l) for l, _ in gs}
        newgs = frozenset((lmap[l], self.G.transport(tuple({p: sg[p] for p in part} for sg, part in
                                                          zip(sig, self.split(l, U))), g, self.split(l, U)))
                          for l, g in gs)
        return (newgs, self.A.transport((lmap,), a, (tuple(l for l, _ in gs),)))


def W6b_subst_into(A, G, total):
    """tau_Y(A(G)) ~ A(tau_Y G) when tau_Y G has no structure on the empty set:
    class of (blocks, (g_B), a) -> (X-parts of blocks, (class of g_B), a relabelled to X-parts)."""
    S = SubstOuter(A, G)
    T = Types(S, (1,), total)
    TG = Types(G, (1,), total)
    R = Subst1(A, TG)

    def cmap(W, ns, s):
        U = T.full(W, ns)
        gs, a = s
        lab2x = {l: frozenset(p for p in l if p in U[0]) for l, _ in gs}
        newgs = []
        for l, g in gs:
            bu, bv = SubstOuter.split(l, U)
            n = len(bv)
            B = tuple(sorted(lab2x[l]))
            UB = TG.full((B,), (n,))
            sigB = (dict(zip(bu, bu)), dict(zip(bv, UB[1])))
            newgs.append((lab2x[l], ((n,), TG.canon(G.transport(sigB, g, (bu, bv)), UB))))
        labels = tuple(l for l, _ in gs)
        a2 = A.transport(({l: lab2x[l] for l in labels},), a, (labels,))
        return (frozenset(newgs), a2)

    for nx in range(1, total + 1):
        W = kset((nx,))
        budget = total - nx
        img = {}
        sts = [(ns, s) for (ns, s) in T.structures(W) if ns[0] <= budget]
        for (ns, s) in sts:
            U = T.full(W, ns)
            outs = {key(cmap(W, ns, S.transport(g, s, U))) for g in T.groups(U)}
            check(len(outs) == 1, "W6b well-defined")
            o = key(cmap(W, ns, s))
            check(o not in img, "W6b injective")
            img[o] = T.weight((ns, s), W)
        tgt = {}
        for st in R.structures(W):
            if sum(t[0][0] for _, t in st[0]) <= budget:
                tgt[key(st)] = R.weight(st, W)
        check(set(img) == set(tgt), f"W6b bijective {A.name} nx={nx}")
        for kk, w in img.items():
            if kk in tgt:
                check(tgt[kk] == w, "W6b weight")
        for rho in all_multibij(W, W):
            for (ns, s) in sts:
                a = cmap(W, ns, T.transport(rho, (ns, s), W)[1])
                b = R.transport(rho, cmap(W, ns, s), W)
                check(key(a) == key(b), "W6b natural")


def inventory_by_n(T, W, N):
    out = {}
    for (ns, s) in T.structures(W):
        if ns[0] <= N:
            out[ns[0]] = out.get(ns[0], P()) + T.F.weight(s, T.full(W, ns))
    return out


def W7_failures(total):
    """The passage is not a congruence for x or for d/dY: tau_Y L2 = tau_Y E2 (= y^2, one type),
    but tau_Y(L2 x L2) != tau_Y(E2 x L2) and tau_Y(L2') != tau_Y(E2')."""
    L2, E2 = OnlyY("L2"), OnlyY("E2")
    W = kset((0,))
    tL, tE = Types(L2, (1,), total), Types(E2, (1,), total)
    check(inventory_by_n(tL, W, total) == inventory_by_n(tE, W, total) == {2: ONE}, "W7 tau L2 = tau E2")
    a = inventory_by_n(Types(Cartesian(L2, L2), (1,), total), W, total)
    b = inventory_by_n(Types(Cartesian(E2, L2), (1,), total), W, total)
    results = {"LxL": a, "ExL": b}
    check(a == {2: P.const(2)} and b == {2: P.const(1)}, "W7 cartesian values")
    da = inventory_by_n(Types(Deriv(L2, 1), (1,), total), W, total)
    db = inventory_by_n(Types(Deriv(E2, 1), (1,), total), W, total)
    check(da == {1: P.const(2)} and db == {1: P.const(1)}, "W7 derivative values")
    results["dL2"], results["dE2"] = da, db
    pa = inventory_by_n(Types(Point(L2, 1), (1,), total), W, total)
    pb = inventory_by_n(Types(Point(E2, 1), (1,), total), W, total)
    check(pa == {2: P.const(2)} and pb == {2: P.const(1)}, "W7 pointing values")
    results["pL2"], results["pE2"] = pa, pb
    return results


def W8_summability(K):
    """Gamma_mult on two vertices: exactly one Y-type for every number of edges (not polynomial);
    E_u(Y): summable at y = 1 though not polynomial; Y*Y: tau_Y at y = 1 is 1, F(X, 0) = 0."""
    out = {}
    # multigraphs on {a, b} with k labelled edges, no loops: each edge joins a and b
    for k in range(K + 1):
        V = tuple(f"e{m}" for m in range(k))
        structs = [frozenset((e, frozenset("ab")) for e in V)]
        out[k] = len(structs)  # one structure, hence one type
        check(len(structs) == 1, "W8 multigraph type")
    Eu = OnlyY("Eu")
    inv = inventory_by_n(Types(Eu, (1,), K), kset((0,)), K)
    check(all(inv[n] == P.var("u", n) for n in range(K + 1)), "W8 E_u")
    YY = OnlyY("YY")
    inv2 = inventory_by_n(Types(YY, (1,), K), kset((0,)), K)
    check(inv2 == {2: ONE}, "W8 Y*Y")
    return out, inv, inv2


def main():
    total = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    controls = {"a": [], "b": [], "c": []}
    species2 = [Phi(), Perm(), Graph()]
    section("W1 transport of tau_{X_i} F: well-defined, functorial, weight-preserving")
    for F in species2:
        for i in (0, 1):
            W1_transport(F, i, total)
    for i in (0, 1, 2):
        W1_transport(H3(), i, total)
    print(f"checks so far {CHECKS}, failures {len(FAILURES)}")
    section("W2 weighted fixed-type identity ((3.15) in k sorts with weights)")
    for F in species2:
        for i in (0, 1):
            W2_fixed_types(F, i, total, controls)
    for i in (0, 1, 2):
        W2_fixed_types(H3(), i, total, controls)
    W2_fixed_types(Product(Phi(), Graph()), 1, total, controls)
    print(f"checks so far {CHECKS}, failures {len(FAILURES)}")
    section("W3 iterated passage on the three-sort H3")
    W3_iterated(H3(), total, controls)
    W3c_control(H3(), 4, controls)
    print(f"checks so far {CHECKS}, failures {len(FAILURES)}")
    section("W4 product")
    W4_product(Phi(), Graph(), total)
    W4_product(Perm(), Phi(), 3)
    print(f"checks so far {CHECKS}, failures {len(FAILURES)}")
    section("W5 derivative and pointing in the other sort")
    for F in species2:
        W5_other_sort(F, total)
    print(f"checks so far {CHECKS}, failures {len(FAILURES)}")
    section("W6 substitution in the other sort")
    W6_subst(Phi(), CycW(), total)
    W6_subst(Graph(), CycW(), total)
    W6b_subst_into(CycW(), PhiPlus(), total)
    W6b_subst_into(SetW(), PhiPlus(), total)
    W6b_subst_into(CycW(), PermPlus(), total)
    print(f"checks so far {CHECKS}, failures {len(FAILURES)}")
    section("W7 failures for x and d/dY")
    r = W7_failures(total)
    for k_, v in r.items():
        print(f"  {k_}: {v}")
    section("W8 summability")
    mg, inv, inv2 = W8_summability(6)
    print(f"  Gamma_mult on two vertices, types per number of edges k<=6: {mg}")
    print(f"  tau_Y E_u(Y) on the empty X-set, by |V|: {inv}")
    print(f"  tau_Y (Y*Y) on the empty X-set: {inv2}; F(X,0) = 0 under Definition 3.25")
    section("negative controls (each must be rejected somewhere)")
    for c, vals in controls.items():
        rejected = not all(vals)
        print(f"  control ({c}): {len(vals)} comparisons, rejected: {rejected}")
        check(rejected, f"control {c} not rejected")
    print(f"\nTOTAL checks {CHECKS}, failures {len(FAILURES)}")
    for f in FAILURES[:20]:
        print("  FAIL", f)
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
