#!/usr/bin/env python3
"""Second-reading witness for library/laws/compatible-invariants.md.

Written without reading the author's witness. Standalone; Python 3 standard
library only. Sections:
  A  subgroup classes of S_m (m <= 6), Young and cyclic class counts, kernel dims
  B  sections of S_4 and the classes of degree <= 6 isomorphic to one of them
  C  explicit species with transport; the examples of section 4 and 5
  D  the order-2 congruence (*) on transitive S_m-sets
  E  the invariant I_4 (exact labelled counts, marks at order-2 subgroups mod 4)
     against all seven operations on explicit species; controls mod 3, 8
"""
import itertools, math, random, sys
from collections import Counter

CHECKS = [0]
FAILS = []


def check(cond, msg):
    CHECKS[0] += 1
    if not cond:
        FAILS.append(msg)
        print("FAIL", msg)


# ---------------------------------------------------------------- permutations
def compose(p, q):  # (p o q)(i) = p[q[i]]
    return tuple(p[i] for i in q)


def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def ident(n):
    return tuple(range(n))


def closure(gens, n, cap=None):
    e = ident(n)
    G = {e}
    frontier = [e]
    gens = [g for g in gens]
    while frontier:
        if cap is not None and len(G) > cap:
            return None
        new = []
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in G:
                    G.add(y)
                    new.append(y)
        frontier = new
    return frozenset(G)


def cycle_type(p):
    n = len(p)
    seen = [False] * n
    ct = []
    for i in range(n):
        if not seen[i]:
            l = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            ct.append(l)
    return tuple(sorted(ct, reverse=True))


def order(p):
    return math.lcm(*cycle_type(p)) if p else 1


def conj(g, H):  # g H g^-1
    gi = inverse(g)
    return frozenset(compose(compose(g, h), gi) for h in H)


def canon(H, Sn):
    return min(tuple(sorted(conj(g, H))) for g in Sn)


def subgroup_classes(n):
    """Conjugacy classes of subgroups of S_n: joins of class representatives
    with cyclic subgroups; every conjugate of a new class is recorded once."""
    Sn = list(itertools.permutations(range(n)))
    e = ident(n)
    cyc_gens = {}
    for g in Sn:
        C = closure([g], n)
        cyc_gens.setdefault(C, g)
    seen = set()
    reps = []

    def add(K, gens):
        if K in seen:
            return False
        for g in Sn:
            seen.add(conj(g, K))
        reps.append((K, gens))
        return True
    add(frozenset([e]), [])
    i = 0
    while i < len(reps):
        H, gens = reps[i]
        i += 1
        for C, g in cyc_gens.items():
            if g in H:
                continue
            K = closure(gens + [g], n)
            add(K, gens + [g])
    return [K for K, _ in reps], Sn


def gens_of(H, n):
    H = list(H)
    gens = []
    cur = frozenset([ident(n)])
    for h in sorted(H, key=lambda p: -order(p)):
        if h not in cur:
            gens.append(h)
            cur = closure(gens, n)
            if len(cur) == len(H):
                break
    return gens


# ---------------------------------------------------------------- A: classes
import time
T0 = time.time()
print("A  subgroup classes")
CLASSES = {}
SYM = {}
for m in range(0, 7):
    if m == 0:
        CLASSES[0] = [frozenset([()])]
        SYM[0] = [()]
        continue
    CLASSES[m], SYM[m] = subgroup_classes(m)
counts = [len(CLASSES[m]) for m in range(7)]
print("   c(m), m=0..6:", counts)
check(counts == [1, 1, 2, 4, 11, 19, 56], "c(m) = 1,1,2,4,11,19,56")


def partitions(n, maxp=None):
    if maxp is None:
        maxp = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxp), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def young(lam):
    n = sum(lam)
    gens = []
    start = 0
    for k in lam:
        for i in range(start, start + k - 1):
            p = list(range(n))
            p[i], p[i + 1] = p[i + 1], p[i]
            gens.append(tuple(p))
        start += k
    return closure(gens, n)


def is_cyclic(H):
    return any(order(h) == len(H) for h in H)


_CONJ = {}


def class_index(H, m):
    if m not in _CONJ:
        d = {}
        for i, K in enumerate(CLASSES[m]):
            for g in SYM[m]:
                d[conj(g, K)] = i
        _CONJ[m] = d
    return _CONJ[m][frozenset(H)]


