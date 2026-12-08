# Investigation log: the converse of the mark-compatibility theorem

Investigation `species-foundations--compatible-invariants-converse`. Append-only. Entered under the routine's preference for second readings and open questions in species foundations: library/laws/mark-calculus.md §6 lists as *unknown* "whether every invariant of species that is compatible with all seven operations and refines F(x) is μ_𝒞 for some section-closed 𝒞 (the converse of Theorem 2.1)". No peer holds a species-foundations investigation at entry; the second readings of mark-calculus and series-invariant-hierarchy are both merged, so a further second reading there would duplicate; this open question is the item both of their deltas name first.

## 2026-12-08 — frozen rule, before any computation

**Question.** (Q1) For which invariants does the converse of mark-calculus Theorem 2.1 hold, and with which operations? (Q2) Is any operation of the seven indispensable for it: is there an invariant compatible with the other six, refining F(x), that is not μ_𝒞? (Q3) What can be said without linearity?

**Setting fixed in advance.** An *invariant* is an equivalence relation ~ on (isomorphism classes of) species; *compatible* with a unary operation means F ~ F′ ⇒ op F ~ op F′, with a binary one F ~ F′ and G ~ G′ ⇒ F op G ~ F′ op G′ (for ∘ only with G[∅] = ∅). It is **rationally linear** if there are subspaces W_n ⊆ B(S_n) ⊗ Q (B the Burnside ring) with F ~ G iff F_n − G_n ∈ W_n for every n (F_n the degree-n part). Marks, sections, μ_𝒞 and the seven formulas are those of mark-calculus §§0–2, used as proved there.

**Hypotheses (to be tested, not assumed).** H1: a rationally linear invariant compatible with × is "marks at a family 𝒦 = (𝒦_n)" of subgroup classes. H2: compatibility with ·, ∘, □ forces closure rules on 𝒦 (restriction to invariant unions; quotient on and stabiliser of an invariant partition; image ρ_G(K) on G[n]), and these force 𝒦_n = {K ≤ S_n : K ∈ 𝒞} for the section-closed class 𝒞 of abstract groups occurring in 𝒦. H3: the family of Young subgroups is closed under every rule except the □ rule, so Young marks are compatible with +, ·, ×, ′, •, ∘, refine F(x), and are not μ_𝒞. H4: marks reduced modulo an integer at a section-closed class are not □-compatible (so integrality does not trivially add counterexamples).

**Method (frozen).** `witness.py`, standalone, written for this investigation (no import of earlier witnesses). (A) Rule closure: subgroup classes of S_m for m ≤ 6 by closure under adjoining elements and conjugacy canonical forms; the four rules (R1 invariant unions, R2 partitions, R3 images on S_n-sets of size ≤ 6, R4 adding a fixed point) applied to closure inside degrees ≤ 6, starting from each single class of degree ≤ 4; compare the closure with {L ≤ S_m, m ≤ 6 : L isomorphic to a section of K}, isomorphism decided by an invariant fingerprint plus explicit isomorphism search when fingerprints agree. (B) Young: the Young family in degrees ≤ 6 is checked closed under R1, R2, R4 and not under R3. (C) Brute force on explicit structures: species built as structure lists with transport; pairs with equal Young marks and not isomorphic; their composites under +, ·, ×, ′, •, ∘ (both sides), and □, marks counted at every Young subgroup up to the degree budget. (D) H4 by explicit computation.

**Decision rules.** (1) A theorem is claimed only with a proof written in the record; checks corroborate. (2) A closure mismatch in (A) refutes H2 as stated unless it is a truncation artefact explained by an explicit route through degree > 6, which must then be named. (3) The counterexample H3 needs a proof of compatibility and an explicit pair separated by □, computed from structures. (4) What is not reached is recorded as unknown; non-linear invariants are not claimed beyond what is proved.

**Budget.** One session, about two hours of work; degrees ≤ 6 for subgroup computations, composites of degree ≤ 6 for brute force; one integrated PR.

## 2026-12-08 — results against the frozen rule

`witness.py`: 2383 checks, 0 failures, about 45 s (transcript witness-output.txt). One failure on the first run was a witness error, not a mathematical one: section F used E₃ as the outer species, whose structures on a set exist only when the set has 3 elements, where the 3-subset species E₃·E was meant; corrected before the transcript was written.

- H1 proved (record Lemma 1.1), via the mark isomorphism and the ideals of a product of fields.
- H2 proved in the form of Theorem 1, needing only ×, ∘ and □ (not ·, ′, •, +). (A): truncated closure inside degree ≤ 6 never leaves the section set (decision rule 2: no refutation); it is incomplete for five degree-4 classes (S₄: 34 of 57), a truncation artefact named by rule 2: step (a) passes through the regular action of degree |K| ≤ 24 and step (b) through coset blocks of that action. (C) carries out (a)–(c) on explicit groups with those intermediates and reaches exactly the predicted classes for all 18 classes of degree ≤ 4.
- H3 confirmed and proved (record Theorem 3): Young subgroups closed under the rules for +, ·, ×, ′, •, ∘ (invariant partitions of S_λ: singletons of shattered parts and unions of whole parts); not under □ (143 exits in degrees ≤ 6, first one S₂ acting on 2X²[2] as a double transposition). Two explicit pairs, computed from structures.
- H4 confirmed for q = 3. The general integral case and non-linear invariants remain unknown (record §5); stated, not claimed.

Budget: within one session.
