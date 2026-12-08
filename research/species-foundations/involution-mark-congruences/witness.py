#!/usr/bin/env python3
"""Finite checks for library/laws/involution-mark-congruences.md.

Pure Python, no dependencies. Run: python3 witness.py  (about half a minute).
Sections:
  A  the symmetric-function congruence p_l^(p^k) = p_(pl)^(p^(k-1)) mod p^k, coefficientwise
  B  Young permutation characters: literal fixed-point counts (m <= 6) and a
     cycle-to-block count (m <= 12) agree with [x^lambda] p_rho, and obey Theorem 1
  C  transitive S_m-sets S_m/H for random subgroups H: Theorem 1 at involutions,
     order-3 elements and the l = 2 trade; marks by the class formula, and for
     m <= 7 by literally counting fixed cosets
  D  sharpness: the modulus p^k cannot be raised, and congruence of fixed points
     modulo p^(k-1) is not enough
  E  the strict chain: p^(k-1) p! E_p and p^(k-1) X^p
  F  functorial composition: F box G for G = 8E_2, G' = 4X^2 built as sets with transport
  M  named mutations, each must be detected
"""
import itertools, math, random, sys
from collections import Counter

CHECKS = 0
FAIL = 0
QUIET = False


def check(cond, msg):
    global CHECKS, FAIL
    CHECKS += 1
    if not cond:
        FAIL += 1
        if not QUIET:
            print("FAIL", msg)


def vp(n, p):
    if n == 0:
        return 10**9
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


# ---------- polynomials in r variables as dict exponent-tuple -> int ----------
def pmul(a, b):
    out = Counter()
    for ea, ca in a.items():
        for eb, cb in b.items():
            out[tuple(x + y for x, y in zip(ea, eb))] += ca * cb
    return {e: c for e, c in out.items() if c}


def ppow(a, n, r):
    out = {(0,) * r: 1}
    for _ in range(n):
        out = pmul(out, a)
    return out


def power_sum(l, r):
    return {tuple(l if i == j else 0 for i in range(r)): 1 for j in range(r)}


def p_rho(rho, r):
    out = {(0,) * r: 1}
    for part in rho:
        out = pmul(out, power_sum(part, r))
    return out


# ---------- partitions and cycle types ----------
def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def young_char(lam, rho):
    """pi_lambda(g) for g of cycle type rho: maps from cycles to blocks with sizes lam
    (counted by dynamic programming over cycles; independent of polynomial expansion)."""
    lam = tuple(lam)
    states = Counter({lam: 1})
    for c in rho:
        new = Counter()
        for st, cnt in states.items():
            for i, rem in enumerate(st):
                if rem >= c:
                    s2 = list(st)
                    s2[i] -= c
                    new[tuple(s2)] += cnt
        states = new
    return states.get((0,) * len(lam), 0)


def young_char_poly(lam, rho):
    r = len(lam)
    return p_rho(rho, r).get(tuple(lam), 0)


def perm_of_type(rho, m):
    p = list(range(m))
    s = 0
    for c in rho:
        for i in range(c):
            p[s + i] = s + (i + 1) % c
        s += c
    return tuple(p)


def young_char_literal(lam, g):
    """count ordered set partitions of type lam fixed by g, by enumerating labelings."""
    m = len(g)
    r = len(lam)
    cnt = 0
    for f in itertools.product(range(r), repeat=m):
        if any(f.count(i) != lam[i] for i in range(r)):
            continue
        if all(f[g[x]] == f[x] for x in range(m)):
            cnt += 1
    return cnt


def trades(rho, p, k, l):
    """cycle type obtained from rho by merging p^k cycles of length l into p^(k-1) of length p*l."""
    c = Counter(rho)
    if c[l] < p**k:
        return None
    c[l] -= p**k
    c[p * l] += p ** (k - 1)
    return tuple(sorted(c.elements(), reverse=True))