for m in range(1, 7):
    p = sum(1 for _ in partitions(m))
    yc = {class_index(young(l), m) for l in partitions(m)}
    cc = {i for i, K in enumerate(CLASSES[m]) if is_cyclic(K)}
    check(len(yc) == p and len(cc) == p, f"Young and cyclic class counts = p({m})")
    print(f"   m={m}: c={len(CLASSES[m])}, p={p}, Young classes {len(yc)}, cyclic classes {len(cc)}, kernel dim c-p = {len(CLASSES[m]) - p}")

# ---------------------------------------------------------------- B: sections
print("   [%.0fs]" % (time.time() - T0))
print("B  sections of S_4 and classes isomorphic to them")


def group_iso(A, B):
    """Decide whether permutation groups A, B are isomorphic (small orders)."""
    if len(A) != len(B):
        return False
    if Counter(order(a) for a in A) != Counter(order(b) for b in B):
        return False
    na = len(next(iter(A)))
    nb = len(next(iter(B)))
    gA = gens_of(A, na)
    byord = {}
    for b in B:
        byord.setdefault(order(b), []).append(b)
    for imgs in itertools.product(*[byord[order(g)] for g in gA]):
        # extend gA -> imgs to a map by BFS words; check well defined
        phi = {ident(na): ident(nb)}
        frontier = [ident(na)]
        ok = True
        while frontier and ok:
            new = []
            for x in frontier:
                for g, h in zip(gA, imgs):
                    y = compose(g, x)
                    z = compose(h, phi[x])
                    if y in phi:
                        if phi[y] != z:
                            ok = False
                            break
                    else:
                        phi[y] = z
                        new.append(y)
                if not ok:
                    break
            frontier = new
        if ok and len(set(phi.values())) == len(A):
            return True
    return False


def quotient_perm(L, N, n):
    """L/N as a permutation group on its cosets (regular action)."""
    cosets = []
    seen = set()
    for l in sorted(L):
        if l not in seen:
            c = frozenset(compose(l, x) for x in N)
            cosets.append(c)
            seen |= c
    idx = {}
    for i, c in enumerate(cosets):
        for x in c:
            idx[x] = i
    k = len(cosets)
    perms = set()
    for l in L:
        perms.add(tuple(idx[compose(l, next(iter(c)))] for c in cosets))
    return frozenset(perms) if k > 0 else frozenset([()])


def is_normal(N, L):
    return all(conj(l, N) == N for l in L)


S4 = frozenset(SYM[4])
subs_S4 = set()
for K in CLASSES[4]:
    for g in SYM[4]:
        subs_S4.add(conj(g, K))
sections = []
for L in subs_S4:
    for N in subs_S4:
        if N <= L and is_normal(N, L):
            Q = quotient_perm(L, N, 4)
            if not any(group_iso(Q, T) for T in sections):
                sections.append(Q)
print("   sections of S_4 up to isomorphism:", sorted(len(T) for T in sections))
check(len(sections) == 9, "S_4 has 9 sections up to isomorphism")
per_deg = []
for m in range(7):
    per_deg.append(sum(1 for K in CLASSES[m] if any(group_iso(K, T) for T in sections if len(T) == len(K))))
iso_count = sum(per_deg)
print("   classes isomorphic to a section of S_4, degrees 0..6:", per_deg, "total", iso_count, "; degrees 1..6:", iso_count - per_deg[0])
check(iso_count - per_deg[0] == 57, "57 classes of degree 1..6 isomorphic to a section of S_4 (58 with degree 0)")

# ---------------------------------------------------------------- C: species
print("   [%.0fs]" % (time.time() - T0))
print("C  explicit species")
# A species is a pair (struct, transport): struct(V) for a tuple V of labels
# returns a list of hashable structures; transport(s, f) for a dict f: V -> W.


def coset_species(n, H):
    """X^n/H: H-orbits of bijections [n] -> V (H <= S_n acting on [n])."""
    H = list(H)

    def canon_f(f):  # f a tuple: f[i] = label of position i
        return min((tuple(f[h[i]] for i in range(n)) for h in H), key=repr)

    def struct(V):
        if len(V) != n:
            return []
        return list({canon_f(f) for f in itertools.permutations(V)})

    def transport(s, f):
        return canon_f(tuple(f[x] for x in s))
    return (struct, transport)


