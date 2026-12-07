"""Finite witness for the second reading of library/laws/sum-and-product.md.

Checks (finite evidence only; the general statements are proved by hand in
the record, §7):

  p1  partial products of cycle index series of multiplicable families stabilise
      degree by degree at the series of the product (S = prod S^<k>,
      L = prod (1 + X^(2^i)), prod_n (1 + E_n + E_n^2 + ...), and three
      zero-product families that converge to 0);
  p2  for non-multiplicable families the labelled counts of the partial
      products do not stabilise (they grow with every added bad index);
  p3  the type series of the Ex. 2.11 product is the partition generating
      function, and its labelled counts are 1, 1, 3, 10, 47, 246, 1602;
  m   mutations: a wrong target series and a non-stabilising family are caught.

Run: python3 -I witness.py   (about a second; prints check counts).
"""
from fractions import Fraction as Fr
from itertools import permutations
from math import factorial
import sys

D = 6  # weighted degree bound: monomials x1^n1 x2^n2 ... with sum k n_k <= D

CHECKS = 0
FAILS = 0


def check(cond, label):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print("FAIL", label)


def wdeg(m):
    return sum((k + 1) * e for k, e in enumerate(m))


def zero_mono():
    return tuple([0] * D)


def mono(k, e=1):
    """x_k^e as an exponent tuple (k >= 1)."""
    m = [0] * D
    m[k - 1] = e
    return tuple(m)


def mul(a, b):
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            m = tuple(x + y for x, y in zip(ma, mb))
            if wdeg(m) <= D:
                out[m] = out.get(m, 0) + ca * cb
    return {m: c for m, c in out.items() if c != 0}


def add(a, b):
    out = dict(a)
    for m, c in b.items():
        out[m] = out.get(m, 0) + c
    return {m: c for m, c in out.items() if c != 0}


def const(c):
    return {zero_mono(): Fr(c)} if c else {}


def geom(a):
    """1/(1 - a) for a with zero constant term, truncated."""
    assert zero_mono() not in a
    out, p = const(1), const(1)
    for _ in range(D):
        p = mul(p, a)
        out = add(out, p)
    return out


def aut(m):
    r = 1
    for k, e in enumerate(m, start=1):
        r *= k ** e * factorial(e)
    return r


def cycle_type(perm):
    n = len(perm)
    seen, t = [False] * n, [0] * D
    for i in range(n):
        if not seen[i]:
            j, L = i, 0
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                L += 1
            t[L - 1] += 1
    return tuple(t)


def rep_perm(t):
    """A permutation of [n] with cycle type t."""
    perm, x = [], 0
    for k, e in enumerate(t, start=1):
        for _ in range(e):
            block = list(range(x, x + k))
            perm += block[1:] + block[:1]
            x += k
    return perm