# ---------------- A: symmetric-function congruence ----------------
def section_A():
    for (p, k, l, r) in [(2, 1, 1, 4), (2, 2, 1, 4), (2, 3, 1, 3), (2, 1, 2, 3), (2, 2, 2, 3),
                         (3, 1, 1, 4), (3, 2, 1, 3), (5, 1, 1, 3), (3, 1, 2, 3)]:
        lhs = ppow(power_sum(l, r), p**k, r)
        rhs = ppow(power_sum(p * l, r), p ** (k - 1), r)
        keys = set(lhs) | set(rhs)
        bad = [e for e in keys if (lhs.get(e, 0) - rhs.get(e, 0)) % p**k]
        check(not bad, f"A p={p} k={k} l={l} r={r}")
        # exactness of the modulus: some coefficient differs by exactly p^k-adic valuation k
        vmin = min(vp(lhs.get(e, 0) - rhs.get(e, 0), p) for e in keys)
        check(vmin == k, f"A sharp p={p} k={k} l={l} r={r} vmin={vmin}")


# ---------------- B: Young characters ----------------
def section_B():
    n_lit = 0
    for m in range(1, 7):
        for lam in partitions(m):
            for rho in partitions(m):
                a = young_char(lam, rho)
                b = young_char_poly(lam, rho)
                c = young_char_literal(lam, perm_of_type(rho, m))
                check(a == b == c, f"B literal m={m} lam={lam} rho={rho}: {a},{b},{c}")
                n_lit += 1
    n_thm = 0
    for m in range(1, 13):
        lams = list(partitions(m))
        for rho in partitions(m):
            for p in (2, 3, 5):
                for l in (1, 2, 3):
                    k = 1
                    while p**k * l <= m:
                        rho2 = trades(rho, p, k, l)
                        if rho2 is not None:
                            for lam in lams:
                                d = young_char(lam, rho) - young_char(lam, rho2)
                                check(d % p**k == 0, f"B thm m={m} lam={lam} {rho}->{rho2} p^k={p**k}")
                                n_thm += 1
                        k += 1
    print(f"  B: {n_lit} literal comparisons, {n_thm} Theorem-1 instances on Young characters")


# ---------------- C: transitive S_m-sets ----------------
def compose(a, b):
    return tuple(a[i] for i in b)


def closure(gens, m, cap=20000):
    e = tuple(range(m))
    G = {e}
    frontier = [e]
    while frontier:
        nf = []
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in G:
                    G.add(y)
                    nf.append(y)
                    if len(G) > cap:
                        return None
        frontier = nf
    return G


def cycle_type(x):
    m = len(x)
    seen = [False] * m
    out = []
    for i in range(m):
        if not seen[i]:
            c = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = x[j]
                c += 1
            out.append(c)
    return tuple(sorted(out, reverse=True))


def centraliser_order(rho):
    c = Counter(rho)
    out = 1
    for l, n in c.items():
        out *= l**n * math.factorial(n)
    return out


def mark_by_class(H, m, rho, tc=None):
    """|(S_m/H)^g| = |C(g)| |g^S_m cap H| / |H|; tc: precomputed cycle-type counts of H."""
    n = tc[rho] if tc is not None else sum(1 for x in H if cycle_type(x) == rho)
    num = centraliser_order(rho) * n
    assert num % len(H) == 0
    return num // len(H)


def mark_literal(H, m, g):
    """count cosets xH with g x H = x H, enumerating S_m."""
    Hs = set(H)
    seen = set()
    fixed = 0
    for x in itertools.permutations(range(m)):
        if x in seen:
            continue
        coset = {compose(x, h) for h in Hs}
        seen |= coset
        gx = compose(g, x)
        if gx in coset:
            fixed += 1
    return fixed


def sylow_gens(m, p):
    """generators of a Sylow p-subgroup of S_m (iterated wreath products of C_p on p-adic blocks)."""
    gens = []
    start = 0
    digits = []
    n = m
    e = 0
    while n:
        digits.append((n % p, e))
        n //= p
        e += 1
    for d, e in reversed(digits):
        size = p**e
        for _ in range(d):
            s = p
            while s <= size:
                for blk in range(start, start + size, s):
                    h = s // p
                    perm = list(range(m))
                    for i in range(s):
                        perm[blk + i] = blk + (i + h) % s
                    gens.append(tuple(perm))
                s *= p
            start += size
    return gens


