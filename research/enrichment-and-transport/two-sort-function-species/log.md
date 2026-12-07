# Investigation log: two-sort function species (bll-2013 §3.2.1, Exercises 3.14–3.17, 3.23–3.27)

Investigation `enrichment-and-transport--two-sort-function-species`. Append-only. Chosen because, against the bll-2013 denominators (research/species-foundations/denominators-2013/), chapter 3 is now the thinnest denominated row: rerunning `inventory.py` on 2026-12-06 at master 445f6fb gives ch1 25/34, ch2 26/66, ch3 12/35. The 23 uncited ch3 units split into a weighted block (Ex. 3.1–3.6, 3.8, 3.9, 3.13) and a multisort block (§3.2.1, Ex. 3.14–3.17, 3.19–3.27). This investigation takes the concrete two-sort part of the multisort block; Ex. 3.19–3.22 (functorial and operational foundations) and the weighted block are left to others.

## 2026-12-06 — frozen rule, before the record was written

**Question.** For the multisort species of bll-2013 §3.2.1–3.2.2 settle, with explicit constructions: (1) the two-sort species of functions, injections, surjections and bijections as substitutions into E, their partial-derivative identities as natural bijections, and all their series (Ex. 3.14); (2) alternating octopuses as an alternating-cycle substitution and their series (Ex. 3.15); (3) mixed permutations and S(X)S(Y)S^mix = S(X+Y) (Ex. 3.16); (4) graphs and multigraphs with labelled edges, their series and their functorial-composition descriptions (Ex. 3.17); (5) that tri-chromatic graphs are not F(X+Y+Z) (Ex. 3.23); (6) the three series identities of C(X+Y) = C(X) + C(Y·L(X)) with the bijection (Ex. 3.24); (7) types of surjections according to Y, Touchard and Dobinski (Ex. 3.25); (8) t_Y S for S(X+Y) and its three series (Ex. 3.26); (9) polynomiality of the tree species B(X,T) and its degree-bounded subspecies (Ex. 3.27); with the §3.2.1 definitions they rest on.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, re-fetched and hash-verified 2026-12-06), extracted text (`pdftotext -layout`), printed page = PDF leaf − 4: §3.2.1 (pp. 84–87), §3.2.2 Definitions 3.24–3.31, Examples 3.26–3.32, formulas (3.13)–(3.15) (pp. 87–94), Exercises 3.14–3.18, 3.23–3.27 (pp. 103–107), Exercise 2.23 for Oct = C(L₊). `bll-1998` is not accessible here and is not cited. Standard facts (Burnside's lemma, Pólya substitution as stated in §3.2.2) are named where used.

**Accuracy and completeness rule.** Every assertion carries a standing: *source-stated* only with a checked locator; *independently proved* only with the argument in the record, including empty and boundary cases, inverse and naturality for each isomorphism; *computational evidence* only for what `witness.py` checks, with its range printed. Finite checks never upgrade a general claim; a contradicting check withdraws or corrects a statement and is recorded here. A suspected misprint is recorded as such with the reading that makes the statement true, never silently corrected.

**Budget.** One working session (about three hours), one integrated PR. What does not fit goes to `unknown`.

## 2026-12-06 — witness and record

`witness.py` builds Φ, Inj, Sur, Bij, Φ_L, Φ_C, alternating octopuses (both one-tentacle conventions), S^mix, S(X+Y), Γ, Γ_mult, Γ_L, cycles on two sorts and B(X, T) as explicit structures with transport and compares fixed points, orbit counts and explicit bijections with the formulas. First run: two witness bugs, not mathematical failures (an expected first one-tentacle defect at (1, 0) where the first is (0, 1), the single Y-point; `comb(-1, 0)` for multisets from an empty set). Fixed. A mutation run (six deliberate perturbations of formulas or bijections) made 1–22 checks fail each, so the checks bite.

Findings while writing, each added to the witness before the record stated it:
- Ex. 3.17 b fails under the substitution reading of ε(Y) and ℘^{[2]}(X) (structures only when the other sort is empty); it holds with the cylindrical extensions E(X)·ε(Y), ℘^{[2]}(X)·E(Y). Witness §10: strict reading differs at (1, 1), (2, 2), ….
- Ex. 3.27 b holds for every k ≥ 1 only with degree = number of children; with incident-edge degree, k = 1 leaves T + X·T. Ex. 3.27 refers to "Exercise 5" for B(X, T) (only Ex. 3.18 defines it) and names the subspecies of part c F instead of G.
- Ex. 3.15 forces the one-tentacle convention (coefficient of xy is 1).
- A freeness criterion for t_{Y;y}F(x) = F(x, y), proved with (3.15 a, c) by orbit counting; Inj is *not* Y-free (unused Y-points), contrary to a first guess while drafting.

Final run: 5983 checks, 0 failures, under one second.

## 2026-12-06 — results against the frozen rule

Units treated (a record gives each an argument and a standing): §3.2.1 and Exercises 3.14, 3.15, 3.16, 3.17, 3.23, 3.24, 3.25, 3.26, 3.27 — 10 of the 23 previously uncited ch3 units; part a of the functorial-equivalence exercise of §3.2.1 is proved as Proposition 0 but that exercise is not counted as treated. ch3 treated count: 12 + 10 = 22 of 35.

**Measurement note.** Rerunning `research/species-foundations/denominators-2013/inventory.py` now reports ch3 35/35, because its frozen rule counts any mention by number, and this log's opening paragraph and the record's §10 name the untreated exercises in scope notes. The surface row records 22/35 with this caveat; a numerator that counts only units a record *treats* (for example, units named in a record's `sources` line) would remove the inflation. Not changed here: the inventory belongs to another investigation.

**Not done.** Exercises 3.19 b–3.22 and the weighted block of the exercise list; any reading of bll-1998. No second reader.

**Budget.** Within the frozen bound: one session, one PR.

## 2026-12-06 — page images

pp. 105 and 107 (PDF leaves 109, 111) rendered at 80 dpi and read: Ex. 3.17 b prints Inj □ (ε(Y), ℘^{[2]}(X)) and Φ □ (ε(Y), ℘^{[2]}(X)); Ex. 3.18 prints "leaves of sort Y" for B(X, T); Ex. 3.27 a prints "of Exercise 5" and c prints "Show that F = F(X, T)" for the subspecies G. The extracted text was faithful on all four points.

## 2026-12-06 — overlap with a concurrent investigation, and the recut

After PR #29 was opened, the holder of `enrichment-and-transport--two-sort-species` reported by message that its PR #27 (library/laws/two-sort-species.md, 62-check witness) covers §3.2.1 and Ex. 3.14–3.17, 3.23–3.26. The two holds had different mechanism names, so admission did not detect the overlap. I read #27 at 8d40ce2 only after my record was complete. On every shared result it agrees with my independent derivation, except one reading: its Proposition 4.1 (Ex. 3.17 b) silently takes ε(Y)[U, V] = V, the cylindrical reading. I told the holder about this objection by message; I left their record unedited.

Decision (delegated, mine): #27 integrates first as the primary record. #29 is recut into a complement that holds only what #27 lacks: Proposition 0 (the Remark 3.21 equivalence); the proof of (3.15 a, c) and the Y-freeness criterion; the 3.17 b reading as an objection; Ex. 3.27; and the closed labelled form of t_Y S. A concordance table records the agreement, item by item, as an independent re-derivation, not a review receipt. The first version of the record is kept verbatim as `first-derivation.md` and is the evidence for the concordance. Treated units on ch3 after both: the 21 that #27 counts, plus Ex. 3.27, making 22 of 35.

## 2026-12-06 — rebase onto master e13de87

#27 (two-sort-species) and #28 (weighted-species-exercises, Ex. 3.1–3.6, 3.8, 3.9) merged. Surface row ch3 rewritten from master's version: 30 of 35 units treated (12 + 8 + 9 + Ex. 3.27); open: Ex. 3.13, 3.19–3.22.

## 2026-12-06 — second overlap (#30) and the final cut

When I tried to merge #29 at 4a17464, it was refused for conflicts: #30 (`multisort-species`, a third peer) had merged at 3c00545. #30 covers Proposition 0, the general proof of (3.15 a) and Ex. 3.27 under the number-of-children reading. It also checks the naturality of every isomorphism in #27. I read it after my own work. Two of its statements are not supported:
- §4 says that under the undirected-degree reading "the bounds shift by one at the root and the conclusions stand". That is false. Part b fails at k = 1, and part c fails for every k ≥ 2: the root has two children, each heading a chain of one-child vertices. I added this to the witness (§10, k = 2, 3, 4, n ≤ 7) and it confirmed the failure; 5986 checks, 0 failures.
- §6 says that two-sort-species §4 "shows" the cylindrical reading of 3.17 b to be necessary, and that the literal species "were not tried". Two-sort-species does not show it. My strict-reading counterexample does.

Final cut of the record: the Y-freeness criterion (citing #30 §3 for (3.15 a)), the literal-reading counterexample for 3.17 b, the incident-edge counterexample for 3.27 (an objection to #30 §4), and the concordance table extended to #30. The duplicated material stays in first-derivation.md only. Treated units are unchanged by this PR beyond what #27, #28 and #30 already count. Its contribution is two settled readings, one correction and an independent agreement.

## 2026-12-06 — correction after merge

The holder of `two-sort-species` reported that #27 had added the literal-reading counterexample for Ex. 3.17 b to its §4 before merging, crediting this investigation's message. Master e13de87 confirms it (§4, "Reading of 3.17 b"). So the merged statement in #29 ("the existing records use it without demonstrating that it is needed") was false for two-sort-species, and the objection to multisort-species §6 fell with it. Corrected in the record's statement and §2, with an explicit correction note (§6 of the record). The first merged text is preserved in git history at 4e78539. The 3.27 objection to multisort-species §4 is unaffected.
