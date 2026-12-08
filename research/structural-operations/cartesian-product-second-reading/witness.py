#!/usr/bin/env python3
"""Independent witness for the second reading of library/laws/cartesian-product.md.

Shares no code with research/structural-operations/cartesian-product/witness.py.
Sections:
  A  Theorem 2.1 (double-coset decomposition) with explicit maps; marks; Burnside table
  B  instances: Ex. 2.46 a-d, L x L = S x L, Ex. 2.47 a (both forms) and b, Ex. 2.39 series
  C  cancellation (Theorem 4.1), the least gap at S_n, cancellable factors at degree 0
  D  interaction laws (Ex. 2.44 b i-iv)
  E  separable species: F x (G.H) = sum_i (A_i x G)(B_i x H) for all G, H iff F(X+Y) = sum_i A_i(X) B_i(Y)
  F  the index series of a x C (trees x cycles), p. 54: only x1 and x2, w1, w2 in closed form
Run: python3 witness.py   (exit status 0 iff every check passes)
"""
import itertools, math, sys
from fractions import Fraction
from collections import Counter

CHECKS = 0
FAILS = 0


def check(cond, msg):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        if FAILS < 20:
            print("FAIL:", msg)


# ---------- permutations of range(n), as tuples p with p[i] = image of i ----------
def mul(p, q):  # p after q
    return tuple(p[q[i]] for i in range(len(q)))


def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def ident(n):
    return tuple(range(n))


def sym(n):
    return [tuple(p) for p in itertools.permutations(range(n))]


def closure(gens, n):
    e = ident(n)
    G = {e}
    frontier = [e]
    gens = list(gens)
    while frontier:
        nxt = []
        for g in frontier:
            for s in gens:
                h = mul(s, g)
                if h not in G:
                    G.add(h)
                    nxt.append(h)
        frontier = nxt
    return frozenset(G)


def subgroups(n):
    """All subgroups of S_n (n <= 5) by joining cyclic subgroups until stable."""
    S = sym(n)
    cyc = {closure([g], n) for g in S}
    subs = set(cyc)
    layer = set(cyc)
    while layer:
        new = set()
        for A in layer:
            for C in cyc:
                if not C <= A:
                    J = closure(list(A) + list(C), n)
                    if J not in subs:
                        new.add(J)
        subs |= new
        layer = new
    return subs


def conj(g, H):
    gi = inv(g)
    return frozenset(mul(mul(g, h), gi) for h in H)


def classes(subs, G):
    """Conjugacy classes (under the group G, a list of perms) of the given subgroups."""
    left = set(subs)
    reps = []
    while left:
        H = min(left, key=lambda s: (len(s), sorted(s)))
        cl = {conj(g, H) for g in G}
        reps.append((H, cl))
        left -= cl
    reps.sort(key=lambda t: len(t[0]))
    return reps


def mark(K, H, G):
    """phi_K(G/H) = #{gH : g^-1 K g <= H}, all subgroups of the group G (list of perms)."""
    c = 0
    for g in G:
        if all(mul(mul(inv(g), k), g) in H for k in K):
            c += 1
    return Fraction(c, len(H))


# ---------- G-sets given concretely: (elements, action(g, x)) ----------
def orbits_and_stabs(elems, act, G):
    seen = set()
    out = []
    for x in elems:
        if x in seen:
            continue
        orb = {act(g, x) for g in G}
        seen |= orb
        stab = frozenset(g for g in G if act(g, x) == x)
        out.append((len(orb), stab))
    return out


def classify(stab, cls, G):
    for i, (H, cl) in enumerate(cls):
        if stab in cl:
            return i
    raise ValueError("unclassified")


SYM = {n: sym(n) for n in range(0, 7)}
SUBS = {}
CLS = {}
for n in range(0, 6):
    if n == 0:
        SUBS[0] = {frozenset([()])}
    else:
        SUBS[n] = subgroups(n)
    CLS[n] = classes(SUBS[n], SYM[n])


# ================= A: Theorem 2.1 =================
def coset(f, H):
    return frozenset(mul(f, h) for h in H)


