#!/usr/bin/env python3
"""Second reading of library/laws/series-invariant-hierarchy.md: an independent witness.

Written without reading the first investigation's series.py or witness.py.
Run: python3 witness.py            (all checks, then every mutation must be detected)
     python3 witness.py --no-mut   (checks only)

Sections
  A  catalogue species as explicit S_n-sets: (1.10), (1.11), (1.13), Theorem 1.13, Ex. 1.12, 1.14-1.16
  B  the separating pairs of the record (sections 3-5) and the exhaustive natural-bijection test
  C  minimality: all S_3-sets of size <= 12 and all S_4-sets of size <= 8, collisions of the cycle index
  D  subgroup classes of S_n, n <= 7, by closure; cyclic-marks rank; dim K_n = c(n) - p(n)
  E  Young-subgroup triangularity: fix of type mu on S_n/S_lambda vanishes unless mu refines lambda
  F  contact of order n (Def. 1.20, Ex. 1.22) on truncations
  G  Ex. 1.19 b: a pair of distinct, isomorphic species (corrected example)
"""
import itertools
import math
import sys
from collections import Counter
from fractions import Fraction

MUT = None  # name of the active mutation, or None
CHECKS = [0]
FAILS = []


def check(cond, label):
    CHECKS[0] += 1
    if not cond:
        FAILS.append(label)


# ---------------------------------------------------------------- permutations
def compose(p, q):  # (p o q)(i) = p[q[i]]
    return tuple(p[i] for i in q)


def inverse(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)


def cycle_type(p):
    n = len(p)
    seen = [False] * n
    m = Counter()
    for i in range(n):
        if not seen[i]:
            k, j = 0, i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                k += 1
            m[k] += 1
    return tuple(sorted(m.items()))


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def type_of_partition(lam):
    return tuple(sorted(Counter(lam).items()))


def perm_of_partition(lam):
    """A permutation of range(n) with cycles of the given lengths, consecutive."""
    p, start = [], 0
    for k in lam:
        p.extend(start + (i + 1) % k for i in range(k))
        start += k
    return tuple(p)


def aut(mtype):
    r = 1
    for k, mk in mtype:
        r *= k ** mk * math.factorial(mk)
    return r


# ---------------------------------------------------------------- species as explicit S_n-sets
# Each species: n -> (list of structures on range(n), transport(sigma, s)).
def sp_zero(n):
    return [], None


def sp_one(n):
    return ([()] if n == 0 else []), (lambda s, x: x)


def sp_X(n):
    return ([frozenset(range(n))] if n == 1 else []), (lambda s, x: frozenset(s[i] for i in x))


def sp_E(n):
    return [frozenset(range(n))], (lambda s, x: frozenset(s[i] for i in x))


def sp_elt(n):
    return list(range(n)), (lambda s, x: s[x])


def sp_L(n):  # a linear order as a tuple listing the points
    return list(itertools.permutations(range(n))), (lambda s, x: tuple(s[i] for i in x))


def sp_S(n):  # a permutation p of [n]; transport s.p = s p s^-1
    return list(itertools.permutations(range(n))), (lambda s, p: compose(compose(s, p), inverse(s)))


def sp_C(n):  # cyclic permutations
    S, tr = sp_S(n)
    return [p for p in S if n >= 1 and cycle_type(p) == ((n, 1),)], tr


def sp_subsets(n):
    return [frozenset(c) for k in range(n + 1) for c in itertools.combinations(range(n), k)], \
        (lambda s, x: frozenset(s[i] for i in x))


def set_partitions(elems):
    if not elems:
        yield []
        return
    first, rest = elems[0], elems[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]
        yield p + [frozenset([first])]


def sp_Par(n):
    return [frozenset(frozenset(b) for b in p) for p in set_partitions(list(range(n)))], \
        (lambda s, x: frozenset(frozenset(s[i] for i in b) for b in x))


def sp_End(n):  # endofunction f; transport s f s^-1
    return list(itertools.product(range(n), repeat=n)), \
        (lambda s, f: tuple(f_ for f_ in compose(compose(s, f), inverse(s))))


def sp_Inv(n):
    E, tr = sp_End(n)
    return [f for f in E if all(f[f[i]] == i for i in range(n))], tr


