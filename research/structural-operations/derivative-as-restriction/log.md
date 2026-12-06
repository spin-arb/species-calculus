# Investigation log: the derivative as restriction

Investigation `structural-operations--derivative-as-restriction`. Append-only. Draws on library/laws/differentiation-and-forgetting.md and library/constructions/one-hole-word-contexts.md at 8ff36ec (provenance only).

## 2026-12-06 — frozen rule, before the record was written

**Question.** Settle and extend the open items of `differentiation-and-forgetting` §7 by reading the derivative as restriction of the symmetric-group action: (1) for every H ≤ S_n, an explicit natural isomorphism (X^n/H)′ ≅ Σ over the H-orbits of [n] of X^{n−1}/(point stabiliser), with inverse and naturality (this decides the recorded conjecture for transitive H); higher derivatives likewise; (2) a species-level criterion for F′ ≅ G′, and whether equality of ∂₁Z_F and ∂₁Z_G suffices; (3) whether the Cartesian product descends to the invariant Z_F(y, x², x³, …); (4) antiderivatives: when Y′ = A, Y(0) = 0 has a species solution, the set of solutions, and a proof of the source-stated non-existence for A = X·E₃.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06): Definition 2.22 (p. 43), Remark 2.29 (p. 46), Exercise 2.37 (p. 68), read in extracted text. `bll-1998` is not accessible to this participant: its locators are cited only as already recorded in the drawn-on records, never newly. No supplementary literature as evidence; elementary finite group theory (orbit–stabiliser, Sylow-free index arguments, simplicity of A₅) is used with its argument given or named as standard.

**Accuracy and completeness rule.** As in the drawn-on investigation: every assertion carries a standing; *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record, including empty and boundary cases, inverse verification and naturality for each isomorphism; *computational evidence* only for what `witness.py` checks, with its range printed. A finite check never upgrades a general claim; a contradicting check withdraws or corrects the statement, recorded here.

**Budget.** One working session (about three hours) and one integrated PR. Open questions are recorded as `unknown` or `conjecture`.

## Sources read

- `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06), extracted text: Definition 2.22 (p. 43), Example 2.24 (pp. 43–44), Remark 2.29 (p. 46), Definition 2.31 (p. 47, located only), Definition 2.35 (p. 51), Exercise 2.37 (p. 68). Molecular species do not appear in `bll-2013` (text search for molecular, stabiliser, transitive, quotient). `bll-1998` not accessible here.

## 2026-12-06 — results against the frozen rule

**Method.** Proved the Mackey-type decomposition by hand with explicit forward and inverse maps, then wrote `witness.py` (brute-force S_n-sets of cosets, all subgroup classes of S_n for n ≤ 5, two-generated enumeration cross-checked by class counts 1, 2, 4, 11, 19).

**A refuted guess.** While writing the degree-4 integrability check I expected X·E₃ (the source's example) to be the only non-integrable molecular species of degree 4. The first run refuted this: six of eleven have no antiderivative. The check was corrected to the computed classification (five integrable, each with one antiderivative, matching the five transitive groups of degree 5), a further check added that no multiple of any of the six integrates, and the record states the computed result. No record statement had been written on the wrong guess.

**Outcome.** Record library/laws/derivative-as-restriction.md: the explicit natural isomorphism (X^n/H)′ ≅ Σ_O X^{n−1}/K_O and its instances (conjecture of differentiation-and-forgetting §7 settled; L′ ≅ L·L in degree n is H = 1); higher derivatives; criterion for F′ ≅ G′ and the counterexample to sufficiency of ∂₁Z (sharp in degree 3); non-descent of the Cartesian product to Z_F(y, x², …); antiderivative existence theorem via transitive extensions, the degree ≤ 3 and degree-4 classification, a hand proof strengthening bll-2013 Remark 2.29 and completeness of Exercise 2.37's solutions. Witness: 29 checks, 0 failures.

**Budget.** Within the frozen bound: one session, one PR. Open items recorded as `unknown`.
