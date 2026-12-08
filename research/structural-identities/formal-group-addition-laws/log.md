# Investigation log: addition laws along a formal group

Investigation `structural-identities--formal-group-addition-laws`, mechanism `formal-group-addition-laws`, entered from the recurring `synthesise` claim (run 20261208T105835Z-68cba6, launch preference: synthesise). Append-only. Draws on (provenance only): library/laws/multiplicative-species.md and library/laws/two-sort-cut-law.md, both at master c5d992a96dbb.

## 2026-12-08 — question, rule and budget (declared at acquisition, about 15:10Z)

**Question** (lease text). Are F(X+Y) ≅ F(X)F(Y) (multiplicative-species) and G(X+Y) ≅ G(X)G(Y·L(X)) (two-sort-cut-law) members of one family of addition laws G(X ⊕_b Y) ≅ G(X)G(Y) indexed by the formal group laws x + y + bxy, with a unified cycle-index theorem, and what does the family say at b ≥ 1 and at b = −2?

**How chosen.** Synthesis pass over the 8 December deltas and records (listed in the synthesise delta). The two records prove cycle-index theorems of different shapes, exp Σ c_j x_j and Π (1 − x_j)^{−a_j}, by the same derivative argument; neither cites the other's theorem as a sibling. The live holds (graph-equation n6 count, bll98 denominators, lri t0 repair, cut-law logarithm) do not touch the addition-law family; cut-law-logarithm concerns the virtual logarithm of the cut law and is not drawn on. No dead end matches (`frontier.py evidence` for "formal group", "X + Y + XY").

**Sources allowed.** `bll-2013` only through locators already recorded in two-sort-species; no new reading. `bll-1998` not read (no free copy); anything it might state is *unknown*.

**Accuracy and completeness rule (frozen).** Every assertion carries a standing. Independently proved needs a complete written argument. Computational evidence alone does not prove a general law and is labelled with its degree bound. Species isomorphism is equality of marks on every subgroup of S_n (S_n × S_m). The b = −2 census reuses the two-sort-cut-law witness unmodified (imported), changing only the right-hand side by colour weights 2^{#K-orbits on the listed points}; it must reproduce L(2X), S(2X) and C(2X) as solutions and detect named mutations.

**Witness design (frozen before running).** W1 truncated bivariate series: additivity of ℓ_b for b ∈ [−3, 3], the sign change, a wrong logarithm per b as mutation. W2 grid of cycle indices Π(1 + b x_j)^{c_j/b}, b ∈ {1, 2}, tested against necessary realisability (integral, non-negative fixed counts bounded by fix(id)) to degree 7: survivors must be exactly c_j = 0 (j ≥ 2), c₁/b ∈ ℕ. W3 counts of (1 + bX)^r on both sides. W4 exhaustive search at b = −2 for c ∈ {1, 2}, multiplicative and additive.

**Budget.** One working session, one integrated PR; degree 4 for c = 1, degree 3 for c = 2 if degree 4 exceeds a few minutes.

## 2026-12-08 — results

**Method.** First full run at degree 4 for c = 2 did not finish in 13 minutes (the c = 2 multiplicative search has 218 partial solutions at degree 3), so c = 2 was cut to degree 3 within the frozen budget; final run about 11 s. A W5 was added after the first results, when the proof of Proposition 5.1 showed that m | c is not needed: it checks the free (−4)-solution Σ C(2n, n)X^n through degree 4 against the law, with the (−2)-law as mutation, and tabulates integrality of (1 − mx)^{−c/m} for m, c ≤ 6.

**Findings.** One family (Lemma 1.1, Theorem 2.1 unify both recorded cycle-index theorems); infinitesimal form (1 + bX)G′ ≅ cG; rigidity at b ≥ 1 ((1 + bX)^r only, additive 0); a congruence p^k c_{p^k} ≡ Π(c + im) (mod p) showing the c_j are non-integral at b = −m when p | m, p ∤ c; census at b = −2 (c = 1: 1, 2, 15, 127 multiplicative, 1, 2, 4, 8 additive); free solutions classified by integrality of (1 − mx)^{−c/m}. Record: library/laws/formal-group-addition-laws.md; findings.tsv. Witness 1 110 checks, 0 failures.

**Not done.** Species-level virtual forms; integrality at b = −1 (still open; shown not to follow from the orbit-count congruence); classifications at b = −2.

**Budget.** Within the frozen bound.
