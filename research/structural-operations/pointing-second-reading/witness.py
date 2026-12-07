"""Independent witness for the second reading of library/laws/pointing.md.

Written without reusing research/structural-operations/pointing-exercises/witness.py.
Run from the repository root:  python3 research/structural-operations/pointing-second-reading/witness.py

Sections
  A  Oct* = L+ . L(2X)   (the cancellation-free core of Ex. 2.40 b), explicit map
  B  Oct* + X.L = 2X . L(2X)   (pointing C(2X) = Oct + C), explicit map
  C  V versus End+: fixed points of every permutation, n <= 4; Prop. 2.33 c for V and End
  D  octopus tentacles: mean and variance by enumeration against the closed forms, 1 <= n <= 7
  E  Ex. 2.39 b, n <= 60, exact
  F  Ex. 2.41: m^n = sum S(n,k) (m)_k and sum_k s(n,k) S(k,j) = delta, n, m <= 12
"""
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial

CHECKS = 0
FAIL = 0


def ok(cond, msg):
    global CHECKS, FAIL
    CHECKS += 1
    if not cond:
        FAIL += 1
        print("FAIL", msg)


# ---------- set partitions, octopuses --------------------------------------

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


def canon_cycle(items):
    """A cycle of hashable items, canonical by rotating its minimum (by repr key) first."""
    items = tuple(items)
    if not items:
        return items
    k = min(range(len(items)), key=lambda i: key(items[i]))
    return items[k:] + items[:k]


def key(x):
    # total order on nested tuples of ints
    if isinstance(x, tuple):
        return (1, tuple(key(y) for y in x))
    return (0, x)


def octopuses(U):
    """Oct = C(L+): cycles of nonempty lists."""
    out = set()
    for p in set_partitions(U):
        tentacle_choices = [list(permutations(b)) for b in p]
        for ts in product(*tentacle_choices):
            first, rest = ts[0], ts[1:]
            for order in permutations(rest):
                out.add(canon_cycle((first,) + order))
    return out


def relabel(x, s):
    if isinstance(x, tuple):
        return tuple(relabel(y, s) for y in x)
    return s[x]


def oct_transport(o, s):
    return canon_cycle(relabel(o, s))


# ---------- A: Oct* = L+ . L(2X) ------------------------------------------
# Pointed octopus (o, u), u in tentacle T = (t1..tm) at position i (1-based).
# Image: (ell, w) with ell = (t1..ti) a nonempty list, and w a word of (letter, colour):
# t_{i+1..m} in colour 0, then the remaining tentacles in cyclic order after T,
# each with its first letter in colour 1 and the rest in colour 0.

def A_forward(o, u):
    j = next(k for k, t in enumerate(o) if u in t)
    T = o[j]
    i = T.index(u)
    ell = T[: i + 1]
    w = [(x, 0) for x in T[i + 1:]]
    for t in o[j + 1:] + o[:j]:
        w.append((t[0], 1))
        w.extend((x, 0) for x in t[1:])
    return (tuple(ell), tuple(w))


def A_inverse(ell, w):
    pieces, cur = [], list(ell)
    for x, c in w:
        if c == 1:
            pieces.append(tuple(cur))
            cur = [x]
        else:
            cur.append(x)
    pieces.append(tuple(cur))
    # the first piece is the pointed tentacle; u is the last letter of ell
    return canon_cycle(tuple(pieces)), ell[-1]


def lplus_L2X(U):
    """(ell, w): ell a nonempty list on a subset, w a 2-coloured word on the rest."""
    U = list(U)
    out = set()
    for r in range(1, len(U) + 1):
        for perm in permutations(U):
            ell, rest = perm[:r], perm[r:]
            for cols in product((0, 1), repeat=len(rest)):
                out.add((ell, tuple(zip(rest, cols))))
    return out


def gens(n):
    """Generators of S_n: a transposition and an n-cycle (as dicts on 1..n)."""
    g = []
    if n >= 2:
        t = {i: i for i in range(1, n + 1)}
        t[1], t[2] = 2, 1
        g.append(t)
        c = {i: i % n + 1 for i in range(1, n + 1)}
        g.append(c)
    return g


