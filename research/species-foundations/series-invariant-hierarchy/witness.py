"""Checks for the investigation species-foundations--series-invariant-hierarchy (see log.md).
Run: python3 -I witness.py   (about a minute).  Prints one line per check group and a total."""
import sys, time
from fractions import Fraction
from math import factorial, comb
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import series as sr
from series import *

checks = failures = 0


def check(cond, msg):
    global checks, failures
    checks += 1
    if not cond:
        failures += 1
        print("FAIL:", msg)


t0 = time.time()
N = 6

# ---- §1: Thm 1.13 and the regrouped definition, for the catalogue --------------------------
cat = [("0", zero(), 6), ("1", one(), 6), ("X", X(), 6), ("E", E(), 6), ("eps", eps(), 6),
       ("L", L(), 6), ("S", S(), 6), ("C", C(), 6), ("P", powerset(), 6), ("Par", Par(), 6),
       ("Inv", Inv(), 6), ("End", End(), 5), ("G", graphs(), 5), ("D", digraphs(), 4), ("a", trees(), 6)]
Zc, lab, typ = {}, {}, {}
for name, F, top in cat:
    for n in range(top + 1):
        z = cycle_index_coeffs(F, n)
        zfull = cycle_index_coeffs_full(F, n) if n <= 5 else z
        Zc[name, n] = z
        lab[name, n] = labelled(F, n)
        typ[name, n] = typecount(F, n)
        if n <= 5:   # Exercise 1.15 consequence: one representative per type gives the full sum
            check({k: v for k, v in zfull.items() if v} == {k: v for k, v in z.items() if v}, f"Z regroup {name} {n}")
        # Theorem 1.13 a) and b)
        id_type = (n,) if n else ()
        check(z[id_type] * factorial(n) == lab[name, n], f"Thm1.13a {name} {n}")
        check(sum(z.values()) == typ[name, n], f"Thm1.13b (Burnside vs orbit enumeration) {name} {n}")
        check(all(v.denominator >= 1 and v >= 0 for v in z.values()), f"Z nonneg {name} {n}")
print(f"§1 Theorem 1.13 on {len(cat)} species: done ({checks} checks, {failures} failures)")

# ---- §2: closed forms (1.10), (1.11), (1.13) by independent series arithmetic ---------------
one_s = Series.const(N, 1)
xs = [None] + [Series.var(N, i) for i in range(1, N + 1)]
sum_xk_over_k = Series(N)
for k in range(1, N + 1):
    sum_xk_over_k = sum_xk_over_k + xs[k].scale(Fraction(1, k))
expZ = sum_xk_over_k.exp()
ZS_closed = one_s
for k in range(1, N + 1):
    ZS_closed = ZS_closed * xs[k].geometric()
closed_Z = {"0": Series(N), "1": one_s, "X": xs[1], "L": xs[1].geometric(), "S": ZS_closed,
            "E": expZ, "eps": xs[1] * expZ}
for name, ser in closed_Z.items():
    for n in range(N + 1):
        got = Zc[name, n]
        want = ser.degree_part(n)
        check({k: v for k, v in got.items() if v} == want, f"(1.13) closed form {name} degree {n}")
# labelled and type series
p = [partitions_count(n) for n in range(N + 1)]
bell = [1, 1, 2, 5, 15, 52, 203]
exp_lab = {"L": lambda n: factorial(n), "S": lambda n: factorial(n), "C": lambda n: factorial(n - 1) if n else 0,
           "E": lambda n: 1, "eps": lambda n: n, "P": lambda n: 2 ** n, "X": lambda n: int(n == 1),
           "1": lambda n: int(n == 0), "0": lambda n: 0, "G": lambda n: 2 ** comb(n, 2),
           "D": lambda n: 2 ** (n * n), "End": lambda n: n ** n, "Par": lambda n: bell[n],
           "Inv": None, "a": lambda n: n ** (n - 2) if n >= 2 else int(n == 1)}
exp_typ = {"L": lambda n: 1, "S": lambda n: p[n], "C": lambda n: int(n >= 1), "E": lambda n: 1,
           "eps": lambda n: int(n >= 1), "P": lambda n: n + 1, "X": lambda n: int(n == 1),
           "1": lambda n: int(n == 0), "0": lambda n: 0, "Par": lambda n: p[n]}
for name, _, top in cat:
    for n in range(top + 1):
        if exp_lab.get(name):
            check(lab[name, n] == exp_lab[name](n), f"(1.10) {name} {n}: {lab[name, n]}")
        if name in exp_typ:
            check(typ[name, n] == exp_typ[name](n), f"(1.11) {name} {n}: {typ[name, n]}")
