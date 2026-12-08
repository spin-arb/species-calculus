# Investigation log: cancellation for substitution of species

Investigation `construction-discovery--substitution-cancellation`. Append-only. Draws on library/laws/product-cancellation.md at 714feb3 (provenance only), whose §7 lists "cancellation for substitution" as not treated.

## 2026-12-08 — frozen rule

Written after a first exploratory computation (rank and collision checks for degree ≤ 6, which found nothing) and before any proof, record or witness was written.

**Question.** Left: F∘G ≅ H∘G with G[∅] = ∅, G ≠ 0 ⇒ F ≅ H? Right: F∘G ≅ F∘H with G[∅] = H[∅] = ∅, F not constant ⇒ G ≅ H? Plan: reduce each by a lowest-degree argument to homogeneous lowest components; decide those by a proof or a counterexample; record boundaries (G = 0; constant F; degree 0; one side's component zero).

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, re-fetched and verified 2026-12-08), extracted text: Definition 1.3 (p. 9), Definition 2.14 (p. 37), Theorem 2.15 and Definition 2.16 (p. 39), p. 42 (unit and associativity). Printed page = PDF leaf − 4 in this range. `bll-1998` not accessible: anything it may state is `unknown`. Web search for prior statements is a lead only.

**Accuracy rule.** Source-stated only with a checked locator; independently proved only with the complete argument in the record; computational evidence only for what witness.py checks, with its range printed; a finite check never upgrades a general claim; every mutation named in the witness must be detected.

**Budget.** One working session (about three hours), one integrated PR.

## Exploration and attempts

1. Exploratory computation (scratch, not kept as evidence; superseded by witness.py W4, W5): for nk ≤ 6, D ↦ D∘G_k has full rank on B(S_n) for 67 inner G_k with ≤ 3 orbits; for mn ≤ 6, F_m(A) pairwise distinct over 6 212 values. No counterexample.
2. Right cancellation, reduction (proved, record §4): when G and H share a lowest degree d below the first differing degree n, the first differing component of F∘G is (F_m′∘G_d)·G_n, and product cancellation finishes. Remaining: F_m(A) ≅ F_m(B) for homogeneous A, B of the same degree.
3. Left cancellation, lowest step by marks. Attempt with Q = T ≀ K ≤ S_{nk}: if the base group contains S_k^n, any Q-invariant partition into k-blocks is the column partition (a block meeting a column properly is moved by a transposition inside that column onto an overlapping block), so the mark of D∘G_k at S_k ≀ K is (mark of D at K)·f^{o(K)}, f = number of S_k-fixed G_k-structures; f ≥ 1 gives injectivity. This proves the lowest step whenever G_k has an E_k-summand. For general T the invariant partitions include blocks running across columns (each meeting a column in a T-invariant set), and neither |T| nor the induced group on blocks gave a triangular order (counterexamples to both orderings were found by hand: T = S_2 ⊕ 1 on 3 points allows blocks with trivial stabiliser; T = 1 on 2 points, K = S_2 induces the trivial group on the row partition). Abandoned in favour of 4.
4. A derivative attempt: D∘G = 0 ⇒ (D′∘G)·G′ = 0 ⇒ D′∘G = 0 by product cancellation, so by induction D′ = 0; but differentiation is restriction to S_{n−1} and is not injective, so this leaves the fixed-point-free marks. Not pursued.
5. The shift S ↦ S(1 + X) (unlabelled extra points). It commutes with substitution, turning G_k into a constant c plus W with W_1 = gX, g ≥ 1; with a degree-1 inner part the lowest-degree argument closes by Lemma 3 (marks of Q(gX) = marks of Q times g^{o(K)}), and the top-degree part of the shift returns D. The same shift settles the right lowest step (the ∅-part fixes the number of types, then the degree-1 part of F_m(c + Y) makes the argument linear) and gives a second proof of product cancellation. Proved in the record, §§1–5.

## Results against the frozen rule

**Outcome.** Record library/laws/substitution-cancellation.md: left cancellation for every G ≠ 0, right cancellation for every non-constant F, both with necessary hypotheses; the shift lemma with an explicit bijection; product cancellation reproved without unique factorisation.

**Witness.** witness.py, 8 263 checks, 0 failures, about 70 s (witness-output.txt): W1 subgroup classes; W2 wreath formula against substitution built from structures (269 cases); W3 the shift lemma, both sides built from structures independently of W2 (79 cases, every degree); W4 left lowest-step ranks (67); W5 right lowest-step distinctness (6 212); W6 the multiplier mark identity (111). Mutations M1 (no quotient in the shift), M2 (colour-blind wreath), M3 (labelled counts only) detected. A first M3 (colour-blind wreath in W4) was *not* detected — the rank did not drop in range — and a second (stabiliser orders) was also not detected in W5; both were replaced, before the final run, by the labelled-count coarsening, which is detected. Recorded here because a mutation that is not detected says the check would not have seen that error.

**Refuted or corrected during the work.** The witness docstring and record first stated W2/W3 ranges as "at most two orbits"; the code tests exactly two orbits (repetitions allowed) in one range and one orbit in another; the record states the ranges as tested.

**Budget.** Within the frozen bound.
