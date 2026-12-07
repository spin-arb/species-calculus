# Investigation log: second reading of the ch. 1 exercises record

Investigation `species-foundations--ch1-exercises-second-reading`. Append-only.

## 2026-12-07 — frozen rule, before reading the record

**Question.** Does library/laws/ch1-exercises.md (master cc16e51) hold, assertion by assertion, against `bll-2013` §1.1–§1.3 (Examples 1.1, 1.2; Exercises 1.1, 1.3–1.5, 1.7, 1.9, 1.20–1.22, pp. 6–8, 14–15, 22–26)? Then the open items it records, as far as a complete hand proof reaches.

**How chosen.** Launch preference of this run: bll-2013 units still uncited or without a second reader (ch. 1 records, substitution exercises), then the open questions recorded by the 7 December second readings. The substitution-exercises second reading was acquired by a sibling first (refused claim, held until 2026-12-08T02:06Z); the 7 December sum-and-product second reading lists ch1-exercises among the records still lacking a second reader. This reader did not write the record, its addenda, or either witness.

**Sources allowed.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, fetched and verified 2026-12-07 23:10 UTC), extracted text (`pdftotext -layout`) and page images of the pages cited; leaf = page + 4 is to be confirmed on the images. `bll-1998` is not freely available and is not consulted.

**Reading rule (frozen).** Full re-read, not a sample. (1) Each exercise is first answered by this reader from the source alone, written down below, before the record's section on it is read. (2) Every locator in the record is checked against the page. (3) Every source-stated assertion is compared with the printed statement, on the page image where the extracted text is ambiguous (subscripts, brackets, squares, figures). (4) Every independently proved argument is read step by step for gaps: transport and functoriality, both directions, the empty-set boundary, the hypothesis on the coefficient ring. (5) Every computational claim is re-derived by an independently written witness (no import from the record's witnesses) and the record's witnesses are re-run. Agreement and each disagreement are recorded; a disagreement is fixed in the record, never silently.

**Rule for open items.** A result enters the record only with a complete hand proof; finite checks illustrate and do not prove. Otherwise it stays *open* or *conjecture*.

**Budget.** One working session (about three hours), one PR.

## 2026-12-07 — independent answers, written before reading the record

- **Ex. 1.1.** G[σ]γ = {{σx, σy} : {x, y} ∈ γ}; injectivity of σ keeps σx ≠ σy, so σ·γ ⊆ ℘^[2][V]. (1.1): {τσx, τσy} = τ·{σx, σy}; (1.2) immediate. Nothing hidden.
- **Ex. 1.3.** E[U] = {U}, E[σ](U) = V; ε[U] = U, ε[σ] = σ; X[U] = {U} iff |U| = 1, else ∅, X[σ] the unique map; 1[∅] = {∅}, 1[U] = ∅ otherwise; 0[U] = ∅ always, 0[σ] the empty function.
- **Ex. 1.4.** Axioms on a relation or set-system on U, transport by direct image: G^c connected simple graphs; D relations R ⊆ U × U (loops allowed, since (1.10 k) gives 2^{n²}); a rooted trees (a tree plus a vertex); ℘ subsets; Par partitions (non-empty pairwise disjoint blocks covering U); Inv involutions, S permutations, C cyclic permutations (one cycle; C[∅] = ∅ since (1.10 c) has zero constant term), all transported by conjugation σασ⁻¹; L total orders, transported by image of the order relation (or of the word).
- **Ex. 1.5.** Cha: a chain is a linear order identified with its reverse; |Cha[n]| = 1 (n = 1), n!/2 (n ≥ 2); the value on ∅ is a convention the figure cannot settle, to be checked against the record's choice.
- **Ex. 1.7.** Oct = C∘L₊ (cyclic arrangement of non-empty linear tentacles); |Oct[n]| = (n − 1)!(2ⁿ − 1), Oct(x) = log((1 − x)/(1 − 2x)). Tentacle orientation (from the head outwards) must be fixed by the figure.
- **Ex. 1.9.** Labelled trees on ∅, [1], [2], [3], [4]: 0 (or 1 under an empty-tree convention), 1, 1, 3, 16 (Cayley). Unlabelled trees on n = 1..7 vertices: 1, 1, 1, 2, 3, 6, 11 (25 in all).
- **Ex. 1.20.** a: f ↦ c_n [xⁿ] f is a coordinate functional, linear. b: c_n [xⁿ] H = c_n/(n₁! n₂! ⋯) ∂₁^{n₁} ∂₂^{n₂} ⋯ H |_{x = 0}; for (1.7) with c = 1 and (1.8) with c = n!, so (1.8) is just dⁿ/dxⁿ at 0 (as printed on p. 14). Needs the n_i! invertible.
- **Ex. 1.21.** a: (t d/dt − n) tᵏ = (k − n) tᵏ, so the image of t d/dt − n is {u : [tⁿ]u = 0} iff every k − n (k ≠ n) is a unit, i.e. iff every positive integer is a unit, i.e. iff ℚ ⊆ K. The "if" direction ([tⁿ](tw′ − nw) = 0) holds over every commutative ring. b: [tⁿ] of the left side is n^{<n−k>} u_n − v_k = (n!/k!) u_n − v_k, so (b) follows from (a) under the same hypothesis. c: the operator Δ = Σ (x_i ∂_i − n_i)² acts on x^m by Σ (m_i − n_i)², zero iff m = n; the squares matter (without them Σ(m_i − n_i) vanishes off the diagonal for k ≥ 2). d: a form needing no order between the exponents: c_n [x^n]u = c_m [x^m]v iff c_n x^m u − c_m x^n v ∈ image of Δ_{n+m}.
- **Ex. 1.22.** a: Z_n → Z iff for each N, Z_n =_N Z eventually, with =_N truncating at weighted degree n₁ + 2n₂ + ⋯ ≤ N as in (1.14). b: F_n =_N F ⇒ each of the three series has contact of order N (Def. 1.20, p. 22), so each converges. The converse fails for the cycle index if there exist non-isomorphic species with the same cycle index (constant sequence).

