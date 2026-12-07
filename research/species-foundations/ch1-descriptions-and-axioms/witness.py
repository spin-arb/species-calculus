"""Finite checks for species-descriptions.md and the second reading of
species-axioms-and-cycle-types.md (bll-2013 §1.1, §1.2, Ex. 1.2-1.19).

Written without reading research/species-foundations/bll2013-ch1-denominator/witness.py.
Every species is an explicit function U -> list of structures, with transport
along a bijection given as a dict.  Run: python3 -I witness.py
"""
import itertools, math
from fractions import Fraction
from collections import Counter

FAIL = []
N_CHECKS = 0


def ck(cond, msg):
    global N_CHECKS
    N_CHECKS += 1
    if not cond:
        FAIL.append(msg)


def perms(U):
    U = list(U)
    for p in itertools.permutations(U):
        yield dict(zip(U, p))


def cycle_type(sig):
    seen, lam = set(), Counter()
    for u in sig:
        if u in seen:
            continue
        k, v = 0, u
        while v not in seen:
            seen.add(v); v = sig[v]; k += 1
        lam[k] += 1
    return tuple(sorted(lam.items()))


def z_of(lam):
    return math.prod(k ** m * math.factorial(m) for k, m in lam)


def compose(t, s):
    return {u: t[s[u]] for u in s}


def inverse(s):
    return {v: u for u, v in s.items()}


# ---------------------------------------------------------------- species
fs = frozenset


class Sp:
    def __init__(self, name, gen, tr):
        self.name, self.gen, self.tr = name, gen, tr


def relabel(x, s):
    """Generic transport by image on nested tuples/frozensets of atoms."""
    if isinstance(x, frozenset):
        return fs(relabel(y, s) for y in x)
    if isinstance(x, tuple):
        return tuple(relabel(y, s) for y in x)
    if x is None:
        return None
    return s[x]


def by_image(name, gen):
    return Sp(name, gen, relabel)


# §1.1.4: the algorithm B.  A binary rooted tree on U is None (U empty) or a
# triple (left, root, right) with left on V, right on W, U = V + {root} + W.
def gen_B(U):
    U = fs(U)
    if not U:
        return [None]
    out = []
    for r in sorted(U):
        rest = sorted(U - {r})
        for k in range(len(rest) + 1):
            for V in itertools.combinations(rest, k):
                W = fs(rest) - fs(V)
                for l in gen_B(V):
                    for rr in gen_B(W):
                        out.append((l, r, rr))
    return out


def tr_B(t, s):  # the algorithm's own transport: replace each label
    if t is None:
        return None
    l, r, rr = t
    return (tr_B(l, s), s[r], tr_B(rr, s))


B = Sp("B", gen_B, tr_B)


def subsets(U):
    U = sorted(U)
    for k in range(len(U) + 1):
        for c in itertools.combinations(U, k):
            yield fs(c)


def set_partitions(U):
    U = sorted(U)
    if not U:
        yield fs(); return
    a, rest = U[0], U[1:]
    for p in set_partitions(rest):
        yield fs(p | {fs([a])})
        for b in p:
            yield fs((p - {b}) | {b | {a}})


def lin(U):
    return [tuple(p) for p in itertools.permutations(sorted(U))]


def perm_structs(U):  # a permutation as a frozenset of pairs (u, s(u))
    U = sorted(U)
    return [fs(zip(U, p)) for p in itertools.permutations(U)]


def is_cyclic(pairs, U):
    if not U:
        return False
    d = dict(pairs); u0 = next(iter(U)); v, k = d[u0], 1
    while v != u0:
        v = d[v]; k += 1
    return k == len(U)


def gen_C(U):
    return [p for p in perm_structs(U) if is_cyclic(p, fs(U))]


def gen_Der(U):
    return [p for p in perm_structs(U) if all(a != b for a, b in p)]


def gen_Inv(U):
    return [p for p in perm_structs(U) if all(dict(p)[b] == a for a, b in p)]


