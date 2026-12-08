# Investigation log: pointwise against collective evaluation

Investigation `species-foundations--pointwise-collective` (across structural-operations). Append-only. Taken under the routine preference for synthesis (run 20261208T120036Z-0e2b38) with the independent question: when does enumerating whole orbits or fibres of a species construction give what pointwise evaluation gives, and at what cost?

## 2026-12-08 — frozen rule, before writing the witness

**Terms.** *Pointwise* evaluation of a degree-n species F reads fixed points: fix F[σ] for σ ∈ S_n (cyclic marks, Z_F) or |F[n]^K| for subgroups K (marks). *Collective* evaluation reads whole orbits or fibres: orbit counts |F[n]/K| (the type series is K = S_n), and fibre sizes of a natural map F → G.

**Records read (pins at master a7b3bd2).** series-invariant-hierarchy (hierarchy, Burnside kernel, Young triangularity §4 b), mark-calculus (seven formulas, section-closed compatibility, controls §2), compatible-invariants (Young marks), differentiation-and-forgetting (type series and ′), polya-sampling (§6 × refused), type-ranking (§5), operation-types ((3), (4), (5): ⊡ under ∘, inflation), graded-restriction (inflation = grading), fixed-structures (§3 F^fix, Burnside as fibres), lyndon-residue (statement: torsor fibres), structured-words-and-relations §7.2 (T_{F×G} = Hall product).

**Questions (frozen).**
Q1. Which orbit-count families determine what? Is every orbit count |F[n]/K| a function of Z_F, and do the Young orbit counts recover Z_F?
Q2. Contrast with Young *marks* (compatible-invariants): are Young marks and Young orbit counts comparable?
Q3. For each operation slot (+, ·, ∘ inner/outer, ′, •, ×, □ inner/outer, ⊡), does the type series (collective) of the result depend only on the operands' type series? Minimal counterexamples where not; also at the level (F(x), F̃(x)).
Q4. Where the type series fails (× above all), does richer collective data — orbit counts at Young subgroups, i.e. coloured type counts — restore an exact rule, and with what fixed matrix?
Q5. When does the naive collective product T_F·T_G equal T_{F×G}?
Q6. Fibres: for a natural φ : F → G, when do fibre sizes over types give T_F; how does F ↦ F^fix treat ·, ×?

**Method (frozen).** A fresh witness.py: species as explicit structures on label tuples with a single recursive relabelling transport (ints are labels); operations +, ·, ∘, ′, •, ×, □ built generically; fixed points by direct action; orbits by union-find under generators; subgroups of S_n as closures of all pairs of elements (n ≤ 4: every subgroup is 2-generated; checked by counting 1, 2, 6, 30). Young orbit counts by orbit enumeration under S_μ; matrices exact over Q (fractions). Schur coefficients from Murnaghan–Nakayama characters, checked by Σ_λ (f^λ)² = n!.

**Decision rules.** (1) A rule is reported as holding only with a proof; the witness is evidence on a finite zoo, never the proof. (2) A failure of descent is claimed only with an explicit pair whose outputs differ at the stated level, computed by orbit enumeration. (3) Every formula check has a named mutation that must be detected.

**Budget.** One session; n ≤ 5 for most checks (n ≤ 4 for all-subgroup checks, n ≤ 6 where cheap); one library record; one PR.

## 2026-12-08 — results against the frozen rule

**Witness.** witness.py, written fresh (no imports from other investigations): 2 581 checks, 0 failures, about 3 s; mutations orbit-as-mark (310), young-no-average (210), gram-identity (120), hall-with-trivial (137), colour-as-mark (192), fibre-size (3), hook-shift (43) each detected. Subgroup totals 1, 2, 6, 30 for S_1..S_4 confirm that closures of pairs give every subgroup there. First run failed on two witness bugs, not on mathematics: integer tags were relabelled as labels (tags made strings), and an iterated derivative reused one star label (stars now numbered).

**Q1.** Yes: orbit counts at every subgroup are Burnside averages of cyclic marks; the Young rows invert by dominance triangularity (diagonal 1/Π μ_i). Record Theorem 1.
**Q2.** Incomparable: C4 / X4/V4 (equal Young marks, Young orbits 2 against 3 at S_(2,2)); L3+2E3 / 2X·E2+C3 (equal Young orbits, Young mark 2 against 0 at S_3). Proposition 2.
**Q3.** Table of Theorem 3. Type series descends for +, ·, inner ∘, ⊡, restriction; fails for outer ∘, ′, •, ×, □ (both) with E2/X² in degree 2; the pair (f, t) fails for the same slots with X·E2+C3+E3 / 3C3 in degree 3, the least possible degree (S_2-sets are determined by size and orbit count). The inner-□ check under E2 was vacuous for the degree-3 pair (E2 on six points is empty); replaced by ℘, giving 24 against 36.
**Q4.** Yes: t_{F×G} = o_Fᵀ D⁻¹ o_G with D the Young double-coset matrix, D = A diag(z) Aᵀ. Theorem 4.
**Q5.** t_{F×G} ≥ t_F t_G, equality iff Aut(s)Aut(t) = S_n for all type pairs iff no shared non-trivial irreducible. Non-trivial equality cases found in degrees 3 and 4. Proposition 5.
**Q6.** Fibre orbit formula and F^fix on +, ·, ×. Proposition 6.
**Extra.** Derivative type series are the hook rows (Corollary 2 b), which identifies the intermediate invariant of differentiation-and-forgetting; inflation of operation-types / graded-restriction is the colour device of Corollary 2 (c).

**Not done.** Ranking of F×G types from Young data; timing of collective Young-count computation; multisort and weighted forms; second reader.
