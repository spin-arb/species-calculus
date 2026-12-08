"""Witness for library/laws/pointwise-collective.md (pointwise against collective evaluation).

Species are explicit: structs(labels) lists the structures on a tuple of labels, and one
recursive relabelling transports every structure (ints are labels; strings are tags).  Fixed
points are counted by direct action and orbits by union-find, never from a formula.

Run: python3 witness.py   (prints one line per section and a final tally; exit 1 on failure)
Mutations: python3 witness.py --mutate NAME  must report at least one failure, for NAME in
orbit-as-mark, young-no-average, gram-identity, hall-with-trivial, colour-as-mark, fibre-size, hook-shift.
"""
import sys
from fractions import Fraction
from itertools import permutations, combinations, product
from math import factorial, prod

MUT = sys.argv[sys.argv.index("--mutate") + 1] if "--mutate" in sys.argv else None
CHECKS = 0
FAILS = []


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(msg)


# ------------------------------------------------------------------ transport


def relabel(m, s):
    if isinstance(s, int):
        return m.get(s, s)
    if isinstance(s, tuple):
        return tuple(relabel(m, x) for x in s)
    if isinstance(s, frozenset):
        return frozenset(relabel(m, x) for x in s)
    return s


class Sp:
    def __init__(self, name, structs):
        self.name, self._s, self._c = name, structs, {}

    def structs(self, labels):
        labels = tuple(labels)
        if labels not in self._c:
            self._c[labels] = list(self._s(labels))
        return self._c[labels]

    def __repr__(self):
        return self.name


# ------------------------------------------------------------------ atoms

ONE = Sp("1", lambda U: [()] if not U else [])
X = Sp("X", lambda U: [U[0]] if len(U) == 1 else [])
E = Sp("E", lambda U: [frozenset(U)])
EPS = Sp("eps", lambda U: list(U))
L = Sp("L", lambda U: list(permutations(U)))


def _cycles(U):
    if not U:
        return []
    out = []
    for rest in permutations(U[1:]):
        o = (U[0],) + rest
        out.append(frozenset(zip(o, o[1:] + o[:1])))
    return out


C = Sp("C", _cycles)
S = Sp("S", lambda U: [frozenset(zip(U, p)) for p in permutations(U)])