def random_subgroup(m, rng):
    kind = rng.random()
    if kind < 0.35:
        P = list(closure(sylow_gens(m, 2), m))
        gens = rng.sample(P, rng.randint(1, 4))
    elif kind < 0.55:
        P = list(closure(sylow_gens(m, 3), m))
        gens = rng.sample(P, rng.randint(1, 3))
    else:
        # mixed: random products of a few random short cycles / Young-type generators
        gens = []
        for _ in range(rng.randint(1, 3)):
            pts = rng.sample(range(m), rng.randint(2, min(m, 6)))
            perm = list(range(m))
            for i, a in enumerate(pts):
                perm[a] = pts[(i + 1) % len(pts)]
            if rng.random() < 0.5:
                # multiply by a disjoint-ish involution to vary the types
                q = rng.sample(range(m), 2)
                perm2 = list(range(m))
                perm2[q[0]], perm2[q[1]] = q[1], q[0]
                perm = list(compose(tuple(perm), tuple(perm2)))
            gens.append(tuple(perm))
    return closure(gens, m)


def section_C(seed=20261208):
    rng = random.Random(seed)
    n_sets = n_inst = n_lit = 0
    per_m = {}
    for m in list(range(4, 8)) * 20 + list(range(8, 13)) * 40 + [16] * 30:
        if m == 16:
            # subgroups of a Sylow 2-subgroup of S_16 (order 2^15), from random words in its generators
            sg = sylow_gens(16, 2)
            gens = []
            for _ in range(rng.randint(1, 3)):
                x = tuple(range(16))
                for _ in range(12):
                    x = compose(rng.choice(sg), x)
                gens.append(x)
            H = closure(gens, 16)
        else:
            H = random_subgroup(m, rng)
        if H is None:
            continue
        n_sets += 1
        per_m[m] = per_m.get(m, 0) + 1
        types = list(partitions(m))
        tc = Counter(cycle_type(x) for x in H)
        marks = {rho: mark_by_class(H, m, rho, tc) for rho in types}
        if m <= 7 and len(H) >= 2 and rng.random() < 0.5:
            for rho in rng.sample(types, 3):
                lit = mark_literal(H, m, perm_of_type(rho, m))
                check(lit == marks[rho], f"C literal m={m} |H|={len(H)} rho={rho}")
                n_lit += 1
        for rho in types:
            for p in (2, 3):
                for l in (1, 2):
                    k = 1
                    while p**k * l <= m:
                        rho2 = trades(rho, p, k, l)
                        if rho2 is not None:
                            check((marks[rho] - marks[rho2]) % p**k == 0,
                                  f"C m={m} |H|={len(H)} {rho}->{rho2} p^k={p**k}")
                            n_inst += 1
                        k += 1
    print(f"  C: {n_sets} transitive sets (by degree {sorted(per_m.items())}), {n_inst} instances, {n_lit} literal coset counts")


# ---------------- D: sharpness ----------------
def section_D():
    for p in (2, 3):
        for k in (1, 2, 3, 4):
            m = p**k
            if m > 16:
                continue
            ident = (1,) * m
            g = trades(ident, p, k, 1)  # p^(k-1) p-cycles, no fixed points
            # modulus p^(k+1) fails for some Young character
            diffs = [young_char(lam, ident) - young_char(lam, g) for lam in partitions(m)]
            check(min(vp(d, p) for d in diffs) == k, f"D sharp modulus p={p} k={k}")
            if k >= 2:
                # fixed points congruent only mod p^(k-1): p^(k-2) p-cycles
                g2 = trades(ident, p, k - 1, 1)
                diffs2 = [young_char(lam, ident) - young_char(lam, g2) for lam in partitions(m)]
                check(any(d % p**k for d in diffs2), f"D mod p^(k-1) insufficient p={p} k={k}")


