# enrichment-and-transport--weighted-multiplicative-certificates: investigation log (append-only)

## 2026-12-08 10:30Z: question, scope, frozen rules

**Question.** Run 20261208T101514Z-d60da2, preference: the handoff of #124 (library/laws/weighted-multiplicative-species.md §9, pinned at 65b448f). (1) Are the ten r = 2 survivors over ℕ[t] without a 2 × 2 certificate weight-multiplicative, and can a larger non-negative matrix over ℕ[t] certify them, or what obstructs that? (2) Which certificates work for r ≥ 3, and can an irreducible cubic over ℕ[t] be weight-multiplicative? (3) A combinatorial model for Example 8.

**Sources.** No new source reading: every definition is taken from weighted-multiplicative-species (which fixed them against `bll-2013` pp. 76–79, 88, SHA-256 8367784c…445b9). `bll-1998` not available; nothing asserted about it beyond *unknown*. External mathematics cited as standard (Newton's identities; the cycle/closed-walk count for traces of matrix powers; Möbius inversion).

**Hypotheses.** As in weighted-multiplicative-species: R = ℤ[t] with monomial weights, so ℕ[M] = ℕ[t] for the census; one sort (Theorem 3 there reduces k sorts to one); F_E weight-multiplicative iff φ_E(m_λ) ∈ ℕ[t] for all λ (Theorem 4), which for r = 2 is c₂ and all p_k in ℕ[t] (Theorem 6).

**Plan.** (a) An obstruction to trace certificates of every size (closed walks give necklace/Witt components). (b) A different certificate for all k: positive linear recurrences (a multiple of the characteristic polynomial with non-positive lower coefficients over ℕ[t]) or ℕ[t]-linear representations u A^k v. (c) r ≥ 3: what a certificate must control (the two-part m_{(a,b)}), census of cubics over ℕ[t] with t-degree ≤ 2. (d) Example 8 model, if time remains.

**Accuracy rule (frozen).** "Proved" only for an argument written in the record; a recurrence certificate counts as proof once its identity (polynomial multiple) and its initial values are verified exactly in the witness and the induction is written. Finite censuses are computational evidence. A survivor is never called weight-multiplicative on finite p_k alone.

**Witness rule (frozen).** witness.py, pure Python standard library, exact integer polynomial arithmetic, self-contained. Pass: every check passes and every named mutation is detected.

**Budget.** About three hours, to 13:30Z (lease to 14:26Z).

## 2026-12-08 10:50Z: attempt 1, routes and result

**Route 1, positive linear recurrences (failed, then explained).** An integer LP searched for a multiple of x² − c₁x + c₂ of the form x^m − Σ q_i x^{m−i} with q_i ∈ ℕ[t] (multiplier degree ≤ 16, t-degree ≤ 12). It was infeasible for all ten survivors, and also for the unweighted x² − 3x + 1. The reason is Descartes' rule: such a polynomial has one positive root, and these have two. Recorded as the Remark (b); not a dead end worth a separate row, since the obstruction is elementary.

**Route 2, necklace components (obstruction).** Closed walks factor as powers of primitive necklaces, so every matrix certificate has power sums p_n = Σ_{d|n} d·ψ^{n/d}(a_d) with a_d ∈ ℕ[t]. Computing the a_d from the power sums gives a negative component for survivor #1 at d = 2 and for #10 at d = 4. The other eight are non-negative to d = 60.

**Route 3, matrix search (eight survivors proved).** Exhaustive over diagonal splittings, then pair products from (p₂ − Σa_ii²)/2 factored over ℕ[t], then the higher traces. Free entries (facing a zero partner) were drawn from small sets. 3 × 3 certificates were found for seven survivors (#2, #3, #5, #6, #7, #8, #9). #4 had none with free entries of degree ≤ 4 and coefficients ≤ 2, and a 4 × 4 search (free entries in {0, 1, t, t²}) found one. Exploratory search code lived outside the repository. The certificates themselves are checked exactly in witness.py W3, and the search is not part of the evidence.

**Route 4, analytic positivity (exploratory only, not evidence).** Root expansions at t = 0 and t = ∞ alternate in sign for all ten, so Theorem 6 certifies none of them. A numerical scan of |t| = ρ (scipy, outside the witness) found the largest root modulus attained only at t = ρ for every survivor. This is consistent with p_k ≥ 0 asymptotically, but it is not a proof and is not cited as evidence. A numerical search for 3 × 3 real certificates of t-degree ≤ 2 for #1 found none (least-squares residual 0.39), which is also exploratory.

**Route 5, r ≥ 3.** Roots that are non-negative real series certify every m_λ (Theorem 6). Galois-conjugate linear roots 1 + θ_i t with θ a totally positive cubic integer give irreducible weighted cubics outside the earlier census bounds.

**Witness.** 404 checks, 0 failures, about 40 s; 5 mutations detected (witness-output.txt).

**Verdict (frozen).** Theorem 1, Corollary 2, Remark (a), (b), Proposition 3 (finite identities checked exactly), Theorem 6, Corollary 7 and Proposition 8: written proofs. Survivors #1 and #10: *unknown*, conjectured weight-multiplicative on p_k ≤ 3000. No second reader.
