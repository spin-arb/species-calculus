# The dissymmetry identity for connected graphs and blocks

- **id:** `block-dissymmetry`
- **kind:** law (two natural isomorphisms with forward and inverse constructions, naturality and boundaries; their series corollaries; an inversion theorem with its kernels)
- **notation:** A *block* is a connected graph with at least two vertices and no cut vertex (K₂ and the 2-connected graphs). 𝓑 is an isomorphism-closed class of blocks and B its species (B[U] = blocks in 𝓑 on vertex set U, so B[U] = ∅ for |U| ≤ 1). C = C_𝓑 is the species of connected graphs on U, |U| ≥ 1, every block of which lies in 𝓑; C^• = X·C′ its vertex-pointed species. B′ is the derivative, B^• = X·B′ (a block with a distinguished vertex). Z_F is the cycle index in power sums p₁, p₂, …; ∘ is substitution (plethysm), ∂₁ = ∂/∂p₁.
- **standing:** independently proved (§§1–4); computational evidence in [witness.py](../../research/species-foundations/block-dissymmetry/witness.py) (191 670 checks, 0 failures; mutations M1–M5 each detected; transcript [witness-output.txt](../../research/species-foundations/block-dissymmetry/witness-output.txt)). One reader; no second reader. Not compared with bll-1998 §4.2, whose text is not available here.
- **statement:**
  1. (root decomposition) C^• ≅ X·E(B′(C^•)), naturally.
  2. (dissymmetry) C + B^•(C^•) ≅ C^• + B(C^•), naturally, by a centre map on the block–vertex tree.
  3. (inversion) Given Z_C, the two equations together determine Z_B; neither alone does. The dissymmetry equation is blind exactly to adding p₁·G(p₂, p₃, …) to Z_B; the root equation exactly to adding G(p₂, p₃, …).
- **hypotheses:** 𝓑 closed under isomorphism; graphs simple and finite; C[∅] = ∅. Nothing else: any class of blocks gives a class of connected graphs and conversely the class C_𝓑 is closed under taking blocks.
- **sources:** `bll-2013` (SHA-256 8367784c…445b9) p. 3, §0.1, names "Norman [257] and Robinson [282] on the decomposition of graphs into 2-connected components" as what inspired the tree dissymmetry theorem (extracted text, leaf 7); p. 41, Example 2.20, G = E(G^c) (leaf 45). The manuscript states nothing about blocks. `bll-1998` (Cambridge University Press 1998, printing "transferred to digital printing 2004") §4.2 "Connected Graphs and Blocks", pp. 297–308, is known here only by its title and pages ([bll1998-contents-map](../realisations/bll1998-contents-map.md)); whether it states 1–3 in this form, and with which proof, is `unknown`. The arguments below are self-contained; the decomposition of graphs into blocks and the block–cut-vertex tree are classical graph theory, cited by bll-2013 only through [257] and [282], which were not read.
- **dependencies:** [dissymmetry-trees](dissymmetry-trees.md) (the special case 𝓑 = {K₂}, §5 below); [pointing](pointing.md) and [derivative-calculus](derivative-calculus.md) for Z_{F′} = ∂₁Z_F and Z_{F^•} = p₁∂₁Z_F (used only in §4; the witness computes all five cycle indices independently by Burnside); [substitution-exercises](substitution-exercises.md) for G = E(G^c).

## 1. The block–vertex tree

For a connected graph g on U, two edges are *equivalent* when equal or on a common cycle; the classes' edge sets with their endpoints are the blocks of g. Two distinct blocks share at most one vertex (otherwise their union would contain a cycle through edges of both), and a vertex lies in two blocks exactly when it is a cut vertex.

**The tree T(g).** Nodes: the vertices of g and the blocks of g. Edges: the incidences (v, b) with v ∈ b. T(g) is connected because g is. It is acyclic: a cycle v₁ b₁ v₂ b₂ … v_k b_k v₁ (k ≥ 2, the v_i distinct, the b_i distinct) gives, by joining v_i to v_{i+1} inside b_i, a cycle of g using edges of b₁ and b₂, which would make them one block.

**Lemma 1.1.** For |U| ≥ 2 every leaf of T(g) is a vertex node, every path between leaves has even length, and so T(g) has even diameter and a single central node c(g). For |U| = 1, T(g) is one vertex node.

*Proof.* A block node b has degree |b| ≥ 2 in T. Paths in T alternate vertex and block nodes, so a path between two vertex nodes has even length; a longest path joins two leaves. A tree of diameter 2r has exactly one centre, the middle node of every longest path. ∎

The centre is defined from g alone, so σ·c(g) = c(σ·g) for every relabelling σ. Write d(x) for the distance in T(g) from node x to c(g).

## 2. The species identifications

Each term of the identities is a species of graphs with something distinguished.