def gen_End(U):
    U = sorted(U)
    return [fs(zip(U, f)) for f in itertools.product(U, repeat=len(U))]


def gen_G(U):
    pairs = [fs(c) for c in itertools.combinations(sorted(U), 2)]
    return [fs(c) for k in range(len(pairs) + 1) for c in itertools.combinations(pairs, k)]


# §1.1.7 polygons: the edge set of a Hamiltonian cycle of the complete graph on U, |U| >= 3.
def gen_P(U):
    U = sorted(U)
    if len(U) < 3:
        return []
    out = set()
    for p in itertools.permutations(U[1:]):
        cyc = (U[0],) + p
        out.add(fs(fs((cyc[i], cyc[(i + 1) % len(cyc)])) for i in range(len(cyc))))
    return list(out)


def gen_A(U):  # rooted trees as frozenset of (child, parent) edges plus root
    U = sorted(U)
    out = []
    for r in U:
        others = [u for u in U if u != r]
        for par in itertools.product(U, repeat=len(others)):
            d = dict(zip(others, par))
            ok = True
            for u in others:  # every vertex reaches r
                v, seen = u, set()
                while v != r:
                    if v in seen:
                        ok = False; break
                    seen.add(v); v = d[v]
                if not ok:
                    break
            if ok:
                out.append((r, fs(d.items())))
    return out


def gen_H(U):  # hedges L(A): a list of rooted trees whose vertex sets partition U
    out = []
    for p in set_partitions(U):
        blocks = list(p)
        for order in itertools.permutations(blocks):
            for trees in itertools.product(*[gen_A(b) for b in order]):
                out.append(tuple(trees))
    return out


def gen_Bal(U):  # ballots L(E+): ordered set partitions
    return [tuple(o) for p in set_partitions(U) for o in itertools.permutations(list(p))]


def gen_E3(U):  # tricolorations E.E.E: (U1, U2, U3) with U = U1+U2+U3
    U = sorted(U)
    return [tuple(fs(u for u, c in zip(U, col) if c == i) for i in range(3))
            for col in itertools.product(range(3), repeat=len(U))]


SPECIES = {
    "0": by_image("0", lambda U: []),
    "1": by_image("1", lambda U: [fs(U)] if not U else []),
    "X": by_image("X", lambda U: [fs(U)] if len(U) == 1 else []),
    "E": by_image("E", lambda U: [fs(U)]),
    "E+": by_image("E+", lambda U: [fs(U)] if U else []),
    "eps": by_image("eps", lambda U: sorted(U)),
    "L": by_image("L", lin),
    "S": by_image("S", perm_structs),
    "C": by_image("C", gen_C),
    "Der": by_image("Der", gen_Der),
    "Inv": by_image("Inv", gen_Inv),
    "End": by_image("End", gen_End),
    "pow": by_image("pow", lambda U: list(subsets(U))),
    "Par": by_image("Par", lambda U: list(set_partitions(U))),
    "G": by_image("G", gen_G),
    "P": by_image("P", gen_P),
    "A": by_image("A", gen_A),
    "H": by_image("H", gen_H),
    "Bal": by_image("Bal", gen_Bal),
    "E3": by_image("E3", gen_E3),
    "B": B,
}
NMAX = {"End": 5, "G": 5, "H": 5, "A": 5, "B": 5, "P": 6, "Bal": 5, "E3": 6}


def U_of(n):
    return list(range(n))


def orbits(F, n):
    U = U_of(n)
    S = F.gen(U)
    idx = {s: i for i, s in enumerate(S)}
    seen, orbs = set(), 0
    for s in S:
        if s in seen:
            continue
        orbs += 1
        for sig in perms(U):
            seen.add(F.tr(s, sig))
    return orbs


def fix_by_type(F, n):
    U = U_of(n)
    S = F.gen(U)
    Sset = set(S)
    by = {}
    for sig in perms(U):
        lam = cycle_type(sig)
        if lam in by:
            continue
        by[lam] = sum(1 for s in S if F.tr(s, sig) == s)
    return S, Sset, by


