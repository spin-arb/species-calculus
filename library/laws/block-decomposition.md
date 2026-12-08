# Assemblies of blocks: the root decomposition and dissymmetry for any species of blocks

- **id:** `block-decomposition`
- **kind:** law (two natural isomorphisms with explicit forward and inverse maps, naturality and boundaries, stated for an arbitrary species of blocks; a graph-theoretic realisation theorem identifying connected graphs with tree-like assemblies of their blocks; series consequences and five instances)
- **notation:** B is a *block species*: any species with B[U] = ∅ whenever |U| ≤ 1. K_B is the species of *B-assemblies* (§1). For a species F, F^• = X·F′ is F pointed at a point; R = K_B^• throughout. K_B^{blk} is K_B pointed at a block, K_B^{flag} pointed at a *flag* (a pair v ∈ S of a point and a block containing it). B_G is the species of *biconnected graphs*: graphs g on S with |S| ≥ 2 that are connected and stay connected after deleting any one vertex (for |S| = 2, the single edge). C is the species of connected graphs (C[∅] = ∅). E, E₂, E₃, E_{≥2}, L_{≥2} as usual; P the species of polygons (undirected cycles on ≥ 3 points). Z_F is the cycle index in power sums p₁, p₂, …; Z_F∘Z_G is plethysm.
- **standing:** Theorems 1–3, Lemmas A–D and Corollaries 5, 6 independently proved (§§2–4). *Relation to [block-dissymmetry](block-dissymmetry.md)*, integrated while this record was in progress: that record proves, for isomorphism-closed classes of graph blocks, the same root decomposition and dissymmetry (its Theorems 1, 2, with B^•(C^•) = C^•·B′(C^•)) and an inversion theorem not treated here. This record was derived concurrently and independently (neither read the other before integration). Its additions: the identities for an arbitrary block species, whose structures need not be graphs (hypertrees, ordered blocks, any B with B[0] = B[1] = ∅), with the graph case obtained by a separate realisation theorem (§4, maximal biconnected sets, every lemma proved); a separate witness. On every shared statement the two agree, including all shared numerical values; that is a second derivation, not a review. Computational evidence in [witness.py](../../research/structural-identities/block-decomposition/witness.py): 3 167 836 checks, 0 failures, about 3.5 minutes; four mutation families (six instances), all detected ([witness-output.txt](../../research/structural-identities/block-decomposition/witness-output.txt)). No second reader.
- **statement:** For every block species B:
  1. K_B^• ≅ X·E(B′(K_B^•)), by cutting at the root (Theorem 1); K_B^• is the unique solution of R ≅ X·E(B′(R)).
  2. K_B + K_B^{flag} ≅ K_B^• + K_B^{blk}, by the centre of the block–point incidence tree (Theorem 2). Moreover K_B^{flag} ≅ R·B′(R) and K_B^{blk} ≅ B(R), so
     **K_B + R·B′(R) ≅ R + B(R)**, that is, K_B = R + B(R) − R·B′(R) as virtual species, with R = X·E(B′(R)) (Corollary 5).
  3. For B = B_G, the map taking a connected graph to its blocks is a natural isomorphism C ≅ K_{B_G}, so 1 and 2 specialise to [block-dissymmetry](block-dissymmetry.md) Theorems 1, 2, with inverse the union of edges (Theorem 3). So C^• ≅ X·E(B_G′(C^•)) and C + C^•·B_G′(C^•) ≅ C^• + B_G(C^•); and for every subspecies B ⊆ B_G, the connected graphs all of whose blocks lie in B form a species isomorphic to K_B (Corollary 6).
  4. B = E₂ recovers [dissymmetry-trees](dissymmetry-trees.md) (flags are arcs, R is rooted trees); B = E_{≥2} gives hypertrees, equivalently block graphs; B = E₂ + P gives cacti; B = E₃ gives 3-uniform hypertrees (§5).
