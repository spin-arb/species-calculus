# lyndon-bisection: the Lyndon unrank below an inflation, and sparse strict sets

Investigation `computational-realisation--lyndon-bisection`, mechanisms `lyndon-unrank-bisection`, `asym-strict-set-sparse`. Append-only. Draws on [graded-restriction](../graded-restriction/), [operation-type-ranking](../operation-type-ranking/) and [type-ranking](../type-ranking/) at 6f53c022.

## Frozen before substantive work (2026-12-08, 06:10Z)

**Question.** [graded-restriction](../../../library/realisations/graded-restriction.md) left two items open: (a) the lexicographic Lyndon unrank below an inflation is slow (C_odd∘A at n = 120: 89 s for one unrank, against 6 s of counts), and (b) operation-types' strict-set (subsets) code, used by the asymmetric part, still runs dense loops over every order below an inflation. Can each be removed with the *same* bijection, and what does the Lyndon unrank actually spend its time on?

**Hypotheses and plan.**
1. *Profile first.* The slug names the first idea: replace the scan over letter orders plus the bisection inside one order by a single bisection over the whole ordered alphabet (count_le(maxext(p·c)) is monotone in the letter c). That only helps if the scan dominates; if the cost is inside each count (the necklace counter G), the remedy must be there instead. The profile decides which; the choice is recorded.
2. *G in the dual cone.* Below an inflation every order is a grade (q, r), 0 ≤ r ≤ q. G(v) for a target of grade (n, k) only reads Q = 1/(1 − R) at orders t with s − t in the additive cone, i.e. 0 ≤ r(t) ≤ k and 0 ≤ q(t) − r(t) ≤ n − k: a rectangle of (k + 1)(n − k + 1) grades instead of the ≈ n²/2 reachable orders below s. Prove that restricting R, Q and W to that rectangle changes no value of G, then compute on a 2-D array.
3. *Sparse subsets.* Patch operation-types' SubsetCode (f, unrank, rank) below an inflation exactly as graded-restriction patched the multiset code (candidate orders, jump to the previous candidate, zero outside the reachable set). Proof: the skipped orders have b(m) = 0, contributing the factor C(0, 0) = 1 for k = 0 and 0 otherwise.

**Frozen accuracy and completeness rule.** Oracles: graded.py as integrated (graded-restriction, itself checked against operation-types' inflation code and typegen), with the new patches switched off (`ON = False`), and typegen's definitional enumeration of asymmetric types where cheap.
- (Q1) same Lyndon bijection: for C_odd∘A, L_≥2(C_odd(X+X)), (C(A))_even and (C_odd)′ (graded cyclic codes), the new unrank equals the old unrank at every rank to n = 9 where t_n ≤ 20 000, and on 200 random ranks at n = 12, 16 and 20; rank ∘ unrank = id on the same ranks.
- (Q2) G identical: on every graded LexLyndon code touched by Q1, the cone G equals the old graded G on every word it is called with during those unranks (at least 1000 calls in total).
- (Q3) sparse strict sets: for the asymmetric part of at least five restricted species (including E_even∘C, C_odd∘A and a restriction inside a guarded recursion), counts equal the dense code's to n = 14, typegen's asymmetric type counts to n = 6 (where typegen supports the asymmetric part; otherwise stated), the same type at every rank to n = 10 where t_n ≤ 20 000, and rank ∘ unrank = id.
- (Q4) at least four deliberately wrong rules (a cone bound off by one in r, one in q − r, a dropped strict-set candidate, a subsets count by multichoose under the patch), each detected by Q1–Q3.
- (Q5) cost (observation, one machine): C_odd∘A one unrank at n = 40, 80, 120 (and higher if cheap) against the recorded 0.015 s, 7.6 s, 89 s; the asymmetric part of E_even∘C and C_odd∘A counts at n = 20, 40, 80 dense against sparse.
Finite checks are evidence; the proofs establish. A failure is recorded, not retried unchanged.

**Sources.** No new source reading: the codes and their proofs are type-ranking's, operation-types' and graded-restriction's (each with its own locators). Standard combinatorics only.

**Budget.** About 90 minutes of session time (custody deadline 07:55Z); witness under 5 minutes.

## Attempts
