"""Finite checks for library/laws/commuting-species.md.

Pure Python (fractions only).  Nothing here produces an expected value from the
record's proofs; the proofs are not used.  Range is printed with each check.

Power-sum layer (cycle-index series): a series is a dict {partition: Fraction},
a partition a non-increasing tuple of part sizes (the monomial p_lambda), weight
= sum of parts.  Plethysm F∘H substitutes p_i -> H[p_i] (H with p_j -> p_ij),
as in bll-2013 Theorem 2.15 c (proved in library/laws/substitution-exercises.md
§1 d).

W1  Lemma 2 (injectivity): E_k = sum_i x_i^k d/dx_i is injective on homogeneous
    polynomials of degree d >= 1 in m variables (k = 2, 3; m <= 4; d <= 4).
W2  Lie centraliser (Theorem 3 and observation O1): V = log of f -> f∘Z_G,
    exp(delta_V)(p1) = Z_G; the solutions W (weights 2..N) of
    [delta_V, delta_W](p1) = 0 in weights <= N, projected to weights <= M, are
    exactly the multiples of V for every M <= N - margin.  Free G: X+X^2,
    L_+ = X/(1-X), (X+X^2)∘(X+X^2), X+X^3, X+2X^2.  Non-free G (observation):
    X+E_2, X+C_3, X+X.E_2.  V depends on p1 only exactly for the free G.
W3  One-variable series (Theorem 4, Corollaries): the commuting series h with
    h_1 = 1 is determined by h_k; for t in N it is g^{∘t}; which
    t in (1/c_k)N, t <= 3, give coefficients in N up to degree 14.
W4  Species level, marks: (a) the invariant-partition mark formula for F∘G,
    cross-checked at cyclic subgroups against plethysm of cycle indices;
    (b) normal form (Theorem 1) for G = X+E_2 and G = X+X^2: all H_1 = aX
    (a <= 3), H_2 with multiplicities <= 3 commuting in degrees <= 3;
    (c) exhaustive for G = X+X^2: H = X + H_2 + H_3, H_2 = aX^2 + bE_2 (a <= 3,
    b <= 1), H_3 multiplicities <= 2: commuting in degrees <= 4 iff H is a
    truncated iterate; (d) an exotic truncation X + 2X^2 + 2X^3 + 2X^2.E_2
    commutes with X+X^2 in degrees <= 5 and has no virtual continuation H_5
    in degree 6.
Mutations (each must be detected):
    M1  W2 with only the p1-derivative terms of the bracket -> extra solutions.
    M2  W2 declaring X+E_2 free (expecting V to depend on p1 only) -> fails.
    M3  W4 (c) comparing labelled counts instead of marks -> non-iterates pass.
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
        print("FAIL:", msg)
        if MUT is None: sys.exit(1)
        raise AssertionError(msg)

# ---------------------------------------------------------------- partitions
def partitions(n, maxp=None):
    if maxp is None: maxp = n
    if n == 0: yield (); return
    for p in range(min(n, maxp), 0, -1):
        for rest in partitions(n - p, p):
            yield (p,) + rest

def monos(lo, hi):
    return [lam for w in range(lo, hi + 1) for lam in partitions(w)]

def wt(lam): return sum(lam)

# ---------------------------------------------------------------- series
def add(a, b, s=1):
    r = dict(a)
    for m, c in b.items():
        r[m] = r.get(m, 0) + s * c
        if r[m] == 0: del r[m]
    return r

def scale(a, s): return {m: c * s for m, c in a.items() if c * s != 0}

def mul(a, b, N):
    r = {}
    for m1, c1 in a.items():
        w1 = wt(m1)
        for m2, c2 in b.items():
            if w1 + wt(m2) > N: continue
            m = tuple(sorted(m1 + m2, reverse=True))
            r[m] = r.get(m, 0) + c1 * c2
    return {m: c for m, c in r.items() if c != 0}

def adams(a, i, N):
    return {tuple(i * x for x in m): c for m, c in a.items() if i * wt(m) <= N}

def pleth(F, H, N):
    """F∘H truncated at weight N."""
    Hi = {i: adams(H, i, N) for i in range(1, N + 1)}
    powc = {}
    def pw(i, e):
        if (i, e) not in powc:
            powc[(i, e)] = {(): Fr(1)} if e == 0 else mul(pw(i, e - 1), Hi[i], N)
        return powc[(i, e)]
    r = {}
    for m, c in F.items():
        if wt(m) > N: continue
        t = {(): Fr(c)}
        for i in set(m):
            t = mul(t, pw(i, m.count(i)), N)
        r = add(r, t)
    return r

def trunc(a, N): return {m: c for m, c in a.items() if wt(m) <= N}

def d_dp(a, i):
    r = {}
    for m, c in a.items():
        e = m.count(i)
        if e:
            l = list(m); l.remove(i)
            mm = tuple(l)
            r[mm] = r.get(mm, 0) + c * e
    return {m: c for m, c in r.items() if c != 0}

def deriv_apply(W, f, N, only_p1=False):
    """delta_W(f) = sum_i W[p_i] df/dp_i, truncated at N."""
    r = {}
    for i in range(1, N + 1):
        if only_p1 and i > 1: break
        df = d_dp(f, i)
        if not df: continue
        r = add(r, mul(adams(W, i, N), df, N))
    return r

def P1(): return {(1,): Fr(1)}

def series_from_coeffs(cs):  # sum c_n p1^n (free species)
    return {(1,) * n: Fr(c) for n, c in cs.items() if c}

def log_aut(ZG, N):
    """V with exp(delta_V)(p1) = ZG: log of A_G(f) = f∘ZG applied to p1."""
    u = P1(); V = {}
    for n in range(1, N + 1):
        u = add(trunc(pleth(u, ZG, N), N), u, -1)
        if not u: break
        V = add(V, scale(u, Fr((-1) ** (n + 1), n)))
    return V

def exp_der(V, N):
    t = P1(); r = P1()
    for n in range(1, N + 1):
        t = scale(deriv_apply(V, t, N), Fr(1, n))
        if not t: break
        r = add(r, t)
    return r

# ---------------------------------------------------------------- linear algebra
def nullspace(cols, nrows_keys):
    """cols: list of dict(row_key -> Fraction); return basis of kernel vectors."""
    rows = sorted(nrows_keys)
    ridx = {r: i for i, r in enumerate(rows)}
    n = len(cols)
    M = [[Fr(0)] * n for _ in rows]
    for j, c in enumerate(cols):
        for r, v in c.items(): M[ridx[r]][j] = v
    piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]; M[r] = [x / pv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = [Fr(0)] * n; v[f] = Fr(1)
        for i, pc in enumerate(piv): v[pc] = -M[i][f]
        basis.append(v)
    return basis

def rank(vecs):
    M = [list(v) for v in vecs]
    if not M: return 0
    r = 0; n = len(M[0])
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r

# ================================================================ W1
def w1():
    cnt = 0
    for k in (2, 3):
        for m in range(1, 5):
            for d in range(1, 5):
                mons = [e for e in itertools.product(range(d + 1), repeat=m) if sum(e) == d]
                cols = []
                for e in mons:
                    col = {}
                    for i in range(m):
                        if e[i]:
                            f = list(e); f[i] += k - 1
                            col[tuple(f)] = col.get(tuple(f), 0) + Fr(e[i])
                    cols.append(col)
                keys = set(); [keys.update(c) for c in cols]
                ns = nullspace(cols, keys)
                ok(not ns, f"W1 E_{k} not injective m={m} d={d}")
                cnt += 1
    print(f"W1 E_k injective on homogeneous degree 1..4, m <= 4 variables, k = 2, 3: {cnt} cases")

# ================================================================ W2
def centraliser(ZG, N, only_p1=False):
    V = log_aut(ZG, N)
    basis = monos(2, N)
    cols = []; keys = set()
    for mu in basis:
        W = {mu: Fr(1)}
        U = add(deriv_apply(V, W, N, only_p1), deriv_apply(W, V, N, only_p1), -1)
        U = trunc(U, N)
        cols.append(U); keys.update(U)
    ns = nullspace(cols, keys)
    return V, basis, ns

def proj_is_span_V(V, basis, ns, M):
    idx = [j for j, mu in enumerate(basis) if wt(mu) <= M]
    vecs = [[v[j] for j in idx] for v in ns]
    vecs = [v for v in vecs if any(x != 0 for x in v)]
    Vv = [V.get(basis[j], Fr(0)) for j in idx]
    r, rv = rank(vecs), rank([Vv])
    r2 = rank(vecs + [Vv])
    return r == rv == r2, r

FREE = {
    "X+X^2": series_from_coeffs({1: 1, 2: 1}),
    "L_+": series_from_coeffs({n: 1 for n in range(1, 13)}),
    "(X+X^2)o(X+X^2)": series_from_coeffs({1: 1, 2: 2, 3: 2, 4: 1}),
    "X+X^3": series_from_coeffs({1: 1, 3: 1}),
    "X+2X^2": series_from_coeffs({1: 1, 2: 2}),
}
NONFREE = {
    "X+E_2": {(1,): Fr(1), (1, 1): Fr(1, 2), (2,): Fr(1, 2)},
    "X+C_3": {(1,): Fr(1), (1, 1, 1): Fr(1, 3), (3,): Fr(2, 3)},
    "X+X.E_2": {(1,): Fr(1), (1, 1, 1): Fr(1, 2), (2, 1): Fr(1, 2)},
}

def w2(N=14, margin=None, only_p1=False, declare_free=()):
    out = []
    for name, ZG in list(FREE.items()) + list(NONFREE.items()):
        free = name in FREE or name in declare_free
        k = min(wt(m) for m in ZG if wt(m) > 1)
        V, basis, ns = centraliser(ZG, N, only_p1)
        ok(trunc(exp_der(V, N), N) == trunc(ZG, N), f"W2 exp(log) != G for {name}")
        p1only = all(set(m) == {1} for m in V)
        ok(p1only == free, f"W2 {name}: V depends on p1 only = {p1only}, free = {free}")
        best = 1
        for M in range(2, N + 1):
            good, r = proj_is_span_V(V, basis, ns, M)
            if good: best = M
            else: break
        ok(best >= (margin if margin is not None else 5), f"W2 {name}: projection to weight <= 5 not span(V) (best {best})")
        out.append(f"{name}: span(V) up to weight {best}")
    print(f"W2 Lie centraliser, weights 2..{N}:", "; ".join(out))

# ================================================================ W3
def ser_mul(a, b, N):
    r = [Fr(0)] * (N + 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[: N + 1 - i]): r[i + j] += x * y
    return r

def ser_comp(a, b, N):  # a(b(x)), b[0] = 0
    r = [Fr(0)] * (N + 1); pw = [Fr(1)] + [Fr(0)] * N
    for n in range(0, N + 1):
        if n:
            pw = ser_mul(pw, b, N)
        if a[n]:
            r = [x + a[n] * y for x, y in zip(r, pw)]
    return r

def commuting_series(g, hk, k, N):
    """the unique h = x + hk x^k + ... with h∘g = g∘h, degree by degree (h_j = 0 for 1 < j < k)."""
    h = [Fr(0)] * (N + 1); h[1] = Fr(1); h[k] = Fr(hk)
    ck = g[k]
    for n in range(k + 1, N + 1):  # coefficient n fixed by degree n+k-1
        # unknown h[n] enters degree n+k-1 with coefficient (n-k) ck
        D = n + k - 1
        if D > N:
            # extend working precision
            pass
        h[n] = Fr(0)
        NN = D
        hh = h + [Fr(0)] * (NN - N) if NN > N else h[: NN + 1]
        gg = g + [Fr(0)] * (NN - len(g) + 1) if NN >= len(g) else g[: NN + 1]
        e = [x - y for x, y in zip(ser_comp(gg, hh, NN), ser_comp(hh, gg, NN))]
        h[n] = e[D] / ((n - k) * ck)   # e = g∘h - h∘g has coefficient (k - n) ck on h[n]
    return h

def w3(N=14):
    gs = {"x+x^2": ({1: 1, 2: 1}, 2), "x/(1-x)": ({n: 1 for n in range(1, N + 1)}, 2),
          "(x+x^2)o(x+x^2)": ({1: 1, 2: 2, 3: 2, 4: 1}, 2), "x+x^3": ({1: 1, 3: 1}, 3),
          "x+2x^2": ({1: 1, 2: 2}, 2)}
    lines = []
    for name, (cs, k) in gs.items():
        g = [Fr(cs.get(n, 0)) for n in range(N + 1)]
        ck = g[k]
        it = [Fr(0)] * (N + 1); it[1] = Fr(1)
        integral = []; excluded = []
        for r in range(0, 4):
            h = commuting_series(g, r * ck, k, N)
            ok(h == it, f"W3 {name}: t = {r} is not g^{{o{r}}}")
            it = ser_comp(g, it, N)
        for num in range(0, int(3 * ck) + 1):
            t = Fr(num, int(ck))
            h = commuting_series(g, t * ck, k, N)
            e = [x - y for x, y in zip(ser_comp(g, h, N), ser_comp(h, g, N))]
            ok(all(x == 0 for x in e), f"W3 {name}: t={t} does not commute")
            bad = [(n, x) for n, x in enumerate(h) if x < 0 or x.denominator != 1]
            if not bad: integral.append(str(t))
            else: excluded.append(f"{t} (x^{bad[0][0]}: {bad[0][1]})")
        lines.append(f"{name}: t with coefficients in N to degree {N}: {', '.join(integral)}" + (f"; excluded: {', '.join(excluded)}" if excluded else ""))
    print("W3 one-variable centralisers (t <= 3 in (1/c_k)N):\n   " + "\n   ".join(lines))

# ================================================================ W4  (marks)
NMAX = 6
def compose(p, q): return tuple(p[i] for i in q)
def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
def closure(gens, n):
    e = tuple(range(n)); G = {e}; fr = [e]
    while fr:
        x = fr.pop()
        for g in gens:
            y = compose(g, x)
            if y not in G: G.add(y); fr.append(y)
    return frozenset(G)
def conj(H, g):
    gi = inverse(g)
    return frozenset(compose(compose(g, h), gi) for h in H)

SYM = {n: list(itertools.permutations(range(n))) for n in range(NMAX + 1)}
def classes(n):  # as in research/construction-discovery/product-cancellation/witness.py W1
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
REPS = {}
for n in range(NMAX + 1):
    REPS[n] = classes(n)[1]

_markc = {}
def mol_mark(n, hid, K):
    """|(S_n/H)^K| = #{g : g^-1 K g <= H} / |H| for H = REPS[n][hid]."""
    key = (n, hid, K)
    if key in _markc: return _markc[key]
    H = REPS[n][hid][0]
    c = 0
    for g in SYM[n]:
        gi = inverse(g)
        if all(compose(compose(gi, x), g) in H for x in K): c += 1
    _markc[key] = c // len(H)
    return _markc[key]