# ---------------- E: the strict chain ----------------
def section_E():
    for p in (2, 3, 5):
        for k in (1, 2, 3):
            # F = p^(k-1) p! E_p, G = p^(k-1) X^p, degree p; marks at 1 and at C_p
            F1 = p ** (k - 1) * math.factorial(p)
            G1 = p ** (k - 1) * math.factorial(p)
            Fc = p ** (k - 1) * math.factorial(p) * 1  # E_p: one structure, fixed by everything
            Gc = 0  # X^p is a free S_p-set
            check(F1 == G1 and vp(Fc - Gc, p) == k, f"E chain p={p} k={k}")
    # mark of X^p at C_p is 0 and of E_p is 1: literal, p = 2, 3
    for p in (2, 3):
        c = perm_of_type((p,), p)
        Xp = list(itertools.permutations(range(p)))  # bijections [p] -> [p], transported by postcomposition
        check(sum(1 for f in Xp if compose(c, f) == f) == 0, f"E X^{p} free")


# ---------------- F: functorial composition ----------------
def section_F():
    # G = 8 E_2: 8 structures on [2], each fixed by the transposition.
    # G' = 4 X^2: 4 copies of the two orderings; the transposition swaps the orderings.
    # Both have 8 structures on [2]; marks at S_2: 8 and 0, congruent mod 8.
    s = 1  # index of the transposition's action
    G_act = list(range(8))
    Gp_act = [i ^ 1 for i in range(8)]
    check(sum(1 for i in range(8) if G_act[i] == i) == 8, "F mark G")
    check(sum(1 for i in range(8) if Gp_act[i] == i) == 0, "F mark G'")
    # F ranges over ordered set partitions of type lam of an 8-set (products of E's);
    # (F box G)[2] = F[G[2]], transported by F[G[t]].
    for lam in partitions(8):
        if len(lam) > 4:
            continue
        a = young_char_literal(lam, tuple(G_act))
        b = young_char_literal(lam, tuple(Gp_act))
        check((a - b) % 8 == 0, f"F box lam={lam}: {a} vs {b}")


# ---------------- M: mutations ----------------
def mutation_detected(name, fn):
    global FAIL, CHECKS, QUIET
    before = FAIL
    QUIET = True
    try:
        fn()
    except AssertionError:
        pass
    detected = FAIL > before
    QUIET = False
    FAIL = before  # mutated failures do not count as witness failures
    CHECKS += 1
    if not detected:
        FAIL += 1
        print("MUTATION NOT DETECTED:", name)
    else:
        print("  mutation detected:", name)


def mut_modulus_up():
    for lam in partitions(8):
        check((young_char(lam, (1,) * 8) - young_char(lam, (2, 2, 2, 2))) % 16 == 0, "M1")


def mut_half_step():
    for lam in partitions(8):
        check((young_char(lam, (1,) * 8) - young_char(lam, (2, 2, 1, 1, 1, 1))) % 8 == 0, "M2")


def mut_wrong_cycle():
    # trade 4 fixed points for a 4-cycle instead of two transpositions: fails mod 4
    for lam in partitions(6):
        check((young_char(lam, (1,) * 6) - young_char(lam, (4, 1, 1))) % 4 == 0, "M3")


def mut_odd_lift():
    # odd p: trade 9 fixed points for 3 three-cycles but claim mod 27
    for lam in partitions(9):
        check((young_char(lam, (1,) * 9) - young_char(lam, (3, 3, 3))) % 27 == 0, "M4")


def main():
    print("A"); section_A()
    print("B"); section_B()
    print("C"); section_C()
    print("D"); section_D()
    print("E"); section_E()
    print("F"); section_F()
    print("M")
    mutation_detected("M1 modulus 2^(k+1)", mut_modulus_up)
    mutation_detected("M2 fixed points congruent mod 2^(k-1) only", mut_half_step)
    mutation_detected("M3 merge into one 2^k-cycle... a 4-cycle instead of 2-cycles", mut_wrong_cycle)
    mutation_detected("M4 odd modulus p^(k+1)", mut_odd_lift)
    print(f"checks {CHECKS}, failures {FAIL}")
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
