#!/usr/bin/env python3
"""Finite witness for library/laws/polarization-operators.md.

Polarization operators E_ij F = X_i * dF/dX_j on weighted k-sort species
(bll-2013 Ex. 3.22, p. 106; partial derivatives and F^{.i}, p. 89).
Standard library only; written independently of earlier multisort witnesses.

Sections (numbering follows the record):
  W1  the recolouring model of X_i dF/dX_j is naturally isomorphic to the
      literal X_i . dF/dX_j (added point *); Ex. 3.22 a, b, c; c on the diagonal
  W2  gl_k relations E_ij E_kl + d_il E_kj ~ E_kl E_ij + d_jk E_il, explicit map;
      total pointing commutes with every E_kl
  W3  series: cycle index, labelled and type counts; type series not determined
  W4  Euler criterion: E_ii F_n ~ n_i F_n  <=>  marks  <=>  Z  <=>  types
  W5  integrated action F(.., X_j + X_i, ..): divided powers, ordered powers
  NC  negative controls (a)-(d) of the frozen rule
Run: python3 witness.py
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from collections import Counter
import sys

LABELS = "abcdefgh"
CHECKS = Counter()
FAILS = []


def ok(cond, sect, msg=""):
    CHECKS[sect] += 1
    if not cond:
        FAILS.append((sect, msg))


# ---------------------------------------------------------------- basics
def rl(x, m):
    """Generic transport: relabel every atom of a structure that is a key of m."""
    try:
        if x in m:
            return m[x]
    except TypeError:
        pass
    if isinstance(x, tuple):
        return tuple(rl(y, m) for y in x)
    if isinstance(x, frozenset):
        return frozenset(rl(y, m) for y in x)
    return x


def mkU(sizes):
    U, it = [], iter(LABELS)
    for n in sizes:
        U.append(frozenset(next(it) for _ in range(n)))
    return tuple(U)


def boxes(k, N):
    return [b for b in product(range(N + 1), repeat=k) if sum(b) <= N]


def move(U, v, i, j):
    U = list(U)
    U[i] = U[i] - {v}
    U[j] = U[j] | {v}
    return tuple(U)


def move_set(U, A, i, j):
    U = list(U)
    U[i] = U[i] - A
    U[j] = U[j] | A
    return tuple(U)


def group(U):
    """All multibijections of U, as relabelling dicts, with their sort parts."""
    parts = [list(permutations(sorted(Ui))) for Ui in U]
    out = []
    for choice in product(*parts):
        d = {}
        for Ui, img in zip(U, choice):
            d.update(zip(sorted(Ui), img))
        out.append(d)
    return out


def allelts(U):
    s = set()
    for Ui in U:
        s |= Ui
    return s


# ---------------------------------------------------------------- species
class Sp:
    k = 2

    def structs(self, U):
        raise NotImplementedError

    def weight(self, U, s):
        return 0


class Graphs(Sp):
    """Simple graphs on all points, any sorts."""
    def __init__(self, k): self.k = k
    def structs(self, U):
        V = sorted(allelts(U), key=str)
        pairs = [frozenset(p) for p in combinations(V, 2)]
        return [frozenset(c) for r in range(len(pairs) + 1) for c in combinations(pairs, r)]


class Sur(Sp):
    """Surjections from sort 0 onto sort 1."""
    k = 2
    def structs(self, U):
        A, B = sorted(U[0], key=str), sorted(U[1], key=str)
        out = []
        for img in product(B, repeat=len(A)):
            if set(img) == set(B):
                out.append(frozenset(zip(A, img)))
        return out


class CycW(Sp):
    """Cyclic orders on all points, weight t^(number of adjacent pairs of different sort)."""
    def __init__(self, k): self.k = k
    def structs(self, U):
        V = sorted(allelts(U), key=str)
        if not V:
            return []
        first, rest = V[0], V[1:]
        out = []
        for p in permutations(rest):
            seq = (first,) + p
            out.append(frozenset((seq[r], seq[(r + 1) % len(seq)]) for r in range(len(seq))))
        return out
    def weight(self, U, s):
        sort = {v: i for i, Ui in enumerate(U) for v in Ui}
        if len(s) == 1:
            return 0
        return sum(1 for (a, b) in s if sort[a] != sort[b])


class Fun(Sp):
    """Three sorts: arbitrary functions from sort 0 to sort 1 + sort 2,
    together with a linear order of sort 2."""
    k = 3
    def structs(self, U):
        A = sorted(U[0], key=str)
        B = sorted(U[1] | U[2], key=str)
        out = []
        for img in product(B, repeat=len(A)):
            for lo in permutations(sorted(U[2], key=str)):
                out.append((frozenset(zip(A, img)), lo))
        return out


class On(Sp):
    """E, L or C on the union of the sorts in S (empty unless other sorts are empty),
    restricted to sizes in `sizes` (None = all)."""
    def __init__(self, k, S, kind, sizes=None):
        self.k, self.S, self.kind, self.sizes = k, set(S), kind, sizes
    def structs(self, U):
        if any(U[i] for i in range(self.k) if i not in self.S):
            return []
        V = sorted(allelts(U), key=str)
        if self.sizes is not None and len(V) not in self.sizes:
            return []
        if self.kind == "E":
            return [frozenset(V)]
        if self.kind == "L":
            return list(permutations(V))
        if self.kind == "C":
            if not V:
                return []
            out = []
            for p in permutations(V[1:]):
                seq = (V[0],) + p
                out.append(frozenset((seq[r], seq[(r + 1) % len(seq)]) for r in range(len(seq))))
            return out
        raise ValueError


class Prod(Sp):
    def __init__(self, A, B): self.A, self.B, self.k = A, B, A.k
    def structs(self, U):
        out = []
        subsets = [[frozenset(c) for r in range(len(Ui) + 1) for c in combinations(sorted(Ui, key=str), r)] for Ui in U]
        for split in product(*subsets):
            rest = tuple(Ui - Si for Ui, Si in zip(U, split))
            for a in self.A.structs(split):
                for b in self.B.structs(rest):
                    out.append((split, a, b))
        return out
    def weight(self, U, s):
        split, a, b = s
        rest = tuple(Ui - Si for Ui, Si in zip(U, split))
        return self.A.weight(split, a) + self.B.weight(rest, b)


class Sum(Sp):
    def __init__(self, *parts):
        self.parts = [p for p in parts if p is not None]
        self.k = self.parts[0].k
    def structs(self, U):
        return [(t, s) for t, P in enumerate(self.parts) for s in P.structs(U)]
    def weight(self, U, s):
        return self.parts[s[0]].weight(U, s[1])


class Pol(Sp):
    """Recolouring model of E_ij F = X_i dF/dX_j: an element v of sort i together
    with an F-structure in which v occupies sort j.  Structure (i, j, v, s)."""
    def __init__(self, F, i, j): self.F, self.i, self.j, self.k = F, i, j, F.k
    def structs(self, U):
        return [(self.i, self.j, v, s) for v in sorted(U[self.i], key=str)
                for s in self.F.structs(move(U, v, self.i, self.j))]
    def weight(self, U, s):
        return self.F.weight(move(U, s[2], self.i, self.j), s[3])


class Lit(Sp):
    """Literal X_i . dF/dX_j: v of sort i, F-structure on U - {v} with an added
    point * of sort j (bll-2013 p. 89)."""
    def __init__(self, F, i, j, star):
        self.F, self.i, self.j, self.k, self.star = F, i, j, F.k, star
    def _U(self, U, v):
        U = list(U)
        U[self.i] = U[self.i] - {v}
        U[self.j] = U[self.j] | {self.star}
        return tuple(U)
    def structs(self, U):
        return [(v, s) for v in sorted(U[self.i], key=str) for s in self.F.structs(self._U(U, v))]
    def weight(self, U, s):
        return self.F.weight(self._U(U, s[0]), s[1])


class Point(Sp):
    """Total pointing: (v, s), v any element, s an F-structure on U."""
    def __init__(self, F): self.F, self.k = F, F.k
    def structs(self, U):
        return [(v, s) for v in sorted(allelts(U), key=str) for s in self.F.structs(U)]
    def weight(self, U, s):
        return self.F.weight(U, s[1])


class Diag(Sp):
    """Unisort F(X, ..., X): a colouring c: V -> [k] and an F-structure on its fibres."""
    def __init__(self, F): self.F, self.k1 = F, F.k
    k = 1
    def _fib(self, V, c):
        d = dict(c)
        return tuple(frozenset(v for v in V if d[v] == i) for i in range(self.k1))
    def structs(self, U):
        V = sorted(U[0], key=str)
        out = []
        for cols in product(range(self.k1), repeat=len(V)):
            c = frozenset(zip(V, cols))
            for s in self.F.structs(self._fib(V, c)):
                out.append((c, s))
        return out
    def weight(self, U, s):
        return self.F.weight(self._fib(sorted(U[0], key=str), s[0]), s[1])


class Copies(Sp):
    def __init__(self, F, m): self.F, self.m, self.k = F, m, F.k
    def structs(self, U):
        return [(r, s) for r in range(self.m) for s in self.F.structs(U)]
    def weight(self, U, s):
        return self.F.weight(U, s[1])


class Div(Sp):
    """m-th divided power of E_ij: a set A of m elements of sort i and an
    F-structure in which A occupies sort j.  Structure (A, s)."""
    def __init__(self, F, i, j, m): self.F, self.i, self.j, self.m, self.k = F, i, j, m, F.k
    def structs(self, U):
        return [(frozenset(A), s) for A in combinations(sorted(U[self.i], key=str), self.m)
                for s in self.F.structs(move_set(U, frozenset(A), self.i, self.j))]
    def weight(self, U, s):
        return self.F.weight(move_set(U, s[0], self.i, self.j), s[1])


class ShiftLit(Sp):
    """Literal substitution F(G_1..G_k) with G_j = X_j + X_i, G_l = X_l otherwise:
    points of sort i may enter F's sort j as the X_i-summand structure ('I', a)."""
    def __init__(self, F, i, j): self.F, self.i, self.j, self.k = F, i, j, F.k
    def _U(self, U, A):
        U = list(U)
        U[self.i] = U[self.i] - A
        U[self.j] = U[self.j] | frozenset(("I", a) for a in A)
        return tuple(U)
    def structs(self, U):
        Ui = sorted(U[self.i], key=str)
        return [(frozenset(A), s) for r in range(len(Ui) + 1) for A in combinations(Ui, r)
                for s in self.F.structs(self._U(U, frozenset(A)))]
    def weight(self, U, s):
        return self.F.weight(self._U(U, s[0]), s[1])