def sp_G(n):  # simple graphs: sets of 2-subsets
    edges = [frozenset(e) for e in itertools.combinations(range(n), 2)]
    graphs = [frozenset(c) for k in range(len(edges) + 1) for c in itertools.combinations(edges, k)]
    return graphs, (lambda s, g: frozenset(frozenset(s[i] for i in e) for e in g))


def sp_D(n):  # directed graphs, loops allowed: subsets of U x U
    arcs = [(i, j) for i in range(n) for j in range(n)]
    ds = [frozenset(c) for k in range(len(arcs) + 1) for c in itertools.combinations(arcs, k)]
    return ds, (lambda s, d: frozenset((s[i], s[j]) for (i, j) in d))


CATALOGUE = {
    "0": (sp_zero, 6), "1": (sp_one, 6), "X": (sp_X, 6), "E": (sp_E, 6), "eps": (sp_elt, 6),
    "L": (sp_L, 6), "S": (sp_S, 6), "C": (sp_C, 6), "P": (sp_subsets, 6), "Par": (sp_Par, 6),
    "Inv": (sp_Inv, 5), "End": (sp_End, 5), "G": (sp_G, 5), "D": (sp_D, 3),
}


def fix_count(structs, tr, sigma):
    return sum(1 for x in structs if tr(sigma, x) == x)


def orbit_count(structs, tr, n):
    """Orbits by explicit closure under two generators of S_n (not by Burnside)."""
    if not structs:
        return 0
    gens = []
    if n >= 2:
        gens.append(tuple([1, 0] + list(range(2, n))))
        gens.append(tuple(list(range(1, n)) + [0]))
    index = {x: i for i, x in enumerate(structs)}
    seen = [False] * len(structs)
    orbits = 0
    for i, x in enumerate(structs):
        if seen[i]:
            continue
        orbits += 1
        stack = [x]
        seen[i] = True
        while stack:
            y = stack.pop()
            for g in gens:
                z = tr(g, y)
                j = index[z]
                if not seen[j]:
                    seen[j] = True
                    stack.append(z)
    return orbits


# ---------------------------------------------------------------- truncated multivariate series
# Monomials in x_1..x_N as cycle types (tuple of (k, m_k)); series as dict type -> Fraction.
def mono_mul(a, b):
    c = Counter(dict(a))
    c.update(dict(b))
    return tuple(sorted(c.items()))


def mono_deg(a):
    return sum(k * m for k, m in a)


def s_mul(A, B, N):
    C = Counter()
    for a, ca in A.items():
        for b, cb in B.items():
            if mono_deg(a) + mono_deg(b) <= N:
                C[mono_mul(a, b)] += ca * cb
    return dict(C)


