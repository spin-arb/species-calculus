#!/usr/bin/env python3
"""Finite witness for library/laws/derivative-calculus.md.

Species are explicit finite structure sets on sort-labelled finite sets, with transport.
A label is a pair (name, sort), sort 0 = X, sort 1 = Y. Every structure is hashable.

Checks (frozen in log.md):
  W1  explicit multisort chain-rule map
        d/dX F(G, H)  ->  F_X(G, H) . dG/dX  +  F_Y(G, H) . dH/dX
      well defined, injective, onto, natural under every multibijection, and weight-preserving
      with commutative weights;
  W2  sum and Leibniz rules as the instances F = X + Y and F = X.Y of the same map;
  W3  single-sort specialisation against exponential-series derivatives computed independently;
  W4  naturally ordered outer species with noncommutative word weights: the same map is
      two-sided weight-preserving (left . hole . right); its abelianisation is W1's weight;
  W5  negative controls: the one-sided noncommutative form fails on a stated instance, and a
      deliberately wrong map is rejected.

Run from the repository root:  python3 research/structural-identities/derivative-calculus/witness.py
"""
from itertools import permutations, product as iproduct
from math import comb, factorial
import sys

CHECKS = 0
FAILS = 0


def check(cond, what):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print("FAIL:", what)


def key(x):
    return repr(x)


# ---------------------------------------------------------------- species combinators

class Species:
    name = "?"

    def structs(self, S):
        raise NotImplementedError

    def transport(self, s, m):
        raise NotImplementedError

    def weight(self, s):
        """Noncommutative weight: a tuple of letters, in the species' own order."""
        return ()

    # Natural map to linear orders, when the species has one (else None).
    ordered = False

    def order(self, s):
        raise NotImplementedError


class Zero(Species):
    name = "0"

    def structs(self, S):
        return []

    def transport(self, s, m):
        return s


class One(Species):
    name = "1"
    ordered = True

    def structs(self, S):
        return [()] if not S else []

    def transport(self, s, m):
        return s

    def order(self, s):
        return ()


class Sing(Species):
    """X_letter (sort 0) or Y_letter (sort 1): one structure on a one-element set of that sort."""
    ordered = True

    def __init__(self, sort, letter=None):
        self.sort, self.letter = sort, letter
        self.name = ("X" if sort == 0 else "Y") + (f"_{letter}" if letter else "")

    def structs(self, S):
        if len(S) == 1:
            (l,) = S
            if l[1] == self.sort:
                return [l]
        return []

    def transport(self, s, m):
        return m[s]

    def weight(self, s):
        return (self.letter,) if self.letter else ()

    def order(self, s):
        return (s,)


class SetSp(Species):
    """E restricted to labels of the given sorts, with optional sizes; one structure."""

    def __init__(self, sorts, sizes=None, letter=None, name="E"):
        self.sorts, self.sizes, self.letter, self.name = set(sorts), sizes, letter, name

    def structs(self, S):
        if any(l[1] not in self.sorts for l in S):
            return []
        if self.sizes is not None and len(S) not in self.sizes:
            return []
        return [frozenset(S)]

    def transport(self, s, m):
        return frozenset(m[x] for x in s)

    def weight(self, s):
        return (self.letter,) if self.letter else ()


class Lin(Species):
    """Linear orders of labels of the given sorts, optional sizes; naturally ordered."""
    ordered = True

    def __init__(self, sorts, sizes=None, letter=None, name="L"):
        self.sorts, self.sizes, self.letter, self.name = set(sorts), sizes, letter, name

    def structs(self, S):
        if any(l[1] not in self.sorts for l in S):
            return []
        if self.sizes is not None and len(S) not in self.sizes:
            return []
        return [tuple(p) for p in permutations(sorted(S, key=key))]

    def transport(self, s, m):
        return tuple(m[x] for x in s)

    def weight(self, s):
        return (self.letter,) if self.letter else ()

    def order(self, s):
        return s


class Cyc(Species):
    """Cyclic orders of labels of the given sorts (nonempty)."""

    def __init__(self, sorts, name="C"):
        self.sorts, self.name = set(sorts), name

    @staticmethod
    def canon(t):
        i = min(range(len(t)), key=lambda j: key(t[j]))
        return t[i:] + t[:i]

    def structs(self, S):
        if not S or any(l[1] not in self.sorts for l in S):
            return []
        S = sorted(S, key=key)
        first, rest = S[0], S[1:]
        return [(first,) + p for p in permutations(rest)]

    def transport(self, s, m):
        return self.canon(tuple(m[x] for x in s))