- **hypotheses:** B[∅] = B[1] = ∅ (B is otherwise arbitrary; its structures may have non-trivial symmetry and transport, e.g. L_{≥2}). Finite sets. K_B[∅] = ∅ and K_B[1] has one structure (no blocks). The identities are of species, so they hold for labelled series, cycle indices and type series alike.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, re-fetched and verified 8 December 2026; printed page = PDF leaf − 4), read in extracted text: §0.1 p. 3, which states the dissymmetry theorem for trees and says it was "inspired from the dissimilarity formula of Otter [259] and the work of Norman [257] and Robinson [282] on the decomposition of graphs into 2-connected components", with no statement or proof of a block decomposition; Theorem 2.15 (p. 39, substitution); Example 2.20 (p. 41, G = E(G^c)). The 2013 manuscript has no treatment of blocks. `bll-1998` §4.2, "Connected Graphs and Blocks", pp. 297–308, is known here by its title and page span only ([bll1998-contents-map](../realisations/bll1998-contents-map.md) §1); its body is not freely available, so what it states, in what generality and how it proves it, is `unknown`, and nothing here is attributed to it. Norman [257] and Robinson [282] are not admitted and were not read. Every argument below is written out and self-contained, including the graph theory of §3.
- **dependencies:** [block-dissymmetry](block-dissymmetry.md) (the graph case, concurrent; agreement noted above and in §4); [dissymmetry-trees](dissymmetry-trees.md) (the centre argument, here run on a bipartite tree, and the case B = E₂); [pointing](pointing.md) (F^• ≅ X·F′); [derivative-calculus](derivative-calculus.md) (B′[S] = B[S + {∗}]); [substitution-exercises](substitution-exercises.md) (G = E(G^c), so graphs = E(K_{B_G})); [species-descriptions](species-descriptions.md) §3 and [product-cancellation](product-cancellation.md) Corollary 5 (additive cancellation and the ring V, used to read Corollary 5 as determining K_B).

## 1. Assemblies of blocks

**Definition.** A B-assembly on a finite set U is a finite set β of pairs (S, s), S ⊆ U and s ∈ B[S], such that the *incidence graph* T(β) is a tree. T(β) is bipartite: one *point node* for each x ∈ U, one *block node* for each (S, s) ∈ β, and an edge x — (S, s) whenever x ∈ S. Transport along σ : U → V sends β to {(σS, B[σ|_S](s))}; T is transported with it, so K_B is a species.

Since B[S] = ∅ for |S| ≤ 1, every block node has degree ≥ 2, so the leaves of T(β) are point nodes. The edges of T(β) are exactly the flags. For U = ∅ there is no tree, so K_B[∅] = ∅; for |U| = 1 the only assembly is β = ∅. Counting nodes and edges of the tree, Σ_{(S,s) ∈ β} (|S| − 1) = |U| − 1; conversely a set β with this sum whose incidence graph is connected is an assembly (a connected graph with one more node than edges is a tree). The witness enumerates K_B this way, independently of the decompositions below.

## 2. The rooted decomposition

**Theorem 1.** *Independently proved.* K_B^• ≅ X·E(B′(K_B^•)) naturally. If R is any species with R ≅ X·E(B′(R)), then R ≅ K_B^•.

*Forward map (cut at the root).* Let (r, β) be a B-assembly rooted at r. Deleting the node r from T(β) leaves one component for each block (S, s) at r; deleting that block node as well leaves one component for each w ∈ S − {r}. Let V_w be the points and β_w the blocks of the component of w. Then (w, β_w) is a rooted B-assembly on V_w (a component of a tree is a tree), and the V_w, over all blocks at r and all their points w ≠ r, partition U − {r}. On the block (S, s), transport s along the bijection S → {V_w : w ∈ S − {r}} + {∗} that sends r to ∗ and w to V_w. The result is a B-structure on (set of classes) + {∗}, that is, a B′-structure on the set of classes. Send (r, β) to: the point r (the factor X); the set, over the blocks at r (the factor E), of (that B′-structure, together with the rooted assembly (w, β_w) on each class V_w) (the factor B′(K_B^•)).

