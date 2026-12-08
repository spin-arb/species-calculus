# filtered-tower-evaluation: investigation log (append-only)

- **Claim:** `filtered-tower-evaluation-direction` (consolidation hold, then admitted from `idea` to `open` in #148 and held by an ordinary claim; run 20261208T135458Z-e35d05), mechanism `cross:filtered-tower-evaluation`.
- **Base:** species-calculus `origin/master` e7d833852f; mibz2 `origin/master` 744e87bda5 (`research/synthesis/fibre-prefix-composition-law/README.md`, read only; nothing there is re-run or re-asserted here beyond what is re-proved or re-checked).

## Frozen protocol (written before reading any source range or writing any witness code)

**Parts attempted.** All three of the claim's questions (1)–(3).

**Abstraction fixed in advance.** An excursion is modelled as a finite linear order of rows, each row coloured by a letter; a base's tower is a finite family of such orders (a structure of E∘L₊ in letter sorts X_a), together with an ambient total order on all rows (the row coordinates). The two filtrations are the two halves of a one-hole context of an L-structure: departure history = the initial segment up to and including the row, arrival side = the final segment after it. Nodes, cells and their counts are defined as images of natural observations (Lemma 1.1 of `observational-evaluation`). Statements about row intervals, convexity or sort order of floors are statements about the ambient order and are classified as extra structure (L-species, `ordered-label-calculus`), not species structure.

**Decision rule per part.** Each part ends as exactly one of: proved (independent proof written out), source-located (a located statement in `bll-2013`, read in extracted text and image-checked where cited as decisive), refuted by a stated small case, or recorded with its exact gap. A precise mismatch counts as a result.

**Source ranges and pins.** `bll-2013` (SHA-256 8367784c…445b9, re-fetched and verified 8 December 2026), whole text, searched for the frozen terms: `prefix`, `suffix`, `trie`, `word`, `factor`, `linear order`, `reverse`/`opposite`, `ordered substitution`/`L-species`, `rooted tree`, `enriched`. Hits are read in their paragraphs; no other range is read for (2). `bll-1998` has no freely available copy (registry): its locators cannot be read here, and anything that would depend on it is recorded as `unknown`.

**Witness obligations.** A Python standard-library witness that (a) enumerates every family of coloured linear orders (multisets of words) over {a, b} with word lengths ≤ 4 and family sizes ≤ 3, and checks the node/cell identities, the reversal duality (departure in M = arrival in M^op on reversed words) and fibre-constancy of evaluations in the free monoid and in a noncommutative transformation monoid; (b) checks the nested-base substitution statement on every L∘L₊ structure with ≤ 6 points and a noncommutative monoid; (c) re-implements the stable LF tower on all binary columns n ≤ 8 and all bases, compares row-coordinate node counts with the species-level trie counts, and records the cases where they differ. Three controls: a commutative monoid (where both filtrations must collapse to nodes trivially), swapping the prepend/append laws (must fail), and omitting the block order in the substitution (must fail).

**Budget.** One session; witness under 5 minutes; at most one repair per check. A check that fails is reported with its witness, not re-stated.

## Attempts and amendments (after the freeze)

1. **Source search** (bll-2013, frozen terms). Zero hits for prefix, suffix, trie, reverse, opposite; `word` hits are Exercises 2.58, 2.59 and 3.7 and the phrase "in other words"; nearest located material p. 13 (L = 1 + X·L, A_L), p. 21 (Example 1.18, image-checked), p. 45 (Example 2.27, Figure 2.18, image-checked). Verdict for part (2): not source-located; answered by proof (record Proposition 2.1).
2. **Protocol defect, control C1.** The frozen C1 said a commutative monoid would make "both filtrations collapse to nodes". That is false: the after-part value still differs across the cells of a node in a commutative monoid. Recorded as a defect of the protocol, not silently dropped. C1 was reformulated, before its run, as: in a commutative monoid the prepend and append laws give equal values (direction invisible algebraically). It passes (51 744 rows). It is a sanity check, not a control that must fail; C2 and C3 are the failing controls.
3. **First full run of W3**: 28 failures of "departure classes are row intervals". Cause: the class key included the row's own letter (inclusive history). The word-algebra #151 statement is about the strict past. Repair (the one allowed): the check now uses the strict past; inclusive and strict variants for both sides are reported as a census rather than required. Strict departure: 0 exceptions in 64 628 classes. The 28 inclusive failures are kept as a finding (record §4), with the smallest binary witness L = bbabaaa, B = [4, 7).
4. **Final run:** 861 998 checks, 0 failures; C2 19 008 and C3 41 719 detections; 2.3 s. Transcript `witness-output.txt`.

Verdicts: (1) proved, with a precise mismatch (record §1, §4); (2) proved (Proposition 2.1), source statement not found in bll-2013, bll-1998 unknown; (3) proved (Proposition 3.1).