class LDiv(Sp):
    """L_m on the recoloured set, times Div_m: (ordering of A, A, s)."""
    def __init__(self, F, i, j, m): self.D, self.k = Div(F, i, j, m), F.k
    def structs(self, U):
        return [(o, A, s) for (A, s) in self.D.structs(U) for o in permutations(sorted(A, key=str))]
    def weight(self, U, s):
        return self.D.weight(U, (s[1], s[2]))


# ---------------------------------------------------------------- checkers
def check_iso(A, B, phi, U, sect, tag):
    SA, SB = A.structs(U), B.structs(U)
    setB = set(SB)
    imgs = [phi(s) for s in SA]
    ok(len(SA) == len(SB) and len(set(SB)) == len(SB) and len(set(imgs)) == len(imgs)
       and set(imgs) == setB, sect, f"{tag} bijection U={U}")
    if set(imgs) != setB:
        return False
    ok(all(A.weight(U, s) == B.weight(U, phi(s)) for s in SA), sect, f"{tag} weight U={U}")
    good = True
    for g in group(U):
        for s in SA:
            if phi(rl(s, g)) != rl(phi(s), g):
                good = False
                break
        if not good:
            break
    ok(good, sect, f"{tag} naturality U={U}")
    # transport stays inside the structure set (functoriality sanity)
    sb = setB
    ok(all(rl(s, g) in sb for g in group(U)[:6] for s in SB[:40]), sect, f"{tag} closure U={U}")
    return good


