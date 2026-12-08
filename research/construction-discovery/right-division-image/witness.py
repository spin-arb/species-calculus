"""Witness for library/laws/right-division-image.md.

Finite checks only; nothing here upgrades a general claim. Self-contained
(no import of other witnesses). Exact integer / rational arithmetic only.

Notation. G_d = sum_i g_i M_i, M_i = X^d/K_i pairwise non-isomorphic molecular
species of degree d; T_k(D) = D∘G_d for D of degree k. Phi(M) is the monomial
of atomic factors of M (product-cancellation §3-§4); a summand i is a *vertex*
when Phi(M_i) is a vertex of the convex hull of {Phi(M_j)} (exponent vectors).

W0  sanity: subgroup classes of S_n (1,1,2,4,11,19,56 for n <= 6); the wreath
    formula for (X^k/H)∘G_d against an independent route, marks of a
    substitution counted from invariant set partitions, at every subgroup
    class of S_kd, for every k, d with kd <= 6 and every G_d with at most two
    summands (multiplicities <= 2).
W1  Lemma 2 (vertex rows): for every G_d in range and every vertex summand v,
    the rows of T_k at the classes K_v wr H equal the matrix of D -> D(g_v X),
    computed independently from marks (phi_L(D(gX)) = phi_L(D) g^{o(L)}).
    Vertex / non-vertex status by exact certificates (a separating integer
    functional; or an integer relation k m = sum of other support points).
W2  Theorem 3 (k = 2 criterion) against an exact decision: the coefficient
    certificate when an isolated unit exists, and (4E_2 - X^2)∘G_d checked
    to be a species when none exists; plus Theorem 4 (saturation): Smith
    divisors of T_k all 1 when the vertex multiplicities have gcd 1, and not
    all 1 when all multiplicities share a factor.
W3  named instances: 3X^2 + 2E_2 and 2X^4 + X^2E_2 + 2E_2^2 (no unit vertex;
    (4E_2 - X^2)∘G a species, recomputed by a second route); X^4 + X^2E_2 +
    E_2^2 (the non-vertex unit row is (3, 1), not a unit row); the
    three-transposition group in S_6 is not of the form 1 wr H.
Mutations: M1 extraction at a non-vertex unit summand; M2 "some g_i = 1
suffices" for positivity at k = 2; M3 wreath formula with all of H permuting
blocks (colour stabilisers ignored). Each must be detected.
"""
import itertools, sys, time
from fractions import Fraction as Fr
from collections import Counter
from math import gcd, factorial

T0 = time.time()
checks = 0
def ok(cond, msg):
    global checks
    checks += 1
    if not cond:
        print("FAIL:", msg); sys.exit(1)

# ------------------------------------------------------------------ groups
def compose(p, q): return tuple(p[i] for i in q)
def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
def closure(gens, n):
    e = tuple(range(n)); G = {e}; fr = [e]; gens = [tuple(g) for g in gens]
    while fr:
        x = fr.pop()
        for g in gens:
            y = compose(g, x)
            if y not in G: G.add(y); fr.append(y)
    return frozenset(G)
def cycletype(p):
    n = len(p); seen = [False] * n; ct = []
    for i in range(n):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]: seen[j] = True; j = p[j]; l += 1
            ct.append(l)
    return tuple(sorted(ct))
def orbits(H, n):
    seen = set(); out = []
    for i in range(n):
        if i in seen: continue
        o = frozenset(h[i] for h in H); seen |= o; out.append(o)
    return out
def invariant(H, n):
    return (len(H), tuple(sorted(Counter(cycletype(h) for h in H).items())),
            tuple(sorted(len(o) for o in orbits(H, n))))
SYMS = {}
def sym(n):
    if n not in SYMS: SYMS[n] = list(itertools.permutations(range(n)))
    return SYMS[n]
def gens_of(H):
    H = sorted(H); n = len(H[0]); g = []; C = closure([], n)
    for h in H:
        if h not in C: g.append(h); C = closure(g, n)
        if len(C) == len(H): break
    return g
def conjugate(A, B, n):
    if invariant(A, n) != invariant(B, n): return False
    ga = gens_of(A)
    for g in sym(n):
        gi = inverse(g)
        if all(compose(compose(g, a), gi) in B for a in ga): return True
    return False
