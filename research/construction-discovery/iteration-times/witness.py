"""Finite checks for library/laws/iteration-times.md.

Pure Python (fractions only).  Nothing here takes an expected value from the
record's proofs except where a check states the closed form it tests.  Ranges
are printed with each check.

One-variable layer (free species: F = sum f_n X^n has ordinary series sum f_n x^n
and exponential series the same, F∘G free with series f∘g):
W1  greedy completion for the numerical semigroup <2,3>: k = x + x^2 - x^3 + ...,
    k_m = max(0, ceil(-B_2/2), ceil(-B_3/3)); k^{o2}, k^{o3} have coefficients in
    N to degree N1; k has -1 at x^3; g = k^{o2}: its rational half-iterate is k
    (square root computed independently, degree by degree); times n/2 (n <= 12)
    with coefficients in N to degree N1 are exactly n != 1.
W2  the ordinary family k = x + x^2 - c x^3: [x^3] k^{on} = n(n - 1 - c)
    (c <= 4, n <= 12); greedy completion for generators c+1..2c+1, times exact
    to degree N2.
W3  the semigroup <2,5>: certificate k = x + x^2 - x^3 + 2x^4 - 5x^5; k^{o2} and
    k^{o5} non-negative through degree 5, k and k^{o3} negative within degree 5;
    greedy completion; times n/2, n <= 14, exact to degree N2.
W4  divisibility of the time set: for g = x + c x^2 + ..., the time-t iterate
    has x^2 coefficient t c; g = x + 2x^2: times n/2 with n odd <= 9 fail
    within degree 14 (a negative or non-integral coefficient).
Species layer (marks: |F[n]^K| for K running over subgroup classes of S_n, the
complete invariant of an S_n-set; composition by Q-invariant partitions, as in
research/construction-discovery/commuting-species/witness.py W4a):
W5  marks -> multiplicities inversion and the mark formula for F∘G checked
    against explicit products/known composites ((X+E_2)∘(X+E_2)).
W6  triangularity: (R^{o r})_n - r R_n does not depend on R_n (r = 2, 3; n <= 5;
    random rational virtual R).
W7  rational virtual roots: the square root of (X+E_2)^{o2} is X + E_2 to degree
    5; X + 2E_2 has root X + E_2 - (1/2) X.E_2 + ... (no species root).
W8  the cycle index does not decide roots: A = X + X.E_2 + C_3,
    D = 2E_3 + X^3 - 2X.E_2 - C_3 (Z_D = 0), G = A∘A + D is a species with
    Z_G = Z_{A∘A}; the cycle-index square root of Z_G equals Z_A to weight 5;
    the Burnside square root of G has R_3 = E_3 + (1/2)X^3 + (1/2)C_3.
W9  truncated time tests (degree <= 5) for several non-free G: times n/d.
Mutations (each must be detected):
    M1  W8 deciding existence of the root from the cycle index -> G passes.
    M2  W1 greedy with the n = 3 constraint only -> k^{o2} gets a negative
        coefficient within degree N1.
    M3  W7 solving R_n with coefficient 1 instead of r -> R∘R != G.
"""
import itertools, sys, time
from fractions import Fraction as Fr
from math import factorial

T0 = time.time()
checks = 0
MUT = None

def ok(cond, msg):
    global checks
    checks += 1
    if not cond:
        print(("MUTATION %s, expected failure: " % MUT) if MUT else "FAIL: ", msg)
        if MUT is None: sys.exit(1)
        raise AssertionError(msg)

