# Investigation log: the arithmetic product of species (rectangles)

Investigation `structural-operations--arithmetic-product`. Append-only. Draws on library/laws/induced-cycle-arithmetic.md and library/laws/pointing.md at 6218b55 (provenance only).

## 2026-12-08 — frozen rule, before any record was written

**Question.** Neither admitted source defines, and no library record treats, the operation that puts a *rectangle* on the underlying set: two partitions π, ρ of U such that every block of π meets every block of ρ in exactly one point (so U ≅ π × ρ), with an F-structure on the set of blocks of π and a G-structure on the set of blocks of ρ. Call it F ⊡ G. (A search of library/ and research/ on 2026-12-08 for "arithmetic product", "rectang", "orthogonal partition" and "grid" found nothing; the operation is named in the literature outside the admitted sources as the *arithmetic product*, which is used here only as a name: no such work is admitted or read, and none is evidence.) Settle, with explicit natural maps: (1) transport and functoriality, the empty set and degree-0 behaviour; (2) unit X, zero, constants, commutativity, associativity, distributivity over +; (3) the labelled, type and cycle index series of F ⊡ G from those of F and G, with proofs; (4) the molecular form: F_a = X^a/H, G_b = X^b/K give X^{ab}/(H × K) in the product action; worked examples E_2 ⊡ E_2, L ⊡ L, E ⊡ E; (5) interaction with pointing and derivative; (6) interaction with Cartesian product and with the ordinary product; (7) cancellation: when F ⊡ G ≅ F ⊡ H forces G ≅ H.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-08) for the definitions of species, transport, the three series, pointing (Def. 2.31, p. 47) and Cartesian product (§2.3.2, p. 51), read in extracted text (`pdftotext -layout`; printed page = PDF leaf − 4). Library records drawn on: induced-cycle-arithmetic §1 (an i-cycle and a j-cycle give (i, j) cycles of length [i, j] under the product action), pointing. `bll-1998` is not accessible and is not cited.

**Accuracy and completeness rule.** Every assertion carries a standing. *Independently proved* only with the complete argument in the record, including n = 0 and the degree-0 parts F[∅], G[∅]. Natural isomorphisms are given with forward and inverse maps; `witness.py` checks each on explicit structure sets: image in the target, bijectivity, and naturality along generators of S_n. Series formulas are checked against values computed directly from explicit structure sets (fixed points counted on structures, orbits counted by union-find under S_n generators), never via the formula under test. Cancellation statements beyond what is proved are recorded as conjecture with their computational range. Mutations of the cycle-index rule must be detected. A finite check never upgrades a general claim; a contradicting check withdraws or corrects the statement, recorded here.

**Budget.** One working session (about three hours) and one integrated PR.

## 2026-12-08 — results against the frozen rule

**Sources read.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-08), extracted text, for definitions only (Def. 1.1 p. 5, §1.2, Def. 2.31 p. 47, §2.3.2 p. 51, §2.3.1 lines on connected components, p. 50, to confirm ⊡ is absent). Library records drawn on: induced-cycle-arithmetic §1, pointing §1, ch1-presentations §8, derivative-as-restriction §2. `bll-1998` not accessible.

**Method.** Read ⊡ in degree n as induction from S_a × S_b in the product action (§3 of the record); every series formula then follows from one induced-cycle-index computation and the product of cycle types. Associativity through a box species, so each bracket has its own explicit natural map. `witness.py` builds F ⊡ G from explicit rectangles and checks everything against explicit structure sets.

**Witness incidents (both corrected statements, recorded per the rule).** (1) The first run failed the unit law at n = 0 for L, S, ℘: X ⊡ F has no structure on ∅, so the law is X ⊡ F ≅ F_+, not F. The statement was corrected before the record was written; X is a unit exactly for species with F[∅] = ∅. (2) The first run expected 3 structures of E₂ ⊡ E₂ on a 4-set; rectangles are ordered pairs, so there are 6 (one orbit, stabiliser V₄). The test's expectation was wrong, not the construction. While writing §4, the degree-0 convention p_∅ ⊡ p_μ = 0 was found to be necessary (the empty product would give 1); the witness's (1, L) and (E, 1) pairs exercise it.

**Final run.** 511 751 checks, 0 failures, about 50 s; the two mutated cycle-index rules are exposed by 7 and 5 of 10 pairs. Output in witness-output.txt.

**Outcome.** Record library/laws/arithmetic-product.md. Cancellation in general remains a conjecture with its computed range; cycle-index cancellation unknown. Within budget: one session, one PR.