class ClassTable:
    def __init__(self, n): self.n = n; self.reps = []; self.byinv = {}
    def ident(self, H):
        inv = invariant(H, self.n)
        for i in self.byinv.get(inv, []):
            if self.reps[i] == H or conjugate(H, self.reps[i], self.n): return i
        self.reps.append(H); self.byinv.setdefault(inv, []).append(len(self.reps) - 1)
        return len(self.reps) - 1
def all_classes(n):
    T = ClassTable(n); cyc = {}
    for g in sym(n): cyc.setdefault(closure([g], n), g)
    T.ident(closure([], n)); i = 0
    while i < len(T.reps):
        H = T.reps[i]
        for C in cyc:
            if not C <= H: T.ident(closure(gens_of(H) + gens_of(C), n) if len(H) > 1 else C)
        i += 1
    return T
CL = {n: all_classes(n) for n in range(0, 7)}
for n in range(0, 7): CL[n].reps = CL[n].reps   # fixed order
def cls(n, H): return CL[n].ident(H)

# marks of molecular species: phi_L(X^n/W) = #{cosets gW fixed by L}
def mol_mark(n, W, L):
    gl = gens_of(L) if len(L) > 1 else []
    c = 0
    for g in sym(n):
        gi = inverse(g)
        if all(compose(compose(gi, x), g) in W for x in gl): c += 1
    return c // len(W)
MT = {n: [[mol_mark(n, W, L) for L in CL[n].reps] for W in CL[n].reps] for n in range(0, 7)}
def solve(cols, rhs):
    """unique rational x with sum x_i cols[i] = rhs (cols independent)."""
    rows = len(rhs); nv = len(cols)
    A = [[Fr(cols[i][r]) for i in range(nv)] + [Fr(rhs[r])] for r in range(rows)]
    r = 0
    for c in range(nv):
        p = next(i for i in range(r, rows) if A[i][c] != 0)
        A[r], A[p] = A[p], A[r]
        for i in range(rows):
            if i != r and A[i][c] != 0:
                f = A[i][c] / A[r][c]; A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        r += 1
    assert all(A[i][nv] == 0 for i in range(r, rows))
    return [A[i][nv] / A[i][i] for i in range(nv)]
def from_marks(n, mk):
    return {h: v for h, v in enumerate(solve(MT[n], mk)) if v != 0}

# ------------------------------------------------------------------ atoms and Phi
def restrict(H, S):
    S = sorted(S); idx = {x: i for i, x in enumerate(S)}
    return frozenset(tuple(idx[h[x]] for x in S) for h in H)
def setpartitions(items):
    items = list(items)
    if not items: yield []; return
    f, rest = items[0], items[1:]
    for p in setpartitions(rest):
        for i in range(len(p)): yield p[:i] + [[f] + p[i]] + p[i + 1:]
        yield [[f]] + p
ATOMS = {}   # (size, class id in S_size) -> atom index
def atoms_of(K, d):
    """finest splitting of K into atoms (product-cancellation Theorem 1)."""
    orbs = orbits(K, d); best = None
    for p in setpartitions(range(len(orbs))):
        parts = [frozenset().union(*[orbs[i] for i in blk]) for blk in p]
        prod = 1
        for S in parts: prod *= len(restrict(K, S))
        if prod == len(K) and (best is None or len(parts) > len(best)): best = parts
    vec = Counter()
    for S in best:
        key = (len(S), cls(len(S), restrict(K, S)))
        if key not in ATOMS: ATOMS[key] = len(ATOMS)
        vec[ATOMS[key]] += 1
    return vec
def phi_vec(K, d, dim):
    v = atoms_of(K, d); return tuple(v.get(i, 0) for i in range(dim))

def is_vertex(pts, i):
    """exact certificates: (True, w) with w.p_i > w.p_j for all j != i, or
    (False, relation) with k p_i = sum of k other support points (not all p_i)."""
    used = [t for t in range(len(pts[0])) if any(p[t] for p in pts)]
    pts = [tuple(p[t] for t in used) for p in pts]
    dim = len(used); others = [p for j, p in enumerate(pts) if j != i]
    if not others: return True, None
    rng = range(-3, 4)
    for w in itertools.product(rng, repeat=dim):
        s = sum(a * b for a, b in zip(w, pts[i]))
        if all(s > sum(a * b for a, b in zip(w, q)) for q in others): return True, w
    for k in range(2, 7):
        for combo in itertools.combinations_with_replacement(range(len(pts)), k):
            if all(c == i for c in combo): continue
            tot = [sum(pts[c][t] for c in combo) for t in range(dim)]
            if tot == [k * x for x in pts[i]]: return False, (k, combo)
    raise RuntimeError("no certificate")

