"""Finite checks for library/laws/compositional-factorisation.md.

Pure Python (fractions only), degrees n <= NMAX = 6.  A species truncated to
degree NMAX is a dict n -> {class id: multiplicity} over conjugacy classes of
subgroups H <= S_n (the molecular species X^n/H); multiplicities may be
negative or rational (virtual species, Q-species).  Q-species are composed by
the mark formula (a polynomial in the marks), which is how the record defines
substitution for them.  The group and mark machinery is copied (not imported)
from research/construction-discovery/species-division/witness.py at c5d992a;
substitution is re-implemented with a precomputed table of invariant
partitions and checked against the copied route (W0).

W0  sanity: subgroup classes 1,1,2,4,11,19,56; substitution by the table equals
    the copied mark route, and its labelled counts equal the composition of
    exponential series, on random pairs.
W1  colouring identity with rational colours: F(lam X)∘G = F∘(lam G) for
    lam in {2, 3, 1/2, 2/3} (Q-species); the top one-block identity
    (F_m∘(G_k + C))_{mk-delta} - (F_m∘G_k)_{mk-delta} = (F_m'∘G_k).C for C
    homogeneous of degree k - delta, on random homogeneous data, including
    virtual and rational C.
W2  right-factor rigidity (Theorem 1): for random finite F, G with
    D(F)D(G) <= 6, every species G' in a finite family with D(G') = D(G) is
    tested as a right factor of T = F∘G by exact right division; every G'
    that divides T is proportional to G, and the left quotients satisfy
    F(cX) = F'(c'X); planted coincidences F(cX)∘H = F∘(cH) are found.
W3  the listing procedure (Corollary 5): the approximate root of the
    exponential series of T fixes the labelled counts of a right factor of top
    degree e up to a scalar, normalised small-support marks of T's top
    component fix its top component up to a scalar (Lemma 2 run forwards);
    every factor listed is multiplied back, is proportional to the planted one,
    and the list contains every factor W2's brute-force family finds.
W4  monoid facts: X is the only unit; the length counterexample
    X^2∘2X = 4X^2 = 2X∘2X∘X^2 with all factors atoms; D(A∘B) = D(A)D(B) and
    |(A∘B)[D]| >= |A[D(A)]| |B[D(B)]| on random pairs; the length bound
    log2 D(F) + log2 |F[D(F)]| on every complete decomposition found.
W5  census of complete decompositions of composites of two factors from a
    finite range (degree 4: two degree-2 factors; degree 6: degrees 2, 3 in
    both orders): all complete decompositions enumerated; lengths and numbers
    of non-linear factors compared; coincidences across degree orders listed.
W6  coprime colourings: for degree <= 4 and coprime colours (a, b), every pair
    F(aX) = F'(bX) in a finite range has F = F''(bX), F' = F''(aX) for a
    species F''.
Mutations (each must be detected):
    M1  testing proportionality of right factors by labelled counts only
        (instead of multiplicities) -> a non-proportional right factor passes.
    M2  the top one-block identity with F_m in place of F_m' -> fails.
    M3  treating 2X as a unit -> the length counterexample disappears.
"""
import itertools, random, sys, time
from fractions import Fraction as Fr
from math import factorial

T0 = time.time()
checks = 0
MUT = None
random.seed(20261208)

def ok(cond, msg):
    global checks
    checks += 1
    if not cond:
        if MUT:
            raise AssertionError(msg)
        print("FAIL:", msg); sys.exit(1)

# ---------------------------------------------------------------- groups
NMAX = 6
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
NC = {n: len(REPS[n]) for n in REPS}

def mol_mark_raw(n, H, K):
    c = 0
    for g in SYM[n]:
        gi = inverse(g)
        if all(compose_p(compose_p(gi, x), g) in H for x in K): c += 1
    return c // len(H)
MT = {n: [[mol_mark_raw(n, REPS[n][h][0], REPS[n][k][0]) for k in range(NC[n])]
          for h in range(NC[n])] for n in range(NMAX + 1)}
def mol_mark(n, h, K):
    """mark of X^n/H_h at an arbitrary subgroup K (via its class)."""
    return MT[n][h][CLS[n][K]]

def marks(F, n):
    d = F.get(n, {})
    return [sum(m * MT[n][h][k] for h, m in d.items()) for k in range(NC[n])]