def E_k(k):
    return (lambda V: [frozenset(V)] if len(V) == k else [],
            lambda s, f: frozenset(f[x] for x in s))


E_all = (lambda V: [frozenset(V)], lambda s, f: frozenset(f[x] for x in s))
E_plus = (lambda V: [frozenset(V)] if V else [], lambda s, f: frozenset(f[x] for x in s))
ZERO = (lambda V: [], lambda s, f: s)


def ssum(A, B):
    return (lambda V: [("L", a) for a in A[0](V)] + [("R", b) for b in B[0](V)],
            lambda s, f: (s[0], (A if s[0] == "L" else B)[1](s[1], f)))


def multiple(k, A):
    return (lambda V: [(i, a) for i in range(k) for a in A[0](V)],
            lambda s, f: (s[0], A[1](s[1], f)))


def subsets(V):
    for r in range(len(V) + 1):
        for U in itertools.combinations(V, r):
            yield U


def sprod(A, B):
    def struct(V):
        out = []
        for U in subsets(V):
            W = tuple(x for x in V if x not in U)
            for a in A[0](U):
                for b in B[0](W):
                    out.append((frozenset(U), a, b))
        return out

    def transport(s, f):
        U = s[0]
        return (frozenset(f[x] for x in U), A[1](s[1], f), B[1](s[2], f))
    return (struct, transport)


def scart(A, B):
    return (lambda V: [(a, b) for a in A[0](V) for b in B[0](V)],
            lambda s, f: (A[1](s[0], f), B[1](s[1], f)))


def set_partitions(V):
    V = list(V)
    if not V:
        yield []
        return
    first, rest = V[0], V[1:]
    for p in set_partitions(rest):
        yield [(first,)] + p
        for i in range(len(p)):
            yield p[:i] + [(first,) + p[i]] + p[i + 1:]


def scomp(A, B):
    """A o B (B[empty] must be empty)."""
    def struct(V):
        out = []
        for p in set_partitions(V):
            blocks = tuple(frozenset(b) for b in p)
            bstructs = [B[0](tuple(sorted(b, key=repr))) for b in blocks]
            if any(len(x) == 0 for x in bstructs):
                continue
            for a in A[0](blocks):
                for choice in itertools.product(*bstructs):
                    out.append((a, frozenset(zip(blocks, choice))))
        return out

    def transport(s, f):
        a, bs = s
        g = {b: frozenset(f[x] for x in b) for b, _ in bs}
        return (A[1](a, g), frozenset((g[b], B[1](t, f)) for b, t in bs))
    return (struct, transport)


def sfcomp(A, B):
    """A box B: A-structures on the set B[V]."""
    def struct(V):
        labels = tuple(B[0](V))
        return [a for a in A[0](labels)]

    def transport(s, f):
        # induced bijection on B-structures
        return A[1](s, _BoxMap(B, f))
    return (struct, transport)


class _BoxMap:
    def __init__(self, B, f):
        self.B, self.f = B, f

    def __getitem__(self, t):
        return self.B[1](t, self.f)


STAR = "*"


def sderiv(A):
    def struct(V):
        return A[0](tuple(V) + (STAR,))

    def transport(s, f):
        g = dict(f)
        g[STAR] = STAR
        return A[1](s, g)
    return (struct, transport)


def spoint(A):
    return (lambda V: [(a, v) for a in A[0](V) for v in V],
            lambda s, f: (A[1](s[0], f), f[s[1]]))


def mark(A, n, K):
    """Number of A-structures on [n] fixed by every element of K <= S_n."""
    V = tuple(range(n))
    S = A[0](V)
    gens = gens_of(K, n) if n > 0 else []
    cnt = 0
    for s in S:
        if all(A[1](s, {i: g[i] for i in range(n)}) == s for g in gens):
            cnt += 1
    return cnt


def P(*cycles, n):
    p = list(range(n))
    for c in cycles:
        for i in range(len(c)):
            p[c[i]] = c[(i + 1) % len(c)]
    return tuple(p)


def grp(n, *gens):
    return closure(list(gens), n)


