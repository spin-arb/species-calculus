# enrichment-and-transport--weighted-multiplicative-survivors: investigation log (append-only)

## 2026-12-08 12:40Z: question, scope, frozen rules

**Question.** Run 20261208T123330Z-308e2c, with a preference for enrichment-and-transport. The question is the first item of the open list in weighted-multiplicative-certificates §6 (pinned at 7970956): are census survivors #1 ((1 + t)², 3t²) and #10 (3 + t + t², 2 + t + 3t²) weight-multiplicative? The record names two routes: a real-coefficient matrix (its Remark (a) leaves sizes > 2 *unknown*) and an analytic positivity proof.

**Sources.** No new source reading. Every definition is taken from weighted-multiplicative-species (fixed against `bll-2013` pp. 76–79, 88, SHA-256 8367784c…445b9) and from weighted-multiplicative-certificates. `bll-1998` is not freely available, and nothing is asserted about it beyond *unknown*.

**Hypotheses.** For r = 2, F_E is weight-multiplicative iff c₂ ∈ ℕ[t] and p_k ∈ ℕ[t] for every k (WMS Theorem 6).

**Accuracy rule (frozen).** "Proved" is used only for an argument written in the record. A certificate counts as proof once its characteristic polynomial is verified exactly in the witness and the general inequality is proved in the record. Searches are exploratory and are not evidence of non-existence. A survivor is never called weight-multiplicative on finite p_k alone.

**Witness rule (frozen).** witness.py: pure Python standard library, exact integer polynomial arithmetic, self-contained. It passes when every check passes and every named mutation is detected.

**Budget.** About three hours, to 15:40Z (lease to 18:39Z).

## 13:00Z: attempt 1, real certificates (obstruction found)

Before this entry was written I ran a numerical least-squares search for real 3 × 3 and 4 × 4 certificates (scipy, outside the repository). It timed out with no output and is not evidence. Looking at the power sums explained why. #1 has [t]p₁ = 2 but [t²]p₂ = 0. #10 has [t]p₂ = 4 but [t²]p₃ = [t²]p₄ = 0. With non-negative real weights, a closed walk's m-fold repetition is again a closed walk, and nothing cancels, so the support of (tr Aⁿ) is closed under (n, e) ↦ (mn, me). This is Theorem 1 of the record. It settles WMC Remark (a)'s *unknown* in the negative for every size. It also covers t^{1/m} and t^{±1/m} exponents.

Side observation: WMC Theorem 6's positive-series roots are always polynomials. For non-negative series, supp(∏α_i) = Σ supp α_i, and c_r is a polynomial, so every α_i has finite support, and supp α_i ⊆ supp c₁ ⊆ ℕ. This is Proposition 2.

Exploratory, not evidence: by Kingman's theorem (log-convexity of the spectral radius in log-convex entries), any real certificate makes log ρ(A(e^θ)) convex. A numpy scan of θ ∈ [−8, 8] (32 001 points, second differences) gave a minimum second difference of 6.7e−4 for #1 and 1.7e−4 for #10, both positive. So this test does not obstruct either survivor.

## 13:05Z: attempt 2, removable cycles (survivor #1 proved)

Every subtraction of the form "closed walks in A minus closed walks inside a subgraph H" has non-negative necklace components, because walks not inside H are closed under powers and roots. So a subgraph subtraction is still blocked by WMC Corollary 2. What escapes this is subtracting the power sums of x^d − w without that cycle being a subgraph, using an inequality instead. Let A over ℕ[t] have characteristic polynomial x^j P_E (x^d − w). Then tr A^{dm} ≥ Σ_i ((A^d)_ii)^m, and integrality of the n_i = [w](A^d)_ii gives Σ n_i^m ≥ Σ n_i = [w]p_d(E) + d ≥ d. This is Theorem 3.