# ------------------------------------------------- W1: functoriality, Ex. 1.2
def w_functorial():
    for name, F in SPECIES.items():
        for n in range(0, min(NMAX.get(name, 6), 4) + 1):
            U = U_of(n)
            S = F.gen(U)
            Sset = set(S)
            ck(len(Sset) == len(S), f"{name}: duplicate structures n={n}")
            Ps = list(perms(U))
            for sig in Ps:
                img = [F.tr(s, sig) for s in S]
                ck(set(img) == Sset, f"{name}: image not F[U] n={n}")
                ck(len(set(img)) == len(S), f"{name}: transport not injective n={n}")  # Ex. 1.2
                inv = inverse(sig)
                ck(all(F.tr(F.tr(s, sig), inv) == s for s in S), f"{name}: F[s^-1] != F[s]^-1")
            ck(all(F.tr(s, {u: u for u in U}) == s for s in S), f"{name}: identity n={n}")
            for sig in Ps[:6]:
                for tau in Ps[-6:]:
                    ck(all(F.tr(s, compose(tau, sig)) == F.tr(F.tr(s, sig), tau) for s in S),
                       f"{name}: (1.3) fails n={n}")
            # across different sets: U -> V -> W
            V = [f"v{u}" for u in U]
            W = [f"w{u}" for u in U]
            if n <= 3:
                for p in itertools.permutations(V):
                    s1 = dict(zip(U, p))
                    s2 = {v: "w" + v[1:] for v in V}
                    SV = set(F.gen(V))
                    ck(all(F.tr(s, s1) in SV for s in S), f"{name}: U->V image")
                    ck(all(F.tr(s, compose(s2, s1)) == F.tr(F.tr(s, s1), s2) for s in S),
                       f"{name}: U->V->W")


# ------------------------------------------------- W2: §1.1.4, the algorithm B
def catalan(n):
    return math.comb(2 * n, n) // (n + 1)


def w_binary():
    # the source's sample structure, p. 12
    U = list("abcdef")
    t = ((None, "b", (None, "d", None)), "c", (None, "a", ((None, "f", None), "e", None)))
    ck(t in set(gen_B(U)), "sample structure not produced by B on {a..f}")
    cap = {u: u.upper() for u in U}
    ck(tr_B(t, cap) == ((None, "B", (None, "D", None)), "C", (None, "A", ((None, "F", None), "E", None))),
       "transport by capitals")
    # Figure 1.7: root c; children b (left), a (right); d right of b; e right of a; f left of e
    ck(t[1] == "c" and t[0][1] == "b" and t[2][1] == "a" and t[0][2][1] == "d"
       and t[0][0] is None and t[2][0] is None and t[2][2][1] == "e" and t[2][2][0][1] == "f"
       and t[2][2][2] is None, "Figure 1.7 reading")
    for n in range(0, 6):
        S = gen_B(U_of(n))
        ck(len(S) == math.factorial(n) * catalan(n), f"|B[{n}]| != n! Cat(n)")
        # B = 1 + X.B^2 : decomposition by root is a bijection onto the right side
        if n:
            rhs = sum(math.comb(n - 1, k) * len(gen_B(range(k))) * len(gen_B(range(n - 1 - k)))
                      for k in range(n))
            ck(len(S) == n * rhs // 1 if False else len(S) == n * sum(
                math.comb(n - 1, k) * math.factorial(k) * catalan(k) * math.factorial(n - 1 - k) * catalan(n - 1 - k)
                for k in range(n)), f"B=1+XB^2 count n={n}")
        # asymmetry: only the identity fixes a structure
        for sig in perms(U_of(n)):
            if any(sig[u] != u for u in sig):
                ck(all(tr_B(s, sig) != s for s in S), f"B not asymmetric n={n}")
        ck(orbits(B, n) == catalan(n), f"B types n={n}")
    # transport is relabel-by-image: equals generic image on the nested tuple
    for s in gen_B(range(4)):
        for sig in perms(range(4)):
            ck(tr_B(s, sig) == relabel(s, sig), "B transport != transport by image")