class Func(Species):
    """Phi: functions from the sort-0 labels to the sort-1 labels (two-sort species)."""
    name = "Phi"

    def structs(self, S):
        U = sorted([l for l in S if l[1] == 0], key=key)
        V = sorted([l for l in S if l[1] == 1], key=key)
        return [frozenset(zip(U, img)) for img in iproduct(V, repeat=len(U))]

    def transport(self, s, m):
        return frozenset((m[a], m[b]) for a, b in s)


def subsets(S):
    S = sorted(S, key=key)
    for mask in range(1 << len(S)):
        yield frozenset(S[i] for i in range(len(S)) if mask >> i & 1)


class Prod(Species):
    """Ordered product A.B: a split S = S1 + S2, an A-structure on S1, a B-structure on S2."""

    def __init__(self, A, B):
        self.A, self.B = A, B
        self.name = f"({A.name}.{B.name})"
        self.ordered = A.ordered and B.ordered

    def structs(self, S):
        out = []
        for S1 in subsets(S):
            S2 = frozenset(S) - S1
            for a in self.A.structs(S1):
                for b in self.B.structs(S2):
                    out.append(("P", a, b, S1))
        return out

    def transport(self, s, m):
        _, a, b, S1 = s
        return ("P", self.A.transport(a, m), self.B.transport(b, m), frozenset(m[x] for x in S1))

    def weight(self, s):
        return self.A.weight(s[1]) + self.B.weight(s[2])

    def order(self, s):
        return self.A.order(s[1]) + self.B.order(s[2])


class Sum(Species):
    def __init__(self, *parts):
        self.parts = parts
        self.name = "(" + "+".join(p.name for p in parts) + ")"
        self.ordered = all(p.ordered for p in parts)

    def structs(self, S):
        return [("S", i, a) for i, p in enumerate(self.parts) for a in p.structs(S)]

    def transport(self, s, m):
        return ("S", s[1], self.parts[s[1]].transport(s[2], m))

    def weight(self, s):
        return self.parts[s[1]].weight(s[2])

    def order(self, s):
        return self.parts[s[1]].order(s[2])


_star_count = [0]


class Deriv(Species):
    """d/d(sort): structures on S + {*}, * a fresh point of that sort, transport fixing *."""

    def __init__(self, A, sort):
        _star_count[0] += 1
        self.A, self.sort = A, sort
        self.star = (f"*{_star_count[0]}", sort)
        self.name = f"d{'XY'[sort]}{A.name}"
        self.ordered = A.ordered

    def structs(self, S):
        return self.A.structs(frozenset(S) | {self.star})

    def transport(self, s, m):
        mm = dict(m)
        mm[self.star] = self.star
        return self.A.transport(s, mm)

    def weight(self, s):
        return self.A.weight(s)

    def order(self, s):
        return self.A.order(s)


def set_partitions(S):
    S = sorted(S, key=key)
    if not S:
        yield []
        return
    first, rest = S[0], S[1:]
    for p in set_partitions(rest):
        yield [frozenset([first])] + p
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]