X = coset_species(1, grp(1))
X2 = coset_species(2, grp(2))
E2 = E_k(2)
E3 = E_k(3)
C3 = coset_species(3, grp(3, P((0, 1, 2), n=3)))
C4 = coset_species(4, grp(4, P((0, 1, 2, 3), n=4)))
V4 = grp(4, P((0, 1), (2, 3), n=4), P((0, 2), (1, 3), n=4))
XV4 = coset_species(4, V4)
X3 = coset_species(3, grp(3))
S2_in_S2 = grp(2, P((0, 1), n=2))

# C4 vs X^4/V4: 6 structures each, equal at the five Young classes, differ at <(12)(34)>
check(len(C4[0](tuple(range(4)))) == 6 and len(XV4[0](tuple(range(4)))) == 6, "C4, X^4/V4 have 6 structures")
for lam in partitions(4):
    Y = young(lam)
    check(mark(C4, 4, Y) == mark(XV4, 4, Y), f"C4 ~ X^4/V4 at Young {lam}")
D = grp(4, P((0, 1), (2, 3), n=4))
print("   marks at <(12)(34)>: C4", mark(C4, 4, D), " X^4/V4", mark(XV4, 4, D))
check((mark(C4, 4, D), mark(XV4, 4, D)) == (2, 6), "C4, X^4/V4 marks 2, 6 at <(12)(34)>")
G2X2 = multiple(2, X2)
a, b = mark(sfcomp(C4, G2X2), 2, S2_in_S2), mark(sfcomp(XV4, G2X2), 2, S2_in_S2)
print("   (C4)box(2X^2), (X^4/V4)box(2X^2) fixed by S_2 on [2]:", a, b)
check((a, b) == (2, 6), "box separates C4 pair: 2 vs 6")

TC3 = multiple(3, C3)
check(len(TC3[0](tuple(range(3)))) == 6 and len(X3[0](tuple(range(3)))) == 6, "3C3, X^3 have 6 structures")
for lam in partitions(3):
    check(mark(TC3, 3, young(lam)) == mark(X3, 3, young(lam)), f"3C3 ~ X^3 at Young {lam}")
Z3 = grp(3, P((0, 1, 2), n=3))
check((mark(TC3, 3, Z3), mark(X3, 3, Z3)) == (6, 0), "3C3, X^3 at C3: 6 vs 0")
H6 = grp(6, P((0, 1), (2, 3), (4, 5), n=6))
F6 = coset_species(6, H6)
S3 = frozenset(SYM[3])
a, b = mark(sfcomp(F6, TC3), 3, S3), mark(sfcomp(F6, X3), 3, S3)
print("   (X^6/<(12)(34)(56)>)box(3C3), ...box X^3 fixed by S_3:", a, b)
check((a, b) == (24, 0), "inner box separates 3C3 pair: 24 vs 0")

