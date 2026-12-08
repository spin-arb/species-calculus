# graded-restriction: a k-graded code for F_A∘W without per-order inflation

Investigation `computational-realisation--graded-restriction`, mechanism `graded-restriction-code`. Append-only. Draws on [operation-type-ranking](../operation-type-ranking/) at cfc1a230 (its §3 and Q6).

## Frozen before substantive work (2026-12-08, 04:45Z)

**Question.** [operation-types](../../../library/realisations/operation-types.md) §3 ranks the types of F_A∘W by order inflation: F∘W̃, W̃ = X·W(X^M), M = n + 1, read at orders nM + k. Its Q6 measured the cost (E_even∘C: 27 s of counts at n = 40) and left open "a code graded by k directly (a second variable in every recurrence)". Can a code graded by (order, pieces) be had without rewriting every recurrence, with the *same* bijection, at a cost about a factor n lower; and what exactly causes the factor n?

**Plan.**
1. *Analysis.* The map (n, k) ↦ nM + k is an additive encoding of the bivariate grading; prove that on the region {0 ≤ k ≤ n ≤ M} it is injective and order-preserving, so every univariate recurrence of the inflated code at order nM + k *is* the bivariate recurrence at (n, k) (same terms, same order, so the same ranking). If so, a "direct graded code" adds nothing mathematically and the excess cost must come from (a) one inflation context per order n (M = n + 1 changes with n, and `count(n)` evaluates every n′ ≤ n), (b) dense loops over orders that are not images of the encoding.
2. *Code.* `graded.py`: load operation-types' `optypes.py` (and through it the earlier modules) unchanged; at run time (i) choose M dyadically (smallest power of two > n) so that one context serves a band of orders, (ii) restrict every loop over argument orders inside an inflated context to the candidate orders that the encoding can reach, (iii) short-circuit coefficients at unreachable orders, (iv) count Lyndon words by the Möbius formula instead of the multiset code. Each step needs a written proof that it changes no count and no rank. Expose the k-graded table t(n, k).
3. *Boundaries.* Contexts not under an inflation are left exactly as before.

**Frozen accuracy and completeness rule.** Oracles: optypes.py with its §3 code (inflation M = n + 1, dense loops; already witnessed against brute force and the cycle index), typegen.py's definitional type enumeration (independent), and the unrestricted code (Σ_k t(n, k) = types of F∘W).
- (Q1) counts: for the ten restricted species of operation-types Q4 plus at least two more, graded counts equal the inflation code's to n = 12 (lower if the inflation code exceeds 60 s for a species, stated), and typegen's type counts to n = 6.
- (Q2) same bijection: for every r < t_n, the graded unrank equals the inflation unrank after erasing the inflation parameter M from the term, to n = 9 where t_n ≤ 20 000; rank ∘ unrank = id to n = 12 on every r where t_n ≤ 20 000, else on 200 random r.
- (Q3) graded table: Σ_{k=1..n} t(n, k) equals the unrestricted F∘W count to n = 30 for at least four species; t(n, k) equals typegen's count of F∘W types with k pieces to n = 6 for at least two.
- (Q4) Lyndon counts by Möbius equal the multiset-code counts (Letters.lyn) on every context touched by Q1.
- (Q5) at least four deliberately wrong rules (M too small, a dropped candidate order, a wrong reachability filter, a wrong Möbius sign), each detected by Q1–Q4.
- (Q6) cost (observation, one machine): E_even∘C and C_odd∘A at n = 20, 40, 80 (and higher if cheap), against the inflation code's recorded 27 s and 4 s at n = 40.
Finite checks are evidence; the proofs establish. A failure is recorded, not retried unchanged.

**Sources.** No new source reading: the operation and its type ranking are operation-types §3 and cardinality-restriction (both built on `bll-2013` through their own locators, not re-read). Lyndon/CFL facts as in type-ranking (standard combinatorics, proved there or below).

**Budget.** About 100 minutes of session time (custody deadline 06:37Z); witness under 5 minutes.

## Attempts

### Attempt 1 (2026-12-08, 04:46–04:56Z): read the inflation as an encoding; run it sparsely

Analysis first: (n, k) ↦ nM + k is additive, injective and order-preserving on the grades that occur (M > n), and below M² every type's order decodes to (sum of W-orders, number of letters). Every code of the ranking reads only counts at orders, comparisons, sums and quotients by integers, which the encoding preserves (a quotient by d contributes only when d divides both coordinates). So operation-types' inflated code *is* the bivariate code; the open item "a code graded by k directly" reduces to removing the cost of evaluating it at non-grades. Profiling E_even∘C (`count(30)`: 24 s, 19 million calls of polya's `Set.e`/`_terms`) confirmed the dense loops; `OpRanker.count(n)` also evaluates every order ≤ n, each with its own M = n + 1 and its own context.

`graded.py` loads optypes.py (and through it the three earlier modules) unchanged and patches at run time, only in contexts below an inflation: dyadic M; candidate-order loops in polya's Set/Seq/Cyc recurrences, rank.py's multiset code (jumping to the previous candidate order), word counts, the lexicographic Lyndon counter (sparse R, Q over the reachable set, W only at s/d), maxletter and Lyndon unrank, and sequence unrank/rank; a 0 short-circuit outside the reachable set; Lyndon counts by Möbius. `graded.ON = False` restores operation-types' code exactly, which the witness uses as its oracle; `graded.OFF` switches single steps off for the ablation.

- First quick run: every count, bijection and table check passed at once; the mutation `mobius-swap` surfaced as polya.NotRealised from rank.py's fall-through (a wrong count leaves the cycle branch without a block); the witness now counts that exception as detection, like the assertion errors.
- Full witness (`witness-output.txt`): 490 checks, 0 failures, 71 s. Every frozen item met: Q1 twelve species (operation-types Q4's ten, B = X·E_even(B), (E∘C)_odd∘(X + X·X)), inflation counts to n = 12 for all (no 60 s cut needed), typegen to n = 6 (5 for the last, stated in the species list); Q2 same type at every rank to n = 9, round trip to n = 12; Q3 Σ_k t(n, k) = unrestricted to n = 30 for five pairs, t(n, k) = typegen to n = 6 for three; Q4 14 graded cyclic codes, 141 values; Q5 4 of 4 wrong rules detected.
- Cost (`cost-output.txt`): see the record §3. E_even∘C n = 40: counts 39.6 s → 0.47 s; C_odd∘A n = 40: unrank 16.9 s → 0.015 s. Ablation at n = 40 attributes most of the saving to the candidate loops (counts) and the sparse Lyndon counter (cyclic unrank: 18.6 s without it), then the dyadic M; the short-circuit is roughly neutral.
