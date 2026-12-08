#!/usr/bin/env python3
"""Witness for library/laws/enriched-tree-lagrange.md.

Explicit species with structures and transport; R-enriched rooted trees in
two independent descriptions; the spine isomorphism, the Lagrange
configurations, the order-natural (Foata) bijection, isomorphism-type counts,
and the cycle-index Lagrange inversion in x1. Every check prints; failures are
counted.  Run: python3 witness.py  (pure Python 3, no dependencies)
"""
import itertools, math, sys
from fractions import Fraction
from functools import lru_cache

CHECKS = 0
FAILS = 0
LOG = []


def check(cond, msg):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print("FAIL:", msg)
    return cond


# ---------------------------------------------------------------- labels
def lk(x):
    """Total sort key on nested labels (ints, strs, frozensets, tuples, None)."""
    if x is None:
        return (0,)
    if isinstance(x, bool):
        return (1, int(x))
    if isinstance(x, int):
        return (2, x)
    if isinstance(x, str):
        return (3, x)
    if isinstance(x, frozenset):
        return (4, tuple(sorted(lk(e) for e in x)))
    if isinstance(x, tuple):
        return (5, tuple(lk(e) for e in x))
    raise TypeError(x)


def fs(*a):
    return frozenset(a)


# A structure is a pair (U, data): U a frozenset of labels.  transport(s, f)
# applies a bijection f (a function on labels) to s.

class Species:
    name = "?"

    def structs(self, U):
        U = frozenset(U)
        key = U
        c = self.__dict__.setdefault("_cache", {})
        if key not in c:
            c[key] = list(self._structs(U))
        return c[key]

    def __repr__(self):
        return self.name


class One(Species):  # 1
    name = "1"

    def _structs(self, U):
        if not U:
            yield (U, None)

    def transport(self, s, f):
        return s


class Const(Species):  # k·1
    def __init__(self, k):
        self.k = k
        self.name = f"{k}"

    def _structs(self, U):
        if not U:
            for i in range(self.k):
                yield (U, i)

    def transport(self, s, f):
        return s


class Xs(Species):
    name = "X"

    def _structs(self, U):
        if len(U) == 1:
            yield (U, None)

    def transport(self, s, f):
        return (frozenset(f(u) for u in s[0]), None)


class E(Species):
    def __init__(self, sizes=None):
        self.sizes = sizes
        self.name = "E" if sizes is None else "E" + "".join(map(str, sorted(sizes)))

    def _structs(self, U):
        if self.sizes is None or len(U) in self.sizes:
            yield (U, None)

    def transport(self, s, f):
        return (frozenset(f(u) for u in s[0]), None)


class L(Species):
    def __init__(self, sizes=None):
        self.sizes = sizes
        self.name = "L" if sizes is None else "L" + "".join(map(str, sorted(sizes)))

    def _structs(self, U):
        if self.sizes is None or len(U) in self.sizes:
            for p in itertools.permutations(sorted(U, key=lk)):
                yield (U, p)

    def transport(self, s, f):
        return (frozenset(f(u) for u in s[0]), tuple(f(u) for u in s[1]))


def canon_cycle(t):
    if not t:
        return t
    i = min(range(len(t)), key=lambda j: lk(t[j]))
    return t[i:] + t[:i]


class C(Species):
    def __init__(self, sizes=None):
        self.sizes = sizes
        self.name = "C" if sizes is None else "C" + "".join(map(str, sorted(sizes)))

    def _structs(self, U):
        if U and (self.sizes is None or len(U) in self.sizes):
            u = sorted(U, key=lk)
            for p in itertools.permutations(u[1:]):
                yield (U, (u[0],) + p)

    def transport(self, s, f):
        return (frozenset(f(u) for u in s[0]), canon_cycle(tuple(f(u) for u in s[1])))


class Perm(Species):  # S, permutations as sets of arrows (a, pi(a))
    name = "S"

    def _structs(self, U):
        u = sorted(U, key=lk)
        for p in itertools.permutations(u):
            yield (U, frozenset(zip(u, p)))

    def transport(self, s, f):
        return (frozenset(f(u) for u in s[0]), frozenset((f(a), f(b)) for a, b in s[1]))


class Sum(Species):
    def __init__(self, *parts):
        self.parts = parts
        self.name = "(" + "+".join(map(repr, parts)) + ")"

    def _structs(self, U):
        for i, P in enumerate(self.parts):
            for s in P.structs(U):
                yield (U, (i, s))

    def transport(self, s, f):
        i, t = s[1]
        t2 = self.parts[i].transport(t, f)
        return (t2[0], (i, t2))


def subsets(U):
    u = sorted(U, key=lk)
    for r in range(len(u) + 1):
        for c in itertools.combinations(u, r):
            yield frozenset(c)


class Prod(Species):
    def __init__(self, F, G):
        self.F, self.G = F, G
        self.name = f"{F!r}·{G!r}"

    def _structs(self, U):
        for T in subsets(U):
            for a in self.F.structs(T):
                for b in self.G.structs(U - T):
                    yield (U, (a, b))

    def transport(self, s, f):
        a, b = s[1]
        a2, b2 = self.F.transport(a, f), self.G.transport(b, f)
        return (a2[0] | b2[0], (a2, b2))


