# references-citation-map — investigation log (append-only)

Investigation `species-foundations--references-citation-map`, mechanism `bll2013-bibliography-citation-graph`, hold session 7e7ee7ea2ec7 (2026-12-08, swarm run 20261208T043708Z-2e85fb, custody deadline 06:37Z).

## 0. Question, pins, budget (frozen 2026-12-08 ~04:50Z, before any count)

**Question.** Which of the bll-2013 bibliography entries does the manuscript itself cite, where (printed page and source unit), which are never cited in text, and which entries do integrated `library/` records cite? This gives the `references` surface row a stated numerator and a locator map from each source unit to the literature it leans on.

**Source.** `bll-2013`, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, re-fetched 2026-12-08 from the registered URL, hash matched; text by `pdftotext -layout` into the ignored `sources/cache/b.txt`. Printed page = PDF leaf − 4 (as recorded by earlier readers; re-checked below on the bibliography's running heads). Nothing of the manuscript's prose is reproduced. Bibliographic identity is recorded only as entry number, first-named author surname and year (facts needed for a locator), not as transcribed entries.

**Frozen rules.**
1. *Entry.* A numbered line `[n]` at the start of a line after the heading "Bibliography" (as the denominators-2013 rule). Denominator = number of distinct n; contiguity 1..N is checked, not assumed.
2. *In-text citation.* In the text before the Bibliography heading, a bracket group whose content is only integers separated by commas, spaces or dashes (`[n]`, `[n, m]`, `[n–m]`, a dash range expanding to every integer in it), where every integer lies in 1..N, **and** the bracket is not immediately preceded (ignoring nothing) by a letter, digit, closing bracket/parenthesis, prime or a math symbol character — i.e. the character before `[` is whitespace, `(`, `,`, `;` or line start. This excludes transport notation such as `F[2]`, `E[U]`. Every match and every rejected numeric bracket is listed with context in `matches.tsv` and hand-dispositioned; a hand disposition that overrides the rule is marked `override` with its reason.
3. *Locator.* Printed page from the form-feed count; unit = the nearest preceding Exercise heading (`Exercise c.n.`) within an Exercises section, otherwise the nearest preceding contents leaf (§c.n.m or §c.n), Introduction = §0.1.
4. *Library citation.* A file under `library/` that mentions `bll-2013` and contains, on a line that also mentions bll-2013 or "entry", "bibliography", a bracket `[n]` or `entry [n]` / `entry n` naming a bibliography number, hand-checked; Markdown link brackets are excluded by requiring the bracket's contents be digits only and the line to refer to the 2013 bibliography. Reported separately from the manuscript's own citations; presence, not depth.
5. *Accuracy check.* Every in-text citation is confirmed by reading its context line; a 10-entry sample of the identity table (number, surname, year) is re-read against the PDF text by a second pass.

**Budget.** Finish inside the hold (to 06:43Z); one script, one record, one surface row update. No admission of any cited work; no reading of cited works.

**Done when.** `matches.tsv`, `entries.tsv` and a library record exist, the surface `references` row cites them, `frontier.py check` passes and the PR merges; otherwise a handoff naming the exact remaining step.

## 1. Run (2026-12-08 ~04:45Z; `citemap.py`, `identity.py`)

- PDF re-fetched, SHA-256 matched the registry. Bibliography heading on printed p. 111 (leaf − 4 rule confirmed by the page's own running number "111"); entries numbered [1]–[340], contiguous (asserted in `citemap.py`).
- Parser repair before counting entries' identities: the first split rule treated the continuation line of [168] ("in [196], 1986, …") as a new entry; both scripts now require an entry line to be `[n]` followed by an author initial. The entry count (340) is unchanged by the repair.
- 142 numeric brackets in the body; rule 2 accepts 117 and rejects 25 (every rejection is transport notation: ℘[2] ×21, L[9], ϕ[9], Bal[5]). One accepted match is overridden by hand: p. 58 §2.4, a `[2]` standing alone on a display line under σ1, which is the displaced subscript of ℘[2][σ] in (2.31) (`override: rejected` in matches.tsv). Final: **116 citation occurrences, 98 distinct entries**.
- Every accepted match was read in context (matches.tsv, window column). Checks for missed forms found none: no bracket of the form `[n, p. …]` or `[n, Chapter …]`, no citation broken across lines, no alphabetic keys.
- Name consistency: every "Name [n]" or "Name–Name [n]" occurrence names an author of entry n. Two attribute a multi-author entry to one co-author: "Foata [45]" (p. 21; [45] is Cartier–Foata) and "Knuth [155]" (p. 108, Ex. 3.30; [155] is Janson–Knuth–Łuczak–Pittel). In the §0.1 list, [112] appears both under "Foata" and under "Foata–Schützenberger".

## 2. Identity table and second pass

- `entries.tsv`: number, first-named surname, other surnames, year (the last four-digit year in the entry), and `contained_in` where the entry says "in [m]". One hand value: [40] Bromwich (the particle "l’a" defeats the parser). Rule 5 sample (seed 20261208: 17, 61, 86, 120, 163, 187, 230, 262, 275, 316) and then **all 340 rows** re-checked against an independent extraction (`pdftotext` without `-layout`): 0 mismatches of surname or year.
- Intra-bibliography: 11 entries ([16], [163], [168], [181], [217], [226], [278], [308], [320], [334], [337]) are contributions "in [196]" (Labelle–Leroux eds., *Combinatoire Énumérative*, LNM 1234, 1986); [196] itself is not cited in the text.
- Alphabetical order: six local inversions by first surname ([135] Guelfond before [136] Graham; [222] Liu before [223] Liskovets; [243] Meir before [244] Mehlhorn; [254] Nickel before [255] Nava; [313] Tutte before [314] Taylor; [328] Wolfram before [329] Williamson). Observed, harmless to locators.
- Years: 1879–1998; by decade 1870s 1, 1890s 2, 1920s 2, 1930s 1, 1940s 1, 1950s 9, 1960s 17, 1970s 48, 1980s 141, 1990s 118. The latest entry is [22], the 1998 monograph itself; **no entry is later than 1998** although the manuscript is dated 2013.

## 3. Library citations (rule 4)

47 bracket matches on qualifying lines; hand disposition drops [1] and [5] in derivative-as-restriction.md (a group-algebra coefficient and the set [5]). Remaining: 17 distinct entries cited by integrated records — [20], [22], [64], [73], [74], [155], [163], [179], [183], [185], [186], [205], [213], [215], [217], [229], [334] — of which 8 ([64], [73], [179], [185], [186], [205], [217], [334]) are never cited in the manuscript's text (records found them in the bibliography directly). Every identity a record states for one of these entries agrees with entries.tsv (checked: 20, 64, 73, 74, 155, 179, 183, 185, 186, 205, 213, 215, 217, 334). Lower bound: a record naming an entry without a bracket number is not counted.
