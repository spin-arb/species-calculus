"""Witness for library/laws/multiplicative-species.md.

python3 research/structural-identities/multiplicative-species/witness.py
Pure Python 3, no third-party packages.  Prints one line per check group and a
final tally; exits non-zero on any failure or undetected mutation.
"""
import sys, time, cmath
from fractions import Fraction
from itertools import combinations
from math import factorial, prod, comb
from groups import sym, Sym, restrict
from symfun import (partitions, F_P, power_sums, totally_positive_polys, poly_mul,
                    poly_tensor, is_reducible, name, R, Rmatrix, solve)
import search

CHECKS = 0
FAILS = []


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(msg)


def is_prime(p):
    return p >= 2 and all(p % d for d in range(2, int(p ** 0.5) + 1))


# ---------------------------------------------------------------- W1
def admissible(perms, n, allow=lambda size, k: size == factorial(k) or (size == k and is_prime(k) and k % 2 == 1),
               direct=True):
    """perms: a permutation group (set of tuples on range(n)).  True iff it is the
    direct product of its restrictions to its orbits and each restriction is a
    full symmetric group or a regular cyclic group of odd prime order."""
    # orbits
    parent = list(range(n))
    def find(i):
        while parent[i] != i:
            i = parent[i]
        return i
    for p in perms:
        for i in range(n):
            a, b = find(i), find(p[i])
            if a != b:
                parent[a] = b
    orbs = {}
    for i in range(n):
        orbs.setdefault(find(i), []).append(i)
    sizes = []
    for O in orbs.values():
        res = {tuple(p[x] for x in O) for p in perms}
        if not allow(len(res), len(O)):
            return False
        sizes.append(len(res))
    return prod(sizes) == len(perms) if direct else True


def lemma_holds(G, n, allow=None, direct=True):
    """G transitive.  Returns True iff every proper nonempty setwise stabiliser is
    admissible."""
    kw = {"direct": direct} if allow is None else {"allow": allow, "direct": direct}
    for r in range(1, n):
        for A in combinations(range(n), r):
            As = set(A)
            stab = [p for p in G if {p[x] for x in A} == As]
            if not admissible(stab, n, **kw):
                return False
    return True


def W1():
    t = time.time()
    passing = {}
    for n in range(1, 7):
        s = sym(n)
        for h in range(len(s.reps)):
            if not s.transitive[h]:
                continue
            G = [s.elts[x] for x in s.members(s.reps[h])]
            if lemma_holds(G, n):
                passing.setdefault(n, []).append(len(G))
    # n = 7: every transitive subgroup has order divisible by 7, so contains a
    # 7-cycle, and up to conjugacy contains c = (0 1 2 3 4 5 6).  Enumerate all
    # subgroups containing c by repeated joins with single elements.
    n = 7
    from itertools import permutations
    el = list(permutations(range(n)))
    def mul(p, q):
        return tuple(p[q[i]] for i in range(n))
    def closure(gens):
        S = {tuple(range(n))}
        todo = list(S)
        while todo:
            a = todo.pop()
            for g in gens:
                b = mul(a, g)
                if b not in S:
                    S.add(b)
                    todo.append(b)
                    if len(S) > 2520:   # only S_7 has order > 2520
                        return frozenset(el)
        return frozenset(S)
    c = (1, 2, 3, 4, 5, 6, 0)
    start = closure([c])
    found = {start: [c]}
    todo = [start]
    while todo:
        J = todo.pop()
        gens = found[J]
        seen_cosets = set()
        for x in el:
            if x in J:
                continue
            key = min(mul(x, j) for j in J) if len(J) <= 168 else None
            if key is not None:
                if key in seen_cosets:
                    continue
                seen_cosets.add(key)
            K = closure(gens + [x])
            if K not in found:
                found[K] = gens + [x]
                todo.append(K)
    n7 = []
    for G in found:
        if lemma_holds(list(G), 7):
            n7.append(len(G))
    passing[7] = sorted(set(n7))
    for n in range(1, 8):
        exp = sorted({factorial(n)} | ({n} if (is_prime(n) and n % 2) else set()))
        check(sorted(set(passing.get(n, []))) == exp, f"W1 lemma n={n}: {passing.get(n)} vs {exp}")
    print(f"W1 lemma (transitive, admissible set stabilisers => S_n or regular C_p), n <= 7: "
          f"passing orders {dict((k, sorted(set(v))) for k, v in passing.items())}; "
          f"{len(found)} subgroups of S_7 containing a 7-cycle; {time.time() - t:.1f}s")
    return passing


