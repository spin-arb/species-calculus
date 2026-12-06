# Newton iteration for implicit species: Strahler classes and exact contact

- **id:** `newton-iteration-virtual-species`
- **kind:** law (a natural isomorphism realising the Newton step, an identification of the iterates, an exact contact formula, a contact lemma for virtual species and failure conditions)
- **notation:** H(X, Y) a two-sort species; ∂_Y H its partial derivative in the sort Y (an H-structure with one Y-point made a hole); ∂²_Y H = ∂_Y ∂_Y H (two distinguished, ordered holes). Virtual species are formal differences of species (the Grothendieck ring; in degree n the Burnside ring of S_n). For a virtual species U, U_n is its degree-n part and ord U the least n with U_n ≠ 0 (∞ for U = 0). L(U) = Σ_{j ≥ 0} U^j for ord U ≥ 1. For a species A and subspecies C ⊆ A, A ∖ C is the complementary subspecies, so [A] − [C] = [A ∖ C].
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** Let A be the species of H-trees, the solution of Y = H(X, Y) when H(0,0) = 0 and ∂_Y H(0,0) = 0. The Newton step Y ↦ Y + L(∂_Y H(X, Y))·(H(X, Y) − Y), computed among virtual species, is realised on subtree-closed subspecies C ⊆ A by an explicit natural isomorphism: it sends C to the class N(C) of H-trees whose subtrees outside C lie on a single path from the root. Starting from 0, the k-th Newton iterate is therefore the genuine species S_k of H-trees of Horton–Strahler number ≤ k — for rooted trees A = X·E(A), plane trees X·L(A_L) and commutative parenthesizations P = X + E₂(P) alike — just as the k-th fixed-point iterate is the class of trees of height < k. Contact is exact: ord(A − N(C)) = 2·ord(A − C) + ord ∂²_Y H(X, A), so 1, 3, 7, 15, … for rooted and plane trees and 1, 2, 4, 8, … for P; the first discrepancy is the single molecular species of the complete binary tree. For arbitrary virtual starting points Newton still at least doubles contact, but the iterates can be virtual although the solution is genuine.
- **hypotheses:** species of finite structures; H a genuine two-sort species with H(0,0) = 0 and ∂_Y H(0,0) = 0 (§1); in §5 H built from X, Y and constants by +, ·, substitution and the E_k, and starting points with Y₀(0) = 0.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text, not image-checked: §0.1 Introduction p. 2 equation (1) (A = X E(A)); §1.1.6 p. 13 (the functional equations A = X·E(A), A_L = X·L(A_L), P = X + E₂(P)); Remark 2.29 p. 46 and Exercise 2.32 p. 67 (sum, product and chain rules for the species derivative). Bibliography entry [73] of `bll-2013` (H. Décoste, G. Labelle, P. Leroux, *Une approche combinatoire pour l'itération de Newton–Raphson*, Adv. Appl. Math. 3 (1982) 407–416) is a lead only: not admitted, not read; whether it contains any statement below is `unknown`. `bll-1998` treats implicit species and their iteration; it is not accessible to this participant and every locator in it is `unknown`. The Strahler (Horton–Strahler) number is a standard notion defined below in full; no source is relied on for it.
- **dependencies:** [derivative-as-restriction](derivative-as-restriction.md) (the X^n/H notation for molecular species); [molecular-algebra](../realisations/molecular-algebra.md) (the exact Burnside-ring computation used for the finite checks); finite checks in [witness.py](../../research/computational-realisation/molecular-newton/witness.py) (190 checks, 0 failures).

## 1. H-trees and the setting

*Independently stated, elementary.* An **H-tree** on a finite set U is an H-structure whose X-points are elements of U and whose Y-points are H-trees on disjoint subsets, these sets together with the X-points partitioning U; recursively, the tree is finite. Its **nodes** are the H-structures occurring; the **subtree** T_v at a node v is the H-tree rooted at v; the **children** of v are the subtrees filling v's Y-points. Transport relabels U. The species A of H-trees satisfies A ≅ H(X, A) by removing the root node (forward: root structure with its Y-points filled; inverse: graft). With H(0,0) = 0 every node either carries an X-point or has a Y-point, and with ∂_Y H(0,0) = 0 a node without X-points has at least two children; hence an H-tree on n points has at most 2n − 1 nodes and A[U] is finite. That A is the unique solution is the implicit species theorem (in `bll-1998`, locator `unknown`); nothing below depends on uniqueness, because all identities are between explicit classes of H-trees.

Examples (equations source-stated, `bll-2013` §1.1.6 p. 13): H = X·E(Y) gives rooted trees; H = X·L(Y) plane (ordered) rooted trees; H = X + E₂(Y) commutative parenthesizations (leaf-labelled unordered binary trees, nodes without X-points).

A subspecies C ⊆ A is **subtree-closed** if every subtree of a tree in C is in C. Then H(X, C) is the subspecies of A of trees whose root's children all lie in C, and C ⊆ H(X, C) (the children of a tree in C are in C).

**Strahler number.** st(T) = 1 if the root has no children; otherwise, with m the largest child value, st(T) = m + 1 if at least two children have value m, and m otherwise. S_k ⊆ A is the class of trees with st ≤ k; S_0 = 0. Each S_k is subtree-closed (st(T_v) ≤ st(T), since a node's value is at least each child's).

## 2. The Newton step as a natural isomorphism

**Theorem 1.** *Independently proved.* For a subtree-closed C ⊆ A let N(C) be the class of trees T for which B(T) = {nodes v : T_v ∉ C} is a chain (totally ordered by the ancestor relation). Then N(C) is subtree-closed, C ⊆ N(C), and

  N(C) ∖ C ≅ L(∂_Y H(X, C)) · (H(X, C) ∖ C)

naturally. Consequently, as virtual species, [N(C)] = [C] + L(∂_Y H(X, [C]))·(H(X, [C]) − [C]): the Newton step applied to [C] is the genuine species [N(C)].

- **Shape of B(T).** If T_v ∈ C then every subtree of T_v is in C; so T_w ∉ C implies T_u ∉ C for every ancestor u of w. B(T) is closed under ancestors, hence B(T) is a chain iff it is a path v_1 (the root), …, v_m with v_{i+1} a child of v_i, or empty; equivalently iff no node has two children in B(T).
- **Forward.** For T ∈ N(C) ∖ C, B(T) = (v_1, …, v_m) with m ≥ 1. For i < m, v_i has exactly one child in B(T), namely T_{v_{i+1}}; making that Y-point a hole, the node v_i with its other children (all in C) is a ∂_Y H(X, C)-structure. The last node v_m has all children in C but T_{v_m} ∉ C, so T_{v_m} ∈ H(X, C) ∖ C. Send T to the list (v_1-structure, …, v_{m−1}-structure) together with T_{v_m}.
- **Inverse.** Given a list of ∂_Y H(X, C)-structures h_1, …, h_{m−1} and D ∈ H(X, C) ∖ C on disjoint sets, graft D into the hole of h_{m−1}, the result into the hole of h_{m−2}, and so on. In the resulting T the subtrees not in C are exactly the m nested ones (each contains D, which is not in C, so is not in C by subtree-closure; every other subtree is a subtree of some child placed in C or of D's children, which are in C), so B(T) is the path and T ∈ N(C) ∖ C.
- **Inverse checks.** Grafting then reading B(T) returns the nodes grafted, in order, and the same holes; reading then grafting rebuilds T. Both are immediate from the description of B(T) above.
- **Naturality.** Both maps only relabel points and never inspect labels; B(σ·T) = σ·B(T) since C is a subspecies. So they commute with transport.
- **Remaining claims.** C ⊆ N(C): for T ∈ C, B(T) = ∅. N(C) subtree-closed: B(T_v) = B(T) ∩ (nodes of T_v), a subset of a chain. The virtual identity: [H(X, C)] − [C] = [H(X, C) ∖ C] because C ⊆ H(X, C); ∂_Y H(X, C) has no degree-0 part because ∂_Y H(0,0) = 0 and C(0) = 0, so L of it is Σ_j (∂_Y H(X, C))^j, the species of lists.
- **Boundary.** C = A gives N(A) = A (B(T) = ∅ always) and H(X, A) ∖ A = 0: A is a fixed point. C = 0 gives N(0) = the trees whose nodes form a path: chains of unary nodes ending at a childless node.

**Corollary 2 (Newton iterates are Strahler classes).** *Independently proved.* N(S_k) = S_{k+1}. Hence the Newton iteration Y_0 = 0, Y_{k+1} = Y_k + L(∂_Y H(X, Y_k))·(H(X, Y_k) − Y_k) gives Y_k = [S_k] for every k: each iterate is a genuine species, the species of H-trees of Strahler number ≤ k, and the isomorphism Y_{k+1} − Y_k ≅ L(∂_Y H(X, S_k))·(H(X, S_k) ∖ S_k) is Theorem 1's.

*Proof.* B(T) for C = S_k is {v : st(T_v) ≥ k + 1}. If st(T) ≤ k + 1, no node has two children of value ≥ k + 1 (that node would have value ≥ k + 2 > st(T)), so B(T) is a chain. Conversely, if no node has two children in B(T), induction from the leaves shows st(T_v) ≤ k + 1 for every v: a node whose children all have value ≤ k has value ≤ k + 1; a node with exactly one child of value k + 1 (and the others ≤ k) has value k + 1. Hence N(S_k) = S_{k+1}; S_0 = 0 = Y_0, and induction with Theorem 1 gives Y_k = [S_k]. ∎

Comparison (*independently proved, standard*): the fixed-point iterates Y_0 = 0, Y_{k+1} = H(X, Y_k) are the classes of H-trees of height < k (every root-to-leaf chain has fewer than k + 1 nodes), and ord(A − Y_k) grows by at least one per step; for rooted trees it is exactly k + 1 (computational evidence, `witness.py` §2, k ≤ 4).

*Remark.* Strahler number is to Newton iteration what height is to fixed-point iteration. *Editorial lead, not evidence:* in the theory of ω-continuous semirings a correspondence between Newton approximants and derivation trees of bounded "dimension" is known (Esparza, Kiefer and Luttenberger); that literature is not admitted here and has not been read for this record. Theorem 1 is the structural (natural-isomorphism) form, valid for any H-trees.

## 3. Exact contact

**Theorem 3.** *Independently proved.* For subtree-closed C ⊊ A with m = ord(A − C) (the least size of a tree not in C),

  ord(A − N(C)) = 2m + ord ∂²_Y H(X, A),

read as ∞ when ∂²_Y H = 0.

*Proof.* A tree T ∉ N(C) has a node v with two children outside C; T_v ∉ N(C) as well, and T_v is an H-structure with two distinguished Y-points filled by trees of size ≥ m and its other Y-points filled by trees of A; so |T| ≥ |T_v| ≥ 2m + ord ∂²_Y H(X, A). Conversely take a ∂²_Y H(X, A)-structure of minimal size and fill its two holes with trees of size m outside C: the result has a root with two children outside C, so it is not in N(C), and its size is 2m + ord ∂²_Y H(X, A). ∎

**Consequences.** *Independently proved from Theorem 3 and Corollary 2.* For C = S_k, the minimal trees outside S_k are the minimal trees of Strahler number k + 1.

- Rooted trees (∂²_Y H = X·E(Y), order 1): ord(A − S_k) = 2^{k+1} − 1, the minimal tree of Strahler number k + 1 is unique, the complete binary rooted tree of height k, and (A − S_k) in that degree is the single molecular species X^n/W_k with W_k the automorphism group of that tree (iterated wreath product of S₂, |W_k| = 2^{2^k − 1}, one swap per internal node). Uniqueness: a minimal tree of value k + 1 has a root with exactly two children, each minimal of value k, and no further children.
- Plane trees (∂²_Y H = 2X·L(Y)³, order 1): ord(A_L − S_k) = 2^{k+1} − 1.
- Commutative parenthesizations (∂²_Y H = 1, order 0): ord(P − S_k) = 2^k, the complete binary tree with 2^k leaves.
- H linear in Y (∂²_Y H = 0): one Newton step from any subtree-closed C gives A. E.g. H = X + X·Y: N(0) = A = L₊.

*Computational evidence* (`witness.py` §2–§3; molecular computation to degree 8, brute-force labelled structures to degree 7, plane trees to degree 6): for k = 0, 1, 2, 3 the Newton iterate Y_k computed in the Burnside rings equals, degree by degree, the orbit/stabiliser decomposition of the labelled H-trees of Strahler number ≤ k, for rooted trees, plane trees and commutative parenthesizations; contacts 1, 3, 7, > 8 (rooted and plane trees) and 1, 2, 4, 8, > 8 (P); the first discrepancies are single molecular species with stabiliser orders 1, 2, 8 (rooted trees, k = 0, 1, 2). §6 checks Theorem 1 for two further subtree-closed starting classes (C = X and C = X + X², the single vertex and the trees of size ≤ 2), two Newton steps, degrees ≤ 7.

## 4. Contact for virtual iteration

**Lemma 4.** *Independently proved.* Let H(X, Y) be built from X, Y and constant species by +, ·, the E_k and substitution, extended to virtual Y with E(Y + T) = E(Y)E(T) and E(−T) = E(T)^{-1}. For virtual Y, T with T(0) = 0,

  H(X, Y + T) − H(X, Y) − ∂_Y H(X, Y)·T has order ≥ 2·ord T.

*Proof.* Call this remainder R_H(T). It is 0 for H = Y and for H free of Y. For a product, R_{FG} = R_F·G(Y+T) + F(Y)·R_G + (∂_Y F·T)·(G(Y+T) − G(Y)) (expand both factors to check), each term of order ≥ 2 ord T, using the product rule (`bll-2013` Remark 2.29 p. 46, Exercise 2.32 p. 67) extended to virtual species by bilinearity. For E: E(Y + T) − E(Y) − E(Y)·T = E(Y)·Σ_{j ≥ 2} E_j(T), and E_j(T) has order ≥ j·ord T (E_j of a virtual species of order ≥ r is a combination of products of j factors each of degree ≥ r, from E_t(F) = Π E_t(M)^{c_M} graded by number of blocks). For a substitution F(G(Y)), with U = G(Y + T) − G(Y) = ∂_Y G·T + R_G(T) (order ≥ ord T): F(G + U) − F(G) − F′(G)·U has order ≥ 2 ord U ≥ 2 ord T, and F′(G)·U − F′(G)·∂_Y G·T = F′(G)·R_G(T) has order ≥ 2 ord T; the chain rule ∂_Y F(G) = F′(G)·∂_Y G (`bll-2013` Remark 2.29, Exercise 2.32 c) closes the induction. ∎

**Corollary 5.** *Independently proved.* If A = H(X, A), ∂_Y H(0,0) = 0 and Y(0) = 0, the Newton step Y′ satisfies A − Y′ = L(∂_Y H(X, Y))·R_H(A − Y), hence ord(A − Y′) ≥ 2·ord(A − Y); for H = X·E(Y), R_H(T) = X·E(Y)·Σ_{j≥2}E_j(T), so ord(A − Y′) ≥ 2·ord(A − Y) + 1. *Proof.* Put T = A − Y; A = H(X, Y) + ∂_Y H·T + R_H(T) gives (1 − ∂_Y H)·T = H(X, Y) − Y + R_H(T); multiply by L(∂_Y H) = (1 − ∂_Y H)^{-1}. ∎

Theorem 3 shows the bound 2m + 1 is attained for rooted trees whenever the iterate is a subtree-closed class.

## 5. Failure conditions

- **Genuineness needs the starting point.** *Computational evidence* (`witness.py` §4). From Y₀ = X + E₂ (E₂ is not a subspecies of A, whose degree-2 part is X²), the first Newton iterate for A = X·E(A) agrees with A through degree 4, as Corollary 5 requires, but has a negative coefficient in degree 5 (the molecular species with stabiliser of order 4 and orbit sizes 1, 2, 2), and further negative coefficients in degrees 7 and 8. From Y₀ = X − X², Y₀ and Y₁ are virtual. Newton iteration in the ring of virtual species converges with doubling contact (Corollary 5) but is not in general a construction on species.
- **Subtree-closure is sufficient, not necessary.** *Independently proved* (sufficient: Theorem 1 by induction, since N(C) is again subtree-closed). *Computational evidence* (not necessary): Y₀ = 2X is not a subspecies of A, yet its iterates Y₁, Y₂, Y₃ are genuine through degree 8.
- **Series contact versus species contact.** *Observation, independently proved:* when A − Y is a genuine species, its order equals the order of its cycle index (a nonzero species has a nonzero exponential generating series, the specialisation of its cycle index). *Computational evidence:* in every computed case, including the virtual ones, Burnside-ring contact and cycle-index contact coincide. Whether some Newton iteration from a virtual start has cycle-index contact strictly exceeding its species contact is `unknown`.
- **Hypotheses on H.** ∂_Y H(0,0) = 0 is used to form L(∂_Y H(X, Y)) and to bound the number of nodes; H(0,0) = 0 is used for finiteness. Equations outside these hypotheses (for instance B = 1 + X·B², `bll-2013` p. 13) need a shift (B = 1 + C, C = X(1 + C)²) before the theorems apply; that shifted case is not separately checked here.

## 6. Open

- `unknown`: a characterisation of the starting points from which all Newton iterates are genuine (§5 gives a sufficient condition and a non-subspecies example).
- `unknown`: whether the result is stated, and in what form, in Décoste–Labelle–Leroux 1982 or in `bll-1998`.
- `unknown`: a natural-isomorphism form for multisort systems (Y = H(X, Y) with Y a vector of sorts), where the Strahler argument would use the Jacobian; and for weighted species, where Newton iteration with a weight-bounded truncation might measure contact in weight.
