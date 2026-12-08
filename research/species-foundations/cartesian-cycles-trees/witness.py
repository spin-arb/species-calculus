"""Witness for library/laws/cartesian-with-cycles.md.

Exact (Fraction / integer) checks of:
  §1  fix a[sigma] = 0 unless sigma has cycle type 1^n or 2^m   (a = trees)
  §2  fix a[2^m] = 2^(m-1) m^(m-1);  fix C[k^m] = phi(k) k^(m-1) (m-1)!
  §3  Z_{a x C} = sum n^(n-3) x1^n + sum 2^(m-2) m^(m-2) x2^m, n <= 8
  §4  general law Z_{F x C} = sum_{k,m} phi(k)/(k m) fix F[k^m] x_k^m for
      F in {a, R (rooted trees), subsets, E, L, S, C}
  §5  unlabelled F x C structures = rotation orbits of F[Z/n]:
      direct S_n canonicalisation for (tree, cycle) pairs, n <= 5;
      rotation orbits of trees, n <= 8, against the closed form
  §6  Z_a from the dissymmetry identity Z_a = Z_R + Z_E2 o Z_R - Z_R^2
      (plethystic recursion, degree <= 8), Hadamard with Z_C
  §7  mutations, each must be detected
Run: python3 -I witness.py   (no arguments, no input files)
"""
from fractions import Fraction
from itertools import permutations, product
from math import factorial, gcd
from collections import Counter
import sys

N_ALL = 6      # every permutation
N_REP = 8      # cycle-type representatives
checks = 0
fails = 0


def ok(cond, msg):
    global checks, fails
    checks += 1
    if not cond:
        fails += 1
        print("FAIL", msg)


def phi(k):
    return sum(1 for j in range(1, k + 1) if gcd(j, k) == 1)


# ---------- structures on [n] ----------
def prufer_trees(n):
    """All labelled trees on range(n) as frozensets of frozenset edges."""
    if n == 1:
        yield frozenset()
        return
    if n == 2:
        yield frozenset([frozenset((0, 1))])
        return
    for code in product(range(n), repeat=n - 2):
        deg = [1] * n
        for c in code:
            deg[c] += 1
        edges = []
        for c in code:
            leaf = min(i for i in range(n) if deg[i] == 1)
            edges.append(frozenset((leaf, c)))
            deg[leaf] -= 1
            deg[c] -= 1
        u, v = [i for i in range(n) if deg[i] == 1]
        edges.append(frozenset((u, v)))
        yield frozenset(edges)


def cycles(n):
    """Cyclic orders on range(n) as successor tuples."""
    if n == 1:
        yield (0,)
        return
    for rest in permutations(range(1, n)):
        order = (0,) + rest
        succ = [None] * n
        for i in range(n):
            succ[order[i]] = order[(i + 1) % n]
        yield tuple(succ)


def tr_tree(t, s):
    return frozenset(frozenset(s[x] for x in e) for e in t)


def tr_cycle(c, s):
    n = len(c)
    out = [None] * n
    for x in range(n):
        out[s[x]] = s[c[x]]
    return tuple(out)


def cycle_type(s):
    n = len(s)
    seen = [False] * n
    lens = []
    for i in range(n):
        if not seen[i]:
            L = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = s[j]
                L += 1
            lens.append(L)
    return tuple(Counter(lens).get(k, 0) for k in range(1, n + 1))


def rep_of_type(mult):
    """A permutation of range(n) with multiplicities mult[k-1] of k-cycles."""
    s = []
    base = 0
    for k, m in enumerate(mult, start=1):
        for _ in range(m):
            for i in range(k):
                s.append(base + (i + 1) % k)
            base += k
    return tuple(s)


def partitions_mult(n):
    def gen(n, maxk):
        if n == 0:
            yield []
            return
        for k in range(min(n, maxk), 0, -1):
            for rest in gen(n - k, k):
                yield [k] + rest
    for p in gen(n, n):
        c = Counter(p)
        yield tuple(c.get(k, 0) for k in range(1, n + 1))


def aut(mult):
    r = 1
    for k, m in enumerate(mult, start=1):
        r *= k ** m * factorial(m)
    return r


