"""Finite checks for library/laws/centraliser-prime-order.md.

Pure Python (fractions only).  Uses cp.py (this directory) and the mark engine
research/construction-discovery/centraliser-lie-algebra/engine.py (read only).
Nothing here takes an expected value from the record's proofs, except where a
check is labelled as testing a proof step.  Ranges are printed with each check.
Usage: python3 -I witness.py

W1  composition law at C_p: f_{F∘G}(z,y) = f_F(f_G(z,y), g(y)) for random
    virtual Q-species F, G (G_1 = X), p = 2, 3, 5, degrees <= 6, against the
    engine's substitution at marks over all subgroup classes.
W2  Lie map: f_{delta_W F} = nu_W(f_F) with nu_W = f_W d/dz + w(y) d/dy, and the
    image of {A, B} is the bracket [nu_A, nu_B], p = 2, 3, 5, degrees <= 6.
W3  logarithms: the C_p series of W_G = log G (engine, degrees <= 6) equals the
    two-variable logarithm of the map (f_G, g), p = 2, 3, for four G.
W4  residues Res_0 1/w_G of the generator of the exponential series, from w_G
    computed by the two-variable logarithm; k = 2 closed form (a^2 - b)/a^2.
W5  vertical PDE  nu_xi(phi) = phi * d f_xi/dz,  phi in y.Q[z,y], unknowns of
    weight <= D (z weight 1, y weight p), equations of weight <= D + k - 1:
    for Res != 0 every solution has lowest weight > D - p(k - 1) (Theorem 3's
    obstruction lies within the truncation below that), p = 2, 3, 5.
W6  free G (proof step of Theorem 4): along y^{r0 + m(k-1)} the pole order of
    Psi = phi/w(z) is exactly m(k - 1), computed by Laurent arithmetic from the
    PDE with Psi_{r0} = 1, for L_+ and X + X^2 + X^3 (Res = 0), r0 = 1, 2, 3.
W7  degree-4 cross-check: the leading-kernel element U_4 = E_2.(X^2 - 2E_2) of
    substitution-lie-algebra has zero exponential series and non-zero C_2 marks
    (so its C_2 image is vertical and non-zero); (X+E_2)^{o2} has C_p series
    (f_G, g)∘(f_G, g).
Mutations (each must be detected):
    M1  drop the factor p^q in the normalisation of f_F -> W1 fails.
    M2  drop the y-dynamics w(y) d/dy from nu_xi in the vertical PDE -> W5 fails
        (the leading kernel c(y).f_xi survives at low weight).
    M3  apply the Res != 0 bound of W5 to L_+ (Res = 0) -> fails at p = 5.
"""
import sys, time, random
from fractions import Fraction as Fr
from math import factorial
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cp
from cp import Ring, series_of, exp_series, residue_inv, mul1
from engine import Sym, Marks, nullspace

T0 = time.time()
checks = 0
MUT = None
NMAX = 6

def ok(cond, msg):
    global checks
    checks += 1
    if not cond:
        print("FAIL:", msg)
        if MUT is None: sys.exit(1)
        raise AssertionError(msg)

S = Sym(NMAX); M = Marks(S)
add, scale = M.add, M.scale
X = M.X(); E2 = M.E(2); E3 = M.E(3)
X2 = {2: M.mol(2, [])}; X3 = {3: M.mol(3, [])}
C3 = {3: M.mol(3, [(1, 2, 0)])}; XE2 = {3: M.mol(3, [(1, 0, 2)])}

def series(A, p, N):
    """f_A, honouring mutation M1."""
    f = series_of(S, A, p, N)
    if MUT == "M1": f = {(a, q): c * p ** q for (a, q), c in f.items()}
    return f

def yser(A, p, N):
    return {(0, j): c for j, c in exp_series(S, A).items() if p * j <= N}

rng = random.Random(20261208)
def rnd(lo, hi):
    return {n: [Fr(rng.randint(-3, 3)) for _ in range(S.ncls(n))] for n in range(lo, hi + 1)}

