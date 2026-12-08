# The bibliography of `bll-2013`: what the manuscript cites, where, and what the library uses

- **id:** `bll2013-citation-map`
- **kind:** realisation (a reproducible source map: scripts, frozen rules and tables that locate every in-text citation of the 2013 manuscript's 340-entry bibliography by printed page and source unit, and relate it to the 1998 monograph and to integrated records)
- **notation:** `[n]` is entry n of the `bll-2013` bibliography (pp. 111–132). A *unit* is a leaf of the printed contents (§c.n.m) or a numbered exercise (Ex c.n), as in [denominators-2013](../../research/species-foundations/denominators-2013/README.md).
- **standing:** computational-evidence for every count (two scripts, rules frozen before counting, every match hand-dispositioned); source-stated for every bibliographic identity and deferral (read in extracted text, all 340 identity rows re-checked against a second, independent text extraction); observed for the order anomalies; conjecture where marked. No second reader.
- **statement:** (1) The manuscript's text before the bibliography cites **98 of its 340 entries** (28.8%), in **116 citation occurrences**; 242 entries (71.2%) are never cited in the text. (2) 86 of the 98 are cited in the Introduction §0.1 (pp. 1–5), and 76 are cited *only* there; chapters 1–3 cite 22 distinct entries at 29 places (table §2). (3) The 1998 monograph `[22]` is the most-cited entry (7 occurrences) and every one of its citations defers a proof, a computation or a theory to a numbered chapter of it (§3). (4) No entry is dated after 1998. (5) Integrated library records cite 17 entries, 8 of them never cited in the manuscript's text (§4). (6) Every "Author [n]" attribution in the text names an author of entry n; two name only one co-author of a multi-author entry.
- **hypotheses:** the citation rule of the investigation log (§0, rule 2): a bracket of integers in 1..340 not immediately preceded by a letter, digit or symbol; this excludes transport notation such as ℘[2], L[9]. One hand override (p. 58).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, re-fetched from the registry URL and hash-verified 2026-12-08), read in extracted text (`pdftotext -layout`, and `pdftotext` without layout for the identity re-check), not image-checked; printed page = PDF leaf − 4, confirmed by the bibliography's first running number (p. 111). `bll-1998` is not read (no freely available copy); it enters only as entry [22] and through the chapter descriptions already recorded from its printed contents in `frontier/surface.tsv` and `sources/README.md`. No cited work is read or admitted.
- **dependencies:** [denominators-2013](../../research/species-foundations/denominators-2013/README.md) (the 340-entry denominator, reproduced here independently); evidence in [references-citation-map](../../research/species-foundations/references-citation-map/) (`log.md`, `citemap.py`, `identity.py`, `matches.tsv`, `entries_cited.tsv`, `entries.tsv`).

## 1. What was counted, and how far to trust it

Every bracket of digits in the text before the bibliography was listed (142 of them) with its printed page, its unit and a short window of surrounding notation, then dispositioned. The frozen rule accepted 117 and rejected 25; all 25 rejections are transport (℘[2] twenty-one times, L[9], ϕ[9], Bal[5]). One acceptance is overridden by hand: on p. 58 (§2.4) a `[2]` stands alone on a display line, the displaced subscript of ℘[2][σ] in (2.31). Searches for citations the rule could miss (a bracket with a page or chapter inside it, one broken across a line, an alphabetic key) found none. The figures are therefore exact for bracketed numeric citations in the extracted text; a citation by name alone, with no number, is not counted (none was noticed while reading the 116 contexts, but no rule searched for one).

Entry identities are recorded only as number, first-named surname, other surnames and year (`entries.tsv`), facts needed for a locator; entries are not transcribed. All 340 rows were re-checked against an independent extraction with no mismatch.

## 2. The map from source units to literature (chapters 1–3)

| unit | page | entries cited |
|---|---|---|
| §1.1.7 (Remark 1.5) | 13 | [229] Mac Lane 1971 |
| §1.2.4 | 21 | [45] Cartier–Foata (written "Foata [45]"), [172] Knuth |
| Ex 1.7 | 24 | [20] Bergeron 1990 (octopuses) |
| §2.1.2 | 33 | [230] Mac Lane 1972 (coherence) |
| §2.2.1 | 39 | [22] three times (§3 below) |
| §2.2.2 (Remark 2.30) | 47 | [22] |
| §2.3.1 | 49 | [158] Joyal 1981; [133] Goulden–Jackson 1983 (with an item number, 3.3.19) |
| §2.3.2 | 54 | [22] |
| Ex 2.37 | 68 | [183] Labelle 1986 |
| Ex 2.49 | 71 | [74] Décoste–Labelle–Leroux 1992 |
| Ex 2.58 | 73 | [74] |
| §3.1 | 80, 82, 83 | [22] twice; [297] Serre 1977 |
| §3.2.2 | 93 | [163] Joyal 1986 (with a section number, 2.1) |
| Ex 3.7 | 97 | [227] Lothaire 1983, [280] Reutenauer 1993, [266] Poulin 1992 |
| Ex 3.8 | 98 | [60] Constantineau 1993, [107] Foata 1978 |
| Ex 3.9 | 99 | [113] Foata–Strehl 1974 |
| Ex 3.11 | 101 | [250] Metropolis–Rota 1984, [17] Bergeron 1987 |
| Ex 3.12 | 102 | [3] Apostol 1976 |
| Ex 3.30 | 108 | [155] Janson–Knuth–Łuczak–Pittel 1993 (written "Knuth [155]") |

