#!/usr/bin/env python3
"""Finite checks for library/laws/induced-cycle-arithmetic.md.

Sections (each prints its range):
  1  Ex. 2.48: full cycle type of p^[2][sigma] against the induced permutation.
  2  Ex. 2.49 a-c and Lemma 2.48 (2.35), (2.36) as their m = 2 cases.
  3  Cycle type of p^[m][sigma] for every m (power map + Moebius) against
     the induced permutation on m-subsets.
  4  Ex. 2.51 b: fix G_l and fix D_w against explicit structures.
  5  Ex. 2.52: cycle index and type series of G, G_l, D, D_w (and 3-uniform
     hypergraphs), against brute-force orbit counts and bll-2013 p. 59.
  6  Mutations: perturbed formulas must be detected.

Pure standard library; exact arithmetic with Fraction.
"""
import itertools
import sys
from collections import Counter
from fractions import Fraction
from math import comb, factorial, gcd

from cycle_index import (Z_series, cycle_counts_pm, fix_D, fix_Dw, fix_G,
                         fix_Gl, fix_hyper, mobius, partitions, type_series,
                         z_lambda)

CHECKS = 0
FAILS = 0


def ok(cond, msg):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print("FAIL:", msg)


def lcm(a, b):
    return a * b // gcd(a, b)


def rep(lam):
    """A permutation of range(n) with cycle type lam (list of parts)."""
    perm, start = [], 0
    for p in lam:
        perm += [start + (r + 1) % p for r in range(p)]
        start += p
    return perm


def ctype(perm_on):
    """Cycle-length counts of a permutation given as dict x -> image."""
    seen, c = set(), Counter()
    for x in perm_on:
        if x in seen:
            continue
        L, y = 0, x
        while y not in seen:
            seen.add(y)
            y = perm_on[y]
            L += 1
        c[L] += 1
    return c


def sig_counts(lam):
    return Counter(lam)


def power(perm, d):
    out = list(range(len(perm)))
    for _ in range(d):
        out = [perm[x] for x in out]
    return out


def induced_subsets(perm, m):
    n = len(perm)
    return {S: frozenset(perm[x] for x in S)
            for S in map(frozenset, itertools.combinations(range(n), m))}


def induced_tuples(perm, m):
    n = len(perm)
    return {t: tuple(perm[x] for x in t)
            for t in itertools.product(range(n), repeat=m)}


def fixpts(perm):
    return sum(1 for i, x in enumerate(perm) if i == x)