def lin_solve(cols, rhs):
    """unique x with sum_i x_i cols[i] = rhs (cols independent), or None."""
    rows = len(rhs); nv = len(cols)
    A = [[Fr(cols[i][r]) for i in range(nv)] + [Fr(rhs[r])] for r in range(rows)]
    piv = []; r = 0
    for c in range(nv):
        p = next((i for i in range(r, rows) if A[i][c] != 0), None)
        if p is None: raise ValueError("dependent columns")
        A[r], A[p] = A[p], A[r]
        for i in range(rows):
            if i != r and A[i][c] != 0:
                f = A[i][c] / A[r][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv.append(r); r += 1
    if any(A[i][nv] != 0 for i in range(r, rows)): return None
    return [A[i][nv] / A[i][i] for i in range(nv)]

def from_marks(n, mk):
    x = lin_solve([MT[n][h] for h in range(NC[n])], mk)
    return {h: v for h, v in enumerate(x) if v != 0}

# ---------------------------------------------------------------- species arithmetic
def clean(F): return {n: {h: m for h, m in d.items() if m != 0} for n, d in F.items() if any(m != 0 for m in d.values())}
def sadd(A, B, s=1):
    r = {n: dict(d) for n, d in A.items()}
    for n, d in B.items():
        e = r.setdefault(n, {})
        for h, m in d.items(): e[h] = e.get(h, 0) + s * m
    return clean(r)
def scale(A, c): return clean({n: {h: c * m for h, m in d.items()} for n, d in A.items()})
def eq(A, B): return sadd(A, B, -1) == {}
def trunc(A, N): return {n: d for n, d in A.items() if n <= N}
def deg_part(A, n): return {n: dict(A[n])} if n in A else {}
def is_species(F): return all(Fr(m).denominator == 1 and m >= 0 for d in F.values() for m in d.values())
def is_integral(F): return all(Fr(m).denominator == 1 for d in F.values() for m in d.values())
def lowest(F, start=0):
    ds = [n for n in F if n >= start and F[n]]
    return min(ds) if ds else None

def restrict(K, pts):
    pts = sorted(pts); idx = {u: i for i, u in enumerate(pts)}
    return frozenset(tuple(idx[g[u]] for u in pts) for g in K)
def mark_at(F, n, K):
    """mark of F_n at an arbitrary subgroup K <= S_n."""
    if n == 0: return F.get(0, {}).get(0, 0)
    k = CLS[n][K]
    return sum(m * MT[n][h][k] for h, m in F.get(n, {}).items())

INV_SUBSETS = {}
def inv_subsets(n, K):
    key = (n, K)
    if key not in INV_SUBSETS:
        orbs = []; seen = set()
        for x in range(n):
            if x in seen: continue
            o = {g[x] for g in K}; seen |= o; orbs.append(o)
        out = []
        for r in range(len(orbs) + 1):
            for c in itertools.combinations(orbs, r):
                out.append(frozenset().union(*c) if c else frozenset())
        INV_SUBSETS[key] = out
    return INV_SUBSETS[key]

def prod_marks(F, G, N=NMAX):
    """F.G by marks: |(F.G)[n]^K| = sum over K-invariant A of marks of F at K|A, G at K|A^c."""
    out = {}
    for n in range(N + 1):
        mk = []
        for k in range(NC[n]):
            K = REPS[n][k][0]; t = 0
            for A in inv_subsets(n, K):
                a = len(A)
                if a not in F or n - a not in G: continue
                mf = mark_at(F, a, restrict(K, A)) if a else F[0].get(0, 0)
                if mf == 0: continue
                Bc = [x for x in range(n) if x not in A]
                mg = mark_at(G, n - a, restrict(K, Bc)) if n - a else G[0].get(0, 0)
                t += mf * mg
            mk.append(t)
        if any(mk): out[n] = from_marks(n, mk)
    return clean(out)

# set partitions and substitution by marks
def setparts(s):
    s = list(s)
    if not s: yield []; return
    first, rest = s[0], s[1:]
    for p in setparts(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p
PARTS = {n: [[frozenset(b) for b in p] for p in setparts(range(n))] for n in range(NMAX + 1)}

def comp_mark(F, G, N, Q):
    """|(F∘G)[N]^Q| by Q-invariant partitions (G[empty] = empty)."""
    if N == 0: return F.get(0, {}).get(0, 0)
    tot = 0
    for pi in PARTS[N]:
        bset = set(pi)
        if any(frozenset(q[x] for x in b) not in bset for q in Q for b in pi): continue
        b = len(pi); bi = {blk: i for i, blk in enumerate(pi)}
        Qbar = frozenset(tuple(bi[frozenset(q[x] for x in blk)] for blk in pi) for q in Q)
        mF = mark_at(F, b, Qbar)
        if mF == 0: continue
        prod = mF; seen = set()
        for blk in pi:
            if blk in seen: continue
            orb = {frozenset(q[x] for x in blk) for q in Q}
            seen |= orb
            st = [q for q in Q if frozenset(q[x] for x in blk) == blk]
            prod *= mark_at(G, len(blk), restrict(st, blk))
            if prod == 0: break
        tot += prod
    return tot

def comp(F, G, N=NMAX):
    assert not G.get(0)
    out = {}
    if F.get(0): out[0] = dict(F[0])
    for n in range(1, N + 1):
        mk = [comp_mark(F, G, n, REPS[n][k][0]) for k in range(NC[n])]
        if any(mk): out[n] = from_marks(n, mk)
    return clean(out)

def deriv(F, N=NMAX):
    """F'[n] = F[n+1] restricted to S_n (fixing the last point)."""
    out = {}
    for n in range(0, N):
        if n + 1 not in F: continue
        mk = []
        for k in range(NC[n]):
            K = REPS[n][k][0]
            Kp = frozenset(tuple(g) + (n,) for g in K)
            mk.append(mark_at(F, n + 1, Kp))
        if any(mk): out[n] = from_marks(n, mk)
    return clean(out)

def count(F, n):
    return sum(m * factorial(n) // len(REPS[n][h][0]) for h, m in F.get(n, {}).items())

# ---------------------------------------------------------------- named species
def cid(n, gens): return CLS[n][closure([tuple(g) for g in gens], n)]
ONE = {0: {0: 1}}
def mol(n, gens, m=1): return {n: {cid(n, gens): m}}
X = mol(1, [])
def Xn(n): return mol(n, [])
def En(n): return mol(n, list(SYM[n]))
def Cn(n): return mol(n, [tuple(list(range(1, n)) + [0])])
E2, E3, C3 = En(2), En(3), Cn(3)
def sumsp(*xs):
    r = {}
    for x in xs: r = sadd(r, x)
    return r
E_plus = sumsp(*[En(n) for n in range(1, NMAX + 1)])
L_all = sumsp(ONE, *[scale(Xn(n), 1) for n in range(1, NMAX + 1)])   # L_n = X^n
L_plus = sadd(L_all, ONE, -1)
C_all = sumsp(*[Cn(n) for n in range(1, NMAX + 1)])
S_perm = None   # built below as E∘C

def species_of_size(e, q):
    """all S_e-sets (as {class: mult}) with exactly q elements."""
    sizes = [(h, factorial(e) // len(REPS[e][h][0])) for h in range(NC[e])]
    out = []
    def rec(i, left, cur):
        if left == 0: out.append(dict(cur)); return
        if i == len(sizes): return
        h, s = sizes[i]
        for m in range(left // s + 1):
            if m: cur[h] = m
            rec(i + 1, left - m * s, cur)
            cur.pop(h, None)
    rec(0, q, {})
    return out


# ================================================================ new machinery
from math import gcd
ORB = {n: [len({frozenset(g[x] for g in REPS[n][k][0]) for x in range(n)}) for k in range(NC[n])]
       for n in range(NMAX + 1)}

def mark_cls(F, n, k):
    if n == 0: return F.get(0, {}).get(0, 0)
    return sum(m * MT[n][h][k] for h, m in F.get(n, {}).items())

# invariant-partition table: for class k of degree n, every Q-invariant partition
# (Q = REPS[n][k][0]) as (number of blocks b, class of the image of Q on blocks,
# [(block size, class of the restricted block stabiliser)] one per block orbit)
PT = {}
def build_table(n):
    rows = []
    for k in range(NC[n]):
        Q = REPS[n][k][0]; out = []
        for pi in PARTS[n]:
            bset = set(pi)
            if any(frozenset(q[x] for x in b) not in bset for q in Q for b in pi): continue
            b = len(pi); bi = {blk: i for i, blk in enumerate(pi)}
            Qbar = frozenset(tuple(bi[frozenset(q[x] for x in blk)] for blk in pi) for q in Q)
            orbs = []; seen = set()
            for blk in pi:
                if blk in seen: continue
                orb = {frozenset(q[x] for x in blk) for q in Q}; seen |= orb
                st = [q for q in Q if frozenset(q[x] for x in blk) == blk]
                orbs.append((len(blk), CLS[len(blk)][restrict(st, blk)]))
            out.append((b, CLS[b][Qbar], orbs))
        rows.append(out)
    return rows
for n in range(1, NMAX + 1): PT[n] = build_table(n)

def compt(F, G, N=NMAX):
    """F∘G by the table (G[empty] = empty); valid for Q-species by the mark formula."""
    assert not G.get(0)
    out = {}
    if F.get(0): out[0] = dict(F[0])
    for n in range(1, N + 1):
        mk = []
        for k in range(NC[n]):
            t = 0
            for b, qb, orbs in PT[n][k]:
                if b not in F: continue
                p = mark_cls(F, b, qb)
                if p == 0: continue
                for s, c in orbs:
                    if s not in G: p = 0; break
                    p *= mark_cls(G, s, c)
                    if p == 0: break
                t += p
            mk.append(t)
        if any(mk): out[n] = from_marks(n, mk)
    return clean(out)

def colour(F, lam, N=NMAX):
    """F(lam X): marks multiplied by lam^(number of orbits)."""
    out = {}
    if F.get(0): out[0] = dict(F[0])
    for n in range(1, N + 1):
        if n not in F: continue
        mk = [mark_cls(F, n, k) * Fr(lam) ** ORB[n][k] for k in range(NC[n])]
        if any(mk): out[n] = from_marks(n, mk)
    return clean(out)

def top(F):
    ds = [n for n in F if F[n]]
    return max(ds) if ds else None
def content(F):
    g = 0
    for d in F.values():
        for m in d.values(): g = gcd(g, int(m))
    return g
def key(F): return tuple(sorted((n, h, int(m) if Fr(m).denominator == 1 else m) for n, d in F.items() for h, m in d.items()))
def proportional(G, H):
    """H = lam G for a positive rational lam (both non-zero)."""
    kG, kH = key(G), key(H)
    if [x[:2] for x in kG] != [x[:2] for x in kH]: return False
    r = {Fr(b[2], a[2]) for a, b in zip(kG, kH)}
    return len(r) == 1 and next(iter(r)) > 0
def total(F): return sum(count(F, n) for n in F)

def rdiv_exact(T, G):
    """the species Q with Q∘G = T, T and G finite (exact), or None."""
    if MUT == "M1": return rdiv_counts(T, G)
    if not G or G.get(0): return None
    DT, e, d = top(T), top(G), lowest(G, 1)
    if DT is None or DT % e: return None
    q = DT // e
    Q = {}
    if T.get(0): Q[0] = dict(T[0])
    Gd = deg_part(G, d)
    for k in range(1, q + 1):
        cur = compt(Q, G, k * d) if Q else {}
        res = sadd(deg_part(T, k * d), deg_part(cur, k * d), -1)
        cols = [marks(compt({k: {h: 1}}, Gd, k * d), k * d) for h in range(NC[k])]
        x = lin_solve(cols, marks(res, k * d))
        if x is None: return None
        part = {h: v for h, v in enumerate(x) if v != 0}
        if part: Q[k] = part
    Q = clean(Q)
    if not is_species(Q) or not eq(compt(Q, G), T): return None
    return Q

def egf(F): return [Fr(count(F, n), factorial(n)) for n in range(NMAX + 1)]
def rdiv_counts(T, G):
    """mutation M1: accept G when the series of T is the series of some species
    Q of the right degree composed with that of G (counts only)."""
    DT, e = top(T), top(G)
    if DT is None or DT % e: return None
    q = DT // e; t, g = egf(T), egf(G)
    # solve t = a(g) for the coefficients a_0..a_q (triangular in the powers of g)
    pw = [[Fr(1)] + [Fr(0)] * NMAX]
    for _ in range(q): pw.append([sum(pw[-1][i] * g[j - i] for i in range(j + 1)) for j in range(NMAX + 1)])
    a = [Fr(0)] * (q + 1); a[0] = t[0]
    d = lowest(G, 1)
    for k in range(1, q + 1):
        a[k] = (t[k * d] - sum(a[i] * pw[i][k * d] for i in range(k))) / pw[k][k * d]
    if any(sum(a[i] * pw[i][j] for i in range(q + 1)) != t[j] for j in range(NMAX + 1)): return None
    if any(x < 0 or (x * factorial(i)).denominator != 1 for i, x in enumerate(a)): return None
    return {i: {0: int(x * factorial(i))} for i, x in enumerate(a) if x}   # X^i stand-ins

def approx_root_shape(f, DT, e):
    """labelled-count shape s_1..s_e of a right factor of top degree e of the
    series f (degree DT): s_n = n! [x^n](p - p(0)), p the polynomial part of
    (f / f_DT)^(e/DT) at infinity."""
    a = DT // e; al = Fr(1, a)
    v = [Fr(1)] + [f[DT - i] / f[DT] if DT - i >= 0 else Fr(0) for i in range(1, e + 1)]
    w = [Fr(1)]
    for n in range(1, e + 1):
        w.append(sum((al * k - (n - k)) * v[k] * w[n - k] for k in range(1, n + 1)) / n)
    return {n: factorial(n) * w[e - n] for n in range(1, e + 1)}

def rgcd(xs):
    num, den = 0, 1
    for x in xs:
        num = gcd(num, x.numerator); den = den * x.denominator // gcd(den, x.denominator)
    return Fr(num, den)

def top_shape(T, e):
    """the primitive species H_e with B_e proportional to H_e for every right
    factor B of top degree e (Lemma 2, constructively): normalised marks of
    T_D at subgroups K <= S_e acting on e of the D points determine
    psi(K) = m_B(K)/|B_e| by induction on the support of K."""
    D = top(T); TD = deg_part(T, D)
    parts = [pi for pi in PARTS[D] if all(len(b) == e for b in pi)]
    P = len(parts); tot = count(TD, D)
    order = sorted(range(NC[e]), key=lambda k: len({x for g in REPS[e][k][0] for x in range(e) if g[x] != x}))
    psi = {}
    for k in order:
        K = REPS[e][k][0]
        Q = frozenset(tuple(g) + tuple(range(e, D)) for g in K)
        r = Fr(mark_cls(TD, D, CLS[D][Q]) * P, tot)
        supp = {x for g in K for x in range(e) if g[x] != x}
        if not supp:
            if r != P: return None
            psi[k] = Fr(1); continue
        known = 0; N = 0
        for pi in parts:
            if any(frozenset(q[x] for x in b) != b for q in Q for b in pi): continue
            if any(supp <= b for b in pi) and supp:
                N += 1; continue
            prod = Fr(1)
            for b in pi:
                prod *= psi[CLS[e][restrict(Q, b)]]
            known += prod
        psi[k] = (r - known) / N
    H = from_marks(e, [psi[k] for k in range(NC[e])])
    if any(m < 0 for m in H.values()): return None
    den = 1
    for m in H.values(): den = den * Fr(m).denominator // gcd(den, Fr(m).denominator)
    H = {h: m * den for h, m in H.items()}
    g = 0
    for m in H.values(): g = gcd(g, int(m))
    return {e: {h: int(m) // g for h, m in H.items()}}

ENUM_CAP = 20000
cap_hits = 0
def right_factors(T, e):
    """all (A, B) with A∘B = T and top(B) = e, B a species with B[empty] = empty."""
    global cap_hits
    DT = top(T)
    if DT is None or DT % e: return []
    a = DT // e; f = egf(T)
    if e == DT:                       # outer factor of degree 1: A = kX, B = T/k
        if T.get(0): return []
        return [(scale(X, k), scale(T, Fr(1, k))) for k in divisors(content(T))]
    if e == 1:                        # inner factor kX: A = T(X/k) when a species
        out = []
        k = 0
        while (k + 1) ** DT <= count(T, DT):
            k += 1
            A = colour(T, Fr(1, k))
            if is_species(A) and eq(compt(A, scale(X, k)), T): out.append((A, scale(X, k)))
        return out
    s = approx_root_shape(f, DT, e)
    if any(x < 0 for x in s.values()): return []
    Htop = top_shape(T, e)
    if Htop is None: return []
    G0 = rgcd([x for x in s.values() if x])
    bound = factorial(a) * f[DT]
    out = []; t = 1
    while (t / G0) ** a <= bound:
        beta = t / G0; t += 1
        cnt = {n: beta * x for n, x in s.items()}
        if any(c.denominator != 1 for c in cnt.values()): continue
        ce = Fr(int(cnt[e]), count(Htop, e))
        if ce.denominator != 1: continue
        lists = [[(n, A) for A in species_of_size(n, int(c))] for n, c in cnt.items() if c and n < e]
        lists.append([(e, scale({e: Htop[e]}, ce)[e])])
        size = 1
        for L in lists: size *= len(L)
        if size > ENUM_CAP: cap_hits += 1; continue
        for combo in itertools.product(*lists):
            B = {n: A for n, A in combo if A}
            Q = rdiv_exact(T, B)
            if Q is not None: out.append((Q, B))
    return out

def is_unit(F):
    if MUT == "M3" and key(F) in (key(X), key(scale(X, 2))): return True
    return key(F) == key(X)
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
DEC = {}
def decomps(T):
    k = key(T)
    if k not in DEC:
        out = []
        for e in divisors(top(T)):
            for A, B in right_factors(T, e):
                if not is_unit(A) and not is_unit(B): out.append((A, B))
        DEC[k] = out
    return DEC[k]
COMP = {}
def complete(T):
    """all complete decompositions (tuples of keys, outermost first)."""
    k = key(T)
    if k not in COMP:
        if is_unit(T): COMP[k] = {()}; return COMP[k]
        ds = decomps(T)
        if not ds: COMP[k] = {(k,)}
        else:
            res = set()
            for A, B in ds:
                if decomps(B): continue          # last factor an atom
                for c in complete(A): res.add(c + (key(B),))
            COMP[k] = res
    return COMP[k]
def kdeg(kk): return max(n for n, _, _ in kk)

# ================================================================ checks
def rsp(degs, maxm=1, maxorb=2, signed=False, rational=False):
    F = {}
    for n in degs:
        d = {}
        for _ in range(random.randint(1, maxorb)):
            h = random.randrange(NC[n]); m = random.randint(1, maxm)
            if signed and random.random() < 0.5: m = -m
            if rational: m = Fr(m, random.choice([1, 2, 3]))
            d[h] = d.get(h, 0) + m
        d = {h: m for h, m in d.items() if m}
        if d: F[n] = d
    return F
def degs_upto(top_, low=1):
    return sorted(set([top_] + [n for n in range(low, top_) if random.random() < 0.5]))

def w0():
    ok([NC[n] for n in range(NMAX + 1)] == [1, 1, 2, 4, 11, 19, 56], "subgroup class counts")
    c = 0
    for _ in range(30):
        m = random.choice([1, 2, 3]); e = random.choice([1, 2] if m == 3 else [1, 2, 3])
        F = rsp(degs_upto(m), 2); G = rsp(degs_upto(e), 2)
        ok(eq(compt(F, G), comp(F, G)), "table route = copied mark route")
        FG = compt(F, G); f, g = egf(F), egf(G)
        res = [Fr(0)] * (NMAX + 1); pw = [Fr(1)] + [Fr(0)] * NMAX
        for k in range(NMAX + 1):
            for i in range(NMAX + 1): res[i] += f[k] * pw[i]
            pw = [sum(pw[i] * g[j - i] for i in range(j + 1)) for j in range(NMAX + 1)]
        ok(egf(FG) == res, "series of a substitution"); c += 1
    print("W0 classes 1,1,2,4,11,19,56; %d substitutions by two routes and by series" % c)

def w1(only_block=False):
    c1 = c2 = 0
    if not only_block:
        for _ in range(30):
            m = random.choice([1, 2, 3]); e = random.choice([1, 2])
            F = rsp(degs_upto(m), 2); G = rsp(degs_upto(e), 2)
            for lam in (2, 3, Fr(1, 2), Fr(2, 3)):
                ok(eq(compt(colour(F, lam), G), compt(F, scale(G, lam))), "colouring with lam = %s" % lam); c1 += 1
    for _ in range(40):
        m, k = random.choice([(2, 2), (2, 3), (3, 2)])
        delta = random.randint(1, k - 1); N = m * k - delta
        Fm = rsp([m], 2); Gk = rsp([k], 2)
        C = rsp([k - delta], 2, signed=random.random() < 0.5, rational=random.random() < 0.3)
        lhs = sadd(deg_part(compt(Fm, sadd(Gk, C), N), N), deg_part(compt(Fm, Gk, N), N), -1)
        P = compt(deriv(Fm) if MUT != "M2" else Fm, Gk, NMAX)
        rhs = deg_part(prod_marks(P, C), N)
        ok(eq(lhs, rhs), "top one-block identity m=%d k=%d delta=%d" % (m, k, delta)); c2 += 1
    print("W1 %d rational colourings F(lam X)∘G = F∘(lam G); %d top one-block identities" % (c1, c2))

def family(e):
    out = []
    if e == 1: return [scale(X, k) for k in range(1, 7)]
    if e == 2:
        for a, b, c in itertools.product(range(4), range(4), range(4)):
            if b or c: out.append(clean({1: {0: a}, 2: {0: b, 1: c}}))
    if e == 3:
        for a, b, c in itertools.product(range(3), range(2), range(2)):
            for t in itertools.product(range(2), repeat=4):
                if any(t): out.append(clean({1: {0: a}, 2: {0: b, 1: c}, 3: dict(enumerate(t))}))
    return out
FAM = {}
def w2_case(F, G, stat):
    T = compt(F, G); e = top(G)
    if e not in FAM: FAM[e] = family(e)
    found = []
    for G2 in FAM[e]:
        Q = rdiv_exact(T, G2)
        if Q is None: continue
        found.append(key(G2))
        ok(proportional(G, G2), "right factor of top degree %d proportional: %s vs %s" % (e, G, G2))
        if MUT: continue
        c, c2 = content(G), content(G2)
        H = scale(G, Fr(1, c))
        ok(eq(scale(H, c2), G2), "G' = c'H")
        ok(eq(colour(F, c), colour(Q, c2)), "F(cX) = F'(c'X)")
        stat[0] += 1
    stat[1] += 1
    return found

def w2():
    stat = [0, 0]; planted = 0
    # a fixed case whose family contains a same-series, non-proportional twin
    w2_case(En(2), sadd(X, Xn(2)), stat)
    if MUT: return
    for _ in range(14):
        m, e = random.choice([(1, 2), (2, 2), (3, 2), (2, 3), (2, 1), (3, 1), (1, 3)])
        F = rsp(degs_upto(m), 1); G = rsp(degs_upto(e), 1)
        w2_case(F, G, stat)
    # planted colourings F(cX)∘H = F∘(cH): both proportional factors found
    if 2 not in FAM: FAM[2] = family(2)
    fam2 = {key(G2) for G2 in FAM[2]}
    while planted < 4:
        H = rsp(degs_upto(2), 1); H = scale(H, Fr(1, content(H)))
        F = rsp(degs_upto(2), 1); c = random.choice([2, 3])
        if key(scale(H, c)) not in fam2: continue        # keep cH inside the family's range
        T1, T2 = compt(colour(F, c), H), compt(F, scale(H, c))
        ok(eq(T1, T2), "planted colouring")
        fk = w2_case(F, scale(H, c), stat)
        ok(key(H) in fk and key(scale(H, c)) in fk, "planted factors H and cH both found")
        planted += 1
    print("W2 %d targets, %d right factors in the families (top degree 1-3), every one proportional, F(cX) = F'(c'X); %d planted colourings recovered" % (stat[1], stat[0], planted))

def w3():
    c = 0
    for _ in range(12):
        m, e = random.choice([(2, 2), (3, 2), (2, 3), (2, 1), (1, 2)])
        F = rsp(degs_upto(m), 1); G = rsp(degs_upto(e), 1); T = compt(F, G)
        rf = right_factors(T, e)
        ok(any(proportional(G, B) for _, B in rf), "series route finds the planted factor")
        for A, B in rf:
            ok(proportional(G, B), "series route: proportional"); ok(eq(compt(A, B), T), "multiplied back"); c += 1
        if e in FAM:
            brute = {key(G2) for G2 in FAM[e] if rdiv_exact(T, G2) is not None}
            ok(brute <= {key(B) for _, B in rf}, "series route contains the brute-force factors")
    print("W3 %d right factors from the approximate root, each multiplied back and proportional to the planted one" % c)

def w4():
    T = scale(Xn(2), 4)
    cs = complete(T)
    ok(eq(compt(Xn(2), scale(X, 2)), T) and eq(compt(scale(X, 2), compt(scale(X, 2), Xn(2))), T), "4X^2 two ways")
    ok({len(c) for c in cs} == {2, 3}, "complete decompositions of 4X^2 of lengths 2 and 3: %s" % (cs,))
    if MUT: return
    for k in range(2, 7):
        ok(not is_unit(scale(X, k)), "kX is not a unit")
    for k in (2, 3, 5):
        ok(decomps(scale(X, k)) == [], "%dX atom" % k)
    ok([key(A) for A, _ in decomps(scale(X, 4))] == [key(scale(X, 2))], "4X = 2X∘2X only")
    for A in (Xn(2), En(2), E3, C3, sadd(X, E2), sadd(X, Xn(2))):
        ok(decomps(A) == [], "atom %s" % A)
    for _ in range(30):
        A = rsp(degs_upto(random.choice([1, 2, 3])), 2); B = rsp(degs_upto(random.choice([1, 2])), 2)
        if is_unit(A) or is_unit(B) or not A or not B: continue
        T = compt(A, B); m, k = top(A), top(B)
        ok(top(T) == m * k, "top degree multiplies")
        ok(count(T, m * k) >= count(A, m) * count(B, k), "top count super-multiplicative")
    for kk in list(COMP):
        for c in COMP[kk]:
            if not c: continue
            S = chain(c); D = top(S)
            ok(len(c) <= (D.bit_length() - 1) + (count(S, D).bit_length() - 1), "length <= log2 D + log2 |F[D]|")
    print("W4 units, atoms, 4X^2 = X^2∘2X = 2X∘2X∘X^2 (lengths 2 and 3), top degree and top count on 30 pairs, length bound on every complete decomposition found so far")

def chain(keys):
    out = None
    for kk in reversed(keys):
        S = {}
        for n, h, m in kk: S.setdefault(n, {})[h] = m
        out = S if out is None else compt(S, out)
    return out
def census(pairs, label):
    stats = {}; coinc = []
    for P, Q in pairs:
        T = compt(P, Q); cs = complete(T)
        ok(len(cs) > 0, "a complete decomposition exists")
        D = top(T); bound = (D.bit_length() - 1) + (count(T, D).bit_length() - 1)
        for c in cs:
            ok(eq(chain(c), T), "complete decomposition multiplies back")
            ok(len(c) <= bound, "length bound")
        L = tuple(sorted({len(c) for c in cs})); NL = tuple(sorted({sum(1 for f in c if kdeg(f) >= 2) for c in cs}))
        ok(len(NL) == 1, "number of non-linear factors constant on %s" % (T,))
        stats[(L, NL)] = stats.get((L, NL), 0) + 1
        ds = {tuple(kdeg(f) for f in c if kdeg(f) >= 2) for c in cs}
        if len(ds) > 1: coinc.append((P, Q, ds))
    print("W5 %s: %d composites; (lengths, non-linear counts): %s; degree-order coincidences: %d" % (label, len(pairs), sorted(stats.items()), len(coinc)))
    return coinc

def w5():
    fam = [clean({1: {0: a}, 2: {0: b, 1: c}}) for a, b, c in itertools.product(range(4), repeat=3) if b or c]
    census([(B, C) for B in fam for C in fam], "degree 4, B, C of degree 2, multiplicities <= 3")
    fam2 = [clean({1: {0: a}, 2: {0: b, 1: c}}) for a, b, c in itertools.product(range(2), repeat=3) if b or c]
    fam3 = [clean({1: {0: a}, 2: {0: b, 1: c}, 3: dict(enumerate(t))}) for a, b, c in itertools.product(range(2), repeat=3)
            for t in itertools.product(range(2), repeat=4) if any(t)]
    pairs = [(B, C) for B in fam2 for C in fam3] + [(C, B) for B in fam2 for C in fam3]
    co = census(pairs, "degree 6, degree 2 and degree 3 in both orders, multiplicities <= 1")
    for P, Q, ds in co: print("   coincidence:", P, "∘", Q, sorted(ds))

def w6():
    c = hits = 0
    for n in (1, 2, 3, 4):
        maxm = {1: 12, 2: 6, 3: 3, 4: 1}[n]
        for t in itertools.product(range(maxm + 1), repeat=NC[n]):
            if not any(t): continue
            F2 = {n: {h: m for h, m in enumerate(t) if m}}
            for a, b in ((2, 3), (3, 2), (2, 1), (3, 4)):
                F1 = colour(F2, Fr(b, a))          # F1(aX) = F2(bX)
                c += 1
                if not is_species(F1): continue
                hits += 1
                G = colour(F2, Fr(1, a))
                ok(is_species(G) and eq(colour(G, b), F1) and eq(colour(G, a), F2), "coprime colouring factors through F''")
    print("W6 %d coprime colour pairs (a, b) on species of one degree <= 4; %d with F(aX) = F'(bX), each with F = F''(bX), F' = F''(aX) for a species F''" % (c, hits))

def main():
    global MUT
    w0(); w1(); w2(); w3(); w4(); w5(); w6()
    print("checks: %d, 0 failures, %.0f s" % (checks, time.time() - T0))
    for mname, fn in (("M1", w2), ("M2", lambda: w1(True)), ("M3", w4)):
        MUT = mname; DEC.clear(); COMP.clear()
        try:
            fn(); print("MUTATION %s NOT DETECTED" % mname); sys.exit(1)
        except AssertionError as ex:
            print("mutation %s detected: %s" % (mname, str(ex)[:100]))
        MUT = None; DEC.clear(); COMP.clear()

if __name__ == "__main__":
    main()