def mark(F, n, K):
    """F: dict n -> dict class id -> multiplicity (Fractions allowed: virtual)."""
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
    """|(F∘G)[N]^Q| by Q-invariant partitions."""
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

def prod_mark(F, G, N, Q):
    tot = 0
    for r in range(N + 1):
        for U in itertools.combinations(range(N), r):
            U = frozenset(U)
            if any(frozenset(q[x] for x in U) != U for q in Q): continue
            Uc = frozenset(range(N)) - U
            tot += mark(F, r, relabel(Q, U)) * mark(G, N - r, relabel(Q, Uc))
    return tot

def species_marks_eq(A, B, N):  # A, B: functions Q -> mark in degree N
    return all(A(H) == B(H) for H, _ in REPS[N])

# molecular ids by (n, label)
def cid(n, gens):
    cls, _ = classes(n)
    return cls[closure([tuple(g) for g in gens], n)]
CLS = {n: classes(n)[0] for n in range(NMAX + 1)}
def cls_of(n, gens): return CLS[n][closure([tuple(g) for g in gens], n)]
ID_X = {n: cls_of(n, []) for n in range(NMAX + 1)}                     # X^n
ID_E = {n: cls_of(n, [p for p in SYM[n]]) for n in range(1, NMAX + 1)}   # E_n
ID_C3 = cls_of(3, [(1, 2, 0)])

