# Investigation log: division in the species calculus

Investigation `construction-discovery--species-division`. Append-only. Entered with a preference for synthesis: what the 8 December records now enable when composed. Draws on (provenance only, pinned at b64dc29): library/laws/product-cancellation.md (unique factorisation; R = ℤ[atoms]; Theorem 3), substitution-cancellation.md (left and right cancellation; Lemma 4; the derivative step of Theorem 6), cartesian-product.md (marks; Theorem 4.1), compositional-roots.md (homogeneous decomposition), iteration-times.md (ℚ-species, rational iterates). Each of product-cancellation §7 and substitution-cancellation §7 lists the existence of quotients as not done.

## 2026-12-08 — frozen rule

Written before any proof, record or witness.

**Question.** Given species F, G, when is there a species Q with (a) G·Q ≅ F, (b) Q∘G ≅ F (G[∅] = ∅, G ≠ 0), (c) G∘Q ≅ F (Q[∅] = ∅, G not constant), (d) G × Q ≅ F? Cancellation already gives uniqueness in (a)–(c); the task is existence: a construction of the unique candidate, a degree-by-degree decision procedure, and exact obstructions (where a virtual or rational quotient exists but no species does, or where integrality fails). For (d), where quotients are not unique, describe the solution set and decide existence.

**Hypotheses fixed in advance.** Species in the sense of `bll-2013` Definition 1.3 (p. 9), finite F[U]. Virtual species as in product-cancellation Corollary 5; ℚ-species as in iteration-times. Substitution as `bll-2013` Definition 2.14 (p. 37).

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9) through locators already checked in the drawn-on records; any new locator is checked in extracted text before use. `bll-1998` not accessible: whatever it states is `unknown`.

**Accuracy rule.** Source-stated only with a checked locator; independently proved only with the complete argument in the record; computational evidence only for what witness.py checks, with its range printed; a finite check never upgrades a general claim; every named mutation in the witness must be detected, and an undetected one is recorded here.

**Decision rule for computational claims.** Every claimed counterexample (a virtual quotient that is not a species; a Cartesian equation with mark-wise solutions and no species solution) is exhibited explicitly and verified by an independent construction (marks against structures, or two different computations), not only by the algorithm under test.

**Budget.** One working session (about three hours), one integrated PR. If (c) for lowest degree m ≥ 2 or (d) cannot be settled in that time, they are recorded as precise open questions, not guessed.

## Exploration and attempts

1. Plan from the drawn-on records (before computing). Uniqueness of quotients is already known in (a)–(c) (product cancellation; left and right substitution cancellation; all extend to ℚ-species by linearity, or, for right cancellation, via the domain ℚ[atoms]). Candidate procedures: (a) degree-by-degree exact division by the lowest homogeneous part G_d in ℤ[atoms]; (b) top-down inversion of the injective linear maps D ↦ D∘G_d; (c) one non-linear homogeneous step, after which every later component enters linearly through a single marked block, i.e. through a product with P = G_m′∘Q_e, so (c) reduces to (a); (d) Cartesian Theorem 4.1 of cartesian-product read as a description of the solution set.
2. First witness run (witness.py as first written): all checks passed, but the Cartesian obstruction search reported 0 obstructions over targets with at most two orbits although the hand-built instance (X·E₂ + C₃) × Q ≅ X³ + 3X·E₂ is one (its target has four orbits). A wider exploratory search (scratch, not kept) then reported obstructions already for G = X², F = 2E₂; these were spurious: the per-stabiliser test (mutation M3's "local" decision) omitted the necessary condition that F's marks vanish wherever G's do. Corrected before any record was written: "locally solvable" now includes that condition. The virtual-solution search now prefers the smallest mark values.
3. Corrections found while writing the record, before the final run: E₂∘X² was first described with automorphism group D₄; it is X⁴/⟨(1 3)(2 4)⟩ (the order inside each ordered pair is kept). The conclusion (no fixed point, so X does not divide it) is unchanged. The first statement of Theorem 3 b claimed Q = F∘G^⟨−1⟩ with an associativity argument that used substitution with a virtual inner argument, which `bll-2013` does not define; it is now a computational remark, and the theorem claims only existence, uniqueness and integrality of the virtual right quotient. The left-division corollaries were restated so that no substitution into a virtual inner argument is asserted. The "not even ℚ-species" claim for E₂∘Q ≅ E₂ + X³ was narrowed to what is proved: no ℚ-combination Q₃ solves the degree-4 equation, given the forced Q₁, Q₂.
4. The obstruction search was mis-indented in the second run (it ran once per degree, not once per G) and reported 0; it then also covered transitive G, for which per-stabiliser and global solvability coincide (proved in the record). Restricted to G with two stabiliser classes and rerun.

## Results against the frozen rule

**Outcome.** Record library/laws/species-division.md: Theorems 1–3, 5 and 6 and Lemma 4, independently proved; every counterexample is exhibited and multiplied back by a route independent of the procedure that found it (W2, W6, W7), per the frozen decision rule.

**Witness.** witness.py, 216 956 checks, 0 failures, about 4 minutes (witness-output.txt): W0 subgroup classes, products by marks against products by atoms (87 pairs), substitution counts against exponential series; W1 product division by two routes; W2 four explicit obstructions and a degree-9 identity in ℤ[atoms]; W3 divisibility by X and E₂ for all 93 molecular classes of degree ≤ 6; W4 right division; W5 the one-block lemma; W6 left division and its two obstructions; W7 Cartesian division (6 154 planted equations; 15 obstructions of the local-global kind in range). Mutations M1 (no sign test), M2 (dividing by G_m∘Q_e), M3 (per-stabiliser decision) are each detected.

**Open, recorded in the record §8.** Composite divisors; the image of D ↦ D∘G_d for d ≥ 2; ℚ-solutions of the non-linear step; Cartesian extension problems; compositional factorisation (Ritt-type).

**Budget.** Within the frozen bound.