def s_geom_xk(k, N, coef=Fraction(1)):
    """1/(1 - coef*x_k) truncated."""
    return {(((k, j),) if j else ()): coef ** j for j in range(N // k + 1)}


def s_exp_xk_over_k(k, N):
    return {(((k, j),) if j else ()): Fraction(1, k ** j * math.factorial(j)) for j in range(N // k + 1)}


def closed_Z(name, N):
    one = {(): Fraction(1)}
    if name == "0":
        return {}
    if name == "1":
        return one
    if name == "X":
        return {((1, 1),): Fraction(1)}
    if name == "L":
        return s_geom_xk(1, N)
    if name == "S":
        Z = one
        for k in range(1, N + 1):
            if MUT == "Z_S-drop-x2" and k == 2:
                continue
            Z = s_mul(Z, s_geom_xk(k, N), N)
        return Z
    if name in ("E", "eps"):
        Z = one
        for k in range(1, N + 1):
            Z = s_mul(Z, s_exp_xk_over_k(k, N), N)
        if name == "eps":
            Z = s_mul({((1, 1),): Fraction(1)}, Z, N)
        return Z
    raise KeyError(name)


def ordinary_coeffs(name, N):
    """(1.10) as n! [x^n] F(x), (1.11) as [x^n] F~(x); None where the source gives no formula."""
    lab = {
        "L": lambda n: math.factorial(n), "S": lambda n: math.factorial(n),
        "C": lambda n: math.factorial(n - 1) if n >= 1 else 0, "E": lambda n: 1, "eps": lambda n: n,
        "P": lambda n: 2 ** n, "X": lambda n: int(n == 1), "1": lambda n: int(n == 0), "0": lambda n: 0,
        "G": lambda n: 2 ** (n * (n - 1) // 2), "D": lambda n: 2 ** (n * n), "End": lambda n: n ** n,
    }
    pn = [sum(1 for _ in partitions(n)) for n in range(N + 1)]
    typ = {
        "L": lambda n: 1, "S": lambda n: pn[n], "C": lambda n: int(n >= 1), "E": lambda n: 1,
        "eps": lambda n: int(n >= 1), "P": lambda n: n + 1, "X": lambda n: int(n == 1),
        "1": lambda n: int(n == 0), "0": lambda n: 0,
    }
    return lab.get(name), typ.get(name)


def section_A():
    allperms = {n: list(itertools.permutations(range(n))) for n in range(6)}
    for name, (sp, N) in CATALOGUE.items():
        lab, typ = ordinary_coeffs(name, N)
        Zc = closed_Z(name, N) if name in ("0", "1", "X", "L", "S", "E", "eps") else None
        for n in range(N + 1):
            structs, tr = sp(n)
            f_n = len(structs)
            # fix per cycle type, one representative each
            fixes = {}
            for lam in partitions(n):
                sigma = perm_of_partition(lam)
                fixes[type_of_partition(lam)] = fix_count(structs, tr, sigma) if structs else 0
            orbits = orbit_count(structs, tr, n) if structs else 0
            # Theorem 1.13 a: Z(x,0,0,...) picks the identity type
            idt = ((1, n),) if n else ()
            check(fixes[idt] == f_n, f"A {name} n={n} Thm1.13a")
            # Theorem 1.13 b: sum over types of fix/aut = orbits (Burnside), orbits found independently
            burn = sum(Fraction(v, aut(t)) for t, v in fixes.items())
            check(burn == orbits, f"A {name} n={n} Thm1.13b {burn} {orbits}")
            if lab:
                check(lab(n) == f_n, f"A {name} n={n} (1.10)")
            if typ:
                check(typ(n) == orbits, f"A {name} n={n} (1.11)")
            if Zc is not None:
                for t, v in fixes.items():
                    check(Zc.get(t, Fraction(0)) * aut(t) == v, f"A {name} n={n} (1.13) type {t}")
            # Remark 1.15 / Ex. 1.15: the defining sum over all of S_n equals the regrouped sum
            if n <= 4 and structs:
                full = Counter()
                for s in allperms[n]:
                    full[cycle_type(s)] += fix_count(structs, tr, s)
                for t, v in fixes.items():
                    cnt = math.factorial(n) // aut(t)
                    check(full[t] == cnt * v, f"A {name} n={n} Remark1.15 {t}")
                # Ex. 1.15: the whole cycle type of F[sigma] depends only on the type of sigma
                seen_types = {}
                index = {x: i for i, x in enumerate(structs)}
                for s in allperms[n]:
                    img = tuple(index[tr(s, x)] for x in structs)
                    seen_types.setdefault(cycle_type(s), set()).add(cycle_type(img))
                check(all(len(v) == 1 for v in seen_types.values()), f"A {name} n={n} Ex1.15")
    # Ex. 1.12: Par and S have the same type series (partition numbers), and differ in f_3 (5 vs 6)
    for n in range(7):
        P, tp = sp_Par(n)
        S, ts = sp_S(n)
        check(orbit_count(P, tp, n) == orbit_count(S, ts, n), f"A Ex1.12 n={n}")
    check(len(sp_Par(3)[0]) == 5 and len(sp_S(3)[0]) == 6 and len(sp_Par(2)[0]) == len(sp_S(2)[0]) == 2,
          "A Par/S f_2, f_3")
    # Ex. 1.16: number of permutations of each type is n!/aut
    for n in range(8):
        cnt = Counter(cycle_type(p) for p in itertools.permutations(range(n)))
        for lam in partitions(n):
            t = type_of_partition(lam)
            check(cnt[t] * aut(t) == math.factorial(n), f"A Ex1.16 n={n} {t}")
    # Ex. 1.14 a: L[n] is a regular S_n-set; b: S-structures are isomorphic iff same cycle type
    for n in range(6):
        L, tl = sp_L(n)
        for s, t in itertools.product(L[:3], L):
            check(sum(1 for g in allperms[n] if tl(g, s) == t) == 1, f"A Ex1.14a n={n}")
        S, ts = sp_S(n)
        if n <= 4:
            for a, b in itertools.product(S, S):
                iso = any(ts(g, a) == b for g in allperms[n])
                check(iso == (cycle_type(a) == cycle_type(b)), f"A Ex1.14b n={n}")
    # L and S: Z differs in degree 2 (x1^2 against x1^2 + x2)
    L2, tl = sp_L(2)
    S2, ts = sp_S(2)
    check(fix_count(L2, tl, (1, 0)) == 0 and fix_count(S2, ts, (1, 0)) == 2, "A L,S degree-2 Z")


# ---------------------------------------------------------------- transitive S_n-sets and subgroup classes
def closure(gens, n):
    e = tuple(range(n))
    G = {e}
    frontier = [e]
    while frontier:
        new = []
        for a in frontier:
            for g in gens:
                b = compose(a, g)
                if b not in G:
                    G.add(b)
                    new.append(b)
        frontier = new
    return frozenset(G)


def type_profile(H):
    return Counter(cycle_type(h) for h in H)


def fix_on_cosets(H, n):
    """Map cycle type -> number of cosets gH fixed by a permutation of that type.
    Counted directly: sigma fixes gH iff g^-1 sigma g in H, number of such g divided by |H|.
    Use |{g : g^-1 s g in H}| = |C(s)| * |H cap class(s)|."""
    prof = type_profile(H)
    out = {}
    for lam in partitions(n):
        t = type_of_partition(lam)
        num = aut(t) * prof.get(t, 0)
        den = len(H)
        if MUT == "coset-fix-wrong-denominator":
            den = len(H) + (1 if len(H) > 1 else 0)
        out[t] = Fraction(num, den)
    return out


def fix_on_cosets_direct(H, n):
    """Independent check of fix_on_cosets by enumerating cosets explicitly (small n)."""
    cosets = {}
    for g in itertools.permutations(range(n)):
        key = frozenset(compose(g, h) for h in H)
        cosets[key] = True
    cos = list(cosets)
    out = {}
    for lam in partitions(n):
        s = perm_of_partition(lam)
        out[type_of_partition(lam)] = sum(1 for c in cos if frozenset(compose(s, x) for x in c) == c)
    return out


def conjugate_set(H, t):
    ti = inverse(t)
    return frozenset(compose(compose(t, h), ti) for h in H)


def invariant(H, n):
    if MUT == "conjugacy-by-order-only":
        return (len(H),)
    orbs = Counter()
    seen = set()
    for i in range(n):
        if i not in seen:
            orb = {h[i] for h in H}
            seen |= orb
            orbs[len(orb)] += 1
    return (len(H), tuple(sorted(type_profile(H).items())), tuple(sorted(orbs.items())))


def gens_of(H, n):
    """A small generating set: greedily add elements until closure equals H."""
    gens = []
    cur = frozenset([tuple(range(n))])
    for h in sorted(H, key=lambda p: -len(closure([p], n))):
        if h not in cur:
            gens.append(h)
            cur = closure(gens, n)
            if cur == H:
                break
    return gens


def are_conjugate(H, K, n, allperms):
    if MUT == "conjugacy-by-order-only":
        return len(H) == len(K)
    if invariant(H, n) != invariant(K, n):
        return False
    g = gens_of(H, n)
    for t in allperms:
        ti = inverse(t)
        if all(compose(compose(t, x), ti) in K for x in g):
            return True
    return False


def subgroup_classes(n):
    """All conjugacy classes of subgroups of S_n.
    Every K != 1 has a maximal subgroup M, and K = <M, g> for some g in K \\ M of prime-power order
    (elements of prime-power order generate K).  Conjugating, M may be taken to be a class
    representative, so a breadth-first closure from the trivial group reaches every class."""
    allperms = list(itertools.permutations(range(n)))
    pp = [g for g in allperms if g != tuple(range(n))
          and len(set(p for p in (2, 3, 5, 7) if len(closure([g], n)) % p == 0)) == 1]
    # one generator per cyclic subgroup
    cyc, seen = [], set()
    for g in pp:
        C = closure([g], n)
        if C not in seen:
            seen.add(C)
            cyc.append(g)
    reps = [frozenset([tuple(range(n))])]
    byinv = {invariant(reps[0], n): [reps[0]]}
    queue = [reps[0]]
    done = set()
    while queue:
        H = queue.pop()
        g0 = gens_of(H, n)
        for g in cyc:
            if g in H:
                continue
            K = closure(g0 + [g], n)
            if K in done:
                continue
            done.add(K)
            inv = invariant(K, n)
            bucket = byinv.setdefault(inv, [])
            if any(are_conjugate(K, R, n, allperms) for R in bucket):
                continue
            bucket.append(K)
            reps.append(K)
            queue.append(K)
    return reps


def rank_Q(rows):
    M = [list(map(Fraction, r)) for r in rows]
    rank, col = 0, 0
    ncols = len(M[0]) if M else 0
    for col in range(ncols):
        piv = next((i for i in range(rank, len(M)) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        for i in range(len(M)):
            if i != rank and M[i][col] != 0:
                f = M[i][col] / M[rank][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[rank])]
        rank += 1
    return rank


def section_D(results, dmax=7):
    expected_p = {n: sum(1 for _ in partitions(n)) for n in range(1, 8)}
    for n in range(1, dmax + 1):
        reps = subgroup_classes(n)
        results[n] = reps
        c = len(reps)
        rows = []
        types = [type_of_partition(l) for l in partitions(n)]
        for H in reps:
            fx = fix_on_cosets(H, n)
            rows.append([fx[t] for t in types])
            # fixed-point counts must be integers
            check(all(v.denominator == 1 for v in fx.values()), f"D n={n} integrality |H|={len(H)}")
        if n <= 4:
            for H in reps:
                fx, fd = fix_on_cosets(H, n), fix_on_cosets_direct(H, n)
                check(all(fx[t] == fd[t] for t in fd), f"D n={n} coset count direct")
        # every subgroup order divides n!, reps pairwise non-conjugate (checked by construction),
        # and the class sizes sum to the number of subgroups
        allp = list(itertools.permutations(range(n)))
        if n <= 5:
            total = set()
            for H in reps:
                for t in allp:
                    total.add(conjugate_set(H, t))
            # count all subgroups independently: closures of all pairs of elements cover every
            # 2-generated subgroup; for n <= 5 compare against the class-orbit total
            two_gen = set()
            for a in allp:
                for b in allp:
                    two_gen.add(closure([a, b], n))
            check(two_gen <= total, f"D n={n} 2-generated subgroups all classified")
            results[("count", n)] = len(total)
        r = rank_Q(rows)
        check(r == expected_p[n], f"D n={n} cyclic-marks rank {r} != p(n)")
        results[("c", n)] = c
        results[("dimK", n)] = c - r
        inv = Counter(invariant(H, n) for H in reps)
        results[("shared-invariant", n)] = sum(v for v in inv.values() if v > 1)
    exp_c = {1: 1, 2: 2, 3: 4, 4: 11, 5: 19, 6: 56}
    for n, v in exp_c.items():
        if n > dmax:
            continue
        check(results[("c", n)] == v, f"D c({n}) = {results[('c', n)]}, record/library says {v}")
    check(results[("count", 5)] == 156, f"D 156 subgroups of S_5, got {results[('count', 5)]}")


# ---------------------------------------------------------------- Young triangularity (section E)
def refines(mu, lam):
    """Can the parts of mu be grouped into blocks with sums exactly the parts of lam?"""
    mu = sorted(mu, reverse=True)

    def rec(i, bins):
        if i == len(mu):
            return all(b == 0 for b in bins)
        tried = set()
        for j, b in enumerate(bins):
            if b >= mu[i] and b not in tried:
                tried.add(b)
                nb = list(bins)
                nb[j] -= mu[i]
                if rec(i + 1, nb):
                    return True
        return False
    return rec(0, list(lam))


def dominates(lam, mu):  # lam >= mu in dominance order
    a = b = 0
    L, M = sorted(lam, reverse=True), sorted(mu, reverse=True)
    for i in range(max(len(L), len(M))):
        a += L[i] if i < len(L) else 0
        b += M[i] if i < len(M) else 0
        if a < b:
            return False
    return True


def young(lam, n):
    gens, start = [], 0
    for k in lam:
        if k >= 2:
            gens.append(tuple(list(range(start)) + [start + 1, start] + list(range(start + 2, n))))
            gens.append(tuple(list(range(start)) + [start + (i + 1) % k for i in range(k)]
                              + list(range(start + k, n))))
        start += k
    return closure(gens, n)


def section_E():
    for n in range(1, 8):
        parts = list(partitions(n))
        types = [type_of_partition(l) for l in parts]
        M = []
        for lam in parts:
            H = young(lam, n)
            check(len(H) == math.prod(math.factorial(k) for k in lam), f"E |S_lambda| n={n} {lam}")
            fx = fix_on_cosets(H, n)
            row = []
            for mu, t in zip(parts, types):
                v = fx[t]
                row.append(v)
                # support: nonzero iff mu refines lam
                check((v != 0) == refines(mu, lam), f"E support n={n} lam={lam} mu={mu}")
                # refinement implies dominance mu <= lam
                if v != 0:
                    check(dominates(lam, mu), f"E dominance n={n} {lam} {mu}")
            # diagonal value prod m_k(lam)!
            diag = fx[type_of_partition(lam)]
            check(diag == math.prod(math.factorial(m) for _, m in type_of_partition(lam)),
                  f"E diagonal n={n} {lam}")
            M.append(row)
        # triangular in a linear extension of dominance (reverse lexicographic order here)
        order = sorted(range(len(parts)), key=lambda i: parts[i])
        tri = all(M[order[i]][order[j]] == 0 for i in range(len(order)) for j in range(len(order)) if j > i)
        check(tri, f"E lower-triangular n={n}")
        check(rank_Q(M) == len(parts), f"E Young rank n={n}")


# ---------------------------------------------------------------- pairs and minimality (sections B, C)
def transitive_data(n):
    """Classes of subgroups with their index and fixed-point vector on cosets."""
    reps = subgroup_classes(n)
    types = [type_of_partition(l) for l in partitions(n)]
    out = []
    for H in reps:
        fx = fix_on_cosets(H, n)
        out.append((math.factorial(n) // len(H), tuple(int(fx[t]) for t in types), H))
    return out, types


def collisions(data, bound):
    """All multiplicity vectors of total size <= bound, grouped by fixed-point vector."""
    sizes = [d[0] for d in data]
    vecs = [d[1] for d in data]
    buckets = {}

    def rec(i, rem, mult):
        if i == len(data):
            fv = tuple(sum(m * v[j] for m, v in zip(mult, vecs)) for j in range(len(vecs[0])))
            buckets.setdefault(fv, []).append(tuple(mult))
            return
        for m in range(rem // sizes[i] + 1):
            rec(i + 1, rem - m * sizes[i], mult + [m])
    rec(0, bound, [])
    return {k: v for k, v in buckets.items() if len(v) > 1}


def total(mult, data):
    return sum(m * d[0] for m, d in zip(mult, data))


def all_bijections_natural(A, trA, B, trB, n):
    """Count natural bijections A -> B by search with pruning (orbit-by-orbit)."""
    gens = [tuple([1, 0] + list(range(2, n))), tuple(list(range(1, n)) + [0])]
    count = 0
    A = list(A)
    for perm in itertools.permutations(B):
        f = dict(zip(A, perm))
        if all(f[trA(g, a)] == trB(g, f[a]) for g in gens for a in A):
            count += 1
    return count


def section_B_C(results):
    # degree-3 pair: P = X^3 + 2E_3 against Q = 2X.E_2 + C_3, as explicit structures
    n = 3
    L3, tl = sp_L(3)
    P = [("L", s) for s in L3] + [("E", 0), ("E", 1)]
    XE2 = [frozenset([i]) for i in range(3)]  # the singleton; the pair is its complement
    C3, tc = sp_C(3)
    Q = [("XE2", 0, s) for s in XE2] + [("XE2", 1, s) for s in XE2] + [("C", c) for c in C3]

    def trP(g, x):
        return ("L", tl(g, x[1])) if x[0] == "L" else x

    def trQ(g, x):
        if x[0] == "XE2":
            return ("XE2", x[1], frozenset(g[i] for i in x[2]))
        return ("C", tc(g, x[1]))
    for lam in partitions(3):
        s = perm_of_partition(lam)
        check(fix_count(P, trP, s) == fix_count(Q, trQ, s), f"B degree-3 Z equal at {lam}")
    check(orbit_count(P, trP, 3) == orbit_count(Q, trQ, 3) == 3, "B degree-3 three orbits each")
    nat = all_bijections_natural(P, trP, Q, trQ, 3)
    check(nat == 0, f"B degree-3: {nat} natural bijections among 8!")
    # control: P with itself has natural bijections (automorphisms): 6 (regular orbit) * 2 (swap E's)
    check(all_bijections_natural(P, trP, P, trP, 3) == 12, "B control: |Aut P| = 12")

    # degree-3 F, F~ equal but Z differs: X.E2 + C3 + E3 against 3C3
    P2 = [("XE2", s) for s in XE2] + [("C", c) for c in C3] + [("E",)]
    Q2 = [("C", i, c) for i in range(3) for c in C3]

    def trP2(g, x):
        if x[0] == "XE2":
            return ("XE2", frozenset(g[i] for i in x[1]))
        if x[0] == "C":
            return ("C", tc(g, x[1]))
        return x

    def trQ2(g, x):
        return ("C", x[1], tc(g, x[2]))
    fp = [fix_count(P2, trP2, perm_of_partition(l)) for l in [(1, 1, 1), (2, 1), (3,)]]
    fq = [fix_count(Q2, trQ2, perm_of_partition(l)) for l in [(1, 1, 1), (2, 1), (3,)]]
    check(fp == [6, 2, 3] and fq == [6, 0, 6], f"B section 5 fix vectors {fp} {fq}")
    check(orbit_count(P2, trP2, 3) == orbit_count(Q2, trQ2, 3) == 3, "B section 5 orbits")

    # degree-4 pair: E2.E2 + E4 against X.E3 + E2(E2); fix at id,(12),(12)(34),(123),(1234)
    reps_types = [(1, 1, 1, 1), (2, 1, 1), (2, 2), (3, 1), (4,)]
    E2E2 = [frozenset(c) for c in itertools.combinations(range(4), 2)]  # the first block A

    def tr_sub(g, x):
        return frozenset(g[i] for i in x)
    pair = set_partitions(list(range(4)))
    E2E2_ = [frozenset(frozenset(b) for b in p) for p in pair if sorted(map(len, p)) == [2, 2]]

    def tr_par(g, x):
        return frozenset(frozenset(g[i] for i in b) for b in x)
    left = [fix_count(E2E2, tr_sub, perm_of_partition(l)) + 1 for l in reps_types]
    right = [fix_count([frozenset([i]) for i in range(4)], tr_sub, perm_of_partition(l))
             + fix_count(E2E2_, tr_par, perm_of_partition(l)) for l in reps_types]
    want = [7, 3, 3, 1, 1]
    if MUT == "drop-E4":
        left = [v - 1 for v in left]
    check(left == right == want, f"B degree-4 pair {left} {right}")

    # minimality, degree 3: all S_3-sets of size <= 12; the only collision of size <= 8
    data3, _ = transitive_data(3)
    col3 = collisions(data3, 12)
    sizes = sorted({total(v[0], data3) for v in col3.values()})
    check(sizes and sizes[0] == 8, f"C degree-3 smallest collision size {sizes[:1]}")
    at8 = [v for v in col3.values() if total(v[0], data3) == 8]
    check(len(at8) == 1 and len(at8[0]) == 2, "C degree-3 unique pair of size 8")
    # it is the pair P, Q: orbit sizes (6,1,1) and (3,3,2)
    if at8:
        orb = sorted(sorted(sum([[d[0]] * m for m, d in zip(v, data3)], [])) for v in at8[0])
        check(orb == [[1, 1, 6], [2, 3, 3]], f"C degree-3 pair orbit sizes {orb}")
    # degrees 1, 2: no collision at all up to size 12
    for n in (1, 2):
        dn, _ = transitive_data(n)
        check(not collisions(dn, 12), f"C no collision in degree {n}")

    # minimality, degree 4 (open question Q1): all S_4-sets of size <= 8
    data4, _ = transitive_data(4)
    col4 = collisions(data4, 8)
    by_size = Counter(total(v[0], data4) for v in col4.values())
    results["deg4_sizes"] = dict(sorted(by_size.items()))
    smallest = min(by_size) if by_size else None
    check(smallest == 7, f"C degree-4 smallest collision size {smallest}")
    at7 = [v for v in col4.values() if total(v[0], data4) == 7]
    results["deg4_at7"] = [[sorted(sum([[d[0]] * m for m, d in zip(m_, data4)], [])) for m_ in v] for v in at7]
    check(len(at7) == 1 and len(at7[0]) == 2, f"C degree-4 unique pair of size 7: {results['deg4_at7']}")
    if at7:
        orb = sorted(sorted(sum([[d[0]] * m for m, d in zip(v, data4)], [])) for v in at7[0])
        check(orb == [[1, 6], [3, 4]], f"C degree-4 pair orbit sizes {orb}")


# ---------------------------------------------------------------- contact (section F) and Ex. 1.19 b (G)
def section_F():
    # truncation F_{<=n}: the cycle index of the truncation is the truncation of Z_F (by weight)
    for name in ("E", "L", "S", "P", "C", "Par"):
        sp, N = CATALOGUE[name]
        for cut in range(4):
            for n in range(5):
                structs, tr = sp(n)
                trunc = structs if n <= cut else []
                for lam in partitions(n):
                    s = perm_of_partition(lam)
                    a = fix_count(trunc, tr, s) if trunc else 0
                    b = fix_count(structs, tr, s) if n <= cut else 0
                    check(a == b, f"F trunc {name} cut={cut} n={n}")
    # E_{<=n} against E: contact exactly n (they differ in degree n+1: 0 against 1 structure)
    for cut in range(5):
        check(len(sp_E(cut + 1)[0]) == 1, f"F E_<= {cut} differs from E in degree {cut + 1}")


def section_G():
    # eps[U] = U against eps'[U] = {{u} : u in U}: distinct structure sets, isomorphic by u -> {u}
    for n in range(1, 6):
        A, trA = sp_elt(n)
        B = [frozenset([u]) for u in range(n)]

        def trB(g, x):
            return frozenset(g[i] for i in x)
        check(set(A).isdisjoint(set(B)), f"G distinct n={n}")
        alpha = {u: frozenset([u]) for u in A}
        for g in itertools.permutations(range(n)):
            check(all(alpha[trA(g, u)] == trB(g, alpha[u]) for u in A), f"G natural n={n}")
    # the record's example: E'[U] = {U} with trivial transport is *identical* to E (source p. 11)
    for n in range(5):
        Es, trE = sp_E(n)
        check(Es == [frozenset(range(n))], f"G E'[U]={{U}} coincides with E[U] n={n}")


def run(sections="ABDEFG", dmax=7):
    results = {}
    if "A" in sections:
        section_A()
    if "B" in sections:
        section_B_C(results)
    if "D" in sections:
        section_D(results, dmax)
    if "E" in sections:
        section_E()
    if "F" in sections:
        section_F()
    if "G" in sections:
        section_G()
    return results


# each mutation is run against the sections it targets (section D only to degree 5, for time)
MUTATIONS = [("Z_S-drop-x2", "A"), ("coset-fix-wrong-denominator", "DE"),
             ("conjugacy-by-order-only", "D"), ("drop-E4", "B")]

if __name__ == "__main__":
    import time
    t0 = time.time()
    res = run()
    print(f"checks: {CHECKS[0]}, failures: {len(FAILS)}, {time.time() - t0:.0f} s")
    for f in FAILS[:20]:
        print("FAIL", f)
    for n in range(1, 8):
        print(f"n={n}: c(n)={res[('c', n)]}, dim K_n={res[('dimK', n)]}")
    print("classes sharing (order, type profile, orbit sizes) with another class:",
          [res[("shared-invariant", n)] for n in range(1, 8)])
    print("subgroups of S_n (n<=5):", [res.get(("count", n)) for n in range(1, 6)])
    print("degree-4 collisions by total size (<= 8):", res["deg4_sizes"])
    print("degree-4 size-7 collision, orbit sizes:", res["deg4_at7"])
    ok = not FAILS
    if "--no-mut" not in sys.argv:
        for m, secs in MUTATIONS:
            MUT = m
            FAILS.clear()
            CHECKS[0] = 0
            try:
                run(secs, dmax=5)
                detected = bool(FAILS)
            except Exception as e:  # a crash also counts as detection
                detected = True
            print(f"mutation {m}: {'detected' if detected else 'NOT DETECTED'}")
            ok = ok and detected
        MUT = None
    sys.exit(0 if ok else 1)