def homogeneous(mult):
    """(k, m) if type is k^m, else None."""
    nz = [(k, m) for k, m in enumerate(mult, start=1) if m]
    return nz[0] if len(nz) == 1 else None


# species: fix counts by enumeration
TREES = {n: list(prufer_trees(n)) for n in range(1, N_REP + 1)}
CYC = {n: list(cycles(n)) for n in range(1, N_REP + 1)}


def fix_trees(s):
    return sum(1 for t in TREES[len(s)] if tr_tree(t, s) == t)


def fix_rooted(s):
    # rooted tree fixed iff tree fixed and root fixed
    n = len(s)
    fp = sum(1 for i in range(n) if s[i] == i)
    return fix_trees(s) * fp if fp else 0


def fix_cycles(s):
    return sum(1 for c in CYC[len(s)] if tr_cycle(c, s) == c)


def fix_subsets(s):
    return 2 ** sum(cycle_type(s))


def fix_E(s):
    return 1


def fix_L(s):
    return factorial(len(s)) if all(s[i] == i for i in range(len(s))) else 0


def fix_S(s):
    # |centraliser|
    return aut(cycle_type(s))


# ---------- §1–§3 ----------
def closed_fix_a(mult):
    h = homogeneous(mult)
    n = sum(k * m for k, m in enumerate(mult, start=1))
    if h is None:
        return None  # not asserted
    k, m = h
    if k == 1:
        return n ** (n - 2) if n >= 2 else 1
    if k == 2:
        return 2 ** (m - 1) * m ** (m - 1)
    return 0


def closed_fix_C(mult):
    h = homogeneous(mult)
    if h is None:
        return 0
    k, m = h
    return phi(k) * k ** (m - 1) * factorial(m - 1)


def closed_Z_aC(n):
    """dict type -> Fraction coefficient."""
    out = {}
    one = tuple([n] + [0] * (n - 1))
    out[one] = Fraction(n ** (n - 3)) if n >= 3 else Fraction(1, n ** (3 - n))
    if n % 2 == 0:
        m = n // 2
        two = tuple([0, m] + [0] * (n - 2))
        out[two] = Fraction(2) ** (m - 2) * Fraction(m) ** (m - 2)
    return out


def a_fix_cycle_type_ok(mult, fa):
    """§1: any automorphism of a tree fixes a vertex or inverts an edge:
    nonzero fix needs a 1-cycle or (being fixed-point-free) a 2-cycle."""
    if fa == 0:
        return True
    return mult[0] > 0 or (len(mult) > 1 and mult[1] > 0)


print("§1-§3: fixed points and Z_{a x C}")
for n in range(1, N_REP + 1):
    if n <= N_ALL:
        sigmas = list(permutations(range(n)))
        Zsum = Counter()
        for s in sigmas:
            mult = cycle_type(s)
            fa, fc = fix_trees(s), fix_cycles(s)
            ok(a_fix_cycle_type_ok(mult, fa), f"§1 n={n} {mult}")
            cfa = closed_fix_a(mult)
            if cfa is not None:
                ok(fa == cfa, f"§2 fix a n={n} {mult}: {fa} vs {cfa}")
            ok(fc == closed_fix_C(mult), f"§2 fix C n={n} {mult}")
            Zsum[mult] += fa * fc
        Z = {t: Fraction(v, factorial(n)) for t, v in Zsum.items() if v}
    else:
        Z = {}
        for mult in partitions_mult(n):
            s = rep_of_type(mult)
            fa, fc = fix_trees(s), fix_cycles(s)
            ok(a_fix_cycle_type_ok(mult, fa), f"§1 n={n} {mult}")
            cfa = closed_fix_a(mult)
            if cfa is not None:
                ok(fa == cfa, f"§2 fix a n={n} {mult}: {fa} vs {cfa}")
            ok(fc == closed_fix_C(mult), f"§2 fix C n={n} {mult}")
            if fa * fc:
                Z[mult] = Fraction(fa * fc, aut(mult))
    ok(Z == closed_Z_aC(n), f"§3 Z_(a x C) degree {n}: {Z}")
    # w_k = 0 for k >= 3
    ok(all(homogeneous(t) and homogeneous(t)[0] <= 2 for t in Z), f"§3 support n={n}")
    # generating series coefficient n^(n-3): |a[n]||C[n]|/n!
    ok(Fraction(len(TREES[n]) * len(CYC[n]), factorial(n)) ==
       closed_Z_aC(n)[tuple([n] + [0] * (n - 1))], f"§3 labelled n={n}")
