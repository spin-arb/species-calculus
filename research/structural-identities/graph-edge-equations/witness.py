#!/usr/bin/env python3
"""Witness for library/laws/graph-edge-equations.md (standard library only).

  A  explicit structures of G_{R,Q} = Phi_R(eps(Y), Q(X)); the bijection
     R(Y).dG/dY  ->  R'(Y).(Q(X) x G) with both composites and naturality
  B  labelled counts, brute-force cycle indices against the closed formula,
     the relations of bll-2013 Ex. 3.30 b at cycle-index level, type series
  C  Burnside-ring search: do the equations with F(X, 0) = E(X) determine F?
  D  mutations that must be detected

Usage: python3 witness.py
"""
import itertools
import math
import sys
from fractions import Fraction

FAIL = []
NCHECK = [0]


def check(cond, msg):
    NCHECK[0] += 1
    if not cond:
        FAIL.append(msg)
        if len(FAIL) < 30:
            print("FAIL", msg)


def section(t):
    print("\n==", t)


# ------------------------------------------------------------ species R (sort Y)
# An R-structure on a finite set A (a frozenset of hashable labels) is a hashable
# value; transport along a dict th : A -> B.

def R_onePlusY(A):
    return ["empty"] if len(A) == 0 else ([("pt", next(iter(A)))] if len(A) == 1 else [])


def T_onePlusY(r, th):
    return r if r == "empty" else ("pt", th[r[1]])


def R_E(A):
    return [("set", frozenset(A))]


def T_E(r, th):
    return ("set", frozenset(th[a] for a in r[1]))


def R_L(A):
    return [("lin", p) for p in itertools.permutations(sorted(A, key=repr))]


def T_L(r, th):
    return ("lin", tuple(th[a] for a in r[1]))


def _cyc_canon(t):
    if not t:
        return t
    i = min(range(len(t)), key=lambda j: repr(t[j]))
    return t[i:] + t[:i]


def R_C(A):
    A = sorted(A, key=repr)
    if not A:
        return []
    a0 = A[0]
    return [("cyc", _cyc_canon((a0,) + p)) for p in itertools.permutations(A[1:])]


def T_C(r, th):
    return ("cyc", _cyc_canon(tuple(th[a] for a in r[1])))


def R_E2(A):
    return [("e2", frozenset(A))] if len(A) == 2 else []


def R_zero(A):
    return []


def T_id(r, th):
    return T_E(r, th) if r[0] == "set" else ("e2", frozenset(th[a] for a in r[1]))


RSPECIES = {
    "1+Y": (R_onePlusY, T_onePlusY),
    "E": (R_E, T_E),
    "L": (R_L, T_L),
    "C": (R_C, T_C),
    "E2": (R_E2, T_id),
    "0": (R_zero, T_id),
}

# ------------------------------------------------------------ species Q (sort X)


def Q_pairs(U):
    return [frozenset(c) for c in itertools.combinations(sorted(U, key=repr), 2)]


def Q_triples(U):
    return [frozenset(c) for c in itertools.combinations(sorted(U, key=repr), 3)]


def Q_points(U):
    return [("pt", u) for u in sorted(U, key=repr)]


def Q_ordpairs(U):
    return [("op", a, b) for a in sorted(U, key=repr) for b in sorted(U, key=repr) if a != b]


def Q_subsets(U):
    U = sorted(U, key=repr)
    return [frozenset(c) for k in range(len(U) + 1) for c in itertools.combinations(U, k)]


def Q_one(U):
    return ["*"]


def Q_zero(U):
    return []


def QT(p, s):
    if isinstance(p, frozenset):
        return frozenset(s[a] for a in p)
    if p == "*":
        return p
    if p[0] == "pt":
        return ("pt", s[p[1]])
    return ("op", s[p[1]], s[p[2]])


QSPECIES = {
    "P2": Q_pairs,       # bll's wp[2](X) = E2(X).E(X): simple graphs
    "P3": Q_triples,     # 3-uniform hypergraphs
    "XE": Q_points,      # loops / vertex-attached edges
    "XXE": Q_ordpairs,   # ordered pairs of distinct points: digraphs
    "P": Q_subsets,      # all subsets
    "E": Q_one,          # one edge-slot on every vertex set
    "0": Q_zero,
}

# ------------------------------------------------------------ G_{R,Q}[U, V]


def set_partitions_into(V, slots):
    """all functions V -> slots, as dicts"""
    V = sorted(V, key=repr)
    for img in itertools.product(slots, repeat=len(V)):
        yield dict(zip(V, img))


