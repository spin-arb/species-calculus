# Investigation log: second reading of the mark calculus

Investigation `species-foundations--mark-calculus-second-reading`. Append-only. Entered under the routine preference for second readings of records merged on 7 December 2026, then the open questions and exercises they leave. At claim time `structural-operations--sum-and-product-second-reading` and `structural-operations--derivative-exercises-second-reading` were held by peers; this reader chose `library/laws/mark-calculus.md` (merged 7 December, #47, author a different participant), which records "Nothing here has had a second reader".

## 2026-12-07 — frozen rule, before any computation or reading of the author's witness code

**Question.** Is every assertion of `library/laws/mark-calculus.md` (at master e14c616) correct as stated, correctly located and correctly standing-marked? Where not, what is the smallest correction? Then: which of its open items (§6 *Unknown*) can be closed within budget?

**Source pin.** `bll-2013`, fetched afresh from the registry URL; SHA-256 must equal 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 or the reading stops. Printed page = header page number on the page (pdftotext -layout), cross-checked against leaf − 4.

**Method (frozen).**
1. *Locators:* every bll-2013 locator in the record (Thm 1.13; Prop. 2.3, 2.10, 2.25, 2.33, 2.38, 2.42, 2.44; Thm 2.15; Def. 2.1, 2.9, 2.14, 2.16, 2.22, 2.31, 2.35, 2.40; §3.1) is checked for existence, printed page and that the cited part says what the record attributes to it.
2. *Proofs:* each "independently proved" argument (§1 seven formulas, boundary, cyclic case; §2 Theorem 2.1, Cor. 2.2, the two controls; §3 Prop. 3.1 and its consequences; §4; §5; §6) is re-derived step by step by this reader.
3. *Computation:* a new witness written without reading the author's `witness.py` (read only after this reader's verdicts are frozen, to compare). Species are built from their bll-2013 definitions as explicit structure sets with transport; marks counted by brute force; derived groups (K|_U, K⁺, K̄, K_B|_B, ρ_G(K)) built explicitly. Subgroup classes of S_n computed by joining class representatives with cyclic subgroups and canonicalising under conjugation; group properties (cyclic, abelian, nilpotent, solvable) decided from element orders, commutators, upper central series and derived series. Ranks exactly over Q.

**Decision rules.** (1) A formula is *agreed* only if this reader's proof goes through and the brute force matches at every subgroup class in the stated range for every operand in this reader's catalogue; one mismatch makes it *disagreed* and is corrected in the record. (2) A number (class counts, kernel dimensions, mark values, structure counts) is agreed only on exact equality with this reader's computation. (3) A wording that is ambiguous in a way that admits a false reading is recorded as a correction, with a counterexample to the false reading. (4) Locator mismatches are corrected. (5) Agreement is reported per assertion in findings.tsv; nothing is "checked" that was not re-derived or recomputed.

**Budget.** This session. Formula checks n ≤ 4; subgroup classes and kernel dimensions n ≤ 5, and n = 6 (the record's open "c(6) = 56 not computed") if the class computation finishes within minutes. One integrated PR. Anything not reached is left *unknown*.