The necklace components of E·(x^d − w) were computed for several candidate factors (sympy, outside the repository; the decisive ones are re-checked in witness W4). For #1, x² − t² clears every a_d to d = 24 (W4: d = 40). So do x² − 2t² and x² − t − t². x² − t, x³ − t³ and x⁴ − t⁴ do not. For #10, x⁴ − t² clears them all (W4: d = 40). x² − t², x² − t and x³ − t³ do not.

Search for #1: a randomised integer hill-climb on 4 × 4 matrices (entries of t-degree ≤ 3, coefficients ≤ 3; objective the relative error of the characteristic polynomial at five real t). Seed 3 found

  A = [[1 + t, 1, 0, 0], [t, 0, t, 0], [0, 0, t, 2t³], [2, 0, 1, t²]]

within four minutes. sympy confirmed det(xI − A) = (x² − (1 + t)²x + 3t²)(x² − t²), and witness W3 checks this exactly. p₂(E₁) ∈ ℕ[t], so Theorem 3 applies: **survivor #1 is weight-multiplicative** (Corollary 4).

## 13:20Z: attempt 3, survivor #10 (searches, no certificate)

Constraint derived by hand, and proved in this entry rather than in the record. In any certificate of E₁₀(x⁴ − t²), the loops are exactly 1, 1, 1, t, t² at five distinct vertices. Here e₂(A) = Σ_{i<j}(a_ii a_jj) − Σ_{i<j} a_ij a_ji, and the second sum is the weighted count of primitive 2-cycles, a₂ = 1 + 2t + t³. So e₂(diagonal) = c₂ + a₂ = 3 + 3t + 3t² + t³. Among splittings of c₁ = 3 + t + t² into diagonal entries, this value is reached only by the five singletons: merging two parts lowers e₂ by their product. At t = 0, det(I − zA₀) = 1 − 3z + 2z². So there is exactly one weight-1 2-cycle, and e₃ = 0 forces the degree-0 cycles to be the loops, that 2-cycle and the 3-cycles needed to balance the products of the 2-cycle with disjoint loops.

Hand construction (failed). Take the degree-0 part to be u₁ ⇄ u₂ with loops (the 2-shift) plus a loop at u₃. A t-loop at u₁ and a t-edge u₁ → u₂ give exactly 2^{d−1} primitive cycles of degree 1, as a₁…a₈[t] require. But they create a primitive 3-cycle of degree 2, and a₃[t²] must be 0. More generally the necklace data need no primitive cycle of weight t² at lengths 2, 3, 4, yet 2^{d−1} cycles of degree 1 at every length. The short degree-1 cycles must therefore be pairwise vertex-disjoint up to the length budget. I did not complete a design.

Searches (exploratory; all outside the repository, none found a certificate):
- the float hill-climb above at sizes 6, 7 and 8 with free diagonal: best relative errors 0.60 (size 7), 0.99 (6) and 3.2 (8) in about 20 minutes per process;
- simulated annealing with an exact integer objective (Faddeev–LeVerrier over ℤ[t]): best L1 coefficient error 9;
- the hill-climb with the forced diagonal, and with the degree-0 skeleton also fixed: best 7.5 and 10.7;
- a row-ILP method: random sparse rows 0…n−2 under the forced diagonal, after which the characteristic polynomial is affine in the last row, solved exactly as an integer program (HiGHS). Validated by recovering the last row of #1's certificate from its first three rows.

## 13:45Z: correction to attempt 3, and attempt 4 (layered exact search)

**Correction.** The "forced loops" constraint above is wrong. Write e₂(A) = Σ_{i<j}(a_ii a_jj − a_ij a_ji). Two loops at one vertex also form primitive 2-cycles, so a₂ = Σ_{i<j} a_ij a_ji + Σ_i e₂(loops at i). Then c₂ + a₂ = e₂(all loops) holds for every placement of loops, and the argument constrains nothing. The searches that fixed the diagonal (the forced-diagonal hill-climb, the row-ILP and the skeleton-fixed coordinate fitting) therefore covered a sub-family only. The record does not use the claim.