class Subst(Species):
    """F(G, H): F two-sort; its sort-0 points are G-structures, its sort-1 points H-structures.

    A structure: a partition of S into nonempty blocks, each block given to G or H with a
    structure, and an F-structure on (the G-blocks, the H-blocks). Block labels seen by F are
    ('B', block, sort). Weight: w(f) followed by the block weights, in F's natural order when
    F is ordered (noncommutative-weights Sec. 3); for unordered F only the commutative weight
    (the multiset of letters) is meaningful. A block label is the pair (("B", block), sort).
    """

    def __init__(self, F, G, H):
        self.F, self.G, self.H = F, G, H
        self.name = f"{F.name}({G.name},{H.name})"
        self.ordered = F.ordered and G.ordered and H.ordered

    def inner(self, sort):
        return self.G if sort == 0 else self.H

    def structs(self, S):
        out = []
        for blocks in set_partitions(S):
            for kinds in iproduct((0, 1), repeat=len(blocks)):
                choices = [self.inner(k).structs(b) for b, k in zip(blocks, kinds)]
                if any(not c for c in choices):
                    continue
                outer = frozenset((("B", b), k) for b, k in zip(blocks, kinds))
                fs = self.F.structs(outer)
                if not fs:
                    continue
                for gammas in iproduct(*choices):
                    gm = frozenset(((("B", b), k), g) for b, k, g in zip(blocks, kinds, gammas))
                    for f in fs:
                        out.append(("C", f, gm))
        return out

    def transport(self, s, m):
        _, f, gm = s
        mm = {}
        new = []
        for ((tag, b), k), g in gm:
            nb = (("B", frozenset(m[x] for x in b)), k)
            mm[((tag, b), k)] = nb
            new.append((nb, self.inner(k).transport(g, m)))
        # outer star labels (from a derivative of F) pass through
        for x in m:
            if isinstance(x, tuple) and isinstance(x[0], str) and x[0].startswith("*"):
                mm[x] = m[x]
        return ("C", self.F.transport(f, _Total(mm)), frozenset(new))

    def blocks_in_order(self, s):
        _, f, gm = s
        gd = dict(gm)
        return [(lab, gd[lab]) for lab in self.F.order(f) if lab in gd]

    def weight(self, s):
        _, f, gm = s
        w = self.F.weight(f)
        if self.F.ordered:
            for lab, g in self.blocks_in_order(s):
                w += self.inner(lab[1]).weight(g)
        else:
            for lab, g in sorted(gm, key=key):
                w += self.inner(lab[1]).weight(g)
        return w

    def order(self, s):
        out = ()
        for lab, g in self.blocks_in_order(s):
            out += self.inner(lab[1]).order(g)
        return out


class _Total(dict):
    """A relabelling that fixes labels it does not mention (used for star points)."""

    def __missing__(self, k):
        return k


# ---------------------------------------------------------------- the chain-rule map

def chain_rhs(F, G, H):
    """F_X(G,H).dG/dX + F_Y(G,H).dH/dX, with the derivative species objects returned too."""
    FX, FY, dG, dH = Deriv(F, 0), Deriv(F, 1), Deriv(G, 0), Deriv(H, 0)
    rhs = Sum(Prod(Subst(FX, G, H), dG), Prod(Subst(FY, G, H), dH))
    return rhs, FX, FY, dG, dH


def chain_map(s, lhs_star, FX, FY, dG, dH, wrong=False):
    """Explicit chain-rule map on one structure of d/dX F(G,H) (the point lhs_star of sort X).

    Find the block B containing the added point. B's inner structure, with the added point
    renamed to the inner derivative's own point, is a dG/dX- (or dH/dX-) structure on B - {*}.
    The outer F-structure, with B's label renamed to F's added point of B's kind, is an
    F_X- (or F_Y-) structure on the remaining blocks.
    """
    _, f, gm = s
    (lab, gB), = [(lab, g) for lab, g in gm if lhs_star in lab[0][1]]
    (_, B), kind = lab
    inner_d = dG if kind == 0 else dH
    outer_d = FX if kind == 0 else FY
    inner = (dG.A if kind == 0 else dH.A)
    gB2 = inner.transport(gB, _Total({lhs_star: inner_d.star}))
    if wrong:  # negative control: forget which block was differentiated
        outer_lab = (("B", frozenset(B - {lhs_star})), kind)
        rest_gm = frozenset(gm)
        f2 = f
    else:
        rest_gm = frozenset((l, g) for l, g in gm if l != lab)
        f2 = outer_d.A.transport(f, _Total({lab: outer_d.star}))
    rest_labels = frozenset(x for l, _ in rest_gm for x in l[0][1])
    return ("S", kind, ("P", ("C", f2, rest_gm), gB2, rest_labels))


def multibijections(U, V):
    for pu in permutations(U):
        for pv in permutations(V):
            m = dict(zip(U, pu))
            m.update(zip(V, pv))
            yield m


def labels(nu, nv):
    return [(f"u{i}", 0) for i in range(nu)], [(f"v{j}", 1) for j in range(nv)]


def abel(w):
    return tuple(sorted(w))


