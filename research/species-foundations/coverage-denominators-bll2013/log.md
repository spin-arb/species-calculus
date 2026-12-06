# coverage-denominators-bll2013

Question (frozen before reading): for the bll-2013 rows of frontier/surface.tsv, what freely checkable denominators exist, and what do the current library/ records already cite?

Source pin: `bll-2013`, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 (re-fetched 2026-12-06, hash matches registry; 137 PDF pages; cache excluded from git).

Rule (frozen): the denominator of a chapter row is the count of numbered formal items (Definition/Proposition/Theorem/Lemma/Corollary/Example/Remark, one counter per chapter) plus numbered exercises, read from the PDF text layer and checked for contiguity. Figures, tables, subsections and displayed equations are listed as secondary axes, not mixed into the percentage. "Documented" counts distinct items cited by explicit locator in library/ records naming bll-2013 (scan.py): a lower bound, since an uncited item may still be used. "Verified" counts records with checked standing under RULES; none exists in library/, so verified is 0 by that rule. Independently-proved arguments are not counted as verified.

Secondary axes (printed contents + text layer, not in the percentage):
- ch1: 3 sections, 12 subsections (1.1.1-1.1.7, 1.2.1-1.2.5), 13 figures. ch2: 5 sections, 6 subsections, 32 figures, 1 table. ch3: 3 sections, 2 subsections, 11 figures, 1 table.
- Displayed equation labels: extractor-limited, not counted.

Results: ch1 4/43 (9%), ch2 37/107 (35%), ch3 22/64 (34%), intro none numbered, references 0/340 read. Chapter 1 is the thinnest of the 2013 rows (exercises 1.1-1.22 uncited, Definitions 1.3-1.10, 1.16-1.19 uncited), then ch3 and ch2.

Limits: bll-1998 denominators are not established here (no freely available copy; printed contents only give page ranges). The citation scan misses records that use the item without a locator, and cannot see research/ evidence. Replace the scan with a hand count if a row is ever used as a score.

Integration: PR #23 (claim line added to the PR body after the first run rejected a body without it).