# Exercise 1.12: Par and S have the same type series; and Exercise 1.10 b)
check(all(typ["Par", n] == typ["S", n] for n in range(7)), "Ex 1.12")
check(all(lab["Par", n] != lab["S", n] for n in range(3, 7)), "Par, S differ labelled from degree 3 (n=2: both 2)")
check(lab["Par", 2] == lab["S", 2], "Par/S agree labelled at n=2")
check(all(typ["L", n] < typ["S", n] for n in range(2, 7)) and all(typ["L", n] == 1 for n in range(7)), "Ex 1.10 b)")
check(all(lab["L", n] == lab["S", n] == factorial(n) for n in range(7)), "Ex 1.10 a)")
print(f"§2 closed forms and exercises 1.10-1.13, 1.17-1.18: ({checks} checks, {failures} failures)")

# ---- §3: Exercises 1.14, 1.15, 1.16, 1.19 ---------------------------------------------------
for n in range(0, 8):   # Exercise 1.16
    cnt = {}
    for s in all_perms(n):
        cnt[cycle_type(s)] = cnt.get(cycle_type(s), 0) + 1
    check(all(c == factorial(n) // aut(t) for t, c in cnt.items()) and set(cnt) == set(types_of_degree(n)), f"Ex 1.16 n={n}")
for n in range(0, 6):   # Exercise 1.14 a) and b)
    Ls = L().structs(n)
    ok = True
    for s in Ls:
        for t in Ls:
            ok &= sum(1 for g in all_perms(n) if L().act(g, s) == t) == 1
    check(ok, f"Ex 1.14a n={n}")
    Sp = S().structs(n)
    ok = all((cycle_type(a) == cycle_type(b)) == any(S().act(g, a) == b for g in all_perms(n)) for a in Sp for b in Sp)
    check(ok, f"Ex 1.14b n={n}")
for name, F, top in cat:   # Exercise 1.15: type of F[sigma] depends only on the type of sigma
    for n in range(0, min(top, 4) + 1):
        index = {s: i for i, s in enumerate(F.structs(n))}
        seen = {}
        ok = True
        for sg in all_perms(n):
            ft = cycle_type(tuple(index[F.act(sg, s)] for s in F.structs(n))) if index else ()
            ok &= seen.setdefault(cycle_type(sg), ft) == ft
        check(ok, f"Ex 1.15 {name} n={n}")
# Exercise 1.19 b): two distinct but isomorphic species, with an explicit natural bijection
Eprime = Species("E'", lambda n: [tuple(range(n))], lambda p, s: tuple(sorted(p[i] for i in s)))
for n in range(0, 5):
    a, b = E().structs(n)[0], Eprime.structs(n)[0]
    check(all(Eprime.act(g, b) == b and E().act(g, a) == a for g in all_perms(n)), f"Ex 1.19b iso E, E' n={n}")
check(E().structs(2) != Eprime.structs(2), "Ex 1.19b: E and E' have different structure sets (distinct, isomorphic)")
# Exercise 1.19 c), d): L and S are equipotent, not isomorphic; their type and cycle index series differ
check(all(lab["L", n] == lab["S", n] for n in range(7)), "L equipotent S")
check(Zc["L", 2] != Zc["S", 2] and typ["L", 2] != typ["S", 2], "L, S: Z and F~ differ at n=2")
check(count_equivariant_bijections_bruteforce(L(), S(), 2) == 0, "no natural bijection L[2] -> S[2]")
check(count_equivariant_bijections_bruteforce(L(), S(), 3) == 0, "no natural bijection L[3] -> S[3]")
check(count_equivariant_bijections_bruteforce(L(), L(), 3) == 6, "L[3] is a regular S_3-set: exactly 6 natural endomorphisms (right translations)")
print(f"§3 exercises 1.14-1.16, 1.19: ({checks} checks, {failures} failures)")

# ---- §4: is Z a complete invariant of isomorphism?  Burnside-ring kernel -------------------
rank_info = {}
for n in range(1, 6):
    cls = subgroup_classes(n)
    types = types_of_degree(n)
    rows = [[coset_fixed_points(H, representative(t)) for t in types] for H, _ in cls]
    r = rank_over_Q(rows)
    rank_info[n] = (len(cls), len(types), r, len(cls) - r)
    check(r == len(types), f"permutation characters of the S_n/H span the class functions, n={n}")
print("§4 degree n: (subgroup classes, cycle types, rank of cyclic marks, dimension of kernel of H -> Z):")
for n, v in rank_info.items():
    print("   ", n, v)
check([v[0] for v in rank_info.values()] == [1, 2, 4, 11, 19], "numbers of subgroup classes of S_1..S_5")
check([v[3] for v in rank_info.values()] == [0, 0, 1, 6, 12], "kernel dimensions n=1..5")

# minimal collisions at n=3 and n=4: S_n-sets (multisets of orbit classes) with equal permutation character
def collisions(n, bound):
    cls = subgroup_classes(n)
    types = types_of_degree(n)
    sizes = [factorial(n) // len(H) for H, _ in cls]
    chars = [tuple(coset_fixed_points(H, representative(t)) for t in types) for H, _ in cls]
    best, by_char = {}, {}

    def rec(i, total, counts, vec):
        if i == len(cls):
            if total > 0:
                by_char.setdefault(vec, []).append((total, tuple(counts)))
            return
        c = 0
        while total + c * sizes[i] <= bound:
            rec(i + 1, total + c * sizes[i], counts + [c], tuple(v + c * w for v, w in zip(vec, chars[i])))
            c += 1
    rec(0, 0, [], tuple(0 for _ in types))
    pairs = [(min(x[0] for x in v), v) for v in by_char.values() if len(v) > 1]
    return cls, sizes, sorted(pairs, key=lambda x: x[0])

for n, bound in ((1, 3), (2, 6), (3, 12)):
    cls, sizes, pairs = collisions(n, bound)
    if n < 3:
        check(not pairs, f"no two non-isomorphic S_{n}-sets of size <= {bound} share a permutation character")
    else:
        m = pairs[0][0]
        check(m == 8, f"smallest total size with a collision in degree 3 is 8, got {m}")
        first = [x for x in pairs[0][1] if x[0] == m]
        check(len(pairs[0][1]) == 2 and len(first) == 2, "exactly one colliding pair at size 8")
        print("   degree 3 orbit sizes:", sizes, " first collision (size, counts per subgroup class):", pairs[0][1])
cls4, sizes4, pairs4 = collisions(4, 12)
print("   degree 4: orbit sizes", sizes4, "; collisions with total size <= 12:", [(a, b) for a, b in pairs4][:3])
check(pairs4 and pairs4[0][0] == 7, "degree 4 minimal colliding total size within bound 12 is 7")
print(f"§4 Burnside kernel: ({checks} checks, {failures} failures)")

# ---- §5: explicit species realising the collision and the other separations -----------------
E3, Eps2 = restrict(E(), [3]), None
L3 = restrict(L(), [3], "L3")
E3 = restrict(E(), [3], "E3")
XE2 = Species("X.E2", lambda n: [(i, frozenset(set(range(n)) - {i})) for i in range(n)] if n == 3 else [],
              lambda p, s: (p[s[0]], frozenset(p[j] for j in s[1])))
C3 = restrict(C(), [3], "C3")
P = plus(L3, E3, E3, name="L3+2E3")
Q = plus(XE2, XE2, C3, name="2XE2+C3")
check(labelled(P, 3) == labelled(Q, 3) == 8, "P and Q have 8 structures on [3]")
check(all(labelled(P, n) == labelled(Q, n) == 0 for n in (0, 1, 2, 4)), "P, Q concentrated in degree 3")
check(typecount(P, 3) == typecount(Q, 3) == 3, "equal type series (3 orbits each)")
check(cycle_index_coeffs(P, 3) == cycle_index_coeffs(Q, 3), "Z_P = Z_Q")
check(count_equivariant_bijections_bruteforce(P, Q, 3) == 0, "no natural bijection P[3] -> Q[3] (all 8! tried)")
invP, invQ = stabiliser_invariant(P, 3), stabiliser_invariant(Q, 3)
check(invP != invQ, "stabiliser invariants differ")
print("   P orbit sizes/stabiliser classes:", invP, "  Q:", invQ)
nP = count_equivariant_bijections_bruteforce(P, P, 3)
check(nP == 6 * 2 * 1, "|Aut P| = 6 (regular orbit) * 2! (the two fixed points) = 12")
print("   |Aut P| =", nP)
# the second pair: equal F and F~, different Z, same concentration
P2 = plus(XE2, C3, E3, name="XE2+C3+E3")
Q2 = scale(3, C3)
check(labelled(P2, 3) == labelled(Q2, 3) == 6 and typecount(P2, 3) == typecount(Q2, 3) == 3, "P2, Q2 equal F and F~")
check(cycle_index_coeffs(P2, 3) != cycle_index_coeffs(Q2, 3), "Z_P2 != Z_Q2")
print("   Z coefficients degree 3  P:", {k: str(v) for k, v in cycle_index_coeffs(P, 3).items()})
print("   Z coefficients degree 3 P2:", {k: str(v) for k, v in cycle_index_coeffs(P2, 3).items()})
print("   Z coefficients degree 3 Q2:", {k: str(v) for k, v in cycle_index_coeffs(Q2, 3).items()})
# the explicit relation in the Burnside ring: L3 + 2 E3 = 2 X.E2 + C3 in characters, not in species
for sg in (tuple(range(3)), (1, 0, 2), (1, 2, 0)):
    check(fix_count(P, 3, sg) == fix_count(Q, 3, sg), f"permutation characters agree at {cycle_type(sg)}")


# ---- §5b: the degree-4 pair found by the collision search, realised as species ---------------
E4 = restrict(E(), [4], "E4")
E2E2 = Species("E2.E2", lambda n: [frozenset(c) for c in combinations(range(n), 2)] if n == 4 else [],
               lambda p, s: frozenset(p[i] for i in s))              # a 2-set A; its complement is the second factor
XE3 = Species("X.E3", lambda n: [(i, frozenset(set(range(n)) - {i})) for i in range(n)] if n == 4 else [],
              lambda p, s: (p[s[0]], frozenset(p[j] for j in s[1])))
E2oE2 = Species("E2(E2)", lambda n: [frozenset([frozenset(c), frozenset(set(range(n)) - set(c))]) for c in combinations(range(n), 2) if 0 in c] if n == 4 else [],
                lambda p, s: frozenset(frozenset(p[i] for i in b) for b in s))
P4 = plus(E2E2, E4, name="E2.E2+E4")
Q4 = plus(XE3, E2oE2, name="X.E3+E2(E2)")
check(labelled(P4, 4) == labelled(Q4, 4) == 7, "degree-4 pair: 7 structures each")
check(cycle_index_coeffs(P4, 4) == cycle_index_coeffs(Q4, 4), "degree-4 pair: Z equal")
check(typecount(P4, 4) == 2 == typecount(Q4, 4), "degree-4 pair: two orbits each")
check(sorted(len(o) for o in orbit_partition(P4, 4)) == [1, 6] and sorted(len(o) for o in orbit_partition(Q4, 4)) == [3, 4],
      "degree-4 pair: orbit sizes {6,1} against {4,3}")
check(stabiliser_invariant(P4, 4) != stabiliser_invariant(Q4, 4), "degree-4 pair: not isomorphic")

# ---- §6: contact of order n (Definition 1.20, Exercise 1.22) --------------------------------
def species_contact_order(F, G, top):
    """Largest n <= top with F_{<=n} = G_{<=n} (isomorphic in each degree <= n), else -1."""
    n = -1
    for k in range(top + 1):
        same = len(F.structs(k)) == len(G.structs(k)) and (len(F.structs(k)) == 0 or
                 stabiliser_invariant(F, k) == stabiliser_invariant(G, k)) if k <= 5 else None
        if not same:
            break
        n = k
    return n

def series_contact_order(F, G, top):
    n = -1
    for k in range(top + 1):
        if cycle_index_coeffs(F, k) != cycle_index_coeffs(G, k):
            break
        n = k
    return n

def Ftilde_contact(F, G, top):
    n = -1
    for k in range(top + 1):
        if (labelled(F, k), typecount(F, k)) != (labelled(G, k), typecount(G, k)):
            break
        n = k
    return n

check(species_contact_order(P, Q, 4) == 2, "P =_2 Q but not =_3 Q")
check(series_contact_order(P, Q, 4) >= 4 and Ftilde_contact(P, Q, 4) >= 4, "Z, F, F~ of P and Q agree to the truncation")
# truncation: F_{<=n} has exactly the first n+1 degrees, and Z, F, F~ truncate
for name, F, top in cat[:12]:
    for n in range(0, min(top, 4)):
        Tn = truncate(F, n)
        check(all(cycle_index_coeffs(Tn, k) == (cycle_index_coeffs(F, k) if k <= n else {t: Fraction(0) for t in types_of_degree(k)})
                  for k in range(min(top, 5) + 1)), f"Z of truncation {name} <= {n}")
# Exercise 1.22 b) sample: F_n = E_{<=n} converges to E; series contact grows with n
for n in range(0, 5):
    check(species_contact_order(truncate(E(), n), E(), 5) == n, f"E<={n} has contact exactly {n} with E")
    check(series_contact_order(truncate(E(), n), E(), 5) == n, f"Z contact of E<={n} and E is {n}")
print(f"§5-§6: ({checks} checks, {failures} failures)")
print(f"TOTAL {checks} checks, {failures} failures, {time.time()-t0:.0f}s")
sys.exit(1 if failures else 0)
