#!/usr/bin/env python3
"""Finite checks for research/structural-operations/structured-words-and-complexes (bll-2013 Ex. 2.57-2.59;
see library/laws/structured-words-and-relations.md for the condensed statements).

Species are realised on [m] = (0, ..., m-1) by structs(m) (canonical
hashable structures) and act(b, s) (transport along the permutation b, a
tuple with b[i] the image of i).  Every check prints its range.  Finite
checks are evidence, never proofs.  Run: python3 -I witness.py
"""
from itertools import permutations, combinations, product
from fractions import Fraction
from math import factorial, gcd, comb
from functools import reduce

FAILS = []
COUNT = [0]


def check(name, ok):
    COUNT[0] += 1
    if not ok:
        FAILS.append(name)
        print("FAIL " + name)


def section(title):
    print("== " + title)


# ------------------------------------------------------------ permutations
def perms(n):
    return list(permutations(range(n)))


def inv(p):
    q = [0] * len(p)
    for i, x in enumerate(p):
        q[x] = i
    return tuple(q)


def compose(p, q):  # (p q)(i) = p(q(i))
    return tuple(p[q[i]] for i in range(len(q)))


def power(p, k):
    r = tuple(range(len(p)))
    for _ in range(k):
        r = compose(p, r)
    return r


def cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i not in seen:
            c, j = [], i
            while j not in seen:
                seen.add(j)
                c.append(j)
                j = p[j]
            out.append(tuple(c))
    return out


def ctype(p):
    t = {}
    for c in cycles(p):
        t[len(c)] = t.get(len(c), 0) + 1
    return t


def order(p):
    return reduce(lambda a, b: a * b // gcd(a, b), [len(c) for c in cycles(p)], 1)


def fixpts(p):
    return sum(1 for i, x in enumerate(p) if i == x)


def phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)