def Z_of(F, maxdeg):
    """cycle index from marks at cyclic subgroups (fix counts)."""
    Z = {}
    for n in range(0, maxdeg + 1):
        for sig in SYM[n]:
            K = closure([sig], n)
            f = mark(F, n, K)
            if f:
                # cycle type
                seen = set(); lam = []
                for i in range(n):
                    if i in seen: continue
                    j = i; c = 0
                    while j not in seen: seen.add(j); j = sig[j]; c += 1
                    lam.append(c)
                lam = tuple(sorted(lam, reverse=True))
                Z[lam] = Z.get(lam, 0) + Fr(f, factorial(n))
    return {m: c for m, c in Z.items() if c}

def w4a():
    # random-ish small species, cross-check comp marks at cyclic groups with plethysm
    G1 = {1: {ID_X[1]: 1}, 2: {ID_E[2]: 1, ID_X[2]: 1}}
    G2 = {1: {ID_X[1]: 1}, 3: {ID_C3: 1}}
    Fs = [{1: {ID_X[1]: 1}, 2: {ID_E[2]: 2}, 3: {ID_C3: 1, ID_E[3]: 1}},
          {2: {ID_X[2]: 1}, 4: {cls_of(4, [(1, 0, 3, 2), (2, 3, 0, 1)]): 1}},
          {1: {ID_X[1]: 2}, 3: {cls_of(3, [(1, 0, 2)]): 1}}]
    cnt = 0
    for F in Fs:
        for G in (G1, G2):
            ZF, ZG = Z_of(F, 5), Z_of(G, 5)
            Zc = trunc(pleth(ZF, ZG, 5), 5)
            for N in range(1, 6):
                for sig in SYM[N]:
                    K = closure([sig], N)
                    m = comp_mark(F, G, N, K)
                    seen = set(); lam = []
                    for i in range(N):
                        if i in seen: continue
                        j = i; c = 0
                        while j not in seen: seen.add(j); j = sig[j]; c += 1
                        lam.append(c)
                    lam = tuple(sorted(lam, reverse=True))
                    z = 1
                    for x in set(lam): z *= x ** lam.count(x) * factorial(lam.count(x))
                    ok(m == Zc.get(lam, 0) * z, f"W4a mark/plethysm mismatch N={N} lam={lam}")
                    cnt += 1
    print(f"W4a composition marks = plethysm at every permutation of degree <= 5: {cnt} checks")