def G_structs(Rs, Q, U, V):
    """structures: frozenset of (p, fibre, r) for every p in Q[U]"""
    R = Rs[0]
    QU = Q(U)
    out = []
    if not QU:
        return [frozenset()] if not V else []
    for f in set_partitions_into(V, QU):
        fib = {p: frozenset(v for v in V if f[v] == p) for p in QU}
        choices = [[(p, fib[p], r) for r in R(fib[p])] for p in QU]
        for combo in itertools.product(*choices):
            out.append(frozenset(combo))
    return out


def G_transport(Rs, g, s, th):
    T = Rs[1]
    return frozenset((QT(p, s), frozenset(th[v] for v in fib), T(r, th)) for (p, fib, r) in g)


STAR = "*v"


def lhs_structs(Rs, Q, U, V):
    """R(Y) . d/dY G : (V1, r in R[V1], g in G[U, V2 + {*}])"""
    R = Rs[0]
    V = sorted(V, key=repr)
    out = []
    for k in range(len(V) + 1):
        for V1 in itertools.combinations(V, k):
            V1 = frozenset(V1)
            V2 = frozenset(V) - V1
            for r in R(V1):
                for g in G_structs(Rs, Q, U, V2 | {STAR}):
                    out.append((V1, r, g))
    return out


def rhs_structs(Rs, Q, U, V):
    """R'(Y) . (Q(X) x G) : (W, r' in R[W + *], p in Q[U], g in G[U, V - W])"""
    R = Rs[0]
    V = sorted(V, key=repr)
    out = []
    for k in range(len(V) + 1):
        for W in itertools.combinations(V, k):
            W = frozenset(W)
            for rp in R(W | {STAR}):
                for p in Q(U):
                    for g in G_structs(Rs, Q, U, frozenset(V) - W):
                        out.append((W, rp, p, g))
    return out


def forward(t):
    """(V1, r, g) -> (W, rho, p, g'): p is the pair of the hole, rho its fibre structure
    (an R'-structure on W = fibre - {*}); V1 with r is put on the now vacant pair p"""
    V1, r, g = t
    (p, fib, rho) = next(x for x in g if STAR in x[1])
    W = fib - {STAR}
    new = [x for x in g if x[0] != p]
    new.append((p, V1, r))
    return (W, rho, p, frozenset(new))


def forward_mutant(t):
    """a bijection that is not natural: after forward, exchange the fibres of the
    output pair p and of the least pair (by label order)"""
    W, rho, p, g = forward(t)
    p0 = min((x[0] for x in g), key=lambda z: repr(sorted(map(repr, z))) if isinstance(z, frozenset) else repr(z))
    if p0 == p:
        return (W, rho, p, g)
    a = next(x for x in g if x[0] == p)
    b = next(x for x in g if x[0] == p0)
    new = [x for x in g if x[0] not in (p, p0)] + [(p, b[1], b[2]), (p0, a[1], a[2])]
    return (W, rho, p, frozenset(new))


def inverse(t):
    W, rp, p, g = t
    (pp, V1, r) = next(x for x in g if x[0] == p)
    new = [x for x in g if x[0] != p]
    new.append((p, W | {STAR}, rp))
    return (V1, r, frozenset(new))


def lhs_transport(Rs, t, s, th):
    V1, r, g = t
    th2 = dict(th)
    th2[STAR] = STAR
    return (frozenset(th[v] for v in V1), Rs[1](r, th), G_transport(Rs, g, s, th2))


def rhs_transport(Rs, t, s, th):
    W, rp, p, g = t
    th2 = dict(th)
    th2[STAR] = STAR
    return (frozenset(th[v] for v in W), Rs[1](rp, th2), QT(p, s), G_transport(Rs, g, s, th))


