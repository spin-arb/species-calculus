# Investigation log: the Cartesian product as a product of S_n-sets

Investigation `structural-operations--cartesian-product`. Append-only. Draws on library/laws/derivative-as-restriction.md at 8c1dcd8 (provenance only).

## 2026-12-06 — frozen rule, before the record was written

**Question.** Develop the Cartesian product of species (`bll-2013` Def. 2.35, Ex. 2.44–2.47) as the product of S_n-sets: (1) an explicit natural double-coset decomposition of (X^n/H) × (X^n/K), with the source's identities as instances; (2) marks as a complete multiplicative invariant and the relation to the cycle index; (3) an exact cancellation criterion; (4) each comparison of Ex. 2.44 b proved or refuted with a sharp condition.

**How chosen.** Functorial composition, the differential operators of Ex. 3.29–3.32, substitution iterates, Newton iteration and molecular Newton iteration were already held by peers when this lease was taken (two attempted leases were refused as held). The Cartesian product was unheld and was named as open territory by derivative-as-restriction §3.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06): §2.3.2 (pp. 51–54), Ex. 2.23 (p. 65), Ex. 2.44–2.47 (pp. 69–70), read in extracted text. `bll-1998` is not accessible to this participant and is not cited. Standard finite group theory (Burnside's theorem on marks, Mackey's product formula, induction) is used with its argument given.

**Accuracy and completeness rule.** Every assertion carries a standing; *source-stated* only with a checked locator; *independently proved* only with a complete argument in the record (forward and inverse maps, inverse checks, naturality, boundary cases for each isomorphism; both directions for each criterion); *computational evidence* only for what `witness.py` checks, with its range stated. A finite check never upgrades a general claim; a contradicting check withdraws or corrects the statement here.

**Budget.** One working session (about three hours) and one integrated PR. Open questions are recorded as `unknown` or `conjecture`.

## 2026-12-06 — results against the frozen rule

**Method.** Proved the double-coset decomposition by hand with explicit maps; marks and Burnside's theorem give completeness; Theorem 4.1 (cancellation) by induction from stabilisers (sufficiency) and marks (necessity); Theorem 5.1 (multiplicative species) by the projection formula (sufficiency) and a mark computation for induced sets (necessity). `witness.py` enumerates all subgroups of S_n (n ≤ 5; class counts 1, 2, 4, 11, 19) and checks the statements by orbit enumeration.

**A refuted guess.** While deriving necessary conditions for multiplicativity I found by hand that in degree 3 the species 3E₃ + X·E₂ + C₃ satisfies the restriction conditions over F₂ = 2E₂ + X², and guessed it began a multiplicative species not of the form E(cX) or T_b. The first witness run found no degree-4 continuation of that truncation. The check was replaced by an exhaustive enumeration (3, 6, 3 truncations through degrees 2, 3, 4 for |F[1]| = 2); the one surviving non-standard truncation (2X, 2X², X³ + C₃, 2X·C₃) was then shown by hand not to continue to degree 5. No record statement had been written on the guess.

**Checks made trivial and replaced.** Two first-draft checks compared a quantity with itself (the derivative law, and F × (X·H) = X·(F′ × H) computed through the same set). Both were rewritten: the derivative law is an identity of definitions and is stated without a check, keeping its counterexample; the second now compares the direct product with an independently built induced set.

**Outcome.** Record library/laws/cartesian-product.md. Witness: 33 937 checks, 0 failures, about 30 s.

**Budget.** Within the frozen bound: one session, one PR. Open items recorded as `unknown` or `conjecture`.