# ------------------------------------------------------------------ W1, W2
def w1_w2():
    n1 = n2 = 0
    for p in (2, 3, 5):
        R = Ring(p, NMAX)
        for _ in range(3):
            F = rnd(1, NMAX); G = add(X, rnd(2, NMAX))
            lhs = series(M.comp(F, G, NMAX), p, NMAX)
            rhs = R.subst(series(F, p, NMAX), series(G, p, NMAX), yser(G, p, NMAX))
            ok(lhs == rhs, f"W1 composition law at C_{p}"); n1 += 1
            W = rnd(2, NMAX)
            lhs = series(M.delta(W, F, NMAX), p, NMAX)
            rhs = R.apply_field(series(W, p, NMAX), yser(W, p, NMAX), series(F, p, NMAX))
            ok(lhs == rhs, f"W2 derivation law at C_{p}"); n2 += 1
            A = rnd(2, NMAX); B = rnd(2, NMAX)
            br = M.bracket(A, B, NMAX)
            fa, fb, ya, yb = series(A, p, NMAX), series(B, p, NMAX), yser(A, p, NMAX), yser(B, p, NMAX)
            z_comp = R.add(R.apply_field(fa, ya, fb), R.apply_field(fb, yb, fa), -1)
            y_comp = R.add(R.apply_field(fa, ya, yb), R.apply_field(fb, yb, ya), -1)
            ok(series(br, p, NMAX) == z_comp and yser(br, p, NMAX) == y_comp, f"W2 bracket at C_{p}")
            n2 += 1
    print(f"W1 composition law: {n1} random pairs, p in (2,3,5), degrees <= {NMAX}: ok")
    print(f"W2 derivation and bracket laws: {n2} checks, p in (2,3,5), degrees <= {NMAX}: ok")

# ------------------------------------------------------------------ W3, W4
GS = [("X+E_2", add(X, E2)), ("X+X^2", add(X, X2)), ("X+C_3", add(X, C3)),
      ("X+X.E_2", add(X, XE2)), ("X+3E_3", add(X, scale(E3, 3))), ("X+E_2+E_3", add(add(X, E2), E3)),
      ("X+X^2+6E_3", add(add(X, X2), scale(E3, 6))), ("X+2E_2+6E_3", add(add(X, scale(E2, 2)), scale(E3, 6))),
      ("X+X^2+X^3", add(add(X, X2), X3))]

