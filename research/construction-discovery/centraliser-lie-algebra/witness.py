"""Finite checks for library/laws/substitution-lie-algebra.md.

Pure Python (fractions only), engine.py in this directory.  Species are
compared only by their marks at every subgroup class of S_n (a complete
invariant over Q).  Nothing here takes an expected value from the record's
proofs.  Ranges are printed with each check.  Usage: python3 -I witness.py

W1  substitution at marks agrees with plethysm of cycle indices (bll-2013
    Theorem 2.15 c) for several pairs, degrees <= 7.
W2  delta_W(F) (one t per K-orbit of non-singleton blocks) equals the
    t-linear coefficient of F∘(X + tW), interpolated from t = 0..4 with
    genuine W, degrees <= 7.
W3  structure: Leibniz rule for delta_W; exp(delta_log G)(X) = G and
    exp(2 delta_log G)(X) = G∘G; bracket identity
    [delta_A, delta_B](F) = delta_{delta_A B - delta_B A}(F); degrees <= 7.
W4  Lie centraliser of xi = log G for G = X+E_2, X+C_3, X+X.E_2, X+X^2:
    solutions V (degrees 2..6) of {xi, V} = 0 in degrees <= 7, projected to
    degrees <= M, are exactly the multiples of xi; the M reached is printed.
    Truncated iterates G^{o r} (r <= 3) commute with G in degrees <= 7.
W5  leading-order kernel: {V of degree n : V'.E_2 = X.V} has dimension
    c(n-2) - c(n-3) (c = subgroup classes of S_m) and equals E_2.ker(d/dX);
    C_3 likewise; n <= 6.
W6  second order: U_4 = E_2.(X^2 - 2E_2) (leading kernel) has no V_5 with
    {xi, U_4 + V_5} = 0 in degree 6 (G = X+E_2), while every lower-degree
    condition holds.
Mutations (each must be detected):
    M1  delta keeps only partitions with exactly one non-singleton block
        (ignores orbits of several blocks) -> exp(delta_log G)(X) != G.
    M2  bracket with a + sign -> xi is not in its own centraliser.
    M3  claim rigidity at the top unknown degree 6 -> fails (top degree is
        constrained only by equations beyond degree 7).
"""
import sys, time, itertools
from fractions import Fraction as Fr
from math import factorial
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
import engine
from engine import Sym, Marks, nullspace, rank, closure

T0 = time.time()
checks = 0
MUT = None
NMAX = 7

def ok(cond, msg):
    global checks
    checks += 1
    if not cond:
        print("FAIL:", msg)
        if MUT is None: sys.exit(1)
        raise AssertionError(msg)

S = Sym(NMAX); M = Marks(S)
print(f"subgroup classes of S_n, n <= {NMAX}: {[S.ncls(n) for n in range(NMAX + 1)]} "
      f"({time.time() - T0:.0f} s)")
ok([S.ncls(n) for n in range(NMAX + 1)] == [1, 1, 2, 4, 11, 19, 56, 96], "class counts (OEIS A000638)")

X = M.X(); E2 = M.E(2); E3 = M.E(3)
X2 = {2: M.mol(2, [])}
C3 = {3: M.mol(3, [(1, 2, 0)])}
XE2 = {3: M.mol(3, [(1, 0, 2)])}
add, scale = M.add, M.scale
GS = [("X+E_2", add(X, E2)), ("X+C_3", add(X, C3)), ("X+X.E_2", add(X, XE2)), ("X+X^2", add(X, X2))]

# ---------------------------------------------------------------- cycle-index layer (W1)
def zmul(a, b, N):
    r = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            if sum(m1) + sum(m2) > N: continue
            m = tuple(sorted(m1 + m2, reverse=True)); r[m] = r.get(m, 0) + c1 * c2
    return {m: c for m, c in r.items() if c}
def zadd(a, b, s=1):
    r = dict(a)
    for m, c in b.items():
        r[m] = r.get(m, 0) + s * c
        if not r[m]: del r[m]
    return r
