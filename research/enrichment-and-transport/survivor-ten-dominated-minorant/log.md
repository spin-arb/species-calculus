# enrichment-and-transport--survivor-ten-dominated-minorant: investigation log (append-only)

## 2026-12-09 02:24Z: question, scope, frozen rules

**Question.** Run 20261209T021728Z-5f8543, preference for deciding weighted multiplicative survivor #10, E₁₀(s) = 1 + (3 + t + t²)s + (2 + t + 3t²)s², choosing a genuinely different route from #155/#156 (and from concurrent peer hold `enrichment-and-transport--survivor-ten-positivity`). Route: dominated signed-minorant certificates (A ∈ M_n(ℝ≥0[M]), B ∈ M_n(ℝ[M]) with |B|_coeff ≤ A and det(I − zA) = E(−z) det(I − zB)), allowing non-monomial and non-integral factors, together with general obstructions ruling out classes of certificates.

**Sources.** No new source reading. Definitions are those fixed in `library/laws/weighted-multiplicative-species.md` against `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), pp. 76–79 and 88, and the prior records `weighted-multiplicative-certificates.md`, `weighted-multiplicative-survivors.md`, and `weighted-multiplicative-survivor-ten.md` (pinned at 0e532e1). `bll-1998` was not read.

**Hypotheses.** For r = 2 over a commutative monoid M, F_E is weight-multiplicative iff c₂ ∈ ℕ[M] and every p_k(E) ∈ ℕ[M] (WMS Theorem 6).

**Accuracy rule (frozen).** "Proved" only for arguments written out in the record. Every matrix certificate requires exact verification of both domination |B|_coeff ≤ A and the determinant identity det(I − zA) = E(−z) det(I − zB) in exact integer/rational arithmetic. Exploratory scans are not proofs of non-existence unless backed by an algebraic proof.

**Witness rule (frozen).** `witness.py`: pure Python standard library, exact Fraction/integer polynomial arithmetic, self-contained, independent computation of determinants by both permutation expansion and Coates cycle covers, and named negative controls/mutations all detected.

**Budget.** Single bounded session, lease 3 hours (to 05:24Z).

## 02:25Z: attempt 1, dominated signed-minorant theorem and unsigned obstruction

Formulated Theorem 1: if A = B^+ + B^− + C and B = B^+ − B^− with B^+, B^−, C ≥ 0 coefficientwise and det(I − zA) = E(−z) det(I − zB), then A^k − B^k = Σ_{#_C≥1} w + 2 Σ_{#_− odd} w ≥ 0 entrywise, so p_k(E) = tr(A^k) − tr(B^k) ≥ 0 without integrality.

Tested unsigned linear minorants B = [r(t)] (such as r = 1 + t and r = 1 + t², whose products with P₁₀ pass all necklace checks to d ≤ 40). Found no 4 × 4 realisation and immediately noticed why: when B^− = 0, every surviving walk in A^k − B^k uses C, so supp(p_k(E)) must still be closed under all scaling (k, e) ↦ (dk, de). This proves Theorem 3(1): no unsigned dominated minorant of any size over ℝ≥0[t^{±1/q}] can certify survivor #1 or survivor #10. The same word-repetition argument for real signed B yields Theorem 3(2): odd-scaling closure (k, e) ↦ ((2m + 1)k, (2m + 1)e) is necessary for every real signed minorant of any size.

## 02:29Z: attempt 2, 1 × 1 signed minorants and rank-2 obstruction

Tested 1 × 1 signed minorants B = [a − bt] for survivor #10. Since S_k = p_k(E₁₀) − ((r^+ + r^−)^k − (r^+ − r^−)^k) has scaling-closed support and [t²]p₄ = 0, we must have [t]S₂ = 0, forcing u₀ v₁ + v₀ u₁ = 1. Case v₀ u₁ = 1 contradicts [t²]p₃ = 0; case u₀ v₁ = 1 forces v₁ ≤ 1/2 (from [t]p₁ = 1) and u₀ ≤ 2 (from [t]p₃ = 12), hence u₀ = 2, v₁ = 1/2. At k = 7, [t³]((2 + t/2)⁷ − (2 − t/2)⁷) = 140 > 98 = [t³]p₇, giving [t³]S₇ ≤ −42 < 0. This proves Theorem 4: no 1 × 1 signed minorant of any polynomial degree exists for survivor #10 at any matrix size n over ℝ[t]. Checked diagonal multi-copy minorants B = (2 − t/(2m)) I_m: for m = 2, S_k ≥ 0 holds for all k ≤ 100, showing m = 1 is sharp.

## 02:34Z: attempt 3, 2 × 2 signed minorant scan and 4 × 4 certificate for survivor #10

Scanned 2 × 2 signed minorants B = [[a, 1], [−c, d]] over ℤ[t] (degree ≤ 2) passing S_k ≥ 0, N_k ≥ 0 (k ≤ 25) and [t]S₂ = 0. Exactly seven survived: x² + t, x² − x + t, x² − 2x + t, x² − t²x + t, x² − (1 + t²)x + t, x² − 2x + 1 + t, and x² − (1 + t²)x + t + t².

For B = [[0, 1], [−t, 1]] (det(I − zB) = 1 − z + tz²), the 4 × 4 diagonal (1, 2, t + t², 1) forces a single 2-cycle c₀₁ = t, a single 3-cycle of weight 2t³ on {0, 2, 3}, and zero 4-cycles. This immediately gives the explicit 4 × 4 certificate over ℕ[t]:

  A = [[1, 1, 1, 0], [t, 2, 0, 0], [0, 0, t + t², t], [2t², 0, 0, 1]],
  B = [[0, 1, 0, 0], [−t, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]].

Exact permutation and cycle-cover determinants confirm det(I − zA) = P₁₀(z)(1 − z + tz²), proving survivor #10 is weight-multiplicative (Corollary 2.1).

## 02:42Z: attempt 4, generalisation to four-parameter monoid family and 3-scaling candidates

Parametrised the 4 × 4 template over ℤ[a, b, v, s, x] and found the exact symbolic identity (Theorem 2):
  det(xI − A_{a,b,v,s}) = P_{a,b,v,s}(x)(x² − bx + av) − a(x − b)((a + b)s − 2v²),
with c₁ = 2a + b + v + s, c₂ = a(a + b) + bv + (2a + b)s, certifying weight-multiplicativity over any commutative monoid M whenever a − b ≥ 0 and (a + b)s = 2v². This covers both the a = b monoid slice (generalising #10) and the b = 0 trace-zero slice (e.g. (2 + t + 2t², 1 + 4t²) and (4 + t + t², 4 + 4t²)).

Checked origin/master: while this investigation was underway, three concurrent peer PRs merged (#157 shifted 3 × 3 certificate, #159 doubling minorant, #160 power decimation), all via genuinely distinct mechanisms. Checked degree-2 candidates violating 3-scaling ([t]p₁ = 3, [t³]p₃ = 0) for Theorem 3(2): found (1 + 3t + t², 5t²) and (5 + 3t + 5t², 12t + 13t² + 12t³), both keeping p_k ∈ ℕ[t] for k ≤ 100 and ruled out for all real signed minorants by Theorem 3(2); quick 4 × 4 complex-minorant ansatzes did not yield a certificate, so their weight-multiplicativity stays *unknown* and is recorded in §5 Open.

## 02:51Z: verdict (frozen)

Proved and written in `library/laws/weighted-multiplicative-dominated-minorants.md`: Theorem 1 (dominated signed-minorant certificate with entrywise walk-parity identity, plus complex extension and survivor #1 subsumption without integrality); Theorem 2 and Corollaries 2.1–2.2 (exact four-parameter 4 × 4 monoid family and 4 × 4 certificate settling survivor #10 over ℕ[t] with explicit walk-parity mark model); Theorem 3 (full-scaling obstruction for all unsigned minorants and odd-scaling obstruction for all real signed minorants of any size); Theorem 4 (no 1 × 1 signed minorant of any polynomial degree exists for survivor #10 at any matrix size over ℝ[t]).

**Witness.** `witness.py`: 1 180 checks, 0 failures, 5/5 named mutations detected, 6.70 s (`witness-output.txt`). One reader.
