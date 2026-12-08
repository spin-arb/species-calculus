# multisort-type-ranking: types of multisort species with monomial weights through one univariate order

Investigation `computational-realisation--multisort-type-ranking` (across `enrichment-and-transport`), mechanism `carry-free-multisort-inflation`. Append-only. Draws on [graded-restriction](../graded-restriction/) and [type-ranking](../type-ranking/) at 79709565, and on [pointwise-collective](../../../library/laws/pointwise-collective.md) Corollary 2 (c) at 79709565.

## Frozen before substantive work (2026-12-08, 12:40Z)

**Question.** polya-sampling §7, type-ranking, operation-types, graded-restriction and functorial-types all leave "weighted and multisort versions" open: counting, exactly uniform sampling and bijective ranking of isomorphism types of a k-sort species, graded by the number of points of each sort and, for monomial weights, by the weight exponent. Can every such expression (sorts and weight constants as atoms, composed with the univariate executable language) be reduced to the existing univariate codes through one additive encoding of the grade into an order, with a proof that the counts are right and the ranking is a bijection independent of the encoding parameter; where exactly are the boundaries; and what does it cost?

**Hypothesis (from reading the earlier records, before coding).** The device of graded-restriction (n, k) ↦ nM + k generalises: give coordinate i of a grade v ∈ N^K the order c_i of a linear map enc_M(v) = |v|·M^{K−1} + Σ_{i≥2} v_i M^{K−i} (leading digit the *total*), and substitute a block E_{c_i} for atom i. Distinct block sizes make the substitution type-faithful; the leading total digit makes the encoding carry-free on every decomposition the recurrences can form, which a plain base-M encoding (c_i = M^{i−1}) does not. Pointwise-collective Cor. 2 (c) states the plain base-M encoding for F∘(X + X^M + …); from its proof it appears to need F concentrated in degree n, which its statement does not say. To be checked, not assumed.

**Plan.** `mstypes.py`: builders take atoms; encoded expression = builder(E_{c_1}, …, E_{c_K}) run through type-ranking's rank.py (and polya.py) unchanged; decoding of built structures back to multisort structures; an independent oracle by typegen's definitions on sort-labelled points with orbits under the sort-preserving permutations; an independent multivariate Pólya evaluator (series in K variables, plethysm, fixed point for recursion) as a second, higher-order oracle. Proofs in the record.

**Frozen accuracy and completeness rule.** Zoo of at least 12 builders frozen in witness.py before its first run, covering 1, 2 and 3 sorts, 0, 1 and 2 weights, E, E_k, L, C, S as outer operands, nested substitution, guarded and mutual recursion.
- (Q1) counts: for every builder and every sort content a with |a| ≤ 5 (≤ 4 for a builder whose enumeration at |a| = 5 exceeds 200 000 structures, stated), and every weight vector w with each w_i ≤ |a| + 1, the encoded count at (a, w) equals the brute-force orbit count (0 where none). Zero mismatches.
- (Q2) bijection: for every grade of Q1 with a non-zero count ≤ 2000, the canonical multisort types of unrank(v, r), r < count, are pairwise distinct and equal the oracle's set; rank(unrank(v, r)) = r; the decoded structure's sort content and weight are v.
- (Q3) independence of M: for every builder and every grade with |v| ≤ 4, unrank at M, 2M and 4M gives the same canonical type for every r.
- (Q4) higher orders: counts equal the multivariate Pólya evaluator's coefficients at every grade with |v| ≤ 10 (≤ 8 for three or more coordinates) for every builder.
- (Q5) at least three wrong rules, each detected by Q1–Q4: plain base-M digits (c_i = M^{i−1}), M = |v| (not > |v|), and a decoder that swaps two coordinates.
- (Q6) Cor. 2 (c) of pointwise-collective: compute the type series of F∘(X + X^M + … ) at the stated orders for at least three non-homogeneous F and for F restricted to degree n; record whether the statement holds as written.
- (Q7) refusals: derivative, pointing, Cartesian product and univariate atoms at base level, and a sort atom inside an outer operand, each raise Refused (or polya's NotRealised).
- (Q8) cost (observation, one machine): counts and one unrank for K = 2 at |v| = 10, 20, 40 and K = 3 at |v| = 6, 10, 14, for two builders each.
Finite checks are evidence; the proofs establish. A failure is recorded, not retried unchanged.

**Sources.** No new source reading. Multisort and weighted species, their types and type series: `bll-2013` §3.1–3.2 through the locators of [multisort-species](../../../library/laws/multisort-species.md) (pp. 84–94, Defs. 3.18–3.31, (3.15)) and [weighted-species-exercises](../../../library/laws/weighted-species-exercises.md); types of a substitution through type-generation's locator (Thm 2.15 b, p. 39). Not re-read by this participant. `bll-1998` not accessible.

**Budget.** About two hours of session time; witness under 10 minutes.

## Attempts
