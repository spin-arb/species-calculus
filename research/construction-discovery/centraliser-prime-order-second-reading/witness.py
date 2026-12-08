"""Second-reader witness for library/laws/centraliser-prime-order.md.

Written without reading the first reader's witness.py, cp.py or the mark engine.
Species are explicit finite structure sets with transport of structures; marks
are fixed-point counts of enumerated structures.  Pure Python (fractions).
Usage: python3 -I witness.py

S1  Lemma 1 by brute force: f_{F∘G}(z,y) = f_F(f_G(z,y), g(y)), p = 2, 3, 5,
    n <= 6, F∘G enumerated (set partitions, G on blocks, F on the blocks).
S2  Lemma 1' (new, cyclic groups of any order): f^(m)_{F∘G} = f^(m)_F(H) with
    H_k = f^(m/k)_G(z_{k e} : e | m/k) for k | m; m = 4, 6 (and 2, 3), n <= 6.
S3  Proposition 2: the t-linear coefficient of f_{F∘(X + tW)} (t = 0..3,
    W = E_2, X^2, interpolated from enumerations) is nu_W(f_F), p = 2, 3, n <= 5.
S4  Logarithm: nu_xi computed from Phi_G = (f_G, g) by a weight-by-weight formal
    logarithm; exp(nu_xi) = Phi_G; f_xi(z, 0) = w(z) = one-variable log of g.
S5  Residues rho(G) of the table, from enumerated exponential series, and the
    k = 2 closed form 1 - 2|G[3]|/(3|G[2]|^2).
S6  Theorem 3 (c): with Psi_{r0} = 1, the Psi-recursion in Q((z))[[y]] built from
    the full f_xi gives Psi'_{r0+k-1} = -c_k r0 / w(z) + (no residue from other
    terms), so the obstruction is -c_k r0 rho; zero exactly when rho = 0.
S7  Truncated vertical PDE, own Gaussian elimination: for rho != 0, every
    solution phi in y.Q[z,y] of weight <= D has lowest weight > D - p(k-1).
S8  Theorem 4: L_+ is free (f = g(z)); f_xi = w(z); pole orders of Psi along
    y^{r0+m(k-1)} are exactly m(k-1) with the leading-coefficient recursion.
S9  Corollary 5: G = X + E_2, H = G∘G and G∘G∘G enumerated: f_H = exp(t nu_xi)(z),
    t = |H[2]|; same for the exponential series.
S10 U_4 = E_2 X^2 - 2 E_2^2: zero exponential series, C_2 series -z^2 y/2 - y^2/2.
S11 (evidence, new) vertical system at C_m, m = 4, 6, 8, 9, assuming vanishing at
    proper divisors: for X + E_2 and X + C_3 every truncated solution has lowest
    weight > D - m(k-1) (D = 16, 20); the bound fails for L_+ (rho = 0) at m = 6.
controls  dropping p^q (S1); the two-variable law read at m = 4 (S2); the
    rho != 0 bound applied to L_+ at p = 5 (S7) and at C_6 (S11): each must fail.
"""
import sys, time, itertools
from fractions import Fraction as Fr
from math import factorial

T0 = time.time()
CHECKS = {}
def ok(sec, cond, msg):
    CHECKS[sec] = CHECKS.get(sec, 0) + 1
    if not cond:
        print("FAIL", sec, msg); sys.exit(1)

# ----------------------------------------------------------------- species
def K(x):
    if isinstance(x, frozenset):
        return (1, tuple(sorted(K(y) for y in x)))
    return (0, x)

class Set_:
    def __init__(s, k=None): s.k = k
    def structs(s, U):
        return [frozenset(U)] if (s.k is None or len(U) == s.k) else []
    def act(s, x, P): return frozenset(P[u] for u in x)

class Lin:  # X^k (k given) or L (k None)
    def __init__(s, k=None, nonempty=False): s.k, s.ne = k, nonempty
    def structs(s, U):
        if s.k is not None and len(U) != s.k: return []
        if s.ne and not U: return []
        return list(itertools.permutations(U))
    def act(s, x, P): return tuple(P[u] for u in x)

