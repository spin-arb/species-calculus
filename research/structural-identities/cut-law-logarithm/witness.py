#!/usr/bin/env python3
"""Witness for library/laws/cut-law-logarithm.md (standard library only).

Imports, unmodified, the earlier witness research/structural-identities/two-sort-cut-law/witness.py
(subgroups and tables of marks of S_k, right-hand sides of the cut laws, the genuine census).

  W1  E and E^{-1} on virtual one-sort species, by marks
  W2  genuine multiplicative solutions G: E^{-1}(G) satisfies the additive law; E of additive solutions
      satisfies the multiplicative law
  W3  the additive law as an integer matrix on the coefficient lattice; its integer kernel A_N,
      rank by degree, index of the truncation image A_N -> A_{N-1}, the cycle-index map
  W4  the genuine partial solutions with no genuine extension: do their logarithms extend virtually?
  W5  integrality: orbit counts = [t^n] prod_j (1 - t^j)^(-a_j); products of solutions
  M   mutations

Usage: python3 witness.py [NMAX]   (default 5; NMAX = 6 runs W3 only at degree 6)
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
_spec = importlib.util.spec_from_file_location(
    "cutlaw", os.path.join(HERE, "..", "two-sort-cut-law", "witness.py"))
w = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(w)
sym, Species = w.sym, w.Species

FAIL = []
NCHECK = [0]


def check(cond, msg):
    NCHECK[0] += 1
    if not cond:
        FAIL.append(msg)
        print("FAIL", msg)


# ------------------------------------------------------------------ coefficients and marks

def marks_of(k, coeffs):
    S = sym(k)
    return [sum(coeffs[i] * S.mark[i][j] for i in range(len(S.reps))) for j in range(len(S.reps))]


def coeffs_of(k, marks):
    """Inverse of the table of marks (triangular: reps sorted by decreasing order)."""
    S = sym(k)
    nc = len(S.reps)
    c = [Fraction(0)] * nc
    for i in range(nc):
        r = marks[i] - sum(c[h] * S.mark[h][i] for h in range(i))
        c[i] = Fraction(r, S.mark[i][i])
    return c


def is_virtual(k, marks):
    return all(x.denominator == 1 for x in coeffs_of(k, marks))


def is_genuine(k, marks):
    return all(x.denominator == 1 and x >= 0 for x in coeffs_of(k, marks))


def zero(N):
    return Species({k: [0] * len(sym(k).reps) for k in range(N + 1)})


def add(F, G, N, s=1):
    return Species({k: [a + s * b for a, b in zip(F.marks[k], G.marks[k])] for k in range(N + 1)})


# ------------------------------------------------------------------ W1: E on virtual species

def set_partitions(pts):
    pts = list(pts)
    if not pts:
        yield []
        return
    first, rest = pts[0], pts[1:]
    for p in set_partitions(rest):
        yield [frozenset([first])] + p
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]


SP = {}


def E_mark(F, K, n, use_stabiliser=True):
    """Mark at K <= S_n of E(F)_n: K-invariant partitions; one block per K-orbit of blocks, with its stabiliser."""
    if n not in SP:
        SP[n] = [frozenset(p) for p in set_partitions(range(n))]
    tot = 0
    for p in SP[n]:
        if any(frozenset(frozenset(k[x] for x in B) for B in p) != p for k in K):
            continue
        blocks = set(p)
        prod = 1
        while blocks:
            B = blocks.pop()
            orb = {frozenset(k[x] for x in B) for k in K}
            blocks -= orb
            if use_stabiliser:
                stab = frozenset(k for k in K if frozenset(k[x] for x in B) == B)
                prod *= F.mark(stab, B)
            else:
                prod *= F.mark(frozenset([tuple(range(n))]), B) ** 1
            if prod == 0:
                break
        tot += prod
    return tot


def E_of(F, N, use_stabiliser=True):
    return Species({k: [E_mark(F, K, k, use_stabiliser) for K in sym(k).reps] for k in range(N + 1)})


def E_inv(G, N):
    """The unique virtual F with F(0) = 0 and E(F) = G (G(0) = 1), degree by degree."""
    assert G.marks[0] == [1]
    F = zero(N)
    for k in range(1, N + 1):
        EF = Species({j: [E_mark(F, K, j) for K in sym(j).reps] for j in range(k + 1)})
        F.marks[k] = [g - e for g, e in zip(G.marks[k], EF.marks[k])]
    return F


# ------------------------------------------------------------------ integer lattices

def hnf_rows(rows):
    """Row Hermite normal form (list of nonzero integer rows, pivots positive, echelon)."""
    rows = [list(r) for r in rows if any(r)]
    if not rows:
        return []
    ncol = len(rows[0])
    out = []
    col = 0
    while rows and col < ncol:
        nz = [r for r in rows if r[col] != 0]
        if not nz:
            col += 1
            continue
        rows = [r for r in rows if r[col] == 0]
        while len(nz) > 1:
            nz.sort(key=lambda r: abs(r[col]))
            p = nz[0]
            new = [p]
            for r in nz[1:]:
                q = r[col] // p[col]
                r2 = [a - q * b for a, b in zip(r, p)]
                if r2[col] != 0:
                    new.append(r2)
                elif any(r2):
                    rows.append(r2)
            nz = new
        p = nz[0]
        if p[col] < 0:
            p = [-a for a in p]
        out.append(p)
        col += 1
    return out


def int_kernel(M, ncol):
    """Z-basis of {x in Z^ncol : M x = 0} by column operations on [M ; I]."""
    rows = [list(r) for r in M if any(r)]
    # work with columns: each column = (M column, identity column)
    cols = [[r[j] for r in rows] + [1 if i == j else 0 for i in range(ncol)] for j in range(ncol)]
    m = len(rows)
    active = list(range(ncol))
    for i in range(m):
        nz = [j for j in active if cols[j][i] != 0]
        while len(nz) > 1:
            nz.sort(key=lambda j: abs(cols[j][i]))
            p = nz[0]
            for j in nz[1:]:
                q = cols[j][i] // cols[p][i]
                cols[j] = [a - q * b for a, b in zip(cols[j], cols[p])]
            nz = [j for j in nz if cols[j][i] != 0]
        if nz:
            active.remove(nz[0])
    return [cols[j][m:] for j in active]


def lattice_index(sub_gens, basis):
    """[span(basis) : span(sub_gens)] when sub_gens lie in the Z-span of the independent rows basis; None if infinite."""
    r = len(basis)
    if r == 0:
        return 1
    # coordinates: solve x . basis = g over Q using a pivot set of basis columns
    B = [[Fraction(v) for v in row] for row in basis]
    piv = hnf_rows(basis)
    pivcols = [next(i for i, v in enumerate(row) if v) for row in piv]
    # express each generator in the HNF basis (echelon, so back-substitution)
    coords = []
    for g in sub_gens:
        g = [Fraction(v) for v in g]
        x = []
        for row, pc in zip(piv, pivcols):
            q = g[pc] / row[pc]
            x.append(q)
            g = [a - q * b for a, b in zip(g, row)]
        if any(g):
            return "not contained"
        coords.append(x)
    if any(v.denominator != 1 for x in coords for v in x):
        return "not contained"
    H = hnf_rows([[int(v) for v in x] for x in coords])
    if len(H) < r:
        return None
    idx = 1
    for i, row in enumerate(H):
        idx *= row[i]
    return idx


# ------------------------------------------------------------------ W3: the additive law as a matrix

def assignment_count(K, n, m):
    U = frozenset(range(n))
    V = frozenset(range(n, n + m))
    return sum(1 for a in w.list_assignments(U, V, "L") if w.invariant_assignment(K, a, "L"))


def law_rows(N, kind="L"):
    """Rows of the integer matrix of the additive law through degree N, in coefficient coordinates."""
    offs, tot = {}, 0
    for k in range(1, N + 1):
        offs[k] = tot
        tot += len(sym(k).reps)
    rows = []
    for D in range(2, N + 1):
        S = sym(D)
        for j, K in enumerate(S.reps):
            if S.transitive[j]:
                continue
            for A in w.invariant_subsets(K, range(D)):
                if not 0 < len(A) < D:
                    continue
                n, m = len(A), D - len(A)
                Kc = w.young_conjugate(K, A, D)
                if kind == "L":
                    cnt = assignment_count(Kc, n, m)
                else:
                    U, V = frozenset(range(n)), frozenset(range(n, D))
                    cnt = sum(1 for a in w.list_assignments(U, V, kind) if w.invariant_assignment(Kc, a, kind))
                row = [0] * tot
                for i in range(len(S.reps)):
                    row[offs[D] + i] += S.mark[i][j]
                Sm = sym(m)
                jm = Sm.cls(w.image(Kc, range(n, D)))
                for i in range(len(Sm.reps)):
                    row[offs[m] + i] -= Sm.mark[i][jm] * cnt
                rows.append(row)
    return rows, offs, tot


def vec_of(F, N, offs, tot):
    v = [0] * tot
    for k in range(1, N + 1):
        c = coeffs_of(k, F.marks[k])
        assert all(x.denominator == 1 for x in c)
        for i, x in enumerate(c):
            v[offs[k] + i] = int(x)
    return v


def species_of(v, N, offs):
    return Species({0: [0], **{k: marks_of(k, v[offs[k]:offs[k] + len(sym(k).reps)]) for k in range(1, N + 1)}})


def matvec(rows, v):
    return [sum(a * b for a, b in zip(r, v)) for r in rows]


# ------------------------------------------------------------------ series

def a_seq(G, N):
    return w.a_seq(G, N)


def orbit_count(k, marks):
    return sum(coeffs_of(k, marks))


def type_series_pred(a, N):
    """[t^n] prod_j (1 - t^j)^(-a_j), n <= N, for rational a_j."""
    ser = [Fraction(1)] + [Fraction(0)] * N
    for j, aj in enumerate(a, start=1):
        f = [Fraction(0)] * (N + 1)
        for mm in range(0, N // j + 1):
            f[j * mm] = w.rising(aj, mm) / math.factorial(mm)
        ser = [sum(ser[i] * f[n - i] for i in range(n + 1)) for n in range(N + 1)]
    return ser


def mobius(n):
    r, p, m = 1, 2, n
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            r = -r
        p += 1
    return -r if m > 1 else r


# ------------------------------------------------------------------ main

def main():
    t0 = time.time()
    N = min(NMAX, 5)
    mult = lambda G, K, n, m: w.rhs_mult(G, K, n, m)
    addl = lambda F, K, n, m: w.rhs_add(F, K, n, m)
    L = w.from_func(w.L_f, N)
    S = w.from_func(w.S_f, N)
    C = w.from_func(w.C_f, N)
    Esp = w.from_func(lambda k, H: 1, N)
    X = Species({0: [0], 1: [1], **{k: [0] * len(sym(k).reps) for k in range(2, N + 1)}})

    # W1
    check(w.same(E_of(C, N), S, N), "W1 E(C) = S")
    check(w.same(E_inv(S, N), C, N), "W1 E^-1(S) = C")
    check(w.same(E_inv(Esp, N), X, N), "W1 E^-1(E) = X")
    FL = E_inv(L, N)
    check(w.same(E_of(FL, N), L, N), "W1 E(E^-1 L) = L")
    aL = a_seq(FL, N)
    check(all(aL[j - 1] == Fraction(mobius(j), j) for j in range(1, N + 1)), "W1 alpha_j(E^-1 L) = mu(j)/j")
    check(w.additive_form_ok(FL, N), "W1 E^-1(L) has the additive cycle-index form")
    check(all(is_virtual(k, FL.marks[k]) for k in range(1, N + 1)), "W1 E^-1(L) is a virtual species")
    check(not all(is_genuine(k, FL.marks[k]) for k in range(1, N + 1)), "W1 E^-1(L) is not genuine")
    print("W1: E^-1(L) by degree:", [" + ".join(f"{int(c)}*[{len(sym(k).reps[i])}{'t' if sym(k).transitive[i] else ''}]"
                                       for i, c in enumerate(coeffs_of(k, FL.marks[k])) if c) for k in range(1, N + 1)])
    print("    type series of E^-1(L):", [str(orbit_count(k, FL.marks[k])) for k in range(1, N + 1)],
          f"({time.time() - t0:.1f}s)")

    # genuine census (from the earlier witness): c = 1 to degree N, c = 2 to degree 4
    sols1, counts1, _ = w.search(1, N, mult, 1)
    w.DEAD.clear()
    N2 = min(N, 4)
    sols2, counts2, _ = w.search(2, N2, mult, 1)
    w.DEAD.clear()
    check(counts1.get(5, None) in (None, 10) and counts2.get(4, None) in (None, 486), "census reproduced (10 and 486)")
    print(f"census: c=1 {counts1}, c=2 {counts2}  ({time.time() - t0:.1f}s)")

    # W2
    ok_add = ok_back = ok_virt = 0
    logs1 = []
    for G in sols1:
        F = E_inv(G, N)
        logs1.append(F)
        ok_add += w.law_holds(F, N, addl)
        ok_back += w.same(E_of(F, N), G, N)
        ok_virt += all(is_virtual(k, F.marks[k]) for k in range(N + 1))
    check(ok_add == ok_back == ok_virt == len(sols1), f"W2 c=1: logarithms satisfy the additive law ({ok_add}/{len(sols1)})")
    ok2 = sum(w.law_holds(E_inv(G, N2), N2, addl) for G in sols2)
    check(ok2 == len(sols2), f"W2 c=2: logarithms satisfy the additive law ({ok2}/{len(sols2)})")
    adds = []
    for c in (1, 2):
        sA, _, _ = w.search(c, N, addl, 0)
        w.DEAD.clear()
        adds += sA
    okE = sum(w.law_holds(E_of(F, N), N, mult) for F in adds)
    check(okE == len(adds), f"W2 E of additive solutions satisfies the multiplicative law ({okE}/{len(adds)})")
    # genuine logarithms: which c=1 solutions are E of a genuine species?
    glog = [i for i, F in enumerate(logs1) if all(is_genuine(k, F.marks[k]) for k in range(1, N + 1))]
    print(f"W2: {ok_add}/{len(sols1)} (c=1) and {ok2}/{len(sols2)} (c=2) logarithms solve the additive law; "
          f"E of {okE}/{len(adds)} additive solutions solves the multiplicative law; "
          f"c=1 solutions with genuine logarithm: {[str(a_seq(sols1[i], N)) for i in glog]}  ({time.time() - t0:.1f}s)")

    # W5: integrality and type series
    ok = 0
    allsol = [(G, N) for G in sols1] + [(G, N2) for G in sols2]
    for G, n in allsol:
        a = a_seq(G, n)
        pred = type_series_pred(a, n)
        ok += all(a_j.denominator == 1 and a_j >= 0 for a_j in a) and all(orbit_count(k, G.marks[k]) == pred[k] for k in range(1, n + 1))
    check(ok == len(allsol), f"W5 integral a_j and orbit counts = [t^n] prod (1-t^j)^-a_j ({ok}/{len(allsol)})")
    # logarithm's type series = a-sequence of the solution
    ok = 0
    for G, F in zip(sols1, logs1):
        a = a_seq(G, N)
        ok += all(orbit_count(k, F.marks[k]) == a[k - 1] for k in range(1, N + 1))
    check(ok == len(sols1), "W5 type series of E^-1(G) is the a-sequence of G")
    # alpha <-> a Mobius relation
    ok = 0
    for G, F in zip(sols1, logs1):
        a, al = a_seq(G, N), a_seq(F, N)
        ok += all(j * al[j - 1] == sum(mobius(j // d) * d * a[d - 1] for d in range(1, j + 1) if j % d == 0) for j in range(1, N + 1))
    check(ok == len(sols1), "W5 j alpha_j = sum_{d|j} mu(j/d) d a_d")
    # products of c=1 solutions are c=2 solutions
    prods = 0
    for G, H in itertools.combinations_with_replacement(sols1, 2):
        P = w.product(G, H, N2)
        prods += any(w.same(P, K, N2) for K in sols2)
    check(prods == len(sols1) * (len(sols1) + 1) // 2, "W5 products of c=1 solutions are among the c=2 solutions")
    print(f"W5: integrality and type series on {len(allsol)} solutions; {prods} products found among c=2  ({time.time() - t0:.1f}s)")

    # W3: lattice of virtual additive solutions
    lat = {}
    for D in range(1, N + 1):
        rows, offs, tot = law_rows(D)
        ker = int_kernel(rows, tot)
        lat[D] = (rows, offs, tot, ker)
        check(all(not any(matvec(rows, v)) for v in ker), f"W3 kernel vectors solve the law (degree {D})")
    tcount = {k: sum(sym(k).transitive) for k in range(1, N + 1)}
    for D in range(1, N + 1):
        rows, offs, tot, ker = lat[D]
        msg = f"W3: degree {D}: rank A_D = {len(ker)} (sum of transitive classes {sum(tcount[k] for k in range(1, D + 1))})"
        if D >= 2:
            _, offs0, tot0, ker0 = lat[D - 1]
            proj = [v[:tot0] for v in ker]
            idx = lattice_index(proj, ker0)
            msg += f"; truncation index [A_{D-1} : image] = {idx}"
            check(idx == 1, f"W3 every virtual solution through degree {D-1} extends to degree {D}")
        # cycle-index map F -> (j alpha_j)_j, integer valued
        cyc = []
        for v in ker:
            F = species_of(v, D, offs)
            al = a_seq(F, D)
            cyc.append([int(j * al[j - 1]) for j in range(1, D + 1)])
        H = hnf_rows(cyc)
        msg += f"; cycle-index image rank {len(H)}, kernel rank {len(ker) - len(H)}"
        print(msg)
    # known solutions are in the lattice
    rowsN, offsN, totN, kerN = lat[N]
    for nm, F in [("C", C), ("E^-1 L", FL)] + [(f"log sol {i}", F) for i, F in enumerate(logs1)]:
        v = vec_of(F, N, offsN, totN)
        check(not any(matvec(rowsN, v)), f"W3 {nm} is in the kernel")
    print(f"    ({time.time() - t0:.1f}s)")

    # W4: partial solutions with no genuine extension to degree 5
    if N >= 5:
        sols4, _, _ = w.search(1, 4, mult, 1)
        w.DEAD.clear()
        rows5, offs5, tot5, ker5 = lat[5]
        _, offs4, tot4, ker4 = lat[4]
        proj = [v[:tot4] for v in ker5]
        Hp = hnf_rows(proj)
        dead = 0
        for G in sols4:
            if w.extensions(G, 5, mult):
                continue
            dead += 1
            F = E_inv(G, 4)
            v = vec_of(F, 4, offs4, tot4)
            ext = lattice_index(proj + [v], ker4) == 1 and lattice_index([v], Hp) not in ("not contained",)
            check(ext, "W4 the logarithm of a non-extending genuine partial solution extends virtually")
            print("W4: genuine partial solution a =", [str(x) for x in a_seq(G, 4)], "has no genuine extension; its logarithm extends virtually:", ext)
        check(dead == 2, "W4 two non-extending partial solutions (as in two-sort-cut-law §5)")

    # mutations
    det = 0
    det += not w.same(E_of(C, N, use_stabiliser=False), S, N)
    det += not w.law_holds(E_inv(Esp, N), N, addl)
    rowsP, offsP, totP = law_rows(4, kind="L+")
    det += any(matvec(rowsP, vec_of(C, 4, offsP, totP)))
    check(det == 3, "M mutations detected")
    print(f"M: {det}/3 mutations detected")

    if NMAX >= 6:
        t1 = time.time()
        rows6, offs6, tot6 = law_rows(6)
        ker6 = int_kernel(rows6, tot6)
        idx = lattice_index([v[:totN] for v in ker6], kerN)
        print(f"W3: degree 6: rank A_6 = {len(ker6)} (sum of transitive classes {sum(tcount.values()) + sum(sym(6).transitive)}); "
              f"truncation index {idx}  ({time.time() - t1:.1f}s)")
        check(idx == 1, "W3 every virtual solution through degree 5 extends to degree 6")

    print(f"\n{NCHECK[0]} checks, {len(FAIL)} failures, {time.time() - t0:.1f}s")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
