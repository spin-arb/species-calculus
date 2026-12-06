# Investigation log: noncommutative evaluation of species structures

Investigation `enrichment-and-transport--noncommutative-evaluation`. Append-only. Draws on (provenance only) library/constructions/one-hole-word-contexts.md and library/laws/differentiation-and-forgetting.md at 8ff36ec, and on docs/journal/2026-12-05-algebra-of-computational-structures.md §3 (valuations along structures).

## 2026-12-06 — frozen rule, before the record was written

**Question.** Weighted species (`bll-2013` ch. 3) take weights in a commutative ring and multiply them over unordered blocks. Which structure must a species carry for values in a noncommutative monoid or algebra to pass through sum, product, substitution and differentiation? Specifically: (1) locate the commutativity the classical treatment uses; (2) characterise the uniform ways of multiplying values along an F-structure, in all monoids and modulo cyclic rotation, as natural transformations into the species of linear orders L and of cyclic orders C; (3) give a structural criterion on automorphism groups for each; (4) derive the noncommutative chain rule for ordered substitution and the trace version for cyclic substitution, and the relations of L′ ≅ L·L, C′ ≅ L and the forgetful maps L → C, L → E to the two-sided and cyclic derivatives of noncommutative words; (5) inverse operations (recovering a value from its derivative) and exactly what each forgetting loses; (6) sharp counterexamples, including where the companion records' invariants fail to see the difference.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, re-fetched and verified 2026-12-06) ch. 3 §3.1 and Exercise 3.7, checked against rendered page images for every source-stated item, extracted text otherwise (said so). `bll-1998` locators only where already checked in the companion records; this session has no copy of `bll-1998`, so any new `bll-1998` locator is recorded as unchecked. Supplementary literature (noncommutative difference quotients, cyclic derivatives, operads) is a lead only, never evidence.

**Accuracy and completeness rule.** Same as the companion investigation: *source-stated* only with a locator checked against a page image (or explicitly marked as located in extracted text); *independently-proved* only with the complete argument in the record, including boundary cases (empty set, sizes 1 and 2) and, for isomorphisms, explicit inverse and naturality; *computational-evidence* only for what `witness.py` checks, with its finite range printed. A finite check never upgrades a general claim. A failed check of a stated result is recorded here and the statement corrected or withdrawn, never silently weakened. Novelty is never claimed: where a result plausibly exists in the noncommutative-algebra or operad literature it is marked "novelty unknown".

**Budget.** One working session (about four hours of effort), one record (library/laws/noncommutative-evaluation.md), one witness script and one integrated PR. At the bound, stop with a precise handoff; open questions are recorded as `unknown` or `conjecture`.

## Sources read

- `bll-2013` Definition 3.2 (p. 76, leaf 80), Proposition 3.5 and Definition 3.6 (p. 77, leaf 81, image-checked), Table 3.1 and Definition 3.9 (p. 79, leaf 83, image-checked), Exercise 3.7 (pp. 96–97, leaves 100–101, extracted text only).

## 2026-12-06 — results against the frozen rule

**Method.** Each statement was proved by hand, then exposed to `witness.py` (15 291 finite checks, all passing; ranges printed). The first run failed on a script defect (ordering frozensets by inclusion when comparing block sets), not on mathematics; fixed and rerun. A count formula for trace evaluations of cyclic semiregular groups was found from the printed table, then proved, then added as a check; it is recorded as proved because the argument is in the record, not because the table fits.

**Outcome.** One record, library/laws/noncommutative-evaluation.md. Located: the classical treatment's commutative ring and unordered block product (`bll-2013` pp. 77, 79). Proved: evaluations natural in all monoids are natural transformations into L (multilinear), 1 + C (traces), E (commutative, unique); criteria on automorphism groups (trivial; cyclic and free; free for the derivative) with a count; ordered substitution independent of the chosen order up to isomorphism; the two-sided chain rule; the trace-to-word lift of the cyclic derivative; no natural C∘C → 1 + C; the cyclic and commutative derivatives of words as derivatives of the forgetful maps L → 1 + C and L → E, with Euler-type inverses and their kernels. Counterexamples: noncommuting product; classical chain rule at size 2; C₄ against X⁴/V₄ separated by trace evaluations though identified by the companion record's derivative invariants.

**What the encounter exposed.** The structural distinction that noncommutative values require is exactly an equivariant order on the blocks; the derivative supplies one (marking a point breaks a free symmetry) and so moves a species up the hierarchy 1 + C → L, which is why the chain rule must keep the hole's two sides.

**Budget.** Within the frozen bound: one session, one record, one PR. Open questions recorded as `unknown` findings.