**Method.** Let A = A₀ + tA₁ + t²A₂ + ⋯ and B = (I − zA₀)^{−1}. Then log det(I − zA) − log det(I − zA₀) = −Σ_m tr((zB·Σ_k t^k A_k)^m)/m. Its t^k coefficient is −tr(zBA_k) minus terms in A₁, …, A_{k−1}. So once A₀ and the lower layers are fixed, every layer is *linear* in A_k: tr(zBA_k) = S_k(z), where S_k is determined. Since A_k ≥ 0 and B ≥ 0, S_k must have non-negative coefficients, and A_k solves an exact integer program in its entries. The layer formulas were validated on #1's certificate (S_k = tr(zBA_k) for k ≤ 4).

**Exhaustive within these families (exploratory code outside the repository).** The degree-0 part must satisfy det(I − zA₀) = (1 − z)(1 − 2z). I tried two skeletons: (i) one vertex with two weight-1 loops plus a separate loop vertex, and (ii) the two-vertex full shift [[1, 1], [1, 1]] plus a separate loop vertex. The remaining vertices (n = 6 or 7 in all) carry up to 3 (n = 6) or 2 (n = 7) extra acyclic degree-0 edges, which do not change det(I − zA₀). For each, I enumerated every layer-1 solution with t-edge multiplicities ≤ 3 by depth-first search, capped at 5 000 per A₀. Every solution makes S₂ negative or non-integral:
- skeleton (i): 4 051 A₀ and 38 109 layer-1 solutions at n = 6; 883 A₀ and 3 705 solutions at n = 7;
- skeleton (ii): 385 A₀ and 15 355 solutions at n = 6 with ≤ 2 extra edges, plus the 3-edge run, which was stopped; 791 A₀ and 36 936 solutions at n = 7.

The first negative coefficient of S₂ was at z² in 3 164 cases, z³ in 15 996, z⁴ in 16 624 and z⁵ in 1 152 (skeleton (ii), n = 7). A random-objective run on the four-vertex de Bruijn skeleton (n = 7) failed at layer 2 in all 109 641 tries. One extended factor, E₁₀(x⁴ − t²)(x² − t²), has necklace components in ℕ[t] to d = 30, and Theorem 3 extends to it because the two removed rates t^{1/2} and t are distinct. With skeleton (ii) at n = 8 and ≤ 1 extra edge it also failed at layer 2 in every case (55 A₀, 1 465 solutions). (x⁴ − t²)(x³ − t³) also has non-negative necklace components to d = 30, but I did not search it.

Derived necessary conditions for any certificate of E₁₀(x⁴ − t²), written here and not in the record. They come from S₂ ≥ 0 at z², z³, z⁴, with T(z) = tr((zBA₁)²): T₂ ≤ 1, T₃ = 0, T₄ ≤ 2. So there is exactly one t-loop, no t–t 2-cycle, and no 3-cycle of two t-edges and one degree-0 edge. Exactly two t-edges have a direct degree-0 return, each of multiplicity 1, and their squares are the only closed walks of length 4 with two t-edges.

**Verdict (frozen).** Survivor #1 is weight-multiplicative (Corollary 4, written proof plus an exact identity in W3). Real certificates of any size are impossible for #1 and #10 (Theorem 1). WMC Theorem 6 collapses to real alphabets (Proposition 2). Survivor #10 is *unknown*. Its handoff: find an ℕ[t] matrix with characteristic polynomial x^j E₁₀(x⁴ − t²), outside the families above, or prove that none exists, for instance by pushing the layer-2 inequalities to all A₀ with det(I − zA₀) = (1 − z)(1 − 2z). The searches are exploratory and are not evidence of non-existence. No second reader.

**Witness.** 1 201 checks, 0 failures, about 2 s; 4 mutations detected (witness-output.txt).