def adams(a, i, N): return {tuple(i * x for x in m): c for m, c in a.items() if i * sum(m) <= N}
def pleth(F, H, N):
    out = {}
    for m, c in F.items():
        t = {(): Fr(c)}
        for i in m: t = zmul(t, adams(H, i, N), N)
        out = zadd(out, t)
    return out

def w1():
    pairs = [(add(E3, E2), add(X, E2)), (add(C3, XE2), add(X, C3)), (M.E(4), add(add(X, X2), E2)),
             ({4: M.mol(4, [(1, 2, 3, 0)])}, add(X, XE2))]
    n = 0
    for F, G in pairs:
        lhs = M.cycle_index(M.comp(F, G, NMAX))
        rhs = pleth(M.cycle_index(F), M.cycle_index(G), NMAX)
        rhs = {m: c for m, c in rhs.items() if 0 < sum(m) <= NMAX}
        ok(lhs == rhs, "W1 composition vs plethysm"); n += 1
    print(f"W1 substitution at marks = plethysm of cycle indices, {n} pairs, degrees <= {NMAX}")

def w2():
    cases = [(add(E3, E2), E2), (M.E(4), add(C3, X2)), (add(XE2, C3), add(E2, E3)), (M.E(5), E2)]
    for F, W in cases:
        vals = []
        for t in range(5):
            vals.append(M.comp(F, add(X, scale(W, Fr(t))), NMAX))
        # t-linear coefficient by Lagrange (degree in t is <= 4 for these degrees)
        lin = {}
        ts = list(range(5))
        for i, ti in enumerate(ts):
            # derivative at 0 of the Lagrange basis polynomial l_i
            others = [tj for tj in ts if tj != ti]
            denom = Fr(1)
            for tj in others: denom *= (ti - tj)
            # l_i(t) = prod (t - tj) / denom; l_i'(0) = sum_k prod_{j != k} (0 - tj) / denom
            d = Fr(0)
            for k in others:
                p = Fr(1)
                for tj in others:
                    if tj != k: p *= -tj
                d += p
            lin = add(lin, scale(vals[i], d / denom))
        dl = M.delta(W, F, NMAX)
        ok(M.add(lin, dl, -1) == {}, "W2 delta = t-linear coefficient")
    print(f"W2 delta_W(F) = d/dt F∘(X + tW) at 0 (interpolated, t = 0..4), {len(cases)} pairs, degrees <= {NMAX}")

def w3():
    A = add(E3, M.mul(X, E2, NMAX)); B = add(E2, C3)
    for name, G in GS:
        xi = M.log(G, NMAX)
        ok(M.add(M.exp_flow(xi, NMAX), G, -1) == {}, f"W3 exp log {name}")
        ok(M.add(M.exp_flow(xi, NMAX, 2), M.comp(G, G, NMAX), -1) == {}, f"W3 exp 2log {name}")
        lhs = M.delta(xi, M.mul(A, B, NMAX), NMAX)
        rhs = add(M.mul(M.delta(xi, A, NMAX), B, NMAX), M.mul(A, M.delta(xi, B, NMAX), NMAX))
        ok(M.add(lhs, rhs, -1) == {}, f"W3 Leibniz {name}")
    # bracket identity on a test F
    Aw = add(E2, C3); Bw = add(X2, E3); F = add(M.E(4), XE2)
    lhs = add(M.delta(Aw, M.delta(Bw, F, NMAX), NMAX), M.delta(Bw, M.delta(Aw, F, NMAX), NMAX), -1)
    rhs = M.delta(M.bracket(Aw, Bw, NMAX), F, NMAX)
    ok(M.add(lhs, rhs, -1) == {}, "W3 bracket identity")
    print(f"W3 Leibniz, exp(log G) = G, exp(2 log G) = G∘G for 4 G; [delta_A, delta_B] = delta_(A,B); degrees <= {NMAX}")