*Inverse (glue).* Given r, and a set of B′(K_B^•)-structures on a partition of U − {r} into groups, each with a B′-structure on a set of classes and a rooted assembly on each class: map each class to its root and ∗ to r, transport each B′-structure along this map to a B-structure (S, s) with r ∈ S, and add (S, s) to the union of the classes' assemblies. The new incidence graph is the disjoint union of the classes' trees, joined through one new block node per group to the new point node r, each block node joined to r and to one root per class; that is a tree. Gluing and cutting are mutually inverse: cutting the glued assembly at r finds exactly the new blocks at r, and the component of each root is its class's assembly; gluing the cut assembly restores each block at r because the classes' roots are the w ∈ S − {r}.

*Naturality.* Both maps are defined from incidence alone and transport each B-structure along a bijection; relabelling along σ commutes with each step.

*Uniqueness.* In X·E(B′(R)) on a set of n points, the root uses one point and the R-structures live on non-empty classes of the remaining n − 1, so the degree-n component of X·E(B′(R)) depends only on R_0, …, R_{n−1}. If R ≅ X·E(B′(R)), then R_0 = ∅ and, by induction on n, R_n ≅ (K_B^•)_n, composing the given isomorphism with Theorem 1 in each degree.

*Boundaries.* n = 1: one rooted assembly, β = ∅, and X·E(B′(R)) on one point is X·E(∅) = X. B′(R) has no structure on ∅ because B′[∅] = B[1] = ∅; this is where B[1] = ∅ is used. If B[1] were non-empty, B′(R) would have a constant term and X·E(B′(R)) would not be defined as a species.

**Corollary (derivative form).** K_B′ ≅ E(B′(X·K_B′)), since K_B^• = X·K_B′ and X is cancellable. Labelled: K_B′(x) = exp B′(x K_B′(x)).

## 3. The dissymmetry identity

**Theorem 2.** *Independently proved.* K_B + K_B^{flag} ≅ K_B^• + K_B^{blk} naturally.

*Centre.* Let β be an assembly on U with |U| ≥ 2, and T = T(β). Every leaf of T is a point node (§1), so every longest path of T joins two point nodes; T is bipartite, so the path has even length 2D. Deleting all leaves of a tree with at least three nodes lowers its diameter by exactly 2, as in [dissymmetry-trees](dissymmetry-trees.md) §2; repeating this D times leaves exactly one node, the *centre* c(β), which is either a point or a block. For |U| = 1, T is one point node, its own centre. The centre is defined from T alone, so σ·c(β) = c(σ·β). Every node x ≠ c has exactly one neighbour nearer to c, its *parent*; for every flag (an edge of T), one endpoint is the parent of the other.

*Forward map.* The unpointed assembly β goes to its centre, a point-pointed or block-pointed assembly. A flag {x, y}, with y the parent of x, goes to the assembly pointed at x, a point or a block.

*Inverse.* An assembly pointed at its centre goes to the unpointed assembly; one pointed at any other node x goes to the flag {x, parent of x}.

*Why it is a bijection.* Nodes of T are points (K_B^•) and blocks (K_B^{blk}). The centre accounts for one node, and x ↦ {x, parent(x)} is a bijection from the other nodes to the edges of T, which are the flags. Since c is a single node, there is no central edge, unlike the trees of dissymmetry-trees, where a central edge forces a special case. Naturality follows from the naturality of the centre and of the parent.

