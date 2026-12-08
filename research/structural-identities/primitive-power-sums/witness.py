#!/usr/bin/env python3
"""Witness for library/laws/primitive-power-sums.md (standard library only).

Imports, unmodified, research/structural-identities/addition-law-logarithms/witness.py (and through it
cut-law-logarithm and two-sort-cut-law: subgroups and tables of marks of S_k, E and E^-1 on virtual species,
integer lattices, the additive b-laws as integer matrices).

  W1  Newton coefficients c_lambda = (-1)^(l-1) N (l-1)! / prod m_i! are integers (N <= 14) and
      sum_lambda c_lambda h_lambda = p_N in the power sums (N <= 10)
  W2  P_N = sum_lambda c_lambda E_lambda (N <= NMAX): marks N at transitive classes, 0 at intransitive;
      additive b = 0 law; cycle index p_N; one orbit
  W3  k * 1_trans is a virtual S_N-set iff N | k (k <= 2N, N <= NMAX)
  W4  for b in {1, -1, 2, -2, 3}: G o lambda_b, G running over a basis of T_k (k <= N), lies in A_N(b);
      at b = +-1 these generate A_N(b); otherwise their index in A_N(b) is prod_k |b|^t(k)
  M   mutations

Usage: python3 witness.py [NMAX]   (default 5; W4 to degree 5 at b = +-1, 4 otherwise)
"""
import importlib.util
import itertools
import math
import os
import sys
import time
from fractions import Fraction

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 5
HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, rel, argv):
    path = os.path.join(HERE, "..", rel, "witness.py")
    saved = sys.argv
    sys.argv = [path] + argv
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    sys.argv = saved
    return mod


al = _load("addlawlog", "addition-law-logarithms", [str(NMAX)])
cll, w, fg = al.cll, al.w, al.fg
sym, Species = w.sym, w.Species

FAIL = []
NCHECK = [0]


def check(cond, msg):
    NCHECK[0] += 1
    if not cond:
        FAIL.append(msg)
        print("FAIL", msg)


# ------------------------------------------------------------------ partitions and symmetric functions

def partitions(n, mx=None):
    if mx is None:
        mx = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, mx), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def mult(lam):
    out = {}
    for x in lam:
        out[x] = out.get(x, 0) + 1
    return out


def newton_coef(lam, sign=True):
    """N (l-1)! / prod m_i! with sign (-1)^(l-1): the coefficient of h_lambda in p_N, as a Fraction."""
    N, l = sum(lam), len(lam)
    den = 1
    for m in mult(lam).values():
        den *= math.factorial(m)
    c = Fraction(N * math.factorial(l - 1), den)
    return (-1) ** (l - 1) * c if sign else c


def zee(mu):
    z = 1
    for k, m in mult(mu).items():
        z *= k ** m * math.factorial(m)
    return z


def h_in_p(n):
    """h_n = sum_{mu |- n} p_mu / z_mu, as {mu: coefficient}."""
    return {mu: Fraction(1, zee(mu)) for mu in partitions(n)}


