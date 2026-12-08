#!/usr/bin/env python3
"""Witness for library/laws/formal-group-addition-laws.md (standard library only).

Reuses the Burnside-ring machinery of
research/structural-identities/two-sort-cut-law/witness.py (imported, unmodified).

  W1  the logarithms l_b(x) = log(1+bx)/b (l_0 = x) are additive for x (+)_b y = x+y+bxy,
      and Z(x) -> Z(-x) carries the b-identity to the (-b)-identity (truncated series)
  W2  b >= 1: cycle indices prod_j (1+b x_j)^(c_j/b) that pass the necessary
      realisability tests are exactly (1+b x_1)^r, r in N (grid search, degree <= 7)
  W3  b >= 1: (1+bX)^r satisfies G(X+Y+bXY) = G(X)G(Y) (counts by (n, m))
  W5  free solutions of the (-m)-law (Proposition 5.1): sum C(2n,n) X^n at m = 4
  W4  b = -2: exhaustive search for G(X+Y) = G(X).G(Y.L(2X)) and
      F(X+Y) = F(X) + F(Y.L(2X)), with the cycle-index forms and mutations

Usage: python3 witness.py [NMAX]   (default 4; the b = -2 searches run to NMAX)
"""
import importlib.util
import math
import os
import sys
import time
from fractions import Fraction

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 4
HERE = os.path.dirname(os.path.abspath(__file__))
CUT = os.path.join(HERE, "..", "two-sort-cut-law", "witness.py")
_argv = sys.argv
sys.argv = [CUT, str(NMAX)]
spec = importlib.util.spec_from_file_location("cutlaw", CUT)
cl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cl)
sys.argv = _argv

FAIL = []
NCHECK = [0]


def check(cond, msg):
    NCHECK[0] += 1
    if not cond:
        FAIL.append(msg)
        print("FAIL", msg)


# ---------------------------------------------------------------- truncated series
D = 10  # total degree bound for bivariate series


def mul(p, q, d=D):
    r = {}
    for (a, b), u in p.items():
        for (c, e), v in q.items():
            if a + b + c + e <= d:
                r[(a + c, b + e)] = r.get((a + c, b + e), 0) + u * v
    return {k: v for k, v in r.items() if v}


def add(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}


def scal(c, p):
    return {k: c * v for k, v in p.items() if c * v}


def compose1(coeffs, u, d=D):
    """sum_k coeffs[k] u^k, u a bivariate series without constant term."""
    out = {}
    pw = {(0, 0): Fraction(1)}
    for k, c in enumerate(coeffs):
        if k:
            pw = mul(pw, u, d)
        if c:
            out = add(out, scal(c, pw))
    return out


def ell(b, d=D):
    """coefficients of l_b(x) = log(1+bx)/b, l_0 = x."""
    if b == 0:
        return [Fraction(0), Fraction(1)] + [Fraction(0)] * (d - 1)
    return [Fraction(0)] + [Fraction((-1) ** (k + 1) * b ** (k - 1), k) for k in range(1, d + 1)]


def binom_series(e, b, d):
    """coefficients of (1+bx)^e for rational e."""
    out = [Fraction(1)]
    c = Fraction(1)
    for k in range(1, d + 1):
        c = c * (e - (k - 1)) / k
        out.append(c * Fraction(b) ** k)
    return out