class Cyc:
    def __init__(s, k=None): s.k = k
    @staticmethod
    def canon(t):
        if not t: return t
        i = min(range(len(t)), key=lambda j: K(t[j]))
        return t[i:] + t[:i]
    def structs(s, U):
        if not U or (s.k is not None and len(U) != s.k): return []
        U = sorted(U, key=K)
        return [(U[0],) + r for r in itertools.permutations(U[1:])]
    def act(s, x, P): return Cyc.canon(tuple(P[u] for u in x))

class Sum:
    def __init__(s, *parts): s.parts = parts   # (multiplicity, species)
    def structs(s, U):
        out = []
        for i, (mult, F) in enumerate(s.parts):
            for c in range(mult):
                out += [(i, c, x) for x in F.structs(U)]
        return out
    def act(s, x, P):
        i, c, y = x
        return (i, c, s.parts[i][1].act(y, P))

class Prod:
    def __init__(s, F, G): s.F, s.G = F, G
    def structs(s, U):
        out = []
        U = list(U)
        for r in range(len(U) + 1):
            for A in itertools.combinations(U, r):
                B = [u for u in U if u not in A]
                for a in s.F.structs(tuple(A)):
                    for b in s.G.structs(tuple(B)):
                        out.append((frozenset(A), a, b))
        return out
    def act(s, x, P):
        A, a, b = x
        return (frozenset(P[u] for u in A), s.F.act(a, P), s.G.act(b, P))

def set_partitions(U):
    U = list(U)
    if not U:
        yield []; return
    first, rest = U[0], U[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]

class Comp:
    def __init__(s, F, G): s.F, s.G = F, G
    def structs(s, U):
        out = []
        for part in set_partitions(U):
            blocks = [frozenset(b) for b in part]
            gs = [s.G.structs(tuple(sorted(b, key=K))) for b in blocks]
            if any(not g for g in gs): continue
            fs = s.F.structs(tuple(blocks))
            if not fs: continue
            for choice in itertools.product(*gs):
                gm = frozenset(zip(blocks, choice))
                for f in fs:
                    out.append((gm, f))
        return out
    def act(s, x, P):
        gm, f = x
        Pb = {}
        newgm = []
        for b, g in gm:
            nb = frozenset(P[u] for u in b)
            Pb[b] = nb
            newgm.append((nb, s.G.act(g, {u: P[u] for u in b})))
        return (frozenset(newgm), s.F.act(f, Pb))

def perm_of_type(lengths):
    """permutation of range(n) with the given cycle lengths."""
    P, i = {}, 0
    for L in lengths:
        cyc = list(range(i, i + L))
        for j in range(L): P[cyc[j]] = cyc[(j + 1) % L]
        i += L
    return P, i

_cache = {}
def structures(F, n):
    key = (id(F), n)
    if key not in _cache: _cache[key] = (F, F.structs(tuple(range(n))))  # F kept alive: ids stay unique
    return _cache[key][1]

def fix(F, lengths):
    P, n = perm_of_type(lengths)
    return sum(1 for x in structures(F, n) if F.act(x, P) == x)

# ----------------------------------------------------------- polynomials
def divisors(m): return [d for d in range(1, m + 1) if m % d == 0]

def mark_series(F, m, N):
    """f^(m)_F as {exponent tuple over divisors(m): Fraction}, weight <= N."""
    D = divisors(m)
    out = {}
    def rec(i, e, w):
        if i == len(D):
            lengths = [d for d, a in zip(D, e) for _ in range(a)]
            c = fix(F, lengths)
            if c:
                den = 1
                for d, a in zip(D, e): den *= factorial(a) * d ** a
                out[tuple(e)] = Fr(c, den)
            return
        a = 0
        while w + a * D[i] <= N:
            rec(i + 1, e + [a], w + a * D[i]); a += 1
    rec(0, [], 0)
    return out

def weight(e, D): return sum(a * d for a, d in zip(e, D))

def padd(A, B, s=1):
    C = dict(A)
    for k, v in B.items():
        C[k] = C.get(k, 0) + s * v
        if C[k] == 0: del C[k]
    return C