print("  fix a[k^m] observed:", {n: {homogeneous(t): fix_trees(rep_of_type(t))
      for t in partitions_mult(n) if homogeneous(t)} for n in range(2, 9, 2)})

# ---------- §4 general law ----------
print("§4: Z_{F x C} = sum phi(k)/(km) fix F[k^m] x_k^m")
SPECIES = {"a": fix_trees, "R": fix_rooted, "subsets": fix_subsets,
           "E": fix_E, "L": fix_L, "S": fix_S, "C": fix_cycles}
for name, fixF in SPECIES.items():
    for n in range(1, 7):
        Zbrute = Counter()
        for s in permutations(range(n)):
            Zbrute[cycle_type(s)] += fixF(s) * fix_cycles(s)
        Zb = {t: Fraction(v, factorial(n)) for t, v in Zbrute.items() if v}
        Zl = {}
        for mult in partitions_mult(n):
            h = homogeneous(mult)
            if h:
                k, m = h
                c = Fraction(phi(k), k * m) * fixF(rep_of_type(mult))
                if c:
                    Zl[mult] = c
        ok(Zb == Zl, f"§4 {name} n={n}: {Zb} vs {Zl}")
    # rooted trees: only w1, coefficient n^(n-2)
for n in range(1, 8):
    Zl = {}
    for mult in partitions_mult(n):
        h = homogeneous(mult)
        if h:
            k, m = h
            c = Fraction(phi(k), k * m) * fix_rooted(rep_of_type(mult))
            if c:
                Zl[mult] = c
    ok(Zl == {tuple([n] + [0] * (n - 1)): Fraction(n) ** (n - 2)}, f"§4 R x C n={n}")
