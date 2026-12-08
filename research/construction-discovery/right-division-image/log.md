# Investigation log: the image of right compositional division

Investigation `construction-discovery--right-division-image`. Append-only. Entered from library/laws/species-division.md §8 ("Right division with d ≥ 2": Theorem 3 a reduces existence of Q with Q∘G ≅ F to membership of residuals in the image of T_k : D ↦ D∘G_d, and no description of that image is given). Draws on (provenance only, pinned at 65b448f): library/laws/species-division.md (Theorem 3), library/laws/substitution-cancellation.md (left cancellation; §6, the wreath formula for a molecular species of a sum of molecular species).

## 2026-12-08 — frozen rule

Written before any proof, record or witness.

**Question.** For G_d homogeneous of degree d ≥ 1 and k ≥ 1, describe the image of T_k : B(S_k) → B(S_{kd}), D ↦ D∘G_d, (i) over ℚ, (ii) over ℤ (is the integral image saturated in the rational one?), (iii) on species (is every species in the image the image of a species: "positivity of preimages"?). Where the answer is clean, turn it into a structural criterion for F ≅ Q∘G. Where it is not, give exact counterexamples and say precisely which hypothesis separates the cases.

**Hypotheses fixed in advance.** Species in the sense of `bll-2013` Definition 1.3 (p. 9); substitution as `bll-2013` Definition 2.14 (p. 37); virtual species as in product-cancellation Corollary 5; molecular species X^n/H as in the drawn-on records. All statements are about isomorphism classes; F[U] finite.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9) only through locators already checked in the drawn-on records. `bll-1998` not accessible: whatever it states about these images is `unknown`. No literature on plethysm of Burnside rings is admitted; no priority is claimed.

**Accuracy rule.** Independently proved only with the complete argument in the record; computational evidence only for what witness.py checks, with its range printed; a finite check never upgrades a general claim. Every counterexample is exhibited explicitly and verified by a route independent of the search that found it (the substitution recomputed from explicit structures or from marks, not only from the wreath formula). Every positive computational verdict (saturation, positivity) carries an exact certificate checked in rational arithmetic, never only a floating-point LP verdict. Every named mutation in the witness must be detected; an undetected one is recorded here.

**Budget.** One working session (about three hours), one integrated PR. Degrees kd ≤ 8 for computation. Whatever is not settled is recorded as a precise open question.

## Exploration and attempts

1. Exploration (scratch code in /tmp, not kept; superseded by witness.py). Built T_k by the wreath formula of substitution-cancellation §6 for every G_d with up to three summands, d ≤ 4, kd ≤ 8, and tested saturation (Smith divisors) and species preimages (a floating-point LP: minimise x_j subject to T_k x ≥ 0). Pattern on the first sweep: every multiplicity-free G_d passed both; only G_d = g·M (g ≥ 2) failed. First conjecture: "species preimages iff some g_i = 1; saturation iff gcd g_i = 1".
2. Attempted proof for a multiplicity-1 summand M: show the row of T_k at K ≀ H is a unit row. A support argument (elements of K ≀ H supported in a d-set lie in the base group) shows that the base group of K ≀ H is the product of the block automorphism groups of any structure with that automorphism group, so M^k ≅ ∏_B M_B as molecular species, and applying Φ gives m^k = ∏_B m_B. This forces every block to be of type M only when m is a vertex of the atom polytope. Predicted counterexample to the unit-row claim at a non-vertex: G₄ = X⁴ + X²E₂ + E₂² (x²e is the midpoint of x⁴ and e²); confirmed: row (3, 1). Species preimages still held there (vertex summands X⁴ and E₂² have multiplicity 1).
3. First conjecture refuted: G₄ = 2X⁴ + X²E₂ + 2E₂² has a multiplicity-1 summand, but (4E₂ − X²)∘G₄ is a species. Replaced by: a unit *vertex* suffices for all k (proved: Theorem 1–2), and at k = 2 the exact criterion is an isolated unit (a multiplicity-1 summand that is not a midpoint; proved: Theorem 3). 3X² + 2E₂ (saturated, no unit) fails at k = 2.
4. Saturation: the vertex rows are the matrix of D ↦ D(g_v X), whose determinant is a power of g_v; so a vertex multiplicity prime to p makes T_k injective mod p (proved: Theorem 4 a). The case of vertex multiplicities with a common factor and overall gcd 1 (2X⁴ + X²E₂ + 2E₂²) is saturated at k = 2 by computation and left open.
5. Higher k without a unit vertex and without an isolated unit is open; the smallest candidate in the atom polytope (2X⁶ + X⁴E₂ + 2E₂³, k = 3, degree 18) is beyond the witness.
6. Witness (witness.py) written self-contained with exact arithmetic only: no LP verdict is used; positive verdicts carry the vertex-row or coefficient certificate, negative ones the explicit species (4E₂ − X²)∘G_d. The first full run failed one W3 lookup (two summand lists with the same classes [0, 1, 6] matched; the filter now names the multiplicities); W0–W2 had passed.