# ------------------------------------------------------------------ T_k by the wreath formula
def wreath(Ks, chi, H, d, k, ignore_colour=False):
    """X^{kd}/W_chi: K_{chi(j)} inside block j, Stab_H(chi) permuting blocks."""
    n = k * d; gens = []
    for j in range(k):
        K = Ks[chi[j]]
        for g in (gens_of(K) if len(K) > 1 else []):
            p = list(range(n))
            for a in range(d): p[j * d + a] = j * d + g[a]
            gens.append(tuple(p))
    S = H if ignore_colour else [h for h in H if all(chi[h[j]] == chi[j] for j in range(k))]
    for h in S:
        p = [0] * n
        for j in range(k):
            for a in range(d): p[j * d + a] = h[j] * d + a
        gens.append(tuple(p))
    return closure(gens, n)
def colour_orbits(H, k, ncol):
    seen = set(); reps = []
    for chi in itertools.product(range(ncol), repeat=k):
        if chi in seen: continue
        seen |= {tuple(chi[inverse(h)[j]] for j in range(k)) for h in H}
        reps.append(chi)
    return reps
def T_matrix(Ks, d, k, table, ignore_colour=False):
    """columns: for each subgroup class H of S_k, {class id of S_kd: multiplicity}.
    Ks lists one subgroup per *copy* (a summand of multiplicity g appears g times)."""
    cols = []
    for H in CL[k].reps:
        col = Counter()
        for chi in colour_orbits(H, k, len(Ks)):
            col[table.ident(wreath(Ks, chi, H, d, k, ignore_colour))] += 1
        cols.append(dict(col))
    return cols

# ------------------------------------------------------------------ second route: marks of a substitution
def mark_species(F, n, L):
    """F: {class id in S_n: coeff}."""
    c = CL[n].ident(L)
    return sum(m * MT[n][h][c] for h, m in F.items())
def subst_mark(Dk, k, Gd, d, L):
    """|(D∘G)[kd]^L| for D homogeneous of degree k, G homogeneous of degree d,
    by L-invariant partitions into k blocks of size d (blocks' stabilisers)."""
    n = k * d; tot = 0
    for p in setpartitions(range(n)):
        if len(p) != k or any(len(b) != d for b in p): continue
        blocks = [frozenset(b) for b in p]; bset = set(blocks)
        if any(frozenset(l[x] for x in b) not in bset for l in L for b in blocks): continue
        bi = {b: i for i, b in enumerate(blocks)}
        Lbar = frozenset(tuple(bi[frozenset(l[x] for x in b)] for b in blocks) for l in L)
        m = mark_species(Dk, k, Lbar)
        if m == 0: continue
        seen = set()
        for b in blocks:
            if b in seen: continue
            orb = {frozenset(l[x] for x in b) for l in L}; seen |= orb
            st = [l for l in L if frozenset(l[x] for x in b) == b]
            m *= mark_species(Gd, d, restrict(st, b))
            if m == 0: break
        tot += m
    return tot

# ------------------------------------------------------------------ integer linear algebra
def smith_divisors(M):
    A = [list(r) for r in M]; m = len(A); n = len(A[0]); divs = []; t = 0
    while t < min(m, n):
        nz = [(abs(A[i][j]), i, j) for i in range(t, m) for j in range(t, n) if A[i][j]]
        if not nz: break
        _, i, j = min(nz); A[t], A[i] = A[i], A[t]
        for r in A: r[t], r[j] = r[j], r[t]
        while True:
            changed = False
            for i in range(t + 1, m):
                q = A[i][t] // A[t][t]
                if q: A[i] = [a - q * b for a, b in zip(A[i], A[t])]
                if A[i][t]: changed = True
            for j in range(t + 1, n):
                q = A[t][j] // A[t][t]
                if q:
                    for r in A: r[j] -= q * r[t]
                if A[t][j]: changed = True
            if changed:
                nz = [(abs(A[i][j]), i, j) for i in range(t, m) for j in range(t, n)
                      if A[i][j] and (i == t or j == t)]
                _, i, j = min(nz); A[t], A[i] = A[i], A[t]
                for r in A: r[t], r[j] = r[j], r[t]
                continue
            bad = [i for i in range(t + 1, m) for j in range(t + 1, n) if A[i][j] % A[t][t]]
            if bad: A[t] = [a + b for a, b in zip(A[t], A[bad[0]])]; continue
            break
        divs.append(abs(A[t][t])); t += 1
    return divs