def W1():
    X = {(1, 0): Fraction(1)}
    Y = {(0, 1): Fraction(1)}
    for b in range(-3, 4):
        s = add(add(X, Y), scal(Fraction(b), mul(X, Y)))
        lhs = compose1(ell(b), s)
        rhs = add(compose1(ell(b), X), compose1(ell(b), Y))
        check(lhs == rhs, f"W1 l_{b} additive for x+y+bxy")
        # a non-logarithm is not additive (mutation): l_{b+1} against (+)_b
        bad = compose1(ell(b + 1), s) == add(compose1(ell(b + 1), X), compose1(ell(b + 1), Y))
        check(not bad, f"W1 mutation l_{b+1} against (+)_{b} detected")
        # Z = (1+bx)^(c/b) is multiplicative for (+)_b; Z(-x) for (+)_{-b}
        if b:
            for c in (Fraction(1), Fraction(2), Fraction(-3), Fraction(1, 2)):
                co = binom_series(c / b, b, D)
                lhs = compose1(co, s)
                rhs = mul(compose1(co, X), compose1(co, Y))
                check(lhs == rhs, f"W1 (1+bx)^(c/b) multiplicative, b={b}, c={c}")
                neg = [v * (-1) ** k for k, v in enumerate(co)]
                s2 = add(add(X, Y), scal(Fraction(-b), mul(X, Y)))
                check(compose1(neg, s2) == mul(compose1(neg, X), compose1(neg, Y)),
                      f"W1 Z(-x) solves the (-b)-identity, b={b}, c={c}")
    # 1/L(-x)^r = (1+x)^r and the cut-law cycle index of L^r maps to it
    for r in range(0, 5):
        Lr = binom_series(Fraction(-r), -1, D)          # (1-x)^(-r)
        neg = [v * (-1) ** k for k, v in enumerate(Lr)]  # (1+x)^(-r)
        inv = binom_series(Fraction(r), 1, D)           # (1+x)^r
        prod = [sum(neg[i] * inv[k - i] for i in range(k + 1)) for k in range(D + 1)]
        check(prod == [1] + [0] * D, f"W1 1/L^{r}(-x) = (1+x)^{r}")
    print(f"W1: logarithms, multiplicativity, x -> -x duality  ({NCHECK[0]} checks so far)")


# ---------------------------------------------------------------- W2: realisability, b >= 1
def fix_table(cvec, b, deg):
    """fix of each cycle type lam (|lam| <= deg) for Z = prod_j (1+b x_j)^(c_j/b)."""
    ser = {j: binom_series(Fraction(c) / b, b, deg) for j, c in cvec.items()}
    out = {}
    for n in range(0, deg + 1):
        for lam in cl.partitions(n):
            mult = {}
            for l in lam:
                mult[l] = mult.get(l, 0) + 1
            v = Fraction(1)
            for j, mj in mult.items():
                coef = ser[j][mj] if j in ser and mj < len(ser[j]) else (Fraction(1) if mj == 0 else Fraction(0))
                v *= coef * Fraction(j) ** mj * math.factorial(mj)
            out[lam] = v
    return out


def realisable_necessary(tab, deg):
    for n in range(0, deg + 1):
        ident = tab[tuple([1] * n)]
        if ident.denominator != 1 or ident < 0:
            return False
        for lam in cl.partitions(n):
            f = tab[lam]
            if f.denominator != 1 or f < 0 or f > ident:
                return False
    return True


def W2():
    deg = 7
    grid1 = [Fraction(k, 2) for k in range(0, 9)]  # 0, 1/2, ..., 4
    gridj = [Fraction(k, 2) for k in range(-4, 7)]
    for b in (1, 2):
        surv = []
        for c1 in grid1:
            for c2 in gridj:
                for c3 in gridj:
                    cv = {1: c1 * b, 2: c2, 3: c3}
                    if realisable_necessary(fix_table(cv, b, deg), deg):
                        surv.append((c1, c2, c3))
        expect = [(Fraction(r), Fraction(0), Fraction(0)) for r in range(0, 5)]
        check(sorted(surv) == expect, f"W2 b={b}: survivors {surv}")
        print(f"W2: b = {b}, {len(grid1) * len(gridj) ** 2} cycle indices tested, survivors (c1/b, c2, c3) = "
              f"{[tuple(str(x) for x in s) for s in surv]}")


# ---------------------------------------------------------------- W3: (1+bX)^r, counts
def W3():
    for b in (1, 2, 3):
        for r in range(0, 4):
            # |G[n]| for G = (1+bX)^r: C(r,n) b^n n!
            g = lambda n: math.comb(r, n) * b ** n * math.factorial(n)
            for n in range(0, 5):
                for m in range(0, 5):
                    rhs = g(n) * g(m)
                    # G(X+Y+bXY)[n,m]: choose k cross pairs (k X-points matched to k Y-points),
                    # a G-structure on the n+m-k resulting blocks, weight b^k
                    lhs = 0
                    for k in range(0, min(n, m) + 1):
                        pairs = math.comb(n, k) * math.comb(m, k) * math.factorial(k)
                        lhs += pairs * b ** k * g(n + m - k)
                    check(lhs == rhs, f"W3 (1+{b}X)^{r} counts at ({n},{m})")
    print(f"W3: (1+bX)^r satisfies the b-law on counts, b <= 3, r <= 3, n, m <= 4")


# ---------------------------------------------------------------- W4: b = -2 census
MCOL = 2