def _setparts(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for part in _setparts(rest):
        yield [[first]] + part
        for i in range(len(part)):
            yield part[:i] + [[first] + part[i]] + part[i + 1:]


POW = Sp("℘", lambda U: [frozenset(c) for k in range(len(U) + 1) for c in combinations(U, k)])
PAR = Sp("Par", lambda U: [frozenset(frozenset(b) for b in p) for p in _setparts(list(U))])


def restrict(F, k, name=None):
    return Sp(name or f"{F.name}_{k}", lambda U: F.structs(U) if len(U) == k else [])


def molecular(n, H, name):
    """X^n/H: orbits {f o h : h in H} of bijections f : [n] -> U (H a list of perms of range(n))."""
    def structs(U):
        if len(U) != n:
            return []
        seen, out = set(), []
        for f in permutations(U):
            orb = frozenset(tuple(f[h[i]] for i in range(n)) for h in H)
            if orb not in seen:
                seen.add(orb)
                out.append(orb)
        return out
    return Sp(name, structs)


def const(k, name):
    """k distinct structures on every set, trivial action (k·E)."""
    return Sp(name, lambda U: [("const", str(i), frozenset(U)) for i in range(k)])


# ------------------------------------------------------------------ operations


def plus(*Fs, name=None):
    def structs(U):
        return [("+", str(i), s) for i, F in enumerate(Fs) for s in F.structs(U)]
    return Sp(name or "(" + " + ".join(F.name for F in Fs) + ")", structs)


def times(F, G, name=None):
    def structs(U):
        out = []
        for k in range(len(U) + 1):
            for A in combinations(U, k):
                B = tuple(u for u in U if u not in A)
                for f in F.structs(A):
                    for g in G.structs(B):
                        out.append(("P", frozenset(A), f, g))
        return out
    return Sp(name or f"{F.name}·{G.name}", structs)


def comp(F, G, name=None):
    def structs(U):
        out = []
        for part in _setparts(list(U)):
            blocks = tuple(frozenset(b) for b in part)
            gch = [G.structs(tuple(sorted(b, key=repr))) for b in blocks]
            if any(not g for g in gch):
                continue
            for f in F.structs(blocks):
                for gs in product(*gch):
                    out.append(("O", f, frozenset(zip(blocks, gs))))
        return out
    return Sp(name or f"{F.name}∘{G.name}", structs)


def deriv(F, name=None):
    return Sp(name or f"{F.name}'", lambda U: F.structs(tuple(U) + ("*" + str(sum(isinstance(u, str) for u in U)),)))


def point(F, name=None):
    return Sp(name or f"{F.name}•", lambda U: [("pt", s, u) for s in F.structs(U) for u in U])


def cart(F, G, name=None):
    return Sp(name or f"{F.name}×{G.name}",
              lambda U: [("x", f, g) for f in F.structs(U) for g in G.structs(U)])


def func(F, G, name=None):
    return Sp(name or f"{F.name}□{G.name}", lambda U: F.structs(tuple(G.structs(U))))


def colours(k):
    return Sp(f"{k}X", lambda U: [("col", str(i), U[0]) for i in range(k)] if len(U) == 1 else [])


# ------------------------------------------------------------------ groups, partitions


def cycle_type(p):
    n, seen, ct = len(p), [False] * len(p), []
    for i in range(n):
        if not seen[i]:
            j, l = i, 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            ct.append(l)
    return tuple(sorted(ct, reverse=True))


def partitions(n, maxp=None):
    maxp = n if maxp is None else maxp
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxp), 0, -1):
        for r in partitions(n - k, k):
            yield (k,) + r


def zee(lam):
    out = 1
    for l in set(lam):
        m = lam.count(l)
        out *= l ** m * factorial(m)
    return out


def rep(lam):
    """a permutation of range(n) of cycle type lam (consecutive intervals)."""
    p, s = [], 0
    for l in lam:
        p += [s + (i + 1) % l for i in range(l)]
        s += l
    return tuple(p)


def compose(p, q):  # p after q
    return tuple(p[q[i]] for i in range(len(q)))


def closure(gens, n):
    idt = tuple(range(n))
    G, frontier = {idt}, [idt]
    while frontier:
        new = []
        for a in frontier:
            for g in gens:
                b = compose(g, a)
                if b not in G:
                    G.add(b)
                    new.append(b)
        frontier = new
    return frozenset(G)


def young_gens(mu):
    gens, s = [], 0
    n = sum(mu)
    for l in mu:
        if l >= 2:
            t = list(range(n)); t[s], t[s + 1] = t[s + 1], t[s]; gens.append(tuple(t))
            c = list(range(n))
            for i in range(l):
                c[s + i] = s + (i + 1) % l
            gens.append(tuple(c))
        s += l
    return gens


def sym_gens(n):
    return young_gens((n,)) if n >= 2 else []


def all_subgroups(n):
    els = list(permutations(range(n)))
    subs = set()
    for a in els:
        for b in els:
            subs.add(closure([a, b], n))
    return subs


def dominated(a, b):  # a ⊴ b
    sa = sb = 0
    for i in range(max(len(a), len(b))):
        sa += a[i] if i < len(a) else 0
        sb += b[i] if i < len(b) else 0
        if sa > sb:
            return False
    return True


# ------------------------------------------------------------------ evaluation


def structs_n(F, n):
    return F.structs(tuple(range(n)))


def act(p, s):
    return relabel(dict(enumerate(p)), s)


def fix(F, n, p):
    return sum(1 for s in structs_n(F, n) if act(p, s) == s)