# ------------------------------------------------- W3: §1.1.5 operations
def bell(n):
    return sum(1 for _ in set_partitions(range(n)))


def fubini(n):
    return sum(math.factorial(k) * stirling2(n, k) for k in range(n + 1))


def stirling2(n, k):
    if n == k:
        return 1
    if k == 0 or k > n:
        return 0
    return k * stirling2(n - 1, k) + stirling2(n - 1, k - 1)


def derangements(n):
    return round(math.factorial(n) * sum((-1) ** k / math.factorial(k) for k in range(n + 1)))


def w_operations():
    for n in range(0, 7):
        ck(len(gen_E3(U_of(n))) == 3 ** n, f"|E^3[{n}]|")
        S, Sset, fx = fix_by_type(SPECIES["E3"], n)
        for lam, f in fx.items():
            ck(f == 3 ** sum(m for _, m in lam), f"fix E3 {lam}")
        ck(len(SPECIES["E+"].gen(U_of(n))) + (1 if n == 0 else 0) == 1, "1 + E+ = E")
        if n <= 6:
            ck(len(gen_Der(U_of(n))) == derangements(n), f"|Der[{n}]|")
    for n in range(0, 6):
        H = gen_H(U_of(n))
        ck(len(set(H)) == len(H), "H duplicates")
        ck(len(H) == (n ** n if n else 1), f"|H[{n}]| != n^n")
        ck(len(gen_Bal(U_of(n))) == fubini(n), f"|Bal[{n}]| Fubini")
    # E.Der = S: the natural map (fixed set, derangement of the rest) -> permutation
    for n in range(0, 6):
        U = U_of(n)
        lhs = [(K, d) for K in subsets(U) for d in gen_Der(fs(U) - K)]
        def phi(K, d):
            return fs(set(d) | {(u, u) for u in K})
        img = [phi(K, d) for K, d in lhs]
        ck(set(img) == set(perm_structs(U)) and len(set(img)) == len(img), f"E.Der -> S bijective n={n}")
        for sig in perms(U):
            ck(all(relabel(phi(K, d), sig) == phi(relabel(K, sig), relabel(d, sig)) for K, d in lhs),
               f"E.Der -> S natural n={n}")
    # cancellation, the induction step: fix counts of Der are forced by those of S and E
    # fix_{E.F}(sig) = sum over sig-stable K with fix_F(sig|K^c) ... checked as Z_Der = Z_S / Z_E
    for n in range(0, 6):
        fxD = {}
        for m in range(0, n + 1):
            fxD.update(fix_by_type(SPECIES["Der"], m)[2])
        _, _, fxS = fix_by_type(SPECIES["S"], n)
        for lam in fxS:
            # sig of type lam; E.Der fixed structures = sum over unions K of cycles of fix Der on the rest
            cyc = [k for k, m in lam for _ in range(m)]
            tot = 0
            for r in range(len(cyc) + 1):
                for chosen in itertools.combinations(range(len(cyc)), r):
                    rest = Counter(cyc[i] for i in range(len(cyc)) if i not in chosen)
                    tot += fxD.get(tuple(sorted(rest.items())), 0)
            ck(tot == fxS[lam], f"fix(E.Der) != fix(S) at {lam}")