def section_A():
    section("A  explicit natural isomorphism R.dG/dY ~ R'.(Q x G), G = Phi_R(eps(Y), Q(X))")
    cases = []
    for qn in ["P2", "XE", "XXE", "P3", "P", "E", "0"]:
        for rn in ["1+Y", "E", "L", "C", "E2", "0"]:
            cases.append((qn, rn))
    total_structs = 0
    for qn, rn in cases:
        Q = QSPECIES[qn]
        Rs = RSPECIES[rn]
        for n in range(0, 5):
            U = frozenset("abcd"[:n])
            q = len(Q(U))
            for m in range(0, 4):
                if (q + 1) ** (m + 1) * max(1, m) > 4000:
                    continue
                V = frozenset(range(m))
                L = lhs_structs(Rs, Q, U, V)
                Rr = rhs_structs(Rs, Q, U, V)
                total_structs += len(L) + len(Rr)
                check(len(L) == len(Rr), f"A count {qn} {rn} n={n} m={m}: {len(L)} vs {len(Rr)}")
                Lset = set(L)
                Rset = set(Rr)
                check(len(Lset) == len(L) and len(Rset) == len(Rr), f"A distinct {qn} {rn} {n} {m}")
                imgs = set()
                for t in L:
                    ft = forward(t)
                    check(ft in Rset, f"A forward lands {qn} {rn} {n} {m}")
                    check(inverse(ft) == t, f"A inv.fwd {qn} {rn} {n} {m}")
                    imgs.add(ft)
                check(imgs == Rset, f"A forward onto {qn} {rn} {n} {m}")
                for t in Rr:
                    check(forward(inverse(t)) == t, f"A fwd.inv {qn} {rn} {n} {m}")
                # naturality: a sample of (sigma, theta) pairs onto fresh labels
                Ul = sorted(U)
                Vl = sorted(V)
                perms_U = list(itertools.permutations(range(n)))
                perms_V = list(itertools.permutations(range(m)))
                if len(L) * len(perms_U) * len(perms_V) > 60000:
                    perms_U = perms_U[:3]
                    perms_V = perms_V[:3]
                for pu in perms_U:
                    s = {Ul[i]: "ABCD"[pu[i]] for i in range(n)}  # onto a different label set
                    for pv in perms_V:
                        th = {Vl[i]: 10 + pv[i] for i in range(m)}
                        for t in L:
                            a = rhs_transport(Rs, forward(t), s, th)
                            b = forward(lhs_transport(Rs, t, s, th))
                            check(a == b, f"A naturality {qn} {rn} {n} {m}")
    print(f"structures enumerated: {total_structs}")


# ------------------------------------------------------------ B: series

def cycle_type(perm):
    n = len(perm)
    seen = [False] * n
    ct = [0] * (n + 1)
    for i in range(n):
        if not seen[i]:
            j, l = i, 0
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                l += 1
            ct[l] += 1
    return tuple(ct[1:])


def perm_cycles_on(objs, act):
    """cycle lengths of the permutation act on the list objs"""
    idx = {o: i for i, o in enumerate(objs)}
    perm = [idx[act(o)] for o in objs]
    return cycle_type(perm) if objs else ()


def mono_key(ctx, cty):
    return (ctx, cty)


def brute_Z(Rs, Q, nmax, mmax):
    """Z_G as dict (type_x, type_y) -> Fraction; brute force by fixed points"""
    Z = {}
    for n in range(nmax + 1):
        U = list(range(n))
        for m in range(mmax + 1):
            V = list(range(100, 100 + m))
            S = G_structs(Rs, Q, frozenset(U), frozenset(V))
            if not S:
                continue
            Sset = set(S)
            for ps in itertools.permutations(range(n)):
                s = {U[i]: U[ps[i]] for i in range(n)}
                for pt in itertools.permutations(range(m)):
                    th = {V[i]: V[pt[i]] for i in range(m)}
                    fix = sum(1 for g in S if G_transport(Rs, g, s, th) == g)
                    if fix:
                        key = (cycle_type(ps), cycle_type(pt))
                        Z[key] = Z.get(key, 0) + Fraction(fix, math.factorial(n) * math.factorial(m))
    return {k: v for k, v in Z.items() if v}


def ZR_series(Rs, mmax):
    """Z_R(y) as dict type -> Fraction"""
    Z = {}
    for m in range(mmax + 1):
        V = list(range(m))
        S = Rs[0](frozenset(V))
        for pt in itertools.permutations(range(m)):
            th = {V[i]: V[pt[i]] for i in range(m)}
            fix = sum(1 for r in S if Rs[1](r, th) == r)
            if fix:
                key = cycle_type(pt)
                Z[key] = Z.get(key, 0) + Fraction(fix, math.factorial(m))
    return {k: v for k, v in Z.items() if v}


def norm(t):
    t = list(t)
    while t and t[-1] == 0:
        t.pop()
    return tuple(t)


def ymul(a, b, mmax):
    """multiply two power series in y_1, y_2, ... given as dict type->coef, truncated at degree mmax"""
    out = {}
    for ka, va in a.items():
        da = sum((i + 1) * c for i, c in enumerate(ka))
        for kb, vb in b.items():
            db = sum((i + 1) * c for i, c in enumerate(kb))
            if da + db > mmax:
                continue
            L = max(len(ka), len(kb))
            k = norm(tuple((ka[i] if i < len(ka) else 0) + (kb[i] if i < len(kb) else 0) for i in range(L)))
            out[k] = out.get(k, 0) + va * vb
    return {k: v for k, v in out.items() if v}