def run_chain(F, G, H, box, two_sided=False, tag=""):
    """Check the chain-rule map for F(G,H) on all (U,V) in box; returns structure count."""
    lhs_species = Deriv(Subst(F, G, H), 0)
    rhs, FX, FY, dG, dH = chain_rhs(F, G, H)
    total = 0
    found_one_sided_failure = False
    for nu, nv in box:
        U, V = labels(nu, nv)
        S = frozenset(U + V)
        L = lhs_species.structs(S)
        R = rhs.structs(S)
        total += len(L)
        imgs = [chain_map(s, lhs_species.star, FX, FY, dG, dH) for s in L]
        Rset = set(R)
        check(all(i in Rset for i in imgs), f"{tag} {F.name}({G.name},{H.name}) image in RHS at {nu},{nv}")
        check(len(set(imgs)) == len(L), f"{tag} injective at {nu},{nv}")
        check(len(Rset) == len(R) and len(L) == len(R), f"{tag} onto at {nu},{nv}: {len(L)} vs {len(R)}")
        for s, i in zip(L, imgs):
            check(abel(lhs_species.weight(s)) == abel(rhs.weight(i)),
                  f"{tag} commutative weight at {nu},{nv}")
        # naturality under every multibijection of (U, V)
        for m in multibijections(U, V):
            for s, i in zip(L, imgs):
                check(chain_map(lhs_species.transport(s, m), lhs_species.star, FX, FY, dG, dH)
                      == rhs.transport(i, m), f"{tag} naturality at {nu},{nv}")
        if two_sided:
            for s, i in zip(L, imgs):
                w_lhs = lhs_species.weight(s)
                kind, (_, outer, hole, _) = i[1], i[2]
                outer_sub = rhs.parts[kind].A
                star = (FX if kind == 0 else FY).star
                order = outer_sub.F.order(outer[1])
                gd = dict(outer[2])
                pos = order.index(star)
                left = sum((outer_sub.inner(l[1]).weight(gd[l]) for l in order[:pos]), ())
                right = sum((outer_sub.inner(l[1]).weight(gd[l]) for l in order[pos + 1:]), ())
                inner_d = dG if kind == 0 else dH
                hw = inner_d.weight(hole)
                check(left + hw + right == w_lhs, f"{tag} two-sided weight at {nu},{nv}")
                one_sided = rhs.weight(i)  # outer weight then hole weight: the classical order
                check(abel(one_sided) == abel(w_lhs), f"{tag} abelianised one-sided at {nu},{nv}")
                if one_sided != w_lhs:
                    found_one_sided_failure = True
    return total, found_one_sided_failure


# ---------------------------------------------------------------- the checks

def w1_w2():
    X, Y = Sing(0), Sing(1)
    G_inner = Sum(Sing(0, "a"), Prod(Sing(0, "b"), Sing(1)))          # X_a + X.Y_b
    H_inner = Sum(Sing(1, "c"), Lin([0], sizes={2}, letter="d"))        # Y_c + (X^2)_d
    outers = [
        ("X+Y (sum rule)", Sum(X, Y)),
        ("X.Y (Leibniz)", Prod(X, Y)),
        ("Phi", Func()),
        ("C(X+Y)", Cyc([0, 1])),
        ("E(X).L(Y)", Prod(SetSp([0]), Lin([1]))),
        ("E2(X).Y", Prod(SetSp([0], sizes={2}), Y)),
    ]
    box = [(nu, nv) for nu in range(5) for nv in range(5) if nu + nv <= 4]
    for name, F in outers:
        n, _ = run_chain(F, G_inner, H_inner, box, tag=f"W1[{name}]")
        print(f"  W1/W2 {name:16s} chain rule on {n} structures (|U|+|V| <= 4, plus the added point)")