def poly_mul(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(sorted(ka + kb, reverse=True))
            out[k] = out.get(k, 0) + va * vb
    return {k: v for k, v in out.items() if v}


def h_lambda_in_p(lam):
    out = {(): Fraction(1)}
    for part in lam:
        out = poly_mul(out, h_in_p(part))
    return out


# ------------------------------------------------------------------ species built from marks

def E_k(N):
    """E restricted to degree k, as Species dictionaries per degree, for products."""
    return {k: Species({j: [1 if j == k else 0 for _ in sym(j).reps] for j in range(N + 1)}) for k in range(N + 1)}


def P_species(N, sign=True):
    """P_N = sum_lambda c_lambda E_lambda as marks of S_N (degree N only)."""
    Es = E_k(N)
    tot = [Fraction(0)] * len(sym(N).reps)
    for lam in partitions(N):
        prod = Species({j: [1 if j == 0 else 0 for _ in sym(j).reps] for j in range(N + 1)})
        for part in lam:
            prod = w.product(prod, Es[part], N)
        c = newton_coef(lam, sign)
        tot = [t + c * x for t, x in zip(tot, prod.marks[N])]
    return tot


def trans_indicator(N, k):
    S = sym(N)
    return [k if S.transitive[j] else 0 for j in range(len(S.reps))]


# ------------------------------------------------------------------ composition G o lambda by marks

SPK = {}


def partitions_of_set(n):
    if n not in SPK:
        SPK[n] = [frozenset(p) for p in cll.set_partitions(range(n))]
    return SPK[n]


def comp_mark(Gk, k, lam_sp, K, n):
    """Mark at K <= S_n of (G_k o lam)_n for G_k of degree k (marks list over S_k classes) and genuine lam."""
    tot = 0
    for p in partitions_of_set(n):
        if len(p) != k:
            continue
        if any(frozenset(frozenset(g[x] for x in B) for B in p) != p for g in K):
            continue
        blocks = sorted(p, key=lambda B: min(B))
        pos = {B: i for i, B in enumerate(blocks)}
        Kbar = frozenset(tuple(pos[frozenset(g[x] for x in B)] for B in blocks) for g in K)
        gm = Gk[sym(k).cls(Kbar)]
        if gm == 0:
            continue
        prod = gm
        left = set(blocks)
        while left and prod:
            B = left.pop()
            orb = {frozenset(g[x] for x in B) for g in K}
            left -= orb
            stab = frozenset(g for g in K if frozenset(g[x] for x in B) == B)
            prod *= lam_sp.mark(stab, B)
        tot += prod
    return tot


def split_genuine(F, N):
    """F = Fp - Fm with Fp, Fm genuine (degrees 1..N), via coefficients on transitive S_k-sets."""
    pos, neg = {0: [0]}, {0: [0]}
    for k in range(1, N + 1):
        c = cll.coeffs_of(k, F.marks[k])
        assert all(x.denominator == 1 for x in c)
        pos[k] = cll.marks_of(k, [max(int(x), 0) for x in c])
        neg[k] = cll.marks_of(k, [max(-int(x), 0) for x in c])
    return Species(pos), Species(neg)


def compose_primitive(Gk, k, lam, N):
    """G_k o lam for G_k in T_k and virtual lam (lam(0) = 0): G o lam+ - G o lam- (record Lemma 3.1)."""
    lp, lm = split_genuine(lam, N)
    out = {0: [0]}
    for n in range(1, N + 1):
        out[n] = [comp_mark(Gk, k, lp, K, n) - comp_mark(Gk, k, lm, K, n) for K in sym(n).reps]
    return Species(out)


def lambda_b(b, N):
    sols = al.known_solutions(b, N)
    key = f"(1+{b}X)^1" if b > 0 else f"L({-b}X)"
    return cll.E_inv(sols[key], N)


# ------------------------------------------------------------------ main

def main():
    t0 = time.time()

    # W1
    for N in range(1, 15):
        ok = all(newton_coef(l).denominator == 1 for l in partitions(N))
        check(ok, f"W1 integral Newton coefficients N={N}")
    for N in range(1, 11):
        acc = {}
        for lam in partitions(N):
            c = newton_coef(lam)
            for mu, v in h_lambda_in_p(lam).items():
                acc[mu] = acc.get(mu, 0) + c * v
        acc = {k: v for k, v in acc.items() if v}
        check(acc == {(N,): 1}, f"W1 sum c_lambda h_lambda = p_N, N={N}")
    print(f"W1 done ({time.time() - t0:.1f}s)")

    # W2, W3
    Tbasis = {}
    for N in range(1, NMAX + 1):
        S = sym(N)
        P = P_species(N)
        check(P == trans_indicator(N, N), f"W2 marks of P_{N}: N at transitive, 0 at intransitive")
        check(cll.is_virtual(N, P), f"W2 P_{N} virtual")
        rows, offs, tot = al.law_rows_b(N, 0)
        F = Species({0: [0], **{k: (P if k == N else [0] * len(sym(k).reps)) for k in range(1, N + 1)}})
        v = cll.vec_of(F, N, offs, tot)
        check(not any(cll.matvec(rows, v)), f"W2 P_{N} solves the additive b = 0 law")
        a = cll.a_seq(F, N)
        check(list(a) == [0] * (N - 1) + [1], f"W2 cycle index of P_{N} is p_{N}")
        check(cll.orbit_count(N, P) == 1, f"W2 P_{N} has one orbit")
        for k in range(1, 2 * N + 1):
            check(cll.is_virtual(N, trans_indicator(N, k)) == (k % N == 0), f"W3 k*1_trans virtual iff N | k (N={N}, k={k})")
        # M1: sign dropped
        if N >= 2:
            check(P_species(N, sign=False) != trans_indicator(N, N), f"M1 unsigned P_{N} detected")
        # M3: mark 1 at the N-cycle class only
        if N >= 2:
            cyc = closure_cycle(N)
            m3 = [N if S.transitive[j] else 0 for j in range(len(S.reps))]
            m3[S.cls(cyc)] = 1
            check(not cll.is_virtual(N, m3), f"M3 mark 1 at C_{N} detected")
        # a Z-basis of T_N: integer kernel of the intransitive mark conditions in coefficient coordinates
        nc = len(S.reps)
        rowsT = [[S.mark[i][j] for i in range(nc)] for j in range(nc) if not S.transitive[j]]
        Tbasis[N] = cll.int_kernel(rowsT, nc) if rowsT else [[1]]
        check(len(Tbasis[N]) == sum(S.transitive), f"W2 rank T_{N} = t({N})")
    print(f"W2, W3 done ({time.time() - t0:.1f}s)")

    # W4
    for b in (1, -1, 2, -2, 3):
        N = min(NMAX, 5) if b in (1, -1) else min(NMAX, 4)
        lam = lambda_b(b, N)
        check(lam.marks[1] == [abs(b)], f"W4 b={b} lambda_1 = |b| X")
        rows, offs, tot = al.law_rows_b(N, b)
        check(not any(cll.matvec(rows, cll.vec_of(lam, N, offs, tot))), f"W4 b={b} lambda_b solves the law")
        gens = []
        for k in range(1, N + 1):
            for cv in Tbasis[k]:
                Gk = cll.marks_of(k, cv)
                C = compose_primitive(Gk, k, lam, N)
                v = cll.vec_of(C, N, offs, tot)
                check(not any(cll.matvec(rows, v)), f"W4 b={b} G o lambda solves the law (k={k})")
                check(all(x == abs(b) * y for x, y in zip(C.marks[k], Gk)) and all(not any(C.marks[j]) for j in range(1, k)),
                      f"W4 b={b} leading part |b| G (k={k})")
                gens.append(v)
        A = cll.int_kernel(rows, tot)
        idx = cll.lattice_index(gens, A)
        pred = 1
        for k in range(1, N + 1):
            pred *= abs(b) ** sum(sym(k).transitive)
        check(idx == pred, f"W4 b={b} index of the parametrisation in A_{N}(b) is {pred} (got {idx})")
        print(f"W4 b={b} N={N}: rank A {len(A)}, generators {len(gens)}, index {idx}, predicted {pred} ({time.time() - t0:.1f}s)")
        # M2: lambda + X^2 is not a solution; composing it must break the law for some generator
        if b in (1, -1):
            bad = Species({j: list(lam.marks[j]) for j in range(N + 1)})
            bad.marks[2] = [x + y for x, y in zip(bad.marks[2], cll.marks_of(2, [1, 0]))]
            Gk = cll.marks_of(1, Tbasis[1][0])
            C = compose_primitive(Gk, 1, bad, N)
            check(any(cll.matvec(rows, cll.vec_of(C, N, offs, tot))), f"M2 b={b} perturbed lambda detected")

    print(f"{NCHECK[0]} checks, {len(FAIL)} failures, {time.time() - t0:.1f}s")
    return 1 if FAIL else 0


def closure_cycle(N):
    return w.closure([tuple((i + 1) % N for i in range(N))], N)


if __name__ == "__main__":
    sys.exit(main())