**Corollary 5 (cutting the flags and blocks).** *Independently proved.*
- K_B^{flag} ≅ R·B′(R). Removing the edge {v, (S, s)} of T leaves the component of v, a rooted assembly (v, β_v), and the component of (S, s). In the latter, s with v sent to ∗ and each w ∈ S − {v} sent to the points of its branch V_w is a B′-structure on the classes {V_w}, each carrying the rooted assembly (w, β_w). The inverse glues back along v. Both are natural.
- K_B^{blk} ≅ B(R). Removing the node (S, s) leaves one branch V_w for each w ∈ S, rooted at w; s transported along w ↦ V_w is a B-structure on the set of branches.
- Hence **K_B + R·B′(R) ≅ R + B(R)**, R = X·E(B′(R)). Addition of species is cancellative ([species-descriptions](species-descriptions.md) §3), so this determines K_B up to isomorphism: K_B = R + B(R) − R·B′(R) in the ring V of virtual species ([product-cancellation](product-cancellation.md) Corollary 5).

*Series.*
- Labelled: k_B(x) = r(x) + B(r(x)) − r(x)·B′(r(x)), r(x) = x exp B′(r(x)).
- Cycle index: Z_{K_B} = Z_R + Z_B∘Z_R − Z_R·(Z_{B′}∘Z_R), with Z_{B′} = ∂Z_B/∂p₁ and Z_R = p₁·(Z_E∘(Z_{B′}∘Z_R)).
- Types: K̃_B(x) = R̃(x) + Z_B(R̃(x), R̃(x²), …) − R̃(x)·Z_{B′}(R̃(x), R̃(x²), …), with R̃(x) = x exp Σ_{k ≥ 1} Z_{B′}(R̃(x^k), R̃(x^{2k}), …)/k.

*Computational evidence (witness W1, W2, W4).* For B ∈ {E₂, E_{≥2}, E₂ + P, L_{≥2}, B_G} and n ≤ 6 (n ≤ 5 for L_{≥2}), and B = E₃ for n ≤ 5:
- cut and glue are mutually inverse bijections onto an independently enumerated X·E(B′(R));
- the centre map and its inverse are mutually inverse bijections, the centre is a single node in every case, and both cutting maps are bijections onto independently enumerated R·B′(R) and B(R);
- every map commutes with transport along (1 2) and (1 2 … n), which generate S_n.

The labelled formula equals the direct count for n ≤ 6 (n ≤ 7 for E₃, n ≤ 5 for L_{≥2}). For every cycle type λ ⊢ n ≤ 6 (≤ 5 for L_{≥2}), the brute-force number of assemblies fixed by a permutation of type λ equals z_λ·[p_λ]Z_{K_B} from the formula, with Z_B computed by brute force.

## 4. Connected graphs are assemblies of their blocks

Fix a graph g on U. Call S ⊆ U *biconnected* if g[S] ∈ B_G[S] (|S| ≥ 2, g[S] connected, g[S] − x connected for every x ∈ S). A *block* of g is a maximal biconnected set.

**Lemma A.** *Independently proved.* If S, S′ are biconnected and |S ∩ S′| ≥ 2, then S ∪ S′ is biconnected.
*Proof.* g[S ∪ S′] contains g[S] and g[S′], which are connected and meet, so it is connected. For x ∈ S ∪ S′, g[S − x] and g[S′ − x] are connected (or S − x = S when x ∉ S, and likewise for S′), and they still share a point of S ∩ S′ other than x. So g[(S ∪ S′) − x] is connected.

**Lemma B.** *Independently proved.* Every edge of g lies in exactly one block, and two blocks share at most one point.
*Proof.* An edge {a, b} is biconnected, so it lies in a maximal biconnected set. Two distinct blocks sharing two points would have a biconnected union (Lemma A) strictly containing one of them, contradicting maximality.

