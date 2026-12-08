#!/usr/bin/env python3
"""Cycle index and type series of graph-like species: bll-2013 Ex. 2.52.

Every species here is a functorial composite p [] Q (Proposition 2.46,
bll-2013 p. 58): fix (p [] Q)[sigma] = 2^{c(Q[sigma])}, with c the number of
cycles.  The cycle type of Q[sigma] is computed from the cycle type of sigma
alone, by the induced cycle arithmetic of library/laws/induced-cycle-arithmetic.md:

  G    = p [] p^[2]               simple graphs
  G_l  = p [] (p^[2] + p^[1])     graphs with at most one loop per vertex
  D    = p [] (E. x E.)           directed graphs (loops allowed)
  D_w  = p [] (X^2 E)             directed graphs without loops
  H_m  = p [] p^[m]               m-uniform hypergraphs

A cycle type is a Counter {cycle length: number of cycles}.  Usage:

  python3 cycle_index.py [N]      print the type series of each species to x^N
                                  and the cycle index of G to degree min(N, 5)
"""
import sys
from collections import Counter
from fractions import Fraction
from math import factorial, gcd


def partitions(n, largest=None):
    """Partitions of n as non-increasing lists."""
    if largest is None:
        largest = n
    if n == 0:
        yield []
        return
    for first in range(min(n, largest), 0, -1):
        for rest in partitions(n - first, first):
            yield [first] + rest


def z_lambda(lam):
    """|centraliser| of a permutation of cycle type lam: prod i^{s_i} s_i!."""
    out = 1
    for i, s in Counter(lam).items():
        out *= i ** s * factorial(s)
    return out


def mobius(n):
    out, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            out = -out
        p += 1
    return -out if n > 1 else out


def power_type(s, d):
    """Cycle type of sigma^d: an i-cycle splits into gcd(i, d) cycles of
    length i / gcd(i, d) (the content of bll-2013 Ex. 2.49 b)."""
    out = Counter()
    for i, c in s.items():
        if c:
            g = gcd(i, d)
            out[i // g] += g * c
    return out


def lcm_all(xs):
    L = 1
    for x in xs:
        L = L * x // gcd(L, x)
    return L


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def fix_subsets(t, m):
    """fix p^[m][tau] = [u^m] prod_i (1 + u^i)^{tau_i}: a fixed m-subset is a
    union of whole cycles of tau."""
    poly = [1] + [0] * m
    for i, c in t.items():
        for _ in range(c):
            for e in range(m, i - 1, -1):
                poly[e] += poly[e - i]
    return poly[m]


def cycle_counts_pm(s, m):
    """Cycle type of p^[m][sigma] from the cycle type of sigma: Proposition
    2.42 (bll-2013 p. 56) with fix p^[m][sigma^d] read off power_type."""
    out = {}
    L = lcm_all([i for i, c in s.items() if c])
    for k in divisors(L):
        tot = sum(mobius(k // d) * fix_subsets(power_type(s, d), m)
                  for d in divisors(k))
        assert tot % k == 0
        if tot:
            out[k] = tot // k
    return out


def c_pairs(s):
    """Number of cycles of p^[2][sigma] (record Theorem 1, summed over k)."""
    tot = 0
    items = [(i, c) for i, c in s.items() if c]
    for a, (i, ci) in enumerate(items):
        tot += i * ci * (ci - 1) // 2 + ci * (i // 2)
        for j, cj in items[a + 1:]:
            tot += gcd(i, j) * ci * cj
    return tot


def c_square(s):
    """Number of cycles of (E. x E.)[sigma] = sigma x sigma on U x U."""
    return sum(gcd(i, j) * ci * cj for i, ci in s.items() for j, cj in s.items())


def c_sigma(s):
    return sum(s.values())


def fix_G(s):
    return 2 ** c_pairs(s)


def fix_Gl(s):
    return 2 ** (c_pairs(s) + c_sigma(s))


def fix_D(s):
    return 2 ** c_square(s)


def fix_Dw(s):
    return 2 ** (c_square(s) - c_sigma(s))


def fix_hyper(s, m):
    return 2 ** sum(cycle_counts_pm(s, m).values())


def Z_series(fix, N):
    """Cycle index truncated at degree N: {partition (non-increasing tuple):
    coefficient of p_lambda = x_{l1} x_{l2} ...}."""
    return {tuple(lam): Fraction(fix(Counter(lam)), z_lambda(lam))
            for n in range(N + 1) for lam in partitions(n)}


def type_series(fix, N):
    """Coefficients of F~(x) = Z_F(x, x^2, x^3, ...), degrees 0..N."""
    out = []
    for n in range(N + 1):
        tot = sum(Fraction(fix(Counter(lam)), z_lambda(lam)) for lam in partitions(n))
        assert tot.denominator == 1
        out.append(int(tot))
    return out


SPECIES = [("G", fix_G), ("G_l", fix_Gl), ("D", fix_D), ("D_w", fix_Dw),
           ("H_3", lambda s: fix_hyper(s, 3))]


def show_Z(Z, N):
    terms = []
    for lam, c in Z.items():
        if len(lam) and sum(lam) <= N or not lam:
            mono = "".join(f"x{i}" + (f"^{e}" if e > 1 else "")
                           for i, e in sorted(Counter(lam).items())) or "1"
            terms.append(f"{c}*{mono}")
    return " + ".join(terms)


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    for name, f in SPECIES:
        print(f"{name}~(x) = {type_series(f, N)}")
    print("Z_G to degree", min(N, 5), "=", show_Z(Z_series(fix_G, min(N, 5)), min(N, 5)))