- C^•[U] = {(g, v)}: g ∈ C[U], v ∈ U.
- B(C^•)[U] ≅ {(g, b)}: g ∈ C[U], b a block of g. *Forward:* a B(C^•)-structure is a partition of U, a rooted C-graph on each class, and a block b ∈ 𝓑 on the set of roots; glue to the graph g = b ∪ (the pieces). *Inverse:* delete the edges of b from g; each component contains exactly one vertex of b (a path outside b between two vertices of b would put edges outside b on a cycle with edges of b), so the components are the pieces, rooted at their vertex of b. The blocks of the glued g are b together with the blocks of the pieces (a cycle cannot leave a piece except through its root, which it would have to cross twice), so g ∈ C_𝓑 exactly when b and all pieces are in 𝓑-classes.
- B^•(C^•)[U] ≅ {(g, b, v)}: as above with a distinguished vertex v ∈ b, i.e. an incidence of T(g).
- C[U] = {g}.

Each identification is built from incidence and blocks only and therefore commutes with transport.

## 3. The isomorphisms (independently proved)

**Theorem 1 (root decomposition).** C^• ≅ X·E(B′(C^•)).

*Forward.* (g, r) ↦ r together with the set of blocks b₁, …, b_k of g containing r, where each b_i is read as a B′-structure on b_i − {r} (B′[V] = B[V + {∗}], with r in the role of ∗) whose every vertex w ∈ b_i − {r} carries the piece P(w): the component of w in g minus the edges of b_i, rooted at w. *Inverse:* take the union of the edges. *Why it is a bijection:* by §2 the pieces at the vertices of one block are disjoint and contain no other vertex of that block; pieces of different blocks at r are disjoint because r is the only common vertex of b_i and b_j and every path from b_i − {r} to b_j − {r} passes through r (otherwise b_i and b_j would lie on a common cycle). So {r} and the pieces partition U, union recovers g, and every right-hand structure glues to a graph whose blocks at r are exactly the b_i. *Natural:* built from blocks and components. *Boundary:* |U| = 1 gives r with the empty set of blocks, X·E(0) = X.

**Theorem 2 (dissymmetry).** Φ : C^• + B(C^•) → C + B^•(C^•), defined on the nodes of T(g) by
- the centre c(g) (a vertex or a block) ↦ g unpointed;
- any other node x ↦ the incidence (v, b) formed by x and its neighbour one step nearer the centre;

is a natural isomorphism, with inverse g ↦ c(g), (g, b, v) ↦ whichever of v, b is farther from c(g).

*Proof.* In a tree with a single centre, each non-central node has exactly one neighbour nearer the centre, and each edge {x, y} has d(x) ≠ d(y) (T is bipartite between vertex and block nodes, and distances to c differ by one along an edge), so its farther endpoint is the unique non-central node mapped to it. Hence nodes ↔ {centre} + edges. By §2, nodes of T(g) are the C^•- and B(C^•)-structures over g and edges are the B^•(C^•)-structures over g. Naturality: c, d and incidence commute with relabelling (§1). *Boundary:* |U| = 1: 1 = 1 + 0. |U| = 2: g = K₂, T is v₁ – b – v₂ with centre b; g ↦ b; (b, v_i) ↦ v_i. ∎

The usual tree proof has to choose between a central vertex and a central edge and needs arcs to absorb the second case; on the block–vertex tree the centre is always a node, so no orientation enters. Only the centre argument uses that the decomposition is into blocks: the same map is a bijection for 2-edge-connected components with bridges in place of blocks (witness observation, 0 failures to n = 5), but there Theorem 1 fails, because two 2-edge-connected components cannot share a vertex, so the free substitution B(C^•) overcounts (mutation M2: both series identities fail).

## 4. Series and inversion (independently proved)