def mark(F, n, H):
    return sum(1 for s in structs_n(F, n) if all(act(h, s) == s for h in H))


def orbits(F, n, gens):
    st = structs_n(F, n)
    idx = {s: i for i, s in enumerate(st)}
    par = list(range(len(st)))

    def find(i):
        while par[i] != i:
            par[i] = par[par[i]]
            i = par[i]
        return i
    for g in gens:
        for i, s in enumerate(st):
            a, b = find(i), find(idx[act(g, s)])
            if a != b:
                par[a] = b
    reps = {}
    for i in range(len(st)):
        reps.setdefault(find(i), st[i])
    return list(reps.values())


def ocount(F, n, gens):
    return len(orbits(F, n, gens))


def types(F, n):
    return ocount(F, n, sym_gens(n))


def Zfix(F, n):
    return {lam: fix(F, n, rep(lam)) for lam in partitions(n)}


def young_orbits(F, n):
    return {mu: ocount(F, n, young_gens(mu)) for mu in partitions(n)}


# ------------------------------------------------------------------ characters (Murnaghan–Nakayama)


def mn_char(lam, mu):
    """chi^lam at cycle type mu, by removing border strips (beta-number / abacus form)."""
    if not mu:
        return 1 if sum(lam) == 0 else 0
    r, rest = mu[0], mu[1:]
    k = len(lam)
    beta = [lam[i] + (k - 1 - i) for i in range(k)]
    total = 0
    bs = set(beta)
    for b in beta:
        if b - r >= 0 and (b - r) not in bs:
            nb = sorted([x for x in beta if x != b] + [b - r], reverse=True)
            sign = (-1) ** sum(1 for x in beta if b - r < x < b)
            newlam = tuple(nb[i] - (k - 1 - i) for i in range(k))
            newlam = tuple(x for x in newlam if x > 0)
            total += sign * mn_char(newlam, rest)
    return total


def schur_coeffs(F, n):
    z = Zfix(F, n)
    return {lam: Fraction(sum(Fraction(mn_char(lam, mu) * z[mu], zee(mu)) for mu in partitions(n)))
            for lam in partitions(n)}


# ------------------------------------------------------------------ zoo

E2, E3, X2 = restrict(E, 2, "E2"), restrict(E, 3, "E3"), times(X, X, name="X²")
C3, C4 = restrict(C, 3, "C3"), restrict(C, 4, "C4")
XE2 = times(X, E2, name="X·E2")
P3a = plus(XE2, C3, E3, name="X·E2+C3+E3")
P3b = plus(C3, C3, C3, name="3C3")
L3 = restrict(L, 3, "L3")
Q3a = plus(L3, E3, E3, name="L3+2E3")
Q3b = plus(XE2, XE2, C3, name="2X·E2+C3")
V4 = [(0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)]
XV4 = molecular(4, V4, "X4/V4")
ZOO = [X, E, EPS, L, C, S, PAR, X2, E2, XE2, C3, plus(X, E2, name="X+E2"), times(E, C, name="E·C"),
       comp(E, E2, name="E(E2)"), point(C, name="C•"), cart(C, PAR, name="C×Par")]


def degmax(F):
    return 4 if F.name in ("C×Par",) else 5


# ------------------------------------------------------------------ A: orbit counts see only Z


def secA():
    subs = {n: all_subgroups(n) for n in range(1, 5)}
    for n, k in zip(range(1, 5), (1, 2, 6, 30)):
        check(len(subs[n]) == k, f"A0 subgroup count S_{n}: {len(subs[n])}")
    for F in ZOO:
        for n in range(1, 5):
            z = Zfix(F, n)
            for H in subs[n]:
                gens = list(H)
                direct = ocount(F, n, gens)
                if MUT == "orbit-as-mark":
                    pred = mark(F, n, H)
                else:
                    pred = Fraction(sum(z[cycle_type(h)] for h in H), len(H))
                check(direct == pred, f"A1 {F} n={n} |H|={len(H)}: {direct} vs {pred}")
    # the Burnside-kernel pair: equal orbit counts at every subgroup of S_3, different marks at S_3
    S3 = closure(sym_gens(3), 3)
    for H in subs[3]:
        check(ocount(Q3a, 3, list(H)) == ocount(Q3b, 3, list(H)), f"A3 orbit counts differ at |H|={len(H)}")
    check((mark(Q3a, 3, S3), mark(Q3b, 3, S3)) == (2, 0), "A3 marks at S_3")


