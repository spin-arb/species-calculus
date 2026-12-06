# Investigation log: species powers F^(α)

Investigation `enrichment-and-transport--species-powers`. Append-only. No drawn-on records: the existing laws (noncommutative weights and evaluation, derivative, forgetting) were read for conventions only.

## 2026-12-06 — frozen rule, before the record was written

**Question.** For a weighted species F_w = E(F^c_w) (bll-2013 Exercise 3.10) the power F_w^(α) gives each structure s the weight w(s)·α^{c(s)}, c(s) its number of connected components. Settle, with explicit constructions: (1) the structural identity F^(α) = E(X_α)∘F^c = E((F^c)_α) as weighted species, and from it independent proofs of the series formulas of Exercises 3.10 a–c, e and 3.12 b, through the Adams operations ψ_k of Definition 3.9 and the necklace identity Σ_{k|n} k λ_k(α) = α^n; (2) the exact defect of F^(α)·F^(β) against F^(α+β) (Exercise 3.10 d) at the levels of species, cycle index, types and labelled series, with the smallest witness and a characterisation of when it vanishes; (3) a species-level reading of F^(−1)·F (Exercise 3.12): its fixed-point inventories, the identity Z = ψ₂Z_F by an equivariant cancellation, and whether any genuine species has that cycle index; (4) the value of λ_n(−1) and the source statement of Exercise 3.12 a; (5) a bijective proof of λ_n(αβ) = Σ_{dk=n} λ_d(α^k) λ_k(β) (Exercise 3.10 e, f) on Lyndon words; (6) an executable witness.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06), extracted text: Definitions 3.2–3.9, Proposition 3.11, Examples 3.12–3.13 (pp. 76–80), Exercises 3.7 (pp. 96–97), 3.10–3.12 (pp. 100–102); page images rendered where a reading is in doubt. `bll-1998` is not accessible to this participant and is not cited. No supplementary literature as evidence; standard facts (Möbius inversion, Burnside's lemma, Chen–Fox–Lyndon factorisation as stated in Exercise 3.7 d) are named where used.

**Accuracy and completeness rule.** Every assertion carries a standing: *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record, including empty and boundary cases, inverse verification and naturality for each isomorphism; *computational evidence* only for what `witness.py` checks, with its range printed. Finite checks never upgrade a general claim; a contradicting check withdraws or corrects the statement, recorded here. A suspected source error is recorded only after the page image is read.

**Budget.** One working session (about three hours) and one integrated PR. Open questions go to `unknown` or `conjecture`.

## 2026-12-06 — first reading

- Exercise 3.12 a (p. 102, PDF leaf 106, page image read at 110 dpi): printed as λ_n(−1) = −1 for n = 1 and 0 otherwise. From the printed definition λ_n(α) = (1/n)Σ_{d|n} μ(n/d)α^d, λ_2(−1) = ((−1)² − (−1))/2 = 1. The printed b ii) F̃_{w(−1)}(x) = F̃_{w²}(x²)/F̃_w(x) holds only with λ_2(−1) = 1 (with 0 the numerator would be 1). Treated as a misprint in a); to be stated with the corrected values.
- Example 3.12 (p. 80) uses ν_k(α) = (1/k)Σ φ(d)α^{k/d} for S_w; Exercise 3.10 uses λ_k(α). Their relation ν_n = Σ_{d|n} λ_d is Exercise 3.11 a.
- Remark to test: Definition 3.9 raises each structure's weight to the k-th power, so Z_{G_v} alone need not determine Z_{F∘G_v}. Candidate witness X_{α+β} against X_α + X_β.

## 2026-12-06 — witness, first run

`witness.py` (pure Python, exact rationals; weights are polynomials in two line variables a, b) builds E, S, Par, simple graphs G, involutions Inv (degrees ≤ 5) and endofunctions End (degrees ≤ 4) as explicit structures with transport and connected components, and compares direct fixed-point inventories with the series formulas.

**Refuted guess.** I expected the type series of F^(α)·F^(β) to exceed that of F^(α+β) by αβ in degree 2. The first run refuted the sign: the defect is −αβ (for E in degree 2, α² + αβ + β² − (α + β)²). The checks and the derivation were corrected to the computed sign before any record statement was written. A second failure was a truncation bug in the End exponential-series check (comparing a degree-5 term of a power against data truncated at 4); fixed by truncating after the power.

After the corrections: 89 checks, 0 failures (run time about 30 s).

## 2026-12-06 — results against the frozen rule

**Strengthening found while writing.** The draft record left open whether P_n ≅ N_n naturally in odd degrees (P, N the positive and negative parts of F^(−1)·F) and noted only the exchange (s, t) ↦ (t, s). Writing the proof that every σ-fixed u in odd degree has an odd orbit of components suggested a direct construction: flip all components of the least isomorphism type with odd multiplicity. It is natural, involutive and sign-reversing, and its residue is the pairs with all component types of even multiplicity. Added as Theorem 6 (c) with witness §9 (10 further checks, all passing on the first run), replacing the exchange-only statement; the open item became a theorem.

**Outcome.** Record library/laws/species-powers.md: F^(α) = E(X_α)∘F^c with Adams-operation proofs of Exercises 3.10 b, c, e and 3.12 b; the misprint in 3.12 a (λ₂(−1) = 1); exact first defects for F^(α)F^(β) vs F^(α+β) and F^(m) vs F^m; F^(−1)·F with Z = ψ₂Z_F, its natural cancellation down to doubled structures and the impossibility of cancelling the residue naturally; the centraliser identity behind 3.12 c; a Lyndon-word bijection for (3.16); the dependence of weighted substitution on the Adams tower. Witness: 99 checks, 0 failures.

**Not done.** Exercise 3.7 b–g, 3.11 b and 3.12 d were not examined (recorded in §7). No second reader.

**Budget.** Within the frozen bound: one session, one PR.