_SUBS = {}


def subgroups_of(U):
    key = tuple(len(x) for x in U)
    if key not in _SUBS:
        _SUBS[key] = subgroups(group(U))
    return _SUBS[key]


def subgroups(G):
    """All subgroups of a finite permutation group given as dict elements."""
    key = lambda d: tuple(sorted(d.items()))
    elts = {key(g): g for g in G}
    def compose(a, b):  # a after b
        return tuple(sorted((x, dict(a)[y]) for x, y in b))
    def closure(gens):
        H = set(gens) | {key({x: x for x, _ in next(iter(elts))})} if elts else set()
        frontier = list(H)
        while frontier:
            new = []
            for a in frontier:
                for b in list(H):
                    for c in (compose(a, b), compose(b, a)):
                        if c not in H:
                            H.add(c)
                            new.append(c)
            frontier = new
        return frozenset(H)
    subs = {closure([g]) for g in elts}
    changed = True
    while changed:
        changed = False
        for H in list(subs):
            for g in elts:
                if g not in H:
                    K = closure(list(H) + [g])
                    if K not in subs:
                        subs.add(K)
                        changed = True
    return [[dict(h) for h in H] for H in subs]


def marks(F, U, subs):
    S = F.structs(U)
    out = []
    for H in subs:
        c = Counter()
        for s in S:
            if all(rl(s, h) == s for h in H):
                c[F.weight(U, s)] += 1
        out.append(c)
    return out


