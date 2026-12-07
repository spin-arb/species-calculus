# ch1-descriptions-and-axioms — investigation log

Investigation `species-foundations--ch1-descriptions-and-axioms` (session 5cad93f91657), base cc16e5166d6b2a21d6ae99636c3a0b37e88a33c7, 2026-12-07.

## Question

(A) The `bll-2013` §1.1 units still uncited as locators by any library record (surface row ch1: §1.1.1, §1.1.4, §1.1.5, §1.1.7), and Remark 1.5 (listed open): read against page images, record each construction with transport, and prove or check what it asserts. (B) A step-by-step second reading of `library/laws/species-axioms-and-cycle-types.md` against the page images, with a witness written without reading the first witness's code.

Peers held, at claim time, second readings of ch1-exercises.md, associated-series.md and substitution-exercises.md; this investigation does not touch those records.

## Source pin

`bll-2013`, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 (re-fetched from the registry URL 2026-12-07, hash matched). Printed page = PDF leaf − 4. Rendered at 90 dpi with pdftoppm and read as images: pp. 9, 11, 12, 13, 24; pp. 10, 17–19, 23, 25 read in extracted text, with Definition/Theorem/Remark/Exercise numbers per page extracted leaf by leaf.

## Frozen rule and budget (written before the witness was run)

- Every assertion in the new record carries a standing: source-stated (with page), independently proved (argument written in the record), computational evidence (witness block named), or unknown.
- A source statement about a species whose definition the source leaves partial (boundary sizes, notation) is recorded with the convention chosen and the alternative named; no convention is attributed to the source.
- Second reading (B): each numbered assertion of the record is re-derived before the record's argument is reread; each locator is checked against the page text; disagreements are corrected in place with the superseded text kept as a marked correction; the witness is new code, not an edit of bll2013-ch1-denominator/witness.py.
- Finite checks up to n = 6 (n = 5 where the structure count exceeds 10⁵); no general law is claimed from a finite check alone.
- Budget: one session, one witness file, one new record, one corrected record.

## Readings (page images)

- p. 9 §1.1.1: Def. 1.3, (1.3), (1.4); "axiomatic systems, explicit constructions, algorithms, combinatorial operations, functional equations or even simple geometric figures"; Figure 1.6; Def. 1.4.
- pp. 11–12 §1.1.4: algorithm B for binary rooted trees; the text says the output B[U] is "all possible binary graphs on U" (read: binary rooted trees, as the preceding sentence says); the sample structure ((∅,b,(∅,d,∅)),c,(∅,a,((∅,f,∅),e,∅))) and its transport by capitals. Figure 1.7 (image): root c; left child b with empty left and right child d (two empty children); right child a with empty left and right child e, whose left child is f (two empty children) and right empty. The tuple and the figure agree when the tuple is read (left, root, right).
- p. 12 §1.1.5: E³ = E·E·E (tricolorations), 1 + E₊ = E, H = L(A) (hedges), E·Der = S, Bal (ballots, ordered partitions; no equation given here).
- p. 13 §1.1.6 (cited elsewhere) and §1.1.7: polygons P, "non-oriented cycles", Figure 1.8 an unlabelled pentagon; P in roman type, distinct from the calligraphic P of commutative parenthesizations on the same page. No boundary convention for |U| ≤ 2 is given.
- p. 13 Remark 1.5: a species is a functor B → E, B finite sets and bijections, E finite sets and functions; Maclane [229].
- p. 24 (image): Exercise 1.10 labels both parts "a)".

## Results (2026-12-07)

Witness `witness.py` (`python3 -I witness.py`, output in witness-output.txt): W1 functoriality 4 410, W2 binary trees 8 232, W3 operations 248, W4 polygons 201, W5 second reading 1 798, W6 six mutations all detected; 14 895 checks, 0 failures.

Development failures kept: (i) the first draft of the polygon fixed-point counts tried to count reflections by layouts and was replaced, before any comparison was trusted, by the coefficient of Z(D_n), derived from Z_{S_n/K} = Z(K); (ii) a fixed-point convolution for E·Der first looked up Der's counts only in degree n (a witness bug; 18 false failures) and was corrected to all degrees ≤ n; (iii) the ℘ / 2^(−) distinctness check failed at n = 0, where both species give {∅}; the record states that boundary.

Inventory recount (rule of denominators-2013/inventory.py restricted to library/, on the pinned text): ch1 34 of 34 units cited (was 30).

Second reading of species-axioms-and-cycle-types.md: findings.tsv rows 9–19. No proof error. Additions and clarifications are marked *Second reading* in the record.
