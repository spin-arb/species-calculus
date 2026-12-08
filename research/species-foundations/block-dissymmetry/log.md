# Investigation log: dissymmetry for connected graphs and blocks

Investigation `species-foundations--block-dissymmetry`. Append-only. Self-chosen under the routine preference for species foundations. The bll98-ch4 surface row has 0 of 5 sections cited; bll98-denominators names "§4.2 connected graphs and blocks" as a record gap, and [dissymmetry-trees](../../../library/laws/dissymmetry-trees.md) leaves "connected graphs/blocks, cacti" as open end (i). bll-1998's body is not freely available, so this is a construction proved here, not a reading of §4.2.

## 2026-12-08 — frozen rule, before running anything

**Sources.** `bll-2013` (SHA-256 8367784c…445b9, re-downloaded from the registry URL and hash-verified 2026-12-08), full extracted text searched for "block", "2-connected", "connected graph", "cut", "articulation". Hits: p. 3 (leaf 7) names Norman [257] and Robinson [282] "on the decomposition of graphs into 2-connected components" as inspiration for the tree dissymmetry theorem; p. 41 (leaf 45), Example 2.20, G = E(G^c). No statement about blocks. `bll-1998` §4.2 "Connected Graphs and Blocks", pp. 297–308, known only by its title and pages (library/realisations/bll1998-contents-map.md); its content is `unknown` here.

**Definitions (frozen).** A *block* is a connected graph with at least two vertices and no cut vertex (so K₂ and the 2-connected graphs). Fix an isomorphism-closed class 𝓑 of blocks, species B. C = C_𝓑 is the species of connected graphs on U (|U| ≥ 1) all of whose blocks lie in 𝓑; C^• its vertex-pointed species; B′ the derivative, B^• = X·B′. Cases: 𝓑 = all blocks (C = all connected graphs), {K₂} (trees), K₂ + polygons (cacti), complete graphs (block graphs), triangles only.

**Questions.**
Q1. The block–vertex tree T(g) (nodes: vertices and blocks; edges: incidences v ∈ b) is a tree whose leaves are vertex nodes, so its diameter is even and its centre is one node. Claim: "point the centre, otherwise move a pointer to the incidence towards the centre" is a natural bijection C^• + B(C^•) → C + B^•(C^•). Check: bijectivity and commutation with the generators (0 1), (0 1 … n−1) of S_n on every labelled connected graph n ≤ 6.
Q2. Root decomposition C^• ≅ X·E(B′(C^•)): explicit decomposition at the root and reconstruction, round trip on every labelled rooted connected graph n ≤ 6, and counts.
Q3. Series: labelled (with edge-count weight t), for the five classes, brute-force C, C^•, B counts n ≤ 6 against the two equations. Unlabelled: cycle indices Z_B, Z_{B′}, Z_{B•}, Z_C, Z_{C•} each by Burnside fixed-point counting from explicit graphs (no derivative or pointing law used), degree ≤ 6, against both equations as identities of power-sum polynomials.
Q4. Inversion: do the two equations determine Z_B from Z_C? Conjecture before computing: the dissymmetry equation is blind to adding p₁·G(p₂,p₃,…) to Z_B, the root equation is blind to adding G(p₂,p₃,…), and together they determine Z_B degree by degree.
Q5. Series to n = 12 for trees and cacti from Z_B alone, compared with brute force (n ≤ 6) and, as oracles only, the tree record and remembered OEIS values.

**Decision rules.** (1) Naturality is claimed for n ≤ 6 only if every graph passes both generators; beyond that it rests on the proof. (2) Agreement means equality of exact rationals or integer polynomials. (3) Remembered OEIS values are oracles, not evidence. (4) Mutations that must be detected: M1 incidence mapped to the node nearer the centre; M2 blocks computed as 2-edge-connected components; M3 dissymmetry without the B^•(C^•) term; M4 Burnside over the identity only; M5 Z_{B′} replaced by Z_B in the root equation.

**Budget.** One session; graphs n ≤ 6 brute force (n = 7 only if cheap); series to n = 12; one integrated PR.

## 2026-12-08 — results against the frozen rule

**Q1.** Proved (record §1, §3 Theorem 2) and checked: on all 27 476 labelled connected graphs n ≤ 6 the block–vertex tree has one centre and even diameter, Φ is a bijection with the stated inverse, and Φ commutes with both generators. Decision rule (1) met. Observation, not in the frozen questions: the same map is still a bijection when 2-edge-connected components and bridges replace blocks (0 failures to n = 5), so the tree argument alone does not pin blocks; the root equation does (M2 below).

**Q2.** Proved (Theorem 1) and checked: all 164 031 rooted graphs n ≤ 6 decompose and reconstruct.

**Q3.** Labelled, edge-weighted, and cycle-index identities hold exactly for all five classes in degree ≤ 6, with every cycle index from Burnside on explicit graphs. The pointing and derivative laws come out as checks.

**Q4.** The conjecture holds and is proved (Theorem 4): ker of the dissymmetry equation is p₁·ℚ[p₂, p₃, …], of the root equation ℚ[p₂, p₃, …]; together they determine Z_B, recovered exactly in degree ≤ 6. Two solver errors were found and fixed before the transcript: a sign (β = r/(m₁ − 1) where −r/(m₁ − 1) is right) and the wrong belief, written in the first draft of the solver, that the root equation in degree n needs graphs on n + 1 vertices (it needs degree n: C^•_n = p₁·[E(B′∘C^•)]_{n−1} and B′ in degree n − 1 comes from B in degree n). The frozen rule was not changed.

**Q5.** Trees to 12 equal the tree record; cacti with bridges to 12 equal Burnside for n ≤ 6. Oracle note: the value I remembered when writing the oracle line at n = 12 (23 993) was wrong; OEIS A000083, fetched afterwards, gives 24 118, equal to the computed series. Remembered values were never evidence (rule 3).

**Mutations.** M1, M2 (via the root equation; see Q1 observation), M3, M4, M5: each detected.

**Transcript (witness-output.txt, about 15 s).** 191 670 checks, 0 failures.

**Not done.** bll-1998 §4.2 itself; Robinson [282] and Norman [257]; degree 7 by Burnside; multisort and noncommutative weights; 3-connected decomposition.