def generator(name, p, N):
    """(f_xi, w_xi(y)) for xi = log G, by the two-variable logarithm."""
    R = Ring(p, N)
    if name == "L_+":
        Pz = {(i, 0): Fr(1) for i in range(1, N + 1)}; Py = {(0, j): Fr(1) for j in range(1, N // p + 1)}
    else:
        G = dict(GS)[name]; Pz = series(G, p, N); Py = yser(G, p, N)
    return R.log_map(Pz, Py)

def w3_w4():
    for name, G in GS[:4]:
        W = M.log(G, NMAX)
        for p in (2, 3):
            fz, fy = generator(name, p, NMAX)
            ok(series(W, p, NMAX) == fz and yser(W, p, NMAX) == fy, f"W3 log at C_{p} for {name}")
    print(f"W3 C_p series of log G = two-variable log of (f_G, g): 4 species, p in (2,3), degrees <= {NMAX}: ok")
    out = []
    for name, _ in GS + [("L_+", None)]:
        fz, fy = generator(name, 2, 14)
        w = {j: c for (i, j), c in fy.items()}
        res = residue_inv(w); k = min(w)
        if k == 2:   # g = z + a z^2 + b z^3 + ..., read from the exponential series of G itself
            g = {1: 1, 2: 1, 3: 1} if name == "L_+" else exp_series(S, dict(GS)[name])
            a, b = Fr(g.get(2, 0)), Fr(g.get(3, 0))
            ok(res == (a * a - b) / (a * a), f"W4 k = 2 closed form for {name}")
        out.append(f"{name}: k={k}, Res={res}")
    want = {"X+E_2": 1, "X+X^2": 1, "X+C_3": Fr(3, 2), "X+X.E_2": Fr(3, 2), "L_+": 0, "X+X^2+6E_3": 0, "X+X^2+X^3": 0}
    for s in out:
        nm = s.split(":")[0]
        if nm in want: ok(s.endswith(f"Res={want[nm]}"), f"W4 printed residue {s}")
    print("W4 residues Res_0 1/w_G:", "; ".join(out))

# ------------------------------------------------------------------ W5
def vertical_kernel(fz, fy, p, D, k):
    R = Ring(p, D + k - 1)
    if MUT == "M2": fy = {}
    mons = [(a, b) for b in range(1, D // p + 1) for a in range(0, D - p * b + 1)]
    cols = []
    for m in mons:
        phi = {m: Fr(1)}
        cols.append(R.add(R.apply_field(fz, fy, phi), R.mul(phi, R.dz(fz)), -1))
    keys = sorted({kk for c in cols for kk in c})
    rows = [{j: cols[j].get(kk, 0) for j in range(len(mons))} for kk in keys]
    ns = nullspace(rows, len(mons))
    return [min(R.wt(mons[j]) for j in v) for v in ns]

def w5():
    rows = []
    cases = [(n, p) for n in ("X+E_2", "X+X^2", "X+C_3", "X+X.E_2", "X+3E_3", "X+E_2+E_3") for p in (2, 3, 5)]
    if MUT == "M3": cases = [("L_+", 5)]
    for name, p in cases:
        N = 22
        fz, fy = generator(name, p, N)
        k = min(j for (i, j) in fy)
        D = N - k + 1
        mins = vertical_kernel(fz, fy, p, D, k)
        ok(all(m > D - p * (k - 1) for m in mins), f"W5 {name} p={p}: lowest weights {mins} vs bound {D - p * (k - 1)}")
        rows.append(f"{name}/C_{p}: D={D}, lowest {sorted(mins)} > {D - p * (k - 1)}")
    print("W5 vertical PDE, survivors only above D - p(k-1):", "; ".join(rows))

# ------------------------------------------------------------------ W6
def laurent_mul(a, b, lo):
    r = {}
    for i, c in a.items():
        for j, d in b.items():
            r[i + j] = r.get(i + j, 0) + c * d
    return {k: v for k, v in r.items() if v and k >= lo}

def w6():
    rows = []
    for name in ("L_+", "X+X^2+X^3"):
        fz, fy = generator(name, 2, 40)
        w = {j: c for (i, j), c in fy.items()}   # exponential series of xi (one variable)
        k = min(w); ck = w[k]
        # 1/w as a Laurent series: x^-k/ck * sum (-u)^i
        u = {j - k: c / ck for j, c in w.items() if j > k}
        inv = {0: Fr(1)}; term = {0: Fr(1)}
        for _ in range(12):
            term = {e: v for e, v in mul1(term, {j: -c for j, c in u.items()}, 12).items()}
            for e, v in term.items(): inv[e] = inv.get(e, 0) + v
        inv = {e - k: v / ck for e, v in inv.items() if e <= 12}
        for r0 in (1, 2, 3):
            Psi = {r0: {0: Fr(1)}}
            mmax = 3 if k == 2 else 2
            top = r0 + mmax * (k - 1)
            for s in range(r0 + 1, top + 1):
                rhs = {}
                for j, cj in w.items():
                    src = s - j + 1
                    if src < r0 or src not in Psi: continue
                    t = laurent_mul(Psi[src], inv, -60)
                    for e, v in t.items(): rhs[e] = rhs.get(e, 0) - cj * src * v
                if rhs.get(-1, 0):          # a log would appear: Psi_s not Laurent (Res != 0 cases)
                    Psi[s] = None; break
                Psi[s] = {e + 1: v / (e + 1) for e, v in rhs.items() if v and e != -1 and e + 1 <= 4}
            poles = []
            for m in range(1, mmax + 1):
                s = r0 + m * (k - 1)
                P = Psi.get(s)
                pole = -min(P) if P else 0
                poles.append(pole)
                ok(pole == m * (k - 1), f"W6 {name} r0={r0}: pole of Psi_{s} is {pole}, expected {m * (k - 1)}")
            rows.append(f"{name} r0={r0}: poles {poles}")
        ok(mmax * (k - 1) > k, "W6 last pole exceeds k")
    print("W6 free G, pole order of Psi along y^{r0+m(k-1)} is m(k-1):", "; ".join(rows))

# ------------------------------------------------------------------ W7
def w7():
    U4 = add(M.mul(E2, add(X2, scale(E2, -2)), 4), {})
    U4 = {n: v for n, v in U4.items() if n == 4}
    ok(not exp_series(S, U4), "W7 U_4 has zero exponential series")
    f = series(U4, 2, 4)
    ok(bool(f) and all(q >= 1 for (a, q) in f), f"W7 U_4 has non-zero, vertical C_2 series {f}")
    G = add(X, E2); GG = M.comp(G, G, NMAX)
    for p in (2, 3):
        R = Ring(p, NMAX)
        Pz, Py = series(G, p, NMAX), yser(G, p, NMAX)
        ok(series(GG, p, NMAX) == R.subst(Pz, Pz, Py) and yser(GG, p, NMAX) == R.subst(Py, Pz, Py),
           f"W7 (X+E_2)^o2 at C_{p}")
    print(f"W7 U_4 = E_2.(X^2-2E_2): zero series, C_2 series {f}; (X+E_2)^o2 at C_2, C_3: ok")

def run_all():
    w1_w2(); w3_w4(); w5(); w6(); w7()

if __name__ == "__main__":
    run_all()
    print(f"{checks} checks, 0 failures ({time.time() - T0:.0f} s)")
    base = checks
    for mut, fn in (("M1", w1_w2), ("M2", w5), ("M3", w5)):
        MUT = mut
        try:
            fn(); print(f"mutation {mut}: NOT detected"); sys.exit(1)
        except AssertionError:
            print(f"mutation {mut}: detected")
    MUT = None
    print(f"total {time.time() - T0:.0f} s")