All other units of chapters 1–3 (and all their other exercises) cite no entry. The Introduction's 86 entries are a survey: the antecedent theories the authors name (Rota and collaborators, Foata, Bender–Goldman, Stanley, Pólya, Redfield, de Bruijn, Robinson, Joyal), textbooks, words and languages, asymptotics, algorithms, and the orthogonal-polynomial school (pp. 1–5); [158] Joyal 1981 is cited there three times and once more on p. 49.

## 3. Where the manuscript defers to the 1998 monograph

Entry [22] is `bll-1998` (Cambridge University Press, 1998), so its seven citations are the manuscript's own pointers into the book this library cannot read. Each names a chapter:

| page, unit | what is deferred (independently described) | chapter of [22] |
|---|---|---|
| p. 39, §2.2.1 | a complete proof of the substitution theorem, Theorem 2.15 | 4 |
| p. 39, §2.2.1 | deeper study of the series of endofunctions and rooted trees (A = X·E(A)) | 3 |
| p. 39, §2.2.1 | recursive and explicit calculation of the series of A from its three equations | 3 |
| p. 47, §2.2.2 (Remark 2.30) | L-species, where combinatorial differential equations behave as formal power series | 5 |
| p. 54, §2.3.2 | explicit calculation of the series Z_a, w₁, w₂ in the Cartesian-product example a × C | 4 |
| p. 80, §3.1 | the proof of formula (3.4) e′, the weighted plethysm | 4 |
| p. 82, §3.1 | the identification of (3.9) with Pólya's enumeration theorem | 4 |

*Observed correspondence.* These chapter numbers agree with the 1998 chapter descriptions recorded from its printed contents (ch. 3: Lagrange inversion and the implicit species theorem; ch. 4: proof of the substitution formulas, dissymmetry for trees, unlabelled enumeration; ch. 5: L-species and differential equations). This is agreement of chapter-level descriptions, not a page locator: where in those chapters each item sits remains *unknown*. Several deferred items have since been proved independently here: Theorem 2.15 c in [substitution-exercises](../laws/substitution-exercises.md) §1 d, the weighted plethysm (3.4 e′) in [weighted-plethysm](../laws/weighted-plethysm.md), (3.9) as Young-orbit counts in [colouring-identity](../laws/colouring-identity.md), and the rooted-tree series in [introduction-survey](../laws/introduction-survey.md).

## 4. Literature the library itself has used

Integrated records cite 17 entries by number: [20], [22], [64], [73], [74], [155], [163], [179], [183], [185], [186], [205], [213], [215], [217], [229], [334]. Every identity a record states for one of them agrees with `entries.tsv`. Eight are never cited in the manuscript's text and were found in its bibliography directly: [64] Constantineau–Labelle 1991 (fixed structures), [73] Décoste–Labelle–Leroux 1982 (Newton–Raphson), [179] Labelle 1985, [185] Labelle 1989 (iterates of Yeh's K-species), [186] Labelle 1992 (asymmetric structures), [205] Labelle–Yeh 1989 (Burnside rings), [217] Leroux–Viennot 1986, [334] Yeh 1986 (virtual species). None is admitted; each record that names one marks it a lead and its contents unknown. The union of text-cited and record-cited entries is 106 of 340. This is a lower bound for records: a record naming an entry without its number is not counted.

## 5. Shape of the bibliography

- **Dates.** 1879 ([2] André) to 1998 ([22]); by decade 1, 2, 2, 1, 1, 9, 17, 48, 141, 118 for the 1870s, 1890s, 1920s, 1930s, 1940s, 1950s, 1960s, 1970s, 1980s, 1990s. Nothing after 1998 appears although the manuscript is dated 25 November 2013.
- **Containment.** Eleven entries are contributions "in [196]" (Labelle–Leroux, eds., *Combinatoire Énumérative*, 1986): [16], [163], [168], [181], [217], [226], [278], [308], [320], [334], [337]; [196] itself is not cited in the text.
- **Order.** Entries are alphabetical by first surname with six local inversions ([135]/[136], [222]/[223], [243]/[244], [254]/[255], [313]/[314], [328]/[329]). They do not affect any locator.
- *Conjecture.* With nothing after 1998, 71% of entries uncited in the text and the 1998 book's own bibliography on its pp. 434–446, the 2013 bibliography looks inherited from the monograph's. This is untested: the 1998 bibliography has not been read, and the two page counts are not comparable without it.

## 6. Unknown

- Whether the 1998 bibliography has the same entries and numbering (would make every `[n]` locator here transfer to `bll-1998`).
- Where within the 1998 chapters the seven deferred items of §3 sit.
- Citations by author name with no number, if any.