def n_orbits(K, pts):
    return len(cl.orbits(K, pts)) if pts else 0


def rhs_mult_m(G, K, n, m, mm=MCOL):
    U = frozenset(range(n))
    V = frozenset(range(n, n + m))
    tot = 0
    gV = G.mark(K, V)
    if gV == 0:
        return 0
    for U1 in cl.invariant_subsets(K, U):
        U2 = U - U1
        gU1 = G.mark(K, U1)
        if gU1 == 0:
            continue
        w = mm ** n_orbits(K, U2)
        for asg in cl.list_assignments(U2, V, "L"):
            if cl.invariant_assignment(K, asg, "L"):
                tot += gU1 * gV * w
    return tot


def rhs_add_m(F, K, n, m, mm=MCOL):
    U = frozenset(range(n))
    V = frozenset(range(n, n + m))
    fV = F.mark(K, V)
    if fV == 0:
        return 0
    w = mm ** n_orbits(K, U)
    return sum(fV * w for asg in cl.list_assignments(U, V, "L") if cl.invariant_assignment(K, asg, "L"))


def coloured(f, mm=MCOL):
    """marks of F(mm X) from marks f(k, H) of F: H-fixed colourings are constant on H-orbits."""
    return lambda k, H: f(k, H) * mm ** n_orbits(H, range(k))


def mult_form_ok(G, N, mm=MCOL):
    """Z_G = prod_j (1 - mm x_j)^(-a_j/mm): fix of type with m_j j-cycles = prod_j j^m_j prod_{i<m_j}(a_j + i mm)."""
    a = cl.a_seq(G, N)
    for k in range(1, N + 1):
        for lam in cl.partitions(k):
            mult = {}
            for l in lam:
                mult[l] = mult.get(l, 0) + 1
            pred = Fraction(1)
            for j, mj in mult.items():
                for i in range(mj):
                    pred *= j * (a[j - 1] + i * mm)
            if cl.fix_of(G, k, cl.cycle_type_rep(lam)) != pred:
                return False
    return True


def add_form_ok(F, N, mm=MCOL):
    """Z_F = sum_j (a_j/mm) log 1/(1 - mm x_j): fix of type j^k = j^k (k-1)! mm^(k-1) a_j, 0 on mixed types."""
    a = cl.a_seq(F, N)
    for k in range(1, N + 1):
        for lam in cl.partitions(k):
            f = cl.fix_of(F, k, cl.cycle_type_rep(lam))
            if len(set(lam)) == 1:
                j, kk = lam[0], len(lam)
                pred = Fraction(j) ** kk * math.factorial(kk - 1) * mm ** (kk - 1) * a[j - 1]
            else:
                pred = 0
            if f != pred:
                return False
    return True