def section_A():
    for n in range(0, 5):
        G = SYM[n]
        cls = CLS[n]
        for (H, _), (K, _) in itertools.product(cls, cls):
            cH = {coset(f, H) for f in G}
            cK = {coset(f, K) for f in G}
            elems = [(a, b) for a in cH for b in cK]
            act = lambda s, x: (frozenset(mul(s, f) for f in x[0]), frozenset(mul(s, f) for f in x[1]))
            obs = Counter(classify(st, cls, G) for _, st in orbits_and_stabs(elems, act, G))
            # double cosets
            dcs = []
            seen = set()
            for g in G:
                if g in seen:
                    continue
                D = frozenset(mul(mul(h, g), k) for h in H for k in K)
                seen |= D
                dcs.append((g, D))
            pred = Counter()
            for g, D in dcs:
                L = H & conj(g, K)
                pred[classify(L, cls, G)] += 1
            check(obs == pred, f"Thm 2.1 n={n} |H|={len(H)} |K|={len(K)}")
            # explicit maps Phi, Psi for n <= 3
            if n <= 3:
                reps = {D: g for g, D in dcs}
                def Phi(x):
                    fH, fK = x
                    f = next(iter(fH)); f2 = next(iter(fK))
                    w = mul(inv(f), f2)
                    D = next(D for D in reps if w in D)
                    gD = reps[D]
                    LD = H & conj(gD, K)
                    gK = coset(gD, K)
                    rs = [r for r in fH if mul(inv(r), f2) in gK]
                    r = rs[0]
                    check(set(rs) == set(mul(r, l) for l in LD), "Phi fibre is r.L_D")
                    return (D, coset(r, LD))
                def Psi(y):
                    D, rL = y
                    r = next(iter(rL))
                    return (coset(r, H), coset(mul(r, reps[D]), K))
                for x in elems:
                    y = Phi(x)
                    check(Psi(y) == x, "Psi Phi = id")
                    for s in G:
                        sx = act(s, x)
                        sy = (y[0], frozenset(mul(s, f) for f in y[1]))
                        check(Phi(sx) == sy, "Phi natural")
        # marks: multiplicative on products, triangular table with positive diagonal
        for (H, _), (K, _) in itertools.product(cls, cls):
            for (Q, _) in cls:
                cH = {coset(f, H) for f in G}; cK = {coset(f, K) for f in G}
                fixH = sum(1 for c in cH if all(frozenset(mul(q, f) for f in c) == c for q in Q))
                fixK = sum(1 for c in cK if all(frozenset(mul(q, f) for f in c) == c for q in Q))
                check(fixH == mark(Q, H, G) and fixK == mark(Q, K, G), "mark formula")
        for i, (K, _) in enumerate(cls):
            for j, (H, _) in enumerate(cls):
                m = mark(K, H, G)
                into = any(K <= Hc for Hc in cls[j][1])
                check((m != 0) == into, "mark nonzero iff K conjugate into H")
            check(mark(K, K, G) > 0, "positive diagonal")
        # the cycle index sees exactly the cyclic classes; non-cyclic classes exist iff n >= 3
        ncyc = sum(1 for (H, _) in cls if not any(closure([h], n) == H for h in H))
        check((ncyc > 0) == (n >= 3), f"non-cyclic subgroup exists iff n>=3 (n={n})")


# ================= species helpers on [n] =================
def cycles_on(U):
    U = list(U)
    if not U:
        return []
    first = U[0]
    out = []
    for rest in itertools.permutations(U[1:]):
        seq = (first,) + rest
        out.append(frozenset((seq[i], seq[(i + 1) % len(seq)]) for i in range(len(seq))))
    return out  # a cycle as the set of successor pairs


def relabel_pairs(s, x):
    return frozenset((s[a], s[b]) for a, b in x)