def pmul(A, B, D, N):
    C = {}
    for ka, va in A.items():
        wa = weight(ka, D)
        for kb, vb in B.items():
            if wa + weight(kb, D) > N: continue
            k = tuple(x + y for x, y in zip(ka, kb))
            C[k] = C.get(k, 0) + va * vb
    return {k: v for k, v in C.items() if v}

def pscale(A, c): return {k: c * v for k, v in A.items() if c * v}

def compose(f, H, D, N):
    """f(H_0, H_1, ...) with H_i polys (no constant term), truncated at weight N."""
    one = {tuple(0 for _ in D): Fr(1)}
    powcache = {}
    def pw(i, a):
        if (i, a) not in powcache:
            powcache[(i, a)] = one if a == 0 else pmul(pw(i, a - 1), H[i], D, N)
        return powcache[(i, a)]
    out = {}
    for e, c in f.items():
        t = one
        for i, a in enumerate(e):
            t = pmul(t, pw(i, a), D, N)
            if not t: break
        out = padd(out, pscale(t, c))
    return out

def pdiff(A, i):
    out = {}
    for k, v in A.items():
        if k[i]:
            k2 = list(k); k2[i] -= 1
            out[tuple(k2)] = v * k[i]
    return out

def apply_vf(comps, h, D, N):
    """vector field sum_i comps[i] d/dz_i applied to h."""
    out = {}
    for i, c in enumerate(comps):
        if c: out = padd(out, pmul(c, pdiff(h, i), D, N))
    return out

def exp_vf(comps, h, D, N):
    out, term, j = dict(h), dict(h), 1
    while term:
        term = pscale(apply_vf(comps, term, D, N), Fr(1, j))
        out = padd(out, term); j += 1
    return out

# ------------------------------------------------------------------ species
X = Lin(1); E = Set_(); E2 = Set_(2); E3 = Set_(3); X2 = Lin(2); X3 = Lin(3)
C3 = Cyc(3); L = Lin(); Lp = Lin(nonempty=True); C = Cyc()
XE2 = Prod(X, E2)
G_XE2 = Sum((1, X), (1, E2))
NMAX = 6