def centraliser(G, D, sign=-1):
    N = D - 1
    xi = M.log(G, D)
    cols = [(n, j) for n in range(2, N + 1) for j in range(S.ncls(n))]
    imgs = []
    for (n, j) in cols:
        e = {n: [Fr(int(i == j)) for i in range(S.ncls(n))]}
        imgs.append(M.add(M.delta(xi, e, D), M.delta(e, xi, D), sign))
    rows = [{c: imgs[c].get(d, [0] * S.ncls(d))[k] for c in range(len(cols))}
            for d in range(1, D + 1) for k in range(S.ncls(d))]
    return xi, cols, nullspace(rows, len(cols))

def proj_span(xi, cols, ns, m):
    idx = [c for c, (n, j) in enumerate(cols) if n <= m]
    vecs = [v for v in ({c: v[c] for c in idx if v.get(c)} for v in ns) if v]
    xv = {c: xi[n][j] for c, (n, j) in enumerate(cols) if n <= m and n in xi and xi[n][j]}
    if not vecs: return False
    return rank(vecs) == 1 and rank(vecs + [xv]) == 1

def w4(claim_top=False, sign=-1):
    reached = {}
    expect = {"X+E_2": 5, "X+C_3": 4, "X+X.E_2": 4, "X+X^2": 4}
    for name, G in GS:
        xi, cols, ns = centraliser(G, NMAX, sign)
        # xi itself is a solution
        xv = {c: xi[n][j] for c, (n, j) in enumerate(cols) if n in xi and xi[n][j]}
        ok(rank(ns + [xv]) == len(ns), f"W4 xi in centraliser of {name}")
        lo = 3 if name in ("X+C_3", "X+X.E_2") else 2
        top = NMAX - 1 if claim_top else expect[name]
        for m in range(lo, top + 1):
            ok(proj_span(xi, cols, ns, m), f"W4 {name} projection to degrees <= {m} is span(xi)")
        reached[name] = (top, len(ns))
        for r in (2, 3):
            It = G
            for _ in range(r - 1): It = M.comp(G, It, NMAX)
            ok(M.add(M.comp(G, It, NMAX), M.comp(It, G, NMAX), -1) == {}, f"W4 iterate {r} commutes {name}")
    print("W4 Lie centraliser, unknowns in degrees 2..6, equations in degrees <= 7: "
          + "; ".join(f"{k}: span(xi) through degree {v[0]} (solution space dim {v[1]})" for k, v in reached.items())
          + "; iterates r = 2, 3 commute through degree 7")

def kernel_dim(Gk, k, n):
    # V of degree n with V'.G_k - G_k'.V = 0, in degree n + k - 1
    cols = list(range(S.ncls(n)))
    Gkd = M.deriv(Gk, NMAX)
    imgs = []
    for j in cols:
        e = {n: [Fr(int(i == j)) for i in cols]}
        imgs.append(M.add(M.mul(M.deriv(e, NMAX), Gk, NMAX), M.mul(Gkd, e, NMAX), -1))
    d = n + k - 1
    rows = [{c: imgs[c].get(d, [0] * S.ncls(d))[r] for c in cols} for r in range(S.ncls(d))]
    return nullspace(rows, len(cols))

