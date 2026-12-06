# Investigation log: functorial composition

Investigation `structural-operations--functorial-composition`. Append-only. Draws on library/laws/derivative-as-restriction.md at 8c1dcd8 (provenance only; its orbit decomposition of a species and its open item "descent of functorial composition" are consumed).

## 2026-12-06 — frozen rule, before the record was written

**Question.** Develop the calculus of functorial composition F □ G (`bll-2013` Definition 2.40, p. 55) as *restriction of the F-action along the homomorphism ρ_n : S_n → S(G[n])*: (1) an explicit natural molecular decomposition of (X^m/K) □ G, with its structural consequences (kernel constraint on stabilisers); (2) its interaction laws with derivative, pointing, sum, Cartesian product and multisort composition, each proved or refuted by a smallest counterexample, including the exercises of §2.4 that bear on laws (Exercises 2.50, 2.51a, 2.53, 2.54, 2.55, 2.56a); (3) descent: whether □ descends, in either argument, to the invariant Z_F(y, x², x³, …) of differentiation-and-forgetting §6 (the open item of derivative-as-restriction §6), and whether it is determined at species level by cycle indices; (4) an inverse problem: what ℘ □ G determines about G.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06): §2.4 (pp. 55–59), Exercises 2.48–2.59 (pp. 71–73), Definitions 2.14, 2.22, 2.31, 2.35 as needed, read in extracted text (not image-checked). `bll-1998` is not accessible to this participant: no locator in it is newly asserted; whether it states any result below is recorded as unknown. Elementary finite group theory (orbit–stabiliser, Burnside's lemma, tables of marks) is used with its argument given in the record.

**Accuracy and completeness rule.** Every assertion carries a standing; *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record, including empty and boundary cases, inverse verification and naturality for each isomorphism; *computational evidence* only for what `witness.py` checks, with its range printed. A finite check never upgrades a general claim; a contradicting check withdraws or corrects the statement and is logged here. Exercise statements are source-stated; their solutions are this investigation's.

**Budget.** One working session (about three hours) and one integrated PR. Open questions are recorded as `unknown` or `conjecture`.

## Sources read

- `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06), extracted text with `pdftotext -layout`, not image-checked: Definition 2.14 (p. 37), Definition 2.22 (p. 43), Definition 2.31 (p. 47), F^• = X·F′ (p. 48), Definition 2.35 (p. 51), §2.4 (pp. 55–59), Exercises 2.48–2.59 (pp. 71–73), §3.2.2 multisort remark (p. 88). `bll-1998` not accessible here.

## 2026-12-06 — results against the frozen rule

**Method.** Read □ as restriction along ρ_n : S_n → S(G[n]) and proved the double-coset decomposition with explicit φ, ψ; derived each law by hand, then wrote `witness.py`: species as functors on arbitrary finite label sets (so □, derivative, sum, product, Cartesian product and substitution compose literally), S_n-sets compared by stabiliser-class multisets.

**Slips caught by the witness.** (1) The first run of the higher-derivative check collided two derivative labels (both ∗); the witness now uses a fresh label per derivative. No record statement was affected. (2) The first version of the Exercise 2.55b check enumerated (E·E) □ (C·E) in degree 4 (2^24 structures) and was cut to degree 3. (3) Exercise 2.55b's extracted text says G(0) ≠ 0; substitution is defined only for G[∅] = ∅ (Definition 2.14), so the statement is proved under that hypothesis and the discrepancy is recorded as an observation, not image-checked.

**Outcome.** Record library/laws/functorial-composition.md: Theorem 1 (molecular decomposition by double cosets, kernel constraint); derivative law (F □ G)′ = F □ G′ with closed forms for graphs (G′ ≅ ℘ × G ≅ G_l, G^{(k)} ≅ 2^{C(k,2)}(℘^{×k} × G)) and relations; exponential law for ℘ and E^k with a two-sort form; Cartesian powers as composites via Stirling numbers; Exercises 2.50a, 2.51a, 2.53a–e, 2.54, 2.55a–c, 2.56a solved; descent to Z(y, x², …) fails in both arguments (settles the open item of derivative-as-restriction); Theorem 2: ℘ □ G ≅ ℘ □ G′ iff Z_G = Z_{G′}, with an explicit inverse recursion. Witness: 42 checks, 0 failures, about 6 s.

**Budget.** Within the frozen bound: one session, one PR. Open items recorded as `unknown`.