def DgX_matrix(k, g):
    """columns: for each class H of S_k, molecular coefficients of (X^k/H)(gX)."""
    cols = []
    for h in range(len(CL[k].reps)):
        mk = [MT[k][h][c] * g ** len(orbits(L, k)) for c, L in enumerate(CL[k].reps)]
        f = from_marks(k, mk); cols.append([f.get(c, 0) for c in range(len(CL[k].reps))])
    return cols

# ------------------------------------------------------------------ setting up a G_d
class Gd:
    def __init__(self, d, summands, table):
        """summands: list of (class id in S_d, multiplicity)."""
        self.d = d; self.summ = summands
        self.Ks = [CL[d].reps[c] for c, g in summands for _ in range(g)]
        self.mult = [g for _, g in summands]
        self.K = [CL[d].reps[c] for c, _ in summands]
        for K in self.K: atoms_of(K, d)
        self.table = table
    def phis(self):
        dim = len(ATOMS); return [phi_vec(K, self.d, dim) for K in self.K]
    def as_species(self):
        return {c: g for c, g in self.summ}

def name(d, summ):
    nm = {2: ["X2", "E2"], 3: ["X3", "XE2", "C3", "E3"]}
    return " + ".join(("%d" % g if g > 1 else "") + (nm[d][c] if d in nm else "M%d" % c) for c, g in summ)

# ================================================================== checks
def w0():
    ok([len(CL[n].reps) for n in range(0, 7)] == [1, 1, 2, 4, 11, 19, 56], "subgroup classes")
    cases = 0
    for d in (1, 2, 3):
        for k in (1, 2, 3, 4, 5, 6):
            if k * d > 6 or k * d < 2: continue
            nd = len(CL[d].reps)
            summs = []
            for c1 in range(nd):
                for g1 in (1, 2): summs.append([(c1, g1)])
                for c2 in range(c1 + 1, nd):
                    for g1, g2 in ((1, 1), (2, 1), (1, 2)): summs.append([(c1, g1), (c2, g2)])
            for summ in summs:
                G = Gd(d, summ, CL[k * d])
                cols = T_matrix(G.Ks, d, k, CL[k * d])
                for h, col in enumerate(cols):
                    Dk = {h: 1}
                    mk = [subst_mark(Dk, k, G.as_species(), d, L) for L in CL[k * d].reps]
                    ok(from_marks(k * d, mk) == {c: Fr(m) for c, m in col.items()},
                       "wreath formula vs marks d=%d k=%d %s H=%d" % (d, k, summ, h))
                    cases += 1
    # M3: ignoring the colour stabiliser must be detected
    det = False
    G = Gd(2, [(0, 1), (1, 1)], CL[4])
    for h, col in enumerate(T_matrix(G.Ks, 2, 2, CL[4], ignore_colour=True)):
        mk = [subst_mark({h: 1}, 2, G.as_species(), 2, L) for L in CL[4].reps]
        if from_marks(4, mk) != {c: Fr(m) for c, m in col.items()}: det = True
    ok(det, "mutation M3 detected")
    print("W0 classes ok; wreath formula = marks route in %d (d, k, G_d, H) cases, kd <= 6; M3 detected %s" % (cases, det))

def ranges():
    out = []
    for summ in [[(0, a), (1, b)] for a in range(0, 4) for b in range(0, 4) if a + b > 0]:
        summ = [s for s in summ if s[1] > 0]
        for k in (1, 2, 3, 4): out.append((2, k, summ))
    nd3 = 4
    for size in (1, 2, 3):
        for cs in itertools.combinations(range(nd3), size):
            for gs in itertools.product((1, 2), repeat=size):
                out.append((3, 2, list(zip(cs, gs))))
    for cs in itertools.combinations(range(11), 2):
        out.append((4, 2, [(c, 1) for c in cs]))
    for cs in itertools.combinations(range(11), 3):
        out.append((4, 2, [(c, 1) for c in cs]))
    out.append((4, 2, [(0, 2), (1, 1), (6, 2)]))
    out.append((4, 2, [(0, 1), (1, 2), (6, 1)]))
    return out

