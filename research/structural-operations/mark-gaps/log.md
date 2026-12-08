# Investigation log: least mark gaps and the cancellation obstruction

Investigation `structural-operations--mark-gaps`. Append-only. Draws on library/laws/cartesian-product.md §4 and §7 at origin/master b64dc29 (provenance only).

## 2026-12-08T07:26Z — frozen rule, before any record was written

**Question.** cartesian-product §4 (Theorem 4.1) reduces failure of Cartesian cancellation, F × G ≅ F × H with G ≇ H, to pairs of S_n-sets G_n, H_n whose marks agree on the subgroups of every stabiliser of F. Its corollary "the gap is at least 2" proves, by a parity lemma, that two species of degree n ≥ 2 agreeing at every proper subgroup of S_n differ at S_n by an even number, computes that the least such gap is exactly 2 for 2 ≤ n ≤ 5, and leaves as a *conjecture* (§7) that it is 2 for every n ≥ 2. A search of library/, research/ and frontier/deltas on 2026-12-08 for "gap", "Dress", "mark gap" and "congruence" found no other treatment. Bounded question: for every subgroup K ≤ S_n, determine the least m_K > 0 such that m_K·δ_[K] (mark m_K at the conjugacy class of K, 0 at every other class) is the mark vector of a virtual species of degree n, equivalently such that two species of degree n agree at every class but [K] and differ by m_K there; prove the conjecture (m_{S_n} = 2 for n ≥ 2); and state what this gives for Cartesian cancellation.

**Method (planned).** The congruences characterising the image of the mark homomorphism B(G) → ℤ^{classes} (attributed in the literature to Dress; no external source is admitted here, so the record proves both directions itself). Specialised to a one-class vector they give a formula for m_K in terms of normal subgroups L ⊴ K with K/L cyclic and Weyl groups W(L) = N(L)/L.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9) only for the locators already in cartesian-product (Def. 2.35, p. 51; the simplification remark, p. 54); no new reading of the manuscript is needed, since the question is posed by the library record, not the source. `bll-1998`: not accessible; whether it treats marks or Burnside rings is *unknown*. No external tables (subgroup counts, mark tables) are consulted; every count is computed.

**Accuracy and completeness rule.** Every assertion carries a standing. *Independently proved* only with a complete argument in the record, including n = 0, 1 and K = 1, K = S_n. The witness enumerates all subgroups of S_n for n ≤ 6 by join-closure of cyclic subgroups (checked: every subgroup found is closed and the list is closed under conjugation; total subgroup counts are reported, not compared with outside tables), builds the full table of marks of transitive S_n-sets S_n/L at all classes, and computes m_K for every class K by exact rational inversion of the mark table (the least common denominator of row K of the inverse). It compares this, class by class, with the formula, computed separately from normalisers and cosets only. For K = S_n it exhibits explicit species G, H of degree n (positive and negative parts) and checks their marks directly from the coset actions. The congruences are checked on every transitive S_n-set for n ≤ 5. Controls that must be detected: (i) a formula variant that drops the cyclic-quotient restriction (all L ⊴ K); (ii) a variant that keeps only L = K (the Weyl group term); (iii) a ghost vector violating one congruence must be reported as not realisable.

**Budget.** One working session (about ninety minutes) and one integrated PR; lease to 10:25Z.

## 2026-12-08T08:20Z — results against the frozen rule

**Final run.** witness.py 6: 8 181 checks, 0 failures, about 95 s. All three controls detected (Weyl-only formula, all-normal-subgroups formula, δ_{S_n} reported as not realisable for n ≥ 3). Subgroup counts 1, 1, 2, 6, 30, 156, 1455 in 1, 1, 2, 4, 11, 19, 56 classes (not compared with outside tables).

**Verdicts.** Congruence characterisation proved both ways. Formula m_K = |W(K)|·t_K proved; a reduced form via s_K(L) (count of G-conjugates of L normal in K) was found during the proof and is witnessed as a third independent computation. The gap-2 conjecture is proved for every n ≥ 2. Corollaries: |W(K)| ∣ m_K ∣ |W(K)|·exp(K^ab); m_K = |W(K)| iff K perfect (planned as an observation, then proved by the hyperplane count ≡ 1 mod p); δ_[A_n] + δ_[S_n] is a mark vector for n ≥ 5, so invisible differences are not only diagonal.

**Changed from plan.** The record adds the perfect-subgroup criterion and the non-diagonal example, both proved. A Gluck-type bound m_K ∣ |N(K)| was checked and is subsumed by the exp(K^ab) bound.

**Not done.** No uniform explicit pair for 2·δ_{S_n}; no basis of D(F); multisort and cycle-index-level gaps. No second reader.

**Outcome.** Record library/laws/mark-gaps.md; dated pointers in library/laws/cartesian-product.md §4, §7 and the statement. Within budget.
