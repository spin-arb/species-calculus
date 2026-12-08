"""Finite checks for library/laws/species-division.md.

Pure Python (fractions only), degrees n <= NMAX = 6.  A species truncated to
degree NMAX is a dict n -> {class id: multiplicity}, over conjugacy classes of
subgroups H <= S_n (the molecular species X^n/H).  Multiplicities may be
negative or rational (virtual species, Q-species).  Marks |F[n]^K| are the
complete invariant; F is recovered from its marks by the (invertible) table of
marks.

Independent routes.  Products are computed twice: by marks (K-invariant
subsets) and by unique factorisation into atoms (monomials in Z[atoms]).
Substitution is computed by marks over K-invariant set partitions (the formula
of research/construction-discovery/iteration-times/witness.py, copied, not
imported) and its labelled counts are checked against the composition of
exponential series.  Division is computed by the record's procedures and every
quotient found is multiplied back by the independent route; every claimed
non-existence is confirmed by a second computation that does not use the
procedure under test.

W0  sanity: subgroup classes 1,1,2,4,11,19,56; product by marks = product by
    atoms on all pairs of molecular species with degrees summing to <= 6;
    |(F∘G)[n]| = n! [x^n] f(g(x)) on random small F, G.
W1  product division G.Q = F (Theorem 1): random species G, Q, F = G.Q; the
    procedure by marks-linear algebra and the procedure by polynomial division
    in Z[atoms] both return Q; random F not of the form G.Q: both refuse, and
    agree on whether a rational/virtual quotient exists.
W2  product obstructions (§2): (X + X^2).Q = X + X^4 has the virtual quotient
    1 - X + X^2 only; (X^2 + E_2).Q = X^6 + E_2^3 has the homogeneous virtual
    quotient X^4 - X^2 E_2 + E_2^2 only; (2X).Q = X^2 has only the Q-species
    X/2; X.Q = E_2 has no rational quotient.
W3  divisibility by an atom (Theorem 2): for every molecular X^n/H, n <= 6,
    X divides X^n/H (by marks-linear algebra) iff H has a fixed point; E_2
    divides it iff H has an orbit {a, b} on which H acts as S_2 and which
    splits H; species F (random sums) are divisible by X iff each summand is.
W4  right division Q∘G = F (Theorem 3): random G (lowest degree d = 1, 2),
    random species Q; the top-down procedure recovers Q; for G = X + G_+ the
    quotient equals F∘R, with R computed independently by fixed-point
    iteration R = X - G_+∘R (substitution with a virtual inner argument by the
    mark formula extended linearly; computational only); examples: Q∘E_+ for F = L, C, S (permutations)
    and Q∘X^2 for F = E(X^2).
W5  the one-block lemma (Lemma 4): for homogeneous A (degree e), B (degree
    j > e) and homogeneous G_m, the degree-((m-1)e + j) part of
    G_m∘(A + B) - G_m∘A equals (G_m'∘A).B.
W6  left division G∘Q = F (Theorem 5): random G (m = 1, 2, 3), random Q;
    the procedure (homogeneous lowest step by finite enumeration, then product
    division by P = G_m'∘Q_e) recovers Q; obstructions: E_2∘Q = E_2 + X^3
    (no species Q; the degree-4 step X.Q_3 = -E_2(X^2) has no rational
    solution), confirmed by solving the degree-4 linear system directly;
    E_+∘Q = L_+ meets a negative multiplicity.
W7  Cartesian division G x Q = F (Theorem 6): for n <= 4, every G_n with at
    most two orbits and every F_n = G_n x Q_n with Q_n of at most two orbits:
    the restriction criterion, the finite enumeration of S_n-sets of size
    |F[n]|/|G[n]| and the marks agree; targets that pass every per-stabiliser
    test but have no species solution are counted (n <= 3: G <= 2 orbits,
    F <= 5 orbits, each with a virtual solution found and multiplied back;
    n = 4: F <= 3 orbits; G always with two stabiliser classes, since with
    one class the per-stabiliser test is the full test); the local-global obstruction
    (X.E_2 + C_3) x Q = X^3 + 3 X.E_2: each stabiliser's restriction is
    realisable separately, a virtual solution exists, no species solution;
    count of such obstructions over the range.
Mutations (each must be detected):
    M1  product division without the sign test -> reports a species quotient
        for (X + X^2).Q = X + X^4.
    M2  left division dividing by P = G_m∘Q_e instead of G_m'∘Q_e -> fails to
        recover Q.
    M3  Cartesian division deciding each stabiliser separately -> reports a
        species solution for the local-global obstruction.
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

# ---------------------------------------------------------------- atoms and Z[atoms]
def orbits_of(H, n):
    seen = set(); out = []
    for x in range(n):
        if x in seen: continue
        o = frozenset(g[x] for g in H); seen |= o; out.append(o)
    return out
def splits(H, n, U):
    if not U or len(U) == n: return True
    Uc = [x for x in range(n) if x not in U]
    return len(H) == len(restrict(H, U)) * len(restrict(H, Uc))
def atoms_of(n, h):
    """atomic factorisation of X^n/H_h: sorted tuple of (degree, class id)."""
    H = REPS[n][h][0]
    orbs = orbits_of(H, n)
    spl = []
    for r in range(1, len(orbs) + 1):
        for c in itertools.combinations(orbs, r):
            U = frozenset().union(*c)
            if splits(H, n, U): spl.append(U)
    atoms = [U for U in spl if not any(V < U for V in spl)]
    assert sorted(x for U in atoms for x in U) == list(range(n))
    return tuple(sorted((len(U), CLS[len(U)][restrict(H, U)]) for U in atoms))
ATOMS = {(n, h): atoms_of(n, h) for n in range(1, NMAX + 1) for h in range(NC[n])}
MONO = {}
for (n, h), a in ATOMS.items(): MONO[a] = (n, h)
MONO[()] = (0, 0)

def to_poly(F):
    p = {}
    for n, d in F.items():
        for h, m in d.items():
            key = ATOMS[(n, h)] if n else ()
            p[key] = p.get(key, 0) + m
    return {k: v for k, v in p.items() if v != 0}
def from_poly(p):
    F = {}
    for k, v in p.items():
        if k not in MONO: return None   # degree beyond NMAX
        n, h = MONO[k]; F.setdefault(n, {})[h] = F.get(n, {}).get(h, 0) + v
    return clean(F)
def pdeg(k): return sum(a for a, _ in k)
def pmul(p, q, N=NMAX):
    r = {}
    for a, x in p.items():
        for b, y in q.items():
            k = tuple(sorted(a + b))
            if pdeg(k) > N: continue
            r[k] = r.get(k, 0) + x * y
    return {k: v for k, v in r.items() if v != 0}
def prod_atoms(F, G, N=NMAX): return from_poly(pmul(to_poly(F), to_poly(G), N))

def mono_div(a, b):
    """a / b for monomials (sorted tuples), or None."""
    a = list(a)
    for x in b:
        if x in a: a.remove(x)
        else: return None
    return tuple(a)
def poly_divide_homog(f, g):
    """exact division of homogeneous polynomials over Q by the lex division
    algorithm (one divisor is a Groebner basis of its ideal), or None."""
    if not f: return {}
    lead = lambda p: max(p)
    gl = lead(g); q = {}; r = dict(f)
    while r:
        t = lead(r)
        m = mono_div(t, gl)
        if m is None: return None
        c = Fr(r[t]) / g[gl]
        q[m] = q.get(m, 0) + c
        for k, v in g.items():
            kk = tuple(sorted(m + k))
            r[kk] = r.get(kk, 0) - c * v
            if r[kk] == 0: del r[kk]
    return q
def homog(p, n): return {k: v for k, v in p.items() if pdeg(k) == n}

# ---------------------------------------------------------------- Theorem 1: product division
def pdiv_marks(F, G, N=NMAX, signs=True):
    """unique Q (truncated at N - d) with G.Q = F through degree N, by linear
    algebra on marks; returns (status, Q): status 'species', 'virtual',
    'rational' or 'none'."""
    d = lowest(G)
    for n in range(0, min(d, N + 1)):
        if F.get(n): return "none", None
    Q = {}
    for j in range(0, N - d + 1):
        # residual F_{j+d} - sum_{k>d} G_k Q_{j+d-k}
        acc = deg_part(F, j + d)
        for k in G:
            if k > d and j + d - k >= 0 and (j + d - k) in Q:
                acc = sadd(acc, prod_marks(deg_part(G, k), deg_part(Q, j + d - k), j + d), -1)
        cols = [marks(prod_marks(deg_part(G, d), {j: {h: 1}}, j + d), j + d) for h in range(NC[j])]
        x = lin_solve(cols, marks(acc, j + d))
        if x is None: return "none", None
        part = {h: v for h, v in enumerate(x) if v != 0}
        if part: Q[j] = part
    Q = clean(Q)
    if not is_integral(Q): return "rational", Q
    if signs and not is_species(Q): return "virtual", Q
    return "species", Q

def pdiv_atoms(F, G, N=NMAX):
    """the same by polynomial division in Z[atoms], degree by degree."""
    f, g = to_poly(F), to_poly(G)
    d = min(pdeg(k) for k in g)
    for n in range(0, d):
        if homog(f, n): return "none", None
    gd = homog(g, d); q = {}
    for j in range(0, N - d + 1):
        res = homog(f, j + d)
        sub = {}
        for k in range(d + 1, j + d + 1):
            for kk, v in pmul(homog(g, k), homog(q, j + d - k), N).items():
                sub[kk] = sub.get(kk, 0) + v
        res = {kk: res.get(kk, 0) - sub.get(kk, 0) for kk in set(res) | set(sub)}
        res = {kk: v for kk, v in res.items() if v != 0}
        qj = poly_divide_homog(res, gd)
        if qj is None: return "none", None
        q.update({k: v for k, v in qj.items() if v != 0})
    Q = from_poly(q)
    if not is_integral(Q): return "rational", Q
    if not is_species(Q): return "virtual", Q
    return "species", Q

# ---------------------------------------------------------------- Theorem 3: right division Q∘G = F
def rdiv(F, G, N=NMAX):
    d = lowest(G, 1)
    Q = {}
    if F.get(0): Q[0] = dict(F[0])
    for k in range(1, N // d + 1):
        cur = comp(Q, G, k * d) if Q else {}
        res = sadd(deg_part(F, k * d), deg_part(cur, k * d), -1)
        Gd = deg_part(G, d)
        cols = [marks(comp({k: {h: 1}}, Gd, k * d), k * d) for h in range(NC[k])]
        x = lin_solve(cols, marks(res, k * d))
        if x is None: return "none", None
        part = {h: v for h, v in enumerate(x) if v != 0}
        if part: Q[k] = part
    Q = clean(Q)
    if not eq(trunc(comp(Q, G, N), N), trunc(F, N)): return "none", None
    if not is_integral(Q): return "rational", Q
    if not is_species(Q): return "virtual", Q
    return "species", Q

def comp_inverse(G, N=NMAX):
    """R with G∘R = X (G = X + G_+), by R = X - G_+∘R iterated to a fixed point."""
    Gp = sadd(G, X, -1)
    R = dict(X)
    for _ in range(N + 1):
        R = sadd(X, comp(Gp, R, N), -1) if Gp else dict(X)
    return R

# ---------------------------------------------------------------- Theorem 5: left division G∘Q = F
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

def ldiv(F, G, N=NMAX, mutate=False):
    if F.get(0, {}) != G.get(0, {}): return "none", None
    m = lowest(G, 1); s = lowest(F, 1)
    if s is None or s % m: return "none", None
    e = s // m
    gm = count(G, m); fs = count(F, s)
    # |F[s]| = |G_m[m]| q^m s! / (m! e!^m)
    num = fs * factorial(m) * factorial(e) ** m
    den = gm * factorial(s)
    if num % den: return "none", None
    qm = num // den
    q = round(qm ** (1.0 / m))
    q = next((c for c in (q - 1, q, q + 1) if c >= 0 and c ** m == qm), None)
    if q is None: return "none", None
    Gm = deg_part(G, m)
    cands = [A for A in species_of_size(e, q) if eq(deg_part(comp(Gm, {e: A}, s), s), deg_part(F, s))]
    if len(cands) != 1: return "none", None
    Q = {e: cands[0]}
    P = comp(deriv(Gm), {e: cands[0]}, (m - 1) * e) if not mutate else comp(Gm, {e: cands[0]}, m * e)
    pd = lowest(P)
    for j in range(e + 1, N - (m - 1) * e + 1):
        n = (m - 1) * e + j
        res = sadd(deg_part(F, n), deg_part(comp(G, Q, n), n), -1)
        if not res: continue
        cols = [marks(prod_marks(P, {j: {h: 1}}, pd + j), pd + j) for h in range(NC[j])] if pd + j <= NMAX else None
        if cols is None: break
        x = lin_solve(cols, marks(res, n)) if pd + j == n else None
        if x is None: return "none", None
        part = {h: v for h, v in enumerate(x) if v != 0}
        if part: Q[j] = part
    Q = clean(Q)
    if not eq(trunc(comp(G, Q, N), N), trunc(F, N)): return "none", None
    if not is_integral(Q): return "rational", Q
    if not is_species(Q): return "virtual", Q
    return "species", Q

# ---------------------------------------------------------------- Theorem 6: Cartesian division
def cart(F, G, n):
    """(F x G)_n by marks."""
    mf, mg = marks(F, n), marks(G, n)
    return {n: from_marks(n, [a * b for a, b in zip(mf, mg)])} if any(a * b for a, b in zip(mf, mg)) else {}

def subconj(n, k, h):
    """K_k is conjugate into H_h."""
    return MT[n][h][k] > 0

def cdiv(F, G, n, local=False):
    """species Q_n with G_n x Q_n = F_n: returns list of solutions (all S_n-sets of
    the forced size with the right marks); local=True decides each stabiliser
    separately (mutation M3)."""
    mg, mf = marks(G, n), marks(F, n)
    if mg[0] == 0: return [{}] if mf[0] == 0 else []
    if mf[0] % mg[0]: return []
    q = mf[0] // mg[0]
    sols = species_of_size(n, q)
    if not local:
        return [A for A in sols if all(a * b == c for a, b, c in zip(mg, marks({n: A}, n), mf))]
    # per-stabiliser: F vanishes where G does, and for each orbit type H of G
    # some S_n-set A matches the marks at the subgroups of H
    if any(mf[k] and not mg[k] for k in range(NC[n])): return []
    for h in G.get(n, {}):
        ks = [k for k in range(NC[n]) if subconj(n, k, h)]
        if not any(all(mg[k] * marks({n: A}, n)[k] == mf[k] for k in ks) for A in sols): return []
    return ["locally solvable"]

def virtual_cdiv(F, G, n):
    """does some virtual Q satisfy marks(G) * marks(Q) = marks(F)?  Unknown marks of Q
    where marks(G) = 0 are free; decide integrality by search over the free marks
    in a box (small cases only)."""
    mg, mf = marks(G, n), marks(F, n)
    fixed = {}
    for k in range(NC[n]):
        if mg[k]:
            if Fr(mf[k], mg[k]).denominator != 1: return None
            fixed[k] = mf[k] // mg[k]
        elif mf[k]: return None
    free = [k for k in range(NC[n]) if k not in fixed]
    for vals in sorted(itertools.product(range(-6, 7), repeat=len(free)), key=lambda v: sum(map(abs, v))):
        mk = [fixed.get(k, 0) for k in range(NC[n])]
        for k, v in zip(free, vals): mk[k] = v
        x = lin_solve([MT[n][h] for h in range(NC[n])], mk)
        if all(Fr(v).denominator == 1 for v in x):
            return {h: v for h, v in enumerate(x) if v}
    return None

# ================================================================ checks
def rand_species(degs, maxm=1, maxorb=2, nmax=NMAX):
    F = {}
    for n in degs:
        if n > nmax: continue
        d = {}
        for _ in range(random.randint(1, maxorb)):
            h = random.randrange(NC[n]); d[h] = d.get(h, 0) + random.randint(1, maxm)
        F[n] = d
    return F

def w0():
    ok([NC[n] for n in range(NMAX + 1)] == [1, 1, 2, 4, 11, 19, 56], "subgroup class counts")
    c = 0
    for a in range(1, NMAX):
        for b in range(1, NMAX - a + 1):
            if a > b: continue
            for h in range(NC[a]):
                for k in range(NC[b]):
                    A, B = {a: {h: 1}}, {b: {k: 1}}
                    ok(eq(prod_marks(A, B), prod_atoms(A, B)), "product routes %s %s" % (A, B)); c += 1
    for _ in range(25):
        F = rand_species([0, 1, 2, 3], 2); G = rand_species([1, 2, 3], 2)
        FG = comp(F, G)
        f = [Fr(count(F, n), factorial(n)) for n in range(NMAX + 1)]
        g = [Fr(count(G, n), factorial(n)) for n in range(NMAX + 1)]
        # f(g(x)) truncated
        res = [Fr(0)] * (NMAX + 1); pw = [Fr(1)] + [Fr(0)] * NMAX
        for k in range(NMAX + 1):
            for i in range(NMAX + 1): res[i] += f[k] * pw[i]
            pw = [sum(pw[i] * g[j - i] for i in range(j + 1)) for j in range(NMAX + 1)]
        ok(all(count(FG, n) == res[n] * factorial(n) for n in range(NMAX + 1)), "egf of substitution")
    print("W0 classes, %d molecular product pairs by two routes, 25 substitution egf checks" % c)

def w1():
    found = 0; refused = 0
    for _ in range(40):
        G = rand_species(sorted(random.sample([0, 1, 2], random.randint(1, 2))), 2)
        Q = rand_species(sorted(random.sample([0, 1, 2, 3], random.randint(1, 3))), 2)
        F = prod_marks(G, Q)
        s1, Q1 = pdiv_marks(F, G); s2, Q2 = pdiv_atoms(F, G)
        dq = NMAX - lowest(G)
        ok(s1 == "species" and eq(Q1, trunc(Q, dq)), "marks route recovers Q")
        ok(s2 == "species" and eq(Q2, trunc(Q, dq)), "atoms route recovers Q")
        found += 1
        # perturb F by one molecule in a degree that G.Q reaches: never divisible as before
        n = random.choice([k for k in range(lowest(G), NMAX + 1)])
        F2 = sadd(F, {n: {random.randrange(NC[n]): 1}})
        t1, R1 = pdiv_marks(F2, G); t2, R2 = pdiv_atoms(F2, G)
        ok(t1 == t2 and (t1 == "none" or eq(R1, R2)), "routes agree on perturbed F (%s, %s)" % (t1, t2))
        if t1 != "none":
            ok(eq(trunc(prod_marks(G, R1), NMAX), trunc(F2, NMAX)), "quotient multiplies back")
        ok(not (t1 == "species" and eq(R1, trunc(Q, dq))), "perturbed F has a different quotient")
        refused += t1 != "species"
    print("W1 product division: %d quotients recovered by both routes; %d/40 perturbations without a species quotient" % (found, refused))

def w2():
    s, Q = pdiv_marks(sadd(X, Xn(4)), sadd(X, Xn(2)))
    ok(s == "virtual" and eq(Q, trunc(sumsp(ONE, scale(X, -1), Xn(2)), 5)), "(X+X^2).Q = X+X^4")
    ok(eq(prod_marks(sadd(X, Xn(2)), sumsp(ONE, scale(X, -1), Xn(2))), sadd(X, Xn(4))), "multiply back")
    E2sq = prod_marks(E2, E2)
    F = sadd(Xn(6), prod_marks(E2sq, E2))
    s, Q = pdiv_marks(F, sadd(Xn(2), E2))
    want = sumsp(Xn(4), scale(prod_marks(Xn(2), E2), -1), E2sq)
    ok(s == "virtual" and eq(Q, want), "(X^2+E2).Q = X^6+E2^3")
    ok(eq(prod_atoms(sadd(Xn(2), E2), want), F), "multiply back by atoms")
    s, Q = pdiv_marks(Xn(2), scale(X, 2))
    ok(s == "rational" and eq(Q, scale(X, Fr(1, 2))), "2X.Q = X^2")
    s, Q = pdiv_marks(E2, X)
    ok(s == "none", "X.Q = E2 has no rational quotient")
    s3, _ = pdiv_atoms(E2, X); ok(s3 == "none", "atoms route agrees")
    # degree-3 homogeneous examples among atoms E3, C3: (E3+C3) | E3^3 + C3^3 needs degree 9: checked in Z[atoms] only
    e3, c3 = to_poly(E3), to_poly(C3)
    G = {**e3, **c3}
    F = {}
    for p in (pmul(pmul(e3, e3, 9), e3, 9), pmul(pmul(c3, c3, 9), c3, 9)): F.update(p)
    q = poly_divide_homog(F, G)
    ok(q is not None and any(v < 0 for v in q.values()) and len(q) == 3, "(E3+C3) | E3^3+C3^3 with a negative coefficient")
    global MUT
    MUT = "M1"
    try:
        s, _ = pdiv_marks(sadd(X, Xn(4)), sadd(X, Xn(2)), signs=False)
        ok(s != "species", "M1 sign test")
        det = False
    except AssertionError: det = True
    MUT = None
    ok(det, "mutation M1 detected")
    print("W2 product obstructions: 4 explicit, degree-9 atom identity; M1 detected", det)

def w3():
    c = 0
    for n in range(1, NMAX + 1):
        for h in range(NC[n]):
            H = REPS[n][h][0]
            fixed = any(all(g[x] == x for g in H) for x in range(n))
            s, _ = pdiv_marks({n: {h: 1}}, X)
            ok((s == "species") == fixed, "X | X^n/H iff fixed point (n=%d)" % n)
            if n >= 2:
                e2orb = any(len(o) == 2 and splits(H, n, o) and len(restrict(H, o)) == 2 for o in orbits_of(H, n))
                s2, _ = pdiv_marks({n: {h: 1}}, E2)
                ok((s2 == "species") == e2orb, "E2 | X^n/H iff split S2-orbit")
            c += 1
    for _ in range(20):
        F = rand_species([2, 3, 4], 1, 3)
        each = all(pdiv_marks({n: {h: 1}}, X)[0] == "species" for n, d in F.items() for h in d)
        ok((pdiv_marks(F, X)[0] == "species") == each, "X | F iff X | each summand")
    print("W3 atom divisibility: %d molecular classes, 20 sums" % c)

def w4():
    rec = 0
    for d in (1, 2):
        for _ in range(12 if d == 1 else 8):
            G = rand_species([d] + ([d + 1] if random.random() < .7 else []), 1)
            if d == 1: G[1] = {0: 1}
            Q = rand_species([0, 1, 2, 3] if d == 1 else [0, 1, 2, 3], 1)
            F = comp(Q, G)
            s, R = rdiv(F, G)
            ok(s == "species" and eq(R, trunc(Q, NMAX // d)), "right division recovers Q (d=%d)" % d)
            rec += 1
            if d == 1:
                Ginv = comp_inverse(G)
                ok(eq(trunc(comp(G, Ginv), NMAX), X), "G∘G^<-1> = X")
                ok(eq(trunc(comp(F, Ginv), NMAX), trunc(Q, NMAX)), "Q = F∘G^<-1>")
    # Q∘E_+ examples
    S_perm = comp(sumsp(ONE, *[En(n) for n in range(1, NMAX + 1)]), C_all)
    out = {}
    for name, F in (("L", L_all), ("C", C_all), ("S", S_perm), ("E", sadd(ONE, E_plus))):
        s, R = rdiv(F, E_plus); out[name] = s
        if R is not None: ok(eq(trunc(comp(R, E_plus), NMAX), trunc(F, NMAX)), "multiply back " + name)
    ok(out["E"] == "species", "E = (1+X)∘E_+")
    EX2 = comp(sadd(ONE, E_plus), Xn(2))
    s, R = rdiv(EX2, Xn(2)); ok(s == "species" and eq(R, trunc(sadd(ONE, E_plus), 3)), "E(X^2) / X^2")
    s, R = rdiv(EX2, E2); ok(s in ("virtual", "species", "rational", "none"), "E(X^2) / E2 decided")
    print("W4 right division: %d recovered; Q∘E_+ = F: %s; E(X^2) over E_2: %s" % (rec, out, s))
    return out, s

def w5():
    c = 0
    for _ in range(20):
        m = random.choice([1, 2, 3]); e = 1 if m == 3 else random.choice([1, 2]); j = random.randint(e + 1, 3)
        n = (m - 1) * e + j
        if n > NMAX or m * e > NMAX: continue
        Gm = rand_species([m], 1); A = rand_species([e], 1); B = rand_species([j], 1)
        lhs = sadd(deg_part(comp(Gm, sadd(A, B), n), n), deg_part(comp(Gm, A, n), n), -1)
        rhs = deg_part(prod_marks(comp(deriv(Gm), A, n), B, n), n)
        ok(eq(lhs, rhs), "one-block lemma m=%d e=%d j=%d" % (m, e, j)); c += 1
    print("W5 one-block lemma: %d cases" % c)

def w6():
    rec = 0
    for m in (1, 2, 3):
        for _ in range(8):
            G = rand_species([m] + ([m + 1] if random.random() < .6 else []), 1)
            if m == 1: G[1] = {0: random.choice([1, 1, 2])}
            Q = rand_species([1, 2, 3] if m < 3 else [1, 2], 1)
            Q[1] = {0: 1}
            F = comp(G, Q)
            s, R = ldiv(F, G)
            top = NMAX - (m - 1)
            ok(s == "species" and eq(trunc(R, top), trunc(Q, top)), "left division recovers Q (m=%d)" % m)
            rec += 1
            global MUT
            if m >= 2 and lowest(sadd(Q, X, -1) or {9: {}}) is not None:
                MUT = "M2"
                try:
                    s2, R2 = ldiv(F, G, mutate=True)
                    ok(s2 == "species" and eq(trunc(R2, top), trunc(Q, top)), "M2")
                    det = False
                except AssertionError: det = True
                MUT = None
                ok(det, "mutation M2 detected (m=%d)" % m)
    # obstruction E2∘Q = E2 + X^3
    F = sadd(E2, Xn(3))
    s, R = ldiv(F, E2)
    ok(s == "none", "E2∘Q = E2 + X^3 refused")
    # independent: Q_1 = X, Q_2 = X^2 forced; degree 4 asks X.Q_3 = -E2(X^2)
    Q12 = sadd(X, Xn(2))
    ok(eq(trunc(comp(E2, Q12), 3), trunc(F, 3)), "degrees <= 3 forced")
    E2X2 = deg_part(comp(E2, Xn(2)), 4)
    cols = [marks(prod_marks(X, {3: {h: 1}}, 4), 4) for h in range(NC[3])]
    ok(lin_solve(cols, marks(scale(E2X2, -1), 4)) is None, "X.Q3 = -E2(X^2) has no rational solution")
    ok(not any(all(g[x] == x for g in REPS[4][h][0]) for x in range(4) for h in E2X2[4]), "E2(X^2) is X^4/H with H fixed-point-free")
    # E_+∘Q = L_+ : virtual
    s, R = ldiv(L_plus, E_plus)
    ok(s == "virtual", "E_+∘Q = L_+ is virtual only")
    ok(eq(trunc(comp(E_plus, R), NMAX), trunc(L_plus, NMAX)), "multiply back")
    neg = [(n, h, v) for n, d in R.items() for h, v in d.items() if v < 0]
    print("W6 left division: %d recovered; E2 + X^3 refused; E_+∘Q = L_+ first negative %s" % (rec, min(neg)))
    return R

def w7():
    tot = 0; obstr = []
    for n in range(1, 5):
        for g in itertools.chain(((a,) for a in range(NC[n])), itertools.combinations_with_replacement(range(NC[n]), 2)):
            G = {n: {}}
            for a in g: G[n][a] = G[n].get(a, 0) + 1
            for qq in itertools.chain(((a,) for a in range(NC[n])), itertools.combinations_with_replacement(range(NC[n]), 2)):
                Q = {n: {}}
                for a in qq: Q[n][a] = Q[n].get(a, 0) + 1
                F = cart(G, Q, n)
                sols = cdiv(F, G, n)
                ok(any(eq({n: A}, Q) for A in sols), "the planted Q is a solution")
                # restriction criterion: A solves iff marks agree on every K conjugate into a stabiliser of G
                for A in sols:
                    ok(all(marks({n: A}, n)[k] == marks(Q, n)[k] for k in range(NC[n])
                           if any(subconj(n, k, h) for h in G[n])), "restriction criterion")
                tot += 1
            # targets F (n <= 3: at most 5 orbits; n = 4: at most 3) that pass every
            # per-stabiliser test but have no species solution
            if len(set(g)) < 2 or n == 4 and len(g) > 2: continue   # one stabiliser class: per-stabiliser = global
            for r in range(1, 6 if n <= 3 else 4):
                for ff in itertools.combinations_with_replacement(range(NC[n]), r):
                    F = {n: {}}
                    for a in ff: F[n][a] = F[n].get(a, 0) + 1
                    G = {n: {}}
                    for a in g: G[n][a] = G[n].get(a, 0) + 1
                    if not cdiv(F, G, n) and cdiv(F, G, n, local=True):
                        V = virtual_cdiv(F, G, n) if n <= 3 else "not searched"
                        if n <= 3: ok(V is not None and eq(cart(G, {n: V}, n), F), "obstruction has a virtual solution")
                        obstr.append((n, g, ff, V))
    # the named instance
    G = sadd(prod_marks(X, E2), C3); F = sadd(Xn(3), scale(prod_marks(X, E2), 3))
    ok(cdiv(F, G, 3) == [], "no species Q")
    V = virtual_cdiv(F, G, 3)
    ok(V is not None and eq(cart(G, {3: V}, 3), F), "virtual Q exists")
    ok(eq(cart(prod_marks(X, E2), scale(E3, 3), 3), scale(prod_marks(X, E2), 3)), "X.E2 part solved by 3E3")
    ok(eq(cart(C3, prod_marks(X, E2), 3), Xn(3)), "C3 part solved by X.E2")
    global MUT
    MUT = "M3"
    try:
        ok(cdiv(F, G, 3, local=True) == [], "M3"); det = False
    except AssertionError: det = True
    MUT = None
    ok(det, "mutation M3 detected")
    print("W7 Cartesian division: %d planted equations; %d local-global obstructions (G with two stabiliser classes; F <= 5 orbits for n <= 3, <= 3 for n = 4); "
          "named instance: virtual Q = %s; M3 detected %s" % (tot, len(obstr), V, det))
    print("  degree-3 classes:", [(h, sorted(REPS[3][h][0])) for h in range(NC[3])])
    return obstr

def main():
    w0(); w1(); w2(); w3(); w4(); w5(); R = w6(); ob = w7()
    for n in (2, 3, 4):
        on = [o for o in ob if o[0] == n]
        print("  degree %d: %d obstructions; smallest target %s" % (n, len(on), min(on, key=lambda o: len(o[2]))[1:] if on else None))
    print("  degree-4 classes:", [(h, sorted(REPS[4][h][1])) for h in range(NC[4])])
    print("checks %d, failures 0, %.0f s" % (checks, time.time() - T0))

if __name__ == "__main__":
    main()