**Lemma C.** *Independently proved.* If g is connected and U ≠ ∅, then β(g) = {(S, g[S]) : S a block} is a B_G-assembly on U.
*Proof.* *Connected:* if |U| ≥ 2, every point lies on an edge and hence in a block. A path in g passes from edge to edge through shared points, and so gives a walk in T(β(g)) between any two point nodes. *Acyclic:* suppose T has a cycle x₁ S₁ x₂ S₂ … x_k S_k x₁, with k ≥ 2, distinct points x_i and distinct blocks S_i, and x_i ∈ S_{i−1} ∩ S_i (indices mod k). Let W = ∪ S_i. Then g[W] is connected, since consecutive S_i share x_i. Delete any y ∈ W. Each g[S_i − y] is connected and non-empty. Consecutive ones still share x_{i+1} unless y = x_{i+1}, which happens for at most one i, since the x_i are distinct. A cycle of connected pieces with at most one broken link stays connected, so g[W − y] is connected. |W| ≥ 3 by Lemma B. So W is biconnected and strictly contains S₁ (S₂ ⊄ S₁ by maximality, S₂ ≠ S₁), a contradiction.

**Lemma D.** *Independently proved.* Let β ∈ K_{B_G}[U] and let g be the union of the edges of its pieces. Then (i) every edge of g lies in exactly one piece, and each piece is the induced subgraph g[S]; (ii) every cycle of g lies inside one piece; (iii) the blocks of g are exactly the pieces; (iv) g is connected.

*Proof.*
- (i) An edge in two pieces S ≠ S′, or an edge of g inside S that belongs to a piece S′ ≠ S, gives two points a, b ∈ S ∩ S′, and then S — a — S′ — b — S is a 4-cycle in T(β).
- (ii) Let the cycle be x₀ x₁ … x_{m−1}, with the edge x_i x_{i+1} in the piece P_i. If not all P_i are equal, merge maximal cyclic runs of equal pieces, leaving k ≥ 2 runs with pieces Q₁, …, Q_k, consecutive ones (cyclically) distinct. Run j and run j + 1 meet at a point y_j ∈ Q_j ∩ Q_{j+1}, and the y_j are distinct points of the cycle. Then y₁ Q₂ y₂ Q₃ … y_k Q₁ y₁ is a closed walk in the tree T(β) of length 2k ≥ 4 that never immediately retraces an edge. No such walk exists in a tree: a node z of the walk farthest from y₁ is not y₁, and both its neighbours in the walk lie no farther from y₁, so both are z's unique neighbour towards y₁, which is a retraced edge.
- (iii) Each piece S is biconnected, since g[S] is the piece by (i). It is maximal: suppose W ⊋ S is biconnected. Since g[W] is connected, some edge e = {a, c} of g[W] has a ∈ S and c ∉ S. By (i), e lies in a piece S′ ≠ S. Since g[W] − a is connected, there is a path from c to S − {a} avoiding a; cut it at its first point s in S. Close it with a path from s to a inside g[S]. The result is a cycle through e (in S′) and through an edge of g[S] (in S), which contradicts (ii). Conversely, a block D of g contains an edge, which lies in some piece S. D and S are biconnected and share two points, so D = S by Lemma A and the maximality of both.
- (iv) A walk in T between point nodes gives a walk in g through the pieces, each of which is connected.

