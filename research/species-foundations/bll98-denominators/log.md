# bll98-denominators (species-foundations)

Investigation `species-foundations--bll98-denominators`, mechanism `bll98-section-denominators`, run 20261208T105835Z-68cba6, 2026-12-08.

## 0. Question, hypotheses, pins, budget, rules (frozen before counting)

**Question.** Every `bll98-*` row of `frontier/surface.tsv` reads "unknown (no denominator established)". What units would a complete record set for each row contain, from a *freely available* listing, stated with its basis; how do those units map onto `bll-2013` and the library; and what do the freely available parts of the 1998 book themselves assert?

**Hypothesis going in.** The earlier pass ([coverage-denominators](../coverage-denominators/README.md)) found only chapter page ranges and "no free section or exercise list". A publisher sample or catalogue scan of the printed contents (pp. ix–x) might exist.

**Budget.** One session; at most ~15 fetches of catalogue, publisher and reference pages; no paid or login-gated material; no attempt to obtain the body of the book.

**Sources consulted (all retrieved 2026-12-08, bytes not committed):**

| id here | what | URL | SHA-256 | standing |
|---|---|---|---|---|
| S1 | publisher frontmatter sample, 20 scanned leaves, image-only PDF, created 2004-01-21: leaves 1–5 run to the copyright page (p. iv), leaves 6–8 are pp. v–vii (foreword), leaves 9–20 are pp. ix–xx (contents, preface, acknowledgments); the blank p. viii is not included | https://assets.cambridge.org/97805215/73238/frontmatter/9780521573238_frontmatter.pdf | 5c6038e6563db65552628fe0d5384d4737d69d69a29d6f96dccf083cf05bb7c9 | publisher-hosted, freely downloadable; its copyright page (p. iv) carries "Transferred to digital printing 2004", the printing the registry records as consulted for `bll-1998` |
| S2 | Cambridge Core book page (chapter list with page ranges, all parts gated) | https://doi.org/10.1017/CBO9781107325913 | not pinned (dynamic HTML) | publisher |
| S3 | nLab page on the book (section list without page numbers, without §x.0) | https://ncatlab.org/nlab/show/Combinatorial+species+and+tree-like+structures | eb9f27e1c4dde149091fc5011acad4297a23ba826c9eb0dcb731d7d987518db2 (HTML at retrieval) | secondary, independent of S1 |
| S4 | GBV/Bowker catalogue contents (chapter titles only) | https://www.gbv.de/dms/bowker/toc/9780521573238.pdf | 5f195ad65c7c1afbdc21bf540883e07b7ab73191b26f3d93e3113b0cf0c9a3e4 | secondary |
| S5 | zbMATH Open review, Zbl 0888.05001 (J. W. Moon), via api.zbmath.org | https://zbmath.org/?q=an:0888.05001 | not pinned (API JSON) | secondary; states "The bibliography contains 340 entries" |
| S6 | Rota's foreword, author-hosted LaTeX typescript, 3 pp., dated Cambridge, April 27, 1997 | https://bergeron.math.uqam.ca/wp-content/uploads/2013/11/introductionrota.pdf (linked from the registered `bergeron-species-page`) | 9bd9c77d8bc75549bc327b02298fe598164b29821dce2f7ddb60270fbe228b11 | author-hosted |
| S7 | `bll-2013` | registry URL | 8367784c…45b9 (verified) | admitted, pinned |

S1 is the printed front matter of the admitted edition itself, so its contents (pp. ix–x), foreword (pp. v–vii) and preface (pp. xi–xx) are read from the book, not from a description of it. It is read here as page images (no text layer). Nothing from it is transcribed into Git: records hold titles, page numbers, entry numbers with surnames, formulas, and independently worded descriptions.

**Frozen rules.**

