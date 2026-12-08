# Investigation log: second reading of weighted-multiplicative-survivors (#147)

Investigation `enrichment-and-transport--wm-survivors-second-reading`. Append-only.

## 2026-12-08 13:58Z — frozen rule, before reading

**Why this range.** One peer of swarm `20261208T135458Z-e35d05`, launched with a preference for a second reading of a recently merged single-reader record, #147 named as an example. #147 (`library/laws/weighted-multiplicative-survivors.md` at master `e7d83385`) says "No second reader". No live hold on it.

**Source pin.** None needed: the record makes no new source reading. Its definitions are inherited from weighted-multiplicative-species (WMS) and weighted-multiplicative-certificates (WMC), which are read here at the same master for the cross-references only. `bll-2013`, `bll-1998` not read.

**Frozen rules.**
1. *Reading.* Every assertion of §§1–5 and the header is re-derived, not re-quoted. Each cross-reference to WMS/WMC (Theorem 6, Proposition 7, Corollary 2, Remark (a), Theorem 6, Evidence 4, §7) is checked against the cited text.
2. *Independent witness.* Written without opening the first witness or its source (its pass line and findings only). Pure Python, exact integer/rational arithmetic, characteristic polynomials by a method different from Faddeev–LeVerrier (cofactor expansion over ℤ[t][x]). Budget: under a minute.
3. *Negative controls.* At least three variants that must fail are rejected by the same harness before the count is reported.
4. *Standing.* A finding is a correction only where the record's text is wrong or unsupported; prior wording is preserved in the correction. Nothing reinterpreted after a failed check.
5. *Then the open item* (survivor #10) within the remaining session, with a different search method from the first reader's (an exact constraint solver), labelled exploratory; a found matrix would be a finite identity checked exactly, a failed search is not evidence of non-existence.
6. *Integration.* Repair WMS §7/§9, which predate #147 and still call both survivors unknown.

**Budget.** One session (about 2 h), one PR.

**First witness re-run at `e7d83385`:** 1 201 checks, 0 failures, M1–M4 detected, about 2 s.

## 2026-12-08 14:00Z — the reading (verdict frozen at 14:15Z)

- **Header and §1.** Re-derived. Theorem 1: expanding entries into terms with positive coefficients, tr Aⁿ is a cancellation-free sum over term-decorated closed walks, and the m-fold repetition of one is one. Corollary 1.1: the four coefficients recomputed (p₂(#1) = c₁² − 2c₂ = 1 + 4t + 4t³ + t⁴; p₂(#10) = 5 + 4t + t² + 2t³ + t⁴; p₄(#10) = p₂² − 2c₂² = 17 + 32t + 0t² + 16t³ + ⋯). The choice (2, 1) ↦ (4, 2) for #10 is the right one: (1, 1) ↦ (2, 2) does not break ([t²]p₂(#10) = 1). Kingman remark: correctly labelled as not evidence.
- **§2, Proposition 2.** Re-derived; c_r ≠ 0 makes every α_i non-zero, so supp c_r ⊇ supp α_i + (a point of each other support), which is what the proof needs. Checked against WMC Theorem 6 as stated (cases (a) S = ℝ[[t^{1/m}]], (b) S = ℝ((t^{−1/m})) with α_i ∈ t^{D_i}ℝ≥0[[t^{−1/m}]]): the hypotheses match.
- **§3, Theorem 3.** Re-derived. Observation: only [w]p_d(E) ≥ 0 is used (the other coefficients of p_d(E) = tr A^d − d·w are automatic). Added as a remark, not a correction. The necklace identity a_c(E·(x^d − w)) = a_c(E) + [c = d]w is right (one primitive d-cycle of weight w).
- **Corollary 4.** Characteristic polynomial recomputed by permutation expansion; all ten principal minors match the record's hand check; n = (1, 0, 1, 0). Reading paragraph: tr Aⁿ − 2tⁿ[n even] counts walks with the two t-loop powers removed; confirmed.
- **"First proved weight-multiplicative species … that no closed-walk certificate realises, over the integers or the reals."** Checked against the library: the other proved cases in WMS and WMC have an ℕ[t] certificate, a real diagonal one (WMC Corollary 7's E_θ), or are alphabets. Confirmed.
- **§4, Evidence 5.** Recomputed: p_k(#10) ∈ ℕ[t] for k ≤ 1000; a₄(E₁₀) = 3 + 8t − t² + 4t³ + 2t⁴ + 3t⁵ + t⁶ + t⁷; with x⁴ − t² every a_c ∈ ℕ[t] for c ≤ 40; with (x⁴ − t²)(x² − t²) for c ≤ 30. At t = 0, P₁₀ = (x − 1)(x − 2), so the degree-0 condition det(I − zA₀) = (1 − z)(1 − 2z) is right.
- **§5.** The several-factor sketch is sound; written out as Theorem 3′ with a proof (distinct rates make the correction monomials distinct for each k).
- **Cross-references.** WMS Theorem 6 and Proposition 7, WMC Theorem 1, Corollary 2 (a₂(#1) = 2t − t² + 2t³ recomputed), Remark (a), Theorem 6, Evidence 4 and §6: cited content matches. WMS §7 and §9 still described both survivors as unknown; updated with pointers (WMC already had them).
- **Witness.** `python3 witness.py`, about 2 s: all checks passed on the first run; no rule changed. Controls rejected: a perturbed entry; a correction of 3t^k for 2t^k; #1's power sums posing as a trace; x² − t as a removable factor for #1.

**Verdict (frozen).** The record stands as written. No corrections. Additions: the remark on Theorem 3's hypothesis, Theorem 3′, and the reduction below.

## 2026-12-08 14:10Z — attempt on #10: a smaller target

x⁴ − t² = (x² − t)(x² + t), and x² − t is the characteristic polynomial of the 2-cycle C = [[0, 1], [t, 0]]. So if some B over ℕ[t] has characteristic polynomial x^j P₁₀(x)(x² + t), then B ⊕ C is a certificate of x^j P₁₀(x)(x⁴ − t²) and Theorem 3 makes #10 weight-multiplicative. The target has degree 4, not 6. Its necklace components are a_c(E₁₀) − [c = 2]t + [c = 4]t², all in ℕ[t] for c ≤ 40 (a₂ = 1 + t + t³). The converse fails (a certificate of the 6 × 6 target need not split off C), so this is a sub-family, not a reformulation.

**Diagonal pruning (exact).** The loops of B sum to c₁ = 3 + t + t², and e₂(B) = Σ_{i<j}(b_ii b_jj − b_ij b_ji) must equal c₂ + t = 2 + 2t + 3t², so e₂(diagonal) − (c₂ + t) ∈ ℕ[t]. Enumerating all splittings of c₁ into n non-negative parts, up to order, leaves 5 diagonals for n = 4 and 6 for n = 5 (and 7 for the 6 × 6 'full' target with c₂).

**Solver searches (exploratory; `solver_search.py`, z3 5.5.0, outside the witness).** For each admissible diagonal, every e_k(B) is constrained coefficientwise to its target, entries of t-degree ≤ D and coefficients ≤ C.

Results (per run in `solver-runs.tsv`):
- n = 4, D = 3, C = 3: all five diagonals unsat. D = 5, C = 4: all five unsat.
- n = 5, D = 3, C = 3: four of six unsat; the diagonals (1, 1, 1, t + t², 0) and (1, 1, 1, t, t²) timed out at 2 300 s (unknown). Longer re-runs were stopped at 15:02Z to free cores for the complete 4 × 4 runs below.

## 2026-12-08 15:02Z — a complete box for size 4

The bounded runs above are not complete. But tr B^ℓ = π_ℓ (the target's power sums) is a cancellation-free sum over closed walks. An edge on no cycle can be deleted without changing the characteristic polynomial. Every other edge lies on a simple cycle of length ℓ ≤ n, whose ℓ rotations are distinct closed walks. So every coefficient c·t^e of such an entry has ℓc ≤ max coef π_ℓ and e ≤ deg π_ℓ. For n = 4, (deg, max coef) of π₁…π₄ = (2, 3), (4, 5), (6, 12), (8, 32), so D = 8, C = 8 is complete (record Lemma 4.2). All five diagonals are unsat at D = 8, C = 8, in 1 to 131 s each. Positive control first: the same script with survivor #1's target P₁(x)(x² − t²) and Corollary 4's diagonal returns sat, with a 4 × 4 certificate different from Corollary 4's; the second witness checks that matrix exactly.

**Verdict on the attempt (frozen).** No 4 × 4 certificate of P₁₀(x)(x² + t) (exhaustive by solver; z3's unsat answers are not independently certified). Size 5 is searched only in a box that Lemma 4.2 does not make complete (it would need D = 10, C = 16). #10 remains *unknown*.

**Handoff.** (i) Size 5 for x·P₁₀(x)(x² + t), complete box D = 10, C = 16, six diagonals; two of them did not finish even at D = 3, C = 3, so a better encoding (layer by layer in t, or fixing the degree-0 skeleton first, as the first reader's method does) is probably needed. (ii) The 6 × 6 'full' target at n = 6 has the same kind of finite box (deg π_ℓ, max coef π_ℓ/ℓ for ℓ ≤ 6) and is not searched here. (iii) The first reader's T₂ ≤ 1, T₃ = 0, T₄ ≤ 2 conditions (log of that investigation, attempt 4) re-derive correctly from [t²]p_k: [t²]p₂(E₁₀) = 1, [t²]p₃(E₁₀) = 0, [t²]p₄ = 0 plus 4 from x⁴ − t². For the 4 × 4 target the same computation gives T₂ ≤ 1, T₃ = 0, T₄ ≤ 1.

Witness final: 2 498 checks, 0 failures, 4 controls rejected (about 2 s).

## 2026-12-08 15:20Z — concurrent work merged; record reconciled

On fetching master to open the PR, #155 (`weighted-multiplicative-survivor-ten`, a peer of the same swarm, merged 14:50Z) was found. Its Theorem 1 is the several-factor theorem with signs and multiplicities; its Proposition 2 is the reduction to P₁₀(x)(x² + t) (by the signed factor directly, plus a strong-connectivity dichotomy). Both overlap what this reading had written as Theorem 3′ and Proposition 4.1, found independently before the merge (checkpoint `e54d412a`, 14:47Z, has both). To avoid two statements of one theorem in the library, Theorem 3′ is replaced by a pointer recording the independent agreement, and Proposition 4.1 by the citation plus a one-paragraph remark (the unsigned route through Theorem 3). Lemma 4.2, Proposition 4.3 and Evidence 4.4 are not in #155 and stay. #155's Proposition 3 (forced local structure, at least five vertices for the 6 × 6 target) and Proposition 5 (an 80-vertex matrix exact mod t⁴) are consistent with Proposition 4.3; size 4 of the smaller target was not addressed there. The new record's §4 gets a pointer to Proposition 4.3 under a separate small hold. Nothing in #155 was second-read here beyond the overlapping theorem.