**Theorem 3.** *Independently proved.* g ↦ β(g) is a natural isomorphism C ≅ K_{B_G}, with inverse β ↦ ∪ β (the union of the pieces' edges).
*Proof.* Lemma C shows β(g) is an assembly. By Lemma B the blocks' edges cover g, so ∪ β(g) = g. By Lemma D, ∪ β is connected with β(∪ β) = β. Biconnectedness and maximality are invariant under relabelling, so both maps commute with transport. Boundaries: C[∅] = K_{B_G}[∅] = ∅; on one point, the single vertex and β = ∅.

**Corollary 6.** *Independently proved.*
- (a) C^• ≅ X·E(B_G′(C^•)). In words: a rooted connected graph is its root together with the set of blocks at the root, each block with the root deleted (a B_G′-structure) and a rooted connected graph hanging at each of its other points. Labelled: C′(x) = exp B_G′(x C′(x)). This can be inverted for the blocks: B_G′(y) = log C′(x) with y = x C′(x).
- (b) C + C^•·B_G′(C^•) ≅ C^• + B_G(C^•) (Theorem 2 with Corollary 5).
- (c) Graphs: G = E(C) (`bll-2013` Example 2.20, p. 41) ≅ E(K_{B_G}). So the species of graphs is determined by B_G through E, substitution, the derivative and the dissymmetry correction.
- (d) For any subspecies B ⊆ B_G (a transport-closed class of biconnected graphs, such as complete graphs, cycles, or K₂ alone), the connected graphs all of whose blocks lie in B form a subspecies of C, and Theorem 3 restricts to an isomorphism of it with K_B. This is because the block map and the union only move pieces whole.

*Computational evidence (witness W3, W4).*
- For every labelled graph on n ≤ 6 points: the definitional block computation (maximal biconnected subsets, by brute force) lands in the directly enumerated K_{B_G} exactly when g is connected. The edge union inverts it, the image is all of K_{B_G}[n] (1, 1, 4, 38, 728, 26 704 for n = 1..6), and the map commutes with (1 2) and (1 2 … n).
- Inverting (a) from the connected-graph counts gives the labelled block counts 1, 1, 10, 238, 11 368 for k = 2..6, equal to the brute-force count of biconnected graphs. This checks the labelled form b′(y) = log(y/R(y)) that [block-dissymmetry](block-dissymmetry.md) §7 lists as not separately checked.
- The formula's type counts of connected graphs, 1, 1, 2, 6, 21, 112 (n = 1..6), equal Burnside counts from brute-force fixed points (n ≤ 6), and canonical-form enumeration (n ≤ 5). Block types are 1, 1, 3, 10, 56 for k = 2..6, by Burnside and, for k ≤ 5, by canonical forms.

## 5. Instances

| B | K_B | R = X·E(B′(R)) | labelled n = 1..6 | types n = 1..6 |
|---|---|---|---|---|
| E₂ | trees | rooted trees, X·E(R) | 1, 1, 3, 16, 125, 1296 | 1, 1, 1, 2, 3, 6 |
| E_{≥2} | hypertrees (Berge-acyclic connected set systems), ≅ block graphs (blocks complete) | X·E(E(R) − 1) | 1, 1, 4, 29, 311, 4447 | 1, 1, 2, 4, 9, 22 |
| E₂ + P | cacti (every block an edge or a cycle) | X·E(R + Q(R)), Q = undirected paths on ≥ 2 points (P′) | 1, 1, 4, 31, 362, 5676 | 1, 1, 2, 4, 9, 23 |
| E₃ | 3-uniform hypertrees | X·E(E₂(R)) | 1, 0, 1, 0, 15, 0 (735 at n = 7) | 1, 0, 1, 0, 1, 0 (2 at n = 7) |
| L_{≥2} | assemblies of linearly ordered blocks | X·E(L(R)² − 1) | 1, 2, 18, 296, 7220 (n ≤ 5) | 1, 1, 4, 15, 75 (n ≤ 5) |
| B_G | connected graphs (Theorem 3) | rooted connected graphs | 1, 1, 4, 38, 728, 26 704 | 1, 1, 2, 6, 21, 112 |

All values in the table are computational evidence: both the formula of Corollary 5 and direct enumeration, with fixed points per cycle type, as in §3. The R column reads off B′ by the derivative; each reading is checked as an equality of cycle indices through degree 5 (witness W4c): E_{≥2}′ = E − 1; P′ is the species Q of undirected paths on ≥ 2 points (delete ∗ from a polygon through ∗); E₃′ = E₂; L_{≥2}′ ≅ L·L − 1 (cut a linear order of S + {∗}, |S| ≥ 1, at ∗ into a prefix and a suffix, not both empty).

- **E₂ and dissymmetry-trees.** A flag (v, {v, w}) is the arc v → w. So K_{E₂}^{flag} is A^→, K_{E₂}^{blk} is A^-, and Theorem 2 is the dissymmetry theorem A + A^→ ≅ A^• + A^- of [dissymmetry-trees](dissymmetry-trees.md). The centre there is a vertex or an edge of the tree, which is the centre here, a point node or a block node of the subdivided tree. So Theorem 2 needs no central-arc case. With B′ = X, Corollary 5 reads A + R² ≅ R + E₂(R) (`bll-2013` p. 3), and the labelled counts are Cayley's n^{n−2} (checked n ≤ 6).
- **E_{≥2}.** An E_{≥2}-assembly is a set system whose incidence graph is a tree. Replacing each set by the complete graph on it is Corollary 6 (d) for B = complete graphs ≅ E_{≥2}: hypertrees ≅ block graphs.
- **Cacti.** B = E₂ + P ⊆ B_G (an edge, or a cycle on ≥ 3 points), so by Corollary 6 (d) K_B is the species of connected graphs every block of which is an edge or a cycle.
- **E₃.** 3-uniform hypertrees exist only on odd n, since 2·(#blocks) = n − 1.

## 6. What is preserved and forgotten; weights

- The centre map of Theorem 2 does not change the assembly; it only moves the pointer, as in dissymmetry-trees. The cuts of Theorem 1 and Corollary 5 preserve every block other than those at the cut, and transport each block at the cut along a bijection. So each block's B-structure is kept up to the relabelling of its points by the classes hanging from them.
- **Weights.** *Independently proved (no finite check).* Let w be a weight multiplicative over blocks, w(β) = Π_{(S, s) ∈ β} ρ(s), with ρ transport-invariant on B. Then every map above preserves w, with B′ and B in the decompositions weighted by ρ through B′[S] = B[S + ∗]. So all identities hold for the weighted species B_ρ. For example, ρ(g) = t^{|edges of g|} on B_G gives connected graphs counted by edges, and ρ = t on every block counts assemblies by number of blocks. Weights not multiplicative over blocks, such as the diameter, are not covered.
- The type series of K_B is computed from Z_B, not from B̃ alone, as in the formula; already for trees, Otter's formula uses R̃(x²). Whether two block species with equal type series can give different K̃_B is not examined here.

## 7. Evidence and range

[witness.py](../../research/structural-identities/block-decomposition/witness.py) uses the standard library only and was written without reading earlier witnesses. Full output is in [witness-output.txt](../../research/structural-identities/block-decomposition/witness-output.txt). Its parts:
- W1, W2: the maps of §§2–3 and their naturality.
- W3: the graph theorem.
- W4: labelled counts, fixed points by cycle type, type counts, the inversion for blocks, and the derivative readings of §5 (W4c).
- W5, mutations, each detected:
  - dropping −R·B′(R) (for E₂ and B_G);
  - sending every flag to its point in the centre map (not injective);
  - computing "blocks" as 2-edge-connected components (15 connected graphs on ≤ 5 points fail: the labelled bowties, two triangles sharing a point, which are the only 2-edge-connected graphs with a cut vertex on ≤ 5 points);
  - B in place of B′ in the rooted equation (for E₂ and E_{≥2}).

Final run: 3 167 836 checks, 0 failures.

## 8. Open

- What `bll-1998` §4.2 states and proves, and whether it treats general B, weights or the dissymmetry form: `unknown` (no freely available copy).
- The inversion of [block-dissymmetry](block-dissymmetry.md) Theorem 4 (recovering Z_B from Z_C) for an arbitrary block species: its proof uses only the two equations, so it should transfer verbatim, but that is not checked here.
- A Burnside-ring (molecular) form of the block decomposition, extending the realisation in [molecular-algebra](../realisations/molecular-algebra.md), which lists block graphs and 2-connected decompositions as `unknown`.
- 2-connected graphs into 3-connected components (Tutte's decomposition) as a further species identity: not attempted. `bll-2013` cites a paper on labelled 3-connected graphs in its bibliography; it was not admitted or read.
- Multisort and noncommutative-weight versions (cf. [noncommutative-weights](noncommutative-weights.md)).
