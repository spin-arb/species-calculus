# Denominators for the bll-2013 surface rows (investigation species-foundations--denominators-2013)

**Question.** What is each bll-2013 row's denominator, and how many of its units do integrated records cite?

**Source and pin.** `bll-2013`, SHA-256 8367784c…445b9 (re-fetched 2026-12-06, hash matched), text via `pdftotext -layout` into the ignored `sources/cache/`. Printed contents pp. i–ii, exercise lists of §§1.3, 2.5, 3.3 and the bibliography (pp. 111–119) are the basis. Nothing from the manuscript is reproduced; only labels and counts.

**Frozen rule (set before counting).** A *unit* is a leaf of the printed contents (a subsection, or a section with no subsections; the "Exercises" sections excluded) or one numbered exercise. Introduction = 1 unit (§0.1). References = one unit per numbered bibliography entry. A unit is *cited* if some file under `library/` or `research/` names it by section number (§x.y.z) or Exercise number (a list or range "Exercises a.b–a.c" cites each). Citation presence is not depth, correctness or completeness; it is a lower bound on what is documented (a record can use a unit without naming it) and an upper bound on nothing. *Verified* stays unknown: no second reading has sampled any range.

**Results** (`inventory.tsv`, reproducible with `python3 inventory.py` from the repository root once `sources/cache/b.txt` exists):

| row | units | cited | share |
|---|---|---|---|
| intro | 1 | 1 | 100% |
| ch1 | 34 (12 subsections, 22 exercises) | 3 (§1.1.6, §1.2.5, Ex 1.4) | 8.8% |
| ch2 | 66 (7 subsections, 59 exercises) | 25 | 37.9% |
| ch3 | 35 (3 subsections, 32 exercises) | 12 | 34.3% |
| references | 340 entries | unknown | unknown |

**Reading.** Chapter 1 is the thinnest 2013 row by a wide margin: 31 of its 34 units (nine of twelve subsections, 21 of 22 exercises) are uncited by any record. Chapters 2 and 3 are comparable. The earlier work clusters on operations, powers, Newton iteration and noncommutative weights.

**Checks and quirks.** Exercise numbering is contiguous (1.1–1.22, 2.1–2.59, 3.1–3.32). The pdftotext layout garbles the heading of Exercise 2.2 (found by hand at its place); apparent duplicates of 2.9, 2.21 and 3.10 are in-text cross-references, not headings. Definitions, examples and propositions share one counter per chapter and are not in the denominator, so a theorem-level denominator is not claimed.

**Not done.** The 1998 rows (bll98-*) need a denominator from its printed contents, which this repository records only as page ranges (sources/README.md); no free copy exists, so they remain unknown. Citations of bibliography entries cannot be told apart from Markdown links by a pattern, so the references numerator is unknown.

**Next.** Chapter 1 first pass (exercises 1.1–1.22 and §§1.1.1–1.2.4), as the thinnest row. Any bll-1998 denominator needs an authorised reader.