## 2026-12-07 — second reading, against the frozen rule

**Method.** Source hash re-verified (8367784c…). Page images rendered at 90–110 dpi for printed pp. 6, 7 (leaves 10, 11), 23, 24 (leaves 27, 28), 25, 26 (leaves 29, 30): leaf = page + 4 confirmed from the running heads. The independent answers above were written before the record was opened; then the record was read section by section. Re-ran research/species-foundations/ch1-exercises/witness.py (74 349 checks, 0 failures) and research/species-foundations/ch1-remaining-units/witness.py (8 516, 0). Wrote witness.py here without importing either: 5 456 checks, 0 failures, four negative controls each detected.

**Locators.** Definitions 1.3, 1.4 (p. 9); (1.5) and the End transport (pp. 10–11); §1.1.3 (p. 11); (1.7), (1.8) (p. 14), (1.9), (1.10) (p. 15); (1.14), Def. 1.20 (p. 22), Def. 1.21 (p. 23); Exercises 1.1–1.5 (p. 23), 1.7, 1.9 (p. 24), 1.20, 1.21 a (p. 25), 1.21 b–d, 1.22 (p. 26); Cayley's count "αn = n^{n−2}, when n ≥ 1" (p. 49). Agree.

| record | reading | verdict |
|---|---|---|
| §1 transport by image, Ex. 1.1, 1.3 | same arguments as the independent answers; ε's transport is σ itself; 1[∅] transport the identity of {∅} | agree |
| §1 axiom paragraph | an element-free formula is preserved by the membership-preserving image extension; the "subsets containing 1" non-example is apt | agree |
| §1 Ex. 1.4 table | a is trees (unrooted; p. 2 and §1.1.2 list a as trees, A as rooted trees); D with loops matches (1.10) k); G^c recurrence values 0, 1, 1, 4, 38, 728 recomputed; C, a, G^c empty on ∅ by the axioms, consistent with (1.10) c) and p. 49 | agree |
| §2 Example 1.1 | Figure 1.2 image: a→x, b→4, c→u, d→v, e→5, f→3; tree rooted at d, children a, c, c with b, f, e; Figure 1.4 image: b→f→e→b; the text's "Figure 1.1" for the bijection is indeed Figure 1.2; Aut = S₃ on {b, e, f}, class 120 | agree |
| §3 chains | Figure 1.12 image: five vertices on a line, no arrows; fixed-chain count 2^{m−1} m! re-derived; Z_Cha re-derived | agree |
| §4 octopuses | Figure 1.13 image: an oriented cycle with paths hanging from (some of) its vertices; the endofunction axiom and C(L₊) agree; Lah sum re-derived; type count formula re-derived | agree; Z_Oct added |
| §5 trees | 0, 1, 1, 3, 16; 1, 1, 1, 2, 3, 6, 11 recomputed by Prüfer codes and centre canonical forms | agree |
| §6 Ex. 1.20 | Taylor form, c_n for the index series aut(n) giving ∏ k^{n_k} | agree |
| §7 Ex. 1.21 a–d | (a)–(d) and the ℚ-algebra hypothesis as in the independent answers; n_{<n−k>} is a subscript falling factorial on the image, = n!/k!; squares in c) confirmed on the image | agree, with two precisions (below) |
| §8 Ex. 1.22 | definition and proof of b) agree; A, B fixed-point counts (8, 2, 2) re-derived | agree, with one wording inversion and one addition (below) |

**Disagreements and precisions.**

1. *Statement (7) and §7, the squares in Ex. 1.21 c.* The record said the squares are necessary "as soon as k ≥ 2"; its own counterexample needs some n_i ≥ 1. At n = 0 the unsquared operator Σ θ_i is the total-degree operator with image {h(0) = 0}, so the squares are needed exactly when k ≥ 2 and n ≠ 0. Corrected.
2. *§7 d.* "is b) exactly" compared (θ − n)² with b)'s θ − n; over a ℚ-algebra they have the same image. Reworded, no change of content.
3. *§8.* "L ≄ S (two types against one on a 2-set)" inverted the order (L has one type, S two). Corrected.

**Open items.** (i) Z_Oct, listed as not done in §9 and on the surface ch1 row: closed form proved from Theorem 2.15 and the cycle index of C, checked against explicit fixed points n ≤ 5, and it is the source's own Ex. 2.23 d ii. (ii) The degrees beyond 5 that series-invariant-hierarchy leaves as a conjecture: proved for every n ≥ 3 by multiplying the degree-3 pair by E_{n−3} and separating with the marks of S₃ × S_{n−3}. The series-invariant-hierarchy record itself is not edited by this investigation (not a declared path); ch1-exercises §8 cites the conjecture by quotation and settles it.

**Not done.** bll-1998 not consulted; reference [20] for octopuses not consulted; one reader.
