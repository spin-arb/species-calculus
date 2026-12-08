# structural-identities--yang-baxter-integer-roots: investigation log (append-only)

## 2026-12-08 03:55Z: question, scope, frozen rules

**Question.** library/laws/associative-multiplicative-species.md (merged #99, master dbfc92c) leaves Conjecture 6 open: every finite involutive braided β (set-theoretic Yang–Baxter solution in braid form, β² = 1, possibly degenerate) realises a polynomial P with integer roots, equivalently the walk counts p_n = **1**ᵀM_β^{n−1}**1** of its fixed-pair digraph D_β are sums Σ c_iⁿ of positive integers. Prove it, refute it, or sharpen it with proved partial results and extended exhaustive evidence.

**How chosen.** Routine preference for this run (20261208T034837Z-566006): the open conjectures and unproved identities of tonight's structural-identity records. Candidates read at dbfc92c: associative-multiplicative Conjecture 6; graph-equation-uniqueness Conjecture 7 (℘[2], n ≥ 5); derivative-calculus-second-reading open item (1). Conjecture 6 chosen: it is purely finite-combinatorial, so it can be attacked by proof and by exhaustive search, and it decides which multiplicative species carry associative coherence. Brief: no holds live, no recovery item.

**Sources.** No `bll-2013` text read; the statement is entirely internal to the dependency record. External mathematics: Coxeter presentation of S_n (standard), as in the dependency. Yang–Baxter literature is a lead only; a quick search (2026-12-08) found no Hilbert-series or degree result for degenerate involutive solutions.

**Accuracy rule (frozen).** "Proved" means an argument written in the record, every step locally checkable. Exhaustive computations are evidence with their bound stated. Recalled literature is labelled recalled.

**Witness rule (frozen).** Independent code (not importing the dependency's witness): enumerate involutive braided β, compute D_β, check the stated structural properties and the integer-root conclusion via exact power sums. Pass: zero failures, every named mutation detected.

**Budget.** About three hours of work (to about 07:00Z) within the 4-hour lease; one integrated PR. Anything unsettled stays open.

**Observation before planning (exploratory, a ≤ 4 via the dependency's enumerator).** In every solution, D_β has: every out-degree d(x) ≥ 1; in-degree = out-degree at each vertex; d constant along arcs; #{x : d(x) = c} divisible by c. These imply walks from x number d(x)^{n−1}, so p_n = Σ_c (N_c / c)·cⁿ: integer roots. Working plan: prove this degree regularity.

## 2026-12-08 04:00–04:20Z: attempt 1 (structure), result

**Exploration (not evidence).** Using the dependency's enumerator for |A| ≤ 4: (i) searched for a letterwise bijection N⁺(x) → N⁺(y) along arcs among σ/τ expressions in x, y, z of depth ≤ 2, and of the forms σ_e(z), τ_e(z), σ_z(e), τ_z(e) with e of depth ≤ 2: none works for every solution on 4 letters (some do on 3). (ii) Observed |σ_x^{−1}(x)| = d⁺(x), x ∈ τ_x(A), x ∈ σ_x(A), fixed ⇔ J constant (n ≤ 4), and |(σ_xσ_y)^{−1}(x)| = d(x) on arcs. (iii) Tested and rejected: σ_xσ_y = σ_xσ_x, σ_x = σ_y, equal images or kernels along arcs; injectivity of the Lemma 3 maps; existence of v with σ_v injective N⁺(x) → N⁺(y).

**Proved.** The head-letter map is a species morphism F_β → E(aX) for every solution (the guitar map, without non-degeneracy), hence symmetric fibres; arc transport (two instances of the braid relation with one fixed pair); σ_x(z) = x ⇒ arc whenever x ∈ τ_x(A) (braid relation on (t, x, z), comparing last letters); and the reduction: constancy of d⁺ along arcs implies integer roots, divisibility c | N_c and no sinks, by uniqueness of exponential sums against the multiplicative-species classification.

**Not closed.** Constancy along arcs itself. Every route tried either is circular through observation H (which turns C1 into |(σ_xσ_y)^{−1}(x)| = d(x)) or needs non-degeneracy.

## 2026-12-08 04:20–04:40Z: census

census.c written independently (not reusing the dependency's census.c). Labelled totals 1, 3, 19, 529, 16 201 reproduce the dependency's. Every listed statement: 0 failures for |A| ≤ 5. Controls: braid-breaking 2-cycle (|A| = 3) detected by J and most observations; perturbed p₃ detected by RED and INT. A first version of the program compared keys including an uninitialised p[0] (duplicate key rows); fixed before any recorded run. The mirror form of Lemma 4 was first coded with the wrong vertex; corrected before the recorded runs.

**|A| = 6.** Node counts 2, 12, 274, 38 594, 104 008 997; a row-0 relabelling break (verified to preserve the set of realised p-vectors for |A| ≤ 5) gives 15 573 345 at |A| = 5. Estimated ≥ 10¹¹ nodes at six letters; not attempted. No SAT/CP solver in the environment; installing one was not pursued.

**Witness.** witness.py: 1 679 checks, 0 failures, 3 of 3 controls (non-braided involution {(0,1) ↔ (1,1)}; reversed composition in J; a digraph with non-constant out-degree). The first control choice, {(0,0) ↔ (0,1)}, turned out to leave the J formula equivariant on generators although not braided; replaced, and the phenomenon noted in the record.

**Verdict (frozen).** Theorems 1, 5, Corollary 2, Lemmas 3, 4: written proofs. Theorem 6: exhaustive computation, |A| ≤ 5. Conjecture 7 (and the dependency's Conjecture 6) open. No second reader.