def set_partitions(u):
    u = list(u)
    if not u:
        yield []
        return
    first, rest = u[0], u[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


class Comp(Species):
    """F∘G: an F-structure on a set of G-structures partitioning U (G[∅] = ∅)."""

    def __init__(self, F, G):
        self.F, self.G = F, G
        self.name = f"{F!r}({G!r})"

    def _structs(self, U):
        for p in set_partitions(sorted(U, key=lk)):
            blocks = [frozenset(b) for b in p]
            choices = [self.G.structs(b) for b in blocks]
            for gs in itertools.product(*choices):
                labels = frozenset(gs)
                for a in self.F.structs(labels):
                    yield (U, a)

    def transport(self, s, f):
        a = s[1]
        a2 = self.F.transport(a, lambda g: self.G.transport(g, f))
        return (frozenset(f(u) for u in s[0]), a2)


class Deriv(Species):
    """F′[U] = F[U + {★}]; the star token is unique to this instance."""
    count = 0

    def __init__(self, F):
        self.F = F
        Deriv.count += 1
        self.star = ("*", Deriv.count)
        self.name = f"{F!r}′"

    def _structs(self, U):
        for a in self.F.structs(U | {self.star}):
            yield (U, a)

    def transport(self, s, f):
        st = self.star
        a2 = self.F.transport(s[1], lambda u: st if u == st else f(u))
        return (frozenset(f(u) for u in s[0]), a2)


class Rec(Species):
    """A = X·R(A): the recursive R-enriched rooted trees (root, R(A)-structure)."""

    def __init__(self, R):
        self.R = R
        self.name = f"A_{R!r}"
        self.body = Prod(Xs(), Comp(R, self))

    def _structs(self, U):
        if not U:
            return
        yield from self.body.structs(U)

    def transport(self, s, f):
        return self.body.transport(s, f)


# ------------------------------------------------- parent-map description
class TreeR(Species):
    """R-enriched rooted trees as (root, parent map, R-structure on each fibre).

    Independent of Rec: no recursion through substitution."""

    def __init__(self, R):
        self.R = R
        self.name = f"T_{R!r}"

    def _structs(self, U):
        u = sorted(U, key=lk)
        for r in u:
            rest = [v for v in u if v != r]
            for img in itertools.product(u, repeat=len(rest)):
                p = dict(zip(rest, img))
                ok = True
                for v in rest:  # acyclic: every path reaches r
                    seen, w = set(), v
                    while w != r:
                        if w in seen:
                            ok = False
                            break
                        seen.add(w)
                        w = p[w]
                    if not ok:
                        break
                if not ok:
                    continue
                fib = {x: frozenset(v for v in rest if p[v] == x) for x in u}
                choices = [self.R.structs(fib[x]) for x in u]
                for rs in itertools.product(*choices):
                    yield (U, (r, frozenset(p.items()), frozenset(zip(u, rs))))

    def transport(self, s, f):
        r, p, rs = s[1]
        return (frozenset(f(x) for x in s[0]),
                (f(r), frozenset((f(a), f(b)) for a, b in p),
                 frozenset((f(x), self.R.transport(t, f)) for x, t in rs)))


def tree_to_rec(A, s):
    """TreeR structure -> Rec structure (natural map of Theorem 1)."""
    U, (r, p, rs) = s
    p = dict(p)
    rs = dict(rs)

    def build(x):
        kids = [v for v in p if p[v] == x]
        sub = {v: build(v) for v in kids}
        Ux = frozenset([x]).union(*[sub[v][0] for v in kids]) if kids else frozenset([x])
        rr = A.R.transport(rs[x], lambda v: sub[v])
        return (Ux, ((frozenset([x]), None), (Ux - {x}, rr)))

    return build(r)


def rec_to_tree(A, t):
    U = t[0]
    p, rs = {}, {}

    def walk(t):
        (xU, _), (_, rr) = t[1]
        (x,) = tuple(xU)
        kids = rr[0]  # R-structure's underlying set: the child trees
        root_of = {}
        for c in kids:
            cr = walk(c)
            root_of[c] = cr
            p[cr] = x
        rs[x] = A.R.transport(rr, lambda c: root_of[c])
        return x

    r = walk(t)
    return (U, (r, frozenset(p.items()), frozenset(rs.items())))


# ------------------------------------------------------------- helpers
def perms_of(U):
    u = sorted(U, key=lk)
    for p in itertools.permutations(u):
        d = dict(zip(u, p))
        yield (lambda x, d=d: d.get(x, x))


def orbit_count(Sp, U):
    """Isomorphism types on U, by canonical orbit representatives."""
    seen = set()
    n = 0
    ps = list(perms_of(U))
    for s in Sp.structs(U):
        if s in seen:
            continue
        n += 1
        for f in ps:
            seen.add(Sp.transport(s, f))
    return n


def egf_coeffs(series, N):
    return series


def poly_mul(a, b, N):
    c = [0] * (N + 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[: N + 1 - i]):
                c[i + j] += x * y
    return c


def ogf_of_counts(Sp, N):
    """t^k coefficients of the exponential series: |Sp[k]|/k!."""
    return [Fraction(len(Sp.structs(range(1, k + 1))), math.factorial(k)) for k in range(N + 1)]


# =====================================================================
#  T1: two descriptions of A_R agree, naturally
# =====================================================================
def T1(Rs, N):
    print("== T1: parent-map trees vs recursive A = X·R(A)")
    for R in Rs:
        A, T = Rec(R), TreeR(R)
        for n in range(0, N + 1):
            U = frozenset(range(1, n + 1))
            ts, rs = T.structs(U), A.structs(U)
            check(len(ts) == len(rs), f"T1 count {R} n={n}: {len(ts)} vs {len(rs)}")
            img = [tree_to_rec(A, s) for s in ts]
            check(set(img) == set(rs) and len(set(img)) == len(img), f"T1 bijective {R} n={n}")
            check(all(rec_to_tree(A, tree_to_rec(A, s)) == s for s in ts), f"T1 inverse {R} n={n}")
            if n <= 4:
                for f in perms_of(U):
                    ok = all(tree_to_rec(A, T.transport(s, f)) == A.transport(tree_to_rec(A, s), f) for s in ts)
                    check(ok, f"T1 natural {R} n={n}")
        print(f"  {R}: counts n<=N", [len(A.structs(range(1, n + 1))) for n in range(N + 1)])


# =====================================================================
#  Lagrange: |F(A)[n]| = (n-1)! [t^{n-1}] F'(t) R(t)^n
# =====================================================================
def lagrange_count(F, R, n, power_shift=0):
    N = n
    r = ogf_of_counts(R, N)
    fd = ogf_of_counts(Deriv(F), N)
    pw = [Fraction(1)] + [Fraction(0)] * N
    for _ in range(n + power_shift):
        pw = poly_mul(pw, r, N)
    prod = poly_mul(fd, pw, N)
    return prod[n - 1] * math.factorial(n - 1)


# =====================================================================
#  T2: spine  (F∘A)' ≅ F'(A)·R(A)·L(X·R'(A))   (natural)
# =====================================================================
class Setup:
    def __init__(self, F, R):
        self.F, self.R = F, R
        self.A = Rec(R)
        self.FA = Comp(F, self.A)
        self.src = Deriv(self.FA)
        self.Fd = Deriv(F)
        self.Rd = Deriv(R)
        self.G = Prod(Xs(), Comp(self.Rd, self.A))
        self.P = Prod(Comp(self.Fd, self.A), Comp(R, self.A))
        self.LG = Comp(L(), self.G)
        self.SG = Comp(Perm(), self.G)
        self.tgtL = Prod(self.P, self.LG)
        self.tgtS = Prod(self.P, self.SG)


def has(U, x):
    return x in U


def spine(S, s):
    """(F∘A)'-structure -> P·L(G)-structure."""
    star = S.src.star
    V, t = s
    a = t[1]  # F-structure on the set of A-trees (labels)
    trees = a[0]
    (T0,) = [T for T in trees if star in T[0]]
    fpart = S.F.transport(a, lambda T: S.Fd.star if T == T0 else T)
    others = trees - {T0}
    Fw = (frozenset().union(*[T[0] for T in others]) if others else frozenset(), (others, fpart))
    spine_els = []
    T = T0
    while True:
        (xU, _), (restU, rr) = T[1]
        (x,) = tuple(xU)
        if x == star:
            rpart = (restU, rr)
            break
        kids = rr[0]
        (Cc,) = [c for c in kids if star in c[0]]
        rd = S.R.transport(rr, lambda c: S.Rd.star if c == Cc else c)
        oth = kids - {Cc}
        oU = frozenset().union(*[c[0] for c in oth]) if oth else frozenset()
        g = (xU | oU, ((xU, None), (oU, (oth, rd))))
        spine_els.append(g)
        T = Cc
    Ls = tuple(spine_els)
    LU = frozenset().union(*[g[0] for g in Ls]) if Ls else frozenset()
    lg = (LU, (frozenset(Ls), Ls))
    P = (Fw[0] | rpart[0], (Fw, rpart))
    return (V, (P, lg))


def unspine(S, y):
    star = S.src.star
    V, (P, lg) = y
    _, (Fw, rpart) = P
    Ls = lg[1][1]
    # rebuild T0 from the bottom
    T = (rpart[0] | {star}, ((frozenset([star]), None), rpart))
    for g in reversed(Ls):
        (xU, _), (oU, (_, rd)) = g[1]
        C_ = T
        rr = S.R.transport(rd, lambda c: C_ if c == S.Rd.star else c)
        U = xU | oU | C_[0]
        T = (U, ((xU, None), (U - xU, rr)))
    T0 = T
    a = S.F.transport(Fw[1][1], lambda c: T0 if c == S.Fd.star else c)
    return (V, (V | {star}, a))


def T2(pairs, N):
    print("== T2: spine (F∘A)' ≅ F'(A)·R(A)·L(X·R'(A))")
    for F, R in pairs:
        S = Setup(F, R)
        for m in range(0, N):
            V = frozenset(range(1, m + 1))
            src = S.src.structs(V)
            tgt = S.tgtL.structs(V)
            img = [spine(S, s) for s in src]
            check(len(src) == len(tgt), f"T2 count F={F} R={R} m={m}: {len(src)} vs {len(tgt)}")
            check(set(img) == set(tgt) and len(set(img)) == len(img), f"T2 bijective F={F} R={R} m={m}")
            check(all(unspine(S, spine(S, s)) == s for s in src), f"T2 inverse F={F} R={R} m={m}")
            check(all(spine(S, unspine(S, y)) == y for y in tgt), f"T2 inverse' F={F} R={R} m={m}")
            if m <= 4:
                for f in perms_of(V):
                    ok = all(spine(S, S.src.transport(s, f)) == S.tgtL.transport(spine(S, s), f) for s in src)
                    check(ok, f"T2 natural F={F} R={R} m={m}")
            # Lagrange count
            n = m + 1
            lc = lagrange_count(F, R, n)
            check(lc == len(src), f"Lagrange count F={F} R={R} n={n}: {lc} vs {len(src)}")
        print(f"  F={F} R={R}: |(F∘A)'[m]| m<N =", [len(S.src.structs(range(1, m + 1))) for m in range(N)])


# =====================================================================
#  T3: Lagrange configurations  Λ ≅ F'(A)·R(A)·S(X·R'(A))   (natural)
# =====================================================================
class Lam(Species):
    """Λ_{F,R}[V]: W ⊆ V, an F'-structure on W, g : V∖W → V+{★},
    and an R-structure on every fibre g^{-1}(u), u ∈ V+{★}."""

    def __init__(self, S):
        self.S = S
        self.star = S.src.star  # the extra vertex ★
        self.name = "Λ"

    def _structs(self, V):
        S = self.S
        cod = sorted(V, key=lk) + [self.star]
        for W in subsets(V):
            rest = sorted(V - W, key=lk)
            for f in S.Fd.structs(W):
                for img in itertools.product(cod, repeat=len(rest)):
                    g = dict(zip(rest, img))
                    fib = {u: frozenset(v for v in rest if g[v] == u) for u in cod}
                    for rs in itertools.product(*[S.R.structs(fib[u]) for u in cod]):
                        yield (V, (f, frozenset(g.items()), frozenset(zip(cod, rs))))

    def transport(self, s, h):
        S = self.S
        st = self.star
        hh = lambda u: st if u == st else h(u)
        f, g, rs = s[1]
        return (frozenset(h(v) for v in s[0]),
                (S.Fd.transport(f, h), frozenset((h(a), hh(b)) for a, b in g),
                 frozenset((hh(u), S.R.transport(t, h)) for u, t in rs)))


def lam_decompose(S, lam, s):
    """Λ -> P·S(G)."""
    st = lam.star
    V, (f, g, rs) = s
    g = dict(g)
    rs = dict(rs)
    # vertices on cycles
    on_cycle = set()
    for v in g:
        seen = []
        w = v
        while w in g and w not in seen:
            seen.append(w)
            w = g[w]
        if w in g:  # w is on a cycle
            i = seen.index(w)
            on_cycle.update(seen[i:])
    memo = {}

    def tree(x):  # A-tree rooted at a non-cycle vertex x
        if x in memo:
            return memo[x]
        kids = [v for v in g if g[v] == x]
        sub = {v: tree(v) for v in kids}
        U = frozenset([x]).union(*[sub[v][0] for v in kids])
        rr = S.R.transport(rs[x], lambda v: sub[v])
        memo[x] = (U, ((frozenset([x]), None), (U - {x}, rr)))
        return memo[x]

    W = f[0]
    Ftrees = {w: tree(w) for w in W}
    fpart = S.Fd.transport(f, lambda w: Ftrees[w])
    FU = frozenset().union(*[Ftrees[w][0] for w in W]) if W else frozenset()
    Fw = (FU, fpart)
    kids = [v for v in g if g[v] == st]
    sub = {v: tree(v) for v in kids}
    rU = frozenset().union(*[sub[v][0] for v in kids]) if kids else frozenset()
    rpart = (rU, S.R.transport(rs[st], lambda v: sub[v]))
    Gs = {}
    for c in on_cycle:
        pred = [v for v in g if g[v] == c and v in on_cycle]
        assert len(pred) == 1
        pr = pred[0]
        ks = [v for v in g if g[v] == c and v != pr]
        sb = {v: tree(v) for v in ks}
        oU = frozenset().union(*[sb[v][0] for v in ks]) if ks else frozenset()
        rd = S.R.transport(rs[c], lambda v: S.Rd.star if v == pr else sb[v])
        Gs[c] = (frozenset([c]) | oU, ((frozenset([c]), None), (oU, (frozenset(sb.values()), rd))))
    arrows = frozenset((Gs[c], Gs[g[c]]) for c in on_cycle)
    SU = frozenset().union(*[Gs[c][0] for c in on_cycle]) if on_cycle else frozenset()
    sg = (SU, (frozenset(Gs.values()), arrows))
    P = (Fw[0] | rpart[0], (Fw, rpart))
    return (V, (P, sg))


def T3(pairs, N):
    print("== T3: Lagrange configurations Λ ≅ F'(A)·R(A)·S(X·R'(A))")
    for F, R in pairs:
        S = Setup(F, R)
        lam = Lam(S)
        for m in range(0, N):
            V = frozenset(range(1, m + 1))
            ls = lam.structs(V)
            n = m + 1
            check(len(ls) == lagrange_count(F, R, n), f"T3 |Λ| = Lagrange F={F} R={R} n={n}")
            tgt = S.tgtS.structs(V)
            img = [lam_decompose(S, lam, s) for s in ls]
            check(set(img) == set(tgt) and len(set(img)) == len(img) == len(tgt),
                  f"T3 bijective F={F} R={R} m={m}")
            if m <= 4:
                for f in perms_of(V):
                    ok = all(lam_decompose(S, lam, lam.transport(s, f)) == S.tgtS.transport(lam_decompose(S, lam, s), f) for s in ls)
                    check(ok, f"T3 natural F={F} R={R} m={m}")
        print(f"  F={F} R={R}: |Λ[m]| m<N =", [len(lam.structs(range(1, m + 1))) for m in range(N)])


# =====================================================================
#  T4: Foata, L(G) ≅ S(G) on ordered labels; composite Lagrange bijection
# =====================================================================
def leader(g):
    return max(g[0], key=lk)


def foata(S, y):
    """P·L(G) -> P·S(G): cut the sequence before each left-to-right maximum of leaders."""
    V, (P, lg) = y
    Ls = lg[1][1]
    cycles, cur, best = [], [], None
    for g in Ls:
        if best is None or lk(leader(g)) > lk(best):
            if cur:
                cycles.append(cur)
            cur = [g]
            best = leader(g)
        else:
            cur.append(g)
    if cur:
        cycles.append(cur)
    arrows = frozenset((c[i], c[(i + 1) % len(c)]) for c in cycles for i in range(len(c)))
    return (V, (P, (lg[0], (frozenset(Ls), arrows))))


def unfoata(S, y):
    V, (P, sg) = y
    els, arrows = sg[1]
    nxt = dict(arrows)
    cycles, done = [], set()
    for g in els:
        if g in done:
            continue
        c = [g]
        done.add(g)
        h = nxt[g]
        while h != g:
            c.append(h)
            done.add(h)
            h = nxt[h]
        i = max(range(len(c)), key=lambda j: lk(leader(c[j])))
        cycles.append(c[i:] + c[:i])
    cycles.sort(key=lambda c: lk(leader(c[0])))
    Ls = tuple(x for c in cycles for x in c)
    return (V, (P, (sg[0], (frozenset(Ls), Ls))))


def T4(pairs, N):
    print("== T4: Foata on ordered labels; explicit Lagrange bijection (F∘A)' -> Λ")
    for F, R in pairs:
        S = Setup(F, R)
        lam = Lam(S)
        for m in range(0, N):
            V = frozenset(range(1, m + 1))
            tl = S.tgtL.structs(V)
            ts = set(S.tgtS.structs(V))
            img = [foata(S, y) for y in tl]
            check(set(img) == ts and len(set(img)) == len(img), f"T4 foata bijective F={F} R={R} m={m}")
            check(all(unfoata(S, foata(S, y)) == y for y in tl), f"T4 foata inverse F={F} R={R} m={m}")
            # order-preserving relabelling V -> V' (shift and stretch): natural
            f_ord = lambda x: 10 * x + 3
            ok = all(foata(S, S.tgtL.transport(y, f_ord)) == S.tgtS.transport(foata(S, y), f_ord) for y in tl)
            check(ok, f"T4 foata natural for order-preserving maps F={F} R={R} m={m}")
            # composite Lagrange bijection
            ls = set(lam.structs(V))
            dec = set(lam_decompose(S, lam, s) for s in ls)
            imgd = set(foata(S, spine(S, s)) for s in S.src.structs(V))
            check(imgd == dec, f"T4 composite (F∘A)' -> P·S(G) = image of Λ, F={F} R={R} m={m}")
        print(f"  F={F} R={R}: ok up to m={N-1}")


def foata_not_natural():
    """A transposition breaks the Foata map (it is not a species isomorphism)."""
    print("== T4b: the Foata map is not natural for all bijections")
    S = Setup(Xs(), E())
    V = frozenset([1, 2])
    bad = 0
    for y in S.tgtL.structs(V):
        f = lambda x: {1: 2, 2: 1}.get(x, x)
        if foata(S, S.tgtL.transport(y, f)) != S.tgtS.transport(foata(S, y), f):
            bad += 1
    check(bad > 0, "T4b Foata fails naturality under the transposition (1 2)")
    print("  structures where (1 2) breaks commutation:", bad)


# =====================================================================
#  T5: isomorphism types: (F∘A)' vs Λ, exact first difference
# =====================================================================
def lowest(Sp, N):
    for k in range(N + 1):
        if Sp.structs(range(1, k + 1)):
            return k
    return None


def T5(pairs, N):
    print("== T5: isomorphism types of (F∘A)' and Λ; predicted first difference")
    for F, R in pairs:
        S = Setup(F, R)
        lam = Lam(S)
        a_types = [orbit_count(S.src, frozenset(range(1, m + 1))) for m in range(N)]
        l_types = [orbit_count(lam, frozenset(range(1, m + 1))) for m in range(N)]
        # independent route: type counts of P·L(G) and P·S(G) by the structures
        pl = [orbit_count(S.tgtL, frozenset(range(1, m + 1))) for m in range(N)]
        ps = [orbit_count(S.tgtS, frozenset(range(1, m + 1))) for m in range(N)]
        check(a_types == pl and l_types == ps, f"T5 types transfer along T2/T3 F={F} R={R}")
        # prediction
        i = next((k for k in range(1, N + 2) if F.structs(range(1, k + 1))), None)
        r0 = len(R.structs(()))
        j = next((k for k in range(1, N + 2) if R.structs(range(1, k + 1))), None)
        degenerate = (i is None) or r0 == 0 or (j is None)
        if degenerate:
            check(a_types == l_types, f"T5 degenerate case isomorphic types F={F} R={R}")
            pred = "equal (degenerate)"
        else:
            d = (i - 1) + 2 * j
            tF = orbit_count(Deriv(F), frozenset(range(1, i)))
            tR = orbit_count(Deriv(R), frozenset(range(1, j)))
            amount = tF * r0 * tR
            pred = f"first difference at m={d}, Λ exceeds by {amount}"
            for m in range(N):
                if m < d:
                    check(a_types[m] == l_types[m], f"T5 equal below m={d} F={F} R={R} m={m}")
                elif m == d:
                    check(l_types[m] - a_types[m] == amount, f"T5 amount F={F} R={R}: {l_types[m]-a_types[m]} vs {amount}")
        print(f"  F={F} R={R}: types (F∘A)' {a_types}  Λ {l_types}; {pred}")


# =====================================================================
#  T6: cycle index; Lagrange in x1 over Q[[x2, x3, ...]]
# =====================================================================
W = 7  # weight bound


def cyc_type(perm, U):
    seen, ct = set(), []
    for u in U:
        if u in seen:
            continue
        k, w = 0, u
        while w not in seen:
            seen.add(w)
            w = perm[w]
            k += 1
        ct.append(k)
    return ct


def mono(ct):
    e = [0] * W
    for k in ct:
        e[k - 1] += 1
    return tuple(e)


def weight(m):
    return sum((k + 1) * e for k, e in enumerate(m))


def burnside_Z(Sp, nmax):
    """Z_F from explicit fixed points, sum over all permutations."""
    Z = {}
    for n in range(nmax + 1):
        U = list(range(1, n + 1))
        structs = Sp.structs(U)
        for p in itertools.permutations(U):
            d = dict(zip(U, p))
            f = lambda x, d=d: d.get(x, x)
            fix = sum(1 for s in structs if Sp.transport(s, f) == s)
            if fix:
                m = mono(cyc_type(d, U))
                Z[m] = Z.get(m, 0) + Fraction(fix, math.factorial(n))
    return {m: c for m, c in Z.items() if c}


def padd(a, b, s=1):
    c = dict(a)
    for m, x in b.items():
        c[m] = c.get(m, 0) + s * x
        if c[m] == 0:
            del c[m]
    return c


def pmul(a, b, wmax=W):
    c = {}
    for m1, x in a.items():
        w1 = weight(m1)
        for m2, y in b.items():
            if w1 + weight(m2) > wmax:
                continue
            m = tuple(i + j for i, j in zip(m1, m2))
            c[m] = c.get(m, 0) + x * y
    return {m: v for m, v in c.items() if v}


def pscale(a, s):
    return {m: v * s for m, v in a.items() if v * s}


def ppow(a, k, wmax=W):
    r = {tuple([0] * W): Fraction(1)}
    for _ in range(k):
        r = pmul(r, a, wmax)
    return r


def pk(a, k):
    """Z(x_k, x_2k, ...): the k-th plethystic power, truncated."""
    out = {}
    for m, v in a.items():
        e = [0] * W
        ok = True
        for i, x in enumerate(m):
            if x:
                j = (i + 1) * k
                if j > W:
                    ok = False
                    break
                e[j - 1] += x
        if ok and weight(tuple(e)) <= W:
            out[tuple(e)] = out.get(tuple(e), 0) + v
    return out


def plethysm(ZF, ZG):
    """Z_F(Z_G, Z_G^(2), ...) for ZG without constant term."""
    pows = {k: pk(ZG, k) for k in range(1, W + 1)}
    out = {}
    for m, v in ZF.items():
        t = {tuple([0] * W): v}
        for i, e in enumerate(m):
            if e:
                t = pmul(t, ppow(pows[i + 1], e))
        out = padd(out, t)
    return out


def x1():
    e = [0] * W
    e[0] = 1
    return {tuple(e): Fraction(1)}


def ZA_iterate(ZR):
    Z = {}
    for _ in range(W + 1):
        Z = pmul(x1(), plethysm(ZR, Z))
    return Z


def split_x1(Z):
    """Z as {a: coefficient polynomial in x2.. (monomials with e1 = 0)}."""
    out = {}
    for m, v in Z.items():
        a = m[0]
        r = (0,) + m[1:]
        out.setdefault(a, {})[r] = v
    return out


def ZA_lagrange(ZR, ZAk=None):
    """x1-Lagrange: [x1^a] Z_A = (1/a) [y^{a-1}] Φ(y)^a, Φ(y) = Z_R(y, Z_A^(2), ...).
    Z_A^(k), k >= 2, are needed only to weight W, which uses Z_A to weight W/2:
    computed recursively by the same formula."""
    @lru_cache(None)
    def ZA_upto(w):
        if w <= 0:
            return ()
        lower = dict(ZA_upto(w // 2))
        # Φ as polynomial in y with coefficients in Q[x2..]: substitute
        pows = {k: pk(lower, k) for k in range(2, W + 1)}
        Phi = {}  # y-degree -> poly
        for m, v in ZR.items():
            t = {tuple([0] * W): v}
            for i, e in enumerate(m[1:], start=1):
                if e:
                    t = pmul(t, ppow(pows[i + 1], e, w), w)
            Phi.setdefault(m[0], {})
            Phi[m[0]] = padd(Phi[m[0]], t)
        res = {}
        for a in range(1, w + 1):
            # [y^{a-1}] Φ(y)^a via truncated y-polynomial product
            cur = {0: {tuple([0] * W): Fraction(1)}}
            for _ in range(a):
                nxt = {}
                for d1, p1 in cur.items():
                    for d2, p2 in Phi.items():
                        if d1 + d2 > a - 1:
                            continue
                        q = pmul(p1, p2, w - a)
                        nxt[d1 + d2] = padd(nxt.get(d1 + d2, {}), q)
                cur = nxt
            coef = cur.get(a - 1, {})
            for m, v in coef.items():
                mm = (a,) + m[1:]
                if weight(mm) <= w:
                    res[mm] = res.get(mm, 0) + v / a
        return tuple(sorted((m, v) for m, v in res.items() if v))

    return dict(ZA_upto(W))


def T6(Rs, nmax):
    print("== T6: cycle index of A_R: Burnside (explicit trees) vs plethystic iteration vs x1-Lagrange")
    for R in Rs:
        ZR = burnside_Z(R, W)
        ZA_it = ZA_iterate(ZR)
        ZA_lg = ZA_lagrange(ZR)
        ZA_b = burnside_Z(TreeR(R), nmax)
        trunc = lambda Z, n: {m: v for m, v in Z.items() if sum(m[k] * (k + 1) for k in range(W)) <= n}
        check(ZA_it == ZA_lg, f"T6 iteration = x1-Lagrange to weight {W}, R={R}")
        check(trunc(ZA_it, nmax) == ZA_b, f"T6 Burnside = iteration to degree {nmax}, R={R}")
        print(f"  R={R}: {len(ZA_lg)} monomials to weight {W}; Burnside agrees to degree {nmax}")


def T6F(pairs, nmax):
    print("== T6F: Z_{F(A)} by x1-Lagrange vs Burnside on explicit F∘A")
    for F, R in pairs:
        ZR = burnside_Z(R, W)
        ZF = burnside_Z(F, W)
        ZA = ZA_lagrange(ZR)
        # x1-Lagrange for F(A): [x1^a] = (1/a)[y^{a-1}] Ψ'(y) Φ(y)^a, a>=1; a=0: Ψ(0)
        pows = {k: pk(ZA, k) for k in range(2, W + 1)}

        def ycoef(Z):
            out = {}
            for m, v in Z.items():
                t = {tuple([0] * W): v}
                for i, e in enumerate(m[1:], start=1):
                    if e:
                        t = pmul(t, ppow(pows[i + 1], e))
                out[m[0]] = padd(out.get(m[0], {}), t)
            return out

        Phi, Psi = ycoef(ZR), ycoef(ZF)
        dPsi = {d - 1: pscale(p, d) for d, p in Psi.items() if d >= 1}
        res = {}
        for m, v in Psi.get(0, {}).items():
            res[m] = res.get(m, 0) + v
        for a in range(1, W + 1):
            cur = dict(dPsi)
            for _ in range(a):
                nxt = {}
                for d1, p1 in cur.items():
                    for d2, p2 in Phi.items():
                        if d1 + d2 > a - 1:
                            continue
                        nxt[d1 + d2] = padd(nxt.get(d1 + d2, {}), pmul(p1, p2, W - a))
                cur = nxt
            for m, v in cur.get(a - 1, {}).items():
                mm = (a,) + m[1:]
                if weight(mm) <= W:
                    res[mm] = res.get(mm, 0) + v / a
        res = {m: v for m, v in res.items() if v}
        ZFA_pl = plethysm(ZF, ZA)
        check(res == ZFA_pl, f"T6F x1-Lagrange = plethysm, F={F} R={R}")
        ZFA_b = burnside_Z(Comp(F, Rec(R)), nmax)
        trunc = {m: v for m, v in res.items() if weight(m) <= nmax}
        check(trunc == ZFA_b, f"T6F x1-Lagrange = Burnside to degree {nmax}, F={F} R={R}")
        print(f"  F={F} R={R}: agree (plethysm to weight {W}, Burnside to degree {nmax})")


# =====================================================================
#  mutations
# =====================================================================
def mutations():
    print("== mutations (each must be detected)")
    det = []
    # M1: R^{n-1} in place of R^n
    F, R = Xs(), E()
    m1 = any(lagrange_count(F, R, n, power_shift=-1) != len(Deriv(Comp(F, Rec(R))).structs(range(1, n))) for n in range(2, 6))
    det.append(("M1 Lagrange with R^(n-1)", m1))
    # M2: Foata cutting at every element (identity cycles) is not a bijection
    S = Setup(Xs(), E())
    V = frozenset(range(1, 4))
    def bad_foata(y):
        Vv, (P, lg) = y
        Ls = lg[1][1]
        return (Vv, (P, (lg[0], (frozenset(Ls), frozenset((g, g) for g in Ls)))))
    img = [bad_foata(y) for y in S.tgtL.structs(V)]
    m2 = len(set(img)) != len(img) or not set(img) <= set(S.tgtS.structs(V))
    det.append(("M2 Foata without cycles", m2))
    # M3: x1-Lagrange ignoring the plethystic terms (Z_A^(k) := 0 for k >= 2)
    ZR = burnside_Z(E(), W)
    ZR0 = {m: v for m, v in ZR.items() if all(e == 0 for e in m[1:])}
    m3 = ZA_lagrange(ZR0) != ZA_iterate(ZR)
    det.append(("M3 x1-Lagrange without plethystic terms", m3))
    # M4: claim (F∘A)' and Λ have the same isomorphism types for F = X, R = E
    S = Setup(Xs(), E())
    lam = Lam(S)
    V = frozenset(range(1, 3))
    m4 = orbit_count(S.src, V) != orbit_count(lam, V)
    det.append(("M4 'Lagrange identity is an isomorphism' (F=X, R=E, m=2)", m4))
    # M5: spine with the order reversed (star end first) is not natural? it is a different
    # bijection to the same target; instead: spine forgetting the R'-star (using R instead of R')
    # yields structures outside the target.
    S = Setup(Xs(), L())
    V = frozenset(range(1, 3))
    tgt = set(S.tgtL.structs(V))
    def bad_spine(s):
        y = spine(S, s)
        Vv, (P, lg) = y
        Ls = tuple(reversed(lg[1][1]))
        return (Vv, (P, (lg[0], (frozenset(Ls), Ls))))
    nat = all(bad_spine(S.src.transport(s, f)) == S.tgtL.transport(bad_spine(s), f) for s in S.src.structs(V) for f in perms_of(V))
    m5 = (len({bad_spine(s) for s in S.src.structs(V)}) == len(S.src.structs(V))) and nat
    # reversing the spine is another natural bijection: recorded as a control, not a mutation
    det.append(("C5 control: reversed spine is also natural (expected True)", m5))
    for name, d in det:
        print(f"  {name}: {'detected' if d else 'NOT DETECTED'}" if not name.startswith("C") else f"  {name}: {d}")
        check(d, name)


def main():
    global W
    Rs = [E(), E({0, 1, 2}), Sum(One(), Xs()), L(), Sum(One(), C()), Sum(One(), E({2})),
          Sum(Const(2), Xs()), E({1, 2}), Sum(One(), Prod(Xs(), Xs()))]
    T1(Rs, 5)
    pairs = [(Xs(), E()), (E(), E()), (E({2}), E()), (C(), E()), (L(), Sum(One(), Xs())),
             (Xs(), L()), (E(), Sum(One(), C())), (Xs(), Sum(Const(2), Xs())),
             (E({2}), Sum(One(), E({2}))), (Sum(One(), Xs()), E({1, 2})), (One(), E()),
             (Xs(), One()), (L(), Const(2)), (Xs(), Sum(One(), Prod(Xs(), Xs())))]
    T2(pairs, 5)
    T3(pairs, 5)
    T4(pairs, 5)
    foata_not_natural()
    T5(pairs, 5)
    T6([E(), L(), Sum(One(), Xs()), Sum(One(), C()), E({0, 2}), Sum(Const(2), Xs())], 6)
    T6F([(E(), E()), (C(), E()), (E({2}), L()), (L(), Sum(One(), Xs()))], 5)
    mutations()
    print(f"\nchecks: {CHECKS}, failures: {FAILS}")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