def w5():
    out = []
    for name, Gk, k in (("E_2", E2, 2), ("C_3", C3, 3)):
        for n in range(k + 2, NMAX - k + 2):
            ker = kernel_dim(Gk, k, n)
            c = S.ncls(n - k) - (S.ncls(n - k - 1) if n - k - 1 >= 0 else 0)
            ok(len(ker) == c, f"W5 leading kernel dim {name} degree {n}: {len(ker)} vs {c}")
            # E_2 . ker(d/dX) in degree n - k lies in the kernel and has full dimension
            kc = []
            for j in range(S.ncls(n - k)):
                e = {n - k: [Fr(int(i == j)) for i in range(S.ncls(n - k))]}
                kc.append(M.deriv(e, NMAX).get(n - k - 1, [0] * S.ncls(max(n - k - 1, 0))))
            rows = [{j: kc[j][r] for j in range(len(kc))} for r in range(S.ncls(n - k - 1))] if n - k - 1 >= 1 else []
            cs = nullspace(rows, len(kc))
            prods = []
            for v in cs:
                Cv = {n - k: [v.get(j, 0) for j in range(S.ncls(n - k))]}
                P = M.mul(Gk, Cv, NMAX).get(n, [0] * S.ncls(n))
                prods.append({i: x for i, x in enumerate(P) if x})
            kv = [{i: x for i, x in v.items()} for v in ker]
            ok(len(cs) == c and rank(prods) == c and rank(prods + kv) == c, f"W5 kernel = {name}.ker(d/dX) degree {n}")
            out.append(f"{name} deg {n}: {c}")
    print("W5 leading kernel {V : V'.G_k = G_k'.V} = G_k.ker(d/dX), dimension c(n-k) - c(n-k-1): " + ", ".join(out))

def w6():
    G = add(X, E2); D = 6
    xi = M.log(G, D)
    C = add(X2, scale(E2, Fr(-2)))
    ok(M.deriv(C, NMAX) == {}, "W6 (X^2 - 2E_2)' = 0")
    U4 = M.mul(E2, C, NMAX)
    base = M.bracket(xi, U4, D)
    ok(all(d >= 6 for d in base), "W6 {xi, U_4} vanishes below degree 6")
    # unknown V_5 enters degree 6 linearly; solve {xi, V_5}_6 = -{xi, U_4}_6
    cols = list(range(S.ncls(5)))
    imgs = []
    for j in cols:
        e = {5: [Fr(int(i == j)) for i in cols]}
        imgs.append(M.bracket(xi, e, D).get(6, [0] * S.ncls(6)))
    rhs = base.get(6, [0] * S.ncls(6))
    rows = []
    for r in range(S.ncls(6)):
        row = {c: imgs[c][r] for c in cols}; row[len(cols)] = rhs[r]; rows.append(row)
    sol = nullspace(rows, len(cols) + 1)
    solvable = any(v.get(len(cols)) for v in sol)
    ok(not solvable, "W6 U_4 has no degree-5 continuation")
    print("W6 G = X+E_2: U_4 = E_2.(X^2 - 2E_2) satisfies the bracket equation below degree 6 "
          "and admits no V_5 solving degree 6")

def mutations():
    global MUT
    detected = []
    # M1
    orig = Marks.delta
    def delta_bad(self, W, F, N):
        r = {}
        for n in range(1, N + 1):
            v = []
            for lst in self.data[n]:
                tot = Fr(0)
                for b, img, orbs in lst:
                    ns = [o for o in orbs if o[0] > 1]
                    if len(ns) != 1 or ns[0][2] != 1: continue
                    f = F.get(b)
                    if not f or not f[img]: continue
                    w = W.get(ns[0][0])
                    if w: tot += f[img] * w[ns[0][1]]
                v.append(tot)
            if any(v): r[n] = v
        return r
    MUT = "M1"; Marks.delta = delta_bad
    try:
        xi = M.log(add(X, E2), NMAX)
        ok(M.add(M.exp_flow(xi, NMAX), add(X, E2), -1) == {}, "M1 exp log")
    except AssertionError: detected.append("M1")
    Marks.delta = orig
    MUT = "M2"
    try: w4(sign=+1)
    except AssertionError: detected.append("M2")
    MUT = "M3"
    try: w4(claim_top=True)
    except AssertionError: detected.append("M3")
    MUT = None
    ok(detected == ["M1", "M2", "M3"], f"mutations detected {detected}")
    print("Mutations: " + "; ".join(f"{m} detected" for m in detected))

w1(); w2(); w3(); w4(); w5(); w6(); mutations()
print(f"{checks} checks, 0 failures, {time.time() - T0:.0f} s")