def ceil_div(a, b):
    """ceil(a/b) for b > 0, a a Fraction or int."""
    q = Fr(a) / b
    return -((-q.numerator) // q.denominator)

# ================================================================ one variable
def smul(a, b, N):
    r = [0] * (N + 1)
    for i, x in enumerate(a[:N + 1]):
        if x:
            for j, y in enumerate(b[:N + 1 - i]):
                if y: r[i + j] += x * y
    return r

def scomp(a, b, N):  # a(b(x)), b[0] = 0
    r = [0] * (N + 1); p = [1] + [0] * N
    for i in range(N + 1):
        if i > 0: p = smul(p, b, N)
        if i < len(a) and a[i]:
            r = [r[j] + a[i] * p[j] for j in range(N + 1)]
    return r

def sit(k, n, N):
    r = [0, 1] + [0] * (N - 1)
    for _ in range(n): r = scomp(k, r, N)
    return r

def sroot(g, r, N):
    """the unique rational h = x + ... with h^{o r} = g (degree by degree)."""
    h = [0, 1] + [0] * (N - 1)
    for m in range(2, N + 1):
        h[m] = 0
        rest = sit(h, r, m)[m]
        h[m] = Fr(g[m] - rest, r)
    return h

def greedy(start, gens, N, only=None):
    k = list(start) + [0] * (N + 1 - len(start))
    use = gens if only is None else only
    for m in range(len(start), N + 1):
        k[m] = 0
        lo = 0
        for a in use:
            B = sit(k, a, m)[m]
            lo = max(lo, ceil_div(-B, a))
        k[m] = lo
    return k

def nonneg_int(s): return all(Fr(c).denominator == 1 and c >= 0 for c in s)

def times_exact(k, q, nmax, N):
    """set of n <= nmax with k^{on} in N[[x]] to degree N (k integral)."""
    return {n for n in range(nmax + 1) if nonneg_int(sit(k, n, N))}

def semigroup(gens, upto):
    S = {0}
    for n in range(1, upto + 1):
        if any(n >= g and n - g in S for g in gens): S.add(n)
    return S

N1 = 22
N2 = 16

def w1(only=None):
    k = greedy([0, 1, 1, -1], (2, 3), N1, only)
    ok(min(sit(k, 2, N1)) >= 0 and min(sit(k, 3, N1)) >= 0, f"W1 k^o2, k^o3 not in N to degree {N1}")
    ok(k[3] == -1, "W1 k has no negative coefficient")
    g = sit(k, 2, N1)
    h = sroot(g, 2, N1)
    ok(h == k, "W1 half-iterate of g is not k")
    # times n/2: the n-th iterate of the half-iterate
    T = {n for n in range(13) if nonneg_int(sit(h, n, N1))}
    ok(T == set(range(13)) - {1}, f"W1 times {sorted(T)}")
    # the x^2 coefficient of g is 2, so times lie in (1/2)N; the time-1/3 iterate is not integral
    h3 = sroot(g, 3, 8)
    ok(not nonneg_int(h3), "W1 a third-iterate is a series in N")
    print(f"W1 <2,3>: greedy k = {k[:8]}... (to degree {N1}); k^o2, k^o3 in N[[x]] to degree {N1}; "
          f"times n/2 of g = k^o2 in N to degree {N1}: n in {sorted(T)}; time 1/3 not integral")

def w2():
    for c in range(1, 5):
        k0 = [0, 1, 1, -c]
        for n in range(13):
            ok(sit(k0, n, 3)[3] == n * (n - 1 - c), f"W2 cubic coefficient c={c} n={n}")
        gens = tuple(range(c + 1, 2 * c + 2))
        k = greedy(k0, gens, N2)
        T = times_exact(k, None, 3 * c + 3, N2)
        exp = {0} | set(range(c + 1, 3 * c + 4))
        ok(T == exp, f"W2 c={c} times {sorted(T)}")
    print(f"W2 ordinary family: [x^3] k^on = n(n-1-c) for c <= 4, n <= 12; greedy completions give exactly "
          f"{{0}} u [c+1, 3c+3] among n <= 3c+3, to degree {N2}")

def w3():
    k0 = [0, 1, 1, -1, 2, -5]
    for a in (2, 5): ok(min(sit(k0, a, 5)) >= 0, f"W3 generator {a} negative through degree 5")
    for gp in (1, 3): ok(min(sit(k0, gp, 5)) < 0, f"W3 gap {gp} not negative within degree 5")
    k = greedy(k0, (2, 5), N2)
    T = {n for n in range(15) if nonneg_int(sit(k, n, N2))}
    ok(T == semigroup((2, 5), 14) & set(range(15)), f"W3 times {sorted(T)}")
    print(f"W3 <2,5>: certificate {k0}; greedy completion {k[:9]}...; exponents n <= 14 in N to degree {N2}: {sorted(T)}")

def w4():
    g = [0, 1, 2] + [0] * 12
    bad = []
    for n in (1, 3, 5, 7, 9):
        h = sroot(sit(g, n, 14), 2, 14)
        ok(h[2] == n, "W4 x^2 coefficient")
        neg = [m for m in range(15) if h[m] < 0]
        frac = [m for m in range(15) if Fr(h[m]).denominator != 1]
        ok(neg or frac, f"W4 time {n}/2 passes to degree 14")
        bad.append((n, neg[:1], frac[:1]))
    print(f"W4 g = x + 2x^2: time n/2 has x^2 coefficient n; odd n <= 9 fail within degree 14 "
          f"(first negative / non-integral degree): {bad}")

# ================================================================ marks
NMAX = 5
def compose_p(p, q): return tuple(p[i] for i in q)
def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
def closure(gens, n):
    e = tuple(range(n)); G = {e}; fr = [e]
    while fr:
        x = fr.pop()
        for g in gens:
            y = compose_p(g, x)
            if y not in G: G.add(y); fr.append(y)
    return frozenset(G)
def conj(H, g):
    gi = inverse(g)
    return frozenset(compose_p(compose_p(g, h), gi) for h in H)

SYM = {n: list(itertools.permutations(range(n))) for n in range(NMAX + 1)}
def classes(n):
    Sn = SYM[n]; cls = {}; reps = []
    def addc(H, gens):
        if H in cls: return
        cid = len(reps); reps.append((H, gens))
        for g in Sn: cls[conj(H, g)] = cid
    addc(closure([], n), [])
    cyc = {}
    for g in Sn: cyc.setdefault(closure([g], n), g)
    i = 0
    while i < len(reps):
        H, gens = reps[i]
        for C, g in cyc.items():
            if C <= H: continue
            addc(closure(gens + [g], n), gens + [g])
        i += 1
    return cls, reps
CLS, REPS = {}, {}
for n in range(NMAX + 1):
    CLS[n], REPS[n] = classes(n)

_markc = {}
def mol_mark(n, hid, K):
    key = (n, hid, K)
    if key not in _markc:
        H = REPS[n][hid][0]; c = 0
        for g in SYM[n]:
            gi = inverse(g)
            if all(compose_p(compose_p(gi, x), g) in H for x in K): c += 1
        _markc[key] = c // len(H)
    return _markc[key]

def mark(F, n, K):
    return sum(m * mol_mark(n, h, K) for h, m in F.get(n, {}).items())

def setparts(s):
    s = list(s)
    if not s: yield []; return
    first, rest = s[0], s[1:]
    for p in setparts(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p
PARTS = {n: [[frozenset(b) for b in p] for p in setparts(range(n))] for n in range(NMAX + 1)}

def relabel(group, pts):
    pts = sorted(pts); idx = {u: i for i, u in enumerate(pts)}
    return frozenset(tuple(idx[g[u]] for u in pts) for g in group)

def comp_mark(F, G, N, Q):
    """|(F∘G)[N]^Q| by Q-invariant partitions (G[empty] = empty)."""
    tot = 0
    for pi in PARTS[N]:
        bset = set(pi)
        if any(frozenset(q[x] for x in b) not in bset for q in Q for b in pi): continue
        b = len(pi); bi = {blk: i for i, blk in enumerate(pi)}
        Qbar = frozenset(tuple(bi[frozenset(q[x] for x in blk)] for blk in pi) for q in Q)
        mF = mark(F, b, Qbar)
        if mF == 0: continue
        prod = mF; seen = set()
        for blk in pi:
            if blk in seen: continue
            orb = {frozenset(q[x] for x in blk) for q in Q}
            seen |= orb
            st = [q for q in Q if frozenset(q[x] for x in blk) == blk]
            prod *= mark(G, len(blk), relabel(st, blk))
            if prod == 0: break
        tot += prod
    return tot

def solve(Mrows, rhs):
    """solve x . M = rhs (M square, rows = molecular classes)."""
    n = len(rhs)
    A = [[Fr(Mrows[h][j]) for h in range(n)] + [Fr(rhs[j])] for j in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c] / A[c][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [A[c][n] / A[c][c] for c in range(n)]

MT = {n: [[mol_mark(n, h, K) for K, _ in REPS[n]] for h in range(len(REPS[n]))] for n in range(NMAX + 1)}

def from_marks(n, marks):
    x = solve(MT[n], marks)
    return {h: v for h, v in enumerate(x) if v != 0}

def comp(F, G, N=NMAX):
    return {n: from_marks(n, [comp_mark(F, G, n, K) for K, _ in REPS[n]]) for n in range(1, N + 1)}

def sadd(A, B, s=1):
    r = {}
    for n in set(A) | set(B):
        d = dict(A.get(n, {}))
        for h, m in B.get(n, {}).items():
            d[h] = d.get(h, 0) + s * m
        d = {h: m for h, m in d.items() if m != 0}
        if d: r[n] = d
    return r

def iterate(R, r, N=NMAX):
    out = {1: {ID_X[1]: 1}}
    for _ in range(r): out = comp(R, out, N)
    return out

def is_species(F): return all(Fr(m).denominator == 1 and m >= 0 for d in F.values() for m in d.values())

def cls_of(n, gens): return CLS[n][closure([tuple(g) for g in gens], n)]
ID_X = {n: cls_of(n, []) for n in range(NMAX + 1)}
ID_E = {n: cls_of(n, list(SYM[n])) for n in range(1, NMAX + 1)}
ID_C3 = cls_of(3, [(1, 2, 0)])
ID_XE2 = cls_of(3, [(1, 0, 2)])          # X.E_2: a transposition fixing one point

def eq(A, B): return sadd(A, B, -1) == {}

def root(G, r, N=NMAX, coef=None):
    """unique rational virtual R = X + ... with R^{o r} = G, degree by degree."""
    R = {1: {ID_X[1]: 1}}
    for n in range(2, N + 1):
        rest = iterate(R, r, n).get(n, {})
        D = sadd({n: G.get(n, {})}, {n: rest}, -1).get(n, {})
        R[n] = {h: Fr(m, coef if coef else r) for h, m in D.items()}
        if not R[n]: del R[n]
    return R

def Z_of(F, maxdeg):
    Z = {}
    for n in range(0, maxdeg + 1):
        for sig in SYM[n]:
            f = mark(F, n, closure([sig], n))
            if f:
                seen = set(); lam = []
                for i in range(n):
                    if i in seen: continue
                    j = i; c = 0
                    while j not in seen: seen.add(j); j = sig[j]; c += 1
                    lam.append(c)
                lam = tuple(sorted(lam, reverse=True))
                Z[lam] = Z.get(lam, 0) + Fr(f, factorial(n))
    return {m: c for m, c in Z.items() if c}

def w5():
    XE = {1: {ID_X[1]: 1}, 2: {ID_E[2]: 1}}
    C = comp(XE, XE)
    # (X+E_2)∘(X+E_2) = X + 2E_2 + X.E_2 + E_2∘E_2 (E_2∘E_2 has stabiliser D_4 in S_4)
    E2E2 = cls_of(4, [(1, 0, 2, 3), (2, 3, 0, 1)])
    exp = {1: {ID_X[1]: 1}, 2: {ID_E[2]: 2}, 3: {ID_XE2: 1}, 4: {E2E2: 1}}
    ok(eq(C, exp), f"W5 (X+E_2)o(X+E_2) = {C}")
    for n in range(1, NMAX + 1):
        for h in range(len(REPS[n])):
            ok(from_marks(n, MT[n][h]) == {h: 1}, "W5 marks inversion")
    print(f"W5 marks inversion on every molecular class of degree <= {NMAX}; (X+E_2)o(X+E_2) = X + 2E_2 + X.E_2 + E_2(E_2)")
    return exp

def w6():
    import random
    rnd = random.Random(7)
    for r in (2, 3):
        for trial in range(2):
            R = {1: {ID_X[1]: 1}}
            for n in range(2, NMAX + 1):
                R[n] = {h: Fr(rnd.choice([-3, -2, -1, 1, 2, 3]), rnd.randint(1, 3)) for h in range(len(REPS[n])) if rnd.random() < 0.5}
            for n in range(2, NMAX + 1):
                base = iterate({m: v for m, v in R.items() if m != n}, r, n).get(n, {})
                full = iterate(R, r, n).get(n, {})
                diff = sadd({n: full}, {n: base}, -1).get(n, {})
                ok(diff == {h: r * m for h, m in R.get(n, {}).items()}, f"W6 r={r} n={n}")
    print(f"W6 triangularity (R^o r)_n = r R_n + (terms in R_<n): r = 2, 3; n <= {NMAX}; random rational virtual R")

def w7(G2, coef=None):
    R = root(G2, 2, coef=coef)
    ok(eq(iterate(R, 2), G2), "W7 R∘R != G")
    ok(eq(R, {1: {ID_X[1]: 1}, 2: {ID_E[2]: 1}}), f"W7 root of (X+E_2)^o2 = {R}")
    G = {1: {ID_X[1]: 1}, 2: {ID_E[2]: 2}}
    R2 = root(G, 2)
    ok(eq(iterate(R2, 2), G), "W7 root of X + 2E_2 does not square back")
    ok(R2[3] == {ID_XE2: Fr(-1, 2)}, f"W7 R_3 for X+2E_2: {R2.get(3)}")
    print(f"W7 the rational square root of (X+E_2)^o2 is X + E_2 to degree {NMAX}; that of X + 2E_2 is X + E_2 - (1/2) X.E_2 + ... (no species root)")

def w8(by_cycle_index=False):
    A = {1: {ID_X[1]: 1}, 3: {ID_XE2: 1, ID_C3: 1}}
    D = {3: {ID_E[3]: 2, ID_X[3]: 1, ID_XE2: -2, ID_C3: -1}}
    ok(Z_of(D, 3) == {}, "W8 Z_D != 0")
    AA = comp(A, A)
    G = sadd(AA, D)
    ok(is_species(G), "W8 G is not a species")
    ok(Z_of(G, NMAX) == Z_of(AA, NMAX), "W8 Z_G != Z_(A∘A)")
    # cycle-index root: Z of the rational root equals Z_A (the cycle index root is unique and Z is a homomorphism)
    R = root(G, 2)
    ok(eq(iterate(R, 2), G), "W8 R∘R != G")
    ok(Z_of(R, NMAX) == Z_of(A, NMAX), "W8 Z of the root is not Z_A")
    ok(R[3] == {ID_E[3]: 1, ID_X[3]: Fr(1, 2), ID_C3: Fr(1, 2)}, f"W8 R_3 = {R.get(3)}")
    # M1: existence read off the cycle index (Z_R is the cycle index of the species A)
    exists = (Z_of(R, NMAX) == Z_of(A, NMAX)) if by_cycle_index else is_species(R)
    ok(not exists, "W8 root declared to exist")
    print(f"W8 A = X + X.E_2 + C_3, D = 2E_3 + X^3 - 2X.E_2 - C_3 (Z_D = 0): G = A∘A + D is a species with Z_G = Z_(A∘A) to degree {NMAX}; "
          f"its square root R has Z_R = Z_A but R_3 = E_3 + (1/2)X^3 + (1/2)C_3: no species root")

def w9():
    E2E2 = cls_of(4, [(1, 0, 2, 3), (2, 3, 0, 1)])
    cases = [("X+2E_2", {1: {ID_X[1]: 1}, 2: {ID_E[2]: 2}}, 2),
             ("X+2X^2", {1: {ID_X[1]: 1}, 2: {ID_X[2]: 2}}, 2),
             ("X+2C_3", {1: {ID_X[1]: 1}, 3: {ID_C3: 2}}, 2),
             ("X+3E_3", {1: {ID_X[1]: 1}, 3: {ID_E[3]: 3}}, 3),
             ("(X+E_2)^o2", {1: {ID_X[1]: 1}, 2: {ID_E[2]: 2}, 3: {ID_XE2: 1}, 4: {E2E2: 1}}, 2)]
    out = []
    for name, G, d in cases:
        R = root(G, d)
        ok(eq(iterate(R, d), G), f"W9 root {name}")
        Tn = [n for n in range(0, 2 * d + 1) if is_species(iterate(R, n))]
        out.append((name, d, Tn))
    exp = {"X+2E_2": [0, 2, 4], "X+2X^2": [0, 2, 4], "(X+E_2)^o2": [0, 1, 2, 3, 4]}
    for name, d, Tn in out:
        if name in exp: ok(Tn == exp[name], f"W9 {name} {Tn}")
    print(f"W9 truncated (degree <= {NMAX}) time tests, times n/d for n <= 2d: " + "; ".join(f"{nm}: n in {Tn} (d={d})" for nm, d, Tn in out))

def main():
    global MUT
    w1(); w2(); w3(); w4()
    G2 = w5(); w6(); w7(G2); w8(); w9(); w10()
    detected = []
    for name, fn in (("M1", lambda: w8(by_cycle_index=True)),
                     ("M2", lambda: w1(only=(3,))),
                     ("M3", lambda: w7(G2, coef=1))):
        MUT = name
        try:
            fn(); detected.append((name, False))
        except AssertionError:
            detected.append((name, True))
        except Exception as e:
            detected.append((name, f"error {e!r}"))
    MUT = None
    for name, d in detected:
        ok(d is True, f"mutation {name} not detected ({d})")
    print(f"mutations detected: {', '.join(n for n, d in detected if d is True)}")
    print(f"TOTAL {checks} checks, 0 failures, {time.time() - T0:.1f} s")


# ================================================================ W10 polynomial times
def newton(ys):
    d = [list(ys)]
    for i in range(1, len(ys)): d.append([d[-1][j + 1] - d[-1][j] for j in range(len(d[-1]) - 1)])
    return [d[i][0] for i in range(len(ys))]

def binom_q(t, j):
    b = Fr(1)
    for i in range(j): b = b * (t - i) / (i + 1)
    return b

def v2(x):
    x = Fr(x)
    if x == 0: return None
    v = 0; a, b = x.numerator, x.denominator
    while a % 2 == 0: a //= 2; v += 1
    while b % 2 == 0: b //= 2; v -= 1
    return v

def w10():
    # (a) free X + 2X^2: x^6 coefficient of the time-t iterate, Newton coefficients from t = 0..5
    g = [0, 1, 2] + [0] * 6
    co = newton([sit(g, t, 6)[6] for t in range(6)])
    ok(co == [0, 0, 0, 256, 2752, 3840], f"W10 Newton coefficients {co}")
    # degree <= 5 polynomial: the value at t = 6, 7 is predicted
    for t in (6, 7, 8):
        ok(sum(c * binom_q(t, j) for j, c in enumerate(co)) == sit(g, t, 6)[6], "W10 polynomial degree")
    for n in range(1, 40, 2):
        val = sum(c * binom_q(Fr(n, 2), j) for j, c in enumerate(co))
        ok(v2(val) == -1, f"W10 2-adic valuation at {n}/2")
        ok(val == sroot(sit(g, n, 6), 2, 6)[6], f"W10 polynomial value = root at {n}/2") if n <= 9 else None
    # (b) X + 2E_2: multiplicity of X.E_2 in degree 3 of the time-t iterate
    G = {1: {ID_X[1]: 1}, 2: {ID_E[2]: 2}}
    ys = [iterate(G, t, 3).get(3, {}).get(ID_XE2, 0) for t in range(4)]
    cob = newton(ys)
    ok(cob == [0, 0, 4, 0], f"W10 X+2E_2 Newton {cob}")
    for n in range(1, 40, 2):
        val = sum(c * binom_q(Fr(n, 2), j) for j, c in enumerate(cob))
        ok(val.denominator == 2, f"W10 X+2E_2 at {n}/2")
    ok(sum(c * binom_q(Fr(1, 2), j) for j, c in enumerate(cob)) == Fr(-1, 2), "W10 agrees with W7")
    print(f"W10 polynomial times: [x^6] (x+2x^2)^[t] = 256 C(t,3) + 2752 C(t,4) + 3840 C(t,5) "
          f"(checked at t = 6, 7, 8 and against square roots for odd n <= 9), 2-adic valuation -1 at t = n/2 for odd n < 40; "
          f"multiplicity of X.E_2 in (X+2E_2)^[t] is 4 C(t,2), half-integral at t = n/2 for odd n < 40")

if __name__ == "__main__":
    main()
