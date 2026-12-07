# Investigation log: the mark calculus (operations on tables of marks)

Investigation `species-foundations--mark-calculus`. Append-only. Entered from the 7 December 2026 campaign leads (docs/campaigns/2026-12-07.md), lead 6 (condensation), with the routine's preference for those leads. Leads 1, 4 and the ch. 1 part of lead 5 were already held by peers when this was claimed (holds `species-foundations--ch1-exercises`, `species-foundations--ch1-remaining-units`, `structural-operations--functorial-words-and-complexes`, `structural-operations--structured-words-and-relations`); leads 2, 3 and the 1998 tables of lead 5 need `bll-1998`, of which no freely available copy is known (sources/registry.tsv), so they are obstructed for this participant.

## 2026-12-07 — frozen rule, before any computation

**Question.** Four library records each compute with the *marks* φ_K(F) = |F[n]^K| (K ≤ S_n) for one operation: cartesian-product §3 (×), functorial-composition §5 and functorial-composition-as-restriction §4 (□), series-invariant-hierarchy §4 (cyclic marks = Z_F). series-invariant-hierarchy §7 leaves as *unknown* whether any subgroup-indexed invariant finer than Z_F "fits the operations". Condense: (Q1) give, once, the action of each of the seven operations +, ·, ×, ′, •, ∘ (G[∅] = ∅), □ on marks, with proof; recover the source's cycle-index formulas (bll-2013 Prop. 2.3, 2.10, Thm 2.15, Prop. 2.25, 2.33, 2.38, 2.44) as the cyclic case. (Q2) Decide which families of marks are compatible with all seven operations, and how the resulting invariants are ordered between Z_F and isomorphism. (Q3) State the multisort and weighted forms.

**Hypotheses (to be tested, not assumed).** H1: every operation's mark at K is expressed through marks of the operands at groups that are homomorphic images of subgroups of K (sections of K). H2: hence, for any class 𝒞 of finite groups closed under isomorphism, subgroups and homomorphic images, the 𝒞-marks (φ_K for K ∈ 𝒞) are an invariant compatible with all seven operations; 𝒞 = cyclic gives Z_F. H3: cyclic ⊊ abelian ⊊ nilpotent ⊊ solvable ⊊ all give strictly finer invariants in some degree, with explicit witnesses. H4: in weighted species (monomial weights) the substitution formula needs the Adams operation w ↦ w^k on block-orbit weights.

**Method (frozen).** `witness.py`, standalone. Species are realised on arbitrary finite label sets by explicit structure lists and transport (no series formula used on the brute-force side). Operations are built from their definitions in bll-2013 (Def. 2.1/2.5 sum, 2.8 product, 2.14 substitution, 2.22 derivative, 2.31 pointing, 2.35 Cartesian product, 2.40 functorial composition). Left side: marks of the composite by counting structures on [n] fixed by generators of K. Right side: the proposed formula, evaluated with marks of the operands computed by brute force at the derived groups. Subgroups of S_n by closure under adjoining elements, classes by conjugation; group properties (cyclic, abelian, nilpotent, solvable) decided by explicit computation (element orders; commutators; upper central series; derived series). Ranks of mark submatrices exactly over Q (fractions).

**Decision rules.** (1) A formula is confirmed only if it matches the brute force for every subgroup class K of S_n in the stated range and every operand pair in the stated catalogue; one mismatch refutes it as stated. (2) A claimed separation of two invariants needs an explicit pair of species and the differing mark, computed from structures. (3) Compatibility (H2) is proved, not inferred from checks; checks only corroborate. (4) Kernel dimensions are claimed only for the degrees computed.

**Budget.** One session. Degrees n ≤ 4 for the formula checks on composite operations (≤ 5 where cheap), subgroup classes of S_n for n ≤ 5 (n = 6 if the closure finishes in minutes), one integrated PR. What is not reached is recorded as unknown.

## Sources read

- `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, cached copy hash-verified 2026-12-07), extracted text, not image-checked: Prop. 2.3 (p. 30), Prop. 2.10 (p. 32), Thm 2.15 (p. 38), Prop. 2.25 (p. 44), Prop. 2.33 (p. 48), Prop. 2.38 (p. 52), Prop. 2.42 and 2.44 (p. 56); Thm 1.13 (p. 18). `bll-1998` not accessible; nothing from it is used.

## 2026-12-07 — correction to the "Sources read" entry above, before the record was integrated

Printed pages recomputed from the form-feed leaf count of the pinned PDF text (printed = leaf − 4, as in species-axioms-and-cycle-types): Prop. 2.10 is on p. 33 (not 32), Thm 2.15 and Def. 2.16 on p. 39 (not 38), Prop. 2.44 on p. 57 (not 56). Also read: Definitions 2.1 (p. 29), 2.9 (p. 32), 2.14 (p. 37), 2.22 (p. 43), 2.31 (p. 47), 2.35 (p. 51), 2.40 (p. 55). The entry above is kept as written.

## 2026-12-07 — results against the frozen rule

`witness.py`: 5720 checks, 0 failures, about 8 s (transcript witness-output.txt). Subgroup classes of S_n for n ≤ 5 only (n = 6 not attempted within budget).

- H1 confirmed (and proved, record §1): every formula matches brute force at every subgroup class in range; the derived groups are sections (witness §2, 342 derived groups inherit each level).
- H2 proved (record §2, Theorem 2.1); corroborated on separating pairs (witness §5, 137 checks).
- H3 confirmed: kernel dimensions (cyclic, abelian, nilpotent, solvable, all) = (1,1,1,0,0), (6,4,3,0,0), (12,10,9,2,0) in degrees 3, 4, 5, and Proposition 3.1 proves dim = c(n) − c_𝒞(n) in general; explicit separating pairs at every step.
- H4 confirmed: weighted substitution needs ψ_{|O|}; without it 39 of 108 cases fail.
- **First-draft error, kept for the record.** The first version of the Young-subgroup control asserted that marks at Young subgroups are functions of the permutation character, confusing fixed points of S_λ with orbits of S_λ (Frobenius reciprocity counts orbits). The rank check failed (3 failures, degrees 3–5) and the claim was withdrawn; the control now exhibits C₄ and X⁴/V₄, equal at Young subgroups, separated by – □ (E•×E•).
- The search for a "no-pair" Young control in degrees 3, 4 under ′ and E₂ □ – found nothing; the separation needs an inner species whose ρ-image of a Young subgroup is not Young.
- Not reached: the converse of Theorem 2.1, virtual species, n ≥ 6, minimality of pairs.