def W4():
    t0 = time.time()
    N = NMAX
    L2 = cl.from_func(coloured(cl.L_f), N)
    S2 = cl.from_func(coloured(cl.S_f), N)
    C2 = cl.from_func(coloured(cl.C_f), N)
    L = cl.from_func(cl.L_f, N)
    mult = lambda G, K, n, m: rhs_mult_m(G, K, n, m)
    addm = lambda F, K, n, m: rhs_add_m(F, K, n, m)
    named = {"L(2X)": L2, "S(2X)": S2, "L(2X)S(2X)": cl.product(L2, S2, N), "C(2X)": C2}
    for nm in ("L(2X)", "S(2X)", "L(2X)S(2X)"):
        G = named[nm]
        check(cl.law_holds(G, N, mult), f"W4 {nm} satisfies the (-2)-law")
        check(mult_form_ok(G, N), f"W4 {nm} has the (-2) product-form cycle index")
    check(cl.law_holds(C2, N, addm), "W4 C(2X) satisfies the additive (-2)-law")
    check(add_form_ok(C2, N), "W4 C(2X) has the additive (-2) cycle index")
    # mutations: the uncoloured law against L(2X); L against the coloured law; m = 3 product form
    muts = [not cl.law_holds(L2, min(N, 4), lambda G, K, n, m: rhs_mult_m(G, K, n, m, 1)),
            not cl.law_holds(L, min(N, 4), mult),
            not mult_form_ok(S2, N, 3),
            not cl.law_holds(S2, min(N, 4), addm)]
    check(all(muts), f"W4 mutations detected {muts}")
    print(f"W4: L(2X), S(2X), L(2X)S(2X) and C(2X) verified; {sum(muts)}/4 mutations detected  ({time.time() - t0:.1f}s)")

    for c in (1, 2):
        Nc = N if c == 1 else min(N, 3)
        sols, counts, dead = cl.search(c, Nc, mult, 1)
        print(f"W4: multiplicative (-2)-law, c = {c}: solutions by degree {counts}, no extension {dead}  ({time.time() - t0:.1f}s)")
        avecs = {}
        for G in sols:
            check(cl.law_holds(G, Nc, mult), "W4 solution re-verified")
            check(mult_form_ok(G, Nc), "W4 solution has the (-2) product form")
            nm = next((k for k, H in named.items() if cl.same(G, H, Nc)), None)
            a = tuple(str(x) for x in cl.a_seq(G, Nc))
            avecs[a] = avecs.get(a, 0) + 1
            if nm:
                print("   ", nm, "a =", list(a), "|", " ; ".join(cl.describe(G, Nc)))
        print("    distinct a-vectors:", len(avecs), "; non-integer a_j occur:",
              any(Fraction(x).denominator != 1 for a in avecs for x in a))
        for a, k in sorted(avecs.items()):
            print("     a =", list(a), "x", k)
        for k, a, why in cl.DEAD:
            print(f"    partial solution a = {a} has no extension to degree {k} ({why})")
        cl.DEAD.clear()
        if c == 2:
            check(any(cl.same(G, L2, Nc) for G in sols) and any(cl.same(G, S2, Nc) for G in sols), "W4 L(2X), S(2X) found")
    for c in (1, 2):
        Nc = N if c == 1 else min(N, 3)
        sols, counts, dead = cl.search(c, Nc, addm, 0)
        print(f"W4: additive (-2)-law, c = {c}: solutions by degree {counts}, no extension {dead}  ({time.time() - t0:.1f}s)")
        for F in sols:
            check(cl.law_holds(F, Nc, addm), "W4 additive solution re-verified")
            check(add_form_ok(F, Nc), "W4 additive solution has the (-2) additive form")
            nm = next((k for k, H in named.items() if cl.same(F, H, Nc)), "other")
            print("   ", nm, "a =", [str(x) for x in cl.a_seq(F, Nc)], "|", " ; ".join(cl.describe(F, Nc)))
        for k, a, why in cl.DEAD:
            print(f"    partial solution a = {a} has no extension to degree {k} ({why})")
        cl.DEAD.clear()
        if c == 2:
            check(any(cl.same(F, C2, Nc) for F in sols), "W4 C(2X) found")


# ---------------------------------------------------------------- W5: free solutions (Proposition 5.1)
def W5():
    N = NMAX
    cb = cl.from_func(lambda k, H: math.comb(2 * k, k) * math.factorial(k) if len(H) == 1 else 0, N)
    law4 = lambda G, K, n, m: rhs_mult_m(G, K, n, m, 4)
    law2 = lambda G, K, n, m: rhs_mult_m(G, K, n, m, 2)
    check(cl.law_holds(cb, N, law4), "W5 sum C(2n,n) X^n satisfies the (-4)-law")
    check(mult_form_ok(cb, N, 4), "W5 sum C(2n,n) X^n has the (-4) product form with c = 2")
    check(cl.a_seq(cb, N)[0] == 2, "W5 c = 2")
    check(not cl.law_holds(cb, min(N, 4), law2), "W5 mutation: the (-2)-law rejects it")
    L4 = cl.from_func(coloured(cl.L_f, 4), N)
    check(not cl.same(cb, L4, N), "W5 it is not L(4X) (c differs) and no power of L(4X) has c = 2")
    # integrality of (1 - m x)^(-c/m) for small m, c (coefficients to degree 12)
    rows = []
    for m in range(1, 7):
        for c in range(1, 7):
            co = binom_series(Fraction(-c, m), -m, 12)
            if all(x.denominator == 1 for x in co):
                rows.append((m, c))
    check((4, 2) in rows and (2, 1) not in rows and all((1, c) in rows for c in range(1, 7)), "W5 integrality table")
    print(f"W5: free (-4)-solution sum C(2n,n) X^n verified to degree {N}; integral (m, c), m, c <= 6, to degree 12: {rows}")


def main():
    t0 = time.time()
    W1()
    W2()
    W3()
    W4()
    W5()
    print(f"\n{NCHECK[0]} checks, {len(FAIL)} failures, {time.time() - t0:.1f}s")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