**Corollary 3.** With B^•(y) = y·B′(y):
- labelled: c^•(x) = x·exp(b′(c^•(x))), c(x) = c^•(x) + b(c^•(x)) − c^•(x)·b′(c^•(x));
- cycle index: Z_{C^•} = p₁·(Z_E ∘ (Z_{B′} ∘ Z_{C^•})), Z_C = Z_{C^•} + Z_B ∘ Z_{C^•} − Z_{B^•} ∘ Z_{C^•};
- types: C̃^•(x) = x·exp(Σ_{k≥1} H(x^k)/k) with H(x) = Z_{B′}(C̃^•(x), C̃^•(x²), …), and C̃(x) = C̃^•(x) + Z_B(C̃^•(x), …) − Z_{B^•}(C̃^•(x), …).
- weights: any weight that is a product over blocks of a transport-invariant block weight (e.g. t^{#edges}, t^{#blocks}) is carried by both isomorphisms, since they change neither g nor its blocks; replace B by B_w.

**Theorem 4 (inversion).** Write ψ(Y) = (Y − p₁∂₁Y) ∘ Z_{C^•}. The dissymmetry equation reads ψ(Z_B) = Z_C − Z_{C^•}, and the root equation depends on Z_B only through ∂₁Z_B.
- (a) Because Z_{C^•} = p₁ + (higher degree), Y ↦ Y ∘ Z_{C^•} is invertible degree by degree, and on p_λ the operator Y ↦ Y − p₁∂₁Y multiplies by 1 − m₁(λ), m₁ the number of parts 1. So ker ψ = span{p_λ : m₁(λ) = 1} = p₁·ℚ[p₂, p₃, …].
- (b) ker ∂₁ = ℚ[p₂, p₃, …] (m₁ = 0).
- (c) The kernels meet in 0, so Z_C (with Z_{C^•} = p₁∂₁Z_C) determines Z_B: coefficients with m₁(λ) ≠ 1 from the dissymmetry equation in degree |λ|, those with m₁(λ) = 1 from the root equation in degree |λ|. Neither equation alone suffices: for each class tested, adding p₁p₂, p₁p₃, p₁p₂², −2p₁p₂p₃ to Z_B leaves the dissymmetry equation exact and breaks the root equation, and adding p₂, p₃, p₂², p₂p₃/3 does the reverse (witness Q4).
- (d) Labelled specialisation: only λ = 1ⁿ occurs, m₁ = n ≠ 1 for n ≥ 2, so either equation alone determines the labelled block counts b_n from the c_n.

Whether the type series C̃ alone determines B̃ is not claimed.

## 5. Specialisations

| 𝓑 | B | consequence |
|---|---|---|
| {K₂} | E₂ (B′ = X, B^• = X²) | C^• = X·E(C^•) (rooted trees), C + (C^•)² ≅ C^• + E₂(C^•): the tree dissymmetry of [dissymmetry-trees](dissymmetry-trees.md), with T(g) the subdivision of g; a central block node is the tree's central edge, and an incidence (edge, endpoint) is an arc |
| K₂ and polygons | E₂ + Σ_{k≥3} P_k, Z_{P_k} = Z(D_k) | cacti with bridges; witness checks Z(D_k) against Burnside on polygons, k ≤ 6 |
| complete graphs | Σ_{k≥2} E_k | block graphs |
| triangles | E₃ (B′ = E₂) | triangular cacti, C^• = X·E(E₂(C^•)), empty in even degree |
| all blocks | all 2-connected graphs and K₂ | all connected graphs |

## 6. Evidence

[witness.py](../../research/species-foundations/block-dissymmetry/witness.py) (own code, standard library; about 15 s), frozen rule in [log.md](../../research/species-foundations/block-dissymmetry/log.md):

- Q1: on every labelled connected graph n ≤ 6 (27 476 graphs): T(g) has one centre and even diameter, Φ is a bijection with the stated inverse, and Φ commutes with (0 1) and (0 1 … n−1), hence with all of S_n.
- Q2: every rooted labelled connected graph n ≤ 6 (164 031) decomposes as in Theorem 1 and the union recovers it; injectivity plus the equal counts of Q3 give bijectivity in these degrees.
- Q3: for the five classes of §5, brute-force labelled counts weighted by t^{#edges} satisfy both labelled equations exactly to n = 6; the five cycle indices Z_C, Z_{C^•}, Z_B, Z_{B^•}, Z_{B′} are each computed by Burnside fixed-point counting on explicit graphs (Z_{B′} from B in one degree higher), and both cycle-index equations hold exactly in degree ≤ 6. The pointing and derivative laws come out as checks, not inputs.
- Q4: Theorem 4's solver recovers Z_B in degrees ≤ 6 from Z_C and Z_{C^•} for all five classes; kernel perturbations behave as in (c).
- Q5: from Z_B alone, type series to n = 12: trees 1,1,1,2,3,6,11,23,47,106,235,551 (equal to the tree record); cacti with bridges 1,1,2,4,9,23,63,188,596,1979,6804,24118 (rooted: 1,1,3,8,26,84,297,1066,3976,15093,58426,229189), equal to Burnside for n ≤ 6.
- Values n = 1..6, labelled: connected graphs 1,1,4,38,728,26704, blocks 0,1,1,10,238,11368; cacti 1,1,4,31,362,5676; block graphs 1,1,4,29,311,4447. Unlabelled: connected graphs 1,1,2,6,21,112, blocks 0,1,1,3,10,56; block graphs 1,1,2,4,9,22.
- External oracles only (OEIS, fetched 2026-12-08): A001349 (connected graphs), A002218 (blocks), A000083 (cacti, offset 0, including 24118 at n = 12) agree.
- Mutations detected: M1 inverse to the nearer node; M2 2-edge-connected components in place of blocks; M3 dissymmetry without B^•(C^•); M4 Burnside over the identity only; M5 Z_B in place of Z_{B′}.

These are finite checks; the theorems rest on the proofs.

## 7. Open

- bll-1998 §4.2 itself: its statement, proof and tables (Appendix 2 may tabulate graphs and blocks) once a lawful copy is available.
- Robinson's inversion [282] and Norman [257]: not read; whether Theorem 4 matches their procedure is `unknown`.
- The labelled form b′(y) = log(y/R(y)), R the compositional inverse of c^•, follows from Theorem 1 (put y = c^•(x)) but was not separately checked.
- Degree 7 and beyond (853 connected graphs, 468 blocks unlabelled) by Burnside: not computed.
- Multisort and noncommutatively weighted versions, and decomposition of blocks into 3-connected components: not attempted.
