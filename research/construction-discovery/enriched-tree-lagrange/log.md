# Investigation log: Lagrange inversion for R-enriched rooted trees, natural and not

Investigation `construction-discovery--enriched-tree-lagrange`. Append-only. Entered under a launch preference for construction-discovery (run 20261208T135458Z-e35d05). Draws on (provenance only, pinned at e7d8338): library/laws/newton-iteration-strahler.md (the R-enriched rooted trees A_R and the spine L(X·R′(B)) of a Newton step), library/laws/dissymmetry-trees.md (R-enriched free trees). Gap located in library/realisations/bll1998-contents-map.md §3: "solutions of Y = X·R(Y) are R-enriched rooted trees (xv) ... general R not stated as a record (*gap*)"; the 1998 ch. 3 (Lagrange inversion, §3.1, p. 164) has no record and its body is not freely available.

## 2026-12-08 — frozen rule

Written before any proof, record or witness.

**Question.** For an arbitrary species R and A = A_R the species of R-enriched rooted trees:
1. Does A_R characterise the equation A ≅ X·R(A) (existence; every solution isomorphic to it) for every R, including R[∅] = ∅?
2. Which species-level forms of Lagrange inversion |F(A)[n]| = (n − 1)!·[t^{n−1}] F′(t) R(t)^n are natural isomorphisms? Give explicit natural maps for the derivative (F∘A)′ and the "Lagrange configurations" (R-enriched functional digraphs) that count the right-hand side, decide exactly for which (F, R) the two are isomorphic species, and give the bijection that does exist (on which category it is natural).
3. Is there an exact cycle-index form, Z_{F(A)} computed by Lagrange inversion in x₁ alone over the coefficient ring ℚ[[x₂, x₃, …]]?

**Hypotheses fixed in advance.** Species in the sense of `bll-2013` Definition 1.3 (p. 9), finite F[U]; substitution `bll-2013` Definition 2.14 (p. 37), derivative Definition 2.21 (locator to be checked), cycle index of a substitution Theorem 2.15 (p. 39). L-species and ρ as in library/laws/ordered-label-calculus.md. Virtual species and cancellation as in library/laws/product-cancellation.md, library/laws/substitution-cancellation.md.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9), locators already checked in the drawn-on records or checked here in extracted text before use. `bll-1998` not accessible beyond its free front matter: what its §3.1 states is `unknown`, and nothing here is attributed to it. Literature (Joyal 1981, Labelle 1981/1985) not admitted: named only as unread pointers, never as support.

**Accuracy rule.** Source-stated only with a checked locator; independently proved only with the complete argument in the record; computational evidence only for what witness.py checks, with its range printed; a finite check never upgrades a general claim; every named mutation must be detected, and an undetected one is recorded here.

**Decision rule for computational claims.** Natural bijections are checked as maps: bijective (forward and inverse composed to the identity both ways) and equivariant under every permutation of the label set (n ≤ 5) or of a generating set. Non-isomorphism claims are checked by an invariant computed independently of the map under test (isomorphism-type counts by Burnside from explicit structures). Cycle-index identities are checked against fixed-point counts of explicitly constructed structures, not only against another series computation.

**Budget.** One working session (about three hours), one integrated PR. Anything not settled in that time (for instance a closed form for fix A_R[σ] for general R) is recorded as open, not guessed.

## Exploration and attempts
