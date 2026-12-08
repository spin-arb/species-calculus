# Investigation log: the open items of mark-gaps §6

Investigation `structural-operations--mark-gaps-open`. Append-only. Draws on library/laws/mark-gaps.md at origin/master 65b448f (provenance only); the investigation `structural-operations--mark-gaps` (#121) left three items open in its §6.

## 2026-12-08T10:30Z — frozen rule, before any record was written

**Question.** Close, or bound precisely, the three items of mark-gaps §6: (a) an explicit species-level construction, uniform in n, of the virtual species with mark vector 2·δ_{S_n}; (b) the least gaps for multisort species (G = S_{n₁} × ⋯ × S_{n_k}) and at cycle-index level (least m > 0 such that some virtual species of degree n has fixed-point count m on permutations of one cycle type λ and 0 on every other type, non-cyclic marks free); (c) the index of the module D(F) = φ(B(S_n)) ∩ ℤ^{𝒵(F)} of invisible differences over its diagonal part ⊕ ℤ·m_K δ_[K], or failing a closed form, a formula for [ℤ^𝒵 : D] tested on every upward-closed set of classes in small degree.

**Method (planned).** (a) Since φ is injective, the virtual species with mark vector 2δ_{S_n} is unique; express it through the subgroup-lattice Möbius function μ(L, G) (the idempotent of B(G) ⊗ ℚ at G; a formula of this shape is attributed in the literature to Gluck, not admitted, so proved here), giving coefficients 2μ(L, S_n)/|W(L)| per class, and read off the divisibility consequence. (b) Multisort: Theorem 2.1 of mark-gaps applies to any finite G; specialise at G and compute every class for small multidegrees. Cycle-index level: necessity from the integrality of the orbit count, sufficiency from an explicit expansion of p_k in the products E_μ. Compare with m_{⟨σ⟩}. (c) Compute D_U for every up-set U of subgroup classes by Hermite normal form from the congruences of mark-gaps Theorem 1.1, test candidate closed forms, and prove what survives.

**Sources allowed.** None beyond those already located in mark-gaps and the library records it depends on; cycle-index facts are taken from library records that locate them in `bll-2013`, or proved here. `bll-1998` not accessible. No external tables (Möbius values, mark tables, character tables) are consulted; every number is computed.

**Accuracy and completeness rule.** Every assertion carries a standing. *Independently proved* only with a complete argument, including boundary degrees n = 0, 1. The witness enumerates subgroups by join-closure (reusing the method of the mark-gaps witness, rewritten for an arbitrary permutation group G), computes μ on the full subgroup lattice of S_n for n ≤ 6, and checks: (a) the Möbius-formula virtual species has marks exactly 2δ_{S_n}, integer coefficients per class, and coincides with the peeled pair of mark-gaps; (b) m_K for every class of S_a × S_b with a + b ≤ 5 by rational inversion of the table of marks against Theorem 2.1, and m^Z_λ = z_λ by exact inversion at cycle-index level for n ≤ 8, with the explicit p_λ construction checked on fixed-point counts; (c) [ℤ^U : D_U] for every up-set U for n ≤ 4 and, for n = 5, for every up-set (if their number is below 10⁵, else a stated sample). Controls that must be detected: (i) coefficient μ(L, S_n)/|W(L)| (dropping the factor 2) reported non-integral for some n ≥ 2; (ii) m^Z_λ = |W(⟨σ⟩)| in place of z_λ reported wrong; (iii) a candidate index formula known false (Π_{K∈U} |W(K)| alone) reported wrong.

**Budget.** One working session (about two and a half hours) and one integrated PR; lease to 13:27Z.

## 2026-12-08T11:05Z — results against the frozen rule

**Final run.** witness.py 6: 16 842 checks, 0 failures, about 20 s. All three controls detected (μ/|W| without t_G non-integral for n = 2…6; |W(⟨σ⟩)| in place of z_λ wrong for n = 3…6; Π|W(K)| as the index wrong on all but 1, 1, 1, 2 up-sets of S₂…S₅). Subgroup class counts 1, 1, 2, 4, 11, 19, 56 for n ≤ 6, agreeing with the mark-gaps witness.

**Verdicts.** (a) Answered: the gap-2 virtual species is Σ (2μ(L, S_n)/|W(L)|)·X^n/L, proved through the rational idempotent e_K (both for K = G and in general), with the divisibility corollary |W(L)| ∣ t_G μ(L, G). (b) Answered: cycle-index gap z_λ (necessity from orbit counting, sufficiency from the power-sum species P_k, coefficients shown integral); z_λ ∣ m_{⟨σ⟩} with ratio depending only on the order; multisort gap at the whole group 2 unless all n_i ≤ 1. (c) Partly: basis by echelon form, the two-sided divisibility bound, a decoupling criterion, complete census to S₅; the candidate closed form planned as a test (t restricted to normal subgroups outside U) is refuted (first failure in S₄).

**Changed from plan.** The descending-pivot bound |W(K)| ∣ d′_K ∣ m_K was found during the census and proved; it gives the bounds. Hall's support statement checked only where there are at most 18 maximal subgroups (n ≤ 4 and small multisort groups), and stated as computational evidence. The coefficient pattern {0, ±1, ±2} observed to n = 5 breaks at n = 6.

**Not done.** A closed form for [ℤ^U : D_U]; the census for S₆ and multisort groups; a bijective proof for P_k. No second reader.

**Outcome.** Record library/laws/mark-gap-constructions.md; dated pointers in library/laws/mark-gaps.md §6. Within budget.