# ------------------------------------------------------------------ B: Young orbit counts <-> Z


def young_matrix(n):
    P = list(partitions(n))
    A = {}
    for mu in P:
        Smu = closure(young_gens(mu), n)
        cnt = {}
        for s in Smu:
            cnt[cycle_type(s)] = cnt.get(cycle_type(s), 0) + 1
        for lam in P:
            denom = 1 if MUT == "young-no-average" else len(Smu)
            A[mu, lam] = Fraction(cnt.get(lam, 0), denom)
    return P, A


def solve(M, b):
    """exact Gaussian elimination: M (list of rows) x = b."""
    n = len(M)
    A = [list(map(Fraction, row)) + [Fraction(bb)] for row, bb in zip(M, b)]
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[piv] = A[piv], A[c]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c] / A[c][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [A[i][n] / A[i][i] for i in range(n)]


def secB():
    for n in range(1, 7):
        P, A = young_matrix(n)
        for mu in P:
            for lam in P:
                if A[mu, lam] != 0:
                    check(dominated(lam, mu), f"B1 support n={n} {mu} {lam}")
            check(A[mu, mu] == Fraction(1, prod(mu)), f"B2 diagonal n={n} {mu}")
    for F in ZOO + [P3a, P3b, Q3a, Q3b, XV4, C4]:
        for n in range(1, degmax(F) + 1):
            P, A = young_matrix(n)
            z, o = Zfix(F, n), young_orbits(F, n)
            for mu in P:
                check(o[mu] == sum(A[mu, lam] * z[lam] for lam in P), f"B3 {F} n={n} {mu}")
            rec = solve([[A[mu, lam] for lam in P] for mu in P], [o[mu] for mu in P])
            check(rec == [z[lam] for lam in P], f"B4 recover Z {F} n={n}")
            check(o[(n,)] == types(F, n) and o[(1,) * n] == len(structs_n(F, n)), f"B5 ends {F} n={n}")
    # Q2: Young marks against Young orbit counts are incomparable
    def ymarks(F, n):
        return {mu: mark(F, n, closure(young_gens(mu), n)) for mu in partitions(n)}
    check(ymarks(C4, 4) == ymarks(XV4, 4), "B6 C4, X4/V4 Young marks equal")
    check(young_orbits(C4, 4) != young_orbits(XV4, 4), "B6 C4, X4/V4 Young orbit counts differ")
    check(young_orbits(Q3a, 3) == young_orbits(Q3b, 3), "B7 Q3 Young orbit counts equal")
    check(ymarks(Q3a, 3) != ymarks(Q3b, 3), "B7 Q3 Young marks differ")
    print("  B6", {m: (ymarks(C4, 4)[m], young_orbits(C4, 4)[m], young_orbits(XV4, 4)[m]) for m in partitions(4)})


# ------------------------------------------------------------------ C: descent to the type series


def ft(F, n):
    return (len(structs_n(F, n)), types(F, n))


def secC():
    two = colours(2)
    rows = []

    def differ(label, A, B, n, level="t"):
        a, b = ft(A, n), ft(B, n)
        ok = (a[1] != b[1]) if level == "t" else (a != b)
        rows.append((label, n, a, b))
        check(ok, f"C {label}: {a} {b}")
    # premises: the pairs agree at the stated level
    check(types(E2, 2) == types(X2, 2) == 1, "C0 E2, X² equal type series")
    for n in range(0, 6):
        check(ft(P3a, n) == ft(P3b, n), f"C0 P3 pair equal (f,t) n={n}")
    check(Zfix(P3a, 3) != Zfix(P3b, 3), "C0 P3 pair Z differ")
    # failures at the type series
    differ("outer ∘ (2X): E2 vs X²", comp(E2, two), comp(X2, two), 2)
    differ("× X²: E2 vs X²", cart(E2, X2), cart(X2, X2), 2)
    differ("′: E2 vs X²", deriv(E2), deriv(X2), 1)
    differ("•: E2 vs X²", point(E2), point(X2), 2)
    differ("outer □ 2E: E2 vs X²", func(E2, const(2, "2E")), func(X2, const(2, "2E")), 1)
    differ("inner □ under E2: E2 vs X²", func(E2, E2), func(E2, X2), 2)
    # failures at (f, t): the degree-3 pair
    differ("outer ∘ (2X): P3 pair", comp(P3a, two), comp(P3b, two), 3, "ft")
    differ("× itself: P3 pair", cart(P3a, P3a), cart(P3b, P3a), 3, "ft")
    differ("′: P3 pair", deriv(P3a), deriv(P3b), 2, "ft")
    differ("•: P3 pair", point(P3a), point(P3b), 3, "ft")
    differ("outer □ (X²+E2): P3 pair", func(P3a, plus(X2, E2)), func(P3b, plus(X2, E2)), 2, "ft")
    differ("inner □ under ℘: P3 pair", func(POW, P3a), func(POW, P3b), 3, "ft")
    # descent where proved: product and inner substitution, on the same pairs
    for H in (E, C, plus(X, E2, name="X+E2")):
        for n in range(0, 6):
            a, b = types(times(E2, H), n), types(times(X2, H), n)
            check(a == b, f"C1 product descends E2/X² · {H} n={n}")
            a, b = types(times(P3a, H), n), types(times(P3b, H), n)
            check(a == b, f"C1 product descends P3 · {H} n={n}")
    for Fo in (E, C, L, plus(E2, X, name="E2+X")):
        for n in range(0, 7):
            a, b = types(comp(Fo, E2), n), types(comp(Fo, X2), n)
            check(a == b, f"C2 inner ∘ descends {Fo}(E2 vs X²) n={n}")
    for label, n, a, b in rows:
        print(f"  C  {label:32s} n={n}: (f,t) {a} vs {b}")


# ------------------------------------------------------------------ D: × from collective data


def dcoset_matrix(n):
    """D[mu, nu] = number of N-matrices with row sums mu, column sums nu = |S_mu \\ S_n / S_nu|."""
    P = list(partitions(n))

    def count(rows, cols):
        if not rows:
            return 1 if all(c == 0 for c in cols) else 0
        r, rest = rows[0], rows[1:]
        tot = 0

        def fill(i, rem, cur):
            nonlocal tot
            if i == len(cols):
                if rem == 0:
                    tot += count(rest, [c - x for c, x in zip(cols, cur)])
                return
            for x in range(min(rem, cols[i]) + 1):
                fill(i + 1, rem - x, cur + [x])
        fill(0, r, [])
        return tot
    return P, {(mu, nu): count(list(mu), list(nu)) for mu in P for nu in P}


def young_species(mu):
    F = ONE
    for l in mu:
        F = times(F, restrict(E, l))
    return F


def secD():
    for n in range(1, 6):
        P, D = dcoset_matrix(n)
        if n <= 4:
            for mu in P:
                o = young_orbits(young_species(mu), n)
                for nu in P:
                    check(D[mu, nu] == o[nu], f"D0 double cosets n={n} {mu} {nu}")
        M = [[D[mu, nu] for nu in P] for mu in P]
        if MUT == "gram-identity":
            M = [[1 if i == j else 0 for j in range(len(P))] for i in range(len(P))]
        pairs = [(F, G) for i, F in enumerate(ZOO[:12]) for G in ZOO[i:12]]
        for F, G in pairs:
            if n > 4 and (F.name in ("L", "S") and G.name in ("L", "S")):
                continue
            oF, oG = young_orbits(F, n), young_orbits(G, n)
            y = solve(M, [oG[nu] for nu in P])  # h-coefficients of Z_G
            pred = sum(oF[mu] * yy for mu, yy in zip(P, y))
            check(pred == types(cart(F, G), n), f"D1 T(F×G) from Young orbits {F},{G} n={n}")


# ------------------------------------------------------------------ E: Hall criterion; colours


def secE():
    for n in range(1, 6):
        P = list(partitions(n))
        dims = {lam: mn_char(lam, (1,) * n) for lam in P}
        check(sum(d * d for d in dims.values()) == factorial(n), f"E0 sum dim^2 n={n}")
    found = []
    cands = ZOO[:12] + [XV4, C4, molecular(4, [(0, 1, 2, 3), (1, 0, 2, 3)], "X4/<(01)>"),
                        molecular(4, [(0, 1, 2, 3), (1, 2, 3, 0), (2, 3, 0, 1), (3, 0, 1, 2)], "X4/C4")]
    for n in range(2, 5):
        sc = {F.name: schur_coeffs(F, n) for F in cands if structs_n(F, n)}
        for i, F in enumerate(cands):
            for G in cands[i:]:
                if F.name not in sc or G.name not in sc:
                    continue
                a, b = sc[F.name], sc[G.name]
                cross = sum(a[l] * b[l] for l in a if l != (n,) or MUT == "hall-with-trivial")
                lhs = types(cart(F, G), n) - types(F, n) * types(G, n)
                check(lhs == cross, f"E1 Hall criterion {F},{G} n={n}")
                nontriv = any(a[l] for l in a if l != (n,)) and any(b[l] for l in b if l != (n,))
                if cross == 0 and nontriv:
                    found.append((F.name, G.name, n))
    print("  E1 pairs with T(F×G) = T(F)T(G), both non-trivial:", found)
    check(any(f[2] == 4 for f in found), "E1 expected a degree-4 instance")
    # colours: types of F∘(kX) of colour content alpha are the S_alpha-orbit counts
    for F in [C, L, S, PAR, E2, XE2, C3, plus(X, E2, name="X+E2")]:
        for n in range(1, 5):
            k = n
            W = comp(F, colours(k))
            o = young_orbits(F, n)
            if MUT == "colour-as-mark":
                o = {mu: mark(F, n, closure(young_gens(mu), n)) for mu in partitions(n)}
            byc = {}
            for s in orbits(W, n, sym_gens(n)):
                cnt = [0] * k

                def walk(t):
                    if isinstance(t, tuple):
                        if len(t) == 3 and t[0] == "col":
                            cnt[int(t[1])] += 1
                            return
                        for x in t:
                            walk(x)
                    elif isinstance(t, frozenset):
                        for x in t:
                            walk(x)
                walk(s)
                key = tuple(sorted((c for c in cnt if c), reverse=True))
                byc.setdefault(tuple(cnt), 0)
                byc[tuple(cnt)] += 1
            for content, num in byc.items():
                mu = tuple(sorted((c for c in content if c), reverse=True))
                check(num == o[mu], f"E2 colour content {F} n={n} {content}")


# ------------------------------------------------------------------ F: fibres


def secF():
    def S_to_par(s):
        succ = dict(s)
        seen, blocks = set(), []
        for a in succ:
            if a not in seen:
                b, cyc = a, []
                while b not in seen:
                    seen.add(b)
                    cyc.append(b)
                    b = succ[b]
                blocks.append(frozenset(cyc))
        return frozenset(blocks)
    for n in range(1, 6):
        fib = {}
        for s in structs_n(S, n):
            fib.setdefault(S_to_par(s), []).append(s)
        reps = orbits(PAR, n, sym_gens(n))
        tot_orb = tot_size = 0
        for g in reps:
            stab = [p for p in permutations(range(n)) if act(p, g) == g]
            fibre = fib[g]
            idx = {s: i for i, s in enumerate(fibre)}
            seen, k = set(), 0
            for s in fibre:
                if s not in seen:
                    k += 1
                    for p in stab:
                        seen.add(act(p, s))
            tot_orb += k
            tot_size += len(fibre)
            check(k == 1, f"F1 Aut(g) transitive on fibre n={n}")
        check((tot_size if MUT == "fibre-size" else tot_orb) == types(S, n), f"F2 T_S from fibre orbits n={n}")
        check((tot_size == types(S, n)) == (n <= 2), f"F3 fibre sizes overcount n={n}")
    # (F·G)^fix ≅ F^fix · G^fix on counts: n! t_{F·G}(n) = sum binom(n,k) k! t_F(k) (n-k)! t_G(n-k)
    for F, G in [(C, E), (L, PAR), (E2, C), (S, X2)]:
        for n in range(0, 6):
            lhs = factorial(n) * types(times(F, G), n)
            rhs = sum(factorial(n) * types(F, k) * types(G, n - k) for k in range(n + 1))
            check(lhs == rhs, f"F4 product of fix-species {F},{G} n={n}")


# ------------------------------------------------------------------ G: hooks are derivatives; double cosets


def secG():
    for F in [C, L, S, PAR, E2, X2, XE2, C3, P3a, P3b, plus(X, E2, name="X+E2"), comp(E, E2, name="E(E2)")]:
        for n in range(1, 6):
            o = young_orbits(F, n)
            D = F
            for k in range(0, n + 1):
                hook = tuple(sorted(((n - k,) if n - k else ()) + (1,) * k, reverse=True))
                if MUT == "hook-shift" and k:
                    hook = tuple(sorted(((n - k + 1,) if n - k + 1 else ()) + (1,) * (k - 1), reverse=True))
                check(o[hook] == types(D, n - k), f"G1 hook {F} n={n} k={k}")
                D = deriv(D)
    # the projection types(F×G) -> types(F) × types(G): fibre over (s, t) has |Aut(s)\\S_n/Aut(t)| points
    pairs = [(EPS, C), (C, PAR), (C, XE2), (PAR, C3), (XE2, C3), (EPS, XV4), (L, C), (PAR, PAR), (E2, X2)]
    for F, G in pairs:
        for n in range(2, 5):
            if not structs_n(F, n) or not structs_n(G, n):
                continue
            allp = list(permutations(range(n)))
            auts = lambda H: [[p for p in allp if act(p, r) == r] for r in orbits(H, n, sym_gens(n))]
            tot, alltrivial = 0, True
            for As in auts(F):
                for At in auts(G):
                    dc = len({frozenset(compose(compose(a, g), b) for a in As for b in At) for g in allp})
                    tot += dc
                    alltrivial &= dc == 1
            check(tot == types(cart(F, G), n), f"G2 double cosets sum {F},{G} n={n}")
            check(alltrivial == (types(cart(F, G), n) == types(F, n) * types(G, n)), f"G3 criterion {F},{G} n={n}")


def main():
    for name, f in [("A", secA), ("B", secB), ("C", secC), ("D", secD), ("E", secE), ("F", secF), ("G", secG)]:
        before, nf = CHECKS, len(FAILS)
        f()
        print(f"section {name}: {CHECKS - before} checks, {len(FAILS) - nf} failures")
    print(f"total: {CHECKS} checks, {len(FAILS)} failures" + (f" (mutation {MUT})" if MUT else ""))
    for m in FAILS[:10]:
        print("  FAIL", m)
    sys.exit(1 if FAILS and not MUT else 0)


if __name__ == "__main__":
    main()