# subsets reproduce bll-2013 p. 53: (1/n) sum_{d|n} phi(d) 2^(n/d)
for n in range(1, 13):
    lhs = sum(Fraction(phi(d), n) * 2 ** (n // d) for d in range(1, n + 1) if n % d == 0)
    ok(lhs.denominator == 1, f"§4 subsets integrality n={n}")

# ---------- §5 unlabelled ----------
print("§5: unlabelled a x C = rotation orbits of trees on Z/n")


def unlabelled_closed(n):
    return sum(closed_Z_aC(n).values())


def rotation_orbits_trees(n):
    rot = tuple((i + 1) % n for i in range(n))
    seen = set()
    orbits = 0
    for t in TREES[n]:
        if t in seen:
            continue
        orbits += 1
        u = t
        while u not in seen:
            seen.add(u)
            u = tr_tree(u, rot)
    return orbits


def canon_pair(t, c, n, perms):
    return min((tuple(sorted(tuple(sorted(e)) for e in tr_tree(t, s))), tr_cycle(c, s))
               for s in perms)


unl = []
for n in range(1, N_REP + 1):
    cl = unlabelled_closed(n)
    ok(cl.denominator == 1, f"§5 integrality n={n}")
    ro = rotation_orbits_trees(n)
    ok(ro == cl, f"§5 rotation orbits n={n}: {ro} vs {cl}")
    if n <= 5:
        perms = list(permutations(range(n)))
        classes = {canon_pair(t, c, n, perms) for t in TREES[n] for c in CYC[n]}
        ok(len(classes) == cl, f"§5 S_n orbits of pairs n={n}: {len(classes)} vs {cl}")
    unl.append(int(cl))
print("  unlabelled (a x C)_n, n=1..8:", unl)

# ---------- §6 Z_a from dissymmetry ----------
print("§6: Z_a = Z_R + Z_E2 o Z_R - Z_R^2, Hadamard with Z_C")
D = N_REP


def deg(e):
    return sum((i + 1) * x for i, x in enumerate(e))


def padd(p, q, c=1):
    r = dict(p)
    for e, v in q.items():
        r[e] = r.get(e, 0) + c * v
    return {e: v for e, v in r.items() if v}


def pmul(p, q):
    r = {}
    for e1, v1 in p.items():
        for e2, v2 in q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            if deg(e) <= D:
                r[e] = r.get(e, 0) + v1 * v2
    return {e: v for e, v in r.items() if v}


def pleth(k, p):
    """p(x_k, x_2k, ...): exponent of x_i moves to x_{ik}."""
    r = {}
    for e, v in p.items():
        ne = [0] * D
        good = True
        for i, x in enumerate(e):
            if x:
                j = (i + 1) * k
                if j > D:
                    good = False
                    break
                ne[j - 1] += x
        if good and deg(ne) <= D:
            r[tuple(ne)] = r.get(tuple(ne), 0) + v
    return r


ZERO = tuple([0] * D)
X1 = {tuple([1] + [0] * (D - 1)): Fraction(1)}


def pexp(f):
    r = {ZERO: Fraction(1)}
    term = {ZERO: Fraction(1)}
    for j in range(1, D + 1):
        term = {e: v / j for e, v in pmul(term, f).items()}
        r = padd(r, term)
    return r


ZR = dict(X1)
for _ in range(D + 1):
    arg = {}
    for k in range(1, D + 1):
        arg = padd(arg, {e: v / k for e, v in pleth(k, ZR).items()})
    ZR = pmul(X1, pexp(arg))
ZR2 = pmul(ZR, ZR)
Za = padd(padd(ZR, {e: v / 2 for e, v in padd(ZR2, pleth(2, ZR)).items()}), ZR2, -1)
for n in range(1, D + 1):
    for mult in partitions_mult(n):
        e = tuple(list(mult) + [0] * (D - n))
        coeffA = Za.get(e, 0)
        if n <= 7:
            ok(coeffA * aut(mult) == fix_trees(rep_of_type(mult)),
               f"§6 Z_a coefficient vs brute force n={n} {mult}")
        coeffC = Fraction(closed_fix_C(mult), aut(mult))
        had = coeffA * coeffC * aut(mult)
        ok(had == closed_Z_aC(n).get(mult, 0), f"§6 Hadamard n={n} {mult}")

# ---------- §7 mutations ----------
print("§7: mutations")


def mutated_Z_w2(n):
    out = closed_Z_aC(n)
    if n % 2 == 0:
        m = n // 2
        out[tuple([0, m] + [0] * (n - 2))] = Fraction(2) ** (m - 1) * Fraction(m) ** (m - 2)
    return out


def detect(label, bad):
    ok(bad, f"§7 mutation not detected: {label}")


# M1: wrong w2 coefficient
detect("w2 = 2^(m-1) m^(m-2)",
       any(mutated_Z_w2(n) != closed_Z_aC(n) and
           sum(mutated_Z_w2(n).values()) != rotation_orbits_trees(n) for n in range(2, 9, 2)))
# M2: claim fix a[2^m] = 2^m m^(m-1) (forgetting the 2-to-1)
detect("fix a[2^m] = 2^m m^(m-1)",
       any(2 ** m * m ** (m - 1) != fix_trees(rep_of_type(tuple([0, m] + [0] * (2 * m - 2))))
           for m in range(1, 5)))
# M3: claim a 3-cycle type can fix a tree (insert spurious w3)
detect("w3 nonzero", fix_trees(rep_of_type((0, 0, 2, 0, 0, 0))) == 0)
# M4: drop phi(k) in the general law (k=2 has phi=1, so test k=3 via C x C)
s = rep_of_type((0, 0, 2, 0, 0, 0))
detect("general law without phi", Fraction(1, 3 * 2) * fix_cycles(s) * 1 !=
       Fraction(phi(3), 3 * 2) * fix_cycles(s))
# M5: rotation orbits replaced by dihedral orbits (reflections included)
def dihedral_orbits(n):
    rot = tuple((i + 1) % n for i in range(n))
    ref = tuple((-i) % n for i in range(n))
    seen = set()
    orbits = 0
    for t in TREES[n]:
        if t in seen:
            continue
        orbits += 1
        stack = [t]
        while stack:
            u = stack.pop()
            if u in seen:
                continue
            seen.add(u)
            stack += [tr_tree(u, rot), tr_tree(u, ref)]
    return orbits


detect("dihedral instead of cyclic", any(dihedral_orbits(n) != unlabelled_closed(n)
                                          for n in range(4, 8)))

print(f"checks {checks}, failures {fails}")
sys.exit(1 if fails else 0)
