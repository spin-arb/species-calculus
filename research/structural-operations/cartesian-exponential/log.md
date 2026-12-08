# Investigation log: the Cartesian exponential G^F (internal hom of species)

Investigation `structural-operations--cartesian-exponential`. Append-only. Draws on library/laws/functorial-composition.md, library/laws/induced-cycle-arithmetic.md, library/laws/derivative-as-restriction.md §2 (the cycle-index twins A, B) and library/laws/cartesian-product.md at origin/master 37752df (provenance only).

## 2026-12-08 — frozen rule, before any record was written

**Question.** Neither admitted source defines, and no library record treats, the species G^F whose structures on U are *all functions* F[U] → G[U], transported by conjugation (σ·φ = G[σ] ∘ φ ∘ F[σ]⁻¹). A search of library/, research/, docs/ and frontier/deltas on 2026-12-08 for "internal hom", "cartesian closed", "exponential object", "topos", "right adjoint", "G^F" and "presheaf" found nothing; `frontier.py evidence exponential` returned only series uses of the word. Settle: (1) transport, boundary degrees, cardinality; (2) whether G^F is the exponential for the Cartesian product (Hom(H × F, G) ≅ Hom(H, G^F), natural), with explicit curry, uncurry and evaluation; (3) exponent laws with explicit natural maps, and which tempting laws fail; (4) examples among the 2013 species (End, ℘, E^k, graphs, ℘□F); (5) interaction with functorial composition, derivative and cardinality restriction; (6) the three series: whether Z_{G^F} is determined by Z_F, Z_G (with proof), whether the type series is determined by type series; (7) what the exponential says about natural transformations and subspecies, and whether the species G^F is determined by the cycle indices of F and G.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, re-fetched and verified 2026-12-08), extracted text (`pdftotext -layout`; printed page = PDF leaf − 4), for definitions and the species used: Def. 1.1 (p. 5), End and its transport (p. 10), the series (§1.2), Def. 2.35 Cartesian product (p. 51), Def. 2.40 functorial composition and Example 2.41 graphs (p. 55), (2.27) ℘ = E·E and Prop. 2.42 (p. 56). `bll-1998` not accessible and not cited.

**Accuracy and completeness rule.** Every assertion carries a standing. *Independently proved* only with the complete argument in the record, n = 0 included. Natural isomorphisms are given with forward maps (and inverses where not evident); `witness.py` builds G^F literally as all functions and checks image, bijectivity and naturality on all of S_n for n ≤ 3 and on generators for n = 4. Series formulas are compared with fixed points counted on explicit structures, never via the formula under test; two mutated fixed-point rules must be detected. Counterexamples are exhibited on explicit structure sets. A finite check never upgrades a general claim.

**Budget.** One working session (about two hours) and one integrated PR.

## 2026-12-08 — results against the frozen rule

**Method.** The whole record rests on one observation: 𝔹 is a groupoid, so the presheaf exponential is pointwise (conjugation needs σ⁻¹). Every law is then a pointwise set-function law transported by conjugation, and the series follow from the cycle structure of F[σ] (Prop. 2.42).

**Witness incident (recorded per the rule).** The first run stopped in §7: A^A has 8⁸ structures in degree 3, beyond the literal-construction cap, and §§1, 6 had silently skipped such degrees. Corrected by (i) counting fixed points of a subgroup K on G^F directly as K-equivariant maps over explicit K-orbits and stabilisers of F[n] (`exp_marks`), itself cross-checked against the literal construction wherever that is built (808 checks), and (ii) printing the list of degrees where G^F was built literally. No statement changed.

**Additions during the work.** (G^F)′ = (G′)^{F′} on the nose (derivative is precomposition with U ↦ U + {∗}); added to the witness (§5) before the record was written.

**Final run.** 46 873 checks, 0 failures, about 6 s; both mutated fixed-point rules detected (by 12 and 14 of 24 pairs). Output in witness-output.txt.

**Outcome.** Record library/laws/cartesian-exponential.md. Within budget: one session, one PR.

## 2026-12-08 — addition while writing §6

Reading mark-calculus (to cite marks) showed the cycle-index result is one case of a general one: φ_K(G^F) = |Hom_K(Res_K F, Res_K G)|, so every section-closed marks invariant is compatible with G^F (proof in the record, by mark-calculus Cor. 2.2). Proved, not witnessed separately beyond the cyclic and full-group cases already checked. One sentence of §4 was withdrawn before integration: it claimed End is not a functorial composite, which is false since every species G ≅ G □ E•; the record now asks only about composites with the same F.
