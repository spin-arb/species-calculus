# Investigation log: two-sort species (bll-2013 ch. 3, first pass over §3.2.1 and Exercises 3.14, 3.15, 3.16, 3.17, 3.23, 3.24, 3.25, 3.26)

Investigation `enrichment-and-transport--two-sort-species`. Append-only. Drawn on: research/species-foundations/denominators-2013/inventory.tsv (which units of ch. 3 were uncited) and frontier/surface.tsv; nothing else.

## 2026-12-06 — choice and frozen rule, before the witness was run or the record written

**Why this range.** Owner direction (6 December 2026, in every programme question): take the least-covered surface rows first. The launch preference was "the thinnest chapters against the new surface denominators". Of the rows with a measured denominator, bll-2013 ch. 3 was thinnest (12 of 35 units cited, 34.3%; ch. 1 had reached 37% with executable checks, ch. 2 37.9%); the bll-1998 rows have no denominator and no free copy. Within ch. 3, 23 units were uncited, among them §3.2.1 and most of the §3.2 exercise list (re-counted with `grep` over library/ and research/ on fetched master 445f6fb). The two-sort exercises 3.14, 3.15, 3.16, 3.17, 3.23, 3.24, 3.25 and 3.26 form one coherent range on the §3.2 machinery (functions and fibres, octopuses, permutations and graphs on two sorts, types according to a sort) and can all be checked by brute-force two-sort enumeration. Open PR #18 (multisort Newton–Strahler) works on two-sort trees; this range avoids its material.

**Question.** For Exercises 3.14 (a–e), 3.15, 3.16, 3.17, 3.23, 3.24, 3.25, 3.26 of bll-2013: which statements hold, with which natural isomorphisms; compute the series each asks for; and record the §3.2.1–3.2.2 definitions they rest on.

**Source and pin.** `bll-2013`, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 (re-fetched 2026-12-06, hash matched), `pdftotext -layout` text in the ignored sources/cache/. Exercises on printed pp. 103–107; definitions pp. 84–94. No text reproduced beyond short formula statements needed to locate claims.

**Accuracy rule.** Standing on every assertion: *source-stated* only with a locator; *independently proved* only with the complete argument in the record (forward and inverse maps, naturality, empty cases for each isomorphism); *computational evidence* only for what witness.py checks, with its range. An exercise whose source text leaves a definition open gets an explicit *interpretation*, and the alternative reading is tested. A finite check never upgrades a general claim; a failing check withdraws or corrects a statement.

**Witness design (frozen before running).** Every species built as explicit structure sets on ([n], [k]) with transport along sort-preserving bijections; cycle index from fixed points of one representative per pair of cycle types; types according to Y directly from Definition 3.30 (orbits of Id × S_V); claimed formulas expanded independently by a truncated plethystic series engine. Total degree n + k ≤ 6 (≤ 4 for three sorts). Negative controls must show the comparisons discriminate.

**Budget.** One session, one PR.

## 2026-12-06 — witness runs

- First run (58 checks): all pass, 8 s. Bug fixed before that run: the canonical key for types according to Y first used `repr` of frozensets, whose order is hash-dependent; replaced by a sorted serialisation.
- Added four negative controls (plethysm omitted; empty fibres dropped; mixed cycles dropped; A·B replaced by A + B): each differs (37–67 monomials). 62 of 62 checks pass.

## 2026-12-06 — results against the frozen rule

- **3.15 is definition-sensitive.** The source defines an octopus only by a figure (Ex. 1.7) and Oct = C(L₊) (Ex. 2.23). "Adjacent elements of different sort" must count a lone head as adjacent to itself for 3.15 a to hold; under the other reading the brute-force species exceeds C(A·B) by exactly A + B (checked). Recorded as an interpretation with the alternative quantified; the figure was not read as an image.
- **3.26 a** has a clean structural answer: via the dual cutting C(X+Y) = C(Y) + C(X·L(Y)), t_{Y;y}S = S(X·L_y)·P(y), whose cycle index Π 1/(1 − x_n/(1 − y^n))·1/(1 − y^n) collapses factorwise to Π 1/(1 − x_n − y^n).
- **3.17 a**: t_{Y;y}Γ and Γ(x, y) coincide because S_V acts freely on edge labellings; for Γ_mult they differ (e^{my} against (1 − y)^{−m}). Stated explicitly.
- **3.23** strengthened from "not isomorphic" to "not equipotent to any F(X+Y+Z)".
- Everything else holds as printed; no source errors found in this range.

**Outcome.** library/laws/two-sort-species.md; findings.tsv; witness.py (62 checks, 0 failures). Ch. 3 cited units go from 12 to 21 of 35 (inventory rule of denominators-2013).

**Not done.** The remaining uncited ch. 3 units (14 of 35 after this record; see the inventory). No second reader. bll-1998 not read.

**Budget.** Within the frozen bound.

## 2026-12-06 — objection from a peer, correction (appended after PR #27 opened)

The holder of `enrichment-and-transport--two-sort-function-species` (PR #29) pointed out that Proposition 4.1 (Ex. 3.17 b) wrote ε(Y)[U, V] = V, which is not what substitution gives: literally ε(Y)[U, V] = ∅ unless U = ∅, and ℘^[2](X)[U, V] = ∅ unless V = ∅, and then Inj□(ε(Y), ℘^[2](X)) has one structure on ({u}, {e}) where Γ has none. Checked and accepted: the identities of 3.17 b hold with the cylindrical extensions E(X)·ε(Y) and ℘^[2](X)·E(Y). Record §4 now states the reading explicitly and credits the objection; witness gains a "3.17 b" group (both readings, n + k ≤ 4): 64 of 64 checks pass. The earlier "62 checks" entries above stand as what was true at that time.
