# structural-identities--weighted-plethysm: investigation log (append-only)

## 2026-12-08 01:10Z: question, scope, frozen rules

**Question.** Is the weighted multisort plethysm Z_{F(G)} = Z_F((Z_G)_ℓ) (bll-2013 p. 90, the second "b)", called (3.14 b′) in the library; Proposition 3.11 e′, p. 80, whose proof the source defers to its reference [22] Ch. 4) true for weighted m-sort F and weighted k-sort G₁, …, G_m, with which hypotheses, and can its proof be written out completely? Launch preference: structural identities and natural isomorphisms.

**Why this.** Fresh brief at master bef7553: the one recovery item (PR #71) is held by its owner and its remedy is not independently takeable; every bll-1998 row is obstructed for content (no freely available copy). Within the 2013 rows the series of substitution is the one Ex. 3.20 c item recorded as open (weighted-multisort-operations §9.1, §10: "the full summation is not written out, and k > 2 sorts are not witnessed"), and derivative-calculus Theorem 8.1 (c) is conditional on it (its §7). Both deltas of 2026-12-07 name it as next.

**Sources read.** bll-2013 pinned PDF (SHA-256 verified on fetch), extracted text of pp. 76–80, 88–91, 106. bll-1998 not read.

**Accuracy rule (frozen).** "Proved" means an argument written in the record, every step checkable locally. Standard facts used (egf of a product and of E_p(A⁺), class sizes in S_n) are named as standard. Finite checks are evidence only.

**Witness rule (frozen, before the first run).** Pure Python, no third-party packages, written without reading earlier witnesses. Left side from the literal substitution species (Definition 3.25 with the transports of weighted-multisort-operations §1.3), fixed points tested by transport; right side by plethysm of separately brute-forced cycle indices with weights raised in R. Required: equality for at least one-sort and two-sort outer species, two- and three-sort inner species, non-monomial inner weights; Lemma 3 directly; corollaries (a), (b), the latter by orbit enumeration; the boundary G(0) ≠ 0. Negative controls that must fail: unraised weights; Remark 3.10's variable substitution with weights 1 + t, 2s; cycle lengths not multiplied. Pass: every check passes and every control fails.

**Budget.** To about 03:30Z (lease to 05:10Z).

## 2026-12-08 01:20Z: attempt 1, result

**Route.** Read Z_A as the exponential series of A^♮ (structures with a fixing automorphism, weight w·x^σ). Then (F(G))^♮ decomposes over the cycles of the induced permutation of classes into ℓ-cyclic G-structures (Lemma 3: series (1/ℓ)(Z_{G⁺})_ℓ, by distinguishing one class: the data are an ordered partition, ℓ − 1 bijections, an automorphism ρ of the first class and a ρ-fixed structure), with the F-structure summed out as a function φ_F of the cycle type alone. E_p and z_λ then reassemble Z_F. No dead end on the way; the one design choice was to count the fibres of f by weighted cardinality rather than seek a natural isomorphism, which is recorded as not done (record §8).

**Witness, first runs.** (1) Crash: the transport of a cyclic order on the empty set (an F with a structure on the empty 3-set) took min of an empty sequence; fixed, no statement affected. (2) Two controls misbehaved at size ≤ 3: the Remark 3.10 positive control failed because the inner cycle index was truncated at N/ℓ before rescaling (a witness bug; fixed); the control "x_{i,r} ↦ x_{i,r+ℓ−1}" agreed with the truth at size ≤ 3 because it coincides with x_{i,ℓr} whenever ℓr ≤ 3; replaced by the control "cycle lengths not multiplied", which bites. Every plethysm check passed on the first run.

**Final runs.** size ≤ 3: 49 checks, 2 144 coefficients; ≤ 4 (default): 49 checks, 5 205 coefficients, about 2 s; ≤ 5: 49 checks, 14 128 coefficients, under 9 minutes. 0 failures, all controls rejected.

**Verdict (frozen).** Theorem 1, Lemma 3, Corollary 2 and the boundary §4: written proofs. The natural-isomorphism lift of the decomposition: unknown. No second reader.