def section_A(nmax=6):
    for n in range(1, nmax + 1):
        U = list(range(1, n + 1))
        octs = octopuses(U)
        ok(len(octs) == factorial(n - 1) * (2 ** n - 1), f"A |Oct[{n}]|")
        pointed = [(o, u) for o in octs for u in U]
        images = {A_forward(o, u) for o, u in pointed}
        target = lplus_L2X(U)
        ok(len(images) == len(pointed), f"A injective n={n}")
        ok(images == target, f"A onto n={n}")
        for o, u in pointed:
            ok(A_inverse(*A_forward(o, u)) == (o, u), f"A inverse n={n}")
        for s in gens(n):
            for o, u in pointed:
                ell, w = A_forward(o, u)
                lhs = A_forward(oct_transport(o, s), s[u])
                rhs = (relabel(ell, s), tuple((s[x], c) for x, c in w))
                ok(lhs == rhs, f"A natural n={n}")


# ---------- B: Oct* + X.L = 2X . L(2X) ------------------------------------
# Oct + C = C(2X) (cartesian-product record): colour 1 marks the first letter of a tentacle.
# Pointing C(2X) at u and opening the cycle at u gives 2X . L(2X).

def B_forward_oct(o, u):
    cyc = []
    for t in o:
        cyc.append((t[0], 1))
        cyc.extend((x, 0) for x in t[1:])
    k = next(i for i, (x, _) in enumerate(cyc) if x == u)
    opened = cyc[k:] + cyc[:k]
    return ("2XL2X", opened[0], tuple(opened[1:]))


def B_forward_cyc(c, u):
    # a plain cycle (X.L summand after C* = X.L): all colour 0
    k = c.index(u)
    opened = c[k:] + c[:k]
    return ("2XL2X", (opened[0], 0), tuple((x, 0) for x in opened[1:]))


def cycles(U):
    U = list(U)
    if not U:
        return set()
    first = U[0]
    return {(first,) + p for p in permutations(U[1:])}


def section_B(nmax=6):
    for n in range(1, nmax + 1):
        U = list(range(1, n + 1))
        octs = octopuses(U)
        src = [("oct", o, u) for o in octs for u in U] + [("cyc", c, u) for c in cycles(U) for u in U]
        img = {}
        for tag, x, u in src:
            y = B_forward_oct(x, u) if tag == "oct" else B_forward_cyc(x, u)
            img.setdefault(y, []).append((tag, x, u))
        ok(all(len(v) == 1 for v in img.values()), f"B injective n={n}")
        target = {("2XL2X", (h, ch), tuple(zip(rest, cols)))
                  for perm in permutations(U) for h, rest in [(perm[0], perm[1:])]
                  for ch in (0, 1) for cols in product((0, 1), repeat=n - 1)}
        ok(set(img) == target, f"B onto n={n}")
        ok(len(target) == factorial(n) * 2 ** n, f"B count n={n}")
        for s in gens(n):
            for tag, x, u in src:
                if tag == "oct":
                    y, y2 = B_forward_oct(x, u), B_forward_oct(oct_transport(x, s), s[u])
                else:
                    xs = canon_cycle(relabel(x, s))
                    y, y2 = B_forward_cyc(x, u), B_forward_cyc(xs, s[u])
                _, (h, ch), w = y
                ok(y2 == ("2XL2X", (s[h], ch), tuple((s[a], c) for a, c in w)), f"B natural n={n}")


# ---------- C: vertebrates versus End+ -------------------------------------

def trees(U):
    """Labelled trees on U via Pruefer sequences, as frozensets of edges."""
    U = sorted(U)
    n = len(U)
    if n == 1:
        return [frozenset()]
    out = []
    for seq in product(U, repeat=n - 2):
        deg = {v: 1 for v in U}
        for v in seq:
            deg[v] += 1
        edges = []
        seq = list(seq)
        for v in seq:
            leaf = min(x for x in U if deg[x] == 1)
            edges.append(frozenset((leaf, v)))
            deg[leaf] -= 1
            deg[v] -= 1
        a, b = [x for x in U if deg[x] == 1]
        edges.append(frozenset((a, b)))
        out.append(frozenset(edges))
    return out


