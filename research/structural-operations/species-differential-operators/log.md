# Investigation log: species differential operators

Investigation `structural-operations--species-differential-operators`. Append-only. Draws on library/laws/derivative-as-restriction.md and library/laws/differentiation-and-forgetting.md at 8c1dcd8 (provenance only).

## 2026-12-06 — frozen rule, before any record was written

**Question.** Make the generalized differential operators of `bll-2013` Exercises 3.29, 3.31 and 3.32 an operative calculus. For a polynomial species F (or a y-weighted one) the operator F(d/dX) sends G to t_Y[(E(X)·F(Y)) × G(X + Y)]; F(T ∂/∂X)G is the same before passing to types; F⟨⟨X d/dX⟩⟩G = (F·E) × G. Settle, with explicit natural isomorphisms where an isomorphism is claimed: (1) additivity, the operator law (F·K)(D) ≅ F(D)∘K(D), commutativity, and a species-level commutation relation F(D)(X·G) ≅ X·F(D)G + F′(D)G; (2) a Leibniz rule for F(D)(G·K) through F(Y₁ + Y₂); (3) a Mackey-type formula for (X^k/K)(D)(X^n/H), with the k-th derivative and E_k(D) as instances; (4) the source-stated cycle-index identities of Exercises 3.29, 3.31, 3.32 with independent proofs, and how the source's notation is to be read; (5) the exact condition for the exponential-series identity H(x) = F(d/dx)G(x) that Exercise 3.32 b(i) says holds for F = X^n and fails in general.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06), extracted text: §3.2 (pp. 84–94, in particular Definitions 3.24–3.25, the partial derivative and Definition 3.30 with formulas (3.15)) and Exercises 3.28–3.32 (pp. 107–109). `bll-1998` is not accessible to this participant and is not cited newly. No supplementary literature as evidence; elementary group actions (orbit–stabiliser, Burnside's lemma, marks determine finite G-sets) are used with their arguments given or named as standard.

**Accuracy and completeness rule.** Every assertion carries a standing: *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record, including empty and boundary cases, and for every isomorphism the forward and inverse maps, the inverse check and naturality; *computational evidence* only for what `witness.py` checks, with its range printed. Species-level isomorphism is checked by tables of marks over all subgroups of S_m (an exact test for finite S_m-sets), never by cycle index alone. A finite check never upgrades a general claim; a contradicting check withdraws or corrects the statement, recorded here.

**Budget.** One working session (about three hours) and one integrated PR. Open questions are recorded as `unknown` or `conjecture`.

## 2026-12-06 — results against the frozen rule

**Sources read.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06), extracted text: Def. 3.25 (p. 88), partial derivative and chain rule (p. 89), Example 3.28 (p. 91), Def. 3.30 and "polynomial in Y" (pp. 92–93), (3.15) (p. 94), Exercises 3.28–3.32 (pp. 107–109). `bll-1998` not accessible here.

**Method.** Reduced the source's two-sort definitions to orbit sets (F[n] × G[U + [n]])/S_n. Proved everything from two orbit lemmas (transitive quotient; fixed orbits) and a power-sum derivative lemma. Wrote `witness.py`: concrete species with transport, F(D)G from the definition, and isomorphism tested by tables of marks over every subgroup class of S_m.

**A corrected reading.** Exercise 3.29 b(iii) read with the source's stated falling factorial (step 1) disagreed with brute-force fixed-point counts in 9 cases (first: E₄ against E, σ of type (2, 2), 3/2 fixed points predicted instead of 1). It agreed in all cases with step i. The record states both, and treats the source notation's intent as unknown, since the reading is from extracted text.

**Witness incidents.** The first full run was too slow: graphs on up to seven labels. The graph range was restricted to F of degree ≤ 2 in §4 and §5, and the record's §10 states that range. A second run crashed in §1 with a KeyError: the witness's derivative transport copied the label map into a plain dict, losing identity on hole labels. This was a coding error, not a mathematical failure. It was fixed (Ext map) and the full witness was rerun.

**Outcome.** Full witness run after the fix: 693 checks, 0 failures (§1 121 operator-law and commutation checks; §3 273 molecular-formula checks; §4 step-i reading of Ex. 3.29 agreed in 15 cases, literal step-1 reading disagreed in 9; §5 criterion of §8 confirmed, the identity holding in 86 cases). Record library/laws/species-differential-operators.md. Within budget: one session, one PR. Open items are recorded as `unknown` in record §11.
