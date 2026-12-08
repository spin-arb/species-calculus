# Investigation log: species that commute under substitution

Investigation `construction-discovery--commuting-species`. Append-only. Draws on library/laws/compositional-roots.md and library/laws/substitution-cancellation.md at c4f3601 (provenance only); compositional-roots §5 lists "commuting species (G∘H ≅ H∘G)" as not done.

## 2026-12-08 — frozen rule

Written after a short exploration (below, attempts 1–2) and before any proof text, record or witness.

**Question.** For a species G with G[∅] = ∅, which species H with H[∅] = ∅ satisfy G∘H ≅ H∘G? Is the centraliser of G = X + G_k + ⋯ (G_k ≠ 0, k ≥ 2) exactly its iterates and whatever fractional iterates exist, or are there commuting species of another kind?

**Hypotheses to test.** (i) A lowest-degree normal form for every G = X + G_k + ⋯. (ii) For *free* G (every component a multiple of Xⁿ, i.e. Z_G depends on p₁ only), the cycle-index centraliser is one-dimensional, and commuting species are free with series commuting with g. (iii) For non-free G: observation only, unless a proof appears.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9), extracted text: Definition 1.3 (p. 9), Definition 2.14 (p. 37), Theorem 2.15 (p. 39; part c proved in library/laws/substitution-exercises.md §1 d), associativity and unit (p. 42). `bll-1998` not accessible: anything it states is `unknown`. Formal iteration of one-variable power series is classical; it is used with its short proof written out, not cited as a source.

**Accuracy rule.** Independently proved only with the complete argument in the record; computational evidence only for what witness.py checks, with its range printed; finite checks never upgrade a general claim; every mutation named in the witness must be detected; no conjecture written as a result. Computer-algebra "solve" output is not evidence unless every equation is re-substituted and checked (attempt 2).

**Budget.** One working session (about three hours), one integrated PR.

## Exploration and attempts

1. Linearisation (proved, record §2). If H and H̃ both commute with G = X + G_k + ⋯ and first differ in degree n, the difference D = H_n − H̃_n satisfies D′·G_k ≅ G_k′·D (virtual species), from the degree n + k − 1 component. The kernel of D ↦ D′G_k − G_k′D is not zero for n ≠ k: it contains G_k·C for every virtual C with C′ = 0 (e.g. C = 2E₂ − X², cycle index p₂). So the one-variable proof of uniqueness of commuting series does not transfer by itself.
2. A false lead, recorded so it is not repeated. A sympy computation of the cycle-index centraliser of X + X² (unknown coefficients degree by degree, `solve` for the new unknowns) reported a free parameter at p₁²p₂ (and more, counted by partitions without parts 1) through degree 9, which looked like "exotic" commuting series G^{[τ]} with a p₁-free time τ. Re-substituting the solution showed that `solve` had silently dropped an equation not involving the target unknowns: at degree 7 the residual condition is −c = 0. With the check added, the parameter dies. For L₊ = X/(1 − X) the same parameter is killed at degree 6. Conclusion: no evidence for exotic commuting series; the Lie-algebra argument below explains why, for free G.
3. Lie-algebra argument (proved for free G, record §3). Plethystic substitution f ↦ f∘H is a continuous automorphism of ℚ[[p₁, p₂, …]] commuting with the Adams maps p_i ↦ p_{ij}; its logarithm is a derivation δ_W with δ_W(p_i) = W[p_i]. Commuting automorphisms of this unipotent kind have commuting logarithms. For free G the logarithm is decoupled, δ_V(p_i) = v(p_i), and [δ_V, δ_W] = 0 becomes v(p₁)∂₁φ + Σ_{i≥2} v(p_i)∂_iφ = 0 for φ = W/v(p₁). Expanding φ in powers of p₁ with coefficients in ℚ[[p₂, p₃, …]] and inducting upward on the power of p₁, each coefficient lies in the kernel of D′ = Σ_{i≥2} v(p_i)∂_i, which is ℚ (leading operator Σ p_i^k ∂_i is injective on non-constant homogeneous polynomials: look at the top power of one variable). So φ is constant.
4. Species level for free G (proved, record §3 Theorem 4). A species commuting with G has a commuting cycle index (Theorem 2.15 c), hence a p₁-only cycle index, hence is free; free species are determined by their series, and one-variable commuting series are determined by their x^k coefficient. With c_k = 1 the iterates exhaust the centraliser.
5. Species-level witness (W4). A first version of W4d asserted that no *virtual* H₅ solves the degree-6 equation for the exotic truncation X + 2X² + 2X³ + 2X²E₂; that assertion failed (a virtual H₅ exists, as the cycle-index computation of attempt 2 predicted, the obstruction coming at degree 7). The check was corrected to what the record uses: a genuine continuation needs H₅ = 0 (its series has no x⁵ term), and then the degree-6 marks differ. The first W2 margin rule (projection exact up to N − 3) also failed: unknowns of weight m are only constrained near weight k·m or later, so the witness reports the exact range reached instead.
6. Locators checked against the re-fetched PDF (SHA-256 matches): Definition 2.14 (p. 37), Theorem 2.15 a, c (p. 39), Definition 2.22 (p. 43), the Leibniz rule (p. 46). A first draft cited Proposition 2.25 for Leibniz; corrected.

## Results against the frozen rule

**Outcome.** Record library/laws/commuting-species.md: normal form for every G = X + G_k + ⋯; the linearisation and why it does not suffice; rigidity of the cycle-index centraliser of free G via the logarithm of plethystic substitution; classification of the species centraliser of free G (iterates exactly when c_k = 1); non-free G left as observation O1 and `unknown` at the species level.

**Witness.** witness.py, 1048 checks, 0 failures, about 50 s (witness-output.txt): W1 (32 cases), W2 (8 species, weights ≤ 14), W3 (5 series, degree 14), W4a (918 checks), W4b, W4c (exhaustive range), W4d. Mutations M1, M2, M3 detected.

**Budget.** Within the frozen bound.