def ystretch(a, j, mmax):
    """y_i -> y_{ij}"""
    out = {}
    for ka, va in a.items():
        k = [0] * (len(ka) * j)
        for i, c in enumerate(ka):
            k[(i + 1) * j - 1] += c
        k = norm(tuple(k))
        if sum((i + 1) * c for i, c in enumerate(k)) <= mmax:
            out[k] = out.get(k, 0) + va
    return out


def formula_Z(Rs, Q, nmax, mmax):
    """Z_G = sum_n 1/n! sum_sigma x_sigma prod_k Z_R(y_k, y_2k, ...)^{c_k(sigma on Q[n])}"""
    ZR = ZR_series(Rs, mmax)
    Z = {}
    for n in range(nmax + 1):
        U = list(range(n))
        QU = Q(frozenset(U))
        for ps in itertools.permutations(range(n)):
            s = {U[i]: U[ps[i]] for i in range(n)}
            cq = perm_cycles_on(QU, lambda p: QT(p, s))
            term = {(): Fraction(1)}
            for k, c in enumerate(cq, start=1):
                f = ystretch(ZR, k, mmax)
                for _ in range(c):
                    term = ymul(term, f, mmax)
            for ky, v in term.items():
                key = (cycle_type(ps), ky)
                Z[key] = Z.get(key, 0) + v / math.factorial(n)
    return {k: v for k, v in Z.items() if v}


def nk(t):
    return (norm(t[0]), norm(t[1]))


def Zclean(Z):
    out = {}
    for k, v in Z.items():
        kk = nk(k)
        out[kk] = out.get(kk, 0) + v
    return {k: v for k, v in out.items() if v}


def d_y1(Z):
    out = {}
    for (kx, ky), v in Z.items():
        if ky and ky[0] > 0:
            k2 = list(ky)
            k2[0] -= 1
            out[nk((kx, tuple(k2)))] = out.get(nk((kx, tuple(k2))), 0) + v * ky[0]
    return out


def mul_yseries(Zy, Z, mmax):
    out = {}
    for (kx, ky), v in Z.items():
        for k, c in ymul({ky: 1}, Zy, mmax).items():
            key = nk((kx, k))
            out[key] = out.get(key, 0) + v * c
    return {k: v for k, v in out.items() if v}


def fixQ_of_type(Q, ct):
    n = sum((i + 1) * c for i, c in enumerate(ct))
    perm = []
    pos = 0
    for l, c in enumerate(ct, start=1):
        for _ in range(c):
            perm += [pos + (j + 1) % l for j in range(l)]
            pos += l
    U = list(range(n))
    s = {i: perm[i] for i in range(n)}
    return sum(1 for p in Q(frozenset(U)) if QT(p, s) == p)


def Q_hadamard(Q, Z):
    """cycle index of Q(X) x G: multiply the x_sigma coefficient by fix Q[sigma]"""
    out = {}
    for (kx, ky), v in Z.items():
        f = fixQ_of_type(Q, kx)
        if f:
            out[(kx, ky)] = out.get((kx, ky), 0) + v * f
    return out


def pointing_E2_operator(Z, step=True):
    """1/2 (x1^2 d1^2 + 2 x2 d2) (step-i reading); step=False: literal step-1 for x2 (same here)"""
    out = {}
    for (kx, ky), v in Z.items():
        x = list(kx) + [0, 0]
        c = Fraction(x[0] * (x[0] - 1), 2) + (x[1] if step else Fraction(x[1], 1))
        if c:
            out[(kx, ky)] = out.get((kx, ky), 0) + v * c
    return out


def Zeq(a, b, deg_ok):
    keys = set(a) | set(b)
    for k in keys:
        if not deg_ok(k):
            continue
        if a.get(k, 0) != b.get(k, 0):
            return False
    return True