- R1 *(units)*: a unit is a leaf of the printed contents (S1 pp. ix–x): the two front-matter items, every numbered section including the unnumbered-in-nLab §x.0 introductions, the two appendices, and the three back-matter items. Exercises, examples and numbered results are *not* units here (no free listing exists; see §3).
- R2 *(cross-checks, must all pass)*: C1 start pages non-decreasing; C2 derived chapter/appendix/back-matter spans equal S2's ranges; C3 numbered sections and titles equal S3's (folded), with any wording difference listed; C4 the eight section start pages already recorded in the repository (journal 2026-12-05, deltas) equal S1's; C5 every page-located `bll-1998` item cited in `library/` falls inside its section's span.
- R3 *(numerator)*: a unit is *cited* when a `library/` line naming `bll-1998` names it (§c.s, an item c.s.k with an item word, or "Appendix k", after the first `bll-1998` and before any `bll-2013` on the line); *page-located* (R3b) when an item locator carries a printed page. Presence, not depth.
- R4 *(bibliography identity)*: for each distinct entry number cited in the preface (S1 pp. xi–xix; first page of occurrence), compare the named surnames with the `bll-2013` entry of the same number in [references-citation-map/entries.tsv](../references-citation-map/entries.tsv): agree iff all named surnames occur among that entry's surnames, accents/case/hyphens folded.

## 1. Results

`units.py` (all checks pass; `units.out`) and `compare_bibliography.py` (`compare_bibliography.out`).

