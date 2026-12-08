# Investigation log: second reading of the series-invariant hierarchy

Investigation `species-foundations--series-hierarchy-second-reading`. Append-only. Self-chosen under the routine preference for second readings and open questions in species foundations: [series-invariant-hierarchy](../../../library/laws/series-invariant-hierarchy.md) says "No second reader", and its §4 and §7 leave items open that later records ([mark-calculus](../../../library/laws/mark-calculus.md) §3, [ch1-exercises](../../../library/laws/ch1-exercises.md) §8, [product-cancellation](../../../library/laws/product-cancellation.md)) may have settled or may settle with modest work.

## 2026-12-08 — frozen rule, before reading the source or the first witness

**Range.** The record as on master at 61fec0ac, every assertion in its statement and §§1–7, against `bll-2013` (SHA-256 8367784c…445b9, re-downloaded from the registry URL and hash-verified 2026-12-08) pp. 13–26 (§1.2 and Exercises 1.10–1.22). The first witness and series.py are read only after this reader's own witness is written and run.

**Reading rule.** Every locator in the record's sources line is checked on its printed page in extracted text (printed page = PDF leaf − 4); pp. 18, 20, 21, 24, 25 also as page images. A locator is *agreed* only if the cited item stands on the cited page; an argument is *agreed* only if re-derived here without contradiction. Each finding goes to findings.tsv with its verdict (agreed / corrected / added / open).

**Questions beyond the record (open items).**
Q1. Is the degree-4 pair of §4 (total size 7) minimal among S₄-set collisions, and is it the only one of its size?
Q2. Is the cyclic-marks matrix of full rank p(n) for every n, so that dim K_n = c(n) − p(n) for all n? Look for a proof from admitted records, and give a direct one if possible.
Q3. What is c(7), hence dim K₇?
Q4. Is "no arrow reverses" fully witnessed, including the equivalence F(x) = G(x) ⇔ F ≡ G?

**Method (frozen).** A fresh witness.py, written without reading series.py or the first witness.py: species as explicit S_n-sets of structures with transport; transitive S_n-sets as coset spaces S_n/H; fixed-point counts by direct action; subgroup classes of S_n by closure from a maximal-subgroup-free BFS (every subgroup K ≠ 1 equals ⟨M, g⟩ for a subgroup M of a smaller class and g ∉ M), conjugacy decided by an exact search; ranks exact over Q (fractions). Minimality (Q1) by exhaustive enumeration of pairs of non-negative orbit-multiplicity vectors of bounded total size, not by sampling.

**Decision rules.** (1) A collision is claimed minimal only after exhaustive enumeration of all smaller S_n-sets. (2) A rank claim is exact rational rank. (3) c(7) is accepted only if two independent invariants of the classes (order profile and an exact pairwise conjugacy test) agree on the count; the OEIS value A000638 is an external oracle, not evidence. (4) Every witness check has a mutation that must be detected.

**Budget.** One session; n ≤ 7 for subgroup classes, S₄-set sizes ≤ 7 for Q1 (larger only if cheap), one integrated PR.

## 2026-12-08 — results against the frozen rule

**Reading.** Every locator in the sources line stands on its cited page (extracted text of pp. 13–26; pp. 20, 21, 25 as page images at 80 dpi). Example 1.12 begins at the foot of p. 17, not on p. 18: locator widened. The record's chain uses F ≡ G ⇔ F(x) = G(x) and the failure of the converse implications without citing p. 20, where they are stated: locator added. p. 14's "(See Exercise 1.12)" means Exercise 1.2; already recorded in ch1-presentations.

**One wrong example.** §2's Ex. 1.19 b names E and E′ with E′[U] = {U} as distinct isomorphic species, but p. 11 defines E[U] := {U}, so that E′ is E. After my witness was run I read the first witness: it realised E′ as the increasing tuple of U, a genuinely different species, so the computation was right and the sentence wrong. Replaced by ε and ε′[U] = {{u}}, checked natural for every σ, n ≤ 5.

**Q1 (degree-4 minimality).** Exhaustive enumeration of all S₄-sets of total size ≤ 8 over the 11 transitive classes: no collision below 7; exactly one at 7 (the record's pair, orbit sizes (6, 1) against (4, 3)); two at 8. The first witness's transcript, read afterwards, lists the same three collisions for sizes ≤ 12 in its own enumeration; the record had only said "smallest found".

**Q2 (full rank for every n).** Proved two ways: from mark-calculus Proposition 3.1 with the remark that cyclic subgroup classes correspond to cycle types (generators of ⟨τ⟩ share τ's type), and directly from Young subgroups: fix of type μ on S_n/S_λ counts the distributions of μ's cycles into blocks of sizes λ, nonzero only when μ refines λ (hence μ ⊴ λ), diagonal Π m_k(λ)!. Witness E checks support, dominance, diagonal, triangularity and rank for all partitions of n ≤ 7.

**Q3 (degree 7).** c(7) = 96, rank p(7) = 15, dim K₇ = 81; c(6) = 56, dim K₆ = 45. Decision rule (3): the classes are separated both by an exact conjugacy search and by the invariant (order, cycle-type profile, orbit sizes); in degrees ≤ 6 the invariant alone already separates every class (no two classes share it), and the transcript reports the degree-7 count. Subgroup totals 1, 2, 6, 30, 156 for n ≤ 5, and every 2-generated subgroup of S_n, n ≤ 5, is conjugate to a representative.

**Q4.** Every arrow in the statement has its separating witness as stated; equipotence ⇔ equal F(x) is source-stated (p. 20, Ex. 1.19 a) and immediate.

**Mutations.** Dropping the x₂ factor of Z_S, a wrong coset-count denominator, conjugacy and bucketing by order only, and dropping E₄ from the degree-4 pair: each detected. The order-only mutation was at first applied to the conjugacy test alone, behind the stronger invariant, and was not detected; it now also replaces the invariant. First witness re-run green (805 checks).

**Not done.** Degree ≥ 8 kernel dimensions; minimality of the degree-5 pairs of mark-calculus; bll-1998.

**Transcript (witness-output.txt, about 11 minutes).** 3 284 checks, 0 failures; all four mutations detected. In every degree n ≤ 7 no two subgroup classes share (order, cycle-type profile, orbit sizes), so the exact conjugacy search never had to separate classes that the invariant did not; it remained the deciding test for merging. This is computational evidence for n ≤ 7 only.
