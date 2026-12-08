# Investigation log: compositional roots and fractional iteration times

Investigation `construction-discovery--iteration-times`. Append-only. Draws on library/laws/commuting-species.md and library/laws/compositional-roots.md at 61b2d7c (provenance only). compositional-roots §5 lists existence of roots as not done; commuting-species §5 asks which fractional times occur for free G and whether the set of times is always (1/q)ℕ.

## 2026-12-08 — frozen rule

Written after a short exploration (attempt 1 below) and before any record text or witness.

**Question.** For a species G = X + G_k + ⋯ (G[∅] = ∅, k ≥ 2), when does a compositional r-th root exist, and which t ∈ ℚ_{≥0} give a genuine species G^{[t]}? Is the set of times T(G) always of the form (1/q)ℕ? Does the cycle index (or the exponential series) decide whether a root exists?

**Hypotheses to test.** (i) Rational virtual iterates G^{[t]} exist and are unique in the Burnside ring ⊗ ℚ, degree by degree, and T(G) is a submonoid of ℚ_{≥0} with ℕ ⊆ T(G) ⊆ (1/d)ℕ, d the content of G_k. (ii) T(G) need not be (1/q)ℕ: some free G has T(G) = {0, 1, 3/2, 2, 5/2, …}. (iii) The cycle index does not decide existence of roots: some G has no square root while Z_G has a square root that is the cycle index of a species.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9), extracted text: Definition 1.3 (p. 9), Definition 2.14 (p. 37), Theorem 2.15 (p. 39), associativity and unit (p. 42). `bll-1998` not accessible: anything it states is `unknown`. Formal iteration of one-variable series is classical; only steps written out are used.

**Accuracy rule.** Independently proved only with the complete argument in the record; computational evidence only for what witness.py checks, with its range printed; finite checks never upgrade a general claim (a truncated time test is a necessary condition only); every mutation named in the witness must be detected; no conjecture written as a result.

**Budget.** One working session (about three hours), witness under five minutes, one integrated PR.

## Exploration and attempts

1. One variable, greedy. For k = x + x² − x³ + Σ_{m≥4} k_m x^m, [x^m]k^{∘a} = a·k_m + B_{a,m}(k_2, …, k_{m−1}); choosing k_m = max(0, ⌈−B_{2,m}/2⌉, ⌈−B_{3,m}/3⌉) makes k^{∘2} and k^{∘3}, hence every k^{∘n} with n ≥ 2, have coefficients in ℕ, while k itself has −1 at x³. To degree 30 the greedy choice is k = x + x² − x³ + 2x⁴ + 8x⁷ + 30072x²² + ⋯ (sporadic). So g = k^{∘2} has 1/2 ∉ T(g) and 3/2 ∈ T(g): hypothesis (ii) looks true.
2. Burnside level. The mark formula for F∘G is linear in F and polynomial in G, so it defines substitution of ℚ-species. Triangularity (R^{⟨r⟩})_n = rR_n + lower gives unique rational roots. A first W6 run failed because zero Fractions were left as explicit entries in a random R (a witness bug, not mathematics). Fixed by drawing non-zero values.
3. Which numerical semigroups occur (search.py, depth-first over k_m ∈ {least admissible} ∪ {kill thresholds − 1}, not exhaustive). Found: ⟨2,3⟩, ⟨2,5⟩, ⟨2,7⟩ (k₂ = 2), ⟨3,4,5⟩, ⟨4,5,6,7⟩. Nothing for ⟨3,4⟩, ⟨3,5⟩, ⟨4,5⟩ through degree 9, k₂ ∈ {0,1,2,3}. A plain bounded grid search (|k_m| ≤ 6, degree ≤ 6) also found nothing for these. Left open (record §6). The ordinary family {0} ∪ [c+1, ∞) was proved by the closed form [x³]k^{⟨n⟩} = n(n−1−c).
4. T(X + 2X²): W3 of commuting-species had found failures at odd h₂ ≤ 5. Newton interpolation of the x⁶ coefficient shows 2-adic valuation exactly −1 at every odd half-integer, which proves T = ℕ. The same works for X + 2E₂ in degree 3.
5. Cycle index against marks: degree 3 has 4 molecular classes and 3 cycle types, so one relation, D = 2E₃ + X³ − 2X·E₂ − C₃. Its odd coefficients obstruct halving, which gives Theorem 8.
6. Mutation M2 was first "greedy with the n = 2 constraint only". It went undetected: k^{⟨3⟩} stayed non-negative to degree 22 (an observation only). It was replaced by "n = 3 constraint only", where k^{⟨2⟩} gets −48 and the mutation is detected.
7. Prior literature. `bll-2013` [185] (p. 121) lists G. Labelle, *On the generalized iterates of Yeh's combinatorial K-species* (JCTA 1989). A web search found summaries saying that generalised iterates for t in a binomial ring exist via Newton interpolation, with commuting characterised by infinitesimal generators. That paper is not admitted or read. The record marks §1–§2 as known there in some form and claims no priority.
8. Locators checked against the re-fetched PDF (SHA-256 matches) by printed page: Definition 1.3 p. 9, Definition 2.14 p. 37, (2.11) p. 38, Theorem 2.15 p. 39, unit, associativity and G^{⟨n⟩} p. 42, bibliography [185] p. 121.

## Results against the frozen rule

**Outcome.** Record library/laws/iteration-times.md. Hypotheses (i), (ii) and (iii) are all confirmed with proofs. (ii) extends to an infinite family and ⟨2,5⟩. Two complete time sets are settled (T = ℕ). The general realisability of numerical semigroups is left open with evidence.

**Witness.** witness.py, 212 checks, 0 failures, about 2 s (witness-output.txt): W1–W10. Mutations M1, M2 and M3 detected.

**Budget.** Within the frozen bound.