TABLES = {}
def table(n):
    if n not in TABLES: TABLES[n] = CL[n] if n <= 6 else ClassTable(n)
    return TABLES[n]

def vertex_rows(G, k, cols, v):
    """rows of T_k at the classes K_v wr H, H over classes of S_k."""
    tab = table(k * G.d); rows = []
    for H in CL[k].reps:
        r = tab.ident(wreath([G.K[v]], (0,) * k, H, G.d, k))
        rows.append([col.get(r, 0) for col in cols])
    return rows

def w1_w2():
    nv = nn = ncase = nk2 = nsat = 0; nonunit = []
    for d, k, summ in ranges():
        G = Gd(d, summ, None); tab = table(k * d)
        cols = T_matrix(G.Ks, d, k, tab)
        pts = G.phis()
        cert = [is_vertex(pts, i) for i in range(len(pts))]
        ncase += 1
        for v, (isv, w) in enumerate(cert):
            rows = vertex_rows(G, k, cols, v)
            if isv:
                DgX = DgX_matrix(k, G.mult[v])           # columns
                ok(rows == [[DgX[h][r] for h in range(len(DgX))] for r in range(len(DgX))],
                   "vertex rows = D(g_v X): d=%d k=%d %s v=%d" % (d, k, summ, v))
                nv += 1
            elif G.mult[v] == 1:
                ident = [[int(i == j) for j in range(len(cols))] for i in range(len(cols))]
                if rows != ident: nonunit.append((d, k, summ, v, rows))
                nn += 1
        # Theorem 4: saturation
        rowsall = sorted({r for c in cols for r in c})
        M = [[c.get(r, 0) for c in cols] for r in rowsall]
        divs = smith_divisors(M)
        gv = 0
        for v, (isv, _) in enumerate(cert):
            if isv: gv = gcd(gv, G.mult[v])
        gall = 0
        for g in G.mult: gall = gcd(gall, g)
        if gv == 1: ok(all(x == 1 for x in divs), "saturated when vertex gcd 1 %s" % summ); nsat += 1
        if gall > 1: ok(any(x != 1 for x in divs), "not saturated when gcd > 1 %s" % summ)
        if k == 2: nk2 += w2_case(G, cols, pts)
    print("W1 vertex rows = D(g_v X): %d (G_d, k, vertex) cases over %d (G_d, k); %d non-vertex unit summands, %d of them with a non-unit row"
          % (nv, ncase, nn, len(nonunit)))
    for x in nonunit[:3]: print("   non-vertex unit row:", name(x[0], x[2]), "k=%d" % x[1], "summand", x[3], "rows", x[4])
    print("W2 k = 2 criterion decided exactly in %d cases; saturation certified in %d cases" % (nk2, nsat))
    return nonunit

def isolated_units(G, pts):
    out = []
    for i, p in enumerate(pts):
        if G.mult[i] != 1: continue
        mid = any(a != b and all(pts[a][t] + pts[b][t] == 2 * p[t] for t in range(len(p)))
                  for a in range(len(pts)) for b in range(len(pts)))
        if not mid: out.append(i)
    return out

def w2_case(G, cols, pts, criterion=None):
    """Theorem 3 at k = 2. Classes of S_2: 0 = trivial (X^2), 1 = S_2 (E_2)."""
    d = G.d; tab = table(2 * d)
    iso = isolated_units(G, pts) if criterion is None else criterion(G, pts)
    if iso:
        i = iso[0]
        rsq = tab.ident(wreath([G.K[i]], (0, 0), CL[2].reps[0], d, 2))     # M_i^2
        re2 = tab.ident(wreath([G.K[i]], (0, 0), CL[2].reps[1], d, 2))     # E_2(M_i)
        ok([cols[0].get(rsq, 0), cols[1].get(rsq, 0)] == [1, 0], "M_i^2 row (1, 0) %s" % G.summ)
        ok([cols[0].get(re2, 0), cols[1].get(re2, 0)] == [0, 1], "E_2(M_i) row (0, 1) %s" % G.summ)
        return 1
    img = Counter()
    for r, m in cols[1].items(): img[r] += 4 * m
    for r, m in cols[0].items(): img[r] -= m
    ok(all(m >= 0 for m in img.values()), "(4E_2 - X^2)∘G_d is a species %s" % G.summ)
    return 1