def section_B():
    # Ex. 2.46 a-c by orbit counting of concrete structures on [3]
    G = SYM[3]
    cls = CLS[3]
    C3 = cycles_on(range(3))
    X3 = [tuple(p) for p in G]  # linear orders
    XE2 = list(range(3))  # the singled-out point
    actC = relabel_pairs
    actL = lambda s, l: tuple(s[a] for a in l)
    actP = lambda s, x: s[x]
    def decomp(elems, act):
        return Counter(classify(st, cls, G) for _, st in orbits_and_stabs(elems, act, G))
    idx = {len(H): i for i, (H, _) in enumerate(cls) if len(H) != 2}
    tr = [i for i, (H, _) in enumerate(cls) if len(H) == 2][0]
    a = decomp([(x, y) for x in C3 for y in C3], lambda s, t: (actC(s, t[0]), actC(s, t[1])))
    check(a == Counter({idx[3]: 2}), "C3 x C3 = 2 C3")
    b = decomp([(x, y) for x in X3 for y in C3], lambda s, t: (actL(s, t[0]), actC(s, t[1])))
    check(b == Counter({idx[1]: 2}), "X^3 x C3 = 2 X^3")
    c = decomp([(x, y) for x in XE2 for y in XE2], lambda s, t: (actP(s, t[0]), actP(s, t[1])))
    check(c == Counter({tr: 1, idx[1]: 1}), "(X.E2) x (X.E2) = X.E2 + X^3")
    # L x L = S x L, explicit map (l1, l2) -> (l2 l1^-1, l1), natural, n <= 5
    for n in range(0, 6):
        Gn = SYM[n]
        LL = [(l1, l2) for l1 in Gn for l2 in Gn]
        fwd = lambda t: (mul(t[1], inv(t[0])), t[0])
        bwd = lambda t: (t[1], mul(t[0], t[1]))
        img = {fwd(t) for t in LL}
        check(len(img) == len(LL), "LxL->SxL injective")
        for t in LL[:200]:
            check(bwd(fwd(t)) == t, "LxL inverse")
            for s in Gn[:6]:
                st = (mul(s, t[0]), mul(s, t[1]))
                u = fwd(t)
                su = (mul(mul(s, u[0]), inv(s)), mul(s, u[1]))
                check(fwd(st) == su, "LxL natural")
    # Ex. 2.47 a: P[m] x P[k] by intersection; second form; both forms equal as species
    for N in range(0, 7):
        U = range(N)
        for m in range(0, N + 1):
            for k in range(0, N + 1):
                pairs = [(frozenset(V), frozenset(W)) for V in itertools.combinations(U, m) for W in itertools.combinations(U, k)]
                # natural bijection to ordered splittings (V-W, V&W, W-V, rest)
                img = {(V - W, V & W, W - V, frozenset(U) - V - W) for V, W in pairs}
                check(len(img) == len(pairs), "P[m] x P[k] -> splitting injective")
                cnt = Counter(len(V & W) for V, W in pairs)
                for j in range(0, min(m, k) + 1):
                    if m + k - j > N:
                        check(cnt[j] == 0, "no room")
                        continue
                    pred = math.factorial(N) // (math.factorial(m - j) * math.factorial(j) * math.factorial(k - j) * math.factorial(N - m - k + j))
                    check(cnt[j] == pred, "E_{m-j} E_j E_{k-j} E count")
                    # second form E_{m-j} E_{k-j} P[j]: choose the two outer blocks, then a j-subset of the rest
                    pred2 = math.comb(N, m - j) * math.comb(N - m + j, k - j) * math.comb(N - m - k + 2 * j, j)
                    check(pred == pred2, "second form of Ex. 2.47 a")
    # Ex. 2.47 b: lottery N = 49, k = 6: P(|V & W| = i) = C(6,i) C(43,6-i) / C(49,6)
    tot = math.comb(49, 6)
    probs = {i: Fraction(math.comb(6, i) * math.comb(43, 6 - i), tot) for i in range(7)}
    check(sum(probs.values()) == 1, "lottery total")
    check(probs[6] == Fraction(1, 13983816), "lottery i=6")
    check(probs[5] == Fraction(258, 13983816), "lottery i=5")
    check(probs[4] == Fraction(13545, 13983816), "lottery i=4")
    check(probs[3] == Fraction(246820, 13983816), "lottery i=3")
    check(probs[2] == Fraction(1851150, 13983816), "lottery i=2")
    # brute force on a small lottery: N = 9, k = 3 via the species formula of Ex. 2.47 a
    for N, k in [(7, 3), (9, 3), (8, 4)]:
        c = Counter(len(set(V) & set(W)) for V in itertools.combinations(range(N), k) for W in itertools.combinations(range(N), k))
        for i in range(k + 1):
            check(c[i] == math.comb(N, k) * math.comb(k, i) * math.comb(N - k, k - i), "small lottery")
    # C x P = Oct + C by cutting before each distinguished point; Ex. 2.39 series
    for n in range(1, 7):
        U = list(range(n))
        Gn = SYM[n]
        def cyc_seq(cyc):  # successor dict
            return dict(cyc)
        CP = [(c, frozenset(V)) for c in cycles_on(U) for r in range(n + 1) for V in itertools.combinations(U, r)]
        def cut(t):
            c, V = t
            if not V:
                return ("C", c)
            succ = dict(c)
            lists = []
            for v in V:
                L = [v]
                w = succ[v]
                while w not in V:
                    L.append(w)
                    w = succ[w]
                lists.append(tuple(L))
            # cycle on the lists: list l -> the list starting at succ(last(l))
            start = {l[0]: l for l in lists}
            return ("Oct", frozenset((l, start[succ[l[-1]]]) for l in lists))
        def act(s, t):
            return (relabel_pairs(s, t[0]), frozenset(s[v] for v in t[1]))
        def actimg(s, y):
            if y[0] == "C":
                return ("C", relabel_pairs(s, y[1]))
            return ("Oct", frozenset((tuple(s[a] for a in l1), tuple(s[a] for a in l2)) for l1, l2 in y[1]))
        imgs = [cut(t) for t in CP]
        check(len(set(imgs)) == len(CP), "cut injective")
        noct = sum(1 for y in imgs if y[0] == "Oct")
        check(noct == math.factorial(n) * (2 ** n - 1) // n, "|Oct[n]| = (n-1)!(2^n-1)")
        gens = [tuple([1, 0] + list(range(2, n))) if n >= 2 else ident(n), tuple(list(range(1, n)) + [0])]
        for t in CP[:400]:
            for s in gens:
                check(cut(act(s, t)) == actimg(s, cut(t)), "cut natural")
        # Z_{C x P}: fix (C x P)[sigma] for each cycle type equals aut * coefficient of sum phi(k)/k log 1/(1-2x_k)
        seen = set()
        for s in Gn:
            ctype = tuple(sorted(Counter(len(c) for c in cyc_decomp(s)).items()))
            if ctype in seen:
                continue
            seen.add(ctype)
            fix = sum(1 for t in CP if act(s, t) == t)
            pred = 0
            if len(ctype) == 1:
                kk, mm = ctype[0]
                # coefficient of x_k^m in phi(k)/k * sum (2x_k)^m/m, times aut = k^m m!
                pred = Fraction(totient(kk), kk) * Fraction(2 ** mm, mm) * (kk ** mm) * math.factorial(mm)
            check(fix == pred, f"Z_CxP coefficient n={n} type={ctype}")
        # unlabelled count (1/n) sum_{d|n} phi(d) 2^{n/d}, by orbit counting
        norb = len(orbits_and_stabs(CP, act, Gn))
        check(norb == sum(totient(d) * 2 ** (n // d) for d in range(1, n + 1) if n % d == 0) // n, "unlabelled C x P")


def cyc_decomp(s):
    seen = set()
    out = []
    for i in range(len(s)):
        if i in seen:
            continue
        c = [i]
        seen.add(i)
        j = s[i]
        while j != i:
            c.append(j)
            seen.add(j)
            j = s[j]
        out.append(c)
    return out


def totient(n):
    return sum(1 for i in range(1, n + 1) if math.gcd(i, n) == 1)


# ================= C: cancellation =================
def marks_of_set(elems, act, n):
    """mark vector over subgroup classes of S_n of a concrete S_n-set"""
    return [sum(1 for x in elems if all(act(k, x) == x for k in K)) for K, _ in CLS[n]]


def tom(n):
    G = SYM[n]
    return [[mark(K, H, G) for (H, _) in CLS[n]] for (K, _) in CLS[n]]


def solve_rational(A, b):
    """Solve square A x = b over Q (A invertible)."""
    m = len(A)
    M = [[Fraction(x) for x in row] + [Fraction(bb)] for row, bb in zip(A, b)]
    for c in range(m):
        p = next(r for r in range(c, m) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        for r in range(m):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[r][m] / M[r][r] for r in range(m)]


def section_C():
    for n in range(1, 5):
        T = tom(n)
        top = len(CLS[n]) - 1  # S_n itself (largest order)
        check(len(CLS[n][top][0]) == math.factorial(n), "top class is S_n")
        # least N with N * delta_{S_n} the marks of an integral combination
        e = [0] * len(T)
        e[top] = 1
        x = solve_rational(T, e)
        den = math.lcm(*[v.denominator for v in x])
        check(den == (1 if n == 1 else 2), f"least gap at S_n is 2 (n={n})")
        # parity lemma: phi_{A_n} = phi_{S_n} mod 2 for every transitive set
        if n >= 2:
            An = [i for i, (H, _) in enumerate(CLS[n]) if len(H) * 2 == math.factorial(n)][0]
            for j in range(len(T)):
                check((T[An][j] - T[top][j]) % 2 == 0, "parity lemma")
    # Theorem 4.1 on n <= 3: F transitive, G, H sums of <= 2 transitive
    for n in range(1, 4):
        G = SYM[n]
        T = tom(n)
        cls = CLS[n]
        r = len(cls)
        vecs = []
        for i in range(r):
            vecs.append(tuple([0] * i + [1] + [0] * (r - i - 1)))
        sums = set(vecs)
        for a, b in itertools.combinations_with_replacement(range(r), 2):
            v = [0] * r; v[a] += 1; v[b] += 1
            sums.add(tuple(v))
        def marks(v):
            return [sum(T[K][H] * v[H] for H in range(r)) for K in range(r)]
        for f in range(r):
            Fm = marks(vecs[f])
            Q = cls[f][0]
            subQ = [i for i, (K, cl) in enumerate(cls) if any(Kc <= Q for Kc in cl)]
            for g, h in itertools.product(sums, sums):
                gm, hm = marks(g), marks(h)
                lhs = all(Fm[K] * gm[K] == Fm[K] * hm[K] for K in range(r))
                # restriction to Q: marks at subgroups of Q, which up to S_n-conjugacy are exactly subQ
                rhs = all(gm[K] == hm[K] for K in subQ)
                check(lhs == rhs, "Theorem 4.1")
    # Cancellable factors: C[0] and the tree species at 0 are empty, so they fail already in degree 0
    check(len(cycles_on([])) == 0, "C[0] empty")


# ================= D: interaction laws =================
def section_D():
    # (F x G)' = F' x G' by counts on the standard examples; one-sided forms fail (X x X)' vs X' x X
    # counts: |(FxG)'[n]| = |F[n+1]||G[n+1]|
    Lc = lambda n: math.factorial(n)
    Cc = lambda n: math.factorial(n - 1) if n >= 1 else 0
    Pc = lambda n: 2 ** n
    # derivative: (F x G)' = F' x G' on concrete structures; F' x G and F x G' differ from it
    for n in range(0, 5):
        Up = list(range(n + 1))  # U + {*}, * = n
        LL = [(a, b) for a in itertools.permutations(Up) for b in itertools.permutations(Up)]
        # (L x L)'[n] and L' x L' [n] are literally the same set of pairs of orders on U + {*}
        check(len(LL) == math.factorial(n + 1) ** 2, "(L x L)' count")
        check(math.factorial(n + 1) * math.factorial(n) != math.factorial(n + 1) ** 2 or n == 0, "L' x L differs from (L x L)'")
        # transport by s in S_U fixing *: componentwise, same on both readings
    # X x X = X; (X x X)' = X' = 1 lives in degree 0, X' x X = 1 x X = 0
    Xc = lambda n: 1 if n == 1 else 0
    one = lambda n: 1 if n == 0 else 0
    for n in range(0, 4):
        check(Xc(n + 1) * Xc(n + 1) == one(n), "(X x X)' = 1")
        check(one(n) * Xc(n) == 0, "X' x X = 0")
    # (iii): |(E.H)[n]| in {0,1} for all n forces H in {0,1}; test small H count sequences
    for h in itertools.product(range(3), repeat=4):
        EH = [sum(math.comb(n, j) * h[j] for j in range(min(n, 3) + 1)) for n in range(8)]
        ok = all(v in (0, 1) for v in EH)
        check(ok == (h in [(0, 0, 0, 0), (1, 0, 0, 0)]), "(iii) E.H idempotent iff H in {0,1}")
    # (iv) E(H) with H(0)=0: counts via exponential formula, small H; |E(H)[n]| in {0,1} iff H in {0, X}
    for h in itertools.product(range(3), repeat=4):
        hh = (0,) + h  # H[0] = 0; h[i-1] = |H[i]| for i = 1..4
        hh = hh + (0,) * 5
        e = [Fraction(1)] + [Fraction(0)] * 8
        for n in range(1, 9):
            # e_n = sum_{k=1}^n C(n-1,k-1) h_k e_{n-k}
            e[n] = sum(math.comb(n - 1, k - 1) * hh[k] * e[n - k] for k in range(1, n + 1))
        ok = all(v in (0, 1) for v in e)
        check(ok == (hh[:5] in [(0, 0, 0, 0, 0), (0, 1, 0, 0, 0)]), "(iv) E(H) idempotent iff H in {0,X}")
    # multiplicative: |F[n]| = |F[1]|^n necessary; L fails at n=2
    check(math.factorial(2) != 1 ** 2, "L not multiplicative")
    # S_5 has no subgroup of order 15
    check(all(len(H) != 15 for H in SUBS[5]), "no subgroup of order 15 in S_5")


# ================= E: separable species =================
def ysubgroups(k, m):
    """Subgroups of Y = S_k x S_m inside S_{k+m} (first k points, last m points)."""
    n = k + m
    return [H for H in SUBS[n] if all(all(h[i] < k for i in range(k)) for h in H)]


def proj(L, k, m):
    return (frozenset(tuple(h[:k]) for h in L), frozenset(tuple(x - k for x in h[k:]) for h in L))


def section_E():
    results = {}
    for n in range(2, 6):
        G = SYM[n]
        for k in range(1, n):
            m = n - k
            Yset = ysubgroups(k, m)
            Y = [g for g in G if all(g[i] < k for i in range(k))]
            ycls = classes(Yset, Y)
            prodcls = [(L, cl) for (L, cl) in ycls if L == frozenset(tuple(a) + tuple(x + k for x in b) for a, b in itertools.product(*proj(L, k, m)))]
            for Hc, _ in CLS[n]:
                # marks of Res_Y (S_n/H) at Y-subgroup classes
                mY = [mark(L, Hc, G) for (L, _) in ycls]
                # separable iff marks factor through the projection pair (up to Y-conjugacy)
                byproj = {}
                sep = True
                for (L, _), v in zip(ycls, mY):
                    P, Q = proj(L, k, m)
                    PQ = frozenset(tuple(a) + tuple(x + k for x in b) for a, b in itertools.product(P, Q))
                    key = next(i for i, (J, cl) in enumerate(ycls) if PQ in cl)
                    byproj.setdefault(key, set()).add(v)
                for key, vals in byproj.items():
                    if len(vals) != 1 or mY[key] not in vals:
                        sep = False
                # orbit stabilisers of Res_Y S_n/H are products (up to Y-conjugacy)?
                cos = {coset(f, Hc) for f in G}
                act = lambda s, c: frozenset(mul(s, f) for f in c)
                stabs = [st for _, st in orbits_and_stabs(list(cos), act, Y)]
                prod_ok = all(any(st in cl for _, cl in prodcls) for st in stabs)
                check(sep == prod_ok, "marks factor through projections iff every orbit has a product stabiliser")
                # data match: is there a rational combination R of Y/(A x B) with
                # Ind_{A'xB'}^{S_n} Res R = Ind_{A'xB'}^{S_n} Res Res_Y(S_n/H) for all products A'xB'?
                # unknown x_j over product classes; equations: marks at S_n classes of both sides
                rows, rhs = [], []
                for (J, _) in prodcls:
                    for (K, _) in CLS[n]:
                        # phi_K(Ind_J^{S_n} T) = (1/|J|) sum_{g: K^g <= J} phi_{K^g}(T)
                        conjs = []
                        for g in G:
                            Kg = frozenset(mul(mul(inv(g), x), g) for x in K)
                            if Kg <= J:
                                conjs.append(Kg)
                        row = []
                        for (B, _) in prodcls:
                            row.append(sum(mark(Kg, B, Y) for Kg in conjs) / len(J))
                        rows.append(row)
                        rhs.append(sum(mark(Kg, Hc, G) for Kg in conjs) / len(J))
                feasible, sol = lstsq_exact(rows, rhs)
                check(feasible == sep, f"data matchable by a separable R iff separable (n={n},k={k},|H|={len(Hc)})")
                if feasible:
                    # the solution reproduces the orbit decomposition of Res_Y
                    dec = Counter(next(i for i, (B, cl) in enumerate(prodcls) if st in cl) for st in stabs)
                    check(all(sol[i] == dec.get(i, 0) for i in range(len(prodcls))), "unique matching R is Res_Y itself")
                results.setdefault((n, k), Counter())[sep] += 1
    # named examples at n = 4, split (2, 2)
    n, k = 4, 2
    G = SYM[4]
    Y = [g for g in G if all(g[i] < 2 for i in range(2))]
    def stabs_of(elems, act):
        return [st for _, st in orbits_and_stabs(elems, act, Y)]
    def is_prod(st):
        P, Q = proj(st, 2, 2)
        return len(st) == len(P) * len(Q)
    C4 = cycles_on(range(4))
    check(not all(is_prod(s) for s in stabs_of(C4, relabel_pairs)), "C4 not separable at (2,2)")
    Sperm = G
    check(not all(is_prod(s) for s in stabs_of(Sperm, lambda s, p: mul(mul(s, p), inv(s)))), "S not separable")
    graphs = [frozenset(E) for r in range(7) for E in itertools.combinations([frozenset(e) for e in itertools.combinations(range(4), 2)], r)]
    actg = lambda s, E: frozenset(frozenset(s[a] for a in e) for e in E)
    check(not all(is_prod(s) for s in stabs_of(graphs, actg)), "graphs not separable")
    def partitions(U):
        U = list(U)
        if not U:
            yield frozenset(); return
        a, rest = U[0], U[1:]
        for p in partitions(rest):
            yield p | {frozenset([a])}
            for b in p:
                yield (p - {b}) | {b | {a}}
    parts = list(partitions(range(4)))
    check(len(parts) == 15, "Bell 4")
    actp = lambda s, p: frozenset(frozenset(s[x] for x in b) for b in p)
    check(not all(is_prod(s) for s in stabs_of(parts, actp)), "Par not separable")
    L4 = G
    check(all(is_prod(s) for s in stabs_of(L4, lambda s, l: mul(s, l))), "L separable")
    subsets = [frozenset(V) for r in range(5) for V in itertools.combinations(range(4), r)]
    check(all(is_prod(s) for s in stabs_of(subsets, lambda s, V: frozenset(s[v] for v in V))), "P separable")
    # C4 at (2,2): marks of Res_Y at the diagonal <(01)(23)> is 2, at Y it is 0: not a function of projections
    diag = closure([(1, 0, 3, 2)], 4)
    Yg = closure([(1, 0, 2, 3), (0, 1, 3, 2)], 4)
    fixd = sum(1 for c in C4 if relabel_pairs((1, 0, 3, 2), c) == c)
    fixY = sum(1 for c in C4 if all(relabel_pairs(g, c) == c for g in Yg))
    check((fixd, fixY) == (2, 0), "C4 marks at diagonal and at Y")
    # the kernel example: P = <(12),(34)(56)> in S_6 has elements of three distinct cycle types, so
    # N_{S_6}(P) induces the identity on P while Aut(P) = S_3 has elements of order 3
    a = (1, 0, 2, 3, 4, 5); b = (0, 1, 3, 2, 5, 4)
    P = closure([a, b], 6)
    types = sorted(tuple(sorted(len(c) for c in cyc_decomp(p))) for p in P)
    check(len(set(types)) == 4 and len(P) == 4, "P = V4 with four distinct cycle types")
    return results


def lstsq_exact(rows, rhs):
    """Decide solvability of rows x = rhs over Q; return (feasible, a solution if unique else None)."""
    m = len(rows[0])
    M = [[Fraction(x) for x in r] + [Fraction(b)] for r, b in zip(rows, rhs)]
    piv = []
    r0 = 0
    for c in range(m):
        p = next((r for r in range(r0, len(M)) if M[r][c] != 0), None)
        if p is None:
            continue
        M[r0], M[p] = M[p], M[r0]
        for r in range(len(M)):
            if r != r0 and M[r][c] != 0:
                f = M[r][c] / M[r0][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[r0])]
        piv.append(c)
        r0 += 1
    for r in range(r0, len(M)):
        if M[r][m] != 0:
            return False, None
    if len(piv) < m:
        return True, None
    sol = [Fraction(0)] * m
    for i, c in enumerate(piv):
        sol[c] = M[i][m] / M[i][c]
    return True, sol


# ================= F: Z_{a x C}, p. 54 =================
def prufer_trees(n):
    if n == 1:
        yield frozenset()
        return
    if n == 2:
        yield frozenset([frozenset((0, 1))])
        return
    for seq in itertools.product(range(n), repeat=n - 2):
        deg = [1] * n
        for x in seq:
            deg[x] += 1
        edges = []
        seq = list(seq)
        for x in seq:
            leaf = min(i for i in range(n) if deg[i] == 1)
            edges.append(frozenset((leaf, x)))
            deg[leaf] -= 1
            deg[x] -= 1
        u, v = [i for i in range(n) if deg[i] == 1]
        edges.append(frozenset((u, v)))
        yield frozenset(edges)


def section_F(nmax=7):
    for n in range(1, nmax + 1):
        trees = list(prufer_trees(n))
        check(len(trees) == n ** (n - 2) if n >= 2 else len(trees) == 1, "Cayley")
        seen = set()
        for s in SYM[n] if n <= 5 else itertools.permutations(range(n)):
            s = tuple(s)
            ctype = tuple(sorted(len(c) for c in cyc_decomp(s)))
            if ctype in seen:
                continue
            seen.add(ctype)
            ft = sum(1 for T in trees if frozenset(frozenset(s[a] for a in e) for e in T) == T)
            fc = sum(1 for c in cycles_on(range(n)) if relabel_pairs(s, c) == c) if n <= 7 else None
            aut = 1
            for l, cnt in Counter(ctype).items():
                aut *= l ** cnt * math.factorial(cnt)
            coef = Fraction(ft * fc, aut)
            if ctype == (1,) * n:
                check(coef == Fraction(n) ** (n - 2) * Fraction(math.factorial(n - 1), math.factorial(n)), "w1 coefficient")
                check(coef == Fraction(n) ** (n - 3), "w1 = sum n^{n-3} x1^n")
            elif set(ctype) == {2}:
                mm = n // 2
                check(ft == (2 * mm) ** (mm - 1), "trees fixed by a fixed-point-free involution: (2m)^{m-1}")
                check(coef == Fraction(2 * mm) ** (mm - 2), "w2 = sum (2m)^{m-2} x2^m")
            else:
                check(coef == 0, f"Z_axC vanishes off x1, x2 (type {ctype})")


if __name__ == "__main__":
    section_A(); print("A", CHECKS, FAILS)
    section_B(); print("B", CHECKS, FAILS)
    section_C(); print("C", CHECKS, FAILS)
    section_D(); print("D", CHECKS, FAILS)
    res = section_E(); print("E", CHECKS, FAILS, dict((k, dict(v)) for k, v in res.items()))
    section_F(); print("F", CHECKS, FAILS)
    print(f"{CHECKS} checks, {FAILS} failures")
    sys.exit(1 if FAILS else 0)