# ---------------------------------------------------------------- section 1
def formula_pair(s, k):
    """Direct-count cycle type of p^[2][sigma] (record Theorem 1)."""
    tot = Fraction(0)
    for i in s:
        for j in s:
            if lcm(i, j) == k:
                tot += Fraction(gcd(i, j) * s[i] * s[j], 2)
    tot += -Fraction(k * s[k], 2) + ((k - 1) // 2) * s[k] + s[2 * k]
    return tot


def source_231(s, k):
    """bll-2013 (2.31), p. 58, in the reading fixed by the earlier record."""
    tot = Fraction(0)
    for i in s:
        for j in s:
            if lcm(i, j) == k:
                tot += gcd(i, j) * s[i] * s[j]
    return tot / 2 + s[2 * k] - s[k] + Fraction(k % 2, 2) * s[k]


def section1(N=9):
    for n in range(0, N + 1):
        for lam in partitions(n):
            s, p = sig_counts(lam), rep(lam)
            ind = ctype(induced_subsets(p, 2))
            for k in range(1, max([n * n, 2]) + 1):
                ok(formula_pair(s, k) == ind[k], f"T1 {lam} k={k}")
                ok(source_231(s, k) == ind[k], f"(2.31) {lam} k={k}")
            # split into the two kinds of cycle (Ex. 2.48's two cases)
            same, diff = Counter(), Counter()
            seen = set()
            cyc_of = {}
            start = 0
            for c, part in enumerate(lam):
                for r in range(part):
                    cyc_of[start + r] = c
                start += part
            sub = induced_subsets(p, 2)
            for S in sub:
                if S in seen:
                    continue
                L, T = 0, S
                while T not in seen:
                    seen.add(T)
                    T = sub[T]
                    L += 1
                a, b = sorted(S)
                (same if cyc_of[a] == cyc_of[b] else diff)[L] += 1
            for k in range(1, n * n + 2):
                pred_same = ((k - 1) // 2) * s[k] + s[2 * k]
                pred_diff = Fraction(0)
                for i in s:
                    for j in s:
                        if lcm(i, j) == k:
                            if i < j:
                                pred_diff += gcd(i, j) * s[i] * s[j]
                            elif i == j:
                                pred_diff += gcd(i, j) * comb(s[i], 2)
                ok(same[k] == pred_same, f"same-cycle {lam} k={k}")
                ok(diff[k] == pred_diff, f"distinct-cycle {lam} k={k}")
    print(f"section 1: Ex. 2.48 / (2.31), every cycle type n <= {N}")


# ---------------------------------------------------------------- section 2
def section2(N=10, K=30, M=5):
    nonintegral = []
    for n in range(0, N + 1):
        for lam in partitions(n):
            p = rep(lam)
            s = sig_counts(lam)
            pw = {d: Counter(ctype(dict(enumerate(power(p, d)))))
                  for d in range(1, K + 1)}
            for k in range(1, K + 1):
                for m in range(1, M + 1):
                    # a
                    lhs = sum(mobius(k // d) * pw[d][1] ** m
                              for d in range(1, k + 1) if k % d == 0)
                    rhs = 0
                    for js in itertools.product(sorted(s), repeat=m):
                        L = 1
                        for j in js:
                            L = lcm(L, j)
                        if L == k:
                            pr = 1
                            for j in js:
                                pr *= j * s[j]
                            rhs += pr
                    ok(lhs == rhs, f"2.49a {lam} k={k} m={m}")
                    # b
                    rhs_b = sum(d * s[d * m] for d in range(1, k + 1)
                                if k % d == 0 and gcd(m, k // d) == 1)
                    ok(pw[k][m] == rhs_b, f"2.49b {lam} k={k} m={m}")
                    # c
                    lhs_c = Fraction(sum(mobius(k // d) * pw[d][m]
                                         for d in range(1, k + 1)
                                         if k % d == 0), k)
                    rhs_c = sum(Fraction(mobius(d), d) * s[m * k // d]
                                for d in range(1, gcd(m, k) + 1)
                                if gcd(m, k) % d == 0)
                    ok(lhs_c == rhs_c, f"2.49c {lam} k={k} m={m}")
                    if lhs_c.denominator != 1 or lhs_c < 0:
                        nonintegral.append((tuple(lam), k, m, lhs_c))
                # Lemma 2.48 as m = 2
                l35 = Fraction(sum(mobius(k // d) * pw[d][1] ** 2
                                   for d in range(1, k + 1) if k % d == 0), k)
                r35 = Fraction(sum(gcd(i, j) * s[i] * s[j] for i in s for j in s
                                   if lcm(i, j) == k), 1)
                ok(l35 == r35, f"(2.35) {lam} k={k}")
                l36 = Fraction(sum(mobius(k // d) * pw[d][2]
                                   for d in range(1, k + 1) if k % d == 0), k)
                r36 = s[2 * k] if k % 2 else s[2 * k] - Fraction(s[k], 2)
                ok(l36 == r36, f"(2.36) {lam} k={k}")
    # the left side of 2.49 c is not a cycle count: smallest witness
    ok(((2,), 2, 2, Fraction(-1, 2)) in nonintegral, "2.49c at sigma=(12), k=m=2 is -1/2")
    print(f"  2.49 c left side negative or non-integral in {len(nonintegral)} cases; first {nonintegral[0]}")
    print(f"section 2: Ex. 2.49 a-c, (2.35)-(2.36), n <= {N}, k <= {K}, m <= {M}")


# ---------------------------------------------------------------- section 3
def section3(N=9, M=5):
    for n in range(0, N + 1):
        for lam in partitions(n):
            p = rep(lam)
            s = sig_counts(lam)
            for m in range(0, min(M, n) + 1):
                ind = ctype(induced_subsets(p, m))
                pred = cycle_counts_pm(s, m)
                for k in set(ind) | set(pred):
                    ok(pred.get(k, 0) == ind[k], f"p^[{m}] {lam} k={k}")
            # m-tuples, (2.33)
            for m in range(1, 4):
                if n ** m > 4000:
                    continue
                ind = ctype(induced_tuples(p, m))
                for k in range(1, max(ind) + 2 if ind else 2):
                    pr = Fraction(0)
                    for js in itertools.product(sorted(s), repeat=m):
                        L, prod = 1, 1
                        for j in js:
                            L = lcm(L, j)
                            prod *= j * s[j]
                        if L == k:
                            pr += Fraction(prod, k)
                    ok(pr == ind[k], f"(2.33) {lam} m={m} k={k}")
    print(f"section 3: cycle type of p^[m][sigma], n <= {N}, m <= {M}; (2.33) m <= 3, n^m <= 4000")


# ---------------------------------------------------------------- section 4
def section4(N=4):
    for n in range(0, N + 1):
        V = list(range(n))
        pairs = [frozenset(e) for e in itertools.combinations(V, 2)]
        arcs = [(a, b) for a in V for b in V if a != b]
        for lam in partitions(n):
            p = rep(lam)
            s = sig_counts(lam)
            # G_l: edge set on 2-subsets + loop set on vertices
            cnt = 0
            for E in range(1 << len(pairs)):
                es = {pairs[i] for i in range(len(pairs)) if E >> i & 1}
                if {frozenset(p[x] for x in e) for e in es} == es:
                    cnt += 1
            loops = 2 ** sum(s.values())
            ok(cnt == fix_G(s), f"fix G {lam}")
            ok(cnt * loops == fix_Gl(s), f"fix G_l {lam}")
            cnt = 0
            for E in range(1 << len(arcs)):
                es = {arcs[i] for i in range(len(arcs)) if E >> i & 1}
                if {(p[a], p[b]) for a, b in es} == es:
                    cnt += 1
            ok(cnt == fix_Dw(s), f"fix D_w {lam}")
            ok(cnt * loops == fix_D(s), f"fix D {lam}")
    print(f"section 4: fix G, G_l, D, D_w against explicit relations, n <= {N}")


# ---------------------------------------------------------------- section 5
def orbits(n, items, act):
    """Number of S_n-orbits on subsets of `items`, by canonical forms."""
    perms = list(itertools.permutations(range(n)))
    imgs = [[items.index(act(p, x)) for x in items] for p in perms]
    seen = set()
    count = 0
    for mask in range(1 << len(items)):
        if mask in seen:
            continue
        count += 1
        for im in imgs:
            m2 = 0
            for i in range(len(items)):
                if mask >> i & 1:
                    m2 |= 1 << im[i]
            seen.add(m2)
    return count


def section5(N=10):
    series = {name: type_series(f, N) for name, f in
              [("G", fix_G), ("G_l", fix_Gl), ("D", fix_D), ("D_w", fix_Dw),
               ("H3", lambda s: fix_hyper(s, 3))]}
    p59 = [1, 1, 2, 4, 11, 34, 156, 1044, 12346, 274668]
    ok(series["G"][:10] == p59, "G~ against bll-2013 p. 59")
    # labelled counts: coefficient of x1^n/n! is |F[n]|
    for name, f, lab in [("G", fix_G, lambda n: 2 ** comb(n, 2)),
                         ("G_l", fix_Gl, lambda n: 2 ** comb(n + 1, 2)),
                         ("D", fix_D, lambda n: 2 ** (n * n)),
                         ("D_w", fix_Dw, lambda n: 2 ** (n * n - n)),
                         ("H3", lambda s: fix_hyper(s, 3), lambda n: 2 ** comb(n, 3))]:
        Z = Z_series(f, 8)
        for n in range(0, 9):
            c = Z.get(tuple([1] * n), Fraction(0))
            ok(c * factorial(n) == lab(n), f"labelled {name} n={n}")
    # brute-force unlabelled counts
    act_pair = lambda p, e: frozenset(p[x] for x in e)
    act_arc = lambda p, a: (p[a[0]], p[a[1]])
    brute = {"G": 6, "G_l": 5, "D": 3, "D_w": 4, "H3": 5}
    for n in range(0, brute["G"] + 1):
        items = [frozenset(e) for e in itertools.combinations(range(n), 2)]
        ok(orbits(n, items, act_pair) == series["G"][n], f"G~ brute n={n}")
    for n in range(0, brute["G_l"] + 1):
        items = [frozenset(e) for e in itertools.combinations_with_replacement(range(n), 2)]
        ok(orbits(n, items, act_pair) == series["G_l"][n], f"G_l~ brute n={n}")
    for n in range(0, brute["D"] + 1):
        items = [(a, b) for a in range(n) for b in range(n)]
        ok(orbits(n, items, act_arc) == series["D"][n], f"D~ brute n={n}")
    for n in range(0, brute["D_w"] + 1):
        items = [(a, b) for a in range(n) for b in range(n) if a != b]
        ok(orbits(n, items, act_arc) == series["D_w"][n], f"D_w~ brute n={n}")
    for n in range(0, brute["H3"] + 1):
        items = [frozenset(e) for e in itertools.combinations(range(n), 3)]
        ok(orbits(n, items, act_pair) == series["H3"][n], f"H3~ brute n={n}")
    # relations G_l = p x G and D = p x D_w at the level of Z: fix multiplies
    for lam_n in range(0, 9):
        for lam in partitions(lam_n):
            s = Counter(lam)
            ok(fix_Gl(s) == 2 ** sum(s.values()) * fix_G(s), f"Gl=pxG {lam}")
            ok(fix_D(s) == 2 ** sum(s.values()) * fix_Dw(s), f"D=pxDw {lam}")
    for name in series:
        print(f"  {name}~(x) to x^{N}: {series[name]}")
    print(f"section 5: series to x^{N}; brute-force orbits {brute}; labelled n <= 8")
    return series


# ---------------------------------------------------------------- section 6
def section6(N=7):
    detected = Counter()
    for n in range(0, N + 1):
        for lam in partitions(n):
            s, p = sig_counts(lam), rep(lam)
            ind = ctype(induced_subsets(p, 2))
            for k in range(1, n * n + 2):
                base = formula_pair(s, k)
                if base - s[2 * k] != ind[k]:
                    detected["drop sigma_2k (antipodal pairs)"] += 1
                if base - ((k - 1) // 2) * s[k] + (k // 2) * s[k] != ind[k]:
                    detected["floor(k/2) for floor((k-1)/2)"] += 1
                wrong = base + Fraction(k * s[k], 2)  # forget the diagonal
                if wrong != ind[k]:
                    detected["ordered sum without diagonal correction"] += 1
            pw = {d: ctype(dict(enumerate(power(p, d)))) for d in range(1, 13)}
            for k in range(1, 13):
                for m in range(1, 4):
                    wrong_b = sum(d * s[d * m] for d in range(1, k + 1) if k % d == 0)
                    if wrong_b != pw[k][m]:
                        detected["2.49b without coprimality"] += 1
    for name in ["drop sigma_2k (antipodal pairs)", "floor(k/2) for floor((k-1)/2)",
                 "ordered sum without diagonal correction", "2.49b without coprimality"]:
        ok(detected[name] > 0, f"mutation undetected: {name}")
        print(f"  mutation '{name}': detected in {detected[name]} cases")
    print(f"section 6: mutations, n <= {N}")


if __name__ == "__main__":
    section1()
    section2()
    section3()
    section4()
    section5()
    section6()
    print(f"{CHECKS} checks, {FAILS} failures")
    sys.exit(1 if FAILS else 0)