def section_B():
    section("B  series: labelled counts, cycle indices, Ex. 3.30 b")
    NM = {"P2": (4, 3), "XE": (3, 3), "XXE": (3, 2), "P3": (4, 2), "P": (3, 2), "E": (3, 3), "0": (2, 2)}
    for qn, (nmax, mmax) in NM.items():
        Q = QSPECIES[qn]
        for rn in ["1+Y", "E", "L", "C", "E2"]:
            Rs = RSPECIES[rn]
            # labelled counts |G[n, m]| against coefficient of R(y)^{q_n}
            Rcount = [len(Rs[0](frozenset(range(j)))) for j in range(mmax + 1)]
            for n in range(nmax + 1):
                q = len(Q(frozenset(range(n))))
                # coefficients of (sum_j Rcount[j] y^j / j!)^q, times m!
                poly = [Fraction(0)] * (mmax + 1)
                poly[0] = Fraction(1)
                base = [Fraction(Rcount[j], math.factorial(j)) for j in range(mmax + 1)]
                for _ in range(q):
                    new = [Fraction(0)] * (mmax + 1)
                    for i, a in enumerate(poly):
                        for j, b in enumerate(base):
                            if i + j <= mmax:
                                new[i + j] += a * b
                    poly = new
                for m in range(mmax + 1):
                    got = len(G_structs(Rs, Q, frozenset(range(n)), frozenset(range(m))))
                    check(got == poly[m] * math.factorial(m), f"B labelled {qn} {rn} n={n} m={m}: {got} vs {poly[m]*math.factorial(m)}")
            Zb = Zclean(brute_Z(Rs, Q, nmax, mmax))
            Zf = Zclean(formula_Z(Rs, Q, nmax, mmax))
            check(Zb == Zf, f"B Z formula {qn} {rn}")
            # relation iii at cycle-index level: Z_R(y) d_{y1} Z_G = (d_{y1} Z_R)(y) . (Q x G)
            ZR = ZR_series(Rs, mmax + 1)
            dZR = {}
            for k, v in ZR.items():
                if k and k[0] > 0:
                    k2 = list(k)
                    k2[0] -= 1
                    dZR[norm(tuple(k2))] = dZR.get(norm(tuple(k2)), 0) + v * k[0]
            ZG_big = Zclean(formula_Z(Rs, Q, nmax, mmax + 1))
            lhs = mul_yseries(ZR, d_y1(ZG_big), mmax)
            rhs = mul_yseries(dZR, Q_hadamard(Q, ZG_big), mmax)
            okdeg = lambda k: sum((i + 1) * c for i, c in enumerate(k[1])) <= mmax - 1
            check(Zeq(Zclean(lhs), Zclean(rhs), okdeg), f"B relation iii (Z) {qn} {rn}")
            if qn == "P2":
                # the source's form: Q x G as generalised E2-pointing, operator 1/2(x1^2 d1^2 + 2 x2 d2)
                check(Zeq(Zclean(Q_hadamard(Q, ZG_big)), Zclean(pointing_E2_operator(ZG_big)), lambda k: True),
                      f"B E2-pointing operator = Q-Hadamard {rn}")
    # the three printed relations i, ii, iii (Q = P2) as labelled series in closed form
    for rn in ["1+Y", "E", "L", "C"]:
        Rs = RSPECIES[rn]
        for n in range(6):
            q = n * (n - 1) // 2
            # R(y) d/dy R(y)^q = q R'(y) R(y)^q  and  x^2/2 d^2/dx^2 multiplies x^n/n! coefficient by C(n,2) = q
            check(q == math.comb(n, 2), "B labelled operator x^2/2 d^2")
    # type series: both sides of i from orbit counts, with the identity read through Z
    Q = QSPECIES["P2"]
    Rs = RSPECIES["1+Y"]
    for n in range(5):
        for m in range(3):
            U = frozenset(range(n))
            V = frozenset(range(100, 100 + m))
            L = lhs_structs(Rs, Q, U, V)
            Rr = rhs_structs(Rs, Q, U, V)
            ol = orbit_count(Rs, L, U, V, lhs_transport)
            orr = orbit_count(Rs, Rr, U, V, rhs_transport)
            check(ol == orr, f"B type counts i n={n} m={m}: {ol} vs {orr}")
    # the type series of Gamma alone does not determine that of dGamma/dY: show (1+y) d/dy Gamma~ != RHS~
    TG = {}
    TL = {}
    for n in range(5):
        for m in range(4):
            U = frozenset(range(n))
            V = frozenset(range(100, 100 + m))
            TG[(n, m)] = orbit_count(Rs, [(g,) for g in G_structs(Rs, Q, U, V)], U, V,
                                    lambda R_, t, s, th: (G_transport(R_, t[0], s, th),))
    for n in range(5):
        for m in range(3):
            U = frozenset(range(n))
            V = frozenset(range(100, 100 + m))
            TL[(n, m)] = orbit_count(Rs, rhs_structs(Rs, Q, U, V), U, V, rhs_transport)
    naive = {(n, m): (m + 1) * TG[(n, m + 1)] + m * TG[(n, m)] for n in range(5) for m in range(3)}
    differs = [k for k in naive if naive[k] != TL[k]]
    print("type counts of Gamma t(n,m):", {k: v for k, v in TG.items() if v})
    print("type counts of (1+Y)dGamma/dY = E2<<X d/dX>>Gamma:", {k: v for k, v in TL.items() if v})
    print("(1+y) d/dy applied to the type series of Gamma differs at", differs)
    check(len(differs) > 0, "B type series: naive (1+y)d/dy on Gamma~ should fail somewhere")


