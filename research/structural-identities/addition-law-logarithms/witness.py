#!/usr/bin/env python3
"""Witness for library/laws/addition-law-logarithms.md (standard library only).

Imports, unmodified, research/structural-identities/cut-law-logarithm/witness.py (which itself imports
two-sort-cut-law/witness.py: subgroups and tables of marks of S_k, E and E^-1 on virtual species, integer
lattices) and research/structural-identities/formal-group-addition-laws/witness.py (coloured lists).

The addition law along x (+)_b y = x + y + bxy:
  b = m >= 0 :  G(X + Y + m XY) = G(X) G(Y)            additive:  F(X + Y + m XY) = F(X) + F(Y)
  b = -m < 0 :  G(X + Y) = G(X) G(Y L(mX))             additive:  F(X + Y) = F(X) + F(Y L(mX))

  W1  every b in {2, 1, -1, -2, -3}: Log of known genuine solutions solves the additive b-law;
      E of virtual additive solutions solves the multiplicative b-law (Theorem A)
  W2  orbit counts of Log G equal (1/q) sum_{jk=n} lambda_k(q) c_j, q = -b (Theorem B), on the genuine
      censuses at b = -1 (c = 1) and b = -2 (c = 1, 2) and on lattice bases for every b
  W3  the integer lattice A_N(b) of virtual additive solutions: rank, truncation kernel, truncation index,
      and its cycle-index image compared exactly with the integral-symmetric-function lattice P_N(b)
      and with the coarser orbit-count lattice O_N(b)
  M   mutations

Usage: python3 witness.py [NMAX]   (default 5: degree 5 for b in {1, -1, -2}, degree 4 otherwise)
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


cll = _load("cutlawlog", "cut-law-logarithm", [str(NMAX)])
fg = _load("formalgroup", "formal-group-addition-laws", ["4"])
w = cll.w
sym, Species = w.sym, w.Species

FAIL = []
NCHECK = [0]


def check(cond, msg):
    NCHECK[0] += 1
    if not cond:
        FAIL.append(msg)
        print("FAIL", msg)


# ------------------------------------------------------------------ arithmetic

def mobius(n):
    return cll.mobius(n)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def lam(k, q):
    """lambda_k(q) = (1/k) sum_{d|k} mu(d) q^(k/d): primitive necklaces of length k over q letters."""
    return Fraction(sum(mobius(d) * q ** (k // d) for d in divisors(k)), k)


def nu(k, q):
    """all necklaces (mutation): (1/k) sum_{d|k} phi(d) q^(k/d)."""
    phi = lambda d: sum(1 for i in range(1, d + 1) if math.gcd(i, d) == 1)
    return Fraction(sum(phi(d) * q ** (k // d) for d in divisors(k)), k)


def ell_coef(b, k):
    """[y^k] l_b(y), l_b(y) = log(1 + b y)/b, l_0(y) = y."""
    if b == 0:
        return Fraction(1 if k == 1 else 0)
    return Fraction((-1) ** (k + 1) * b ** (k - 1), k)


def c_from_alpha(al):
    """c_m = sum_{j|m} (j/m) alpha_j (cycle-index coordinates of E(F) from those of F)."""
    N = len(al)
    return [sum(Fraction(j, m) * al[j - 1] for j in divisors(m)) for m in range(1, N + 1)]


def predicted_orbits(c, b, nf=lam):
    """Theorem B: o_n(Log G) = (1/q) sum_{jk=n} nf_k(q) c_j, q = -b != 0."""
    q = -b
    N = len(c)
    return [sum(nf(n // j, q) * c[j - 1] for j in divisors(n)) / q for n in range(1, N + 1)]


def orbit_counts(F, N):
    return [cll.orbit_count(k, F.marks[k]) for k in range(1, N + 1)]


# ------------------------------------------------------------------ the b-laws on marks

def n_orbits(K, pts):
    return len(w.orbits(K, pts)) if pts else 0


MATCH = {}


def matchings(n, m):
    """All partial matchings between U = 0..n-1 and V = n..n+m-1, as frozensets of pairs (u, v)."""
    key = (n, m)
    if key not in MATCH:
        out = []
        U, V = list(range(n)), list(range(n, n + m))
        for p in range(0, min(n, m) + 1):
            for us in itertools.combinations(U, p):
                for vs in itertools.permutations(V, p):
                    out.append(frozenset(zip(us, vs)))
        MATCH[key] = out
    return MATCH[key]


def matching_terms(K, n, m, mm):
    """For b = mm >= 0: the K-invariant (matching, colouring) data of an (X + Y + mm XY)-assembly on
    (U, V), as (weight, block count, class of K's image on the blocks)."""
    D = n + m
    out = []
    for pi in matchings(n, m):
        if mm == 0 and pi:
            continue
        if any(frozenset((k[u], k[v]) for u, v in pi) != pi for k in K):
            continue
        paired = {x for pr in pi for x in pr}
        blocks = [frozenset([x]) for x in range(D) if x not in paired] + [frozenset(pr) for pr in pi]
        idx = {B: i for i, B in enumerate(blocks)}
        img = frozenset(tuple(idx[frozenset(k[x] for x in B)] for B in blocks) for k in K)
        weight = 1
        if pi:
            pair_orbits = len({frozenset(frozenset((k[u], k[v])) for k in K) for u, v in pi})
            weight = mm ** pair_orbits
        out.append((weight, len(blocks), sym(len(blocks)).cls(img)))
    return out


def law_rows_b(N, b):
    """Rows of the integer matrix of the additive b-law through degree N, in coefficient coordinates."""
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
                row = [0] * tot
                if b < 0:
                    mm = -b
                    for i in range(len(S.reps)):
                        row[offs[D] + i] += S.mark[i][j]
                    cnt = cll.assignment_count(Kc, n, m) * mm ** n_orbits(Kc, range(n))
                    Sm = sym(m)
                    jm = Sm.cls(w.image(Kc, range(n, D)))
                    for i in range(len(Sm.reps)):
                        row[offs[m] + i] -= Sm.mark[i][jm] * cnt
                else:
                    for wt, nb, cls in matching_terms(Kc, n, m, b):
                        Sb = sym(nb)
                        for i in range(len(Sb.reps)):
                            row[offs[nb] + i] += Sb.mark[i][cls] * wt
                rows.append(row)
    return rows, offs, tot


def mult_law_holds(G, N, b):
    """Marks of both sides of the multiplicative b-law agree at every subgroup of S_n x S_m, n + m <= N."""
    if b < 0:
        mm = -b
        return w.law_holds(G, N, lambda H, K, n, m: fg.rhs_mult_m(H, K, n, m, mm))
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
                lhs = sum(wt * G.marks[nb][cls] for wt, nb, cls in matching_terms(Kc, n, m, b))
                rhs = G.mark(Kc, frozenset(range(n))) * G.mark(Kc, frozenset(range(n, D)))
                if lhs != rhs:
                    return False
    return True


# ------------------------------------------------------------------ lattices over Q

def rat_hnf(vecs):
    """HNF of the Z-span of rational vectors, returned with the common denominator: (rows, den)."""
    den = 1
    for v in vecs:
        for x in v:
            den = den * Fraction(x).denominator // math.gcd(den, Fraction(x).denominator)
    rows = [[int(Fraction(x) * den) for x in v] for v in vecs]
    return cll.hnf_rows(rows), den


def contains(B, A):
    """Every vector of A lies in the Z-span of B (B of full rank)."""
    H, den = rat_hnf(B)
    n = len(H[0])
    if len(H) < n:
        return False
    Binv = mat_inverse([[Fraction(x, den) for x in r] for r in H])
    for a in A:
        coords = [sum(Fraction(a[i]) * Binv[i][j] for i in range(n)) for j in range(n)]
        if any(x.denominator != 1 for x in coords):
            return False
    return True


def same_lattice(A, B):
    return contains(B, A) and contains(A, B)


def covolume(vecs):
    H, den = rat_hnf(vecs)
    n = len(H[0])
    if len(H) < n:
        return None
    v = Fraction(1)
    for i, r in enumerate(H):
        v *= r[i]
    return v / Fraction(den) ** n


def mat_inverse(M):
    n = len(M)
    A = [[Fraction(x) for x in r] + [Fraction(int(i == j)) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        piv = A[c][c]
        A[c] = [x / piv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [r[n:] for r in A]


def dual_lattice(rows, N):
    """{alpha in Q^N : <row, alpha> in Z for every row}, for rows spanning Q^N: columns of B^-1."""
    H, den = rat_hnf(rows)
    B = [[Fraction(x, den) for x in r] for r in H]
    assert len(B) == N
    Binv = mat_inverse(B)
    return [[Binv[i][j] for i in range(N)] for j in range(N)]


def partitions(n):
    return list(w.partitions(n))


def R_power(j, k, lamb):
    """<p_j^k, h_lambda>: assignments of k parts of size j to the rows of lambda with row sums lambda_i."""
    if any(x % j for x in lamb):
        return 0
    parts = [x // j for x in lamb]
    if sum(parts) != k:
        return 0
    r = math.factorial(k)
    for x in parts:
        r //= math.factorial(x)
    return r


def integrality_rows(N, b, only_hn=False):
    """Linear forms in alpha whose integrality says sum_j alpha_j l_b(p_j) is integral through degree N."""
    rows = []
    for n in range(1, N + 1):
        for lamb in partitions(n):
            if only_hn and len(lamb) > 1:
                continue
            row = [Fraction(0)] * N
            for j in divisors(n):
                row[j - 1] += ell_coef(b, n // j) * R_power(j, n // j, lamb)
            rows.append(row)
    return rows


# ------------------------------------------------------------------ main

def known_solutions(b, N):
    out = {}
    if b > 0:
        for r in (1, 2):
            out[f"(1+{b}X)^{r}"] = w.from_func(
                lambda k, H, r=r: math.comb(r, k) * b ** k * math.factorial(k) if len(H) == 1 else 0, N)
    elif b < 0:
        mm = -b
        out[f"L({mm}X)"] = w.from_func(fg.coloured(w.L_f, mm), N)
        out[f"S({mm}X)"] = w.from_func(fg.coloured(w.S_f, mm), N)
    else:
        out["E"] = w.from_func(lambda k, H: 1, N)
        out["E(2X)"] = w.from_func(fg.coloured(lambda k, H: 1, 2), N)
    return out


def main():
    t0 = time.time()
    BS = (2, 1, 0, -1, -2, -3)
    deg = {b: (min(NMAX, 5) if b in (1, -1, -2) else min(NMAX, 4)) for b in BS}
    lat = {}
    tcount = {k: sum(sym(k).transitive) for k in range(1, max(deg.values()) + 1)}

    # W3 first (W1, W2 use the lattices)
    for b in BS:
        N = deg[b]
        lat[b] = {}
        for D in range(1, N + 1):
            rows, offs, tot = law_rows_b(D, b)
            ker = cll.int_kernel(rows, tot)
            check(all(not any(cll.matvec(rows, v)) for v in ker), f"W3 b={b} kernel solves the law (degree {D})")
            lat[b][D] = (rows, offs, tot, ker)
        line = []
        for D in range(1, N + 1):
            rows, offs, tot, ker = lat[b][D]
            rk = len(ker)
            pred = sum(tcount[k] for k in range(1, D + 1))
            check(rk == pred, f"W3 b={b} rank A_{D} = sum t(k)")
            msg = f"N={D}: rank {rk}"
            if D >= 2:
                _, offs0, tot0, ker0 = lat[b][D - 1][:4]
                proj = [v[:tot0] for v in ker]
                idx = cll.lattice_index(proj, ker0)
                # truncation kernel: vectors of A_D vanishing below degree D, marks zero at intransitive classes
                tk = [v for v in cll.int_kernel([r for r in rows] + [[int(i == c) for i in range(tot)] for c in range(tot0)], tot)]
                S = sym(D)
                ok_T = len(tk) == tcount[D] and all(
                    all(sum(v[offs[D] + i] * S.mark[i][j] for i in range(len(S.reps))) == 0
                        for j in range(len(S.reps)) if not S.transitive[j]) for v in tk)
                check(ok_T, f"W3 b={b} truncation kernel at degree {D} is T_{D} (rank t({D}))")
                # the b-independent reduction: alpha_D(T_D) = Z (some element of T_D has D fixed points of the D-cycle)
                aT = [cll.a_seq(cll.species_of(v, D, offs), D)[D - 1] for v in tk]
                check(all(x.denominator == 1 for x in aT) and math.gcd(*[int(x) for x in aT]) == 1,
                      f"W3 b={b} alpha_{D}(T_{D}) = Z")
                msg += f", alpha_{D}(T_{D}) gcd {math.gcd(*[int(x) for x in aT])}"
                msg += f", truncation index {idx}"
            # cycle-index image in alpha coordinates against P and O
            alphas = [cll.a_seq(cll.species_of(v, D, offs), D) for v in ker]
            P = dual_lattice(integrality_rows(D, b), D)
            O = dual_lattice(integrality_rows(D, b, only_hn=True), D)
            img_eq_P = same_lattice(alphas, P)
            vI, vP, vO = covolume(alphas), covolume(P), covolume(O)
            check(img_eq_P, f"W3 b={b} degree {D}: cycle-index image of A_{D} = integral lattice P_{D}")
            msg += f", cycle-index image = P: {img_eq_P} (covolumes: image {vI}, P {vP}, O {vO})"
            line.append(msg)
            lat[b][D] = (rows, offs, tot, ker, alphas, P, O)
        print(f"W3 b={b}: " + "; ".join(line) + f"  ({time.time() - t0:.1f}s)")

    # W1: Theorem A
    for b in (2, 1, -1, -2, -3):
        N = deg[b]
        rows, offs, tot, ker = lat[b][N][:4]
        names = []
        for nm, G in known_solutions(b, N).items():
            check(mult_law_holds(G, N, b), f"W1 b={b}: {nm} solves the multiplicative law")
            F = cll.E_inv(G, N)
            ok = not any(cll.matvec(rows, cll.vec_of(F, N, offs, tot)))
            check(ok, f"W1 b={b}: Log {nm} solves the additive law")
            names.append(nm)
        # E of lattice vectors (basis and a mixed combination) solves the multiplicative law
        Nm = min(N, 4)
        rows4, offs4, tot4, ker4 = lat[b][Nm][:4]
        combos = ker4[:4] + [[sum(cf * v[i] for cf, v in zip((1, -2, 3, 1, -1), ker4)) for i in range(tot4)]]
        okE = sum(mult_law_holds(cll.E_of(cll.species_of(v, Nm, offs4), Nm), Nm, b) for v in combos)
        check(okE == len(combos), f"W1 b={b}: E of virtual additive solutions solves the multiplicative law")
        print(f"W1 b={b}: logarithms of {names} solve the additive law; E of {okE}/{len(combos)} lattice vectors "
              f"solves the multiplicative law (degree {Nm})  ({time.time() - t0:.1f}s)")

    # Log(1 + X): Z = sum_j (mu(j)/j) log(1 + p_j), type series t - t^2 (Theorem B at q = -1)
    N = deg[1]
    F1 = cll.E_inv(known_solutions(1, N)["(1+1X)^1"], N)
    o1, a1 = orbit_counts(F1, N), cll.a_seq(F1, N)
    check(o1 == [1, -1] + [0] * (N - 2), "W1 type series of Log(1+X) is t - t^2")
    check(a1 == [Fraction(mobius(j), j) for j in range(1, N + 1)], "W1 alpha_j(Log(1+X)) = mu(j)/j")
    check(not all(cll.is_genuine(k, F1.marks[k]) for k in range(1, N + 1)), "W1 Log(1+X) is not genuine")
    print(f"W1: Log(1+X) orbit counts {[str(x) for x in o1]}, alpha {[str(x) for x in a1]}")

    # b = 0: E of every lattice vector solves F(X+Y) = F(X)F(Y); a non-genuine example
    rows0, offs0, tot0, ker0 = lat[0][deg[0]][:4]
    E2 = w.from_func(lambda k, H: 1 if k == 2 else 0, 2)
    X2 = w.from_func(lambda k, H: 2 if (k == 2 and len(H) == 1) else 0, 2)
    F2 = cll.add(cll.add(E2, E2, 2), X2, 2, -1)            # F = 2E_2 - X^2, primitive: F(X+Y) = F(X) + F(Y)
    check(not any(cll.matvec(law_rows_b(2, 0)[0], cll.vec_of(F2, 2, law_rows_b(2, 0)[1], law_rows_b(2, 0)[2]))),
          "W1 b=0: 2E_2 - X^2 solves the additive 0-law")
    G2 = cll.E_of(F2, 2)
    check(mult_law_holds(G2, 2, 0), "W1 b=0: E(2E_2 - X^2) solves F(X+Y) = F(X)F(Y) virtually")

    # W2: Theorem B on genuine censuses and on lattice bases
    mult1 = lambda G, K, n, m: w.rhs_mult(G, K, n, m)
    mult2 = lambda G, K, n, m: fg.rhs_mult_m(G, K, n, m, 2)
    censuses = []
    N1 = min(NMAX, 5)
    s, _, _ = w.search(1, N1, mult1, 1); w.DEAD.clear(); censuses.append((-1, 1, N1, s))
    N2 = min(NMAX, 4)
    s, _, _ = w.search(1, N2, mult2, 1); w.DEAD.clear(); censuses.append((-2, 1, N2, s))
    s, _, _ = w.search(2, 3, mult2, 1); w.DEAD.clear(); censuses.append((-2, 2, 3, s))
    mut_nu = 0
    for b, c, N, sols in censuses:
        ok = okc = 0
        for G in sols:
            F = cll.E_inv(G, N)
            al = cll.a_seq(F, N)
            cG = cll.a_seq(G, N)
            okc += c_from_alpha(al) == cG
            o = orbit_counts(F, N)
            ok += o == predicted_orbits(cG, b)
            mut_nu += o != predicted_orbits(cG, b, nu)
        check(ok == okc == len(sols), f"W2 b={b} c={c}: orbit counts of Log G = Theorem B ({ok}/{len(sols)})")
        # the congruence for c_n mod Z, read from Theorem B, on every census vector
        resid = set()
        for G in sols:
            cG = cll.a_seq(G, N)
            for n in range(2, N + 1):
                r = -sum(lam(n // j, -b) * cG[j - 1] for j in divisors(n) if j < n) / (-b)
                check((cG[n - 1] - r).denominator == 1, f"W2 b={b}: c_{n} = -(1/q) sum lambda c_j mod Z")
            resid.add(tuple(str(x - math.floor(x)) for x in cG))
        print(f"W2 b={b} c={c}: {ok}/{len(sols)} solutions satisfy Theorem B through degree {N}; "
              f"c mod Z: {sorted(resid)}  ({time.time() - t0:.1f}s)")
    for b in BS:
        N = deg[b]
        rows, offs, tot, ker = lat[b][N][:4]
        ok = 0
        for v in ker:
            F = cll.species_of(v, N, offs)
            al = cll.a_seq(F, N)
            o = orbit_counts(F, N)
            if b == 0:
                ok += o == al
            else:
                ok += o == predicted_orbits(c_from_alpha(al), b)
        check(ok == len(ker), f"W2 b={b}: Theorem B on the basis of A_{N}")
        print(f"W2 b={b}: Theorem B holds on all {ok} basis vectors of A_{N}")

    # mutations
    det = []
    det.append(mut_nu > 0)                                   # necklaces in place of primitive necklaces
    for b in (1, -1, -2):                                    # rows of the (b+1)-law against Log of a b-solution
        N = 3
        rows, offs, tot = law_rows_b(N, b + 1)
        G = next(iter(known_solutions(b, N).values()))
        det.append(any(cll.matvec(rows, cll.vec_of(cll.E_inv(G, N), N, offs, tot))))
    det.append(not mult_law_holds(known_solutions(1, 3)["(1+1X)^1"], 3, 2))  # (1+X) against the 2-law
    hn_differs = [(b, D) for b in BS for D in range(1, deg[b] + 1)
                  if not same_lattice(lat[b][D][5], lat[b][D][6])]
    print(f"M: {sum(det)}/{len(det)} mutations detected; orbit-count lattice O differs from P at {hn_differs}")
    check(all(det), "M mutations detected")

    print(f"\n{NCHECK[0]} checks, {len(FAIL)} failures, {time.time() - t0:.1f}s")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