# ---------------------------------------------------------------- helpers
def young_class(n, lam):
    s = sym(n)
    gens, start = [], 0
    for k in lam:
        for i in range(start, start + k - 1):
            p = list(range(n))
            p[i], p[i + 1] = p[i + 1], p[i]
            gens.append(s.idx[tuple(p)])
        start += k
    return s.class_of_elements(gens)


def as_classes(e, n):
    mu = F_P(e, n)
    out = {}
    for lam, m in mu.items():
        if m:
            h = young_class(n, lam)
            out[h] = out.get(h, 0) + int(m)
    return out


# ---------------------------------------------------------------- W2
def W2():
    t = time.time()
    summary = {}
    for a, N in [(1, 6), (2, 6), (3, 6)]:
        res, counts = search.search(a, N)
        polys = totally_positive_polys(a)
        predicted = [[{0: 1}] + [as_classes(e, n) for n in range(1, N + 1)] for e in polys]
        check(len(res) == len(polys), f"W2 a={a}: {len(res)} truncations through degree {N}, {len(polys)} polynomials")
        for F in predicted:
            check(any(all(F[n] == G[n] for n in range(N + 1)) for G in res),
                  f"W2 a={a}: predicted F_P missing")
        summary[a] = (counts, [name(e) for e in polys])
    print(f"W2 exhaustive multiplicative truncations over all S_n-sets: "
          + "; ".join(f"a={a}: counts by degree {c}, survivors = F_P for P in {p}" for a, (c, p) in summary.items())
          + f"; {time.time() - t:.1f}s")


# ---------------------------------------------------------------- W3
def coproduct_ok(mu_by_n, Nmax):
    """F(X+Y) = F(X) F(Y) coefficientwise in the basis E_mu(X) E_nu(Y)."""
    from itertools import product as iprod
    ok = True
    for n in range(Nmax + 1):
        lhs = {}
        for lam, m in mu_by_n[n].items():
            if not m:
                continue
            for alpha in iprod(*[range(k + 1) for k in lam]):
                mu = tuple(sorted((x for x in alpha if x), reverse=True))
                nu = tuple(sorted((k - x for k, x in zip(lam, alpha) if k - x), reverse=True))
                lhs[(mu, nu)] = lhs.get((mu, nu), 0) + m
        for k in range(n + 1):
            for mu in partitions(k):
                for nu in partitions(n - k):
                    rhs = mu_by_n[k][mu] * mu_by_n[n - k][nu]
                    if lhs.get((mu, nu), 0) != rhs:
                        ok = False
    return ok


def durand_kerner(e):
    r = len(e) - 1
    coeffs = [(-1) ** i * c for i, c in enumerate(e)]
    def P(z):
        v = 0
        for c in coeffs:
            v = v * z + c
        return v
    zs = [(0.4 + 0.9j) ** i for i in range(r)]
    for _ in range(500):
        zs = [z - P(z) / prod(z - w for j, w in enumerate(zs) if j != i) for i, z in enumerate(zs)]
    return zs


def roots_with_multiplicity(e):
    """Numeric roots, repeated by multiplicity: Durand-Kerner on the successive
    squarefree parts P/gcd(P, P'), which have simple roots."""
    from symfun import to_dense, gcd, deriv, pdiv
    a = to_dense(e)
    roots = []
    while len(a) > 1:
        g = gcd(a, deriv(a)) if len(a) > 2 else [Fraction(1)]
        sf, _ = pdiv(a, g)
        ee = tuple(int((-1) ** i * c) for i, c in enumerate(sf))
        roots += durand_kerner(ee)
        a = g
    return roots


def m_numeric(lam, roots):
    from itertools import permutations
    r = len(roots)
    if len(lam) > r:
        return 0
    exps = list(lam) + [0] * (r - len(lam))
    return sum(prod(z ** k for z, k in zip(roots, ex)) for ex in set(permutations(exps)))