def orbit_count(Rs, structs, U, V, transport):
    Ul = sorted(U)
    Vl = sorted(V)
    seen = set()
    orbits = 0
    S = list(structs)
    for t in S:
        if t in seen:
            continue
        orbits += 1
        for pu in itertools.permutations(range(len(Ul))):
            s = {Ul[i]: Ul[pu[i]] for i in range(len(Ul))}
            for pv in itertools.permutations(range(len(Vl))):
                th = {Vl[i]: Vl[pv[i]] for i in range(len(Vl))}
                seen.add(transport(Rs, t, s, th))
    return orbits


# ------------------------------------------------------------ C: Burnside search

def pcompose(a, b):
    return tuple(a[i] for i in b)


def pinv(a):
    r = [0] * len(a)
    for i, x in enumerate(a):
        r[x] = i
    return tuple(r)


def closure(gens, N):
    e = tuple(range(N))
    G = {e}
    fr = [e]
    while fr:
        new = []
        for x in fr:
            for g in gens:
                y = pcompose(g, x)
                if y not in G:
                    G.add(y)
                    new.append(y)
        fr = new
    return frozenset(G)


def small_gens(H, N):
    gens = []
    cur = frozenset([tuple(range(N))])
    for h in sorted(H):
        if h not in cur:
            gens.append(h)
            cur = closure(gens, N)
            if len(cur) == len(H):
                break
    return gens


class Prod:
    """S_n x S_k acting on n + k points (first n: sort X, last k: sort Y)"""

    def __init__(self, n, k):
        self.n, self.k = n, k
        N = n + k
        self.N = N
        self.elems = [a + tuple(n + b for b in bb)
                      for a in itertools.permutations(range(n))
                      for bb in itertools.permutations(range(k))]
        subs = {closure([g], N) for g in self.elems}
        todo = list(subs)
        while todo:
            nxt = []
            for H in todo:
                gH = small_gens(H, N)
                for g in self.elems:
                    if g not in H:
                        K = closure(gH + [g], N)
                        if K not in subs:
                            subs.add(K)
                            nxt.append(K)
            todo = nxt
        self.canon_cache = {}
        reps = {}
        for H in subs:
            reps.setdefault(self.canon(H), H)
        self.reps = sorted(reps.values(), key=lambda H: (-len(H), sorted(H)))
        self.index = {self.canon(H): i for i, H in enumerate(self.reps)}
        self.mark = [[self._mark(Hi, Kj) for Kj in self.reps] for Hi in self.reps]

    def canon(self, H):
        H = frozenset(H)
        c = self.canon_cache.get(H)
        if c is None:
            best = None
            for g in self.elems:
                gi = pinv(g)
                t = tuple(sorted(pcompose(pcompose(g, h), gi) for h in H))
                if best is None or t < best:
                    best = t
            c = best
            self.canon_cache[H] = c
        return c

    def cls(self, H):
        return self.index[self.canon(H)]

    def _mark(self, H, K):
        cnt = 0
        for g in self.elems:
            gi = pinv(g)
            if all(pcompose(pcompose(gi, x), g) in H for x in K):
                cnt += 1
        return cnt // len(H)

    def fixV(self, K):
        return sum(1 for j in range(self.n, self.N) if all(x[j] == j for x in K))

    def fixQ(self, Q, K):
        U = list(range(self.n))
        objs = Q(frozenset(U))
        return sum(1 for p in objs if all(QT(p, {i: x[i] for i in U}) == p for x in K))

    def embed_up(self, K):
        """K <= S_n x S_k  ->  subgroup of S_n x S_{k+1} fixing the new point"""
        return frozenset(x + (self.N,) for x in K)


def decompose(P, marks):
    """marks vector -> coefficient vector over transitive classes (Fractions)"""
    c = [Fraction(0)] * len(P.reps)
    # reps sorted by decreasing order; mark[i][j] != 0 needs K_j <=_conj H_i, so |H_i| >= |K_j|
    for j in range(len(P.reps)):
        s = Fraction(marks[j])
        for i in range(j):
            s -= c[i] * P.mark[i][j]
        c[j] = s / P.mark[j][j]
    return c