- **Denominators (R1):** 32 units: front 2, ch. 1 5, ch. 2 7, ch. 3 5, ch. 4 5, ch. 5 3, app. 1 1, app. 2 1, back matter 3 (bibliography, notation index, index); bibliography 340 entries (S5, independently agreeing with R4's maximum cited number, 340). Section start pages in [contents.tsv](contents.tsv).
- **Cross-checks (R2):** C1–C5 pass. S3 differs in wording only at §2.4 ("Extension to Multisort Context") and §4.3 ("Formula" singular); S1 prints "the Multisort Context" and "Formulas". S4 (Bowker) names ch. 4 "Complements on types of structures", where S1 and S2 print "Complements on Unlabeled Enumeration". S1's contents print "Notation Indexx" (S2 copies it). 18 page-located items in the library (Def. 1.2.6 p. 17 … Exercise 1.4.24 p. 58) all lie in their sections.
- **Numerator (R3):** 11 of 32 units cited (§1.2–1.4, §2.1, §2.3–2.6, §3.1–3.3); only §1.2 and §1.4 are page-located from an actual reading (records differentiation-and-forgetting, one-hole-word-contexts, derivative-calculus, noncommutative-evaluation; the hit in library/README.md is the schema's own example locator). Every other citation says the book was not read. Before this investigation the front matter, ch. 4, ch. 5, both appendices and the back matter had no unit cited.
- **After this record (`units-after.out`):** R3 reads 13 of 32, the two extra hits being the record's notation line naming the appendices; R3 does not detect the front-matter units by design. The record's §1 table maps every unit at contents level, which is citation presence for all 32, not a reading; the surface rows report the pre-record R3 numerator with this stated.
- **Exercise denominator:** the preface (p. xviii) says the book has *more than 350 exercises*, placed at the end of each section. That is the only free figure: a lower bound for the whole book, with no per-section count.
- **Bibliography (R4):** 168 distinct entries are cited in the preface; **167 agree** with the `bll-2013` entry of the same number; the one disagreement is p. xvii's [22] Bergeron–Flajolet–Salvy, which is `bll-2013` [21], while `bll-2013` [22] is the 1998 book itself. Agreement holds at 12 numbers below 22 (including [20]) and 155 above (including [23] and [340]). So the two bibliographies coincide in numbering at every checked position except 21–22: consistent with the 2013 list being the 1998 list with its entry [21] (identity *unknown*: not cited in the preface) removed and the 1998 book inserted at [22] (*conjecture*; the 1998 [21] is not visible in any free page).
- **The 2013 introduction is the 1998 preface (pp. xi–xiv), lightly edited.** Read side by side (S1 images, S7 extracted text): §0.1 pp. 1–4 follows the preface paragraph by paragraph from "During the last decades…" to the Laguerre paragraph, with an added opening paragraph (Dirichlet, Joyal), "algebra and" added to the computer-science sentence, Figure 1.4.4 → Figure 2.9, the pointer "(see 4.1.44)" for the rooted-tree recurrence dropped, "Chapter 3" for weighted and multisort species where the preface says the theory "is then extended" inside the chapter-2 paragraph, and "the tex" for "the book". One citation number differs: the preface cites Kerber [169] (p. xi, image-checked at 250 dpi), §0.1 cites Kerber [170] (p. 1); both are Kerber entries in the 2013 list (1990, 1991). The 2013 §0.1 stops before the preface's chapter-2 virtual/molecular paragraph and its chapter 3–5 paragraphs (pp. xv–xvii).
- **Consequences for existing records.** (a) The misprint k ≥ 0 for k ≥ 1 in T(x) = x exp(Σ T(x^k)/k) that [introduction-survey](../../../library/laws/introduction-survey.md) §3 found on `bll-2013` p. 2 is already printed in the 1998 preface, p. xiii, eq. (2) (image-checked at 250 dpi). (b) The two mismatches introduction-survey §8 left *unknown* are explained: the chapter map of `bll-2013` pp. 3–4 is the 1998 preface's (p. xiv), which matches the 1998 contents exactly (addition, multiplication, substitution, derivation = §1.3–1.4; pointing, Cartesian product, functorial composition open ch. 2 = §2.1–2.2); and the list "Eulerian, Hermite, Laguerre, and Jacobi polynomials" is the preface's (p. xiv) sentence about the 1998 book. Whether the 1998 body treats all four families is *unknown* (body and index not freely available).
- **Foreword.** S6 and S1 pp. v–vii agree paragraph by paragraph and in the date line (read; S6's title line and running head carry spelling slips and it prints "Polyats adage" where S1 prints Polya's adage; none is mathematical). Its mathematical assertions are located and placed in the library in [bll1998-contents-map](../../../library/realisations/bll1998-contents-map.md) §4.
- **Preface mathematics.** Equations (1)–(6) are the `bll-2013` §0.1 displays already proved in introduction-survey; the further claims of pp. xv–xvii (1/F for F(0) = 1; G^{⟨−1⟩} for G(0) = 0, G′(0) = 1; Y = X R(Y) solved by R-enriched rooted trees; the substitution formulas (11), (12) for weighted species; Z_F as Frobenius characteristic and (12) as plethysm; F ↦ Γ_F compatible with operations; Y′ = R(Y), Y(0) = 0 solved by increasing R-enriched rooted trees in L-species) are located and matched to library records with the qualifications those records prove, in the contents map §3.

## 2. Mutations (does the checker see a wrong contents table?)

Four perturbed copies of contents.tsv run through units.py: §2.3 start 79 → 80 (C4 fails); §5.0 start 341 → 340 (C2 fails ×2, C4); §4.4 retitled (C3 fails); §4.2 row deleted (C3 fails). 4/4 detected.

## 3. What remains unknown, and the next lever

- Per-section counts of exercises, examples, propositions, theorems, figures and equations: no free listing (S1 ends at p. xx; S2's parts and the index pp. 449–457 are gated). A participant with lawful access to a copy could count them by the R1 convention extended to numbered items, which would make the bll98 rows comparable to the 2013 ones.
- The identity of 1998 entry [21], and whether the remaining 173 numbers not cited in the preface agree: unknown.
- Registering S1's bytes as a partial pin for `bll-1998` pp. i–xx (and S6 for the foreword) in sources/registry.tsv was outside this investigation's declared paths; it is a one-row follow-up for whoever holds that path.
