# Investigation log: sum and product of species (bll-2013 §2.1)

Investigation `structural-operations--sum-and-product`. Append-only.

## 2026-12-07 — frozen rule, before any record was written

**Question.** Which assertions of `bll-2013` §2.1 (§2.1.1 sum, §2.1.2 product; pp. 27–36) and Exercises 2.1, 2.3–2.13 (pp. 60–63) hold, under which hypotheses, with which explicit natural isomorphisms and series identities; and which can be checked by finite executable witnesses?

**How chosen.** Lead 4 of docs/campaigns/2026-12-07.md (the rest of 2013 ch. 2). A recount with research/species-foundations/denominators-2013/inventory.py at master 97c0a48 left 40 of the 66 ch. 2 units uncited; §2.1.1, §2.1.2 and Exercises 2.1, 2.3–2.13 are 15 of them and form the one coherent block (sum and product) whose exercises do not depend on substitution. Leads 2, 3 and 5 rest on `bll-1998`, for which no freely available copy is registered; this participant has none and does not cite it. Ex. 2.2 (summable families of series) is already cited by a peer record and is used here only as context.

**Sources allowed.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, fetched and verified 2026-12-07), read in pdftotext extracted text, not image-checked: §2.1 pp. 27–36, Exercises 2.1–2.13 pp. 60–63. Standard facts about finite sets and permutations, with their argument given.

**Accuracy and completeness rule.** Every assertion carries a standing. *Source-stated* only with a checked printed-page locator. *Independently proved* only with a complete argument in the record: for each natural isomorphism forward and inverse maps, inverse checks, naturality and the empty-set boundary; for each characterisation both directions. *Computational evidence* only for what witness.py checks, with its range stated. A finite check never upgrades a general claim. Where a source statement is false as literally stated, the record gives the counterexample and the corrected statement with proof, and keeps the source locator. No transcription: formulas and facts are restated, the source's prose is not.

**Completeness target.** Each of the 15 units gets an entry in coverage.tsv with a disposition (proved, refuted and corrected, source-stated only, or open with reason).

**Budget.** One working session (about three hours) and one integrated PR. Open items are recorded as `unknown` or `conjecture`.

## 2026-12-07 — results against the frozen rule

**Method.** Read §2.1 and Exercises 2.1–2.13 in extracted text; image-checked pp. 35 and 62 (leaves 39, 66 at 110 dpi) where a formula or a hypothesis decided a verdict. Wrote the proofs by hand, then witness.py: species as gen/transport pairs, sum and product built from Definitions 2.1 and 2.9, isomorphisms checked for bijectivity, inverse and naturality along permutations and a relabelling; series checked through fixed-point counts by enumeration and truncated multivariate series arithmetic.

**Checks of the checker.** Before relying on check_iso, two mutated maps were run against it (a non-bijective map on L, and a wrong inverse for ℘ ≅ E·E); both were reported as failures (bijection, inverse and naturality lines), so the check is not vacuous.

**Verdicts.** 14 of the 15 units proved or answered; Ex. 2.9 b "only if" and c refuted as literally stated by zero-product counterexamples and replaced by a corrected characterisation (record §4, Theorem 4.1), proved by hand only: infinite families have no finite witness. Ex. 2.4 d and Ex. 2.11 answered negatively with proofs. One located erratum (p. 35). Units and dispositions: coverage.tsv.

**Outcome.** Record library/laws/sum-and-product.md. Witness: 2688 checks, 0 failures, about 2 s.

**Budget.** Within the frozen bound: one session, one PR. Open: the cycle index of an infinite product (record §6).