# ------------------------------------------------------------------ S1, S2
def lemma_check(F, G, m, N, sec):
    D = divisors(m)
    fFG = mark_series(Comp(F, G), m, N)
    fF = mark_series(F, m, N)
    H = []
    for k in D:
        Dk = divisors(m // k)
        fG = mark_series(G, m // k, N)   # weight in own grading <= N
        h = {}
        for e, c in fG.items():
            if weight(e, Dk) * k > N: continue
            E_ = [0] * len(D)
            for ee, a in zip(Dk, e): E_[D.index(k * ee)] = a
            h[tuple(E_)] = c
        H.append(h)
    rhs = compose(fF, H, D, N)
    ok(sec, fFG == rhs, f"m={m} F={F} G={G}")

pairs = [(E, G_XE2), (C, E2), (L, Lp), (Sum((1, X2), (1, C3)), Sum((1, X), (1, X2))),
         (E2, Sum((1, X), (2, E2))), (C3, Lp), (E, Sum((1, X), (1, C3)))]
for F, G in pairs:
    for p in (2, 3, 5):
        lemma_check(F, G, p, NMAX, "S1")
    for m in (4, 6):
        lemma_check(F, G, m, NMAX, "S2")

# M1-style control: dropping p^q in the normalisation must break S1
def mut_m1():
    F, G, p = C, E2, 2
    def ms(Fs):
        return {k: v * p ** k[1] for k, v in mark_series(Fs, p, NMAX).items()}
    D = [1, p]
    fG = ms(G); g = {(0, k[0]): v for k, v in mark_series(G, 1, NMAX // p).items()}
    return ms(Comp(F, G)) != compose(ms(F), [fG, g], D, NMAX)
ok("controls", mut_m1(), "dropping p^q not detected")
# composite control: the prime-type two-variable law must FAIL at m = 4
def mut_composite():
    F, G = C, G_XE2
    D4 = divisors(4)
    f4 = mark_series(Comp(F, G), 4, NMAX)
    # two-variable reading at m = 4, x_2 forced to 0
    two = {(e[0], e[2]): v for e, v in f4.items() if e[1] == 0}
    fF = {(e[0], e[2]): v for e, v in mark_series(F, 4, NMAX).items() if e[1] == 0}
    fG = {(e[0], e[2]): v for e, v in mark_series(G, 4, NMAX).items() if e[1] == 0}
    g = {(0, k[0]): v for k, v in mark_series(G, 1, NMAX).items() if 4 * k[0] <= NMAX}
    return two != compose(fF, [fG, g], [1, 4], NMAX)
ok("controls", mut_composite(), "prime-type law at m = 4 not refuted")

# ------------------------------------------------------------------ S3
def interp_linear(vals):
    """vals[t] for t = 0..d (polynomial of degree <= d): coefficient of t."""
    d = len(vals) - 1
    # Lagrange: derivative at 0
    out = Fr(0)
    for j in range(d + 1):
        # l_j'(0)
        others = [i for i in range(d + 1) if i != j]
        den = 1
        for i in others: den *= (j - i)
        # l_j(t) = prod (t - i)/den; derivative at 0
        s = Fr(0)
        for r in others:
            prod = 1
            for i in others:
                if i != r: prod *= (0 - i)
            s += prod
        out += vals[j] * s / den
    return out

for W in (E2, X2):
    for F in (E, C, L, C3):
        for p in (2, 3):
            N = 5
            vals = []
            for t in range(4):
                G = Sum((1, X), (t, W)) if t else X
                vals.append(mark_series(Comp(F, G), p, N))
            keys = set().union(*vals)
            lin = {k: interp_linear([v.get(k, 0) for v in vals]) for k in keys}
            lin = {k: v for k, v in lin.items() if v}
            D = [1, p]
            fF = mark_series(F, p, N); fW = mark_series(W, p, N)
            w = {(0, k[0]): v for k, v in mark_series(W, 1, N).items() if p * k[0] <= N}
            ok("S3", lin == apply_vf([fW, w], fF, D, N), f"Prop 2 F={F} W={W} p={p}")

# ------------------------------------------------------------------ S4 log
def formal_log(Phi, D, N):
    """vector field nu (one component per variable) with exp(nu)(z_i) = Phi[i]."""
    nv = len(D)
    nu = [dict() for _ in range(nv)]
    for wt in range(2, N + 1):
        for i in reversed(range(nv)):   # triangular: later variables first
            zi = {tuple(1 if j == i else 0 for j in range(nv)): Fr(1)}
            cur = exp_vf(nu, zi, D, N)
            diff = padd(Phi[i], cur, -1)
            part = {k: v for k, v in diff.items() if weight(k, D) == wt}
            nu[i] = padd(nu[i], part)
    return nu

def series1(F, N):  # exponential series as {(j,): coef}
    return {k: v for k, v in mark_series(F, 1, N).items()}

def big_series(G, m, N):
    """f^(m)_G to weight N.  Enumeration is used up to n = 6; the species
    used beyond that are either of degree <= 3 (so exact) or L_+, which is
    free with |L_+[n]| = n!, so f^(m)_{L+} = sum_{n>=1} z_1^n exactly."""
    if G is Lp:
        return {tuple([n] + [0] * (len(divisors(m)) - 1)): Fr(1) for n in range(1, N + 1)}
    return mark_series(G, m, min(N, NMAX))

def two_var_map(G, p, N):
    fG = big_series(G, p, N)
    g = {(0, k[0]): v for k, v in big_series(G, 1, N // p).items()}
    return fG, g

LOGS = {}
for name, G in [("X+E2", G_XE2), ("X+C3", Sum((1, X), (1, C3))), ("X+X^2", Sum((1, X), (1, X2))),
                ("L+", Lp)]:
    for p in (2, 3):
        N = 9 if p == 2 else 9
        D = [1, p]
        Phi = two_var_map(G, p, N)
        nu = formal_log(list(Phi), D, N)
        ok("S4", exp_vf(nu, {(1, 0): Fr(1)}, D, N) == Phi[0], f"exp log z {name} p={p}")
        ok("S4", exp_vf(nu, {(0, 1): Fr(1)}, D, N) == Phi[1], f"exp log y {name} p={p}")
        ok("S4", all(k[0] == 0 for k in nu[1]), f"y-component depends on y only {name}")
        w1 = formal_log([big_series(G, 1, N)], [1], N)[0]
        ok("S4", {(k[0],): v for k, v in nu[0].items() if k[1] == 0} == w1, f"f_xi(z,0)=w {name} p={p}")
        ok("S4", {(k[1],): v for k, v in nu[1].items()} == {k: v for k, v in w1.items() if p * k[0] <= N},
           f"y-comp = w(y) {name} p={p}")
        LOGS[(name, p)] = (nu, w1, Phi)

# ------------------------------------------------------------------ S5 residues
def residue_inv(w):
    """Res_{x=0} 1/w for w = {(j,): c}."""
    k = min(j for (j,) in w)
    ck = w[(k,)]
    u = {j - k: c / ck for (j,), c in w.items() if j > k}
    # coefficient of x^{k-1} in 1/(1+u)
    inv = [Fr(0)] * k; inv[0] = Fr(1)
    for n in range(1, k):
        inv[n] = -sum(u.get(j, 0) * inv[n - j] for j in range(1, n + 1))
    return inv[k - 1] / ck

table = [("X+E2", Sum((1, X), (1, E2)), Fr(1)), ("X+X^2", Sum((1, X), (1, X2)), Fr(1)),
         ("X+E2+E3", Sum((1, X), (1, E2), (1, E3)), Fr(1, 3)),
         ("X+C3", Sum((1, X), (1, C3)), Fr(3, 2)), ("X+X.E2", Sum((1, X), (1, XE2)), Fr(3, 2)),
         ("X+3E3", Sum((1, X), (3, E3)), Fr(3, 2)),
         ("L+", Lp, Fr(0)), ("X+X^2+X^3", Sum((1, X), (1, X2), (1, X3)), Fr(0)),
         ("X+X^2+6E3", Sum((1, X), (1, X2), (6, E3)), Fr(0)),
         ("X+2E2+6E3", Sum((1, X), (2, E2), (6, E3)), Fr(0))]
for name, G, rho in table:
    s = series1(G, 5)
    w = formal_log([s], [1], 5)[0]
    k = min(j for (j,) in w)
    ok("S5", w[(k,)] == s[(k,)], f"lowest term of w {name}")
    r = residue_inv(w)
    ok("S5", r == rho, f"rho {name}: {r} vs {rho}")
    if k == 2:
        n2 = s[(2,)] * 2; n3 = s.get((3,), 0) * 6
        ok("S5", r == 1 - Fr(2) * n3 / (3 * n2 ** 2), f"closed form {name}")
    # depends only on g up to degree 2k-1: perturb degree 2k
    s2 = dict(s); s2[(2 * k,)] = s2.get((2 * k,), 0) + 7
    w2 = formal_log([s2], [1], 2 * k + 1)[0]
    ok("S5", residue_inv(w2) == r, f"rho ignores degree 2k {name}")

# ------------------------------------------------------------------ S6 obstruction
# Laurent arithmetic in z: dict exponent -> Fraction, truncated above ZT.
ZT = 14
def lmul(a, b):
    c = {}
    for i, x in a.items():
        for j, y in b.items():
            if i + j <= ZT: c[i + j] = c.get(i + j, 0) + x * y
    return {k: v for k, v in c.items() if v}
def linv(a):
    v = min(a); c0 = a[v]
    u = {i - v: x / c0 for i, x in a.items()}
    inv = {0: Fr(1)}
    for n in range(1, ZT + v + 1):
        s = -sum(u.get(j, 0) * inv.get(n - j, 0) for j in range(1, n + 1))
        if s: inv[n] = s
    return {i - v: x / c0 for i, x in inv.items() if i - v <= ZT}
def ladd(a, b, s=1):
    c = dict(a)
    for k, v in b.items():
        c[k] = c.get(k, 0) + s * v
        if c[k] == 0: del c[k]
    return c
def lder(a): return {i - 1: i * x for i, x in a.items() if i}
def lint(a):
    """antiderivative without constant; returns (series, residue)."""
    return {i + 1: x / (i + 1) for i, x in a.items() if i != -1}, a.get(-1, 0)

def ymul(A, B, S):  # series in y with Laurent coeffs, lists up to index S
    C = [dict() for _ in range(S + 1)]
    for i, a in enumerate(A):
        if not a: continue
        for j, b in enumerate(B):
            if i + j > S or not b: continue
            C[i + j] = ladd(C[i + j], lmul(a, b))
    return C
def yinv(A, S):
    a0inv = linv(A[0])
    R = [dict() for _ in range(S + 1)]; R[0] = a0inv
    for n in range(1, S + 1):
        s = {}
        for j in range(1, n + 1):
            if A[j] and R[n - j]: s = ladd(s, lmul(A[j], R[n - j]))
        R[n] = lmul(s, {k: -v for k, v in a0inv.items()})
    return R

def fxi_y_series(nu, S):
    """f_xi as list over powers of y of Laurent dicts in z."""
    A = [dict() for _ in range(S + 1)]
    for (a, q), c in nu[0].items():
        if q <= S: A[q][a] = A[q].get(a, 0) + c
    return A

def psi_recursion(f, wy, r0, S, stop_at_residue=True):
    """Solve Psi_z = -w(y) (Psi f)_y / f^2 with Psi_{r0} = 1, constants of
    integration 0.  Returns list of Psi_s and the first (s, residue) obstruction."""
    inv2 = yinv(ymul(f, f, S), S)
    Psi = [dict() for _ in range(S + 1)]
    Psi[r0] = {0: Fr(1)}
    obstruction = None
    for s in range(r0 + 1, S + 1):
        phi = ymul(Psi, f, S)
        phiy = [dict() for _ in range(S + 1)]
        for i in range(1, S + 1):
            phiy[i - 1] = {k: i * v for k, v in phi[i].items()}
        rhs = ymul(ymul([({0: c} if c else {}) for c in wy], phiy, S), inv2, S)
        r = {k: -v for k, v in rhs[s].items()}
        Psi[s], res = lint(r)
        if res and obstruction is None:
            obstruction = (s, res, r)
            if stop_at_residue: break
    return Psi, obstruction

for name, p in [("X+E2", 2), ("X+E2", 3), ("X+C3", 2), ("X+X^2", 2), ("L+", 2)]:
    nu, w1, _ = LOGS[(name, p)]
    k = min(j for (j,) in w1); ck = w1[(k,)]
    rho = residue_inv(w1)
    for r0 in (1, 2):
        S = r0 + k - 1
        f = fxi_y_series(nu, S)
        wy = [w1.get((j,), Fr(0)) for j in range(S + 1)]
        Psi, obs = psi_recursion(f, wy, r0, S, stop_at_residue=False)
        for s in range(r0 + 1, r0 + k - 1):
            ok("S6", not Psi[s], f"Psi_s constant (=0 here) below r0+k-1 {name}")
        # compare the y^{r0+k-1} right side with -c_k r0 / w(z)
        winv = linv({j: c for (j,), c in w1.items()})
        target = {i: -ck * r0 * v for i, v in winv.items()}
        got = obs[2] if obs else None
        if rho != 0:
            ok("S6", obs is not None and obs[0] == r0 + k - 1 and obs[1] == -ck * r0 * rho,
               f"obstruction {name} p={p} r0={r0}")
            # exact through z^0 (the polar part, which carries the residue);
            # higher terms depend on the truncation of w
            ok("S6", {i: v for i, v in got.items() if i <= 0} == {i: v for i, v in target.items() if i <= 0},
               f"Psi' = -c_k r0/w {name} p={p} r0={r0}")
        else:
            ok("S6", obs is None or obs[0] > r0 + k - 1, f"no obstruction at r0+k-1 when rho=0 {name}")

# ------------------------------------------------------------------ S7 truncated PDE
def nullspace(rows, ncols):
    rows = [dict(r) for r in rows]
    piv = {}
    order = []
    for r in rows:
        for c, pr in piv.items():
            if c in r:
                f = r[c]
                for cc, vv in pr.items():
                    r[cc] = r.get(cc, 0) - f * vv
                    if r[cc] == 0: del r[cc]
        if not r: continue
        c = min(r); f = r[c]
        r = {cc: vv / f for cc, vv in r.items()}
        for c2 in list(piv):
            pr = piv[c2]
            if c in pr:
                g = pr[c]
                for cc, vv in r.items():
                    pr[cc] = pr.get(cc, 0) - g * vv
                    if pr[cc] == 0: del pr[cc]
        piv[c] = r
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for fc in free:
        v = {fc: Fr(1)}
        for c, pr in piv.items():
            if fc in pr: v[c] = -pr[fc]
        basis.append(v)
    return basis

def truncated_pde(G, p, Dw, tag):
    """unknowns phi = sum u_{a,q} z^a y^q (q >= 1, a + p q <= Dw);
    equations: weight <= Dw + k - 1 of f phi_z + w(y) phi_y - phi f_z."""
    s = big_series(G, 1, Dw + 6)
    w1 = formal_log([s], [1], Dw + 6)[0]
    k = min(j for (j,) in w1)
    N = Dw + k - 1
    D = [1, p]
    Phi = two_var_map(G, p, N + 1)
    nu = formal_log(list(Phi), D, N + 1)
    f = nu[0]; wy = nu[1]; fz = pdiff(f, 0)
    mons = [(a, q) for q in range(1, Dw // p + 1) for a in range(0, Dw - p * q + 1)]
    idx = {m: i for i, m in enumerate(mons)}
    eqs = {}
    for m, i in idx.items():
        ph = {m: Fr(1)}
        img = padd(padd(pmul(f, pdiff(ph, 0), D, N), pmul(wy, pdiff(ph, 1), D, N)),
                   pmul(ph, fz, D, N), -1)
        for e, c in img.items():
            eqs.setdefault(e, {})[i] = c
    basis = nullspace(list(eqs.values()), len(mons))
    low = [min(mons[c][0] + p * mons[c][1] for c in v) for v in basis]
    return low, k

for name, G in [("X+E2", G_XE2), ("X+C3", Sum((1, X), (1, C3))), ("X+X.E2", Sum((1, X), (1, XE2)))]:
    for p, Dw in [(2, 16), (3, 18), (5, 20)]:
        low, k = truncated_pde(G, p, Dw, name)
        ok("S7", all(l > Dw - p * (k - 1) for l in low), f"rho!=0 bound {name} p={p} D={Dw}: {low}")
low, k = truncated_pde(Lp, 5, 15, "L+")
ok("controls", not all(l > 15 - 5 * (k - 1) for l in low), "rho=0 bound for L+ at p=5 should fail")


# ------------------------------------------------------------------ S11 composite C_m
# Vertical system at C_m given vanishing at every proper divisor (the inductive
# hypothesis): nu_xi(phi) = phi d f_xi/dz_1, phi vanishing on every restriction
# to a proper divisor.  Computational evidence only.
def cm_map(G, m, N):
    D = divisors(m)
    comps = []
    for d in D:
        Dk = divisors(m // d)
        fG = big_series(G, m // d, N)
        h = {}
        for e, c in fG.items():
            if weight(e, Dk) * d > N: continue
            E_ = [0] * len(D)
            for ee, a in zip(Dk, e): E_[D.index(d * ee)] = a
            h[tuple(E_)] = c
        comps.append(h)
    return comps

def vertical_cm(G, m, Dw, k):
    D = divisors(m)
    N = Dw + k - 1
    Phi = cm_map(G, m, N + 1)
    nu = formal_log(Phi, D, N + 1)
    f = nu[0]; fz = pdiff(f, 0)
    # allowed monomials: vanish on every restriction to a proper divisor m' of m
    def allowed(e):
        for mp in D[:-1]:
            if all(e[i] == 0 for i, d in enumerate(D) if mp % d != 0):
                return False
        return True
    mons = []
    def rec(i, e, w):
        if i == len(D):
            if allowed(e): mons.append(tuple(e))
            return
        a = 0
        while w + a * D[i] <= Dw:
            rec(i + 1, e + [a], w + a * D[i]); a += 1
    rec(0, [], 0)
    eqs = {}
    for i, mo in enumerate(mons):
        ph = {mo: Fr(1)}
        img = padd(apply_vf(nu, ph, D, N), pmul(ph, fz, D, N), -1)
        for e, c in img.items():
            eqs.setdefault(e, {})[i] = c
    basis = nullspace(list(eqs.values()), len(mons))
    return sorted(min(weight(mons[c], D) for c in v) for v in basis), len(mons)


for name, G, k in [("X+E2", G_XE2, 2), ("X+C3", Sum((1, X), (1, C3)), 3)]:
    for m in (4, 6, 8, 9):
        for Dw in (16, 20):
            low, nm = vertical_cm(G, m, Dw, k)
            ok("S11", all(l > Dw - m * (k - 1) for l in low), f"C_{m} bound {name} D={Dw}: {low}")
            print(f"  S11 {name} m={m} D={Dw}: {nm} unknowns, lowest weights of solutions {low[:4]}")
low, nm = vertical_cm(Lp, 6, 20, 2)
ok("controls", not all(l > 20 - 6 for l in low), "L+ (rho = 0) at C_6 should violate the bound")

# ------------------------------------------------------------------ S8 free
for p in (2, 3):
    fL = mark_series(Lp, p, NMAX)
    ok("S8", all(q == 0 for (a, q) in fL), f"L+ free at p={p}")
    nu, w1, _ = LOGS[("L+", p)]
    ok("S8", all(q == 0 for (a, q) in nu[0]), f"f_xi = w(z) for L+ p={p}")
k = 2
w1 = formal_log([big_series(Lp, 1, 8)], [1], 8)[0]
ck = w1[(2,)]
for r0 in (1, 2, 3):
    S = r0 + 3 * (k - 1)
    f = [dict() for _ in range(S + 1)]; f[0] = {j: c for (j,), c in w1.items()}
    wy = [w1.get((j,), Fr(0)) for j in range(S + 1)]
    Psi, obs = psi_recursion(f, wy, r0, S, stop_at_residue=False)
    beta = Fr(1)
    for m in (1, 2, 3):
        Ps = Psi[r0 + m * (k - 1)]
        ok("S8", Ps and min(Ps) == -m * (k - 1), f"pole order chain r0={r0} m={m}")
        beta = beta * (r0 + (m - 1) * (k - 1)) / (m * (k - 1))
        ok("S8", Ps[-m * (k - 1)] == beta, f"beta recursion r0={r0} m={m}")
    ok("S8", -min(Psi[r0 + 3]) > k, f"pole order exceeds k at m=3, r0={r0}")

# ------------------------------------------------------------------ S9 corollary
G = G_XE2
GG = Comp(G, G); GGG = Comp(G, GG)
for p in (2, 3):
    nu, w1, _ = LOGS[("X+E2", p)]
    D = [1, p]
    for t, H in [(2, GG), (3, GGG)]:
        fH = mark_series(H, p, NMAX)
        ok("S9", Fr(fix(H, [1, 1]), 2) == t * Fr(fix(G, [1, 1]), 2), f"t = |H[2]| for t={t}")
        tnu = [pscale(c, t) for c in nu]
        ok("S9", exp_vf(tnu, {(1, 0): Fr(1)}, D, NMAX) == fH, f"f_H = exp(t nu)(z) t={t} p={p}")
        h = {(0, k[0]): v for k, v in series1(H, NMAX // p).items()}
        ok("S9", exp_vf(tnu, {(0, 1): Fr(1)}, D, NMAX) == h, f"series of H t={t} p={p}")

# ------------------------------------------------------------------ S10 U_4
a = mark_series(Prod(E2, X2), 2, 4); b = mark_series(Prod(E2, E2), 2, 4)
U4 = padd(a, b, -2)
ok("S10", U4 == {(2, 1): Fr(-1, 2), (0, 2): Fr(-1, 2)}, f"U4 C2 series {U4}")
ok("S10", all(q > 0 for (z, q) in U4), "U4 exponential series zero")

tot = sum(CHECKS.values())
print("checks per section:", dict(sorted(CHECKS.items())))
print(f"total {tot} checks, 0 failures, {time.time() - T0:.1f} s")
