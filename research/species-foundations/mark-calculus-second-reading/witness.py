"""Second reader's witness for library/laws/mark-calculus.md.

Run: python3 -I witness.py   (from any directory; imports its siblings by path)
Written without reading research/species-foundations/mark-calculus/witness.py.
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from groups import Sym, rank  # noqa: E402
from species import (X, E, Ek, Eplus, L, Lplus, C, Pset, Graphs, Par, Perm, Zero,  # noqa: E402
                     Sum, Times, Prod, Deriv, Point, Subst, Func, coset_species,
                     restrict_degrees, mark, wmark, Species, img, ppow, psi)
from formulas import (rhs_sum, rhs_times, rhs_product, rhs_deriv, rhs_point,  # noqa: E402
                      rhs_subst, rhs_func, restrict)

CHECKS = [0]
FAIL = []
T0 = time.time()


def check(cond, what):
    CHECKS[0] += 1
    if not cond:
        FAIL.append(what)
        print('FAIL', what)


SYM = {n: Sym(n) for n in range(0, 7)}
REPS = {n: SYM[n].subgroup_classes() for n in range(0, 7)}


def as_dicts(n, H, V=None):
    V = tuple(range(n)) if V is None else V
    S = SYM[n]
    return [{V[i]: V[S.elts[h][i]] for i in range(n)} for h in H]


def classes(n):
    return [as_dicts(n, H) for H in REPS[n]]


def props(n, H):
    S = SYM[n]
    return {'cyclic': S.is_cyclic(H), 'abelian': S.is_abelian(H), 'nilpotent': S.is_nilpotent(H),
            'solvable': S.is_solvable(H), 'all': True}


def section(title):
    print('\n## %s  (checks so far %d, %.0f s)' % (title, CHECKS[0], time.time() - T0))


# ---------------------------------------------------------------------------
section('A. Subgroup classes and kernel dimensions (record §3, Prop. 3.1)')
LEVELS = ['cyclic', 'abelian', 'nilpotent', 'solvable', 'all']
claimed_c = {1: 1, 2: 2, 3: 4, 4: 11, 5: 19}
claimed_k = {3: (1, 1, 1, 0, 0), 4: (6, 4, 3, 0, 0), 5: (12, 10, 9, 2, 0)}
KER = {}
for n in range(1, 7):
    S = SYM[n]
    R = REPS[n]
    M = S.mark_table(R)
    # diagonal nonzero and triangular after sorting by order (Burnside)
    check(all(M[i][i] > 0 for i in range(len(R))), 'diag n=%d' % n)
    check(rank(M) == len(R), 'full rank n=%d' % n)
    P = [props(n, H) for H in R]
    dims = []
    for lev in LEVELS:
        cols = [j for j in range(len(R)) if P[j][lev]]
        sub = [[M[i][j] for j in cols] for i in range(len(R))]
        r = rank(sub)
        check(r == len(cols), 'full column rank %s n=%d' % (lev, n))
        dims.append(len(R) - r)
    KER[n] = tuple(dims)
    print('n=%d c(n)=%d kernel dims %s' % (n, len(R), KER[n]))
    if n in claimed_c:
        check(len(R) == claimed_c[n], 'c(%d)' % n)
    if n in claimed_k:
        check(KER[n] == claimed_k[n], 'kernel dims n=%d' % n)
# nilpotence decided a second way: upper central series reaches the group
def nilpotent_ucs(S, H):
    Z = frozenset([S.e])
    while True:
        # Z_{i+1} = {h : [h, x] in Z_i for all x in H}
        Zn = frozenset(h for h in H if all(S.mul[S.mul[h][x]][S.mul[S.inv[h]][S.inv[x]]] in Z for x in H))
        if Zn == Z:
            return len(Z) == len(H)
        Z = Zn


for n in range(1, 7):
    S = SYM[n]
    for H in REPS[n]:
        check(nilpotent_ucs(S, H) == S.is_nilpotent(H), 'nilpotence two ways n=%d' % n)
# section-closure consistency of the computed predicates: sanity, each level
# contains the previous one
for n in range(1, 7):
    for H in REPS[n]:
        p = props(n, H)
        check(all(p[LEVELS[i]] <= p[LEVELS[i + 1]] for i in range(4)), 'level chain')

# ---------------------------------------------------------------------------
section('B. The seven formulas (record §1), brute force against derived groups, n <= 4')
inner = [X, Eplus, Ek(2), C, Lplus, restrict_degrees(Par, {1, 2, 3, 4}), Sum(X, Ek(2))]
basic = [Zero, X, E, Ek(2), Eplus, L, C, Pset, Par, Perm, Graphs]
small = [X, E, Ek(2), L, C, Pset, Par, Perm, Prod(X, Ek(2)), Sum(C, E)]
counts = {}


def bump(k):
    counts[k] = counts.get(k, 0) + 1


for n in range(0, 5):
    V = tuple(range(n))
    for K in classes(n):
        for F in small:
            for G in small:
                check(mark(Sum(F, G), V, K) == rhs_sum(F, G, V, K), 'sum %s %s n=%d' % (F, G, n)); bump('+')
                check(mark(Times(F, G), V, K) == rhs_times(F, G, V, K), 'times %s %s' % (F, G)); bump('x')
                check(mark(Prod(F, G), V, K) == rhs_product(F, G, V, K), 'prod %s %s n=%d' % (F, G, n)); bump('.')
        for F in basic + [Prod(X, Ek(2)), Subst(E, C)]:
            check(mark(Deriv(F), V, K) == rhs_deriv(F, V, K), "deriv %s n=%d" % (F, n)); bump("'")
            check(mark(Point(F), V, K) == rhs_point(F, V, K), 'point %s n=%d' % (F, n)); bump('*')
        for F in [Zero, X, E, Ek(2), L, C, Pset, Par, Perm]:
            for G in inner:
                check(mark(Subst(F, G), V, K) == rhs_subst(F, G, V, K), 'subst %s(%s) n=%d' % (F, G, n)); bump('o')
for n in range(0, 4):
    V = tuple(range(n))
    for K in classes(n):
        for F in [E, Ek(2), Pset, C, Par, X, Sum(E, Ek(2))]:
            for G in [X, E, Ek(2), L, C, Pset, Perm, Point(E), Times(Point(E), Point(E)), Sum(X, Ek(2))]:
                if len(G.structs(V)) > 9:
                    continue
                check(mark(Func(F, G), V, K) == rhs_func(F, G, V, K), 'func %s[]%s n=%d' % (F, G, n)); bump('[]')
print('per operation:', counts)

# derived groups are sections, so inherit each level (Theorem 2.1's group step)
section('C. Derived groups inherit every level (n <= 4)')


def level_of_dicts(K, labels):
    labels = list(labels)
    m = len(labels)
    S = SYM[m]
    idx = {x: i for i, x in enumerate(labels)}
    H = frozenset(S.idx[tuple(idx[k[x]] for x in labels)] for k in K)
    return props(m, H)


for n in range(1, 5):
    V = tuple(range(n))
    for Hraw, K in zip(REPS[n], classes(n)):
        pK = props(n, Hraw)
        derived = []
        from species import subsets, set_partitions
        for U in subsets(V):
            if all(img(k, frozenset(U)) == frozenset(U) for k in K) and U:
                derived.append((restrict(K, U), U))
        for q in set_partitions(V):
            blocks = [frozenset(b) for b in q]
            bs = set(blocks)
            if not all(img(k, B) in bs for k in K for B in blocks):
                continue
            kb = {}
            for k in K:
                bp = {B: img(k, B) for B in blocks}
                kb[tuple(sorted((tuple(sorted(B)), tuple(sorted(bp[B]))) for B in blocks))] = bp
            derived.append((list(kb.values()), blocks))
            for B in blocks:
                KB = [k for k in K if img(k, B) == B]
                derived.append((restrict(KB, tuple(B)), tuple(B)))
        for G in [Pset, C, L, Graphs]:
            labels = G.structs(V)
            if len(labels) > 6:
                continue
            rho = {}
            for k in K:
                q = {g: G.act(g, k) for g in labels}
                rho[tuple(labels.index(q[g]) for g in labels)] = q
            derived.append((list(rho.values()), labels))
        for D, lab in derived:
            pD = level_of_dicts(D, lab)
            check(all(pD[l] or not pK[l] for l in LEVELS), 'section inherits level n=%d' % n)

# ---------------------------------------------------------------------------
section('D. Separating pairs (record §3) from explicit structures')


def H_of(n, gens_one_based):
    S = SYM[n]
    gs = []
    for cyc_list in gens_one_based:
        p = list(range(n))
        for cyc in cyc_list:
            for i in range(len(cyc)):
                p[cyc[i] - 1] = cyc[(i + 1) % len(cyc)] - 1
        gs.append(S.idx[tuple(p)])
    return S.closure(gs)


def cos(n, gens, name):
    H = [SYM[n].elts[h] for h in H_of(n, gens)]
    return coset_species(n, H, name)


def SumL(*Fs):
    out = Fs[0]
    for F in Fs[1:]:
        out = Sum(out, F)
    return out


def marks_vec(F, n):
    V = tuple(range(n))
    return [mark(F, V, K) for K in classes(n)]


def compare(P, Q, n, eq_level, name, diff_expect=None):
    mp, mq = marks_vec(P, n), marks_vec(Q, n)
    pr = [props(n, H) for H in REPS[n]]
    eq = all(a == b for a, b, p in zip(mp, mq, pr) if p[eq_level])
    nxt = LEVELS[LEVELS.index(eq_level) + 1]
    differ = [(len(H), a, b) for a, b, p, H in zip(mp, mq, pr, REPS[n]) if a != b]
    check(eq, '%s equal at %s' % (name, eq_level))
    check(any(a != b for a, b, p in zip(mp, mq, pr) if p[nxt]), '%s differ at %s' % (name, nxt))
    print('%s: |P|=%d |Q|=%d equal at all %s classes; differ at (|K|, P, Q) %s'
          % (name, mp[0], mq[0], eq_level, differ))
    if diff_expect is not None:
        check(sorted(differ) == sorted(diff_expect), '%s difference pattern' % name)
    return mp, mq


E2, E3, E4, E5 = Ek(2), Ek(3), Ek(4), Ek(5)
# identifications used by the record, checked structurally (equal marks at every class
# is isomorphism by Burnside)
check(marks_vec(Prod(E2, E2), 4) == marks_vec(cos(4, [[(1, 2)], [(3, 4)]], 'X4/<12,34>'), 4), 'E2.E2 = X4/<(12),(34)>')
check(marks_vec(Subst(E2, E2), 4) == marks_vec(cos(4, [[(1, 2, 3, 4)], [(1, 3)]], 'X4/D4'), 4), 'E2(E2) = X4/D4')
check(marks_vec(Prod(X, E3), 4) == marks_vec(cos(4, [[(1, 2)], [(1, 2, 3)]], 'X4/S3'), 4), 'X.E3 = X4/S3')
check(marks_vec(C, 4) == marks_vec(cos(4, [[(1, 2, 3, 4)]], 'X4/C4'), 4), 'C4 = X4/C4')
A4 = cos(4, [[(1, 2, 3)], [(2, 3, 4)]], 'X4/A4')
check(len(A4.structs((0, 1, 2, 3))) == 2, 'X4/A4 has two structures')
V4n = cos(4, [[(1, 2), (3, 4)], [(1, 3), (2, 4)]], 'X4/V4')
dbl = cos(4, [[(1, 2), (3, 4)]], 'X4/<(12)(34)>')
F20 = cos(5, [[(1, 2, 3, 4, 5)], [(2, 3, 5, 4)]], 'X5/F20')
check(len(F20.structs(tuple(range(5)))) == 6, 'X5/F20 has 6 structures')
C4only = restrict_degrees(C, {4})

compare(SumL(Prod(E2, E2), E4), SumL(Prod(X, E3), Subst(E2, E2)), 4, 'cyclic', 'Z-pair (deg 4)',
        diff_expect=None)
P_an, Q_an = SumL(dbl, E4, E4), SumL(Prod(E2, E2), C4only, A4)
compare(P_an, Q_an, 4, 'abelian', 'abelian/nilpotent pair (deg 4)')
mp, mq = marks_vec(P_an, 4), marks_vec(Q_an, 4)
D4i = [i for i, H in enumerate(REPS[4]) if len(H) == 8][0]
check((mp[D4i], mq[D4i]) == (2, 0), 'abelian/nilpotent pair: 2 vs 0 at D4')
check(mp[0] == mq[0] == 14, 'abelian/nilpotent pair: 14 structures each')
P3 = SumL(Prod(X, E2), Prod(X, E2), restrict_degrees(C, {3}))
Q3 = SumL(restrict_degrees(L, {3}), E3, E3)
compare(P3, Q3, 3, 'nilpotent', 'nilpotent/solvable pair (deg 3)', diff_expect=[(6, 0, 2)])
compare(SumL(V4n, E4, E4), SumL(Subst(E2, E2), Subst(E2, E2), A4), 4, 'nilpotent', 'nilpotent/solvable pair (deg 4)')
P5 = SumL(Prod(restrict_degrees(L, {3}), E2), Prod(E2, E3), F20, Prod(X, E4))
Q5 = SumL(Prod(X, Prod(E2, E2)), Prod(X, C4only), Prod(restrict_degrees(L, {2}), E3), E5)
mp5, mq5 = compare(P5, Q5, 5, 'solvable', 'solvable/all pair (deg 5)', diff_expect=[(60, 0, 1), (120, 0, 1)])
check(mp5[0] == mq5[0] == 81, 'solvable pair: 81 structures each')

# ---------------------------------------------------------------------------
section('E. Corroboration of Theorem 2.1 on the pairs (operations applied, degree <= 5)')
pairs = [('Z', SumL(Prod(E2, E2), E4), SumL(Prod(X, E3), Subst(E2, E2)), 'cyclic'),
         ('ab', P_an, Q_an, 'abelian'),
         ('nil3', P3, Q3, 'nilpotent'),
         ('nil4', SumL(V4n, E4, E4), SumL(Subst(E2, E2), Subst(E2, E2), A4), 'nilpotent')]
for tag, P, Q, lev in pairs:
    ops = [("'", Deriv), ('*', Point), ('xC', lambda F: Times(F, C)), ('.X', lambda F: Prod(F, X)),
           ('[]E*', lambda F: Func(F, Point(E)))]
    for oname, op in ops:
        for n in range(0, 6):
            if oname == '.X' and n > 5:
                continue
            if oname in ("'",) and n > 4:
                continue
            V = tuple(range(n))
            OP, OQ = op(P), op(Q)
            for H, K in zip(REPS[n], classes(n)):
                if props(n, H)[lev]:
                    check(mark(OP, V, K) == mark(OQ, V, K), 'compat %s %s n=%d' % (tag, oname, n))
# the record's example: P.X and Q.X for the abelian pair differ at three non-abelian classes of S5
d = [i for i, (H, K) in enumerate(zip(REPS[5], classes(5)))
     if mark(Prod(P_an, X), tuple(range(5)), K) != mark(Prod(Q_an, X), tuple(range(5)), K)]
print('abelian pair . X differs at %d classes of S5 (orders %s), abelian among them: %d'
      % (len(d), [len(REPS[5][i]) for i in d], sum(props(5, REPS[5][i])['abelian'] for i in d)))
check(len(d) == 3 and not any(props(5, REPS[5][i])['abelian'] for i in d), 'P.X vs Q.X: three non-abelian classes')

# ---------------------------------------------------------------------------
section('F. The two controls (record §2)')
XE2 = Prod(X, E2)
for n in range(0, 6):
    V = tuple(range(n))
    Sn = as_dicts(n, SYM[n].closure(range(SYM[n].N)))
    check(mark(XE2, V, Sn) == 0, 'X.E2 has no S_n-fixed structure n=%d' % n)
d2 = (mark(Deriv(XE2), (0, 1), as_dicts(2, SYM[2].closure(range(2)))), 0)
check(d2 == (1, 0), "(X.E2)' has 1 S2-fixed structure, 0' none")
young = [[(1,)], [(1, 2)], [(1, 2), (3, 4)], [(1, 2, 3), (1, 2)], [(1, 2, 3, 4), (1, 2)]]
Y = []
for gens in [[], [[(1, 2)]], [[(1, 2)], [(3, 4)]], [[(1, 2, 3)], [(1, 2)]], [[(1, 2, 3, 4)], [(1, 2)]]]:
    Y.append(as_dicts(4, H_of(4, gens)))
for K in Y:
    check(mark(C4only, (0, 1, 2, 3), K) == mark(V4n, (0, 1, 2, 3), K), 'C4 and X4/V4 equal at Young subgroup')
EE = Times(Point(E), Point(E))
S2 = as_dicts(2, SYM[2].closure(range(2)))
a, b = mark(Func(C4only, EE), (0, 1), S2), mark(Func(V4n, EE), (0, 1), S2)
print('C4 [] (E*xE*) vs X4/V4 [] (E*xE*) at S2: %d vs %d' % (a, b))
check((a, b) == (2, 6), 'Young control: 2 vs 6 at S2')
# the record also says they stay equal at Young subgroups after ', *, x C and . X
for name, op in [("'", Deriv), ('*', Point), ('xC', lambda F: Times(F, C)), ('.X', lambda F: Prod(F, X))]:
    for n in range(0, 6):
        V = tuple(range(n))
        # Young subgroups of S_n: products of symmetric groups on consecutive blocks
        from species import set_partitions as _sp
        lams = set()

        def parts(m, mx=None):
            if m == 0:
                yield ()
                return
            for k in range(min(m, mx or m), 0, -1):
                for r in parts(m - k, k):
                    yield (k,) + r
        for lam in parts(n):
            gens, s = [], 1
            for k in lam:
                if k >= 2:
                    gens.append([tuple(range(s, s + k))])
                    gens.append([(s, s + 1)])
                s += k
            K = as_dicts(n, H_of(n, gens)) if n else [dict()]
            check(mark(op(C4only), V, K) == mark(op(V4n), V, K), 'Young control equal after %s n=%d' % (name, n))

# ---------------------------------------------------------------------------
section('G. Weighted form (record §5): Adams operations on block orbits')


def weighted(F, wfun, name):
    return Species(name, F.structs, F.act, wfun)


Pw = weighted(restrict_degrees(Pset, {1, 2, 3, 4}), lambda s: {len(s): 1}, 'P+_t')
ok_psi = bad_bare = tot = 0
for n in range(0, 5):
    V = tuple(range(n))
    for K in classes(n):
        for F in [E, E2, L, C, X, Pset]:
            lhs = wmark(Subst(F, Pw), V, K)
            r_psi = rhs_subst(F, Pw, V, K, weighted=True, adams=True)
            r_ps = rhs_subst(F, Pw, V, K, weighted=True, adams=None)
            r_bare = rhs_subst(F, Pw, V, K, weighted=True, adams=False)
            check(lhs == r_psi == r_ps, 'weighted subst %s n=%d' % (F, n))
            if n >= 1:
                tot += 1
                bad_bare += lhs != r_bare
print('monic-monomial weights, n = 1..4: %d cases, psi formula exact in all, bare formula wrong in %d' % (tot, bad_bare))
check((tot, bad_bare) == (108, 39), 'record: 108 checks, 39 without psi')
# weights that are monomials with coefficient != 1: psi is wrong, power sums right
X2 = weighted(X, lambda s: {0: 2}, 'X_2')
Xm = weighted(X, lambda s: {1: -1}, 'X_-t')
for W in [X2, Xm]:
    wrong = 0
    for n in range(1, 5):
        V = tuple(range(n))
        for K in classes(n):
            lhs = wmark(Subst(E, W), V, K)
            check(lhs == rhs_subst(E, W, V, K, weighted=True, adams=None), 'power-sum formula %s' % W)
            wrong += lhs != rhs_subst(E, W, V, K, weighted=True, adams=True)
    print('E(%s): psi_m form wrong at %d subgroup classes (n=1..4); power-sum form exact' % (W, wrong))
    check(wrong > 0, 'psi fails for non-monic weight %s' % W)
# weighted versions of +, x, ., ', * hold verbatim
Cw = weighted(C, lambda s: {len(s) % 2: 1}, 'C_par')
for n in range(0, 5):
    V = tuple(range(n))
    for K in classes(n):
        check(wmark(Prod(Pw, Cw), V, K) == rhs_product(Pw, Cw, V, K, weighted=True), 'weighted product')

# remaining weighted operations of bll-2013 Table 3.1 (p. 79), incl. F_w [] G with G unweighted
from species import padd, pmul


def wsum(Fs):
    out = {}
    for f in Fs:
        out = padd(out, f)
    return out


Ew = weighted(E, lambda s: {len(s): 1}, 'E_t')
for n in range(0, 5):
    V = tuple(range(n))
    for K in classes(n):
        check(wmark(Sum(Pw, Cw), V, K) == padd(wmark(Pw, V, K), wmark(Cw, V, K)), 'weighted sum')
        check(wmark(Times(Pw, Cw), V, K) == pmul(wmark(Pw, V, K), wmark(Cw, V, K)), 'weighted cartesian')
        check(wmark(Point(Cw), V, K) == wsum([wmark(Cw, V, K)] * sum(1 for v in V if all(k[v] == v for k in K))),
              'weighted pointing')
        star = ('*', 'w')
        Kp = [dict(k, **{}) for k in K]
        for q in Kp:
            q[star] = star
        check(wmark(Deriv(Pw), V, K) == wmark(Pw, V + (star,), Kp), 'weighted derivative')
for n in range(0, 4):
    V = tuple(range(n))
    for K in classes(n):
        for G in [X, E, Ek(2), C, Pset, Point(E)]:
            labels = tuple(G.structs(V))
            if len(labels) > 8:
                continue
            rho = []
            for k in K:
                rho.append({g: G.act(g, k) for g in labels})
            check(wmark(Func(Ew, G), V, K) == wmark(Ew, labels, rho), 'weighted functorial composition')

# record §6: the type series is not a family of marks and not compatible with '.
# X^3 and X.E2 have one type each in degree 3 (and none elsewhere); their derivatives
# 3X^2 and E2 + X^2 have 3 and 2 types in degree 2.
def ntypes(F, n):
    V = tuple(range(n))
    Sn = as_dicts(n, SYM[n].closure(range(SYM[n].N)))
    seen, cnt = set(), 0
    for s in F.structs(V):
        if s in seen:
            continue
        cnt += 1
        seen |= {F.act(s, k) for k in Sn}
    return cnt


L3 = restrict_degrees(L, {3})
check([ntypes(L3, n) for n in range(5)] == [ntypes(XE2, n) for n in range(5)], 'X^3, X.E2 equal type series')
check((ntypes(Deriv(L3), 2), ntypes(Deriv(XE2), 2)) == (3, 2), 'derivatives separate type series')

# ---------------------------------------------------------------------------
print('\nchecks: %d, failures: %d, %.0f s' % (CHECKS[0], len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