def ctype(U, g):
    """Per-sort cycle-type count vectors (c_1..c_N) of a multibijection."""
    N = sum(len(Ui) for Ui in U) + 2
    out = []
    for Ui in U:
        seen, c = set(), [0] * N
        for x in Ui:
            if x in seen:
                continue
            L, y = 0, x
            while y not in seen:
                seen.add(y)
                y = g[y]
                L += 1
            c[L - 1] += 1
        out.append(tuple(c))
    return tuple(out)


def cycle_index_box(F, U):
    """Z_F restricted to the box of U: {(cycletype, t-exp): Fraction}."""
    G = group(U)
    S = F.structs(U)
    Z = Counter()
    for g in G:
        ct = ctype(U, g)
        for s in S:
            if rl(s, g) == s:
                Z[(ct, F.weight(U, s))] += Fraction(1, len(G))
    return {m: v for m, v in Z.items() if v}


def pad(ct, N):
    return tuple(tuple(list(c) + [0] * (N - len(c)))[:N] for c in ct)


def op_xd(Z, i, j, N, ell=(1,)):
    """Apply sum over ell of x_{i,ell} d/dx_{j,ell} to a cycle index (ell=(1,) is the
    true rule; ell=all lengths is negative control (b))."""
    out = Counter()
    for (ct, w), a in Z.items():
        ct = [list(c) for c in pad(ct, N)]
        for L in ell:
            c = ct[j][L - 1]
            if c == 0:
                continue
            new = [list(x) for x in ct]
            new[j][L - 1] -= 1
            new[i][L - 1] += 1
            out[(tuple(tuple(x) for x in new), w)] += a * c
    return {m: v for m, v in out.items() if v}


def norm(Z, N):
    out = Counter()
    for (ct, w), a in Z.items():
        out[(pad(ct, N), w)] += a
    return {m: v for m, v in out.items() if v}


def orbits(F, U):
    S = F.structs(U)
    G = group(U)
    seen, n = set(), 0
    for s in S:
        if s in seen:
            continue
        n += 1
        for g in G:
            seen.add(rl(s, g))
    return n


def labelled(F, U):
    return Counter(F.weight(U, s) for s in F.structs(U))


# ---------------------------------------------------------------- species set
def species2():
    k = 2
    return {
        "Graph2": Graphs(2),
        "Sur": Sur(),
        "CycW2": CycW(2),
        "L(X0)E(X1)": Prod(On(k, {0}, "L"), On(k, {1}, "E")),
        "E2(X0)X1+C3(X0)": Sum(Prod(On(k, {0}, "E", {2}), On(k, {1}, "L", {1})), On(k, {0}, "C", {3})),
        "E(X0+X1)": On(k, {0, 1}, "E"),
    }


