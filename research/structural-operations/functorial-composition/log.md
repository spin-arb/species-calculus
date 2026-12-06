# Investigation log: functorial composition

Investigation `structural-operations--functorial-composition`. Append-only. Draws on library/laws/derivative-as-restriction.md at 8c1dcd8 (provenance only; its orbit decomposition of a species and its open item "descent of functorial composition" are consumed).

## 2026-12-06 — frozen rule, before the record was written

**Question.** Develop the calculus of functorial composition F □ G (`bll-2013` Definition 2.40, p. 55) as *restriction of the F-action along the homomorphism ρ_n : S_n → S(G[n])*: (1) an explicit natural molecular decomposition of (X^m/K) □ G, with its structural consequences (kernel constraint on stabilisers); (2) its interaction laws with derivative, pointing, sum, Cartesian product and multisort composition, each proved or refuted by a smallest counterexample, including the exercises of §2.4 that bear on laws (Exercises 2.50, 2.51a, 2.53, 2.54, 2.55, 2.56a); (3) descent: whether □ descends, in either argument, to the invariant Z_F(y, x², x³, …) of differentiation-and-forgetting §6 (the open item of derivative-as-restriction §6), and whether it is determined at species level by cycle indices; (4) an inverse problem: what ℘ □ G determines about G.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06): §2.4 (pp. 55–59), Exercises 2.48–2.59 (pp. 71–73), Definitions 2.14, 2.22, 2.31, 2.35 as needed, read in extracted text (not image-checked). `bll-1998` is not accessible to this participant: no locator in it is newly asserted; whether it states any result below is recorded as unknown. Elementary finite group theory (orbit–stabiliser, Burnside's lemma, tables of marks) is used with its argument given in the record.

**Accuracy and completeness rule.** Every assertion carries a standing; *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record, including empty and boundary cases, inverse verification and naturality for each isomorphism; *computational evidence* only for what `witness.py` checks, with its range printed. A finite check never upgrades a general claim; a contradicting check withdraws or corrects the statement and is logged here. Exercise statements are source-stated; their solutions are this investigation's.

**Budget.** One working session (about three hours) and one integrated PR. Open questions are recorded as `unknown` or `conjecture`.
