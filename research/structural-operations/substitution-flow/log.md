# Investigation log: the flow of substitution iterates

Investigation `structural-operations--substitution-flow`. Append-only. Draws on nothing in the library beyond the record conventions; it is independent territory from the one-hole-context, derivative and noncommutative-weight investigations.

## 2026-12-06 — frozen rule, before the record was written

**Question.** For a species G with G[∅] = ∅, the iterates G⟨0⟩ = X, G⟨n+1⟩ = G∘G⟨n⟩ (`bll-2013` §2.2.1, p. 42) and Exercise 2.27 (p. 66: (L₊)⟨n⟩ = X·L(nX)). Settle: (1) an explicit natural isomorphism describing G⟨n⟩ for every n by levelled hierarchies, when |G[1]| = 1; (2) whether the dependence on n is polynomial at the level of species (genuine species T_k with G⟨n⟩ ≅ Σ_k C(n, k)·T_k), and what the polynomial continuation G⟨t⟩ is; (3) the flow law, the substitutional inverse G⟨−1⟩ and the infinitesimal generator (iterative logarithm) with its Julia/Aczél–Jabotinsky equations, at the level of all three associated series; (4) whether G⟨t⟩ is an R-weighted species in the sense of `bll-2013` Def. 3.6/3.9 with t a weight; (5) a bijective proof of Exercise 2.27; (6) sharp failure conditions (|G[1]| ≠ 1, G[∅] ≠ ∅).

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06), extracted text: Def. 1.20 (p. 22), Def. 1.21 (p. 23), §2.2.1 iterates (p. 42), Exercise 2.27 (p. 66), Defs. 3.2, 3.6, 3.8, 3.9 and Prop. 3.11 (pp. 76–80). `bll-1998` is not accessible to this participant: no locator of it is cited as read; where the 1998 book may treat iterates, that is recorded as `unknown`. No supplementary literature is used as evidence; classical facts about iterating x/(1−x) and e^x − 1 are used only as numerical oracles that the witness recomputes independently.

**Accuracy and completeness rule.** Every assertion carries a standing; *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record, including inverse verification, naturality and empty/boundary cases for each isomorphism; *computational evidence* only for what `witness.py` checks, with its range printed. A finite check never upgrades a general claim; a contradicting check withdraws or corrects the statement, recorded here.

**Budget.** One working session (about three hours) and one integrated PR. Open questions are recorded as `unknown` or `conjecture`.