def species3():
    return {"Graph3": Graphs(3), "CycW3": CycW(3), "Fun3": Fun()}


def all_cases():
    for name, F in species2().items():
        for b in boxes(2, 4):
            yield name, F, mkU(b)
    for name, F in species3().items():
        for b in boxes(3, 3):
            yield name, F, mkU(b)


# ---------------------------------------------------------------- W1
def W1():
    for name, F, U in all_cases():
        k = F.k
        for i in range(k):
            for j in range(k):
                if not U[i]:
                    continue
                A, B = Lit(F, i, j, "*"), Pol(F, i, j)
                phi = lambda s, i=i, j=j: (i, j, s[0], rl(s[1], {"*": s[0]}))
                check_iso(A, B, phi, U, "W1 literal~recolour", f"{name} E{i}{j}")
        # Ex. 3.22 a: sum_i E_ii F ~ total pointing
        S = Sum(*[Pol(F, i, i) for i in range(k)])
        check_iso(S, Point(F), lambda s: (s[1][2], s[1][3]), U, "W1 Ex3.22a", name)
        # Ex. 3.22 a, labelled: multiplies |F[U]| by |U|
        ok(labelled(S, U) == Counter({w: c * len(allelts(U)) for w, c in labelled(F, U).items()}),
           "W1 Ex3.22a", f"{name} count")
    # Ex. 3.22 c on the diagonal: (sum_{i!=j} E_ij F) o Delta ~ (k-1) (F o Delta)^.
    for name, F in list(species2().items()) + list(species3().items()):
        k = F.k
        off = Sum(*[Pol(F, i, j) for i in range(k) for j in range(k) if i != j])
        pairs = [(i, j) for i in range(k) for j in range(k) if i != j]
        L = Diag(off)
        R = Copies(Point(Diag(F)), k - 1)
        def phi(s, pairs=pairs, k=k):
            c, (t, (i, j, v, f)) = s
            d = dict(c)
            d[v] = j
            r = [x for x in range(k) if x != j].index(i)
            return (r, (v, (frozenset(d.items()), f)))
        for n in range(0, 5 if k == 2 else 4):
            check_iso(L, R, phi, mkU((n,)), "W1 Ex3.22c diagonal", name)


# ---------------------------------------------------------------- W2
def comm_sides(F, i, j, k_, l):
    L = Sum(Pol(Pol(F, k_, l), i, j), Pol(F, k_, j) if i == l else None) if i == l else Sum(Pol(Pol(F, k_, l), i, j))
    R = Sum(Pol(Pol(F, i, j), k_, l), Pol(F, i, l) if j == k_ else None) if j == k_ else Sum(Pol(Pol(F, i, j), k_, l))
    return L, R


def comm_map(i, j, k_, l):
    def phi(s):
        t, x = s
        if t == 0:
            _, _, w, (_, _, v, f) = x
            if v == w:          # only when j == k: net move i -> l
                return (1, (i, l, w, f))
            return (0, (k_, l, v, (i, j, w, f)))
        _, _, v, f = x          # the d_il term E_kj: v moved k -> l = i -> j
        return (0, (k_, l, v, (i, j, v, f)))
    return phi


def W2():
    for name, F, U in all_cases():
        k = F.k
        if sum(len(x) for x in U) == 0:
            continue
        for i, j, k_, l in product(range(k), repeat=4):
            L, R = comm_sides(F, i, j, k_, l)
            check_iso(L, R, comm_map(i, j, k_, l), U, "W2 gl_k relation", f"{name} [{i}{j},{k_}{l}]")


def W2b():
    """Total pointing commutes with every E_kl: (p, (k, l, v, s)) <-> (k, l, v, (p, s))."""
    for name, F, U in all_cases():
        for k_ in range(F.k):
            for l in range(F.k):
                if not U[k_]:
                    continue
                A, B = Point(Pol(F, k_, l)), Pol(Point(F), k_, l)
                check_iso(A, B, lambda s, k_=k_, l=l: (k_, l, s[1][2], (s[0], s[1][3])), U,
                          "W2 Euler commutes with E_kl", f"{name} E{k_}{l}")