def W3():
    t = time.time()
    NMAX = 10
    polys = [e for a in range(0, 6) for e in totally_positive_polys(a)]
    for e in polys:
        mu = {n: F_P(e, n) for n in range(NMAX + 1)}
        a = power_sums(e, 1)[1] if len(e) > 1 else 0
        for n in range(NMAX + 1):
            vals = list(mu[n].values())
            check(all(v.denominator == 1 and v >= 0 for v in vals), f"W3 {name(e)} deg {n}: not in N")
            size = sum(v * factorial(n) // prod(factorial(k) for k in lam) for lam, v in mu[n].items())
            check(size == a ** n, f"W3 {name(e)} deg {n}: size {size} != {a}^{n}")
        check(coproduct_ok(mu, NMAX), f"W3 {name(e)}: F(X+Y) != F(X)F(Y)")
        # numeric roots: mu_lambda = m_lambda(roots), n <= 6
        roots = roots_with_multiplicity(e) if len(e) > 1 else []
        check(all(abs(z.imag) < 1e-7 and z.real > 0 for z in roots), f"W3 {name(e)}: roots {roots}")
        for n in range(1, 7):
            for lam, v in mu[n].items():
                check(abs(m_numeric(lam, roots) - float(v)) < 1e-6 * max(1, abs(float(v))),
                      f"W3 {name(e)} {lam}: numeric m_lambda")
        # explicit S_n-set, all subgroup classes, n <= 6: marks = product over orbits of p_|O|
        p = power_sums(e, 6)
        for n in range(1, 7):
            s = sym(n)
            cl = as_classes(e, n)
            for K in range(len(s.reps)):
                mk = sum(c * s.M[K][h] for h, c in cl.items())
                check(mk == prod(p[len(O)] for O in s.orbits[K]), f"W3 {name(e)} n={n} class {K}: marks")
    print(f"W3 F_P for all {len(polys)} totally positive P of trace <= 5: coefficients in N, |F_n| = a^n, "
          f"F(X+Y) = F(X)F(Y) to degree {NMAX}, mu = m_lambda(roots) numerically to degree 6, "
          f"orbit-product marks at every subgroup class to degree 6; {time.time() - t:.1f}s")
    return polys


# ---------------------------------------------------------------- W4
def W4(polys):
    t = time.time()
    small = [e for e in polys if 1 < len(e) and sum(1 for _ in e) <= 3 and power_sums(e, 1)[1] <= 3]
    D = 8
    for e in small:
        for f in small:
            # product <-> polynomial product
            g = poly_mul(e, f)
            for n in range(D + 1):
                A = {k: F_P(e, k) for k in range(n + 1)}
                B = {k: F_P(f, k) for k in range(n + 1)}
                prodF = {}
                for k in range(n + 1):
                    for l1, x in A[k].items():
                        for l2, y in B[n - k].items():
                            lam = tuple(sorted(l1 + l2, reverse=True))
                            prodF[lam] = prodF.get(lam, 0) + x * y
                G = F_P(g, n)
                check(all(prodF.get(l, 0) == G[l] for l in G), f"W4 product {name(e)}*{name(f)} deg {n}")
            # Cartesian product <-> root-product polynomial, on explicit S_n-sets (marks), n <= 6
            h = poly_tensor(e, f)
            for n in range(1, 7):
                s = sym(n)
                ca, cb, ch = as_classes(e, n), as_classes(f, n), as_classes(h, n)
                ma = search.marks_of(s, ca)
                mb = search.marks_of(s, cb)
                cart = search.solve_from_marks(s, [x * y for x, y in zip(ma, mb)])
                check(cart == ch, f"W4 Cartesian {name(e)} x {name(f)} deg {n}")
    # derivative F_P' = tr(P) F_P, type series 1 / prod(1 - alpha x), S_n-fixed points p_n
    for e in polys:
        a = power_sums(e, 1)[1] if len(e) > 1 else 0
        p = power_sums(e, D + 1)
        # h_n(alpha) via 1/(1 - e1 x + e2 x^2 - ...)
        r = len(e) - 1
        hser = [1]
        for n in range(1, D + 1):
            hser.append(sum((-1) ** (i - 1) * e[i] * hser[n - i] for i in range(1, min(n, r) + 1)))
        for n in range(D + 1):
            mu1 = F_P(e, n + 1)
            der = {}
            for lam, v in mu1.items():
                for i in range(len(lam)):
                    l2 = list(lam)
                    l2[i] -= 1
                    key = tuple(sorted((x for x in l2 if x), reverse=True))
                    der[key] = der.get(key, 0) + v
            mu = F_P(e, n)
            check(all(der.get(l, 0) == a * mu[l] for l in mu), f"W4 derivative {name(e)} deg {n}")
            check(sum(mu.values()) == hser[n], f"W4 type series {name(e)} deg {n}")
            if n >= 1:
                check(mu[(n,)] == p[n], f"W4 S_n-fixed points {name(e)} deg {n}")
    print(f"W4 operations: F_P.F_Q = F_PQ to degree {D} and F_P x F_Q = F_(P(x)Q) on explicit S_n-sets to degree 6 "
          f"for {len(small)}^2 pairs; F_P' = tr(P) F_P, types = [x^n] 1/prod(1 - alpha x), "
          f"S_n-fixed = p_n(alpha) to degree {D} for all {len(polys)}; {time.time() - t:.1f}s")


# ---------------------------------------------------------------- W5 mutations
def W5():
    detected = []
    # M1, M2: alphabets that are not totally positive give a negative coefficient
    for e, label in [((1, 1, -1), "x^2-x-1 (a negative root)"), ((1, 2, 2), "x^2-2x+2 (roots 1+-i)"),
                     ((1, 3, 3), "x^2-3x+3 (complex roots, trace 3)")]:
        bad = any(v < 0 for n in range(1, 9) for v in F_P(e, n).values())
        detected.append((label, bad))
    # M3: replace one E_2 X orbit of F_P (P = x^2-3x+1) in degree 3 by E_3 + C_3 (same size)
    s = sym(3)
    cl = as_classes((1, 3, 1), 3)
    h21 = young_class(3, (2, 1))
    h3 = young_class(3, (3,))
    c3 = next(h for h in range(len(s.reps)) if s.order[h] == 3)
    mut = dict(cl)
    mut[h21] -= 1
    mut[h3] = mut.get(h3, 0) + 1
    mut[c3] = mut.get(c3, 0) + 1
    p = power_sums((1, 3, 1), 3)
    marks = search.marks_of(s, mut)
    bad = any(marks[K] != prod(p[len(O)] for O in s.orbits[K]) for K in range(len(s.reps)))
    detected.append(("F_P degree 3 with E_2.X -> E_3 + C_3", bad))
    # M4: claiming F_P x F_Q = F_PQ (instead of the root-product polynomial)
    s = sym(4)
    e, f = (1, 2), (1, 3, 1)
    ma, mb = search.marks_of(s, as_classes(e, 4)), search.marks_of(s, as_classes(f, 4))
    cart = search.solve_from_marks(s, [x * y for x, y in zip(ma, mb)])
    detected.append(("Cartesian product read as polynomial product", cart != as_classes(poly_mul(e, f), 4)))
    # M5: lemma without the direct-product condition on setwise stabilisers: more groups pass
    s = sym(4)
    extra = [s.order[h] for h in range(len(s.reps)) if s.transitive[h]
             and lemma_holds([s.elts[x] for x in s.members(s.reps[h])], 4, direct=False)]
    detected.append(("lemma without the direct-product condition (n = 4)", sorted(extra) != [24]))
    # M6: the degree-3 C_3 truncation for a = 2 (2X, 2X^2, X^3 + C_3) is found at degree 3 and dies by degree 5
    res3, _ = search.search(2, 3)
    s3 = sym(3)
    has_c3 = any(c3 in F[3] for F in res3)
    res5, _ = search.search(2, 5)
    dies = not any(c3 in F[3] for F in res5)
    detected.append(("C_3 truncation present at degree 3 and dead by degree 5 (a = 2)", has_c3 and dies))
    for label, ok in detected:
        check(ok, f"W5 mutation not detected: {label}")
    print(f"W5 mutations detected: {sum(ok for _, ok in detected)} of {len(detected)}: " + "; ".join(l for l, _ in detected))


# ---------------------------------------------------------------- W6 counts
def W6():
    t = time.time()
    A = 6
    allp = {a: totally_positive_polys(a) for a in range(A + 1)}
    irr = {}
    for a in range(1, A + 1):
        smaller = [g for b in range(1, a + 1) for g in allp[b]]
        irr[a] = [e for e in allp[a] if not is_reducible(e, [g for g in smaller if len(g) < len(e)])]
    # Euler transform of irreducible counts = all counts (unique factorisation in Z[x])
    # multiset count via generating function prod_d (1 - x^d)^(-i_d)
    ser = [1] + [0] * A
    for d in range(1, A + 1):
        for _ in range(len(irr[d])):
            for n in range(d, A + 1):
                ser[n] += ser[n - d]
    counts = [len(allp[a]) for a in range(A + 1)]
    check(ser == counts, f"W6 Euler transform {ser} vs {counts}")
    ratio = min((Fraction(a, len(e) - 1), name(e)) for a in irr for e in irr[a] if e != (1, 1))
    check(ratio == (Fraction(3, 2), "x^2-3x+1"), f"W6 least trace/degree {ratio}")
    print(f"W6 multiplicative species with |F[1]| = a, a = 0..{A}: {counts}; irreducible P by trace 1..{A}: "
          f"{[len(irr[a]) for a in range(1, A + 1)]} (Euler transform agrees); least trace/degree among "
          f"irreducible P != x-1: {ratio[0]} at {ratio[1]}; {time.time() - t:.1f}s")


if __name__ == "__main__":
    t0 = time.time()
    W1()
    W2()
    polys = W3()
    W4(polys)
    W5()
    W6()
    print(f"total: {CHECKS} checks, {len(FAILS)} failures, {time.time() - t0:.1f}s")
    for f in FAILS[:20]:
        print("FAIL", f)
    sys.exit(1 if FAILS else 0)
