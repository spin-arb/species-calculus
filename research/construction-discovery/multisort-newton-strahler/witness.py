"""Executable verification suite for multisort combinatorial Newton iteration,
nilpotent Jacobians, the Horton-Strahler filtration, tropical contact laws,
sort elimination, and cross-sort heredity counterexamples.

Standard library only. Exact integer (Burnside ring) and Fraction (cycle index /
type series) arithmetic throughout. Imports exact single-sort molecular algebra
from research/computational-realisation/molecular-newton/molalg.py.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
import math
import os
import sys
import time

# Import reusable molecular Burnside-ring algebra from integrated master record
REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO_ROOT, "research", "computational-realisation", "molecular-newton"))
import molalg as M  # noqa: E402

CHECKS = 0
FAILS = 0


def check(cond, msg):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print(f"FAIL: {msg}")
        raise AssertionError(msg)


# ============================================================================
# Part A: Exact matrix operations in Burnside rings (nilpotent two-stage star)
# ============================================================================

def mat_eye(r, N):
    return [[M.one(N) if i == j else M.zero(N) for j in range(r)] for i in range(r)]


def mat_zero(r, c, N):
    return [[M.zero(N) for _ in range(c)] for _ in range(r)]


def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_mul(A, B, N):
    ra, ca = len(A), len(A[0])
    cb = len(B[0])
    out = mat_zero(ra, cb, N)
    for i in range(ra):
        for k in range(ca):
            if not A[i][k].d:
                continue
            for j in range(cb):
                if not B[k][j].d:
                    continue
                out[i][j] = out[i][j] + A[i][k] * B[k][j]
    return out


def mat_vec(A, v, N):
    ra, ca = len(A), len(A[0])
    out = [M.zero(N) for _ in range(ra)]
    for i in range(ra):
        for j in range(ca):
            if A[i][j].d and v[j].d:
                out[i] = out[i] + A[i][j] * v[j]
    return out


def mat_eq(A, B):
    return len(A) == len(B) and len(A[0]) == len(B[0]) and all(
        A[i][j] == B[i][j] for i in range(len(A)) for j in range(len(A[0]))
    )


def mat_is_zero(A):
    return all(not A[i][j].d for i in range(len(A)) for j in range(len(A[0])))


def nilpotency_index(J0, N):
    """Return min d >= 1 with J0^d = 0, or None if J0 is not nilpotent."""
    r = len(J0)
    P = mat_eye(r, N)
    for d in range(1, r + 1):
        P = mat_mul(P, J0, N)
        if mat_is_zero(P):
            return d
    return None


def mat_star_two_stage(J, N):
    """Two-stage nilpotent matrix star: J = J0 + J+, J* = J0* (J+ J0*)*."""
    r = len(J)
    J0 = [[J[i][j].deg(0) for j in range(r)] for i in range(r)]
    Jp = [[J[i][j] - J0[i][j] for j in range(r)] for i in range(r)]
    d = nilpotency_index(J0, N)
    assert d is not None, "J0 is not nilpotent"
    I = mat_eye(r, N)
    J0star = mat_eye(r, N)
    P = mat_eye(r, N)
    for _ in range(1, d):
        P = mat_mul(P, J0, N)
        J0star = mat_add(J0star, P)
    K = mat_mul(Jp, J0star, N)  # deg-0 part is strictly zero
    Kstar = mat_eye(r, N)
    KP = mat_eye(r, N)
    for _ in range(1, N + 1):
        KP = mat_mul(KP, K, N)
        if mat_is_zero(KP):
            break
        Kstar = mat_add(Kstar, KP)
    return mat_mul(J0star, Kstar, N)


def mat_star_direct(J, N):
    """Direct sum_{m=0}^{d(N+1)-1} J^m for cross-checking."""
    r = len(J)
    J0 = [[J[i][j].deg(0) for j in range(r)] for i in range(r)]
    d = nilpotency_index(J0, N)
    assert d is not None
    S = mat_eye(r, N)
    P = mat_eye(r, N)
    for _ in range(1, d * (N + 1)):
        P = mat_mul(P, J, N)
        if mat_is_zero(P):
            break
        S = mat_add(S, P)
    return S


def block_schur_star(J, U_idx, V_idx, N):
    """Compute J* via the block-Schur complement natural isomorphism for [r] = U + V."""
    r = len(J)
    sub = lambda rs, cs: [[J[i][j] for j in cs] for i in rs]
    Juu, Juv = sub(U_idx, U_idx), sub(U_idx, V_idx)
    Jvu, Jvv = sub(V_idx, U_idx), sub(V_idx, V_idx)
    Jvv_s = mat_star_two_stage(Jvv, N)
    Suu = mat_add(Juu, mat_mul(mat_mul(Juv, Jvv_s, N), Jvu, N))
    Suu_s = mat_star_two_stage(Suu, N)
    Buv = mat_mul(mat_mul(Suu_s, Juv, N), Jvv_s, N)
    Bvu = mat_mul(mat_mul(Jvv_s, Jvu, N), Suu_s, N)
    Bvv = mat_add(Jvv_s, mat_mul(mat_mul(Bvu, Juv, N), Jvv_s, N))
    out = mat_zero(r, r, N)
    for a, i in enumerate(U_idx):
        for b, j in enumerate(U_idx):
            out[i][j] = Suu_s[a][b]
        for b, j in enumerate(V_idx):
            out[i][j] = Buv[a][b]
    for a, i in enumerate(V_idx):
        for b, j in enumerate(U_idx):
            out[i][j] = Bvu[a][b]
        for b, j in enumerate(V_idx):
            out[i][j] = Bvv[a][b]
    return out


def newton_step_mol(H_fn, J_fn, B, N):
    HB = H_fn(B, N)
    delta = [HB[i] - B[i] for i in range(len(B))]
    Jstar = mat_star_two_stage(J_fn(B, N), N)
    corr = mat_vec(Jstar, delta, N)
    return [B[i] + corr[i] for i in range(len(B))]


def fixed_point_mol(H_fn, r, N, steps=None):
    if steps is None:
        steps = r * (N + 1) + 2
    Y = [M.zero(N) for _ in range(r)]
    for _ in range(steps):
        Yn = H_fn(Y, N)
        if all(Yn[i] == Y[i] for i in range(r)):
            return Yn
        Y = Yn
    return Y


# ============================================================================
# Part B: Test systems in Burnside-ring form
# ============================================================================

# S1: Y1 = X + Y2, Y2 = E2(Y1)   [nilpotent J0, d = 2]
def H_S1(B, N):
    return [M.X(N) + B[1], M.Ek(B[0], 2)]

def J_S1(B, N):
    return [[M.zero(N), M.one(N)], [B[0], M.zero(N)]]

# S2: Y1 = Y2 + X*Y3, Y2 = Y3 + E2(Y1), Y3 = X + E2(Y2)   [nilpotent J0, d = 3]
def H_S2(B, N):
    x = M.X(N)
    return [B[1] + x * B[2], B[2] + M.Ek(B[0], 2), x + M.Ek(B[1], 2)]

def J_S2(B, N):
    x = M.X(N)
    z = M.zero(N)
    o = M.one(N)
    return [
        [z, o, x],
        [B[0], z, o],
        [z, B[1], z],
    ]

# S3: Y1 = X*E(Y2), Y2 = X*E(Y1)   [bipartite rooted trees, J0 = 0, no self-loops]
def H_S3(B, N):
    x = M.X(N)
    return [x * M.E(B[1]), x * M.E(B[0])]

def J_S3(B, N):
    x = M.X(N)
    z = M.zero(N)
    return [[z, x * M.E(B[1])], [x * M.E(B[0]), z]]

# S3n: Y1 = X + Y2, Y2 = X*E(Y1)   [nilpotent J0, d = 2, cross-sort virtuality]
def H_S3n(B, N):
    x = M.X(N)
    return [x + B[1], x * M.E(B[0])]

def J_S3n(B, N):
    x = M.X(N)
    z = M.zero(N)
    return [[z, M.one(N)], [x * M.E(B[0]), z]]

# S4: Y1 = X^3 * Y2, Y2 = X + E2(Y2)   [componentwise non-doubling]
def H_S4(B, N):
    x = M.X(N)
    x3 = x * x * x
    return [x3 * B[1], x + M.Ek(B[1], 2)]

def J_S4(B, N):
    x = M.X(N)
    x3 = x * x * x
    z = M.zero(N)
    return [[z, x3], [z, B[1]]]

# S5a: Y1 = X + E2(Y2), Y2 = E2(Y1)   [componentwise stalling & binarisation]
def H_S5a(B, N):
    return [M.X(N) + M.Ek(B[1], 2), M.Ek(B[0], 2)]

def J_S5a(B, N):
    z = M.zero(N)
    return [[z, B[1]], [B[0], z]]

# S6: Y1 = X + Y2 + Y1^2, Y2 = E2(Y1)   [nilpotent d = 2 & minimal molecular split at deg 2]
def H_S6(B, N):
    return [M.X(N) + B[1] + B[0] * B[0], M.Ek(B[0], 2)]

def J_S6(B, N):
    z = M.zero(N)
    return [[B[0].scale(2), M.one(N)], [B[0], z]]

# S_lin_elim: Y1 = X + E2(Y1) + Y2, Y2 = X*Y1 + X*Y2   [linear-in-all-sorts aux sort]
def H_Slin(B, N):
    x = M.X(N)
    return [x + M.Ek(B[0], 2) + B[1], x * B[0] + x * B[1]]

def J_Slin(B, N):
    x = M.X(N)
    return [[B[0], M.one(N)], [x, x]]

# S_shifted: obtained from Y1 = 1 + X*Y2, Y2 = Y1*Y3, Y3 = X + E2(Y2)
# by shifting Y1 = 1 + Y1_tilde -> Y1_tilde = X*Y2, Y2 = Y3 + Y1_tilde*Y3, Y3 = X + E2(Y2)
def H_Sshift(B, N):
    x = M.X(N)
    return [x * B[1], B[2] + B[0] * B[2], x + M.Ek(B[1], 2)]

def J_Sshift(B, N):
    x = M.X(N)
    z = M.zero(N)
    return [
        [z, x, z],
        [B[2], z, M.one(N) + B[0]],
        [z, B[1], z],
    ]


# ============================================================================
# Part C: Independent labelled multisort H-tree enumerator & explicit spine map
# ============================================================================
# A labelled H-tree is a canonical immutable tuple:
#   (sort, tag, x_labels_tuple, children_container)
# where:
#   - tag names the summand of H_sort:
#       'X'      : single X-point, children=()
#       'Y'      : unary J0-edge to sort j, x_labels=(), children=(T_j,)
#       'XY'     : X * Y_j, x_labels=(u,), children=(T_j,)
#       'E2'     : E_2(Y_j), x_labels=(), children=frozenset({T1, T2}) [distinct label sets!]
#       'Sq'     : Y_j^2 (ordered pair), x_labels=(), children=(T1, T2)
#       'XE'     : X * E(Y_j), x_labels=(u,), children=frozenset({T1, ..., Tk})
# All trees have nonempty disjoint X-label sets, so in E2 and XE children are
# automatically distinct and frozenset represents unordered sets faithfully.

def tree_children(T):
    _, tag, _, ch = T
    if tag in ('E2', 'XE'):
        return list(ch)
    return list(ch)


def tree_nodes(T):
    return 1 + sum(tree_nodes(c) for c in tree_children(T))


def tree_height(T):
    ch = tree_children(T)
    if not ch:
        return 1
    return 1 + max(tree_height(c) for c in ch)


def tree_strahler(T):
    ch = tree_children(T)
    if not ch:
        return 1
    vals = [tree_strahler(c) for c in ch]
    m = max(vals)
    return m + 1 if vals.count(m) >= 2 else m


def tree_labels(T):
    _, _, xs, _ = T
    s = set(xs)
    for c in tree_children(T):
        s |= tree_labels(c)
    return frozenset(s)


def relabel_tree(T, perm):
    sort, tag, xs, ch = T
    nxs = tuple(perm[u] for u in xs)
    if tag in ('E2', 'XE'):
        nch = frozenset(relabel_tree(c, perm) for c in ch)
    else:
        nch = tuple(relabel_tree(c, perm) for c in ch)
    return (sort, tag, nxs, nch)


def set_partitions_of(U):
    """Yield all set partitions of tuple/frozenset U as lists of frozensets."""
    U = list(U)
    if not U:
        yield []
        return
    first = U[0]
    for rest in set_partitions_of(U[1:]):
        yield [frozenset([first])] + rest
        for i in range(len(rest)):
            yield rest[:i] + [rest[i] | {first}] + rest[i + 1:]


def ordered_splits(U):
    """Yield all ordered pairs (A, B) of nonempty disjoint frozensets with A | B = U."""
    U = list(U)
    n = len(U)
    for k in range(1, n):
        for comb in combinations(U, k):
            A = frozenset(comb)
            yield A, frozenset(U) - A


def unordered_splits(U):
    """Yield all unordered pairs {A, B} of nonempty disjoint frozensets with A | B = U."""
    U = list(U)
    if len(U) < 2:
        return
    first = U[0]
    rest = U[1:]
    for k in range(0, len(rest)):
        for comb in combinations(rest, k):
            A = frozenset((first,) + comb)
            B = frozenset(U) - A
            if B:
                yield A, B


def enumerate_system(spec, max_n):
    """Enumerate all labelled H-trees on every nonempty subset U of [0..max_n-1].

    spec: list of r lists of productions for sort i; each production is
      ('X',), ('Y', j), ('XY', j), ('E2', j), ('Sq', j), ('XE', j).
    Returns dict trees[sort][frozenset(U)] = list of labelled trees.
    Must have nilpotent J0 (acyclic ('Y', j) edges).
    """
    r = len(spec)
    # Topological order on J0 edges: if i has ('Y', j), compute j before i.
    deps = {i: [p[1] for p in spec[i] if p[0] == 'Y'] for i in range(r)}
    topo = []
    vis = {}
    def dfs(u):
        if vis.get(u) == 1:
            raise ValueError("Cycle in J0!")
        if vis.get(u) == 2:
            return
        vis[u] = 1
        for v in deps[u]:
            dfs(v)
        vis[u] = 2
        topo.append(u)
    for i in range(r):
        dfs(i)

    # All nonempty subsets of [0..max_n-1] grouped by size
    all_U = []
    for sz in range(1, max_n + 1):
        for comb in combinations(range(max_n), sz):
            all_U.append(frozenset(comb))

    trees = [{frozenset(): []} for _ in range(r)]
    for sz in range(1, max_n + 1):
        subs = [frozenset(c) for c in combinations(range(max_n), sz)]
        for i in topo:
            for U in subs:
                out = []
                for prod in spec[i]:
                    tag = prod[0]
                    if tag == 'X':
                        if sz == 1:
                            out.append((i, 'X', (next(iter(U)),), ()))
                    elif tag == 'Y':
                        j = prod[1]
                        for c in trees[j][U]:
                            out.append((i, 'Y', (), (c,)))
                    elif tag == 'XY':
                        j = prod[1]
                        if sz >= 2:
                            for u in U:
                                rest = U - {u}
                                for c in trees[j][rest]:
                                    out.append((i, 'XY', (u,), (c,)))
                    elif tag == 'E2':
                        j = prod[1]
                        for A, B in unordered_splits(U):
                            for t1 in trees[j][A]:
                                for t2 in trees[j][B]:
                                    out.append((i, 'E2', (), frozenset((t1, t2))))
                    elif tag == 'Sq':
                        j = prod[1]
                        for A, B in ordered_splits(U):
                            for t1 in trees[j][A]:
                                for t2 in trees[j][B]:
                                    out.append((i, 'Sq', (), (t1, t2)))
                    elif tag == 'XE':
                        j = prod[1]
                        for u in U:
                            rest = U - {u}
                            if not rest:
                                out.append((i, 'XE', (u,), frozenset()))
                            else:
                                for part in set_partitions_of(rest):
                                    lists = [trees[j][blk] for blk in part]
                                    if all(lists):
                                        for combo in product(*lists):
                                            out.append((i, 'XE', (u,), frozenset(combo)))
                trees[i][U] = out
    return trees


def burnside_of_labelled(trees_on_n, n, N):
    """Compute exact Burnside-ring molecular decomposition of an S_n-set of trees."""
    if not trees_on_n:
        return M.zero(N)
    if n == 0:
        return M.one(N).scale(len(trees_on_n))
    S = set(trees_on_n)
    perms = M.R.perms(n)
    res = Counter()
    while S:
        t0 = next(iter(S))
        orb = set()
        stab = []
        for g in perms:
            gt = relabel_tree(t0, g)
            orb.add(gt)
            if gt == t0:
                stab.append(g)
        assert orb.issubset(S)
        S -= orb
        cid = M.R.classify(n, stab)
        res[cid] += 1
    return M.V(dict(res), N)


# Explicit one-hole context representation for the spine bijection:
#   ctx = (parent_sort, hole_sort, tag, x_labels, side_info)
# where side_info is:
#   - tag == 'Y'  : ()
#   - tag == 'XY' : ()
#   - tag == 'E2' : (other_child,)
#   - tag == 'Sq' : (pos, other_child)   [pos in {0, 1} is the hole's position!]
#   - tag == 'XE' : frozenset(other_children)

def punch_hole(T, target_child):
    sort, tag, xs, ch = T
    hole_sort = target_child[0]
    if tag in ('Y', 'XY'):
        assert ch == (target_child,)
        return (sort, hole_sort, tag, xs, ())
    if tag == 'E2':
        others = [c for c in ch if c != target_child]
        assert len(others) == 1
        return (sort, hole_sort, tag, xs, (others[0],))
    if tag == 'Sq':
        if ch[0] == target_child:
            return (sort, hole_sort, tag, xs, (0, ch[1]))
        else:
            assert ch[1] == target_child
            return (sort, hole_sort, tag, xs, (1, ch[0]))
    if tag == 'XE':
        others = ch - {target_child}
        assert len(others) == len(ch) - 1
        return (sort, hole_sort, tag, xs, others)
    raise ValueError(tag)


def fill_hole(ctx, child):
    sort, hole_sort, tag, xs, side = ctx
    assert child[0] == hole_sort
    if tag in ('Y', 'XY'):
        return (sort, tag, xs, (child,))
    if tag == 'E2':
        return (sort, tag, xs, frozenset((child, side[0])))
    if tag == 'Sq':
        pos, other = side
        return (sort, tag, xs, (child, other) if pos == 0 else (other, child))
    if tag == 'XE':
        return (sort, tag, xs, side | {child})
    raise ValueError(tag)


def relabel_ctx(ctx, perm):
    sort, hole_sort, tag, xs, side = ctx
    nxs = tuple(perm[u] for u in xs)
    if tag in ('Y', 'XY'):
        nside = ()
    elif tag == 'E2':
        nside = (relabel_tree(side[0], perm),)
    elif tag == 'Sq':
        nside = (side[0], relabel_tree(side[1], perm))
    elif tag == 'XE':
        nside = frozenset(relabel_tree(c, perm) for c in side)
    else:
        raise ValueError(tag)
    return (sort, hole_sort, tag, nxs, nside)


def spine_forward(T, in_B):
    """Forward spine map on D_i: returns (tuple_of_contexts, endpoint_kind, endpoint_tree).
    endpoint_kind is 'Delta' (0 children outside B) or 'Q' (>=2 children outside B).
    """
    assert not in_B(T)
    ctxs = []
    cur = T
    while True:
        bad = [c for c in tree_children(cur) if not in_B(c)]
        if len(bad) == 0:
            return (tuple(ctxs), 'Delta', cur)
        if len(bad) >= 2:
            return (tuple(ctxs), 'Q', cur)
        nxt = bad[0]
        ctxs.append(punch_hole(cur, nxt))
        cur = nxt


def spine_inverse(pair):
    ctxs, _kind, end = pair
    cur = end
    for ctx in reversed(ctxs):
        cur = fill_hole(ctx, cur)
    return cur


def relabel_spine(pair, perm):
    ctxs, kind, end = pair
    return (tuple(relabel_ctx(c, perm) for c in ctxs), kind, relabel_tree(end, perm))


# ============================================================================
# Part D: Truncated multisort unlabelled type series & tropical contact engine
# ============================================================================

def s_zero(N):
    return [Fraction(0)] * (N + 1)

def s_one(N):
    v = s_zero(N)
    v[0] = Fraction(1)
    return v

def s_X(N):
    v = s_zero(N)
    if N >= 1:
        v[1] = Fraction(1)
    return v

def s_add(a, b):
    return [x + y for x, y in zip(a, b)]

def s_sub(a, b):
    return [x - y for x, y in zip(a, b)]

def s_scale(a, c):
    return [x * c for x in a]

def s_mul(a, b):
    N = len(a) - 1
    out = [Fraction(0)] * (N + 1)
    for i, x in enumerate(a):
        if not x:
            continue
        for j in range(N + 1 - i):
            if b[j]:
                out[i + j] += x * b[j]
    return out

def s_E2(a):
    """Unlabelled type series of E_2(A): (A(x)^2 + A(x^2)) / 2."""
    N = len(a) - 1
    sq = s_mul(a, a)
    out = [sq[k] for k in range(N + 1)]
    for k in range(N // 2 + 1):
        out[2 * k] += a[k]
    return [v / 2 for v in out]

def s_E(a):
    """Unlabelled type series of E(A) for A(0) = 0: exp(sum_{m>=1} A(x^m)/m)."""
    N = len(a) - 1
    assert a[0] == 0
    # Compute L(x) = sum_{m>=1} A(x^m)/m, then E = exp(L) via n*e_n = sum_{k=1}^n k*L_k*e_{n-k}
    L = [Fraction(0)] * (N + 1)
    for m in range(1, N + 1):
        for k in range(1, N // m + 1):
            if a[k]:
                L[m * k] += a[k] / m
    E = [Fraction(0)] * (N + 1)
    E[0] = Fraction(1)
    for n in range(1, N + 1):
        E[n] = sum(k * L[k] * E[n - k] for k in range(1, n + 1)) / n
    return E

def s_ord(a):
    for i, v in enumerate(a):
        if v != 0:
            return i
    return None

def smat_eye(r, N):
    return [[s_one(N) if i == j else s_zero(N) for j in range(r)] for i in range(r)]

def smat_mul(A, B, N):
    r = len(A)
    out = [[s_zero(N) for _ in range(r)] for _ in range(r)]
    for i in range(r):
        for k in range(r):
            if not any(A[i][k]):
                continue
            for j in range(r):
                if any(B[k][j]):
                    out[i][j] = s_add(out[i][j], s_mul(A[i][k], B[k][j]))
    return out

def smat_add(A, B):
    r = len(A)
    return [[s_add(A[i][j], B[i][j]) for j in range(r)] for i in range(r)]

def smat_vec(A, v, N):
    r = len(A)
    out = [s_zero(N) for _ in range(r)]
    for i in range(r):
        for j in range(r):
            if any(A[i][j]) and any(v[j]):
                out[i] = s_add(out[i], s_mul(A[i][j], v[j]))
    return out

def smat_star(J, N):
    """Two-stage nilpotent matrix star on truncated formal power series."""
    r = len(J)
    J0 = [[s_one(N) if False else [J[i][j][0]] + [Fraction(0)] * N for j in range(r)] for i in range(r)]
    Jp = [[s_sub(J[i][j], J0[i][j]) for j in range(r)] for i in range(r)]
    J0star = smat_eye(r, N)
    P = smat_eye(r, N)
    for _ in range(1, r):
        P = smat_mul(P, J0, N)
        J0star = smat_add(J0star, P)
    Pr = smat_mul(P, J0, N)
    assert all(not any(Pr[i][j]) for i in range(r) for j in range(r)), "J0 not nilpotent"
    K = smat_mul(Jp, J0star, N)
    Kstar = smat_eye(r, N)
    KP = smat_eye(r, N)
    for _ in range(1, N + 1):
        KP = smat_mul(KP, K, N)
        if all(not any(KP[i][j]) for i in range(r) for j in range(r)):
            break
        Kstar = smat_add(Kstar, KP)
    return smat_mul(J0star, Kstar, N)

def s_newton_step(H_fn, J_fn, B, N):
    HB = H_fn(B, N)
    delta = [s_sub(HB[i], B[i]) for i in range(len(B))]
    Jstar = smat_star(J_fn(B, N), N)
    corr = smat_vec(Jstar, delta, N)
    return [s_add(B[i], corr[i]) for i in range(len(B))]

def s_fixed_point(H_fn, r, N):
    Y = [s_zero(N) for _ in range(r)]
    for _ in range(r * (N + 2)):
        Yn = H_fn(Y, N)
        if Yn == Y:
            return Yn
        Y = Yn
    return Y


INF = 10**9

def floyd_warshall(W):
    r = len(W)
    D = [[0 if i == j else W[i][j] for j in range(r)] for i in range(r)]
    for k in range(r):
        for i in range(r):
            for j in range(r):
                if D[i][k] + D[k][j] < D[i][j]:
                    D[i][j] = D[i][k] + D[k][j]
    return D


def tropical_step(D_A, C_hess, m_vec):
    """Exact Theorem 3 tropical quadratic map:
       m'_i = min_{l, u, v} (D_A[i][l] + C_hess[l][u][v] + m_u + m_v).
    """
    r = len(m_vec)
    out = [INF] * r
    for i in range(r):
        best = INF
        for l in range(r):
            dl = D_A[i][l]
            if dl >= INF:
                continue
            for u in range(r):
                if m_vec[u] >= INF:
                    continue
                for v in range(r):
                    if m_vec[v] >= INF:
                        continue
                    c = C_hess[l][u][v]
                    if c < INF:
                        val = dl + c + m_vec[u] + m_vec[v]
                        if val < best:
                            best = val
        out[i] = best
    return out


# ============================================================================
# Part E: Cycle-index ring (exact Fraction, multisort) for partial vs full Newton
# ============================================================================

def z_add(a, b):
    r = Counter(a)
    for k, v in b.items():
        r[k] += v
    return {k: v for k, v in r.items() if v}

def z_sub(a, b):
    r = Counter(a)
    for k, v in b.items():
        r[k] -= v
    return {k: v for k, v in r.items() if v}

def z_mul(a, b, N):
    r = Counter()
    for ct1, c1 in a.items():
        d1 = sum(ct1)
        for ct2, c2 in b.items():
            if d1 + sum(ct2) <= N:
                ct = tuple(sorted(ct1 + ct2, reverse=True))
                r[ct] += c1 * c2
    return {k: v for k, v in r.items() if v}

def z_scale(a, q):
    return {k: v * q for k, v in a.items() if v * q}

def z_plethysm_power(a, m, N):
    """a(x_m, x_{2m}, ...), truncated to total degree N."""
    out = {}
    for ct, c in a.items():
        if m * sum(ct) <= N:
            out[tuple(m * p for p in ct)] = c
    return out

def z_E2(a, N):
    """Z_{E2 o A} = (Z_A^2 + Z_A(x2, x4, ...)) / 2."""
    return z_scale(z_add(z_mul(a, a, N), z_plethysm_power(a, 2, N)), Fraction(1, 2))

def z_X():
    return {(1,): Fraction(1)}

def z_one():
    return {(): Fraction(1)}

def z_E(a, N):
    """Z_{E o A} = exp(sum_{m>=1} Z_A(x_m, x_{2m}, ...)/m), for A(0)=0."""
    L = {}
    for m in range(1, N + 1):
        L = z_add(L, z_scale(z_plethysm_power(a, m, N), Fraction(1, m)))
    # exp(L) = sum_{k=0}^N L^k / k!
    res = z_one()
    term = z_one()
    for k in range(1, N + 1):
        term = z_scale(z_mul(term, L, N), Fraction(1, k))
        if not term:
            break
        res = z_add(res, term)
    return res

def z_trunc(a, N):
    return {ct: c for ct, c in a.items() if sum(ct) <= N and c}

def z_mat_star(J, N):
    r = len(J)
    J0 = [[{(): J[i][j][()]} if () in J[i][j] else {} for j in range(r)] for i in range(r)]
    Jp = [[z_sub(J[i][j], J0[i][j]) for j in range(r)] for i in range(r)]
    def zmul(A, B):
        out = [[{} for _ in range(r)] for _ in range(r)]
        for i in range(r):
            for k in range(r):
                if not A[i][k]:
                    continue
                for j in range(r):
                    if B[k][j]:
                        out[i][j] = z_add(out[i][j], z_mul(A[i][k], B[k][j], N))
        return out
    def zadd(A, B):
        return [[z_add(A[i][j], B[i][j]) for j in range(r)] for i in range(r)]
    I = [[z_one() if i == j else {} for j in range(r)] for i in range(r)]
    J0s = [[dict(I[i][j]) for j in range(r)] for i in range(r)]
    P = [[dict(I[i][j]) for j in range(r)] for i in range(r)]
    for _ in range(1, r):
        P = zmul(P, J0)
        J0s = zadd(J0s, P)
    K = zmul(Jp, J0s)
    Ks = [[dict(I[i][j]) for j in range(r)] for i in range(r)]
    KP = [[dict(I[i][j]) for j in range(r)] for i in range(r)]
    for _ in range(1, N + 1):
        KP = zmul(KP, K)
        if all(not KP[i][j] for i in range(r) for j in range(r)):
            break
        Ks = zadd(Ks, KP)
    return zmul(J0s, Ks)


# ============================================================================
# Run all verification sections
# ============================================================================

def run_section_1():
    print("--- §1. Nilpotent two-stage matrix star & Block-Schur isomorphism ---")
    N = 6
    systems = [
        ("S1 (d=2)", H_S1, J_S1, 2, 2, [([0], [1])]),
        ("S2 (d=3)", H_S2, J_S2, 3, 3, [([0], [1, 2]), ([0, 1], [2])]),
        ("S3 (d=1)", H_S3, J_S3, 2, 1, [([0], [1])]),
        ("S5a (d=1)", H_S5a, J_S5a, 2, 1, [([0], [1])]),
        ("S6 (d=2)", H_S6, J_S6, 2, 2, [([0], [1])]),
        ("S_shift (d=2)", H_Sshift, J_Sshift, 3, 2, [([0], [1, 2]), ([0, 1], [2])]),
    ]
    for name, H_fn, J_fn, r, exp_d, parts in systems:
        B = [M.zero(N) for _ in range(r)]
        J0 = [[J_fn(B, N)[i][j].deg(0) for j in range(r)] for i in range(r)]
        check(nilpotency_index(J0, N) == exp_d, f"{name}: nilpotency index")
        # Check at B = 0, N(0), N^2(0)
        for step in range(3):
            J = J_fn(B, N)
            Js_two = mat_star_two_stage(J, N)
            Js_dir = mat_star_direct(J, N)
            check(mat_eq(Js_two, Js_dir), f"{name} step {step}: two-stage == direct J*")
            I = mat_eye(r, N)
            I_minus_J = mat_sub(I, J)
            check(mat_eq(mat_mul(I_minus_J, Js_two, N), I), f"{name} step {step}: (I-J)J* = I")
            check(mat_eq(mat_mul(Js_two, I_minus_J, N), I), f"{name} step {step}: J*(I-J) = I")
            for U_idx, V_idx in parts:
                Js_schur = block_schur_star(J, U_idx, V_idx, N)
                check(mat_eq(Js_schur, Js_two), f"{name} step {step}: block-Schur {U_idx}|{V_idx}")
            B = newton_step_mol(H_fn, J_fn, B, N)

    # Sharp failure when J0 is NOT nilpotent: Y1 = X + Y2, Y2 = Y1 -> J0^2 = I
    J0_cyc = [[M.zero(4), M.one(4)], [M.one(4), M.zero(4)]]
    check(nilpotency_index(J0_cyc, 4) is None, "cyclic J0 detected as non-nilpotent")
    J0_self = [[M.one(4), M.zero(4)], [M.zero(4), M.zero(4)]]
    check(nilpotency_index(J0_self, 4) is None, "self-loop J0 detected as non-nilpotent")


def run_section_2_and_3():
    print("--- §2 & §3. Labelled H-trees, node bound, explicit spine bijection, naturality & Burnside Newton=Strahler ---")
    configs = [
        ("S1", [[('X',), ('Y', 1)], [('E2', 0)]], H_S1, J_S1, 2, 6),
        ("S2", [[('Y', 1), ('XY', 2)], [('Y', 2), ('E2', 0)], [('X',), ('E2', 1)]], H_S2, J_S2, 3, 5),
        ("S3", [[('XE', 1)], [('XE', 0)]], H_S3, J_S3, 1, 5),
        ("S5a", [[('X',), ('E2', 1)], [('E2', 0)]], H_S5a, J_S5a, 1, 6),
        ("S6", [[('X',), ('Y', 1), ('Sq', 0)], [('E2', 0)]], H_S6, J_S6, 2, 5),
    ]
    for name, spec, H_fn, J_fn, d_nil, max_n in configs:
        r = len(spec)
        trees = enumerate_system(spec, max_n)
        # Check node-count bound #(nodes) <= d*(2|U| - 1) on every enumerated tree
        max_ratio_ok = True
        for i in range(r):
            for U, tlist in trees[i].items():
                if not U:
                    continue
                bound = d_nil * (2 * len(U) - 1)
                for T in tlist:
                    if tree_nodes(T) > bound:
                        max_ratio_ok = False
        check(max_ratio_ok, f"{name}: node bound <= d(2|U|-1)")

        # Check exact Burnside decomposition of A, S_{<=k}, C_{<=k} against molecular algebra
        A_mol = fixed_point_mol(H_fn, r, max_n)
        for i in range(r):
            A_brute = M.zero(max_n)
            for n in range(1, max_n + 1):
                U = frozenset(range(n))
                A_brute = A_brute + burnside_of_labelled(trees[i][U], n, max_n)
            check(A_brute == A_mol[i], f"{name}: brute A_{i+1} == molecular A_{i+1} to deg {max_n}")

        # Newton iterates == S_{<=k} and Plain iterates == C_{<=k}
        B_newt = [M.zero(max_n) for _ in range(r)]
        B_plain = [M.zero(max_n) for _ in range(r)]
        for k in range(1, 5):
            B_newt = newton_step_mol(H_fn, J_fn, B_newt, max_n)
            B_plain = H_fn(B_plain, max_n)
            for i in range(r):
                check(B_newt[i].is_genuine(), f"{name}: N^{k}(0)_{i+1} genuine")
                Sk_brute = M.zero(max_n)
                Ck_brute = M.zero(max_n)
                for n in range(1, max_n + 1):
                    U = frozenset(range(n))
                    Sk_brute = Sk_brute + burnside_of_labelled(
                        [T for T in trees[i][U] if tree_strahler(T) <= k], n, max_n)
                    Ck_brute = Ck_brute + burnside_of_labelled(
                        [T for T in trees[i][U] if tree_height(T) <= k], n, max_n)
                check(B_newt[i] == Sk_brute, f"{name}: N^{k}(0)_{i+1} == S_<={k} to deg {max_n}")
                check(B_plain[i] == Ck_brute, f"{name}: H^{k}(0)_{i+1} == C_<={k} to deg {max_n}")

        # Explicit spine bijection, joint heredity, monotonicity & transport equivariance
        predicates = [
            ("0", lambda T: False),
            ("S_<=1", lambda T: tree_strahler(T) <= 1),
            ("S_<=2", lambda T: tree_strahler(T) <= 2),
            ("C_<=2", lambda T: tree_height(T) <= 2),
            ("size_<=2", lambda T: len(tree_labels(T)) <= 2),
        ]
        # Verify S_<=1 <= S_<=2 monotonicity and explicit forward/inverse/naturality for every predicate
        N_sets = {}
        for pname, pred in predicates:
            # Verify pred is jointly hereditary on all enumerated trees
            for i in range(r):
                for n in range(1, max_n + 1):
                    U = frozenset(range(n))
                    for T in trees[i][U]:
                        if pred(T):
                            for c in tree_children(T):
                                check(pred(c), f"{name} {pname}: joint heredity")
            # Build N(B) via spine map and check inverse, injectivity, naturality, heredity, and Burnside identity
            N_pred_set = set()
            for i in range(r):
                for n in range(1, max_n + 1):
                    U = frozenset(range(n))
                    # S_n generators: transposition (0 1) and full cycle (0 1 ... n-1)
                    gens = []
                    if n >= 2:
                        sw = list(range(n))
                        sw[0], sw[1] = 1, 0
                        gens.append(tuple(sw))
                        cy = [(x + 1) % n for x in range(n)]
                        gens.append(tuple(cy))
                    seen_spines = set()
                    for T in trees[i][U]:
                        if pred(T):
                            N_pred_set.add(T)
                            continue
                        sp = spine_forward(T, pred)
                        check(sp not in seen_spines, f"{name} {pname}: forward injective")
                        seen_spines.add(sp)
                        check(spine_inverse(sp) == T, f"{name} {pname}: inverse(forward(T)) == T")
                        # Naturality under S_n generators
                        for g in gens:
                            check(spine_forward(relabel_tree(T, g), pred) == relabel_spine(sp, g),
                                  f"{name} {pname}: transport equivariance")
                        # If pred is S_<=k, verify Delta <=> st == k+1
                        if pname == "S_<=1":
                            check((sp[1] == 'Delta') == (tree_strahler(T) == 2),
                                  f"{name}: Delta(S_<=1) <=> st==2")
                        elif pname == "S_<=2":
                            check((sp[1] == 'Delta') == (tree_strahler(T) == 3),
                                  f"{name}: Delta(S_<=2) <=> st==3")
                        if sp[1] == 'Delta':
                            N_pred_set.add(T)
            # Check N(B) is jointly hereditary (using spine predicate directly, valid on any label subset U')
            in_N = lambda T: pred(T) or spine_forward(T, pred)[1] == 'Delta'
            for T in N_pred_set:
                for c in tree_children(T):
                    check(in_N(c), f"{name} {pname}: N(B) jointly hereditary")
            N_sets[pname] = N_pred_set
            # Check Burnside-ring formula N_mol(B) == [N_pred_set]
            B_vec = [M.zero(max_n) for _ in range(r)]
            NB_brute = [M.zero(max_n) for _ in range(r)]
            for i in range(r):
                for n in range(1, max_n + 1):
                    U = frozenset(range(n))
                    B_vec[i] = B_vec[i] + burnside_of_labelled([T for T in trees[i][U] if pred(T)], n, max_n)
                    NB_brute[i] = NB_brute[i] + burnside_of_labelled([T for T in trees[i][U] if T in N_pred_set], n, max_n)
            NB_mol = newton_step_mol(H_fn, J_fn, B_vec, max_n)
            for i in range(r):
                check(NB_mol[i] == NB_brute[i], f"{name} {pname}: Burnside N(B)_{i+1} == spine N(B)_{i+1}")
        # Check monotonicity: 0 <= S_<=1 <= S_<=2 and 0 <= size_<=2
        check(N_sets["0"].issubset(N_sets["S_<=1"]), f"{name}: monotonicity 0 <= S_<=1")
        check(N_sets["S_<=1"].issubset(N_sets["S_<=2"]), f"{name}: monotonicity S_<=1 <= S_<=2")
        check(N_sets["0"].issubset(N_sets["size_<=2"]), f"{name}: monotonicity 0 <= size_<=2")

    # Sharp node-count attainment: Y1 = Y2, Y2 = Y3, Y3 = X + E2(Y1) (d = 3) at |U| = 2 -> 9 = 3*(2*2-1)
    sharp_spec = [[('Y', 1)], [('Y', 2)], [('X',), ('E2', 0)]]
    t_sharp = enumerate_system(sharp_spec, 2)
    max_nodes_2 = max(tree_nodes(T) for T in t_sharp[0][frozenset([0, 1])])
    check(max_nodes_2 == 9, f"sharp node bound attained: {max_nodes_2} == 3*(2*2-1)")

    # Plain iteration stalling on S2 (d = 3): H^1(0)_1 = 0, H^2(0)_1 = 0, H^3(0)_1 = X
    N = 5
    P0 = [M.zero(N)] * 3
    P1 = H_S2(P0, N)
    P2 = H_S2(P1, N)
    P3 = H_S2(P2, N)
    N1 = newton_step_mol(H_S2, J_S2, P0, N)
    check(P1[0] == M.zero(N) and P2[0].deg(1) == M.zero(N) and P2[0].deg(2) == M.X(N) * M.X(N) and P3[0].deg(1) == M.X(N),
          "S2 plain iteration stalls on deg-1 term X for 2 steps (P1_1=0, P2_1=X^2, P3_1 has X)")
    check(N1[0].deg(1) == M.X(N) and N1[0].deg(2) == M.X(N) * M.X(N),
          "S2 Newton step 1 immediately populates Y1 with unary chains X + X^2 + ...")


def run_section_4_and_5():
    print("--- §4 & §5. Exact Tropical Quadratic Contact Law, non-doubling, stalling & molecular splitting ---")
    N = 48
    x = s_X(N)
    z = s_zero(N)
    o = s_one(N)

    # Helper to build series systems: (name, r, H_fn, J_fn, Hess_fn)
    # Hess_fn(A, N)[l][u][v] = series of d^2 H_l / (dY_u dY_v) at A
    def make_systems():
        out = []
        # S1: Y1 = X + Y2, Y2 = E2(Y1)
        out.append(("S1 (d=2)", 2,
            lambda B, N: [s_add(s_X(N), B[1]), s_E2(B[0])],
            lambda B, N: [[s_zero(N), s_one(N)], [B[0], s_zero(N)]],
            lambda A, N: [
                [[s_zero(N), s_zero(N)], [s_zero(N), s_zero(N)]],
                [[s_one(N), s_zero(N)], [s_zero(N), s_zero(N)]],
            ]))
        # S2: Y1 = Y2 + X*Y3, Y2 = Y3 + E2(Y1), Y3 = X + E2(Y2)
        out.append(("S2 (d=3)", 3,
            lambda B, N: [s_add(B[1], s_mul(s_X(N), B[2])), s_add(B[2], s_E2(B[0])), s_add(s_X(N), s_E2(B[1]))],
            lambda B, N: [[s_zero(N), s_one(N), s_X(N)], [B[0], s_zero(N), s_one(N)], [s_zero(N), B[1], s_zero(N)]],
            lambda A, N: [
                [[s_zero(N)]*3 for _ in range(3)],
                [[s_one(N), s_zero(N), s_zero(N)], [s_zero(N)]*3, [s_zero(N)]*3],
                [[s_zero(N)]*3, [s_zero(N), s_one(N), s_zero(N)], [s_zero(N)]*3],
            ]))
        # S3: Y1 = X*E(Y2), Y2 = X*E(Y1)
        out.append(("S3 (bipartite)", 2,
            lambda B, N: [s_mul(s_X(N), s_E(B[1])), s_mul(s_X(N), s_E(B[0]))],
            lambda B, N: [[s_zero(N), s_mul(s_X(N), s_E(B[1]))], [s_mul(s_X(N), s_E(B[0])), s_zero(N)]],
            lambda A, N: [
                [[s_zero(N), s_zero(N)], [s_zero(N), s_mul(s_X(N), s_E(A[1]))]],
                [[s_mul(s_X(N), s_E(A[0])), s_zero(N)], [s_zero(N), s_zero(N)]],
            ]))
        # S3b: Y1 = X*E(Y2), Y2 = X + E2(Y1)  (asymmetric)
        out.append(("S3b (asym)", 2,
            lambda B, N: [s_mul(s_X(N), s_E(B[1])), s_add(s_X(N), s_E2(B[0]))],
            lambda B, N: [[s_zero(N), s_mul(s_X(N), s_E(B[1]))], [B[0], s_zero(N)]],
            lambda A, N: [
                [[s_zero(N), s_zero(N)], [s_zero(N), s_mul(s_X(N), s_E(A[1]))]],
                [[s_one(N), s_zero(N)], [s_zero(N), s_zero(N)]],
            ]))
        # S4: Y1 = X^3 * Y2, Y2 = X + E2(Y2) (non-doubling)
        x3 = s_mul(s_mul(s_X(N), s_X(N)), s_X(N))
        out.append(("S4 (non-doubling)", 2,
            lambda B, N: [s_mul(x3[:N+1], B[1]), s_add(s_X(N), s_E2(B[1]))],
            lambda B, N: [[s_zero(N), x3[:N+1]], [s_zero(N), B[1]]],
            lambda A, N: [
                [[s_zero(N), s_zero(N)], [s_zero(N), s_zero(N)]],
                [[s_zero(N), s_zero(N)], [s_zero(N), s_one(N)]],
            ]))
        # S5a: Y1 = X + E2(Y2), Y2 = E2(Y1)
        out.append(("S5a (2-cycle stall)", 2,
            lambda B, N: [s_add(s_X(N), s_E2(B[1])), s_E2(B[0])],
            lambda B, N: [[s_zero(N), B[1]], [B[0], s_zero(N)]],
            lambda A, N: [
                [[s_zero(N), s_zero(N)], [s_zero(N), s_one(N)]],
                [[s_one(N), s_zero(N)], [s_zero(N), s_zero(N)]],
            ]))
        # S5b-3: Y1 = X + E2(Y2), Y2 = E2(Y3), Y3 = E2(Y1)
        out.append(("S5b-3 (3-cycle stall)", 3,
            lambda B, N: [s_add(s_X(N), s_E2(B[1])), s_E2(B[2]), s_E2(B[0])],
            lambda B, N: [[s_zero(N), B[1], s_zero(N)], [s_zero(N), s_zero(N), B[2]], [B[0], s_zero(N), s_zero(N)]],
            lambda A, N: [
                [[s_zero(N)]*3, [s_zero(N), s_one(N), s_zero(N)], [s_zero(N)]*3],
                [[s_zero(N)]*3, [s_zero(N)]*3, [s_zero(N), s_zero(N), s_one(N)]],
                [[s_one(N), s_zero(N), s_zero(N)], [s_zero(N)]*3, [s_zero(N)]*3],
            ]))
        # S5b-4: 4-cycle Y1 = X + E2(Y2), Y2 = E2(Y3), Y3 = E2(Y4), Y4 = E2(Y1)
        def mk_cycle(r):
            def Hf(B, N):
                return [s_add(s_X(N), s_E2(B[1]))] + [s_E2(B[(i + 1) % r]) for i in range(1, r)]
            def Jf(B, N):
                M = [[s_zero(N) for _ in range(r)] for _ in range(r)]
                for i in range(r):
                    M[i][(i + 1) % r] = B[(i + 1) % r]
                return M
            def H2f(A, N):
                H2 = [[[s_zero(N) for _ in range(r)] for _ in range(r)] for _ in range(r)]
                for i in range(r):
                    j = (i + 1) % r
                    H2[i][j][j] = s_one(N)
                return H2
            return (f"S5b-{r} ({r}-cycle stall)", r, Hf, Jf, H2f)
        out.append(mk_cycle(4))
        # S6: Y1 = X + Y2 + Y1^2, Y2 = E2(Y1)
        out.append(("S6 (d=2 split)", 2,
            lambda B, N: [s_add(s_add(s_X(N), B[1]), s_mul(B[0], B[0])), s_E2(B[0])],
            lambda B, N: [[s_scale(B[0], Fraction(2)), s_one(N)], [B[0], s_zero(N)]],
            lambda A, N: [
                [[s_scale(s_one(N), Fraction(2)), s_zero(N)], [s_zero(N), s_zero(N)]],
                [[s_one(N), s_zero(N)], [s_zero(N), s_zero(N)]],
            ]))
        # S_shift: Y1 = X*Y2, Y2 = Y3 + Y1*Y3, Y3 = X + E2(Y2)
        out.append(("S_shift (shifted size-0)", 3,
            lambda B, N: [s_mul(s_X(N), B[1]), s_add(B[2], s_mul(B[0], B[2])), s_add(s_X(N), s_E2(B[1]))],
            lambda B, N: [
                [s_zero(N), s_X(N), s_zero(N)],
                [B[2], s_zero(N), s_add(s_one(N), B[0])],
                [s_zero(N), B[1], s_zero(N)],
            ],
            lambda A, N: [
                [[s_zero(N)]*3 for _ in range(3)],
                [[s_zero(N), s_zero(N), s_one(N)], [s_zero(N)]*3, [s_one(N), s_zero(N), s_zero(N)]],
                [[s_zero(N)]*3, [s_zero(N), s_one(N), s_zero(N)], [s_zero(N)]*3],
            ]))
        return out

    observed_orders = {}
    for name, r, H_fn, J_fn, Hess_fn in make_systems():
        A = s_fixed_point(H_fn, r, N)
        JA = J_fn(A, N)
        W = [[s_ord(JA[i][j]) if s_ord(JA[i][j]) is not None else INF for j in range(r)] for i in range(r)]
        D_A = floyd_warshall(W)
        H2A = Hess_fn(A, N)
        C_hess = [
            [[s_ord(H2A[l][u][v]) if s_ord(H2A[l][u][v]) is not None else INF for v in range(r)] for u in range(r)]
            for l in range(r)
        ]

        B = [s_zero(N) for _ in range(r)]
        m_pred = [s_ord(A[i]) if s_ord(A[i]) is not None else INF for i in range(r)]
        hist = [tuple(m_pred)]
        for k in range(1, 6):
            B = s_newton_step(H_fn, J_fn, B, N)
            m_pred = tropical_step(D_A, C_hess, m_pred)
            # Check all coefficients of B are nonnegative integers
            for i in range(r):
                check(all(c >= 0 and c.denominator == 1 for c in B[i]),
                      f"{name} k={k}: nonnegative integer type series")
            # Compare observed discrepancy orders (where within N) against exact tropical prediction
            m_obs = []
            for i in range(r):
                diff = s_sub(A[i], B[i])
                o_i = s_ord(diff)
                if m_pred[i] <= N:
                    check(o_i == m_pred[i], f"{name} k={k} sort {i+1}: obs {o_i} == pred {m_pred[i]}")
                else:
                    check(o_i is None, f"{name} k={k} sort {i+1}: matches through N={N}")
                m_obs.append(o_i)
            hist.append(tuple(m_pred))
        observed_orders[name] = hist

    # Verify specific counterexample numbers
    # S4 non-doubling: m_{k,1} = 3 + 2^k = 4, 5, 7, 11, 19, 35
    check([h[0] for h in observed_orders["S4 (non-doubling)"]] == [4, 5, 7, 11, 19, 35],
          "S4 non-doubling sequence 4,5,7,11,19,35")
    # S5a (2-cycle): component 1 stalls 4 -> 4; S5b-3: 8 -> 8 -> 8; S5b-4: 16 -> 16 -> 16 -> 16
    check([h[0] for h in observed_orders["S5a (2-cycle stall)"][:4]] == [1, 4, 4, 10],
          "S5a 1-step stall [1, 4, 4, 10]")
    check([h[0] for h in observed_orders["S5b-3 (3-cycle stall)"][:5]] == [1, 8, 8, 8, 22],
          "S5b-3 2-step stall [1, 8, 8, 8, 22] (jump = 3*2^3 - 2)")
    check([h[0] for h in observed_orders["S5b-4 (4-cycle stall)"][:6]] == [1, 16, 16, 16, 16, 46],
          "S5b-4 3-step stall [1, 16, 16, 16, 16, 46] (jump = 3*2^4 - 2)")
    # Global minimum doubles faithfully on all cycles: 1, 2, 4, 8, 16, 32
    for cyc in ("S5a (2-cycle stall)", "S5b-3 (3-cycle stall)", "S5b-4 (4-cycle stall)"):
        check([min(h) for h in observed_orders[cyc]] == [1, 2, 4, 8, 16, 32],
              f"{cyc}: global min doubles 1,2,4,8,16,32")

    # Minimal-discrepancy molecular splitting in exact Burnside rings:
    # (a) S6 (Y1 = X + Y2 + Y1^2, Y2 = E2(Y1)) at k = 1, minimal degree 2: X^2/1 + X^2/S_2
    N6 = 6
    A6 = fixed_point_mol(H_S6, 2, N6)
    S6_1 = newton_step_mol(H_S6, J_S6, [M.zero(N6), M.zero(N6)], N6)
    disc1 = (A6[0] - S6_1[0]).deg(2)
    orders_deg2 = sorted((M.R.order(cid), mult) for cid, mult in disc1.d.items())
    check(orders_deg2 == [(1, 1), (2, 1)], f"S6 k=1 deg 2 splits into |H|=1 and |H|=2: {orders_deg2}")
    # And at k = 2, minimal degree 4:
    S6_2 = newton_step_mol(H_S6, J_S6, S6_1, N6)
    disc2_ord = (A6[0] - S6_2[0]).order()
    check(disc2_ord == 4, f"S6 k=2 minimal discrepancy degree is 4, got {disc2_ord}")
    disc2 = (A6[0] - S6_2[0]).deg(4)
    check(len(disc2.d) >= 3, f"S6 k=2 deg 4 splits into >=3 distinct molecular species ({len(disc2.d)})")

    # (b) S5a (Y1 = X + E2(Y2), Y2 = E2(Y1)) at k = 3, minimal degree 10:
    # Check unlabelled count of (A1 - S_{<=3,1}) at deg 10 is EXACTLY 2 (U_10 and V_10)!
    A5 = s_fixed_point(lambda B, N: [s_add(s_X(N), s_E2(B[1])), s_E2(B[0])], 2, 12)
    B5 = [s_zero(12), s_zero(12)]
    for _ in range(3):
        B5 = s_newton_step(
            lambda B, N: [s_add(s_X(N), s_E2(B[1])), s_E2(B[0])],
            lambda B, N: [[s_zero(N), B[1]], [B[0], s_zero(N)]],
            B5, 12)
    diff5 = s_sub(A5[0], B5[0])
    check(s_ord(diff5) == 10 and diff5[10] == 2,
          f"S5a k=3 deg 10 has exactly 2 unlabelled minimal discrepancies (U_10, V_10), got {diff5[10]}")
    # Also verify their labelled counts via EGF:
    # U_10 = E2(X * T4) with |Aut(T4)| = 8 -> |Aut(U_10)| = 8^2 * 2 = 128
    # V_10 = E2(X) * E2(T4) -> |Aut(V_10)| = 2 * (8^2 * 2) = 256
    # So labelled count of (A1 - S_{<=3,1}) at deg 10 is 10!/128 + 10!/256 = 28350 + 14175 = 42525!
    def e_E2(a):
        return s_scale(s_mul(a, a), Fraction(1, 2))
    A5_egf = s_fixed_point(lambda B, N: [s_add(s_X(N), e_E2(B[1])), e_E2(B[0])], 2, 12)
    B5_egf = [s_zero(12), s_zero(12)]
    for _ in range(3):
        B5_egf = s_newton_step(
            lambda B, N: [s_add(s_X(N), e_E2(B[1])), e_E2(B[0])],
            lambda B, N: [[s_zero(N), B[1]], [B[0], s_zero(N)]],
            B5_egf, 12)
    lab10 = s_sub(A5_egf[0], B5_egf[0])[10] * math.factorial(10)
    check(lab10 == Fraction(math.factorial(10), 128) + Fraction(math.factorial(10), 256),
          f"S5a k=3 deg 10 labelled count == 10!/128 + 10!/256 = 42525, got {lab10}")


def run_section_6():
    print("--- §6. Sort-elimination / substitution law (commutation vs strict dominance) ---")
    N = 7
    # (a) Exact commutation under Condition (ii): S1 (Y1 = X + Y2, Y2 = E2(Y1)) vs Y1 = X + E2(Y1)
    B_sys = [M.zero(N), M.zero(N)]
    B_red = M.zero(N)
    for k in range(1, 5):
        B_sys = newton_step_mol(H_S1, J_S1, B_sys, N)
        # Scalar Newton for Y = X + E2(Y)
        H_red = M.X(N) + M.Ek(B_red, 2)
        B_red = B_red + M.L(B_red) * (H_red - B_red)
        check(B_sys[0] == B_red, f"S1 elimination commutes at k={k} (Burnside deg {N})")

    # (b) Exact commutation under Condition (i) (linear-in-all-sorts aux sort):
    #     Y1 = X + E2(Y1) + Y2, Y2 = X*Y1 + X*Y2  ==>  Y1 = X + E2(Y1) + X*L(X)*Y1
    Nlin = 6
    B_sys = [M.zero(Nlin), M.zero(Nlin)]
    B_red = M.zero(Nlin)
    x = M.X(Nlin)
    xLx = x * M.L(x)
    for k in range(1, 5):
        B_sys = newton_step_mol(H_Slin, J_Slin, B_sys, Nlin)
        H_red = x + M.Ek(B_red, 2) + xLx * B_red
        dH_red = B_red + xLx
        B_red = B_red + M.L(dH_red) * (H_red - B_red)
        check(B_sys[0] == B_red, f"S_lin elimination commutes at k={k} (Burnside deg {Nlin})")

    # (c) Strict dominance (non-commutativity) for acyclic non-recursive aux sort:
    #     Y1 = X + Y2^2, Y2 = X + Y1^2  vs  Y1 = X + (X + Y1^2)^2
    Nac = 6
    x = M.X(Nac)
    H_ac = lambda B, N: [M.X(N) + B[1] * B[1], M.X(N) + B[0] * B[0]]
    J_ac = lambda B, N: [[M.zero(N), B[1].scale(2)], [B[0].scale(2), M.zero(N)]]
    B_sys = [M.zero(Nac), M.zero(Nac)]
    B_red = M.zero(Nac)
    for k in range(1, 4):
        B_sys = newton_step_mol(H_ac, J_ac, B_sys, Nac)
        u = x + B_red * B_red
        H_red = x + u * u
        dH_red = (u * B_red).scale(4)
        B_red = B_red + M.L(dH_red) * (H_red - B_red)
        diff = B_red - B_sys[0]
        check(diff.is_genuine(), f"Acyclic elimination dominance N^{k}(0)_1 <= N_red^{k}(0)")
        if k == 2:
            # At k = 2, Y1^4 (deg 4) is in B_red but NOT in B_sys[0]!
            check(diff.order() == 4 and diff.deg(4) == x * x * x * x,
                  f"Acyclic elimination strictly accelerates at k=2 deg 4 (X^4): diff deg4 = {diff.deg(4).show()}")

    # (d) Binarisation S5a (Y1 = X + E2(Y2), Y2 = E2(Y1)) vs Y1 = X + E2(E2(Y1)) on unlabelled series to deg 20
    Nbin = 20
    B_sys = [s_zero(Nbin), s_zero(Nbin)]
    B_red = s_zero(Nbin)
    H5 = lambda B, N: [s_add(s_X(N), s_E2(B[1])), s_E2(B[0])]
    J5 = lambda B, N: [[s_zero(N), B[1]], [B[0], s_zero(N)]]
    A_red = s_fixed_point(lambda B, N: [s_add(s_X(N), s_E2(s_E2(B[0])))], 1, Nbin)[0]
    for k in range(1, 4):
        B_sys = s_newton_step(H5, J5, B_sys, Nbin)
        # d/dY E2(E2(Y)) = E2(Y) * Y
        H_r = s_add(s_X(Nbin), s_E2(s_E2(B_red)))
        dH_r = s_mul(s_E2(B_red), B_red)
        # L(dH_r)
        L_dH = smat_star([[dH_r]], Nbin)[0][0]
        B_red = s_add(B_red, s_mul(L_dH, s_sub(H_r, B_red)))
        diff = s_sub(B_red, B_sys[0])
        check(all(c >= 0 for c in diff), f"Binarisation dominance at k={k}")
        if k == 2:
            o_sys = s_ord(s_sub(A_red, B_sys[0]))
            o_red = s_ord(s_sub(A_red, B_red))
            check(o_sys == 4 and o_red == 10,
                  f"Binarisation slows k=2 discrepancy order from {o_red} down to {o_sys}")


def run_section_7():
    print("--- §7. Sharp Cross-Sort Heredity Counterexample (Burnside ring + closed form + cycle index) ---")
    N = 7
    x = M.X(N)
    C = x * M.Ek(x, 2)  # 3-vertex cherry X^3/S_2; vacuously self-hereditary in S3!

    # 1. S3 (bipartite rooted trees, J0 = 0, no self-loops) with B = (C, 0)
    NB = newton_step_mol(H_S3, J_S3, [C, M.zero(N)], N)
    check(NB[0].is_genuine(), "S3 N(C,0)_1 genuine through deg 7")
    check(not NB[1].is_genuine(), "S3 N(C,0)_2 strictly virtual at deg 7")
    # Verify exact closed form at degree 7: X*E2(C) - X*C^2 + 2*X^4*C + X^7
    x4 = x * x * x * x
    x7 = x4 * x * x * x
    expected_deg7 = x * M.Ek(C, 2) - x * C * C + (x4 * C).scale(2) + x7
    check(NB[1].deg(7) == expected_deg7, "S3 [N(C,0)_2]_7 == X*E2(C) - X*C^2 + 2*X^4*C + X^7")
    neg_mols = [(M.R.degree(k), M.R.order(k), v) for k, v in NB[1].d.items() if v < 0]
    check(neg_mols == [(7, 4, -1)], f"S3 unique negative molecule deg=7, |H|=4, mult=-1: {neg_mols}")
    Z2 = NB[1].cycle_index()
    check(Z2[(2, 2, 1, 1, 1)] == Fraction(-1, 8),
          f"S3 Z_{{N(C,0)_2}}[x1^3 x2^2] == -1/8, got {Z2[(2, 2, 1, 1, 1)]}")

    # 2. Nilpotent J0 != 0 variant S3n (Y1 = X + Y2, Y2 = X*E(Y1)) with B = (C, 0)
    NBn = newton_step_mol(H_S3n, J_S3n, [C, M.zero(N)], N)
    check(not NBn[0].is_genuine() and not NBn[1].is_genuine(),
          "S3n (nilpotent J0) N(C,0) strictly virtual in BOTH components at deg 7")
    for idx in (0, 1):
        Zn = NBn[idx].cycle_index()
        check(Zn[(2, 2, 1, 1, 1)] == Fraction(-1, 8),
              f"S3n Z_{{N(C,0)_{idx+1}}}[x1^3 x2^2] == -1/8")


def run_section_8():
    print("--- §8. Virtual-species global quadratic doubling under nilpotent J0 ---")
    N = 7
    x = M.X(N)
    # S1 (d = 2) from virtual starts
    A1 = fixed_point_mol(H_S1, 2, N)
    starts_S1 = [
        [x + M.Ek(x, 2), -x * x],
        [x - x * x, M.Ek(x, 2)],
        [x + M.Ek(x, 2), M.zero(N)],
    ]
    for Y0 in starts_S1:
        m0 = min(o for o in [(A1[i] - Y0[i]).order() for i in range(2)] if o is not None)
        Y1 = newton_step_mol(H_S1, J_S1, Y0, N)
        ords1 = [(A1[i] - Y1[i]).order() for i in range(2)]
        m1 = min((o if o is not None else N + 1) for o in ords1)
        check(m1 >= 2 * m0, f"S1 virtual doubling: m0={m0}, m1={m1} >= {2*m0}")

    # S2 (d = 3) from virtual starts
    N2 = 6
    x2 = M.X(N2)
    A2 = fixed_point_mol(H_S2, 3, N2)
    starts_S2 = [
        [x2 - x2 * x2, x2 + M.Ek(x2, 2), x2],
        [x2 + x2 * x2, x2, x2 - x2 * x2],
    ]
    for Y0 in starts_S2:
        m0 = min(o for o in [(A2[i] - Y0[i]).order() for i in range(3)] if o is not None)
        Y1 = newton_step_mol(H_S2, J_S2, Y0, N2)
        ords1 = [(A2[i] - Y1[i]).order() for i in range(3)]
        m1 = min((o if o is not None else N2 + 1) for o in ords1)
        check(m1 >= 2 * m0, f"S2 (d=3) virtual doubling: m0={m0}, m1={m1} >= {2*m0}")


def run_section_9():
    print("--- §9. Cycle-index partial linearisation vs full Frechet Newton ---")
    N = 6
    # System S1: Phi1(z1, z2) = x1 + z2 - z1 = 0, Phi2(z1, z2) = (z1^2 + z1(x2,...))/2 - z2 = 0
    # 1) Species partial linearisation (linearises ONLY in y_{j,1}):
    def zH_S1(Z):
        return [z_add(z_X(), Z[1]), z_E2(Z[0], N)]
    def zJ_S1(Z):
        return [[{}, z_one()], [Z[0], {}]]
    Z_part = [{}, {}]
    A1_mol = fixed_point_mol(H_S1, 2, N)
    B1_mol = [M.zero(N), M.zero(N)]
    for k in range(1, 4):
        B1_mol = newton_step_mol(H_S1, J_S1, B1_mol, N)
        HZ = zH_S1(Z_part)
        dZ = [z_sub(HZ[i], Z_part[i]) for i in range(2)]
        Js = z_mat_star(zJ_S1(Z_part), N)
        corr = [z_add(z_mul(Js[i][0], dZ[0], N), z_mul(Js[i][1], dZ[1], N)) for i in range(2)]
        Z_part = [z_add(Z_part[i], corr[i]) for i in range(2)]
        for i in range(2):
            check(Z_part[i] == B1_mol[i].cycle_index(),
                  f"S1 k={k}: partial-linearisation Z_{i+1} == Z_{{S_<={k},{i+1}}}")

    # 2) Full Frechet Newton on S1 cycle-index equation starting from Z_1 = (x1, 0):
    # At Z = (z1, z2), full Frechet derivative D Phi_2 (dz1, dz2) = z1*dz1 + (1/2)*dz1(x2,...) - dz2,
    # and D Phi_1 (dz1, dz2) = dz2 - dz1.
    # Setting D Phi (dz1, dz2) = -Phi(z1, z2) gives dz1 = dz2 + (x1 + z2 - z1),
    # and for z = (x1, 0): Phi(x1, 0) = (0, (x1^2 + x2)/2), so dz1 = dz2,
    # and (1 - x1)*dz1 - (1/2)*dz1(x2,...) = (x1^2 + x2)/2 !
    # Solve (I - T) dz1 = rhs iteratively (T(f) = x1*f + (1/2)*f(x2,...), strictly degree-increasing!)
    rhs = z_E2(z_X(), N)  # (x1^2 + x2)/2
    dz1 = {}
    for _ in range(N + 2):
        dz1 = z_add(rhs, z_add(z_mul(z_X(), dz1, N), z_scale(z_plethysm_power(dz1, 2, N), Fraction(1, 2))))
    Z_full_2_1 = z_add(z_X(), dz1)
    # Compare with partial linearisation Z_part after k = 2 (which is S_{<=2,1}):
    B1_2 = newton_step_mol(H_S1, J_S1, newton_step_mol(H_S1, J_S1, [M.zero(N), M.zero(N)], N), N)
    Z_S2_1 = B1_2[0].cycle_index()
    # Notice full Frechet Newton ALREADY includes (1/2)*((x2^2 + x4)/2) = x2^2/4 + x4/4 at deg 4!
    diff_full = z_sub(Z_full_2_1, Z_S2_1)
    check(diff_full.get((4,)) == Fraction(1, 4) and diff_full.get((2, 2)) == Fraction(1, 4),
          f"S1 full Frechet Newton differs from Z_{{S_<=2}} at deg 4 by (x2^2+x4)/4: {diff_full}")
    # Even better: check full Frechet Newton OVERSHOOTS A1 at deg 4?! Let's check Z_{A1} - Z_full_2_1!
    Z_A1 = A1_mol[0].cycle_index()
    # Note: at deg 4, A1 has 2 unlabelled binary trees: ((a,b),(c,d)) [sym 8] and (a,(b,(c,d))) [sym 2].
    # S_{<=2} has ONLY (a,(b,(c,d))) [Z = (x1^4 + x1^2 x2)/2].
    # ((a,b),(c,d)) has Z = (x1^4 + 2 x1^2 x2 + 3 x2^2 + 2 x4)/8.
    # Full Frechet Newton has extra x2^2/4 + x4/4 = (2 x2^2 + 2 x4)/8, while true missing is (x1^4+2x1^2x2+3x2^2+2x4)/8!
    # So Z_full_2_1 != Z_{S_<=2} AND Z_full_2_1 != Z_{A1} at deg 4!
    check(Z_full_2_1 != Z_S2_1 and Z_full_2_1 != Z_A1,
          "S1 full Frechet Newton iterate k=2 is neither Z_{S_<=2} nor Z_{A1}")
    # Check whether Z_full_2_1 at deg 4 is even the cycle index of ANY genuine species!
    # At deg 4, Z_full_2_1 = Z_{S_<=2} + (x2^2 + x4)/4.
    # Notice: for ANY genuine species F of deg 4, Z_F = sum m_H Z_{X^4/H}, and every Z_{X^4/H} has
    # coeff(x1^4) = 1/|H| >= coeff(x4) (actually sum over all cycle types of coeff = 1, and coeff(x1^4) = 1/|H|
    # while for each element g of cycle type (4), g^2 has type (2,2), g^0 has type (1,1,1,1),
    # and the number of fixed points of (1234) is <= number of fixed points of id!).
    # Wait: in Z_full_2_1 at deg 4:
    # coeff(x1^4) = 1/2 -> |F[4]| = 4! * (1/2) = 12 (so Fix(id) = 12).
    # coeff(x4) = 1/4 -> Fix(4-cycle) = z_(4) * (1/4) = 4 * (1/4) = 1.
    # coeff(x2^2) = 1/4 -> Fix((2,2)) = z_(2,2) * (1/4) = 8 * (1/4) = 2.
    # coeff(x1^2 x2) = 1/2 -> Fix((2,1,1)) = z_(2,1,1) * (1/2) = 4 * (1/2) = 2.
    # Wait: check Burnside marks! Is Fix = (12, 2, 2, 0, 1) a nonnegative combination of S_4-orbits?
    # Let's check exact Burnside-ring invertibility for S_4!
    # An element of order 4 has Fix(4-cycle) = 1 -> must contain an orbit X^4/H with a 4-cycle in H!
    # The ONLY subgroups of S_4 containing a 4-cycle are C_4 (|H|=4, Fix(id)=6), D_4 (|H|=8, Fix(id)=3), S_4 (|H|=24, Fix(id)=1)!
    # Check Fix(4-cycle) on each:
    #   S_4/C_4: Fix(4-cycle) = 2 (two cosets? Wait: N_{S_4}(C_4) = D_4 of size 8, so |N/H| = 2 -> Fix = 2!)
    #   S_4/D_4: Fix(4-cycle) = 1 (N(D_4) = D_4 -> Fix = 1! And Fix(2,2) = 3! Fix(2,1,1) = 1! Fix(id) = 3!)
    #   S_4/S_4: Fix(4-cycle) = 1, Fix(2,2) = 1, Fix(2,1,1) = 1, Fix(3,1) = 1 (but here Fix(3,1) = 0!)
    # WAIT A SECOND!!
    # Look at Fix(3,1) = 0 -> NO orbit can have H = A_4 or S_4 (both contain 3-cycles, so Fix(3,1) >= 1)!
    # So the ONLY subgroup of S_4 containing a 4-cycle without a 3-cycle are C_4 and D_4!
    # On S_4/C_4: Fix(4-cycle) = 2 > 1! So C_4 CANNOT appear with positive multiplicity!
    # On S_4/D_4: Fix(4-cycle) = 1, AND Fix(2,2) = 3 > 2!!
    # THEREFORE NO NONNEGATIVE COMBINATION OF S_4-ORBITS HAS THESE FIXED-POINT COUNTS!!
    # Z_full_2_1 IS PROVED NOT TO BE THE CYCLE INDEX OF ANY GENUINE SPECIES!!
    deg4 = {ct: c for ct, c in Z_full_2_1.items() if sum(ct) == 4}
    check(deg4 == {(1, 1, 1, 1): Fraction(1, 2), (2, 1, 1): Fraction(1, 2),
                   (2, 2): Fraction(1, 4), (4,): Fraction(1, 4)},
          f"S1 full Frechet Newton deg-4 Z is exact: {deg4}")
    # Verify programmatically over ALL 11 conjugacy classes of subgroups of S_4 that Fix(3,1)=0 & Fix(4)=1 => Fix(2,2) >= 3!
    # Enumerate all subgroups of S_4 up to conjugacy:
    s4_perms = M.R.perms(4)
    # Generate all subgroups of S_4 via closure of <=2 generators (every subgroup of S_4 is <=2-generated)
    s4_cids = set()
    for g in s4_perms:
        s4_cids.add(M.R.classify(4, [g]))
        for h in s4_perms:
            s4_cids.add(M.R.classify(4, [g, h]))
    check(len(s4_cids) == 11, f"All 11 subgroup conjugacy classes of S_4 found ({len(s4_cids)})")
    # For each class with Z[(3,1)] == 0 and Z[(4,)] > 0, check z_(2,2)*Z[(2,2)] >= 3 * z_(4)*Z[(4,)]
    # Equivalently, check Z[(2,2)] / Z[(4,)] >= 3/2 (since z_(2,2)=8, z_(4)=4 -> Fix(2,2)/Fix(4) = 2*Z[(2,2)]/Z[(4,)])!
    # Wait: for C_4, Z = (x1^4 + x2^2 + 2 x4)/4 -> Fix(4)=2, Fix(2,2)=2 -> Fix(2,2) >= Fix(4), and Fix(4)=2 > 1!
    # For D_4, Z = (x1^4 + 2 x1^2 x2 + 3 x2^2 + 2 x4)/8 -> Fix(4)=1, Fix(2,2)=3 > 2!
    valid_with_4cycle = []
    for cid in s4_cids:
        zc = M.R.cycle_index(cid)
        if zc.get((3, 1), 0) == 0 and zc.get((4,), 0) > 0:
            fix4 = int(4 * zc[(4,)])
            fix22 = int(8 * zc.get((2, 2), 0))
            valid_with_4cycle.append((M.R.order(cid), fix4, fix22))
    # Stronger result: for EVERY conjugacy class [H] <= S_4, Fix(2,2) == Fix(4) (mod 2)
    # because g = (1234) acts as an involution on Fix(g^2) with fixed-point set Fix(g).
    # Yet for Z_full_2_1 at deg 4, Fix(2,2) = 8*(1/4) = 2 (even) while Fix(4) = 4*(1/4) = 1 (odd)!
    # Hence Z_full_2_1 is NOT the cycle index of ANY species, not even a VIRTUAL species!
    for cid in s4_cids:
        zc = M.R.cycle_index(cid)
        fix4 = int(4 * zc.get((4,), 0))
        fix22 = int(8 * zc.get((2, 2), 0))
        check((fix22 - fix4) % 2 == 0, f"S_4 class {cid}: Fix(2,2) == Fix(4) mod 2")
    fix22_full = int(8 * deg4[(2, 2)])
    fix4_full = int(4 * deg4[(4,)])
    check(fix22_full == 2 and fix4_full == 1 and (fix22_full - fix4_full) % 2 == 1,
          "Z_full_2_1 violates Fix(2,2) == Fix(4) (mod 2): not even a virtual species cycle index")
    # Every valid class has either fix4 > 1 (cannot take >= 1 copy since total fix4 = 1) or fix22 > 2 (cannot take >= 1 copy since total fix22 = 2)!
    check(all(fix4 > 1 or fix22 > 2 for _, fix4, fix22 in valid_with_4cycle) and len(valid_with_4cycle) == 2,
          f"No S_4-set has Z_full_2_1 at deg 4! Only 4-cycle classes with Fix(3,1)=0: {valid_with_4cycle}")


def main():
    t0 = time.time()
    run_section_1()
    run_section_2_and_3()
    run_section_4_and_5()
    run_section_6()
    run_section_7()
    run_section_8()
    run_section_9()
    dt = time.time() - t0
    print(f"\nALL DONE: {CHECKS} checks, {FAILS} failures ({dt:.2f}s)")


if __name__ == "__main__":
    main()
