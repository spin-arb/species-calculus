# Investigation log: the flow of substitution iterates

Investigation `structural-operations--substitution-flow`. Append-only. Draws on nothing in the library beyond the record conventions; it is independent territory from the one-hole-context, derivative and noncommutative-weight investigations.

## 2026-12-06 — frozen rule, before the record was written

**Question.** For a species G with G[∅] = ∅, the iterates G⟨0⟩ = X, G⟨n+1⟩ = G∘G⟨n⟩ (`bll-2013` §2.2.1, p. 42) and Exercise 2.27 (p. 66: (L₊)⟨n⟩ = X·L(nX)). Settle: (1) an explicit natural isomorphism describing G⟨n⟩ for every n by levelled hierarchies, when |G[1]| = 1; (2) whether the dependence on n is polynomial at the level of species (genuine species T_k with G⟨n⟩ ≅ Σ_k C(n, k)·T_k), and what the polynomial continuation G⟨t⟩ is; (3) the flow law, the substitutional inverse G⟨−1⟩ and the infinitesimal generator (iterative logarithm) with its Julia/Aczél–Jabotinsky equations, at the level of all three associated series; (4) whether G⟨t⟩ is an R-weighted species in the sense of `bll-2013` Def. 3.6/3.9 with t a weight; (5) a bijective proof of Exercise 2.27; (6) sharp failure conditions (|G[1]| ≠ 1, G[∅] ≠ ∅).

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06), extracted text: Def. 1.20 (p. 22), Def. 1.21 (p. 23), §2.2.1 iterates (p. 42), Exercise 2.27 (p. 66), Defs. 3.2, 3.6, 3.8, 3.9 and Prop. 3.11 (pp. 76–80). `bll-1998` is not accessible to this participant: no locator of it is cited as read; where the 1998 book may treat iterates, that is recorded as `unknown`. No supplementary literature is used as evidence; classical facts about iterating x/(1−x) and e^x − 1 are used only as numerical oracles that the witness recomputes independently.

**Accuracy and completeness rule.** Every assertion carries a standing; *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record, including inverse verification, naturality and empty/boundary cases for each isomorphism; *computational evidence* only for what `witness.py` checks, with its range printed. A finite check never upgrades a general claim; a contradicting check withdraws or corrects the statement, recorded here.

**Budget.** One working session (about three hours) and one integrated PR. Open questions are recorded as `unknown` or `conjecture`.

## Sources read

- `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06), extracted text: Def. 1.20 (p. 22), Def. 1.21 (p. 23), Def. 2.14 (p. 37), Thm 2.15 and Def. 2.16 (p. 39), §2.2.1 iterates and associativity (p. 42), Exercise 2.27 (p. 66), Defs. 3.2–3.9 (pp. 76–79), Prop. 3.11 (p. 80). Printed pages from the running heads of the extracted text. `bll-1998` not accessible here.

## 2026-12-06 — results against the frozen rule

**Method.** Proved the levelled-hierarchy isomorphism by induction on the number of levels, with forward map, inverse and naturality; derived the binomial (Newton) form by compressing the set of used levels, which transport does not touch. Obtained the flow law by polynomial identity from integer associativity, and the generator equations by differentiating the flow law. Then wrote `witness.py` (standard library; explicit structures with transport for G₊ ∈ {E≥2, L≥2, X², E₂}; truncated cycle-index algebra with plethysm, degree ≤ 6).

**A corrected expectation.** I first intended to model G⟨t⟩ as a Q[t]-weighted species with weight Ω°(P_H, t) (strict order polynomial of the node tree) on each hierarchy H. That model gives the right labelled series. It gives the wrong cycle index, because a σ-fixed hierarchy can carry levellings that σ does not fix (E₊, |U| = 4, n = 3, σ = (12)(34): 24 against 20). Separately, a weight is raised to the c-th power in the Adams terms (Def. 3.9). The record therefore uses the binomial form Σ C(t, k) T_k with t fixed by Adams substitutions, and states the failure of both weighted readings (§1 fixed points, §4). No record statement was written on the weighted model.

**Witness bugs fixed before any record statement.** (i) The oracle recursion for the generator of eˣ − 1 tried to solve its first coefficient from a degenerate equation (factor (m − 3)/2 at m = 3); the normalisation λ₂ = ½ is now fixed and later coefficients solved from x^{m}, m ≥ 4. (ii) The Exercise 2.27 decoder dropped trivial levels on singleton pieces; it now recurses through every level. Neither affected the mathematics.

**Outcome.** Record library/laws/substitution-flow.md: Theorem 1 (G⟨n⟩ ≅ Σ C(n, k) T_k, natural, with inverse; finite differences genuine; contact and polynomial degree bound; fixed-point formula through quotient trees), Theorem 2 (flow law for rational parameters; inverse; roots; uniqueness), Theorem 3 (forward/backward generator equations and cycle-index Julia equation; failure of the single-term form; λ(L₊) = X²; λ(E₊) through degree 3 molecularly), t as multiplicity versus weight, a bijective proof of Exercise 2.27, failure conditions. Witness: 182 checks, 0 failures.

**Budget.** Within the frozen bound: one session, one PR. Open items recorded as `unknown`.