def lcm(xs):
    return reduce(lambda a, b: a * b // gcd(a, b), xs, 1)


def key(x):
    """Canonical, order-independent sort key (frozensets sorted, not repr'd)."""
    if isinstance(x, frozenset):
        return (1, tuple(sorted(key(e) for e in x)))
    if isinstance(x, tuple):
        return (2, tuple(key(e) for e in x))
    return (0, x)


# ------------------------------------------------------------ species on [m]
def canon_cycle(seq):
    if not seq:
        return ()
    k = seq.index(min(seq))
    return tuple(seq[k:] + seq[:k])


SPECIES = {
    "L": (lambda m: list(permutations(range(m))),
          lambda b, s: tuple(b[x] for x in s)),
    "E": (lambda m: [()], lambda b, s: s),
    "C": (lambda m: ([canon_cycle(list((0,) + q)) for q in permutations(range(1, m))] if m else []),
          lambda b, s: canon_cycle([b[x] for x in s])),
    "S": (lambda m: list(permutations(range(m))),  # permutations, conjugation
          lambda b, s: compose(compose(b, s), inv(b))),
    "P": (lambda m: [frozenset(c) for k in range(m + 1) for c in combinations(range(m), k)],
          lambda b, s: frozenset(b[x] for x in s)),
    "Ep": (lambda m: list(range(m)), lambda b, s: b[s]),
}
# bounds on m used for each species (size of F[m] x S_m stays small)
MMAX = {"L": 4, "E": 4, "C": 4, "S": 3, "P": 4, "Ep": 4}


def Z_eval(F, m, args):
    """Z_{F_m}(args[1], args[2], ...) = (1/m!) sum_b fix F[b] prod_k args[k]^{c_k(b)}."""
    st, act = SPECIES[F]
    S = st(m)
    tot = Fraction(0)
    for b in perms(m):
        fx = sum(1 for s in S if act(b, s) == s)
        if fx:
            term = Fraction(fx)
            for k, c in ctype(b).items():
                term *= Fraction(args(k)) ** c
            tot += term
    return tot / factorial(m)


# ------------------------------------------------------------ F<m>
def words_orbits(F, m, n):
    """S_m-orbits on F[m] x Phi[m, [n]], beta.(s, phi) = (F[beta]s, phi o beta^-1).
    Returns (orbits as canonical reps, canonicaliser)."""
    st, act = SPECIES[F]
    Sm = perms(m)
    Sinv = [inv(b) for b in Sm]

    def canon(s, ph):
        return min((key(act(b, s)), tuple(ph[bi[i]] for i in range(m)))
                   for b, bi in zip(Sm, Sinv))
    reps = {}
    for s in st(m):
        for ph in product(range(n), repeat=m):
            c = canon(s, ph)
            if c not in reps:
                reps[c] = (s, ph)
    return reps, canon


def transport_word(sig, s, ph):
    return s, tuple(sig[x] for x in ph)


# ------------------------------------------------------------ 2.58 a
section("Exercise 2.58 a: fix F<m>[sigma] = Z_{F_m}(fix sigma, fix sigma^2, ...)")
for F in SPECIES:
    for m in range(0, MMAX[F] + 1):
        for n in range(0, 4):
            if len(SPECIES[F][0](m)) * n ** m * factorial(m) > 300000:
                continue
            reps, canon = words_orbits(F, m, n)
            for sig in perms(n):
                fx = 0
                for c, (s, ph) in reps.items():
                    if canon(*transport_word(sig, s, ph)) == c:
                        fx += 1
                z = Z_eval(F, m, lambda k: fixpts(power(sig, k)))
                check(f"2.58a F={F} m={m} n={n} sigma={sig}", fx == z)
print("   F in L, E, C, S, P, E^bullet; m <= 4 (S: m <= 3); n <= 3; every sigma in S_n")


# ------------------------------------------------------------ partitions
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


def orbits_count(F, m, extra, act_extra):
    """Number of S_m-orbits on F[m] x extra (the extra structures transported by act_extra)."""
    st, act = SPECIES[F]
    Sm = perms(m)
    seen, cnt = set(), 0
    for s in st(m):
        for e in extra:
            k0 = (key(s), key(e))
            if k0 in seen:
                continue
            cnt += 1
            for b in Sm:
                seen.add((key(act(b, s)), key(act_extra(b, e))))
    return cnt


def unordered_parts(m, k):
    return [frozenset(frozenset(B) for B in p) for p in set_partitions(range(m)) if len(p) == k]


def ordered_parts(m, k):
    out = []
    for p in set_partitions(range(m)):
        if len(p) == k:
            for q in permutations(p):
                out.append(tuple(frozenset(B) for B in q))
    return out


act_up = lambda b, e: frozenset(frozenset(b[x] for x in B) for B in e)
act_op = lambda b, e: tuple(frozenset(b[x] for x in B) for B in e)

section("Exercise 2.58 b: series of F<m> (labelled and unlabelled)")
for F in SPECIES:
    for m in range(0, MMAX[F] + 1):
        bmk = [orbits_count(F, m, ordered_parts(m, k), act_op) for k in range(m + 1)]
        amk = [orbits_count(F, m, unordered_parts(m, k), act_up) for k in range(m + 1)]
        for n in range(0, 4):
            if len(SPECIES[F][0](m)) * n ** m * factorial(m) > 300000:
                continue
            reps, canon = words_orbits(F, m, n)
            lab = len(reps)
            check(f"2.58b labelled F={F} m={m} n={n}: |F<m>[n]| = Z(n,n,...)",
                  lab == Z_eval(F, m, lambda k: n))
            check(f"2.58b labelled F={F} m={m} n={n}: = sum_k C(n,k) b_mk",
                  lab == sum(comb(n, k) * bmk[k] for k in range(m + 1)))
            # unlabelled: S_n-orbits on F<m>[n]
            seen, types = set(), 0
            for c, (s, ph) in reps.items():
                if c in seen:
                    continue
                types += 1
                for sig in perms(n):
                    seen.add(canon(*transport_word(sig, s, ph)))
            check(f"2.58b types F={F} m={m} n={n}: = sum_(k<=n) a_mk",
                  types == sum(amk[k] for k in range(min(m, n) + 1)))
            # surjective part on [k] has b_mk labelled structures
        for k in range(0, m + 1):
            if len(SPECIES[F][0](m)) * k ** m * factorial(m) > 300000:
                continue
            reps, canon = words_orbits(F, m, k)
            surj = sum(1 for c, (s, ph) in reps.items() if len(set(ph)) == k)
            check(f"F<m> = F<m>_+ . E: surjective words F={F} m={m} on [{k}] = b_mk", surj == bmk[k])
print("   same range; b_mk, a_mk = S_m-orbits on F[m] x (ordered, resp. unordered) partitions into k blocks")

section("L<m> is the species of words: orbit -> phi o s is a natural bijection onto [n]^m")
for m in range(0, 4):
    for n in range(0, 4):
        reps, canon = words_orbits("L", m, n)
        img = {}
        ok = True
        for c, (s, ph) in reps.items():
            w = tuple(ph[x] for x in s)
            img[w] = c
        ok = ok and len(img) == len(reps) == n ** m
        # well defined on whole orbits and natural
        for c, (s, ph) in reps.items():
            for b in perms(m):
                s2, ph2 = SPECIES["L"][1](b, s), tuple(ph[inv(b)[i]] for i in range(m))
                ok = ok and tuple(ph2[x] for x in s2) == tuple(ph[x] for x in s)
            for sig in perms(n):
                s3, ph3 = transport_word(sig, s, ph)
                ok = ok and tuple(ph3[x] for x in s3) == tuple(sig[y] for y in (ph[x] for x in s))
        check(f"L<{m}> on [{n}]", ok)
print("   m <= 3, n <= 3")


# ------------------------------------------------------------ 2.59
def cyc_count_on(reps, canon, sig):
    """Number of cycles of the permutation F<m>[sig] of the orbit set."""
    seen, cnt = set(), 0
    for c, (s, ph) in reps.items():
        if c in seen:
            continue
        cnt += 1
        cur = (s, ph)
        while True:
            k = canon(*cur)
            if k in seen:
                break
            seen.add(k)
            cur = transport_word(sig, *cur)
    return cnt


def fk_formula(sig, k):
    t = ctype(sig)
    return sum(d * t.get(d, 0) for d in range(1, k + 1) if k % d == 0)


section("Exercise 2.59 a, b: fix Rel_F^[m][sigma] (exponents compared)")
for F in SPECIES:
    for m in range(0, 4):
        if m > MMAX[F]:
            continue
        for n in range(0, 5):
            if len(SPECIES[F][0](m)) * n ** m * factorial(m) > 300000:
                continue
            reps, canon = words_orbits(F, m, n)
            for sig in perms(n):
                c = cyc_count_on(reps, canon, sig)
                w = order(sig)
                ok_f = all(fk_formula(sig, k) == fixpts(power(sig, k)) for k in range(1, w * 3 + 1))
                b = sum(phi(w // d) * Z_eval(F, m, lambda k, d=d: fk_formula(sig, d * k))
                        for d in range(1, w + 1) if w % d == 0) / w
                check(f"2.59b F={F} m={m} n={n} sigma={sig}", ok_f and b == c)
                if F == "L":
                    t = ctype(sig)
                    a = Fraction(0)
                    for idx in product(sorted(t), repeat=m):
                        pr = 1
                        for i in idx:
                            pr *= i * t[i]
                        a += Fraction(pr, lcm(idx))
                    check(f"2.59a m={m} n={n} sigma={sig}", a == c)
print("   F as above, m <= 3, n <= 4 where |F[m]| n^m m! <= 300000; every sigma; Rel_F = P box F<m> so fix = 2^exponent")

# the invariant-subset count is 2^(cycles): one direct confirmation
for n in range(0, 4):
    reps, canon = words_orbits("C", 2, n)
    keys = list(reps)
    for sig in perms(n):
        img = {c: canon(*transport_word(sig, *reps[c])) for c in keys}
        inv_sets = sum(1 for bits in range(1 << len(keys))
                       if all(((bits >> keys.index(img[c])) & 1) == ((bits >> i) & 1) for i, c in enumerate(keys)))
        check(f"P box C<2>: invariant subsets = 2^cycles n={n} sigma={sig}", inv_sets == 2 ** cyc_count_on(reps, canon, sig))
print("   P box C<2>, n <= 3: invariant subsets counted directly")


# ------------------------------------------------------------ 2.57
def complexes(n):
    """All simplicial complexes on [n] in the source's sense (nonempty simplices,
    every singleton present, closed under nonempty subsets), as frozensets of frozensets."""
    nonempty = [frozenset(c) for k in range(1, n + 1) for c in combinations(range(n), k)]
    out = []
    for bits in range(1 << len(nonempty)):
        C = {nonempty[i] for i in range(len(nonempty)) if bits >> i & 1}
        if any(frozenset([u]) not in C for u in range(n)):
            continue
        if all(frozenset(T) in C for S in C for k in range(1, len(S)) for T in combinations(S, k)):
            out.append(frozenset(C))
    return out


def facets(C):
    return frozenset(S for S in C if not any(S < T for T in C))


def pure(C, m):
    return all(len(S) == m + 1 for S in facets(C))


section("Exercise 2.57: pure m-complexes")
CX = {n: complexes(n) for n in range(0, 5)}
pc = {}
for m in range(0, 4):
    for n in range(0, 5):
        P = [C for C in CX[n] if pure(C, m)]
        pc[(m, n)] = P
        # facets: natural bijection onto coverings of [n] by (m+1)-subsets
        covs = [frozenset(S) for k in range(comb(n, m + 1) + 1)
                for S in combinations([frozenset(c) for c in combinations(range(n), m + 1)], k)
                if set().union(*S) == set(range(n))]
        check(f"2.57 facets bijection m={m} n={n}", sorted(map(key, map(facets, P))) == sorted(map(key, covs)))
        # E . C^[m] = P box P^[m+1] on cardinalities
        check(f"2.57 corrected E.C^[m] m={m} n={n}",
              sum(comb(n, k) * len(pc[(m, k)]) for k in range(n + 1)) == 2 ** comb(n, m + 1))
print("   m <= 3, n <= 4, complexes enumerated from the definition")
print(f"   |C^[0][1]| = {len(pc[(0, 1)])} but |(P box P^[1])[1]| = {2 ** comb(1, 1)}: Exercise 2.57 a fails as stated")
check("2.57a smallest counterexample m=0, n=1", len(pc[(0, 1)]) == 1 and 2 ** comb(1, 1) == 2)
check("2.57a fails at n=1 for every m <= 3",
      all(len(pc[(m, 1)]) != 2 ** comb(1, m + 1) for m in range(4)))
check("2.57 |C^[m][n]| = sum_i (-1)^i C(n,i) 2^C(n-i,m+1), m <= 3, n <= 4",
      all(len(pc[(m, n)]) == sum((-1) ** i * comb(n, i) * 2 ** comb(n - i, m + 1) for i in range(n + 1))
          for m in range(4) for n in range(5)))
print("   |C^[1][n]|, n = 0..4:", [len(pc[(1, n)]) for n in range(5)], "(graphs without isolated vertices)")
check("2.57a counterexample is smallest: n=0 agrees for every m", all(len(pc[(m, 0)]) == 1 for m in range(4)))


def sub_orbits(sig, k):
    n = len(sig)
    seen, cnt = set(), 0
    for c in combinations(range(n), k):
        S = frozenset(c)
        if S in seen:
            continue
        cnt += 1
        while S not in seen:
            seen.add(S)
            S = frozenset(sig[x] for x in S)
    return cnt


def restrict(sig, W):
    W = sorted(W)
    pos = {x: i for i, x in enumerate(W)}
    return tuple(pos[sig[x]] for x in W)


def fix_C(m, sig):
    n = len(sig)
    P = pc[(m, n)]
    return sum(1 for C in P if frozenset(frozenset(sig[x] for x in S) for S in C) == C)


for m in range(0, 3):
    for n in range(0, 5):
        for sig in perms(n):
            cyc = cycles(sig)
            lhs = fix_C(m, sig)
            rhs = 0
            tot = 0
            for r in range(len(cyc) + 1):
                for chosen in combinations(range(len(cyc)), r):
                    W = [x for i in chosen for x in cyc[i]]
                    rest = len(cyc) - r
                    rs = restrict(sig, W)
                    rhs += (-1) ** rest * 2 ** sub_orbits(rs, m + 1)
                    tot += fix_C(m, rs)
            check(f"2.57b inversion m={m} sigma={sig}", lhs == rhs)
            check(f"2.57b E.C^[m] fix = 2^P_m m={m} sigma={sig}", tot == 2 ** sub_orbits(sig, m + 1))
print("   fix C^[m][sigma] = sum_{W sigma-stable} (-1)^{c(sigma off W)} 2^{P_m(sigma|W)}; m <= 2, n <= 4")
ex = fix_C(1, tuple(range(4)))
print(f"   fix C^[1][id_4] = {ex}, not a power of 2: Exercise 2.57 b fails for C^[m] as stated")
check("2.57b not a power of two", ex == 41)


# P_m: binomial-basis expansion with integer coefficients
def orbit_count_model(spec):
    """spec = ((i1, s1), ..., (ir, sr)): orbits of the product of rotations of cycles of
    lengths i_j on the subsets meeting cycle j in exactly s_j points."""
    offs, cyc, n = [], [], 0
    for i, s in spec:
        offs.append(n)
        n += i
    sig = [0] * n
    for (i, s), o in zip(spec, offs):
        for t in range(i):
            sig[o + t] = o + (t + 1) % i
    choices = [list(combinations(range(o, o + i), s)) for (i, s), o in zip(spec, offs)]
    seen, cnt = set(), 0
    for pick in product(*choices):
        S = frozenset(x for p in pick for x in p)
        if S in seen:
            continue
        cnt += 1
        while S not in seen:
            seen.add(S)
            S = frozenset(sig[x] for x in S)
    return cnt


def P_formula(t, k, maxlen):
    """sum over multisets of (i, s), sum s = k, of N * prod_i sigma_i!/((sigma_i - M_i)! prod mu!)."""
    from collections import Counter
    pairs = [(i, s) for i in range(1, maxlen + 1) for s in range(1, min(i, k) + 1)]
    tot = 0

    def rec(start, left, acc):
        nonlocal tot
        if left == 0:
            cnt = Counter(acc)
            ways = 1
            bylen = Counter()
            for (i, s), mu in cnt.items():
                bylen[i] += mu
                ways = Fraction(ways, factorial(mu))
            for i, M in bylen.items():
                si = t.get(i, 0)
                if si < M:
                    return
                ways *= factorial(si) // factorial(si - M)
            tot += ways * orbit_count_model(tuple(acc))
            return
        for j in range(start, len(pairs)):
            if pairs[j][1] <= left:
                rec(j, left - pairs[j][1], acc + [pairs[j]])
    rec(0, k, [])
    return tot


def P1_closed(t):
    a = sum((i // 2) * si + i * comb(si, 2) for i, si in t.items())
    ks = sorted(t)
    a += sum(gcd(i, j) * t[i] * t[j] for x, i in enumerate(ks) for j in ks[x + 1:])
    return a


def partitions(n, mx=None):
    if mx is None:
        mx = n
    if n == 0:
        yield []
        return
    for k in range(min(n, mx), 0, -1):
        for p in partitions(n - k, k):
            yield [k] + p


section("P_m = cycles of sigma on (m+1)-subsets: binomial-basis formula, closed P_1")
for n in range(0, 8):
    for lam in partitions(n):
        sig, o = [], 0
        for L in lam:
            sig += [o + (t + 1) % L for t in range(L)]
            o += L
        sig = tuple(sig)
        t = ctype(sig) if n else {}
        for k in range(1, 4):
            check(f"P formula k={k} type={lam}", P_formula(t, k, max(lam) if lam else 1) == sub_orbits(sig, k))
        check(f"P_1 closed type={lam}", P1_closed(t) == sub_orbits(sig, 2))
        # bll-2013 eq. (2.31), p. 58: the k-cycle counts of P^[2][sigma]; their sum is P_1
        tot31 = Fraction(0)
        for k in range(1, 2 * n + 2):
            tot31 += Fraction(sum(gcd(i, j) * t.get(i, 0) * t.get(j, 0)
                                  for i in range(1, n + 1) for j in range(1, n + 1) if lcm([i, j]) == k), 2)
            tot31 += t.get(2 * k, 0) - t.get(k, 0) + Fraction(k % 2, 2) * t.get(k, 0)
        check(f"sum_k (2.31) = P_1 type={lam}", tot31 == P1_closed(t))
print("   every cycle type with n <= 7, k = m+1 <= 3; eq. (2.31) summed over k equals P_1")
check("P_m(id_n) = C(n, m+1): leading coefficient 1/(m+1)!",
      all(sub_orbits(tuple(range(n)), m + 1) == comb(n, m + 1) for n in range(7) for m in range(3)))

print(f"\n{COUNT[0]} checks, {len(FAILS)} failures")
raise SystemExit(1 if FAILS else 0)