def commute_deg(G, H, n, by_count=False):
    if by_count:
        e = tuple(range(n)); K = frozenset([e])
        return comp_mark(G, H, n, K) == comp_mark(H, G, n, K)
    return all(comp_mark(G, H, n, K) == comp_mark(H, G, n, K) for K, _ in REPS[n])

def w4b():
    res = {}
    for gname, G in (("X+E_2", {1: {ID_X[1]: 1}, 2: {ID_E[2]: 1}}), ("X+X^2", {1: {ID_X[1]: 1}, 2: {ID_X[2]: 1}})):
        sols = []
        for a in range(0, 4):
            for e2 in range(0, 4):
                for x2 in range(0, 4):
                    H = {1: {ID_X[1]: a}, 2: {ID_E[2]: e2, ID_X[2]: x2}}
                    if all(commute_deg(G, H, n) for n in (1, 2, 3)): sols.append((a, e2, x2))
        res[gname] = sols
    # Theorem 1: a in {0,1}; a = 0 forces H_2 = 0; a = 1 forces H_2 a multiple of G_2
    ok(res["X+E_2"] == [(0, 0, 0)] + [(1, e, 0) for e in range(4)], f"W4b X+E_2: {res['X+E_2']}")
    ok(res["X+X^2"] == [(0, 0, 0)] + [(1, 0, x) for x in range(4)], f"W4b X+X^2: {res['X+X^2']}")
    print(f"W4b normal form, H_1 = aX (a <= 3), H_2 multiplicities <= 3, degrees <= 3: X+E_2 -> {res['X+E_2']}; X+X^2 -> {res['X+X^2']}")