# ------------------------------------------------- W4: §1.1.7 polygons
def w_polygons():
    for n in range(0, 7):
        F = SPECIES["P"]
        S = gen_P(U_of(n))
        ck(len(S) == (math.factorial(n - 1) // 2 if n >= 3 else 0), f"|P[{n}]|")
        ck(orbits(F, n) == (1 if n >= 3 else 0), f"P types n={n}")
        # P = C_{>=3} / inversion: forgetting orientation is 2-to-1 and natural
        if n >= 3:
            Cs = gen_C(U_of(n))
            forget = lambda c: fs(fs(e) for e in c)
            ck(all(sum(1 for c in Cs if forget(c) == p) == 2 for p in S), f"C->P 2-to-1 n={n}")
            for sig in list(perms(U_of(n)))[:60]:
                ck(all(relabel(forget(c), sig) == forget(relabel(c, sig)) for c in Cs), "C->P natural")
        # Z_P coefficient against the dihedral closed form
        _, _, fx = fix_by_type(F, n)
        for lam, f in fx.items():
            ck(f == fix_P_closed(lam, n), f"fix P at {lam}: {f} vs {fix_P_closed(lam, n)}")
    # 2P and C_{>=3}: equipotent, cycle index differ at n = 3
    _, _, fxP = fix_by_type(SPECIES["P"], 3)
    _, _, fxC = fix_by_type(SPECIES["C"], 3)
    ck(all(2 * fxP[l] == fxC[l] for l in fxP if l == ((1, 3),)), "2P, C equipotent n=3")
    ck(any(2 * fxP[l] != fxC[l] for l in fxP), "2P, C distinct Z at n=3")
    ck(orbits(SPECIES["C"], 3) == 1 and 2 * orbits(SPECIES["P"], 3) == 2, "type series 2 vs 1 at n=3")


def ZP_coeff(lam, n):
    """Coefficient of x^lam in Z(D_n) acting on the n vertices (n >= 3):
    (1/2n) sum_{d | n} phi(d) x_d^(n/d) + reflections: n odd 1/2 x1 x2^((n-1)/2);
    n even 1/4 x2^(n/2) + 1/4 x1^2 x2^((n-2)/2)."""
    if n < 3:
        return Fraction(0)
    c = Fraction(0)
    d = dict(lam)
    if len(d) == 1:
        (k, m), = lam
        phi = sum(1 for a in range(1, k + 1) if math.gcd(a, k) == 1)
        c += Fraction(phi, 2 * n)
    if n % 2 == 1 and d == {1: 1, 2: (n - 1) // 2}:
        c += Fraction(1, 2)
    if n % 2 == 0 and d == {2: n // 2}:
        c += Fraction(1, 4)
    if n % 2 == 0 and d == {1: 2, 2: (n - 2) // 2}:
        c += Fraction(1, 4)
    return c


def fix_P_closed(lam, n):
    v = ZP_coeff(lam, n) * z_of(lam)
    assert v.denominator == 1
    return int(v)


# ------------------------------------------------- W5: second reading of the axioms record
def w_axioms():
    for n in range(0, 7):
        U = U_of(n)
        cls = Counter(cycle_type(s) for s in perms(U))
        for lam, c in cls.items():
            ck(c == math.factorial(n) // z_of(lam), f"Ex. 1.16 class size {lam}")
            # Ex. 1.16 hint: automorphisms of sig (tau with tau^-1 sig tau = sig) number aut(n) = z
        if n <= 5:
            for sig in list(perms(U))[:: max(1, math.factorial(n) // 20)]:
                cent = sum(1 for t in perms(U) if compose(inverse(t), compose(sig, t)) == sig)
                ck(cent == z_of(cycle_type(sig)), "centraliser order != z")
    closed = {
        "E": lambda lam, n: 1,
        "L": lambda lam, n: math.factorial(n) if all(k == 1 for k, _ in lam) or n == 0 else 0,
        "S": lambda lam, n: z_of(lam),
        "eps": lambda lam, n: dict(lam).get(1, 0),
        "pow": lambda lam, n: 2 ** sum(m for _, m in lam),
        "X": lambda lam, n: 1 if n == 1 else 0,
        "1": lambda lam, n: 1 if n == 0 else 0,
        "0": lambda lam, n: 0,
        "C": lambda lam, n: (lambda d: (sum(1 for a in range(1, k + 1) if math.gcd(a, k) == 1)
                                        * k ** (m - 1) * math.factorial(m - 1)) if len(d) == 1 and (k := next(iter(d))) and (m := d[k]) else 0)(dict(lam)) if n else 0,
        "End": lambda lam, n: math.prod(sum(dd * dict(lam).get(dd, 0) for dd in range(1, k + 1) if k % dd == 0) ** m
                                        for k, m in lam),
        "Inv": lambda lam, n: inv_fix(lam),
    }
    for name, f in closed.items():
        for n in range(0, NMAX.get(name, 6) + 1):
            S, Sset, fx = fix_by_type(SPECIES[name], n)
            for lam, v in fx.items():
                ck(v == f(lam, n), f"fix {name} at {lam}: {v} vs {f(lam, n)}")
            # (6): F(x) and F~(x) from Z (Burnside)
            Zc = {lam: Fraction(v, z_of(lam)) for lam, v in fx.items()}
            ck(Zc.get(((1, n),) if n else (), 0) * math.factorial(n) == len(S), f"{name}: F(x) from Z n={n}")
            ck(sum(Zc.values()) == orbits(SPECIES[name], n), f"{name}: F~ from Z (Burnside) n={n}")
    # Ex. 1.15: cycle type of F[sig] depends only on type(sig)
    for name in ["Par", "G", "Inv", "C", "A"]:
        for n in range(0, 5):
            S = SPECIES[name].gen(U_of(n))
            seen = {}
            for sig in perms(U_of(n)):
                img = {s: SPECIES[name].tr(s, sig) for s in S}
                ct = cycle_type(img) if S else ()
                lam = cycle_type(sig)
                if lam in seen:
                    ck(seen[lam] == ct, f"Ex. 1.15 {name} {lam}")
                seen[lam] = ct
    # Ex. 1.14 a: unique order-preserving bijection; b: conjugacy iff cycle type
    for n in range(0, 5):
        U = U_of(n)
        for s in lin(U):
            for t in lin(U):
                ck(sum(1 for sig in perms(U) if relabel(s, sig) == t) == 1, "Ex. 1.14 a")
        P = perm_structs(U)
        for a in P[:12]:
            for b in P:
                iso = any(relabel(a, sig) == b for sig in perms(U))
                ck(iso == (cycle_type(dict(a)) == cycle_type(dict(b))), "Ex. 1.14 b")
        ck(orbits(SPECIES["L"], n) == 1 and orbits(SPECIES["S"], n) == partitions(n), "Ex. 1.10")
        ck(orbits(SPECIES["Par"], n) == partitions(n), "Ex. 1.12")
    # Ex. 1.6 b: rebuild a species from S_n-sets and recover the action
    for name in ["C", "Par", "Inv"]:
        for n in range(0, 5):
            Fn = SPECIES[name].gen(U_of(n))
            act = lambda pi, x: SPECIES[name].tr(x, pi)
            V = ["p", "q", "r", "s", "t"][:n]
            # F[V] = (Bij([n],V) x F_n)/~ ; class of (f, x) represented by f∘x (relabel x along f)
            classes = {}
            for f in itertools.permutations(V):
                fd = dict(zip(range(n), f))
                for x in Fn:
                    for pi in perms(range(n)):
                        key = (tuple(compose(fd, inverse(pi))[i] for i in range(n)), act(pi, x))
                        classes.setdefault((f, x), set()).add(key)
            reps = {frozenset(v) for v in classes.values()}
            ck(len(reps) == len(Fn), f"Ex. 1.6 b |F[V]| {name} n={n}")
    # Ex. 1.19 b: two distinct but isomorphic species: pow and 2^U (maps U -> {0,1})
    for n in range(0, 6):
        U = U_of(n)
        P = list(subsets(U))
        T = [fs(zip(U, bits)) for bits in itertools.product((0, 1), repeat=n)]
        alpha = lambda K: fs((u, 1 if u in K else 0) for u in U)
        ck(set(map(alpha, P)) == set(T) and len(P) == len(T) and (set(P) != set(T) or n == 0), "pow vs 2^U distinct (n >= 1), bijective")
        for sig in perms(U):
            tr2 = lambda g: fs((sig[u], b) for u, b in g)
            ck(all(alpha(relabel(K, sig)) == tr2(alpha(K)) for K in P), "pow ~ 2^U natural")


def inv_fix(lam):
    # involutions commuting with sig: on each block of m k-cycles, choose a matching of the
    # cycles (pairs swapped by the involution, k ways each to align) and, for unmatched
    # cycles, an involution on a single k-cycle commuting with it (1 way if k odd, 2 ways if k even:
    # identity or the half-rotation).
    tot = 1
    for k, m in lam:
        s = 0
        for p in range(0, m // 2 + 1):
            match = math.comb(m, 2 * p) * double_fact(2 * p - 1) * k ** p
            s += match * (1 if k % 2 else 2) ** (m - 2 * p)
        tot *= s
    return tot


def double_fact(n):
    return math.prod(range(n, 0, -2)) if n > 0 else 1


def partitions(n):
    p = [1] + [0] * n
    for k in range(1, n + 1):
        for i in range(k, n + 1):
            p[i] += p[i - k]
    return p[n]


# ------------------------------------------------- W6: mutations (each must be detected)
def w_mutations():
    detected = []
    # (a) B transport that also mirrors left and right: not functorial
    def mirror(t):
        return None if t is None else (mirror(t[2]), t[1], mirror(t[0]))
    bad = lambda t, s: mirror(tr_B(t, s))
    S = gen_B(range(3)); Ps = list(perms(range(3)))
    detected.append(any(bad(bad(t, a), b) != bad(t, compose(b, a)) for t in S for a in Ps for b in Ps))
    # (b) Z_P without the reflection terms
    _, _, fx = fix_by_type(SPECIES["P"], 5)
    detected.append(any(v != int(Fraction(1, 2 * 5) * z_of(l) * (1 if len(dict(l)) == 1 else 0)
                                 * sum(1 for a in range(1, l[0][0] + 1) if math.gcd(a, l[0][0]) == 1))
                        for l, v in fx.items()))
    # (c) the axioms record's first-draft error: fix L[id] = 1
    _, _, fxL = fix_by_type(SPECIES["L"], 3)
    detected.append(fxL[((1, 3),)] != 1)
    # (d) "2P = C_{>=3}" as species: their fixed-point counts differ somewhere
    _, _, a = fix_by_type(SPECIES["P"], 4); _, _, b = fix_by_type(SPECIES["C"], 4)
    detected.append(any(2 * a[l] != b[l] for l in a))
    # (e) E.Der -> S with the fixed set dropped: not surjective
    U = U_of(3)
    img = {fs(d) for K in subsets(U) for d in gen_Der(fs(U) - K)}
    detected.append(img != set(perm_structs(U)))
    # (f) a non-natural bijection pow -> 2^U (complement on even-size sets) fails naturality? it is natural;
    #     use instead the bijection that fixes a chosen element 0 as special: K -> K xor {0}
    U = U_of(3)
    alpha = lambda K: fs((u, 1 if (u in K) != (u == 0) else 0) for u in U)
    detected.append(any(alpha(relabel(K, s)) != fs((s[u], v) for u, v in alpha(K))
                        for K in subsets(U) for s in perms(U)))
    for i, d in enumerate(detected):
        ck(d, f"mutation {'abcdef'[i]} not detected")
    return detected


if __name__ == "__main__":
    for name, w in [("W1 functoriality (Ex. 1.2, (1.3), (1.4))", w_functorial),
                    ("W2 §1.1.4 binary rooted trees", w_binary),
                    ("W3 §1.1.5 operations", w_operations),
                    ("W4 §1.1.7 polygons", w_polygons),
                    ("W5 second reading of species-axioms-and-cycle-types", w_axioms),
                    ("W6 mutations", w_mutations)]:
        before, fb = N_CHECKS, len(FAIL)
        w()
        print(f"{name}: {N_CHECKS - before} checks, {len(FAIL) - fb} failures")
    print(f"total: {N_CHECKS} checks, {len(FAIL)} failures")
    for f in FAIL[:40]:
        print("FAIL", f)