# ---------------------------------------------------------------- W3
def W3():
    for name, F, U in all_cases():
        k = F.k
        N = sum(len(x) for x in U) + 2
        for i in range(k):
            for j in range(k):
                if not U[i]:
                    continue
                v = sorted(U[i], key=str)[0]
                U0 = move(U, v, i, j)       # box n - e_i + e_j
                ZF = cycle_index_box(F, U0)
                ZE = cycle_index_box(Pol(F, i, j), U)
                ok(norm(ZE, N) == norm(op_xd(ZF, i, j, N), N), "W3 cycle index", f"{name} E{i}{j} {U}")
                # labelled: |E_ij F[n]| = n_i |F[n - e_i + e_j]|
                ok(labelled(Pol(F, i, j), U) == Counter({w: c * len(U[i]) for w, c in labelled(F, U0).items()}),
                   "W3 labelled", f"{name} E{i}{j} {U}")
                # types: orbit count equals the sum of coefficients of the operator image
                tot = sum(op_xd(ZF, i, j, N).values())
                ok(orbits(Pol(F, i, j), U) == tot, "W3 types", f"{name} E{i}{j} {U}")
    # the type series of E_ij F is not determined by that of F
    k = 2
    A, B = On(k, {0}, "E", {2}), On(k, {0}, "L", {2})
    U = mkU((2, 0))
    ok(orbits(A, U) == orbits(B, U) == 1, "W3 types not determined", "equal type series")
    U1 = mkU((1, 1))
    ok(orbits(Pol(A, 1, 0), U1) == 1 and orbits(Pol(B, 1, 0), U1) == 2,
       "W3 types not determined", "E10 separates E2(X0) and X0^2")


# ---------------------------------------------------------------- W4
EULER = Counter()


def free_in(F, U, i):
    """No structure is fixed by a multibijection that moves an element of sort i."""
    for g in group(U):
        if all(g[x] == x for x in U[i]):
            continue
        for s in F.structs(U):
            if rl(s, g) == s:
                return False
    return True


def W4():
    for name, F, U in all_cases():
        k = F.k
        if not F.structs(U):
            continue
        subs = subgroups_of(U)
        N = sum(len(x) for x in U) + 2
        for i in range(k):
            ni = len(U[i])
            if ni == 0:
                continue
            P, C = Pol(F, i, i), Copies(F, ni)
            crit = free_in(F, U, i)
            iso = marks(P, U, subs) == marks(C, U, subs)
            ci = norm(cycle_index_box(P, U), N) == norm(cycle_index_box(C, U), N)
            ty = orbits(P, U) == orbits(C, U)
            lab = labelled(P, U) == labelled(C, U)
            ok(crit == iso == ci == ty and lab, "W4 Euler criterion", f"{name} E{i}{i} {U}")
            EULER[crit] += 1


# ---------------------------------------------------------------- W5
DIVPOW = Counter()


def W5():
    for name, F, U in all_cases():
        k = F.k
        for i in range(k):
            for j in range(k):
                if i == j:
                    continue
                # F(.., X_j + X_i, ..) ~ sum_m Div_m
                n = len(U[i])
                S = Sum(*[Div(F, i, j, m) for m in range(n + 1)])
                def phi(s):
                    A, f = s
                    return (len(A), (A, rl(f, {("I", a): a for a in A})))
                check_iso(ShiftLit(F, i, j), S, phi, U, "W5 shift = sum of divided powers", f"{name} {i}->{j}")
                for m in (1, 2, 3):
                    if m > n:
                        continue
                    P = F
                    for _ in range(m):
                        P = Pol(P, i, j)
                    def unwrap(s, m=m):
                        order = []
                        for _ in range(m):
                            order.append(s[2])
                            s = s[3]
                        return (tuple(order), frozenset(order), s)
                    check_iso(P, LDiv(F, i, j, m), unwrap, U, "W5 power = L_m x Div_m", f"{name} E{i}{j}^{m}")
                    D = Div(F, i, j, m)
                    ok(labelled(P, U) == Counter({w: c * len(list(permutations(range(m)))) for w, c in labelled(D, U).items()}),
                       "W5 labelled m!", f"{name} {m}")
                    if m == 2 and D.structs(U):
                        subs = subgroups_of(U)
                        iso = marks(P, U, subs) == marks(Copies(D, 2), U, subs)
                        crit = True
                        for g in group(U):
                            for (A, f) in D.structs(U):
                                if rl((A, f), (g)) == (A, f) and any(g[a] != a for a in A):
                                    crit = False
                        ok(iso == crit, "W5 m! criterion", f"{name} E{i}{j}^2 {U}")
                        DIVPOW[crit] += 1