def types_upto(n):
    out = []

    def rec(k, rest, cur):
        if k > n:
            if rest == 0:
                out.append(tuple(cur + [0] * (D - len(cur))))
            return
        for e in range(rest // k + 1):
            rec(k + 1, rest - k * e, cur + [e])

    rec(1, n, [])
    return out


# --- species S^<k> by enumeration (permutations all of whose cycles have length k)
def Z_Sk(k):
    Z = {}
    for n in range(D + 1):
        structs = [p for p in permutations(range(n))
                   if all(c == 0 for j, c in enumerate(cycle_type(p), 1) if j != k)]
        for t in types_upto(n):
            s = rep_perm(t)
            sinv = [0] * n
            for i, v in enumerate(s):
                sinv[v] = i
            # transport by conjugation: pi -> s pi s^-1
            fix = sum(1 for p in structs
                      if tuple(s[p[sinv[i]]] for i in range(n)) == p)
            if fix:
                Z[t] = Z.get(t, 0) + Fr(fix, aut(t))
    return Z


def Z_E(n):
    """Cycle index of E_n: sum over types of size n of monomial/aut."""
    return {t: Fr(1, aut(t)) for t in types_upto(n)}


Z_X = {mono(1): Fr(1)}


def partial(Zs):
    out = const(1)
    for z in Zs:
        out = mul(out, z)
    return out


def stabilises_to(family, target, M, extra=8, label=""):
    """Partial products over 1..m equal target for every m in [M, M + extra]."""
    for m in range(M, M + extra + 1):
        check(partial(family(i) for i in range(1, m + 1)) == target,
              f"{label} m={m}")


def labelled(Z, n):
    return Z.get(mono(1, n) if n else zero_mono(), 0) * factorial(n)


# p1: multiplicable families stabilise at the series of the product
Z_S = partial(geom({mono(k): Fr(1)}) for k in range(1, D + 1))  # prod 1/(1-x_k)
cache = {}


def fam_Sk(k):
    if k > D:
        return const(1)  # S^<k> restricted to degree <= D is 1 for k > D
    if k not in cache:
        cache[k] = Z_Sk(k)
    return cache[k]


stabilises_to(fam_Sk, Z_S, D, label="p1:S")

Z_L = geom(Z_X)


def fam_bin(i):
    e = 2 ** (i - 1)
    return add(const(1), {mono(1, e): Fr(1)}) if e <= D else const(1)


stabilises_to(fam_bin, Z_L, 3, label="p1:L")


def fam_bal_like(n):
    return geom(Z_E(n)) if n <= D else const(1)


Z_P = partial(fam_bal_like(n) for n in range(1, D + 1))
stabilises_to(fam_bal_like, Z_P, D, label="p1:Ex2.11")

# zero-product families: partial products converge to 0 within degree D
stabilises_to(lambda i: Z_X, {}, D + 1, label="p1:X all i")
stabilises_to(lambda i: Z_X if i % 2 else add(const(1), Z_X), {}, 2 * D + 1,
              label="p1:X odd, 1+X even")
stabilises_to(lambda i: {} if i == 1 else const(2), {}, 1, label="p1:0 then 2")

# p2: non-multiplicable families: labelled counts grow with each added index
for name, fam, n in [("1+X all i", lambda i: add(const(1), Z_X), 1),
                     ("2 all i", lambda i: const(2), 0),
                     ("X then 2", lambda i: Z_X if i == 1 else const(2), 1),
                     ("X then 1+X^2", lambda i: Z_X if i == 1 else
                      add(const(1), {mono(1, 2): Fr(1)}), 3)]:
    counts = [labelled(partial(fam(i) for i in range(1, m + 1)), n)
              for m in range(1, 12)]
    check(all(b > a for a, b in zip(counts[1:], counts[2:])),
          f"p2:{name} {counts}")

# p3: Ex. 2.11 product: labelled counts and type series
check([labelled(Z_P, n) for n in range(D + 1)] == [1, 1, 3, 10, 47, 246, 1602],
      "p3:labelled")
tilde = [0] * (D + 1)
for m, c in Z_P.items():
    tilde[wdeg(m)] += c
check(tilde == [1, 1, 2, 3, 5, 7, 11], f"p3:types {tilde}")  # partition numbers
check(labelled(Z_S, 5) == 120, "p3:S labelled")
z2 = fam_Sk(2)
check({m: c for m, c in z2.items() if wdeg(m) == 2} == {mono(1, 2): Fr(1, 2), mono(2): Fr(1, 2)},
      "p3:Z_S<2> degree 2 is x1^2/2 + x2/2")

# m: mutations must be caught (each check passes only if the mutant is rejected)
bad = dict(Z_S)
bad[mono(1, 2)] += 1
for m in range(D, D + 3):
    check(partial(fam_Sk(i) for i in range(1, m + 1)) != bad,
          f"m:wrong target rejected m={m}")
counts = [labelled(partial(add(const(1), Z_X) for _ in range(m)), 1)
          for m in range(1, 6)]
check(len(set(counts)) > 1, "m:divergent family detected as non-stabilising")

print(f"{CHECKS} checks, {FAILS} failures")
sys.exit(1 if FAILS else 0)
