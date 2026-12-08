"""The frozen zoo of multisort builders (frozen 2026-12-08 before the witness ran).
Each entry: name, builder, S (sorts), W (weights), Q1 bound on |a|."""
import mstypes as MS
T = MS.T
E, L, C, S_ = T.E, T.L, T.C, T.S
E_ = T.E_

def perm_cycles(X, t):            # permutations by number of cycles
    return E(t * C(X))
def set_lists(X, Y):              # E(X) . L(Y)
    return E(X) * L(Y)
def leaf_trees(X, Y):             # rooted trees: leaves X, internal nodes Y
    A = T.Rec("A"); return A.define(X + Y * E(A))
def plane_weighted_leaves(X, t):  # plane trees, weight t per leaf
    B = T.Rec("B"); return B.define(t * X + X * B * L(B))
def partitions_blocks(X, t):      # set partitions (unlabelled: integer partitions) by blocks
    return E(t * (X * E(X)))
def bicoloured_necklaces(X, Y):
    return C(X + Y)
def necklaces_dominoes(X, Y):
    return C(X + Y * Y)
def three_sorts(X, Y, Z):
    return E(X) * C(Y + Z)
def weighted_two_sort(X, Y, t):
    return E(t * X + t * (Y * Y))
def two_weights(X, t1, t2):       # permutations: cycles weighted t1, plus weighted even sequences
    return E(t1 * C(X) + t2 * ((X * X) * L(X * X)))
def parenth_internal(X, Y):       # binary parenthesizations with internal nodes of sort Y
    A = T.Rec("P"); return A.define(X + Y * E_(2)(A))
def alternating_trees(X, Y):      # mutual recursion: X-nodes have Y-children and vice versa
    A = T.Rec("A"); B = T.Rec("B")
    A.define(X * E(B)); B.define(Y * E(A))
    return A
def perms_weighted_sort(X, Y, t):
    return S_(X + t * Y)
def lists_of_cycles(X, Y):
    return L(X * C(Y)) * E_(2)(X)
def pairs_sets(X, Y):
    return E_(3)(X + Y)
def nested(X, Y):                 # sets of cycles of lists, two sorts
    return E(C(X * L(Y)))

ZOO = [
    ("E(t.C(X))", perm_cycles, 1, 1, 5),
    ("E(X).L(Y)", set_lists, 2, 0, 5),
    ("A=X+Y.E(A)", leaf_trees, 2, 0, 5),
    ("B=tX+X.B.L(B)", plane_weighted_leaves, 1, 1, 5),
    ("E(t.X.E(X))", partitions_blocks, 1, 1, 5),
    ("C(X+Y)", bicoloured_necklaces, 2, 0, 5),
    ("C(X+Y.Y)", necklaces_dominoes, 2, 0, 5),
    ("E(X).C(Y+Z)", three_sorts, 3, 0, 5),
    ("E(tX+tYY)", weighted_two_sort, 2, 1, 5),
    ("E(t1.C(X)+t2.XX.L(XX))", two_weights, 1, 2, 5),
    ("P=X+Y.E2(P)", parenth_internal, 2, 0, 5),
    ("A=X.E(B),B=Y.E(A)", alternating_trees, 2, 0, 5),
    ("S(X+tY)", perms_weighted_sort, 2, 1, 5),
    ("L(X.C(Y)).E2(X)", lists_of_cycles, 2, 0, 5),
    ("E3(X+Y)", pairs_sets, 2, 0, 5),
    ("E(C(X.L(Y)))", nested, 2, 0, 5),
]