# ---------------------------------------------------------------- controls
def NC():
    res = {}
    # (a) drop both delta terms: E_ij E_kl ~ E_kl E_ij fails somewhere
    F = Graphs(2)
    bad = False
    for b in boxes(2, 3):
        U = mkU(b)
        for i, j, k_, l in product(range(2), repeat=4):
            if (i == l) != (j == k_):
                if len(Pol(Pol(F, k_, l), i, j).structs(U)) != len(Pol(Pol(F, i, j), k_, l).structs(U)):
                    bad = True
    res["a drop deltas"] = bad
    # (b) all-lengths operator rejected
    bad = False
    for b in boxes(2, 4):
        U = mkU(b)
        for i, j in [(0, 1), (1, 0), (0, 0)]:
            if not U[i]:
                continue
            for F in (On(2, {0, 1}, "E"), Graphs(2)):
                v = sorted(U[i], key=str)[0]
                N = sum(len(x) for x in U) + 2
                ZF = cycle_index_box(F, move(U, v, i, j))
                if norm(cycle_index_box(Pol(F, i, j), U), N) != norm(op_xd(ZF, i, j, N, ell=range(1, N)), N):
                    bad = True
    res["b all cycle lengths"] = bad
    # (c) E2(X0): E00 F ~ 2F false
    F, U = On(2, {0}, "E", {2}), mkU((2, 0))
    subs = subgroups_of(U)
    res["c E2 Euler"] = marks(Pol(F, 0, 0), U, subs) != marks(Copies(F, 2), U, subs)
    # (d) non-swapping map rejected
    before = len(FAILS)
    F = Graphs(2)
    U = mkU((2, 1))
    L, R = comm_sides(F, 0, 1, 1, 0)
    def wrong(s):
        t, x = s
        if t == 0:
            _, _, w, (_, _, v, f) = x
            if v == w:
                return (1, (0, 0, w, f))
            return (0, (1, 0, w, (0, 1, v, f)))
        return (0, x)
    check_iso(L, R, wrong, U, "NC-d (expected to fail)", "wrong map")
    res["d non-swapping map"] = len(FAILS) > before
    del FAILS[before:]
    CHECKS.pop("NC-d (expected to fail)", None)
    return res


def main():
    for f in (W1, W2, W2b, W3, W4, W5):
        f()
    nc = NC()
    for sect in sorted(CHECKS):
        print(f"{sect:40s} {CHECKS[sect]:7d}")
    print(f"{'total checks':40s} {sum(CHECKS.values()):7d}")
    print(f"failures: {len(FAILS)}")
    for f in FAILS[:20]:
        print("  FAIL", f)
    print(f"Euler criterion cases: free {EULER[True]}, not free {EULER[False]}")
    print(f"divided-power m=2 criterion cases: free {DIVPOW[True]}, not free {DIVPOW[False]}")
    for k_, v in nc.items():
        print(f"negative control {k_}: {'rejected' if v else 'NOT REJECTED'}")
    ok_all = not FAILS and all(nc.values()) and EULER[True] and EULER[False] and DIVPOW[True] and DIVPOW[False]
    print("RESULT:", "PASS" if ok_all else "FAIL")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
