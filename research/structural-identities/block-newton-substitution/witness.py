"""Executable witness for block Newton iteration, ordered-block Strahler
complexity, SCC dominance, substitution/elimination dominance, and cross-sort
non-heredity counterexamples on systems of implicit species.

Composes with research/computational-realisation/molecular-newton/molalg.py
for exact Burnside-ring (molecular virtual species) arithmetic, and extends it
with matrix Kleene star (I - J)^(-1) supporting nilpotent nonzero J_0.

Run: python3 research/structural-identities/block-newton-substitution/witness.py
Standard library only.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
import os
import sys
import time

# Reuse exact Burnside-ring algebra from the integrated molecular-algebra realisation.
_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(_REPO_ROOT, "research", "computational-realisation", "molecular-newton"))
import molalg as M  # noqa: E402

CHECKS = 0
FAILURES = 0


def check(cond, msg):
    global CHECKS, FAILURES
    CHECKS += 1
    if not cond:
        FAILURES += 1
        print(f"FAIL: {msg}")


# =============================================================================
# 1. Exact Burnside-ring matrix algebra with nilpotent nonzero J_0
# =============================================================================

def mat_zero(rows, cols, N):
    return [[M.zero(N) for _ in range(cols)] for _ in range(rows)]


def mat_eye(p, N):
    return [[M.one(N) if i == j else M.zero(N) for j in range(p)] for i in range(p)]


def mat_add(A, B, N):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_sub(A, B, N):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_mul(A, B, N):
    r, m, c = len(A), len(B), len(B[0])
    out = mat_zero(r, c, N)
    for i in range(r):
        for k in range(m):
            if not A[i][k].d:
                continue
            for j in range(c):
                if not B[k][j].d:
                    continue
                out[i][j] = out[i][j] + A[i][k] * B[k][j]
    return out


def mat_vec(A, v, N):
    r, c = len(A), len(A[0])
    out = [M.zero(N) for _ in range(r)]
    for i in range(r):
        for j in range(c):
            if A[i][j].d and v[j].d:
                out[i] = out[i] + A[i][j] * v[j]
    return out


def mat_eq(A, B):
    return len(A) == len(B) and len(A[0]) == len(B[0]) and all(
        A[i][j] == B[i][j] for i in range(len(A)) for j in range(len(A[0]))
    )


def check_nilpotent_J0(J):
    p = len(J)
    J0 = [[J[i][j].const() for j in range(p)] for i in range(p)]
    P0 = [[1 if i == j else 0 for j in range(p)] for i in range(p)]
    for _ in range(p):
        P0 = [[sum(P0[i][k] * J0[k][j] for k in range(p)) for j in range(p)] for i in range(p)]
    return all(P0[i][j] == 0 for i in range(p) for j in range(p))


def mat_star(J, N):
    """Exact Burnside-ring Kleene star (I - J)^(-1) = sum_{r >= 0} J^r,
    requiring the constant matrix J_0 to be nilpotent."""
    p = len(J)
    if p == 0:
        return []
    assert check_nilpotent_J0(J), "J_0 is not nilpotent"
    res = mat_eye(p, N)
    cur = mat_eye(p, N)
    for _ in range(p * (N + 1)):
        cur = mat_mul(cur, J, N)
        if all(not cur[i][j].d for i in range(p) for j in range(p)):
            break
        res = mat_add(res, cur, N)
    return res


def newton_block_mol(H_fn, J_fn, B, block, N):
    """Block Newton step N_P(B) in exact Burnside rings for block P."""
    m = len(B)
    P = list(block)
    p = len(P)
    H = H_fn(B, N)
    J = J_fn(B, N)
    J_PP = [[J[P[i]][P[j]] for j in range(p)] for i in range(p)]
    Delta_P = [H[i] - B[i] for i in P]
    star = mat_star(J_PP, N)
    inc = mat_vec(star, Delta_P, N)
    out = list(B)
    for idx, i in enumerate(P):
        out[i] = B[i] + inc[idx]
    return out


def newton_partition_mol(H_fn, J_fn, B, partition, N):
    """One sweep N_P = N_{P_r} o ... o N_{P_1} in exact Burnside rings."""
    cur = list(B)
    for blk in partition:
        cur = newton_block_mol(H_fn, J_fn, cur, blk, N)
    return cur


def solve_fixed_point_mol(H_fn, m, N):
    """Solve Y = H(X, Y) in exact Burnside rings by fixed-point iteration."""
    cur = [M.zero(N) for _ in range(m)]
    for _ in range(m * (N + 2)):
        nxt = H_fn(cur, N)
        if all(nxt[i] == cur[i] for i in range(m)):
            return cur
        cur = nxt
    raise RuntimeError("Fixed-point iteration did not stabilise")


# =============================================================================
# 2. Labelled multisort H-trees, transport, orbits, block-spine & st_P
# =============================================================================
# A labelled multisort tree is a canonical hashable tuple:
#   (sort, tag, x_labels_tuple, children_tuple)
# where:
#   - sort: int in {0, ..., m-1}
#   - tag: str identifying the summand/constructor within H_{sort}
#   - x_labels_tuple: tuple of int labels (sorted if unordered, ordered if ordered;
#     here every X-node carries at most 1 X-label so it is () or (u,))
#   - children_tuple:
#       for unordered child sets (E, E_2): sorted tuple of child trees
#       for ordered/distinguished slots (unary, product): tuple of child trees

def tree_sort(t):
    return t[0]


def tree_children(t):
    return t[3]


def tree_relabel(t, perm):
    """Transport a labelled tree along bijection perm (dict or sequence)."""
    s, tag, x_lbls, ch = t
    new_x = tuple(perm[u] for u in x_lbls)
    new_ch = tuple(tree_relabel(c, perm) for c in ch)
    if tag in ("E", "E2", "E2_other"):
        new_ch = tuple(sorted(new_ch))
    return (s, tag, new_x, new_ch)


def strahler_combine(vals):
    if not vals:
        return 1
    mx = max(vals)
    return mx + 1 if vals.count(mx) >= 2 else mx


def st_partition(t, block_of):
    """Exact ordered-block Strahler number st_P(t)."""
    a = block_of[tree_sort(t)]
    ch = tree_children(t)
    if not ch:
        return 1
    m_lt = 0
    m_gt = 0
    same_vals = []
    for c in ch:
        v = st_partition(c, block_of)
        b = block_of[tree_sort(c)]
        if b < a:
            if v > m_lt:
                m_lt = v
        elif b > a:
            if v + 1 > m_gt:
                m_gt = v + 1
        else:
            same_vals.append(v)
    m_eq = strahler_combine(same_vals) if same_vals else 0
    return max(1, m_lt, m_gt, m_eq)


def st_sim(t, m):
    return st_partition(t, [0] * m)


def tree_height(t):
    ch = tree_children(t)
    return 1 if not ch else 1 + max(tree_height(c) for c in ch)


def is_jointly_hereditary(B_sets):
    """Check that for every t in B_sets[i], every child c of sort j lies in B_sets[j]."""
    for s_set in B_sets:
        for t in s_set:
            for c in tree_children(t):
                if c not in B_sets[tree_sort(c)]:
                    return False
    return True


def orbits_to_mol(trees, n, N):
    """Exact Burnside-ring decomposition of an S_n-set of labelled trees on 0..n-1."""
    if n == 0:
        return M.one(N).scale(len(trees)) if trees else M.zero(N)
    if not trees:
        return M.zero(N)
    tree_set = set(trees)
    seen = set()
    perms_n = M.R.perms(n)
    counts = Counter()
    for t in trees:
        if t in seen:
            continue
        orb = set()
        stab = []
        for g in perms_n:
            gt = tree_relabel(t, g)
            orb.add(gt)
            if gt == t:
                stab.append(g)
        assert orb.issubset(tree_set), "Set of trees not closed under S_n transport!"
        seen |= orb
        cid = M.R.classify(n, stab)
        counts[cid] += 1
    return M.V(dict(counts), N)


# Explicit forward and inverse block-spine maps (Theorem 1).
# A one-hole context c is (sort, tag, x_labels, side_children_with_hole_pos):
#   for unordered tags ("E", "E2", "E2_other"): ("UNORD", sort, tag, x_lbls, sorted_side_children)
#   for ordered/slot tags: ("ORD", sort, tag, x_lbls, side_children_with_None_at_hole)

def make_context(t, hole_idx):
    s, tag, x_lbls, ch = t
    if tag in ("E", "E2", "E2_other"):
        sides = tuple(sorted(ch[:hole_idx] + ch[hole_idx + 1:]))
        return ("UNORD", s, tag, x_lbls, sides)
    else:
        sides = ch[:hole_idx] + (None,) + ch[hole_idx + 1:]
        return ("ORD", s, tag, x_lbls, sides)


def fill_context(ctx, sub):
    kind, s, tag, x_lbls, sides = ctx
    if kind == "UNORD":
        ch = tuple(sorted(sides + (sub,)))
    else:
        idx = sides.index(None)
        ch = sides[:idx] + (sub,) + sides[idx + 1:]
    return (s, tag, x_lbls, ch)


def ctx_relabel(ctx, perm):
    kind, s, tag, x_lbls, sides = ctx
    new_x = tuple(perm[u] for u in x_lbls)
    if kind == "UNORD":
        new_sides = tuple(sorted(tree_relabel(c, perm) for c in sides))
    else:
        new_sides = tuple(None if c is None else tree_relabel(c, perm) for c in sides)
    return (kind, s, tag, new_x, new_sides)


def forward_block_spine(t, B_sets, P_set):
    """Forward map D_P -> (I - J_PP(B))^* (Delta_P(B) + Q_P(B)).
    Returns (spine_tuple_of_contexts, terminal_tree, kind_str in {'Delta', 'Q'})."""
    assert tree_sort(t) in P_set and t not in B_sets[tree_sort(t)]
    spine = []
    cur = t
    while True:
        ch = tree_children(cur)
        out_indices = [idx for idx, c in enumerate(ch) if c not in B_sets[tree_sort(c)]]
        if len(out_indices) == 0:
            return (tuple(spine), cur, "Delta")
        if len(out_indices) == 1 and tree_sort(ch[out_indices[0]]) in P_set:
            idx = out_indices[0]
            spine.append(make_context(cur, idx))
            cur = ch[idx]
        else:
            return (tuple(spine), cur, "Q")


def inverse_block_spine(spine, terminal):
    """Inverse map: refill contexts from bottom to top."""
    cur = terminal
    for ctx in reversed(spine):
        cur = fill_context(ctx, cur)
    return cur


# Generic subset-partition helpers for brute-force labelled tree generation.
def set_partitions_of_size(U, k):
    """Yield all unordered partitions of tuple U into k nonempty sorted blocks."""
    if k == 0:
        if not U:
            yield ()
        return
    if len(U) < k:
        return
    first = U[0]
    rest = U[1:]
    # Choose subset of rest to join first
    for r in range(len(rest) - (k - 1) + 1):
        for grp in combinations(rest, r):
            blk = (first,) + grp
            rem = tuple(u for u in rest if u not in grp)
            for tail in set_partitions_of_size(rem, k - 1):
                yield (blk,) + tail


def set_partitions(U):
    """Yield all unordered partitions of U into >= 0 nonempty blocks."""
    if not U:
        yield ()
        return
    for k in range(1, len(U) + 1):
        yield from set_partitions_of_size(U, k)


def ordered_splits_nonempty(U):
    """Yield all pairs (U1, U2) of nonempty disjoint sorted tuples partitioning U."""
    n = len(U)
    for r in range(1, n):
        for U1 in combinations(U, r):
            s1 = set(U1)
            U2 = tuple(u for u in U if u not in s1)
            yield (U1, U2)


# Brute-force generators for our concrete multisort systems.
def gen_system_N1(max_n):
    """N1: Y0 = X + Y1 + E2(Y0), Y1 = X * E(Y0). Nilpotent J_0 = [[0, 1], [0, 0]]."""
    # memo[(sort, U)] = list of trees
    memo = {}
    for n in range(1, max_n + 1):
        for U in combinations(range(max_n), n):
            # First compute Y1[U] = X * E(Y0)[U] (only uses Y0 of size < n!)
            t1 = []
            for u in U:
                rem = tuple(v for v in U if v != u)
                for part in set_partitions(rem):
                    for combo in product(*(memo[(0, blk)] for blk in part)):
                        t1.append((1, "E", (u,), tuple(sorted(combo))))
            memo[(1, U)] = t1
            # Then compute Y0[U] = X + Y1 + E2(Y0) (uses Y1[U] via J_0 edge and Y0 of size < n)
            t0 = []
            if n == 1:
                t0.append((0, "X", U, ()))
            for c in t1:
                t0.append((0, "J0", (), (c,)))
            for blk1, blk2 in set_partitions_of_size(U, 2):
                for c1 in memo[(0, blk1)]:
                    for c2 in memo[(0, blk2)]:
                        t0.append((0, "E2", (), tuple(sorted((c1, c2)))))
            memo[(0, U)] = t0
    return memo


def gen_system_N2(max_n):
    """N2 (3-sort, J_0^2 != 0, J_0^3 = 0):
    Y0 = X + Y1,  Y1 = Y2 + E2(Y0),  Y2 = X * E(Y0)."""
    memo = {}
    for n in range(1, max_n + 1):
        for U in combinations(range(max_n), n):
            # Y2 = X * E(Y0)
            t2 = []
            for u in U:
                rem = tuple(v for v in U if v != u)
                for part in set_partitions(rem):
                    for combo in product(*(memo[(0, blk)] for blk in part)):
                        t2.append((2, "E", (u,), tuple(sorted(combo))))
            memo[(2, U)] = t2
            # Y1 = Y2 + E2(Y0)
            t1 = [(1, "J0_12", (), (c,)) for c in t2]
            for blk1, blk2 in set_partitions_of_size(U, 2):
                for c1 in memo[(0, blk1)]:
                    for c2 in memo[(0, blk2)]:
                        t1.append((1, "E2", (), tuple(sorted((c1, c2)))))
            memo[(1, U)] = t1
            # Y0 = X + Y1
            t0 = []
            if n == 1:
                t0.append((0, "X", U, ()))
            for c in t1:
                t0.append((0, "J0_01", (), (c,)))
            memo[(0, U)] = t0
    return memo


def gen_system_C1(max_n):
    """C1 (2-SCC cascade): Y0 = X + E2(Y0) + E2(Y1),  Y1 = X * E(Y1)."""
    memo = {}
    for n in range(1, max_n + 1):
        for U in combinations(range(max_n), n):
            # Y1 = X * E(Y1)
            t1 = []
            for u in U:
                rem = tuple(v for v in U if v != u)
                for part in set_partitions(rem):
                    for combo in product(*(memo[(1, blk)] for blk in part)):
                        t1.append((1, "E", (u,), tuple(sorted(combo))))
            memo[(1, U)] = t1
            # Y0 = X + E2(Y0) + E2(Y1)
            t0 = []
            if n == 1:
                t0.append((0, "X", U, ()))
            for blk1, blk2 in set_partitions_of_size(U, 2):
                for c1 in memo[(0, blk1)]:
                    for c2 in memo[(0, blk2)]:
                        t0.append((0, "E2", (), tuple(sorted((c1, c2)))))
                for c1 in memo[(1, blk1)]:
                    for c2 in memo[(1, blk2)]:
                        t0.append((0, "E2_other", (), tuple(sorted((c1, c2)))))
            memo[(0, U)] = t0
    return memo


def gen_system_A1(max_n):
    """A1 (alternating nonlinear 2-cycle): Y0 = X + E2(Y1), Y1 = E2(Y0)."""
    memo = {}
    for n in range(1, max_n + 1):
        for U in combinations(range(max_n), n):
            t1 = []
            for blk1, blk2 in set_partitions_of_size(U, 2):
                for c1 in memo[(0, blk1)]:
                    for c2 in memo[(0, blk2)]:
                        t1.append((1, "E2", (), tuple(sorted((c1, c2)))))
            memo[(1, U)] = t1
            t0 = []
            if n == 1:
                t0.append((0, "X", U, ()))
            for blk1, blk2 in set_partitions_of_size(U, 2):
                for c1 in memo[(1, blk1)]:
                    for c2 in memo[(1, blk2)]:
                        t0.append((0, "E2", (), tuple(sorted((c1, c2)))))
            memo[(0, U)] = t0
    return memo


# =============================================================================
# 3. Exact formal power series (exponential / labelled counts) to high degree
# =============================================================================

def poly_add(a, b, D):
    return [a[i] + b[i] for i in range(D + 1)]


def poly_sub(a, b, D):
    return [a[i] - b[i] for i in range(D + 1)]


def poly_mul(a, b, D):
    out = [Fraction(0)] * (D + 1)
    for i in range(D + 1):
        if not a[i]:
            continue
        ai = a[i]
        for j in range(D + 1 - i):
            if b[j]:
                out[i + j] += ai * b[j]
    return out


def poly_zero(D):
    return [Fraction(0)] * (D + 1)


def poly_one(D):
    r = poly_zero(D)
    r[0] = Fraction(1)
    return r


def poly_x(D):
    r = poly_zero(D)
    if D >= 1:
        r[1] = Fraction(1)
    return r


def poly_e2(a, D):
    sq = poly_mul(a, a, D)
    return [c / 2 for c in sq]


def poly_order(a):
    for i, c in enumerate(a):
        if c != 0:
            return i
    return None


def poly_mat_star(J, D):
    p = len(J)
    # Check J0 nilpotent
    J0 = [[J[i][j][0] for j in range(p)] for i in range(p)]
    P0 = [[Fraction(1) if i == j else Fraction(0) for j in range(p)] for i in range(p)]
    for _ in range(p):
        P0 = [[sum(P0[i][k] * J0[k][j] for k in range(p)) for j in range(p)] for i in range(p)]
    assert all(P0[i][j] == 0 for i in range(p) for j in range(p))

    def pm_mul(A, B):
        out = [[poly_zero(D) for _ in range(p)] for _ in range(p)]
        for i in range(p):
            for k in range(p):
                if all(c == 0 for c in A[i][k]):
                    continue
                for j in range(p):
                    if all(c == 0 for c in B[k][j]):
                        continue
                    out[i][j] = poly_add(out[i][j], poly_mul(A[i][k], B[k][j], D), D)
        return out

    res = [[poly_one(D) if i == j else poly_zero(D) for j in range(p)] for i in range(p)]
    cur = [[poly_one(D) if i == j else poly_zero(D) for j in range(p)] for i in range(p)]
    for _ in range(p * (D + 1)):
        cur = pm_mul(cur, J)
        if all(all(c == 0 for c in cur[i][j]) for i in range(p) for j in range(p)):
            break
        for i in range(p):
            for j in range(p):
                res[i][j] = poly_add(res[i][j], cur[i][j], D)
    return res


def newton_partition_poly(H_fn, J_fn, B, partition, D):
    cur = [list(b) for b in B]
    for blk in partition:
        P = list(blk)
        p = len(P)
        H = H_fn(cur, D)
        J = J_fn(cur, D)
        J_PP = [[J[P[i]][P[j]] for j in range(p)] for i in range(p)]
        Delta_P = [poly_sub(H[i], cur[i], D) for i in P]
        star = poly_mat_star(J_PP, D)
        for idx, i in enumerate(P):
            acc = poly_zero(D)
            for jdx in range(p):
                acc = poly_add(acc, poly_mul(star[idx][jdx], Delta_P[jdx], D), D)
            cur[i] = poly_add(cur[i], acc, D)
    return cur


# =============================================================================
# Test Suites
# =============================================================================

def run_section_1():
    """§1. Matrix Kleene star with nilpotent nonzero J_0 & Burnside-ring Schur complement."""
    N = 6
    x, o, z = M.X(N), M.one(N), M.zero(N)
    # 2x2 with J_0 = [[0, 1], [0, 0]]: J = [[X, 1 + X^2], [X + E2(X), X]]
    J2 = [[x, o + x * x], [x + M.Ek(x, 2), x]]
    S2 = mat_star(J2, N)
    I_minus_J2 = mat_sub(mat_eye(2, N), J2, N)
    check(mat_eq(mat_mul(I_minus_J2, S2, N), mat_eye(2, N)), "§1: (I-J2)(I-J2)^-1 = I")
    check(mat_eq(mat_mul(S2, I_minus_J2, N), mat_eye(2, N)), "§1: (I-J2)^-1(I-J2) = I")
    # Schur complement on U={0}, V={1}
    star_VV = mat_star([[J2[1][1]]], N)[0][0]
    schur = J2[0][0] + J2[0][1] * star_VV * J2[1][0]
    S_UU = mat_star([[schur]], N)[0][0]
    check(S2[0][0] == S_UU, "§1: 2x2 Schur complement exact in Burnside ring")

    # 3x3 with J_0^2 != 0, J_0^3 = 0: J_0 = [[0,1,0],[0,0,1],[0,0,0]]
    J3 = [
        [z, o + x, z],
        [x, z, o + M.Ek(x, 2)],
        [x * M.E(x), x, z],
    ]
    S3 = mat_star(J3, N)
    I_minus_J3 = mat_sub(mat_eye(3, N), J3, N)
    check(mat_eq(mat_mul(I_minus_J3, S3, N), mat_eye(3, N)), "§1: 3x3 (I-J3)(I-J3)^-1 = I")
    check(mat_eq(mat_mul(S3, I_minus_J3, N), mat_eye(3, N)), "§1: 3x3 (I-J3)^-1(I-J3) = I")
    # Block Schur complement U={0}, V={1,2}
    J_VV = [[J3[1][1], J3[1][2]], [J3[2][1], J3[2][2]]]
    S_VV = mat_star(J_VV, N)
    J_UV = [[J3[0][1], J3[0][2]]]
    J_VU = [[J3[1][0]], [J3[2][0]]]
    schur3 = mat_add([[J3[0][0]]], mat_mul(mat_mul(J_UV, S_VV, N), J_VU, N), N)
    S3_UU = mat_star(schur3, N)
    check(S3[0][0] == S3_UU[0][0], "§1: 3x3 block Schur complement exact in Burnside ring")
    # Verify non-nilpotent J_0 is rejected
    bad_J = [[o, z], [z, z]]
    check(not check_nilpotent_J0(bad_J), "§1: nonzero diagonal J_0 detected as non-nilpotent")
    bad_cycle = [[z, o], [o, z]]
    check(not check_nilpotent_J0(bad_cycle), "§1: 2-cycle J_0 detected as non-nilpotent")


_MEMO_CACHE = {}


def get_memo(name, fn, max_n):
    key = (name, max_n)
    if key not in _MEMO_CACHE:
        _MEMO_CACHE[key] = fn(max_n)
    return _MEMO_CACHE[key]


def run_section_2():
    """§2. Block Spine Decomposition (Theorem 1): forward/inverse, equivariance,
    heredity, monotonicity, and Burnside-ring match on nilpotent-J_0 and cascade systems."""
    # System N1: Y0 = X + Y1 + E2(Y0), Y1 = X*E(Y0)
    def H_N1(B, N):
        x = M.X(N)
        return [x + B[1] + M.Ek(B[0], 2), x * M.E(B[0])]

    def J_N1(B, N):
        x, o, z = M.X(N), M.one(N), M.zero(N)
        return [[B[0], o], [x * M.E(B[0]), z]]

    # System N2 (3-sort, J_0^2 != 0): Y0 = X + Y1, Y1 = Y2 + E2(Y0), Y2 = X*E(Y0)
    def H_N2(B, N):
        x = M.X(N)
        return [x + B[1], B[2] + M.Ek(B[0], 2), x * M.E(B[0])]

    def J_N2(B, N):
        x, o, z = M.X(N), M.one(N), M.zero(N)
        return [
            [z, o, z],
            [B[0], z, o],
            [x * M.E(B[0]), z, z],
        ]

    # System C1: Y0 = X + E2(Y0) + E2(Y1), Y1 = X*E(Y1)
    def H_C1(B, N):
        x = M.X(N)
        return [x + M.Ek(B[0], 2) + M.Ek(B[1], 2), x * M.E(B[1])]

    def J_C1(B, N):
        x, z = M.X(N), M.zero(N)
        return [[B[0], B[1]], [z, x * M.E(B[1])]]

    specs = [
        ("N1", 2, 5, get_memo("N1", gen_system_N1, 5), H_N1, J_N1, [(0,), (1,), (0, 1)]),
        ("N2", 3, 5, get_memo("N2", gen_system_N2, 5), H_N2, J_N2, [(0,), (0, 1), (1, 2), (0, 1, 2)]),
        ("C1", 2, 5, get_memo("C1", gen_system_C1, 5), H_C1, J_C1, [(0,), (1,), (0, 1)]),
    ]

    for sname, m, max_n, memo, H_fn, J_fn, blocks in specs:
        # First verify full solution A matches brute-force orbits degree by degree
        A_mol = solve_fixed_point_mol(H_fn, m, max_n)
        all_trees = [set() for _ in range(m)]
        for i in range(m):
            acc = M.zero(max_n)
            for n in range(1, max_n + 1):
                U = tuple(range(n))
                acc = acc + orbits_to_mol(memo[(i, U)], n, max_n)
                for V_sub in combinations(range(max_n), n):
                    all_trees[i].update(memo[(i, V_sub)])
            check(acc == A_mol[i], f"§2 {sname}: brute-force A_{i} == Burnside-ring A_{i}")

        # Construct hereditary B families: 0, st_sim <= 1, height <= 2
        B_families = [
            ("0", [set() for _ in range(m)]),
            ("S<=1", [{t for t in all_trees[i] if st_sim(t, m) <= 1} for i in range(m)]),
            ("ht<=2", [{t for t in all_trees[i] if tree_height(t) <= 2} for i in range(m)]),
        ]

        # Build Burnside-ring representation of each B
        B_mols = {}
        for bname, B_sets in B_families:
            check(is_jointly_hereditary(B_sets), f"§2 {sname} B={bname}: jointly hereditary")
            bm = []
            for i in range(m):
                acc = M.zero(max_n)
                for n in range(1, max_n + 1):
                    U = tuple(range(n))
                    sub = [t for t in memo[(i, U)] if t in B_sets[i]]
                    acc = acc + orbits_to_mol(sub, n, max_n)
                bm.append(acc)
            B_mols[bname] = bm

        for bname, B_sets in B_families:
            for blk in blocks:
                P_set = set(blk)
                N_sets = [set(B_sets[i]) for i in range(m)]
                # Check forward/inverse & equivariance on EVERY tree in D_P on [n]
                bijective_ok = True
                equiv_ok = True
                for i in blk:
                    for n in range(1, max_n + 1):
                        U = tuple(range(n))
                        gens = []
                        if n >= 2:
                            sw = list(range(n))
                            sw[0], sw[1] = 1, 0
                            gens.append(tuple(sw))
                            cy = tuple((k + 1) % n for k in range(n))
                            gens.append(cy)
                        seen_images = set()
                        for t in memo[(i, U)]:
                            if t in B_sets[i]:
                                continue
                            spine, term, kind = forward_block_spine(t, B_sets, P_set)
                            if (spine, term) in seen_images:
                                bijective_ok = False
                            seen_images.add((spine, term))
                            rebuilt = inverse_block_spine(spine, term)
                            if rebuilt != t:
                                bijective_ok = False
                            if kind == "Delta":
                                N_sets[i].add(t)
                            # Transport equivariance on S_n generators
                            for g in gens:
                                gt = tree_relabel(t, g)
                                g_spine, g_term, g_kind = forward_block_spine(gt, B_sets, P_set)
                                mapped_spine = tuple(ctx_relabel(c, g) for c in spine)
                                mapped_term = tree_relabel(term, g)
                                if (g_spine, g_term, g_kind) != (mapped_spine, mapped_term, kind):
                                    equiv_ok = False
                # Also collect all subset trees for joint heredity check
                N_full = [set(B_sets[i]) for i in range(m)]
                for i in blk:
                    for t in all_trees[i]:
                        if t not in B_sets[i]:
                            _, _, kind = forward_block_spine(t, B_sets, P_set)
                            if kind == "Delta":
                                N_full[i].add(t)
                check(bijective_ok, f"§2 {sname} B={bname} P={blk}: forward/inverse bijection")
                check(equiv_ok, f"§2 {sname} B={bname} P={blk}: S_n transport equivariance")
                check(is_jointly_hereditary(N_full), f"§2 {sname} B={bname} P={blk}: N_P(B) jointly hereditary")

                # Compare Burnside-ring formula with brute-force N_P(B)
                N_mol = newton_block_mol(H_fn, J_fn, B_mols[bname], blk, max_n)
                for i in range(m):
                    acc = M.zero(max_n)
                    for n in range(1, max_n + 1):
                        U = tuple(range(n))
                        sub = [t for t in memo[(i, U)] if t in N_sets[i]]
                        acc = acc + orbits_to_mol(sub, n, max_n)
                    check(acc == N_mol[i], f"§2 {sname} B={bname} P={blk}: Burnside N_P(B)_{i} exact")

        # Monotonicity: 0 <= S<=1 => N_P(0) <= N_P(S<=1)
        for blk in blocks:
            n0 = newton_block_mol(H_fn, J_fn, B_mols["0"], blk, max_n)
            n1 = newton_block_mol(H_fn, J_fn, B_mols["S<=1"], blk, max_n)
            check(all((n1[i] - n0[i]).is_genuine() for i in range(m)),
                  f"§2 {sname} P={blk}: monotonicity N_P(0) <= N_P(S<=1)")


def run_section_3():
    """§3. Ordered-Block Strahler Identification (Theorem 2): N_P^k(0) = S^P_{<=k}."""
    def H_N1(B, N):
        x = M.X(N)
        return [x + B[1] + M.Ek(B[0], 2), x * M.E(B[0])]

    def J_N1(B, N):
        x, o, z = M.X(N), M.one(N), M.zero(N)
        return [[B[0], o], [x * M.E(B[0]), z]]

    def H_N2(B, N):
        x = M.X(N)
        return [x + B[1], B[2] + M.Ek(B[0], 2), x * M.E(B[0])]

    def J_N2(B, N):
        x, o, z = M.X(N), M.one(N), M.zero(N)
        return [[z, o, z], [B[0], z, o], [x * M.E(B[0]), z, z]]

    def H_C1(B, N):
        x = M.X(N)
        return [x + M.Ek(B[0], 2) + M.Ek(B[1], 2), x * M.E(B[1])]

    def J_C1(B, N):
        x, z = M.X(N), M.zero(N)
        return [[B[0], B[1]], [z, x * M.E(B[1])]]

    def H_A1(B, N):
        x = M.X(N)
        return [x + M.Ek(B[1], 2), M.Ek(B[0], 2)]

    def J_A1(B, N):
        z = M.zero(N)
        return [[z, B[1]], [B[0], z]]

    cases = [
        ("N1", 2, 5, get_memo("N1", gen_system_N1, 5), H_N1, J_N1, [((0, 1),), ((0,), (1,)), ((1,), (0,))]),
        ("N2", 3, 5, get_memo("N2", gen_system_N2, 5), H_N2, J_N2, [((0, 1, 2),), ((2,), (1,), (0,)), ((0, 1), (2,))]),
        ("C1", 2, 5, get_memo("C1", gen_system_C1, 5), H_C1, J_C1, [((0, 1),), ((1,), (0,)), ((0,), (1,))]),
        ("A1", 2, 6, get_memo("A1", gen_system_A1, 6), H_A1, J_A1, [((0, 1),), ((0,), (1,)), ((1,), (0,))]),
    ]

    for sname, m, max_n, memo, H_fn, J_fn, partitions in cases:
        for part in partitions:
            block_of = [0] * m
            for b_idx, blk in enumerate(part):
                for s in blk:
                    block_of[s] = b_idx
            cur = [M.zero(max_n) for _ in range(m)]
            for k in range(1, 5):
                cur = newton_partition_mol(H_fn, J_fn, cur, part, max_n)
                for i in range(m):
                    acc = M.zero(max_n)
                    for n in range(1, max_n + 1):
                        U = tuple(range(n))
                        sub = [t for t in memo[(i, U)] if st_partition(t, block_of) <= k]
                        acc = acc + orbits_to_mol(sub, n, max_n)
                    check(acc == cur[i], f"§3 {sname} P={part} k={k} sort {i}: N_P^k(0) == S^P_<=k")


def run_section_4():
    """§4. SCC-Block Dominance (Theorem 3) & Quadratic-vs-Linear Dichotomy (Theorem 4)."""
    # 4a. C1 cascade: topological SCC P_SCC = ((1,), (0,)) dominates simultaneous ((0,1),)
    #     and reverse SCC P_rev = ((0,), (1,)) satisfies st_{rev} <= st_{sim} + 1.
    N = 6
    def H_C1(B, N):
        x = M.X(N)
        return [x + M.Ek(B[0], 2) + M.Ek(B[1], 2), x * M.E(B[1])]

    def J_C1(B, N):
        x, z = M.X(N), M.zero(N)
        return [[B[0], B[1]], [z, x * M.E(B[1])]]

    sim = [M.zero(N), M.zero(N)]
    scc = [M.zero(N), M.zero(N)]
    rev = [M.zero(N), M.zero(N)]
    strict_seen = False
    for k in range(1, 4):
        sim = newton_partition_mol(H_C1, J_C1, sim, ((0, 1),), N)
        scc = newton_partition_mol(H_C1, J_C1, scc, ((1,), (0,)), N)
        rev = newton_partition_mol(H_C1, J_C1, rev, ((0,), (1,)), N)
        diff = scc[0] - sim[0]
        check(diff.is_genuine(), f"§4 C1 k={k}: N_SCC >= N_sim in Burnside ring")
        if diff.d:
            strict_seen = True
    check(strict_seen, "§4 C1: N_SCC strictly dominates N_sim")

    # Tree-level check on C1 (n <= 5): st_SCC(t) <= st_sim(t), st_rev(t) <= st_sim(t) + 1,
    # and verify the subtlety that st_SCC(t) can strictly exceed max over SCC-components of st(tau).
    memo_C1 = get_memo("C1", gen_system_C1, 5)
    dom_ok, rev_ok = True, True
    strict_comp_found = False
    # Build explicit tree in C1: Y0 root with two Y0 children, each having E2(Y1) where Y1 has st=2?
    # Wait: even simpler, on 6 vertices: Y1-tree of st=2 has size 3 (root with 2 leaf children).
    # Two Y0-children of sort Y0, each being E2(Y1_leaf, Y1_leaf) of size 2? Wait:
    # Let y1_st2 be Y1-tree of st=2 on 3 labels; we need 2 Y0-children each with st_SCC=2!
    # A Y0-tree of size 3: Y0(E2(Y1_size1, Y1_size2)) has st_SCC = 1 (Y1_size2 has st=1).
    # A Y0-tree with E2(Y1_st2, Y1_size1) has size 4 and st_SCC = 2, so two of them need size 8!
    # Construct that exact tree explicitly of size 8 (no full n=8 enumeration needed!):
    y1_leaf = lambda u: (1, "E", (u,), ())
    y1_st2 = lambda u, v, w: (1, "E", (u,), tuple(sorted((y1_leaf(v), y1_leaf(w)))))
    y0_c1 = (0, "E2_other", (), tuple(sorted((y1_st2(0, 1, 2), y1_leaf(3)))))
    y0_c2 = (0, "E2_other", (), tuple(sorted((y1_st2(4, 5, 6), y1_leaf(7)))))
    y0_root = (0, "E2", (), tuple(sorted((y0_c1, y0_c2))))
    # Check: maximal Y0-component has 3 nodes (root + 2 leaves), so its ordinary Strahler number is 2;
    # every maximal Y1-component has ordinary Strahler number <= 2;
    # YET st_SCC(y0_root) = 3!
    blk_scc = [1, 0]  # sort 1 in block 0, sort 0 in block 1
    check(st_partition(y0_c1, blk_scc) == 2 and st_partition(y0_c2, blk_scc) == 2,
          "§4 C1 subtlety: each Y0-child has st_SCC = 2 (inherited from Y1-subtree)")
    check(st_partition(y0_root, blk_scc) == 3,
          "§4 C1 subtlety: st_SCC(y0_root) = 3 > 2 = max(st(Y0-comp), st(Y1-comps))")

    for n in range(1, 6):
        U = tuple(range(n))
        for i in range(2):
            for t in memo_C1[(i, U)]:
                s_sim = st_sim(t, 2)
                s_scc = st_partition(t, [1, 0])
                s_rev = st_partition(t, [0, 1])
                if s_scc > s_sim:
                    dom_ok = False
                if s_rev > s_sim + 1:
                    rev_ok = False
    check(dom_ok, "§4 C1: st_SCC(t) <= st_sim(t) on all trees n <= 5")
    check(rev_ok, "§4 C1: st_rev(t) <= st_sim(t) + 1 on all trees n <= 5")

    # 4b. Acyclic 3-sort cascade: Y0 = E2(Y1), Y1 = E2(Y2), Y2 = X + X^2
    #     N_SCC solves in 1 sweep; N_sim requires 3 steps!
    def H_acyc(B, N):
        x = M.X(N)
        return [M.Ek(B[1], 2), M.Ek(B[2], 2), x + x * x]

    def J_acyc(B, N):
        z = M.zero(N)
        return [[z, B[1], z], [z, z, B[2]], [z, z, z]]

    A_acyc = solve_fixed_point_mol(H_acyc, 3, 6)
    scc1 = newton_partition_mol(H_acyc, J_acyc, [M.zero(6)] * 3, ((2,), (1,), (0,)), 6)
    sim1 = newton_partition_mol(H_acyc, J_acyc, [M.zero(6)] * 3, ((0, 1, 2),), 6)
    sim2 = newton_partition_mol(H_acyc, J_acyc, sim1, ((0, 1, 2),), 6)
    sim3 = newton_partition_mol(H_acyc, J_acyc, sim2, ((0, 1, 2),), 6)
    check(all(scc1[i] == A_acyc[i] for i in range(3)), "§4 acyclic 3-sort: N_SCC solves in 1 sweep")
    check(sim1[0] == M.zero(6) and sim2[0] == M.zero(6), "§4 acyclic 3-sort: N_sim still 0 on Y0 after 2 steps")
    check(all(sim3[i] == A_acyc[i] for i in range(3)), "§4 acyclic 3-sort: N_sim needs 3 steps")

    # 4c. SCC-splitting counterexample L1 (linear cross-coupled with nilpotent J_0):
    #     Y0 = X + Y1, Y1 = X * Y0.
    #     N_sim solves in 1 step; coordinate GS ((0,), (1,)) has exact linear order k+1 (contact k)!
    def H_L1_mol(B, N):
        x = M.X(N)
        return [x + B[1], x * B[0]]

    def J_L1_mol(B, N):
        x, o, z = M.X(N), M.one(N), M.zero(N)
        return [[z, o], [x, z]]

    A_L1 = solve_fixed_point_mol(H_L1_mol, 2, 7)
    L1_sim1 = newton_partition_mol(H_L1_mol, J_L1_mol, [M.zero(7), M.zero(7)], ((0, 1),), 7)
    check(L1_sim1[0] == A_L1[0] and L1_sim1[1] == A_L1[1], "§4 L1: N_sim solves linear cross-coupled system in 1 step")
    cur_gs = [M.zero(7), M.zero(7)]
    for k in range(1, 7):
        cur_gs = newton_partition_mol(H_L1_mol, J_L1_mol, cur_gs, ((0,), (1,)), 7)
        check((A_L1[0] - cur_gs[0]).order() == k + 1, f"§4 L1: coordinate GS k={k} has exact missing size {k+1}")

    # High-degree series check for L1 up to k=20
    D = 30
    def H_L1_p(B, D):
        x = poly_x(D)
        return [poly_add(x, B[1], D), poly_mul(x, B[0], D)]
    def J_L1_p(B, D):
        x, o, z = poly_x(D), poly_one(D), poly_zero(D)
        return [[z, o], [x, z]]
    A_L1_p = newton_partition_poly(H_L1_p, J_L1_p, [poly_zero(D), poly_zero(D)], ((0, 1),), D)
    gs_p = [poly_zero(D), poly_zero(D)]
    for k in range(1, 21):
        gs_p = newton_partition_poly(H_L1_p, J_L1_p, gs_p, ((0,), (1,)), D)
        check(poly_order(poly_sub(A_L1_p[0], gs_p[0], D)) == k + 1,
              f"§4 L1 series k={k}: linear order k+1 = {k+1}")

    # 4d. SCC-splitting counterexample A1 (nonlinear alternating 2-cycle):
    #     Y0 = X + E2(Y1), Y1 = E2(Y0).
    #     GS beats sim on sweep 1 (Y1^(1) = E2(X) vs 0), yet drops to linear order 3k+1!
    D = 150
    def H_A1_p(B, D):
        return [poly_add(poly_x(D), poly_e2(B[1], D), D), poly_e2(B[0], D)]
    def J_A1_p(B, D):
        z = poly_zero(D)
        return [[z, B[1]], [B[0], z]]

    # True solution via 9 simultaneous Newton steps (reaches degree >= 256 > 150)
    A_A1_p = [poly_zero(D), poly_zero(D)]
    for _ in range(9):
        A_A1_p = newton_partition_poly(H_A1_p, J_A1_p, A_A1_p, ((0, 1),), D)
    check(H_A1_p(A_A1_p, D) == A_A1_p, "§4 A1 series: exact fixed point to degree 150")

    gs_a1 = [poly_zero(D), poly_zero(D)]
    sim_a1 = [poly_zero(D), poly_zero(D)]
    sim_ords = []
    gs_ords = []
    for k in range(1, 10):
        gs_a1 = newton_partition_poly(H_A1_p, J_A1_p, gs_a1, ((0,), (1,)), D)
        sim_a1 = newton_partition_poly(H_A1_p, J_A1_p, sim_a1, ((0, 1),), D)
        go = poly_order(poly_sub(A_A1_p[0], gs_a1[0], D))
        so = poly_order(poly_sub(A_A1_p[0], sim_a1[0], D))
        gs_ords.append(go)
        sim_ords.append(so)
        if k == 1:
            # GS beats sim on Y1 at k=1: Y1_gs^(1) = E2(X) != 0, Y1_sim^(1) = 0
            check(gs_a1[1][2] == Fraction(1, 2) and sim_a1[1][2] == 0,
                  "§4 A1 k=1: coordinate GS strictly ahead of sim on Y1")
        check(go == 3 * k + 1, f"§4 A1 GS k={k}: exact linear missing size 3k+1 = {3*k+1} (got {go})")
    # Check exact closed form for A1 simultaneous missing sizes m_{k+1}(0):
    # k=1..7 -> 4, 4, 10, 16, 34, 64, 130 (odd k -> 2^k + 2 for k>=1? wait:
    # k=1: 4 = 2^1+2; k=2: 4 = 2^2; k=3: 10 = 2^3+2; k=4: 16 = 2^4; k=5: 34 = 2^5+2; k=6: 64 = 2^6; k=7: 130 = 2^7+2!)
    expected_sim = [4, 4, 10, 16, 34, 64, 130, None, None]
    check(sim_ords == expected_sim, f"§4 A1 sim missing sizes {sim_ords} == {expected_sim}")


def run_section_5():
    """§5. Edge-contraction monotonicity, Strahler-neutral crown theorem,
    and all four substitution/elimination regimes + m-cycle stalling."""
    # 5a. Exhaustive edge-contraction monotonicity on ALL unlabelled rooted trees up to 9 vertices
    def gen_unlabelled_trees(max_n):
        by_n = {1: [()]}
        for n in range(2, max_n + 1):
            res = set()
            def parts(rem, max_p):
                if rem == 0:
                    yield ()
                    return
                for p in range(min(rem, max_p), 0, -1):
                    for rest in parts(rem - p, p):
                        yield (p,) + rest
            for pt in parts(n - 1, n - 1):
                for combo in product(*(by_n[p] for p in pt)):
                    res.add(tuple(sorted(combo)))
            by_n[n] = sorted(res)
        return by_n

    def st_unlabelled(t):
        return 1 if not t else strahler_combine([st_unlabelled(c) for c in t])

    def all_contractions(t):
        """Yield all trees obtained by contracting one edge of rooted tree t."""
        for idx, c in enumerate(t):
            # Contract edge (root, c): replace c with c's children
            yield tuple(sorted(t[:idx] + c + t[idx + 1:]))
            # Or contract an edge inside c
            for c_prime in all_contractions(c):
                yield tuple(sorted(t[:idx] + (c_prime,) + t[idx + 1:]))

    by_n = gen_unlabelled_trees(9)
    ec_pairs = 0
    ec_ok = True
    for n in range(2, 10):
        for t in by_n[n]:
            st_t = st_unlabelled(t)
            for t_c in all_contractions(t):
                ec_pairs += 1
                if st_unlabelled(t_c) > st_t:
                    ec_ok = False
    check(ec_ok and ec_pairs > 2000, f"§5a: edge-contraction monotonicity on {ec_pairs} (tree, edge) pairs (n<=9)")

    # 5b. Exhaustive Strahler-Neutral Crown Theorem on all crowns up to 7 nodes (902 crowns)
    def count_leaves(t):
        return 1 if not t else sum(count_leaves(c) for c in t)

    def eval_crown(t, it):
        return next(it) if not t else strahler_combine([eval_crown(c, it) for c in t])

    def structural_neutral(t, is_exit):
        it = iter(is_exit)
        def dfs(u):
            if not u:
                return (1, 0, True) if next(it) else (0, 1, True)
            ch = [dfs(c) for c in u]
            tot_ex = sum(c[0] for c in ch)
            if tot_ex == 0:
                st = strahler_combine([c[1] for c in ch])
                return (0, st, st == 1)
            pure_ch = [c for c in ch if c[0] == 0]
            exit_ch = [c for c in ch if c[0] > 0]
            if any(c[1] > 1 for c in pure_ch) or not all(c[2] for c in exit_ch):
                return (tot_ex, 0, False)
            if tot_ex == 1:
                return (1, 0, len(pure_ch) == 0)
            if len(exit_ch) == 1:
                return (tot_ex, 0, True)
            return (tot_ex, 0, all(c[0] == 1 for c in exit_ch))
        return dfs(t)[2]

    crown_count = 0
    crown_ok = True
    for n in range(1, 8):
        for t in by_n[n]:
            L = count_leaves(t)
            for mask in product([False, True], repeat=L):
                d = sum(mask)
                emp = True
                for svals in product([1, 2, 3], repeat=d):
                    it_s = iter(svals)
                    lv = [next(it_s) if ex else 1 for ex in mask]
                    if eval_crown(t, iter(lv)) != strahler_combine(list(svals)):
                        emp = False
                        break
                crown_count += 1
                if emp != structural_neutral(t, mask):
                    crown_ok = False
    check(crown_ok and crown_count == 902, f"§5b: Strahler-neutral crown theorem exact on all {crown_count} crowns (n<=7)")

    # 5c. Regime 1 — Homogeneous linear elimination with nilpotent J_0 (exact Schur intertwining):
    #     U = X + E2(U) + X*V,  V = U + X*V   <-->   U = X + E2(U) + X*L(X)*U
    N = 7
    def H_hom(B, N):
        x = M.X(N)
        return [x + M.Ek(B[0], 2) + x * B[1], B[0] + x * B[1]]
    def J_hom(B, N):
        x, o = M.X(N), M.one(N)
        return [[B[0], x], [o, x]]
    def H_hom_el(B, N):
        x = M.X(N)
        return [x + M.Ek(B[0], 2) + x * M.L(x) * B[0]]
    def J_hom_el(B, N):
        x = M.X(N)
        return [[B[0] + x * M.L(x)]]

    sys_h = [M.zero(N), M.zero(N)]
    el_h = [M.zero(N)]
    lx = M.L(M.X(N))
    for k in range(1, 4):
        sys_h = newton_partition_mol(H_hom, J_hom, sys_h, ((0, 1),), N)
        el_h = newton_partition_mol(H_hom_el, J_hom_el, el_h, ((0,),), N)
        check(sys_h[0] == el_h[0], f"§5c hom linear k={k}: N_sys_U == N_elim in Burnside ring")
        check(sys_h[1] == lx * el_h[0], f"§5c hom linear k={k}: B_V == Phi(B_U) intertwining")

    # 5d. Regime 2 — Affine linear elimination with V-leaf (invariance FAILS, SCC recovers):
    #     U = X + U*V, V = X   <-->   U = X + X*U
    def H_aff(B, N):
        x = M.X(N)
        return [x + B[0] * B[1], x]
    def J_aff(B, N):
        z = M.zero(N)
        return [[B[1], B[0]], [z, z]]
    def H_aff_el(B, N):
        x = M.X(N)
        return [x + x * B[0]]
    def J_aff_el(B, N):
        return [[M.X(N)]]

    A_aff = solve_fixed_point_mol(H_aff, 2, N)
    aff_sim1 = newton_partition_mol(H_aff, J_aff, [M.zero(N), M.zero(N)], ((0, 1),), N)
    aff_sim2 = newton_partition_mol(H_aff, J_aff, aff_sim1, ((0, 1),), N)
    aff_el1 = newton_partition_mol(H_aff_el, J_aff_el, [M.zero(N)], ((0,),), N)
    aff_scc1 = newton_partition_mol(H_aff, J_aff, [M.zero(N), M.zero(N)], ((1,), (0,)), N)
    check(aff_el1[0] == A_aff[0], "§5d affine linear: N_elim solves in 1 step")
    check(aff_sim1[0] == M.X(N) and aff_sim1[0] != A_aff[0], "§5d affine linear: N_sys fails to solve in 1 step (strict dominance)")
    check(aff_sim2[0] == A_aff[0], "§5d affine linear: N_sys needs 2 steps")
    check(aff_scc1[0] == A_aff[0], "§5d affine linear: N_SCC recovers 1-step solution")

    # 5e. Regime 3 — Nonlinear elimination with Strahler-neutral crowns (invariance HOLDS):
    #     U = X + X*V, V = E2(U)   <-->   U = X + X*E2(U)
    def H_neut(B, N):
        x = M.X(N)
        return [x + x * B[1], M.Ek(B[0], 2)]
    def J_neut(B, N):
        x, z = M.X(N), M.zero(N)
        return [[z, x], [B[0], z]]
    def H_neut_el(B, N):
        x = M.X(N)
        return [x + x * M.Ek(B[0], 2)]
    def J_neut_el(B, N):
        x = M.X(N)
        return [[x * B[0]]]

    sys_n = [M.zero(N), M.zero(N)]
    el_n = [M.zero(N)]
    for k in range(1, 4):
        sys_n = newton_partition_mol(H_neut, J_neut, sys_n, ((0, 1),), N)
        el_n = newton_partition_mol(H_neut_el, J_neut_el, el_n, ((0,),), N)
        check(sys_n[0] == el_n[0], f"§5e nonlinear neutral k={k}: N_sys_U == N_elim in Burnside ring")

    # 5f. Regime 4 — Nonlinear nested branching (strict dominance, contact stalling, molecular discrepancy):
    #     A1: U = X + E2(V), V = E2(U)   <-->   U = X + E2(E2(U))
    N8 = 8
    def H_A1(B, N):
        return [M.X(N) + M.Ek(B[1], 2), M.Ek(B[0], 2)]
    def J_A1(B, N):
        z = M.zero(N)
        return [[z, B[1]], [B[0], z]]
    def H_A1_el(B, N):
        return [M.X(N) + M.Ek(M.Ek(B[0], 2), 2)]
    def J_A1_el(B, N):
        # d/dU E2(E2(U)) = E2(U) * U
        return [[M.Ek(B[0], 2) * B[0]]]

    A_A1 = solve_fixed_point_mol(H_A1, 2, N8)
    s1 = newton_partition_mol(H_A1, J_A1, [M.zero(N8), M.zero(N8)], ((0, 1),), N8)
    s2 = newton_partition_mol(H_A1, J_A1, s1, ((0, 1),), N8)
    s3 = newton_partition_mol(H_A1, J_A1, s2, ((0, 1),), N8)
    e1 = newton_partition_mol(H_A1_el, J_A1_el, [M.zero(N8)], ((0,),), N8)
    e2 = newton_partition_mol(H_A1_el, J_A1_el, e1, ((0,),), N8)
    check(s1[0] == M.X(N8) and s2[0] == M.X(N8), "§5f A1: Y0 stalls at X for both k=1 and k=2")
    check(e1[0] == M.X(N8) and e2[0] == A_A1[0], "§5f A1 eliminated: matches A_U through degree 8 at k=2 (missing size 10)")
    check((e2[0] - s2[0]).is_genuine() and (e2[0] - s2[0]).order() == 4, "§5f A1 k=2: strict dominance N_elim > N_sys")
    # Inspect minimal discrepancy of s2[0] at degree 4: single molecular species X^4/(S2 wr S2), |H|=8
    disc4 = (A_A1[0] - s2[0]).deg(4)
    check(len(disc4.d) == 1, "§5f A1 k=2: degree-4 discrepancy is a single molecular species")
    cid4, mult4 = next(iter(disc4.d.items()))
    check(mult4 == 1 and M.R.order(cid4) == 8, f"§5f A1 k=2: discrepancy X^4/D4 has |H|={M.R.order(cid4)} == 8")
    check(s3[0] == A_A1[0], "§5f A1 k=3: matches A_U through degree 8 (first missing size is 10)")

    # High-degree series check for eliminated A1: exact missing sizes 3*2^(k-1) - 2 = 4, 10, 22, 46, 94
    D = 120
    def H_A1_el_p(B, D):
        return [poly_add(poly_x(D), poly_e2(poly_e2(B[0], D), D), D)]
    def J_A1_el_p(B, D):
        return [[poly_mul(poly_e2(B[0], D), B[0], D)]]
    A_el_p = [poly_zero(D)]
    for _ in range(7):
        A_el_p = newton_partition_poly(H_A1_el_p, J_A1_el_p, A_el_p, ((0,),), D)
    el_p = [poly_zero(D)]
    for k in range(1, 6):
        el_p = newton_partition_poly(H_A1_el_p, J_A1_el_p, el_p, ((0,),), D)
        got = poly_order(poly_sub(A_el_p[0], el_p[0], D))
        want = 3 * (2 ** k) - 2
        check(got == want, f"§5f A1 eliminated series k={k}: exact missing size 3*2^k - 2 = {want} (got {got})")

    # 5g. m-cycle stalling (m = 3, 4): Y_0 = X + E2(Y_1), Y_1 = E2(Y_2), ..., Y_{m-1} = E2(Y_0)
    #     Y_0 stalls at X for steps k = 1, 2, ..., m (m - 1 consecutive stalled steps!)
    for m_cyc in (3, 4):
        D_m = 40
        def H_cyc(B, D, m=m_cyc):
            out = [poly_add(poly_x(D), poly_e2(B[1], D), D)]
            for idx in range(1, m):
                out.append(poly_e2(B[(idx + 1) % m], D))
            return out
        def J_cyc(B, D, m=m_cyc):
            z = poly_zero(D)
            J = [[z for _ in range(m)] for _ in range(m)]
            for idx in range(m):
                nxt = (idx + 1) % m
                J[idx][nxt] = B[nxt]
            return J
        cur = [poly_zero(D_m) for _ in range(m_cyc)]
        x_p = poly_x(D_m)
        for k in range(1, m_cyc + 2):
            cur = newton_partition_poly(H_cyc, J_cyc, cur, (tuple(range(m_cyc)),), D_m)
            if k <= m_cyc:
                check(cur[0] == x_p, f"§5g {m_cyc}-cycle k={k}: Y_0 still stalled at X")
            else:
                # At k = m_cyc + 1, Y_0 finally advances to include degree 2^m_cyc!
                check(cur[0][2 ** m_cyc] > 0, f"§5g {m_cyc}-cycle k={k}: Y_0 advances at degree {2**m_cyc}")


def run_section_6():
    """§6. Cross-sort non-heredity counterexample (exact Burnside ring, EGF, cycle index, type series)."""
    # System B1: Y0 = X + E2(Y1), Y1 = X + E2(Y0)
    # Start: B0 = X + E2(X) (sort-0 hereditary: no proper sort-0 subtrees!), B1 = 0 (sort-1 hereditary!)
    N = 6
    x, z = M.X(N), M.zero(N)
    def H_B1(B, N):
        return [M.X(N) + M.Ek(B[1], 2), M.X(N) + M.Ek(B[0], 2)]
    def J_B1(B, N):
        z = M.zero(N)
        return [[z, B[1]], [B[0], z]]

    A_B1 = solve_fixed_point_mol(H_B1, 2, N)
    B0 = x + M.Ek(x, 2)
    B1 = z
    # Verify B <= A as genuine subspecies
    check((A_B1[0] - B0).is_genuine() and (A_B1[1] - B1).is_genuine(),
          "§6 B1: (X + E2(X), 0) is a genuine subspecies of A")

    N_step = newton_partition_mol(H_B1, J_B1, [B0, B1], ((0, 1),), N)
    N0, N1 = N_step[0], N_step[1]
    # Exact closed-form verification:
    # N0 = X,  N1 = X + E2(X) + E2(E2(X)) - E2(X)^2
    e2x = M.Ek(x, 2)
    expected_N1 = x + e2x + M.Ek(e2x, 2) - e2x * e2x
    check(N0 == x, "§6 B1: N_sim(B)_0 == X")
    check(N1 == expected_N1, "§6 B1: N_sim(B)_1 == X + E2(X) + E2(E2(X)) - E2(X)^2")
    check(not N1.is_genuine(), "§6 B1: N_sim(B)_1 is virtual in Burnside ring")

    # Check degree-4 molecular structure: +X^4/(S2 wr S2) [|H|=8] - X^4/(S2 x S2) [|H|=4]
    deg4 = N1.deg(4)
    pos_cids = [(cid, v) for cid, v in deg4.d.items() if v > 0]
    neg_cids = [(cid, v) for cid, v in deg4.d.items() if v < 0]
    check(len(pos_cids) == 1 and pos_cids[0][1] == 1 and M.R.order(pos_cids[0][0]) == 8,
          "§6 B1: degree-4 positive molecule is +X^4/(S2 wr S2) with |H|=8")
    check(len(neg_cids) == 1 and neg_cids[0][1] == -1 and M.R.order(neg_cids[0][0]) == 4,
          "§6 B1: degree-4 negative molecule is -X^4/(S2 x S2) with |H|=4")

    # Check labelled EGF coefficient at degree 4 is -3
    lbl4 = sum(v * (24 // M.R.order(cid)) for cid, v in deg4.d.items())
    check(lbl4 == -3, f"§6 B1: labelled count at degree 4 is -3 (got {lbl4})")

    # Check cycle index coefficients at degree 4: -1/8 at (1,1,1,1), -1/4 at (2,1,1), +1/8 at (2,2), +1/4 at (4,)
    zi = N1.cycle_index()
    check(zi.get((1, 1, 1, 1)) == Fraction(-1, 8), f"§6 B1: Z[(1,1,1,1)] == -1/8 (got {zi.get((1,1,1,1))})")
    check(zi.get((2, 1, 1)) == Fraction(-1, 4), f"§6 B1: Z[(2,1,1)] == -1/4 (got {zi.get((2,1,1))})")
    check(zi.get((2, 2)) == Fraction(1, 8), f"§6 B1: Z[(2,2)] == +1/8 (got {zi.get((2,2))})")
    check(zi.get((4,)) == Fraction(1, 4), f"§6 B1: Z[(4,)] == +1/4 (got {zi.get((4,))})")

    # Check unlabelled type series at degree 4 is 0 (nonnegative overall: x + x^2)!
    type_counts = Counter()
    for ct, c in zi.items():
        type_counts[sum(ct)] += c
    check(type_counts[1] == 1 and type_counts[2] == 1 and type_counts[4] == 0,
          f"§6 B1: type series is x + x^2 (degree-4 virtuality cancels in orbit count: {dict(type_counts)})")


def main():
    t0 = time.time()
    for fn in (run_section_1, run_section_2, run_section_3, run_section_4, run_section_5, run_section_6):
        before_c, before_f = CHECKS, FAILURES
        fn()
        print(f"{fn.__name__}: {CHECKS - before_c} checks, {FAILURES - before_f} failures")
    elapsed = time.time() - t0
    print(f"TOTAL: {CHECKS} checks, {FAILURES} failures in {elapsed:.2f}s")
    if FAILURES:
        sys.exit(1)


if __name__ == "__main__":
    main()