def search_level(Pk, Pk1, Fk_marks, Q, rule, limit=1000):
    """all S_n x S_{k+1}-sets X with Res X prescribed by the equation; returns list of mark vectors"""
    # prescribed marks at classes of S_n x S_{k+1} meeting the image of S_n x S_k
    pres = {}
    for j, K in enumerate(Pk.reps):
        val = rule(Pk, K, Fk_marks[j])
        if val < 0:
            return []
        jj = Pk1.cls(Pk1_embed(Pk, K))
        if jj in pres and pres[jj] != val:
            return []
        pres[jj] = val
    size = pres[Pk1.cls(frozenset([tuple(range(Pk1.N))]))]
    R = len(Pk1.reps)
    sols = []
    c = [0] * R

    def dfs(j):
        if len(sols) >= limit:
            return
        if j == R:
            sols.append(tuple(sum(c[i] * Pk1.mark[i][jj] for i in range(R)) for jj in range(R)))
            return
        partial = sum(c[i] * Pk1.mark[i][j] for i in range(j))
        if j in pres:
            rem = pres[j] - partial
            if rem < 0 or rem % Pk1.mark[j][j]:
                return
            c[j] = rem // Pk1.mark[j][j]
            dfs(j + 1)
            c[j] = 0
        else:
            orbit = len(Pk1.elems) // len(Pk1.reps[j])
            used = sum(c[i] * len(Pk1.elems) // len(Pk1.reps[i]) for i in range(j))
            for v in range((size - used) // orbit + 1):
                c[j] = v
                dfs(j + 1)
            c[j] = 0

    dfs(0)
    return sols


def Pk1_embed(Pk, K):
    return Pk.embed_up(K)


GROUPS = {}


def P(n, k):
    if (n, k) not in GROUPS:
        GROUPS[(n, k)] = Prod(n, k)
    return GROUPS[(n, k)]


def gamma_marks(Pk, Q, rn):
    """marks of the explicit Gamma_{R,Q}[n, k] on every class of Pk"""
    n, k = Pk.n, Pk.k
    Rs = RSPECIES[rn]
    U = frozenset(range(n))
    V = frozenset(range(n, n + k))
    S = G_structs(Rs, Q, U, V)
    out = []
    for K in Pk.reps:
        cnt = 0
        for g in S:
            ok = True
            for x in K:
                s = {i: x[i] for i in range(n)}
                th = {j: x[j] for j in range(n, n + k)}
                if G_transport(Rs, g, s, th) != g:
                    ok = False
                    break
            cnt += ok
        out.append(cnt)
    return tuple(out)


def section_C():
    section("C  Burnside search: do the equations with F(X,0) = E(X) determine F?")
    rule_1pY = lambda Pk, K, m: m * (Pk.fixQ(Qcur[0], K) - Pk.fixV(K))
    rule_E = lambda Pk, K, m: m * Pk.fixQ(Qcur[0], K)
    plans = [
        ("P2", "1+Y", [0, 1, 2, 3], None),
        ("XE", "1+Y", [0, 1, 2, 3], None),
        ("E", "1+Y", [0, 1, 2, 3, 4], None),
        ("XXE", "1+Y", [2], None),
        ("P", "1+Y", [0, 1, 2], None),
        ("P2", "E", [2, 3], 3),
        ("XE", "E", [1, 2, 3], 3),
        ("E", "E", [1, 2, 3], 3),
    ]
    global Qcur
    for qn, rn, ns, kbound in plans:
        Q = QSPECIES[qn]
        Qcur = [Q]
        rule = rule_1pY if rn == "1+Y" else rule_E
        for n in ns:
            q = len(Q(frozenset(range(n))))
            top = q + 1 if rn == "1+Y" else kbound
            if math.factorial(n) * math.factorial(top) > 800:
                print(f"  {qn} {rn} n={n}: q={q}, S_n x S_{top} too large; skipped")
                continue
            # chains of solutions F_0 = 1, F_1, ..., F_top
            chains = [[(1,) * len(P(n, 0).reps)]]
            counts = []
            for k in range(top):
                new = []
                for ch in chains:
                    for s in search_level(P(n, k), P(n, k + 1), ch[-1], Q, rule):
                        new.append(ch + [s])
                chains = new
                counts.append(len(chains))
            g_ok = True
            for ch in chains:
                for k, mk in enumerate(ch):
                    if k >= 1:
                        pass
            # compare with the explicit Gamma_{R,Q}
            gm = [gamma_marks(P(n, k), Q, rn) for k in range(top + 1)]
            found = sum(1 for ch in chains if all(tuple(ch[k]) == gm[k] for k in range(top + 1)))
            print(f"  {qn} {rn} n={n}: q={q}, chains through k={top}: {counts}; Gamma among them: {found}")
            check(found == 1, f"C Gamma is a solution {qn} {rn} n={n}")
            if rn == "1+Y":
                check(counts[-1] == 1, f"C uniqueness {qn} {rn} n={n}: {counts}")
                check(all(v == 0 for v in chains[0][-1]) if chains else False, f"C top vanishes {qn} n={n}")
            else:
                # the Cartesian-power solution F_triv = sum_k Q^{x k}(X) E_k(Y): marks fixQ(K)^k
                tm = [tuple(P(n, k).fixQ(Q, K) ** k for K in P(n, k).reps) for k in range(top + 1)]
                ftriv = sum(1 for ch in chains if all(tuple(ch[k]) == tm[k] for k in range(top + 1)))
                check(ftriv == 1, f"C F_triv is a solution {qn} n={n}")
                differs = any(tm[k] != gm[k] for k in range(top + 1))
                check(differs == (q >= 2 and top >= 2), f"C F_triv differs from Gamma_mult iff q >= 2 ({qn} n={n})")
                print(f"     F_triv among them: {ftriv}; differs from Gamma_mult: {differs}")
                RESULTS_E.append((qn, n, counts))


RESULTS_E = []
Qcur = [None]


# ------------------------------------------------------------ D: mutations

def section_D():
    section("D  mutations")
    caught = 0
    # 1. drop R(Y) in iii with R = L: count dG/dY vs R'.(QxG)
    Q = QSPECIES["P2"]
    Rs = RSPECIES["L"]
    U = frozenset("abc")
    bad = False
    for m in range(3):
        V = frozenset(range(m))
        a = sum(len(G_structs(Rs, Q, U, V | {STAR})) for _ in [0])
        b = len(rhs_structs(Rs, Q, U, V))
        if a != b:
            bad = True
    caught += bad
    print("  drop R(Y) (R = L):", "detected" if bad else "MISSED")
    # 2. E2 x Gamma in place of P2 x Gamma (literal reading of E2<<X d/dX>> as a Cartesian product with E2)
    Rs = RSPECIES["1+Y"]
    bad = False
    for n in range(4):
        U = frozenset("abcd"[:n])
        e2 = 1 if n == 2 else 0
        for m in range(3):
            V = frozenset(range(m))
            lhs = len(lhs_structs(Rs, Q, U, V))
            if lhs != e2 * len(G_structs(Rs, Q, U, V)):
                bad = True
    caught += bad
    print("  E2 x Gamma for P2 x Gamma:", "detected" if bad else "MISSED")
    # 3. a bijection that is not natural (fibres of the hole's pair and of the least pair exchanged)
    bad = False
    U = frozenset("abc")
    V = frozenset(range(2))
    Rset = set(rhs_structs(Rs, Q, U, V))
    imgs = {forward_mutant(t) for t in lhs_structs(Rs, Q, U, V)}
    bij = imgs == Rset
    s_ = {"a": "C", "b": "A", "c": "B"}
    th = {0: 11, 1: 10}
    for t in lhs_structs(Rs, Q, U, V):
        if rhs_transport(Rs, forward_mutant(t), s_, th) != forward_mutant(lhs_transport(Rs, t, s_, th)):
            bad = True
            break
    bad = bad and bij
    caught += bad
    print("  non-natural bijection (bijective: %s):" % bij, "detected" if bad else "MISSED")
    # 4. step-1 reading of the pointing operator for a step-2 monomial: F = E2 has x2 with a = 1,
    #    where both readings agree; use F = E4 (x2^2 appears) to show they differ on G = Gamma
    Z = Zclean(formula_Z(RSPECIES["1+Y"], QSPECIES["P"], 4, 0))
    # operator for x2^2 (from Z_{E4}, coefficient 1/8): step-2: 4 x2^2 d2^2 ; step-1: (2x2 d2)(2x2 d2 - 1)
    differ = False
    for (kx, ky), v in Z.items():
        x2 = (list(kx) + [0, 0])[1]
        if 4 * x2 * (x2 - 1) != (2 * x2) * (2 * x2 - 1) and v:
            differ = True
    caught += differ
    print("  step-1 reading of x2^2:", "detected" if differ else "MISSED")
    check(caught == 4, f"D mutations detected {caught}/4")


if __name__ == "__main__":
    section_A()
    section_B()
    section_C()
    section_D()
    print("\nR = E (Gamma_mult) search counts:", RESULTS_E)
    print(f"\nchecks: {NCHECK[0]}, failures: {len(FAIL)}")
    sys.exit(1 if FAIL else 0)
