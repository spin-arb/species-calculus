# Investigation log: second reading of the introduction record

Investigation `species-foundations--introduction-survey-second-reading`. Append-only. Entered under the routine preference for second readings and open questions in species foundations. `library/laws/introduction-survey.md` (merged 8 December, #63, author a different participant) records "No second reader" and names its second reading as the next step. No species-foundations investigation was held at claim time; the only CODE RED (PR #65) is held by its author and was not independently takeable.

## 2026-12-08 — frozen rule, before reading the source or the author's witness code

**Question.** Is every assertion of `library/laws/introduction-survey.md` (at master 714feb3) correct as stated, correctly located and correctly standing-marked? Where not, what is the smallest correction? Then: which of the record's open items are reachable without `bll-1998`?

**Source pin.** `bll-2013`, fetched afresh from the registry URL; SHA-256 must equal 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 or the reading stops. Printed page = header page number (pdftotext -layout), cross-checked against leaf − 4. Pages 1–4 image-checked; cross-reference pages in extracted text.

**Method (frozen).**
1. *Locators:* every bll-2013 locator in the record (§0.1 pp. 1–4; Def. 1.3 p. 9; Remark 1.5 p. 13; Figure 2.9 p. 40; Def. 2.31/Prop. 2.33 pp. 47–48; Def. 2.35/Prop. 2.38 pp. 51–52; Example 2.34; Example 3.16 p. 83; Exercises 3.8 p. 97, 3.9 p. 99; table of contents) checked for existence, page and content attributed.
2. *Quotations and source-stated readings:* each "source-stated" sentence compared with the page (including the printed summation range on p. 2, the Laguerre display on p. 4, the chapter map pp. 3–4, the polynomial list).
3. *Proofs:* each "independently proved" argument (§1–§7) re-derived by this reader.
4. *Computation:* a new witness written without reading the author's `witness.py` (read only after these verdicts are frozen, to compare). Different methods where practical: rooted and free trees by Prüfer-type/parent-array enumeration and unlabelled counts by orbit counting (Burnside over S_n on labelled structures) rather than canonical forms; series by exact rational arithmetic; Laguerre by symbolic expansion (sympy) of the display against brute-force weighted enumeration; Cartesian products and pointing by explicit orbit counts.
5. *Search:* full-text search of the manuscript for the record's "nowhere" claims (Eulerian, Jacobi; Lagrange inversion).

**Decision rules.** (1) An assertion is *agreed* only if this reader's proof goes through and its computation matches in the stated range; one mismatch makes it *disagreed* and it is corrected in the record. (2) Numbers agreed only on exact equality. (3) A wording that admits a false reading is a correction, with a counterexample. (4) Locator mismatches are corrected. (5) Agreement reported per assertion in findings.tsv; nothing marked checked that was not re-derived, recomputed or re-read.

**Budget.** This session (about two hours of work). Labelled checks n ≤ 7, unlabelled by Burnside n ≤ 7 and by series to degree 20. One integrated PR. Anything not reached stays *unknown*.

## 2026-12-08 — sources re-read

`bll-2013` fetched afresh from the registry URL: SHA-256 8367784c…5b9, equal to the pin. 137 leaves; printed page = leaf − 4 throughout the cited range. §0.1 (pp. 1–4) read in extracted text; pp. 2 and 4 rendered at 110 dpi and image-checked (the summation range `k≥0` under T(x) on p. 2 and the Laguerre display with calligraphic ℒ on p. 4 are as the record says; p. 4 prints "the tex contains").

Locators, each found at the stated page and saying what the record attributes: Def. 1.3 p. 9; Remark 1.5 p. 13; Figure 2.9 caption p. 40 (first referred to on p. 39); Def. 2.31 p. 47; Prop. 2.33 a–c p. 48 (exactly the three forms the record quotes); Def. 2.35 p. 51; Prop. 2.38 a–c p. 52 (b is the type series as (Z_F × Z_G)(x, x², …)); Example 3.16 p. 83 (Hermite); Exercise 3.8 p. 97 (Hermite); Exercise 3.9 p. 99 (Laguerre, after Foata–Strehl); table of contents. Example 2.34 (record gives no page) is pp. 49–50.

Extra material found while checking, not in the record:
- p. 39, equation (2.15) b (in the passage after Example 2.17): the main text writes the rooted-tree type series as Ã(x) = x exp(Ã(x) + Ã(x²)/2 + Ã(x³)/3 + …), i.e. with k ≥ 1. The manuscript itself thus corrects the p. 2 range; and (2.15) is derived there from A = X·E(A) by Theorem 2.15 b (p. 39) with Z_E from Example 1.12 f (p. 18). Exercise 2.18 b (p. 64) asks to show that (2.15) determines Ã, which is the determinacy behind the recurrence; it is recorded in substitution-exercises §4.
- Example 2.34 itself (p. 50) states a_n = n^{n−1} ("since a_n = n α_n"), not only α_n = n^{n−2}.
- "Lagrange" occurs in §0.1 itself twice (p. 2, reluctant functions; p. 3, Cayley's formula) and otherwise only in bibliography titles. "Eulerian" occurs only on p. 4; "Jacobi" only on p. 4 and in bibliography titles; "Euler" elsewhere is Euler's φ or a bibliography title.
- §1.1.5 (p. 12), "Using combinatorial operations on species", names addition, multiplication, substitution and differentiation and uses them in five examples (E³, E₊, H, Der, Bal), but says they "will be described in detail in Sections 2.1, 2.2, 2.3, and 2.4".
- p. 3 writes t(x) = Σ_{n≥1} tₙ xⁿ, so the source fixes t₀ = 0.

## 2026-12-08 — verdicts, frozen before reading the author's witness

`witness.py` (this directory): 94 150 checks, 0 failures, about 4 s; transcript `witness-output.txt`. Six mutations (Otter sign; k ≥ 2 in T; cycle counter α; E₂(A) as ordered pairs; s_k = Σ T_d; dropping n!) each fail.

Agreed (re-derived and recomputed): §1 (functor 𝔹 → 𝔹 equals 𝔹 → 𝔼 on objects, not on morphisms; graph transport bijective, inverse, functorial n ≤ 4); §2 (root decomposition bijective onto X·E(A) by count, natural for every σ, n ≤ 5, injective n ≤ 6; aₙ = n^{n−1}, n ≤ 6 from Prüfer codes; A = x e^A to degree 20; Lagrange step re-derived); §3 (k = 0 term undefined; T to degree 20 from the k ≥ 1 equation equals the recurrence, T₂₀ = 12 826 228; Burnside over labelled rooted trees gives T₁…T₇); §4 (identity n ≤ 30; both sides of the dissymmetry theorem counted, n ≤ 7, with E₂(A) enumerated as unordered pairs and equal to half of A²; Otter integral to degree 20 with t₂₀ = 823 065, equal to Burnside free-tree counts n ≤ 7; type series of E₂(A) equal to ½(T² + T(x²)) by Burnside, n ≤ 6); §5 (fix F•[σ] = c₁(σ) fix F[σ] for E, L, S, C, n ≤ 5; Burnside type count of F• equals [xⁿ] x ∂Z_F/∂x₁(x, x², …); E• one type per size); §6 (fix multiplicative for all 16 products, n ≤ 4; L × L has n! types, C × C 1, 2, 3 at n = 2, 3, 4 — record says 2 and 3 at n = 3, 4, agreed); §7 (brute-force weighted model = display = n!·classical L_n^{(α)}, n ≤ 6, as polynomials in α, t; the two differ for n ≥ 2); §8 (chapter-1 operations and polynomial-list mismatches, with the sharpening below). Every locator agreed.

Corrections and sharpenings (each to be made in the record):
1. *Hypotheses, n = 0 of 𝔞.* The record says "the source does not state the n = 0 value of 𝔞". It does fix it, twice: p. 3 writes t(x) = Σ_{n≥1} tₙxⁿ, and the dissymmetry isomorphism A + E₂(A) ≅ 𝔞 + A² evaluated at ∅ has A[∅] = E₂(A)[∅] = A²[∅] = ∅ on three of its four terms, which forces 𝔞[∅] = ∅. The convention is source-implied, not chosen.
2. *§2 observation, Lagrange inversion.* "Occurs only in titles of the bibliography" is false as worded: it also occurs twice in §0.1. Correct to "outside §0.1, only in bibliography titles". Example 2.34 (pp. 49–50) states aₙ = n^{n−1} explicitly; add its page.
3. *§3, corroboration.* The correction k ≥ 1 is confirmed by the manuscript's own equation (2.15) b on p. 39; the derivation the introduction calls immediate is Theorem 2.15 b with Z_E (Example 1.12 f, p. 18); determinacy is Exercise 2.18 b (p. 64; substitution-exercises §4). The record's "the main text writes Ã for T" is thereby located.
4. *§8 (i), wording.* "Chapter 1 contains no operations" admits a false reading: §1.1.5 names and uses the four operations. Correct to: chapter 1 defines none of them; §1.1.5 uses them in examples and itself defers them to §2.1–2.4, which corroborates the mismatch from inside the manuscript.

No mathematical assertion of the record is disagreed.

## 2026-12-08 — comparison with the author's witness (read after the verdicts above)

The author's `research/species-foundations/introduction-survey/witness.py` re-run at master 714feb3: 78 085 checks, 0 failures, six mutations detected, as recorded. Its methods differ from this reader's where intended: rooted trees as endofunctions with one fixed point (here Prüfer codes times a root), unlabelled counts by canonical forms to n = 10 (here Burnside over labelled structures to n = 7), cycle-index coefficients for §5–§7 (here Burnside type counts). Both witnesses give the same T₁…T₁₀, t₁…t₁₀, the same L × L and C × C type counts and the same Laguerre polynomials. Nothing in it changes a verdict above.

## 2026-12-08 — outcome

The four corrections are made in `library/laws/introduction-survey.md`, whose standing now records this reading. Open items left as the record leaves them: whether `bll-1998`'s introduction carries the same chapter map and polynomial list (no readable copy), and the historical attributions (cited works not admitted). No new open item.