def w3():
    """Single sort: V empty, H = 0. Counts of (F o G)' on [n] against series computed separately."""
    X0 = Sing(0)
    E = SetSp([0])
    E2p = Sum(X0, SetSp([0], sizes={2}))  # X + E2: E o (X + E2) = involutions
    box = [(n, 0) for n in range(5)]
    # involutions: I(0)=1, I(1)=1, I(n)=I(n-1)+(n-1)I(n-2); (E o G)'[n] has I(n+1) structures
    inv = [1, 1]
    for n in range(2, 8):
        inv.append(inv[-1] + (n - 1) * inv[-2])
    F = E
    lhs = Deriv(Subst(F, E2p, Zero()), 0)
    for n, _ in box:
        U, _V = labels(n, 0)
        check(len(lhs.structs(frozenset(U))) == inv[n + 1], f"W3 involution count n={n}")
    run_chain(F, E2p, Zero(), box, tag="W3[E o (X+E2)]")
    # C o X: C' = L, so (C o X)'[n] = n!
    C = Cyc([0])
    lhs = Deriv(Subst(C, X0, Zero()), 0)
    for n in range(5):
        U, _ = labels(n, 0)
        check(len(lhs.structs(frozenset(U))) == factorial(n), f"W3 C'=L count n={n}")
    run_chain(C, X0, Zero(), box, tag="W3[C o X]")
    # L o (X + X^2): (1 - x - x^2)^-1 with labelled blocks: |L(G)[n]| = sum over compositions
    G = Sum(X0, Lin([0], sizes={2}))
    Lx = Lin([0])
    def lg(n):  # labelled lists of blocks of size 1 or 2, each size-2 block linearly ordered
        if n == 0:
            return 1
        tot = n * lg(n - 1)
        if n >= 2:
            tot += comb(n, 2) * 2 * lg(n - 2)
        return tot
    lhs = Deriv(Subst(Lx, G, Zero()), 0)
    for n in range(4):
        U, _ = labels(n, 0)
        check(len(lhs.structs(frozenset(U))) == lg(n + 1), f"W3 L o G count n={n}")
    run_chain(Lx, G, Zero(), [(n, 0) for n in range(4)], tag="W3[L o G]")
    print("  W3 single-sort specialisations: E o (X+E2), C o X, L o (X+L2) against independent counts")


def w4_w5():
    """Ordered outer species, noncommutative word weights: two-sided law; one-sided fails."""
    G_inner = Sum(Sing(0, "a"), Lin([0], sizes={2}, letter="b"))         # X_a + (X^2)_b
    H_inner = Sum(Sing(1, "c"), Prod(Sing(0, "d"), Sing(1)))            # Y_c + X_d.Y
    outers = [
        ("L(X+Y)", Lin([0, 1])),
        ("L(X).L(Y)", Prod(Lin([0]), Lin([1]))),
        ("X.Y (Leibniz)", Prod(Sing(0), Sing(1))),
    ]
    box = [(nu, nv) for nu in range(4) for nv in range(3) if nu + nv <= 3]
    any_fail = False
    for name, F in outers:
        n, f1 = run_chain(F, G_inner, H_inner, box, two_sided=True, tag=f"W4[{name}]")
        any_fail |= f1
        print(f"  W4 {name:16s} two-sided weights on {n} structures; one-sided order differs: {f1}")
    check(any_fail, "W5 the one-sided noncommutative order must fail somewhere")
    # the recorded instance: (L o G)' with G = X_a + X_b + E2_c differs from (L' o G).G' at size 2
    # (noncommutative-evaluation Sec. 4); here: G = X_a + (X^2)_b, L(X) outer, size 2 + point.
    # wrong map: must be rejected (not even into the RHS)
    X, Y = Sing(0), Sing(1)
    F = Cyc([0, 1])
    G = Sum(Sing(0, "a"), Prod(Sing(0, "b"), Sing(1)))
    H = Sum(Sing(1, "c"), Lin([0], sizes={2}, letter="d"))
    lhs = Deriv(Subst(F, G, H), 0)
    rhs, FX, FY, dG, dH = chain_rhs(F, G, H)
    rejected = considered = 0
    for nu, nv in [(0, 1), (1, 1), (1, 2), (2, 1)]:
        U, V = labels(nu, nv)
        S = frozenset(U + V)
        R = set(rhs.structs(S))
        for s in lhs.structs(S):
            considered += 1
            rejected += chain_map(s, lhs.star, FX, FY, dG, dH, wrong=True) not in R
    check(considered > 0 and rejected == considered, "W5 wrong map must leave the RHS")
    print(f"  W5 wrong map rejected on {rejected} of {considered} structures")


def main():
    print("derivative-calculus witness")
    w1_w2()
    w3()
    w4_w5()
    print(f"{CHECKS} checks, {FAILS} failures")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
