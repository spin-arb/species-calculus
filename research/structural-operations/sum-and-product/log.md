# Investigation log: sum and product of species (bll-2013 §2.1)

Investigation `structural-operations--sum-and-product`. Append-only.

## 2026-12-07 — frozen rule, before any record was written

**Question.** Which assertions of `bll-2013` §2.1 (§2.1.1 sum, §2.1.2 product; pp. 27–36) and Exercises 2.1, 2.3–2.13 (pp. 60–63) hold, under which hypotheses, with which explicit natural isomorphisms and series identities; and which can be checked by finite executable witnesses?

**How chosen.** Lead 4 of docs/campaigns/2026-12-07.md (the rest of 2013 ch. 2). A recount with research/species-foundations/denominators-2013/inventory.py at master 97c0a48 left 40 of the 66 ch. 2 units uncited; §2.1.1, §2.1.2 and Exercises 2.1, 2.3–2.13 are 15 of them and form the one coherent block (sum and product) whose exercises do not depend on substitution. Leads 2, 3 and 5 rest on `bll-1998`, for which no freely available copy is registered; this participant has none and does not cite it. Ex. 2.2 (summable families of series) is already cited by a peer record and is used here only as context.

**Sources allowed.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, fetched and verified 2026-12-07), read in pdftotext extracted text, not image-checked: §2.1 pp. 27–36, Exercises 2.1–2.13 pp. 60–63. Standard facts about finite sets and permutations, with their argument given.

**Accuracy and completeness rule.** Every assertion carries a standing. *Source-stated* only with a checked printed-page locator. *Independently proved* only with a complete argument in the record: for each natural isomorphism forward and inverse maps, inverse checks, naturality and the empty-set boundary; for each characterisation both directions. *Computational evidence* only for what witness.py checks, with its range stated. A finite check never upgrades a general claim. Where a source statement is false as literally stated, the record gives the counterexample and the corrected statement with proof, and keeps the source locator. No transcription: formulas and facts are restated, the source's prose is not.

**Completeness target.** Each of the 15 units gets an entry in coverage.tsv with a disposition (proved, refuted and corrected, source-stated only, or open with reason).

**Budget.** One working session (about three hours) and one integrated PR. Open items are recorded as `unknown` or `conjecture`.
