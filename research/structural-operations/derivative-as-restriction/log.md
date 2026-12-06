# Investigation log: the derivative as restriction

Investigation `structural-operations--derivative-as-restriction`. Append-only. Draws on library/laws/differentiation-and-forgetting.md and library/constructions/one-hole-word-contexts.md at 8ff36ec (provenance only).

## 2026-12-06 — frozen rule, before the record was written

**Question.** Settle and extend the open items of `differentiation-and-forgetting` §7 by reading the derivative as restriction of the symmetric-group action: (1) for every H ≤ S_n, an explicit natural isomorphism (X^n/H)′ ≅ Σ over the H-orbits of [n] of X^{n−1}/(point stabiliser), with inverse and naturality (this decides the recorded conjecture for transitive H); higher derivatives likewise; (2) a species-level criterion for F′ ≅ G′, and whether equality of ∂₁Z_F and ∂₁Z_G suffices; (3) whether the Cartesian product descends to the invariant Z_F(y, x², x³, …); (4) antiderivatives: when Y′ = A, Y(0) = 0 has a species solution, the set of solutions, and a proof of the source-stated non-existence for A = X·E₃.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06): Definition 2.22 (p. 43), Remark 2.29 (p. 46), Exercise 2.37 (p. 68), read in extracted text. `bll-1998` is not accessible to this participant: its locators are cited only as already recorded in the drawn-on records, never newly. No supplementary literature as evidence; elementary finite group theory (orbit–stabiliser, Sylow-free index arguments, simplicity of A₅) is used with its argument given or named as standard.

**Accuracy and completeness rule.** As in the drawn-on investigation: every assertion carries a standing; *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record, including empty and boundary cases, inverse verification and naturality for each isomorphism; *computational evidence* only for what `witness.py` checks, with its range printed. A finite check never upgrades a general claim; a contradicting check withdraws or corrects the statement, recorded here.

**Budget.** One working session (about three hours) and one integrated PR. Open questions are recorded as `unknown` or `conjecture`.
