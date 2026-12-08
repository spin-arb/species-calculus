# Investigation log: compositional roots of species

Investigation `construction-discovery--compositional-roots`. Append-only. Draws on library/laws/substitution-cancellation.md at 61e1e95 (provenance only), whose §7 lists "Compositional roots, G∘G ≅ H∘H ⇒ G ≅ H?" as `unknown`.

## 2026-12-08 — frozen rule

Written before any proof, record or witness.

**Question.** Does G∘G ≅ H∘H (G[∅] = H[∅] = ∅) force G ≅ H, and more generally G^{∘r} ≅ H^{∘r}? Plan: reduce by a lowest-degree argument to homogeneous lowest components; decide the homogeneous case by a proof or a counterexample; record boundaries.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, re-fetched and verified 2026-12-08), extracted text: Definition 1.3 (p. 9), Definition 2.14 (p. 37, leaf 41), p. 42 (leaf 46: unit and associativity). `bll-1998` not accessible: anything it may state is `unknown`. Web search is a lead only.

**Accuracy rule.** Independently proved only with the complete argument in the record; computational evidence only for what witness.py checks, with its range printed; a finite check never upgrades a general claim; every mutation named in the witness must be detected.

**Budget.** One working session (about three hours), one integrated PR.

## Exploration and attempts

1. Reduction (proved, record §4). If G, H share the lowest component G_k and first differ in degree n, then for k ≥ 2 the first differing degree of G∘G is k² + n − k, where only the profile "outer G_k, one block G_n, k − 1 blocks G_k" differs: (G_k′∘G_k)·G_n vs (G_k′∘G_k)·H_n, closed by product cancellation. For k = 1 the degree-n difference is a·D + D(aX), closed by marks. The r-fold version iterates the profile analysis. So everything reduces to: A∘A ≅ B∘B for homogeneous A, B.
2. Transitive probes (proved, superseded). For H ≤ S_k transitive the only (H ≀ K)-invariant partition of [k²] into k-blocks is the column partition, so m_{A∘A}(H ≀ K) = m_A(K)·m_A(H)^{o(K)}. This determines the transitive part of A and settles the case where A has a structure with a transitive automorphism group, and gives nothing for A whose stabilisers are all intransitive (e.g. A = X^k).
3. Leading terms by group order, then by Ψ(K) = Σ_{S ≤ K} |fix S| descending (explored, abandoned). For the outer (linear) part D∘G the probe "K on columns" is triangular in this order: every image of K on an invariant partition has pointwise larger marks than [n]. For the inner part F∘A − F∘B the same probe sees faithful K-actions on single blocks with *fewer* fixed points (K = ⟨(12)⟩ on [4] acting on two rows as a double transposition), so the order fails for the inner part.
4. Order by Ψ ascending (explored, abandoned): fails for the outer part by the same example reversed. Conclusion: no single order of this kind serves both parts.
5. Cycle indices first (side result, not in the record): grading power-sum monomials by the size J of their non-p₁ part, the J-minimal difference of Z[Z] − Y[Y] comes only from the inner side, k·a^k·p₁^{k(k−1)}·(lowest part of Z − Y), because the outer side starts at J ≥ k·j. This suggested ordering by *support* (moved points) rather than by group order.
6. Small-support probes (proved, record §§1–3). A subgroup moving fewer than 2k points cannot move a block, so the outer structure is inert and contributes |F|; choosing K* of least support among the classes where the marks of the inner species differ, and letting it act inside one block, isolates m_G(K*) − m_{G′}(K*) with a positive coefficient. This proves more than asked: F∘G ≅ F′∘G′ with |F| = |F′| (same degrees) forces F ≅ F′ and G ≅ G′; roots follow because |A^{∘r}| determines |A|.

Exploratory computation (scratch, not kept as evidence; superseded by witness.py W5): A ↦ A∘A has no collision for k = 2 (24 values) and k = 3 (255 values); a k = 4 run over all {0,1}-multiplicities was stopped because the small probes of S₁₆ have too many invariant partitions.

## Results against the frozen rule

**Outcome.** Record library/laws/compositional-roots.md: uniqueness of compositional r-th roots for all species with G[∅] = ∅ and all r ≥ 1; the decomposition theorem for homogeneous substitutions with its necessary normalisation |F| = |F′|; small-support probes as the construction.

**Witness.** witness.py, 746 checks, 0 failures, about 30 s (witness-output.txt): W1 subgroup classes; W2 small-support mark identity against explicit structures (242 cases, including two-orbit groups in degree 8); W3 decomposition with a complete isomorphism invariant (133 pairs); W4 boundary collisions without the count hypothesis (2, both colouring instances); W5 squares in degree 3 (255 values). Mutations M1 (labelled counts as invariant) and M2 (partitions splitting the support omitted) detected. A first M2 was *not* detected, because with k ≤ 3 a small-support group has a single non-trivial orbit and no invariant partition can split it; the (2, 4) case with two-orbit groups was added before the final run. A first M3 (stabiliser orders as invariant) was also not detected in range and was removed rather than kept as a mutation that sees nothing.

**Budget.** Within the frozen bound.