# Outer box with a G of size 3 on [n]: images of Young subgroups generated by transpositions
outer_cases = 0
pair_cases = 0
# enumerate S_n-sets of size 3 as multisets of transitive sets
for n in range(0, 4):
    Sn = SYM[n]
    trans = [(K, math.factorial(n) // len(K)) for K in CLASSES[n] if math.factorial(n) // len(K) <= 3]
    for r in range(1, 4):
        for combo in itertools.combinations_with_replacement(range(len(trans)), r):
            if sum(trans[i][1] for i in combo) != 3:
                continue
            outer_cases += 1
            # build the S_n-set: points (j, coset)
            pts = []
            for j, i in enumerate(combo):
                K = trans[i][0]
                for g in Sn:
                    c = frozenset(compose(g, k) for k in K)
                    if (j, c) not in pts:
                        pts.append((j, c))
            idx = {p: t for t, p in enumerate(pts)}
            for lam in partitions(n) if n > 0 else [()]:
                Y = young(lam) if n > 0 else frozenset([()])
                pair_cases += n > 0
                img = frozenset(tuple(idx[(j, frozenset(compose(y, x) for x in c))] for (j, c) in pts) for y in Y)
                ok = any(canon(img, SYM[3]) == canon(young(mu), SYM[3]) for mu in partitions(3))
                check(ok, f"outer box: image of Young {lam} on size-3 set is Young")
print("   S_n-sets of size 3 (0 <= n <= 3) checked for outer box:", outer_cases, "; (set, Young subgroup) pairs with 1 <= n <= 3:", pair_cases)

# Z-collision pair at S2 x S2
EE = sprod(E2, E2)
L1 = ssum(EE, E_k(4))
R1 = ssum(sprod(X, E3), scomp(E2, E2))
Y22 = young((2, 2))
print("   E2.E2+E4 vs X.E3+E2(E2) at S2xS2:", mark(L1, 4, Y22), mark(R1, 4, Y22))
check((mark(L1, 4, Y22), mark(R1, 4, Y22)) == (3, 1), "Z-collision pair marks 3 vs 1 at S2xS2")
# their cycle indices agree: marks at all cyclic subgroups of S4
for K in CLASSES[4]:
    if is_cyclic(K):
        check(mark(L1, 4, K) == mark(R1, 4, K), "Z-collision pair equal at cyclic classes")

# section 5: 3X^2 vs 6E2, (E3.E) box
E3E = sprod(E3, E_all)
TX2 = multiple(3, X2)
SE2 = multiple(6, E2)
check((mark(TX2, 2, S2_in_S2), mark(SE2, 2, S2_in_S2)) == (0, 6), "3X^2, 6E2 marks 0, 6 at S2")
a, b = mark(sfcomp(E3E, TX2), 2, S2_in_S2), mark(sfcomp(E3E, SE2), 2, S2_in_S2)
la, lb = mark(sfcomp(E3E, TX2), 2, grp(2)), mark(sfcomp(E3E, SE2), 2, grp(2))
print("   (E3.E)box(3X^2), (E3.E)box(6E2): labelled", la, lb, " fixed by S2", a, b)
check((a, b, la, lb) == (0, 20, 20, 20), "mod-3 counterexample 0 vs 20")

# ---------------------------------------------------------------- D: congruence (*)
print("   [%.0fs]" % (time.time() - T0))
print("D  order-2 congruence on transitive S_m-sets")


def fixed_count(m, H, sigma_ct):
    """|(S_m/H)^sigma| for sigma of cycle type sigma_ct: |C(sigma)| * #(H cap class)/|H|."""
    # centraliser order of cycle type
    c = Counter(sigma_ct)
    cent = 1
    for k, mult in c.items():
        cent *= (k ** mult) * math.factorial(mult)
    inH = sum(1 for h in H if cycle_type(h) == sigma_ct)
    num = cent * inH
    assert num % len(H) == 0
    return num // len(H)


def inv_ct(m, j):
    return tuple(sorted([2] * j + [1] * (m - 2 * j), reverse=True))


def test_star(m, H, mod, step):
    """|Y^tau_j| mod `mod` equal for all j with fixed points congruent mod `step`."""
    vals = {}
    for j in range(0, m // 2 + 1):
        f = m - 2 * j
        vals[j] = fixed_count(m, H, inv_ct(m, j)) if j > 0 else math.factorial(m) // len(H)
    bad = []
    for j in vals:
        for k in vals:
            if k > j and ((m - 2 * j) - (m - 2 * k)) % step == 0 and (vals[j] - vals[k]) % mod:
                bad.append((j, k, vals[j], vals[k]))
    return bad


star_cases = 0
for m in range(1, 7):
    for H in CLASSES[m]:
        star_cases += 1
        check(not test_star(m, H, 4, 4), f"(*) mod 4 on S_{m}/H, |H|={len(H)}")
rng = random.Random(20261208)
for m in range(7, 11):
    for t in range(150):
        k = rng.choice([1, 1, 2, 2, 3])
        gens = []
        for _ in range(k):
            p = list(range(m))
            rng.shuffle(p)
            # bias towards small groups: use products of few short cycles sometimes
            if rng.random() < 0.6:
                q = list(range(m))
                pts = rng.sample(range(m), rng.choice([2, 2, 3, 4, 4, 6]) if m >= 6 else 2)
                for i in range(len(pts)):
                    q[pts[i]] = pts[(i + 1) % len(pts)]
                p = q
            gens.append(tuple(p))
        H = closure(gens, m, cap=5040)
        if H is None:
            continue
        star_cases += 1
        check(not test_star(m, H, 4, 4), f"(*) mod 4 on S_{m}/H, |H|={len(H)}")
print("   transitive S_m-sets tested (m <= 6 all classes; 7 <= m <= 10 sampled):", star_cases)

# control: step 2 must fail; observation: modulus 8 with step 8
fail8 = []
n8 = 0
for m in range(8, 11):
    for t in range(200):
        gens = []
        for _ in range(rng.choice([1, 2])):
            q = list(range(m))
            pts = rng.sample(range(m), rng.choice([2, 4, 6, 8]))
            for i in range(len(pts)):
                q[pts[i]] = pts[(i + 1) % len(pts)]
            gens.append(tuple(q))
        H = closure(gens, m, cap=5040)
        if H is None:
            continue
        n8 += 1
        b = test_star(m, H, 8, 8)
        if b:
            fail8.append((m, len(H), b[0]))
# Observation only (not a check, no expectation registered): the mod-8 analogue.
print("   observation, mod 8 with fixed points congruent mod 8: sampled groups", n8, "failures", len(fail8), fail8[:1])
# Observation only: odd analogue, elements of order 3 (and 1) in S_9 with fixed
# points congruent mod 9 (identity against three 3-cycles), modulus 9.
n9 = 0
fail9 = []
for t in range(300):
    m = 9
    gens = []
    for _ in range(rng.choice([1, 2])):
        q = list(range(m))
        pts = rng.sample(range(m), rng.choice([2, 3, 3, 6, 9]))
        for i in range(len(pts)):
            q[pts[i]] = pts[(i + 1) % len(pts)]
        gens.append(tuple(q))
    H = closure(gens, m, cap=5040)
    if H is None:
        continue
    n9 += 1
    a = math.factorial(m) // len(H)
    b = fixed_count(m, H, (3, 3, 3))
    if (a - b) % 9:
        fail9.append((len(H), a, b))
print("   observation, order 3 in S_9, |Y| against |Y^((123)(456)(789))| mod 9: sampled", n9, "failures", len(fail9), fail9[:1])
fail2 = [(m, H) for m in range(2, 7) for H in CLASSES[m] if test_star(m, H, 4, 2)]
print("   control: mod 4 with fixed points only congruent mod 2: failures", len(fail2))
check(len(fail2) > 0, "control: step 2 is not enough")

# ---------------------------------------------------------------- E: I_4 on explicit species
print("   [%.0fs]" % (time.time() - T0))
print("E  the invariant I_4 on explicit species")


def order2_classes(n):
    return [K for K in CLASSES[n] if len(K) == 2]


def invariant_vec(A, n, mod):
    """(labelled count, marks at order-2 classes mod `mod`)."""
    lab = mark(A, n, frozenset([ident(n)])) if n > 0 else len(A[0](()))
    return (lab,) + tuple(mark(A, n, K) % mod for K in order2_classes(n))


def equivalent(A, B, maxdeg, mod=4):
    return all(invariant_vec(A, n, mod) == invariant_vec(B, n, mod) for n in range(maxdeg + 1))


# pairs equivalent under I_4 and not isomorphic (different exact order-2 marks)
pair_a = (multiple(2, X2), multiple(4, E2))                 # degree 2: marks 0 vs 4 at S2
pair_b = (sprod(X, multiple(2, X2)), sprod(X, multiple(4, E2)))  # degree 3
F4a = ssum(coset_species(4, grp(4)), E_k(4))                # X^4 + ... degree 4
pair_c = (multiple(2, coset_species(4, grp(4, P((0, 1), n=4)))),
          ssum(coset_species(4, grp(4, P((0, 1), (2, 3), n=4))), multiple(4, coset_species(4, young((2, 1, 1))))))
pairs = [("2X^2 ~ 4E2", pair_a, 2), ("X.2X^2 ~ X.4E2", pair_b, 3)]
# find a degree-4 pair by search over small combinations
deg4 = [coset_species(4, K) for K in CLASSES[4]]
found = None
vecs = [invariant_vec(A, 4, 4) for A in deg4]
exact = [tuple(mark(A, 4, K) for K in CLASSES[4]) for A in deg4]
for i, j in itertools.combinations(range(len(deg4)), 2):
    for ci in range(1, 4):
        for cj in range(1, 4):
            vi = tuple(ci * x for x in exact[i])
            vj = tuple(cj * x for x in exact[j])
            o2 = [t for t, K in enumerate(CLASSES[4]) if len(K) == 2]
            if vi[0] == vj[0] and all((vi[t] - vj[t]) % 4 == 0 for t in o2) and vi != vj:
                found = (ci, i, cj, j)
                break
        if found:
            break
    if found:
        break
if found:
    ci, i, cj, j = found
    print("   degree-4 pair: K_i generators", gens_of(CLASSES[4][i], 4), "K_j generators", gens_of(CLASSES[4][j], 4))
    pairs.append((f"degree-4 pair {ci}*X^4/K{i} ~ {cj}*X^4/K{j}", (multiple(ci, deg4[i]), multiple(cj, deg4[j])), 4))

for name, (A, B), d in pairs:
    check(equivalent(A, B, d), f"I_4-equivalent: {name}")
    nonsame = any(mark(A, d, K) != mark(B, d, K) for K in CLASSES[d])
    check(nonsame, f"not isomorphic: {name}")
    print("   pair", name, ": I_4-equal, exact marks differ:", nonsame)

partners = [("X", X), ("E2", E2), ("X^2", X2), ("C3", C3), ("X+E2", ssum(X, E2)), ("E+", E_plus)]
ops_done = 0
for name, (A, B), d in pairs:
    tests = []
    tests.append(("deriv", sderiv(A), sderiv(B), d - 1))
    tests.append(("point", spoint(A), spoint(B), d))
    for pn, Hs in partners:
        tests.append(("sum " + pn, ssum(A, Hs), ssum(B, Hs), min(d + 1, 5)))
        tests.append(("prod " + pn, sprod(A, Hs), sprod(B, Hs), min(d + 2, 5)))
        tests.append(("cart " + pn, scart(A, Hs), scart(B, Hs), d))
        if d <= 3:
            tests.append((pn + " o A", scomp(Hs, A), scomp(Hs, B), 5 if d == 2 else 4))
    # A o H with H in {X, X+E2, E+}: degree d*1 ...
    for pn, Hs in [("X", X), ("X+E2", ssum(X, E2)), ("E+", E_plus)]:
        tests.append(("A o " + pn, scomp(A, Hs), scomp(B, Hs), 5 if d <= 3 else 4))
    # box: A as outer, G with |G[n]| = d
    gs = [("X^%d" % d, coset_species(d, grp(d))), ("E%d" % d, E_k(d)) , ("dX", multiple(d, X))]
    if d == 2:
        gs += [("X.E", sprod(X, E_all)), ("E2", E2)]
    for gn, Gs in gs:
        tests.append(("A box " + gn, sfcomp(A, Gs), sfcomp(B, Gs), 4))
    # box: A as inner, various outer F on |A[n]| points
    sizes = {len(A[0](tuple(range(n)))) for n in range(d + 1)}
    outs = [("E3.E", E3E), ("E2.E", sprod(E2, E_all)), ("X.E", sprod(X, E_all)), ("E2(E2).E", sprod(scomp(E2, E2), E_all))]
    if max(sizes) <= 8:  # outer species enumerate subsets of A[n]
        for on, Fo in outs:
            tests.append((on + " box A", sfcomp(Fo, A), sfcomp(Fo, B), d))
    for tn, L, R, md in tests:
        ok = equivalent(L, R, md)
        ops_done += 1
        check(ok, f"I_4 compatible: {name}: {tn}")
    kinds = Counter(t[0].split()[0] if " o " not in t[0] and " box " not in t[0] else
                    ("H o A" if t[0].endswith(" o A") else "A o H" if t[0].startswith("A o") else
                     "F box A" if t[0].endswith("box A") else "A box G") for t in tests)
    print("   ", name, ":", len(tests), "composites", dict(kinds))
print("   composites checked for I_4:", ops_done)

# control: the same pairs are separated by a mod-8 or exact order-2 mark somewhere,
# and the mod-3 analogue (3X^2 ~ 6E2) is broken by box, as in the record.
A, B = pair_a
check(invariant_vec(A, 2, 8) != invariant_vec(B, 2, 8), "control: 2X^2, 4E2 differ mod 8")

print()
print(f"{CHECKS[0]} checks, {len(FAILS)} failures")
sys.exit(1 if FAILS else 0)
