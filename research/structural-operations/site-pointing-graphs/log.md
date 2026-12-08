# Investigation log: site pointing on graph-like species

Investigation `structural-operations--site-pointing-graphs`. Append-only. Draws on library/laws/species-differential-operators.md and library/laws/two-sort-function-species.md at fcbde4e (provenance only).

## 2026-12-08 — frozen rule, before any record was written

**Question.** `bll-2013` Exercise 3.30 (p. 108) is the one Chapter 3 exercise on an operation that no library record cites: Knuth-type equations relating the edge derivative ∂/∂Y of the edge-labelled graph species Γ, Γ_mult and Γ_R to the F-pointing E₂⟨⟨X ∂/∂X⟩⟩ in the vertex sort. Settle: (1) what E₂⟨⟨X ∂/∂X⟩⟩ means on a two-sort species (Exercise 3.29 defines it only for one sort); (2) explicit natural isomorphisms, with inverses, for 3.30 a i–iii; (3) whether the mechanism depends on graphs at all, i.e. for which "site" species Q and fibre species R the law R(Y)·∂_YΓ ≅ R′(Y)·(Q ×_X Γ) holds for Γ = Γ_{R,Q} (edges sent to Q-structures on the vertex set, an R-structure on each fibre); (4) the implied exponential, cycle-index and type series relations (3.30 b), and what types according to Y do to ∂_Y.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-08), extracted text: Example 3.32 (pp. 93–94), Definitions 3.25, 3.27, 3.30 (pp. 88–92), functorial composition (p. 88), Exercises 3.14 (pp. 103–104), 3.17 (pp. 104–105), 3.29 and 3.30 (pp. 107–108). Library records drawn on: two-sort-function-species §2 (cylindrical reading of 3.17 b), two-sort-species §1 (Φ_R = E(R(X)·Y) and its cycle index), species-differential-operators §9 (the step-i reading of 3.29 b iii). `bll-1998` is not accessible and is not cited. No supplementary literature as evidence.

**Accuracy and completeness rule.** Every assertion carries a standing: *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record, including empty and boundary cases, and for every isomorphism the forward and inverse maps, the inverse check and naturality; *computational evidence* only for what `witness.py` checks, with its range printed. Isomorphisms are checked as explicit maps: bijectivity on every (U, V) in range and equivariance under every pair (σ, τ) ∈ S_U × S_V — a direct naturality test, not a series comparison. A finite check never upgrades a general claim; a contradicting check withdraws or corrects the statement, recorded here.

**Budget.** One working session (about three hours) and one integrated PR. Open questions are recorded as `unknown` or `conjecture`.