def w4c(by_count=False):
    G = {1: {ID_X[1]: 1}, 2: {ID_X[2]: 1}}
    sols = []; n3 = len(REPS[3])
    for a in range(0, 4):
        for b in range(0, 2):
            for ms in itertools.product(range(3), repeat=n3):
                H = {1: {ID_X[1]: 1}, 2: {ID_X[2]: a, ID_E[2]: b}, 3: {h: m for h, m in enumerate(ms) if m}}
                if all(commute_deg(G, H, n, by_count) for n in (2, 3, 4)):
                    sols.append((a, b, ms))
    # truncated iterates G^{o t}: X + t X^2 + t(t-1) X^3 (t(t-1) <= 2 in range: t = 0,1,2)
    exp = sorted([(t, 0, tuple(t * (t - 1) if h == ID_X[3] else 0 for h in range(n3))) for t in range(0, 3)])
    ok(sorted(sols) == exp, f"W4c solutions {sols}")
    print(f"W4c exhaustive: H = X + aX^2 + bE_2 + H_3 (a <= 3, b <= 1, H_3 multiplicities <= 2 over {n3} classes), commuting with X+X^2 in degrees <= 4: {len(sols)} solutions, exactly the truncated iterates t = 0, 1, 2")

def w4d():
    G = {1: {ID_X[1]: 1}, 2: {ID_X[2]: 1}}
    X2E2 = cls_of(4, [(1, 0, 2, 3)])           # stabiliser of X^2.E_2: transposition on a 2-block
    H = {1: {ID_X[1]: 1}, 2: {ID_X[2]: 2}, 3: {ID_X[3]: 2}, 4: {X2E2: 2}}
    ok(all(commute_deg(G, H, n) for n in range(1, 6)), "W4d exotic truncation does not commute in degrees <= 5")
    # degree 6: residual R0 (with H_5 = 0) and the linear map H_5 -> 2X.H_5 - H_5'.X^2
    R0 = [Fr(comp_mark(G, H, 6, K) - comp_mark(H, G, 6, K)) for K, _ in REPS[6]]
    Xsp = {1: {ID_X[1]: 1}}; X2 = {2: {ID_X[2]: 1}}
    cols = []
    for h in range(len(REPS[5])):
        M5 = {5: {h: 1}}
        # derivative: restriction to S_4 (point 4 fixed) -> marks of M5' at K <= S_4 are marks of M5 at K x 1
        def dmark(n, K, h=h):
            Kx = frozenset(tuple(list(k) + [4]) for k in K)
            return mol_mark(5, h, Kx)
        col = []
        for K, _ in REPS[6]:
            v = 2 * prod_mark(Xsp, M5, 6, K)
            # (M5' . X^2) marks: sum over K-invariant 4-subsets U
            s = 0
            for U in itertools.combinations(range(6), 4):
                U = frozenset(U)
                if any(frozenset(q[x] for x in U) != U for q in K): continue
                Uc = frozenset(range(6)) - U
                s += dmark(4, relabel(K, U)) * mark(X2, 2, relabel(K, Uc))
            col.append(Fr(v - s))
        cols.append(col)
    r1 = rank(cols); r2 = rank(cols + [R0])
    # a genuine continuation must have |H_5[5]| = [x^5] g^{o2} = 0 (W3), hence H_5 = 0
    ok(any(x != 0 for x in R0), "W4d degree-6 residual with H_5 = 0 vanishes")
    # observation: a virtual H_5 does solve degree 6 (the cycle-index obstruction comes at degree 7)
    ok(r2 == r1, "W4d no virtual H_5 solves degree 6")
    print(f"W4d exotic truncation X+2X^2+2X^3+2X^2.E_2 commutes with X+X^2 in degrees <= 5; with the forced H_5 = 0 the degree-6 marks differ; a virtual H_5 does solve degree 6 (map rank {r1} on {len(REPS[5])} classes)")

def main():
    only = sys.argv[2:] if len(sys.argv) > 2 else None
    for nm, f in (("w1", w1), ("w2", w2), ("w3", w3), ("w4a", w4a), ("w4b", w4b), ("w4c", w4c), ("w4d", w4d)):
        if only is None or nm in only: f()
    if only: return
    # mutations
    det = []
    for name, f in (("M1", lambda: w2(only_p1=True)),
                    ("M2", lambda: w2(declare_free=("X+E_2",))),
                    ("M3", lambda: w4c(by_count=True))):
        global MUT
        MUT = name
        try:
            f(); det.append(f"{name} NOT detected")
        except AssertionError:
            det.append(f"{name} detected")
        MUT = None
    print("Mutations:", "; ".join(det))
    ok(all(d.endswith(" detected") and "NOT" not in d for d in det), "a mutation was not detected")
    print(f"{checks} checks, 0 failures, {time.time() - T0:.0f} s")

if __name__ == "__main__":
    main()
