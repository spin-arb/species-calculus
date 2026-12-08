# introduction-survey — investigation log

Investigation `species-foundations--introduction-survey` (session c1f5b6392d0c), base fcbde4e3d115168d3274dc48860c2118fb4afb9b, 2026-12-08.

## Question

Surface row `intro` (`bll-2013` §0.1, pp. 1–4) is cited as a unit but has no verified argument ("not started"). Read §0.1 against page images; locate every mathematical assertion it makes (species as a functor; the equation A = X·E(A) and its labelled and type series; Cayley's formula via Lagrange inversion; the type-series recurrence; the labelled identity 2(n−1)n^{n−2} and Otter's formula from the dissymmetry theorem; pointing as x d/dx; Cartesian product as Hadamard product; the Laguerre series and its model; the chapter map) and prove, check or refute each, recording hypotheses, misprints and standing.

Draws on (provenance only): library/laws/dissymmetry-trees.md and library/laws/weighted-species-exercises.md at fcbde4e.

## Source pin

`bll-2013`, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 (re-fetched from the registry URL 2026-12-08, hash matched). Printed page = PDF leaf − 4. Pages 2, 3, 4 rendered at 90 dpi with pdftoppm and read as images; p. 1 read in extracted text (pdftotext -layout); cross-references checked in extracted text (Figure 2.9 at p. 42 region, §2.3.2 p. 51, Exercises 3.8, 3.9).

## Frozen rule and budget (written before the witness was run)

- Every assertion in the new record carries a standing: source-stated (with page), independently proved (argument written in the record), computational evidence (witness block named), or unknown. Survey statements that are bibliographic or historical (attributions to Dirichlet, Ehresmann, Cayley, Pólya, Otter, …) are recorded as source-stated and not checked: the cited works are not admitted sources.
- A displayed formula that is undefined or false as printed is recorded with the printed form described (not transcribed beyond the formula itself), the corrected form, and the evidence that the corrected form is the intended one.
- Claims of the form "corresponds to" / "analogue of" (pointing, Cartesian product) are tested on every associated series the manuscript defines (labelled, type, cycle index); the record says on which series the correspondence holds and gives a counterexample where it fails.
- Claims about the manuscript's own contents (chapter map; "the tex contains a combinatorial treatment of …") are checked against the manuscript's table of contents and full extracted text, and the record states what was found, as an observation about this manuscript only (the 1998 monograph is not readable here).
- Finite checks: labelled enumeration n ≤ 7, unlabelled canonical-form enumeration n ≤ 10, series identities to degree 20 (exact arithmetic); no general law is claimed from a finite check alone. Mutations of each checked formula must be detected.
- Budget: one session, one witness file, one new library record, no edits to other records except a cross-link if needed.

## Results (2026-12-08)

Witness `witness.py` (`python3 -I witness.py`, output in witness-output.txt): 78 085 checks, 0 failures; mutations M1–M6 all detected. Runtime about 2 s.

Readings (page images, 90 dpi): p. 2, the T(x) display's summation index is printed k ≥ 0 (misprint; k = 0 term undefined); Figure 2.9 is cited for the root decomposition and is on p. 40 (located in extracted text, leaf 44). p. 3: the labelled identity, Otter's formula, A + E₂(A) = 𝔞 + A², the chapter map, pointing ↔ x(d/dx), Cartesian ↔ Hadamard. p. 4: the Laguerre display with ℒ_n^{(α)} and xⁿ/n!; "the tex contains a combinatorial treatment of Eulerian, Hermite, Laguerre, and Jacobi polynomials" (the word "tex" as printed).

Verdicts: findings.tsv. One correction made while writing, before integration: a first draft of record §1 said functors 𝔹 → 𝔹 and 𝔹 → 𝔼 give the same notion "with the same natural transformations"; false, since components in 𝔹 must be bijections, so [𝔹, 𝔹] is the groupoid of species and isomorphisms. The record states the corrected version.

Development failures kept: none of the witness blocks failed on first run; Figure 2.9's page was first written as p. 42 in findings.tsv and corrected to p. 40 from the leaf-by-leaf text search.