def w3(nonunit):
    # 3X^2 + 2E_2: (4E_2 - X^2)∘G, recomputed by marks of the substitution in S_4
    G = {0: 3, 1: 2}
    mk = [4 * subst_mark({1: 1}, 2, G, 2, L) - subst_mark({0: 1}, 2, G, 2, L) for L in CL[4].reps]
    f = from_marks(4, mk)
    ok(all(v >= 0 and v.denominator == 1 for v in f.values()), "3X^2+2E_2: species by marks")
    # 2X^4 + X^2E_2 + 2E_2^2: second route in Z[atoms] plus the two-sort expansion of E_2(A+B)
    x, e = (1, 0), (0, 1)
    supp = {(4, 0): 2, (2, 1): 1, (0, 2): 2}      # Phi-exponents (x, e) -> multiplicity
    prod = Counter()                               # Phi(G)^2
    for a, ga in supp.items():
        for b, gb in supp.items(): prod[(a[0] + b[0], a[1] + b[1])] += ga * gb
    e2 = Counter()                                 # E_2(sum g_i M_i) restricted to product classes
    items = list(supp.items())
    for i, (a, ga) in enumerate(items):
        e2[(2 * a[0], 2 * a[1])] += ga * (ga - 1) // 2
        for b, gb in items[i + 1:]: e2[(a[0] + b[0], a[1] + b[1])] += ga * gb
    diff = {m: 4 * e2[m] - prod[m] for m in set(prod) | set(e2)}
    ok(all(v >= 0 for v in diff.values()), "2X^4+X^2E_2+2E_2^2: products part non-negative")
    ok(prod[(4, 2)] == 9 and e2[(4, 2)] == 4, "the class X^4E_2^2 gets 9 from G^2 and 4 from E_2(G)")
    # the non-vertex unit row of X^4 + X^2E_2 + E_2^2
    hit = [r for r in nonunit if r[0] == 4 and r[2] == [(0, 1), (1, 1), (6, 1)] and r[3] == 1]
    ok(len(hit) == 1 and hit[0][4][0] == [3, 1], "X^4 + X^2E_2 + E_2^2: row (3, 1) at (X^2E_2)^2")
    # M1: extraction at that non-vertex unit summand is not a left inverse
    ok(hit[0][4] != [[1, 0], [0, 1]], "mutation M1 detected")
    # M2: 'some g_i = 1 suffices' is refuted by 2X^4 + X^2E_2 + 2E_2^2 at k = 2
    Gm = Gd(4, [(0, 2), (1, 1), (6, 2)], None); tab = table(8)
    cols = T_matrix(Gm.Ks, 4, 2, tab)
    units = [i for i in range(3) if Gm.mult[i] == 1]           # M2's criterion picks X^2E_2
    i = units[0]
    rsq = tab.ident(wreath([Gm.K[i]], (0, 0), CL[2].reps[0], 4, 2))
    det = [cols[0].get(rsq, 0), cols[1].get(rsq, 0)] != [1, 0]
    img = Counter()
    for r, m in cols[1].items(): img[r] += 4 * m
    for r, m in cols[0].items(): img[r] -= m
    ok(all(m >= 0 for m in img.values()), "2X^4+X^2E_2+2E_2^2: (4E_2 - X^2)∘G a species (wreath route)")
    ok(det, "mutation M2 detected")
    rowsall = sorted({r for c in cols for r in c})
    divs = smith_divisors([[c.get(r, 0) for c in cols] for r in rowsall])
    ok(divs == [1, 1], "2X^4+X^2E_2+2E_2^2: T_2 saturated (vertex multiplicities 2, 2)")
    # three transpositions: X^6/<(12)(35)(46)> is not (X^3/H)∘X^2 for any H
    W = closure([(1, 0, 4, 5, 2, 3)], 6)
    imgs = [cls(6, wreath([closure([], 2)], (0, 0, 0), H, 2, 3)) for H in CL[3].reps]
    ok(cls(6, W) not in imgs, "3 transpositions not of the form 1 wr H")
    print("W3 named instances ok; 2X^4+X^2E_2+2E_2^2 has T_2 Smith divisors %s; M1 detected True; M2 detected %s" % (divs, det))

if __name__ == "__main__":
    w0()
    nonunit = w1_w2()
    w3(nonunit)
    print("checks %d, failures 0, %.0f s" % (checks, time.time() - T0))