def section_C(nmax=4):
    for n in range(1, nmax + 1):
        U = list(range(1, n + 1))
        T = trees(U)
        ok(len(T) == n ** (n - 2) if n >= 2 else len(T) == 1, f"C Cayley n={n}")
        V = [(t, a, b) for t in T for a in U for b in U]
        ok(len(V) == n ** n, f"C |V[{n}]|")
        End = list(product(U, repeat=n))  # f as tuple f[i-1]
        for p in permutations(U):
            s = dict(zip(U, p))
            fixV = sum(1 for t, a, b in V
                       if frozenset(frozenset(s[x] for x in e) for e in t) == t and s[a] == a and s[b] == b)
            fixT = sum(1 for t in T if frozenset(frozenset(s[x] for x in e) for e in t) == t)
            c1 = sum(1 for x in U if s[x] == x)
            ok(fixV == c1 * c1 * fixT, f"C Prop 2.33 c twice for a, n={n}")
            fixE = sum(1 for f in End if all(f[s[i] - 1] == s[f[i - 1]] for i in U))
            if n == 2 and p == (2, 1):
                ok(fixV == 0 and fixE == 2, "C V vs End+ at (12)")


# ---------- D: octopus tentacles -------------------------------------------

def section_D(nmax=7):
    for n in range(1, nmax + 1):
        octs = octopuses(range(1, n + 1))
        N = len(octs)
        m1 = Fraction(sum(len(o) for o in octs), N)
        m2 = Fraction(sum(len(o) ** 2 for o in octs), N)
        mean = Fraction(n * 2 ** (n - 1), 2 ** n - 1)
        Ex2 = Fraction(n * (n + 1) * 2 ** n, 4 * (2 ** n - 1))
        ok(m1 == mean, f"D mean n={n}")
        ok(m2 == Ex2, f"D second moment n={n}")
        ok(m2 - m1 ** 2 == Ex2 - mean ** 2, f"D variance n={n}")
        # factorial moment r = 3: E((theta)_3) = |X^3 C'''(L+)[n]| / |Oct[n]|, C''' = L^3 ... count
        f3 = Fraction(sum(len(o) * (len(o) - 1) * (len(o) - 2) for o in octs), N)
        # H^3 . C'''(H) with C''' = 2 L^3 (L'' = 2 L^3): series 2 * (x/(1-x))^3 / (1 - x/(1-x))^3 = 2 x^3/(1-2x)^3
        coef = 2 * (comb(n - 3 + 2, 2) * 2 ** (n - 3) if n >= 3 else 0)
        ok(f3 == Fraction(factorial(n) * coef, N), f"D third factorial moment n={n}")


# ---------- E, F ------------------------------------------------------------

def section_E(nmax=60):
    for n in range(1, nmax + 1):
        rhs = sum(comb(n, k) * (k ** k if k else 1) * (n - k) ** (n - k - 1) for k in range(n))
        ok(rhs == n ** n, f"E n={n}")


def stirling2(n, k):
    if k > n or k < 0:
        return 0
    S = [[0] * (n + 2) for _ in range(n + 2)]
    S[0][0] = 1
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            S[i][j] = j * S[i - 1][j] + S[i - 1][j - 1]
    return S[n][k]


def stirling1(n, k):
    if k > n or k < 0:
        return 0
    s = [[0] * (n + 2) for _ in range(n + 2)]
    s[0][0] = 1
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            s[i][j] = s[i - 1][j - 1] - (i - 1) * s[i - 1][j]
    return s[n][k]


def falling(m, k):
    r = 1
    for i in range(k):
        r *= m - i
    return r


def section_F(nmax=12):
    for n in range(0, nmax + 1):
        for m in range(0, nmax + 1):
            ok(m ** n == sum(stirling2(n, k) * falling(m, k) for k in range(n + 1)), f"F a n={n} m={m}")
            ok(falling(m, n) == sum(stirling1(n, k) * m ** k for k in range(n + 1)), f"F b n={n} m={m}")
        for j in range(0, nmax + 1):
            ok(sum(stirling1(n, k) * stirling2(k, j) for k in range(n + 1)) == (1 if n == j else 0), f"F orth {n},{j}")


if __name__ == "__main__":
    for name, f in [("A", section_A), ("B", section_B), ("C", section_C), ("D", section_D), ("E", section_E), ("F", section_F)]:
        before = CHECKS
        f()
        print(name, CHECKS - before, "checks")
    print(f"total {CHECKS} checks, {FAIL} failures")
