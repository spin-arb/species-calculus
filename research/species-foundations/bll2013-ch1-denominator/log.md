# Investigation log: a coverage denominator for bll-2013 Chapter 1

Investigation `species-foundations--bll2013-ch1-denominator`. Append-only.

## 2026-12-06 — frozen rule, before reading

**Question.** What is the countable inventory of `bll-2013` Chapter 1 (§1.1–1.3), and which part is documented and verified in the repository? (Owner direction: establish denominators for surface.tsv first, then the thinnest rows. Every row read "unknown"; species-foundations had 0 deltas.)

**Denominator rule (frozen).** Items = every numbered Definition, Example, Theorem, Remark and Exercise in Chapter 1 of the 2013 text (bytes SHA-256 8367784c…445b9 re-fetched and verified), found by a pattern match on the extracted text (leaf-by-leaf) and located by printed page = PDF leaf − 4 (checked against the two printed pages already cited in library/laws/differentiation-and-forgetting.md). Sections 1.1.1–1.2.5 are context, not items. Figures are not counted. The 1998 chapter 1 has no freely available copy; its denominator is **not** established here.
**Documented** = a library record cites the item with a locator. **Verified** = an executable check passed; no second reader, so "verified" here means *finite witness*, never "checked" in the sense of RULES.
**Budget.** One session, one PR; witness bounded by n ≤ 6 (≤ 5 for graphs and endofunctions).

## 2026-12-06 — results

- Denominator: 43 items = 10 Definitions, 8 Examples, 1 Theorem, 2 Remarks, 22 Exercises. Before this work 2 were cited (Def. 1.11, Thm 1.13); after, 14 more are covered (16 of 43 in all) (see coverage.tsv); 27 remain uncovered, mostly Examples 1.1–1.19 (read for context, not recorded) and exercises requiring drawing or listing (1.3–1.5, 1.7, 1.9) or the §1.2.5 contact machinery (1.20–1.22).
- Witness: 35 650 checks, 0 failures, ~3 s. Covers functoriality and bijectivity of transport for 12 species, orbit counts by union-find against Burnside, closed-form fixed-point counts, class sizes, Ex. 1.14a uniqueness, type-series identities.
- A first-draft prediction error (fix of the identity on L written as 1, correct value n!) was caught by the witness; the record notes it.
- A first-draft sentence in the record claimed Par ≄ S was only visible at n = 3 through transposition counts; wrong in detail (the generating series already differ: 5 ≠ 6); corrected before commit.

**Open.** Denominators for the other 13 rows of surface.tsv; Ch. 1 Examples 1.1–1.19; Ex. 1.20–1.22 (contact of order n and index-series limits) are untouched and are the most substantial remaining Chapter 1 mathematics.

## 2026-12-06 — integration note

The first PR body lacked the `Claim:` first line the PR lineage check requires; a body edit did not re-trigger the pull_request run, so this note is a real commit that does.
