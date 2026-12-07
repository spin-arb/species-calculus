# Investigation log: ch. 1 §1.1 presentations of species and the recursive species of §1.1.6

Investigation `species-foundations--ch1-section-1-1` (mechanism `ch1-presentations-and-recursion`). Append-only.

## 2026-12-07 23:15 UTC — frozen rule, before work

**Question.** What do `bll-2013` §1.1.1 and §1.1.4–§1.1.7 (pp. 9–13: the general definition, algorithmic descriptions, species built by operations, species defined by functional equations, geometric descriptions, and Remark 1.5) assert, and does each assertion hold? In particular: are the five recursive species of §1.1.6 (rooted trees A = X·E(A), linear orders L = 1 + X·L, ordered rooted trees A_L = X·L(A_L), binary rooted trees B = 1 + X·B², commutative parenthesizations P = X + E₂(P)) the unique solutions of their equations, by which explicit natural isomorphisms, and what are their series?

**How chosen.** Launch preference of this run: bll-2013 units still uncited or without a second reader (ch. 1 and ch. 2 records). The three second readings matching that preference (substitution exercises, ch1-exercises, associated-series) were acquired by peers seconds before this claim. surface.tsv's ch1 row names §1.1.1, §1.1.4, §1.1.5, §1.1.7 as the only uncited ch. 1 locators and Remark 1.5 as open; §1.1.6's equations are quoted in newton-iteration-virtual-species.md but never proved as characterisations.

**Sources allowed.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, re-fetched and verified 2026-12-07 23:05 UTC from the registry URL); extracted text for pp. 1–30 and the cross-references it makes (Ex. 1.2, 1.10, 1.12, 1.19, Example 2.7, Example 2.12, Theorem 2.15 statement); page images at 90 dpi for pp. 9, 12, 13 (leaves 13, 16, 17; printed page = leaf − 4). `bll-1998` has no free copy and is not consulted: whatever it states about these equations is `unknown`.

**Rules (frozen).**
1. Every assertion of pp. 9–13 is listed and given a verdict: source-stated and confirmed, independently proved, refuted (with a counterexample), or unknown.
2. A characterisation "F is the solution of Y = H(Y)" counts as proved only with (a) an explicit natural isomorphism F ≅ H(F) given by forward and inverse maps, inverse checked, naturality argued; and (b) a uniqueness argument producing an isomorphism between any two solutions, not merely equal series.
3. Finite checks (witness.py) illustrate and guard the hand proofs: brute-force structures for n ≤ 5 or 6, transport checked against all σ ∈ S_n, fixed-point counts compared with cycle index series computed independently from the equation by plethysm. Finite checks never prove a general law.
4. Every mutation of the witness's maps or series that the checks are meant to catch must be caught (named mutation list run at the end).
5. A disagreement with the source is recorded as such with its page; a typographical observation is recorded as typographical, not as an erratum of mathematics.

**Budget.** One session (about three hours), one PR, one library record (library/constructions/ch1-presentations.md).

## 2026-12-07 — work against the frozen rule

**Reading.** Source hash verified. Read pp. 9–13 in extracted text and pp. 9, 12, 13 as images; followed every cross-reference listed in the rule. The page images show 𝒫 (parenthesizations) and P (polygons) as distinct glyphs, which plain-text extraction merges; Figure 1.7 agrees with the printed nested triple.

**Assertions and verdicts.** §1.1.1 (Defs. 1.3, 1.4): source-stated, confirmed; bijectivity of transport is species-axioms-and-cycle-types §1. §1.1.4: the algorithm's transport is functorial; the term is a B-structure; B is the term solution of its equation. §1.1.5: five examples confirmed (three by explicit natural isomorphism, two by series checks; Bal's equation is only given in ch. 2). §1.1.6: the source asserts characterisation without argument; proved via guardedness with a canonical isomorphism, and found that uniqueness holds only relative to the structure maps (natural automorphisms of L, A_L, B). §1.1.7: polygons fully enumerated for n ≥ 3; the source leaves n ≤ 2 undefined, recorded as such. Remark 1.5: proved exactly. Four typographical observations, none mathematical.

**Witness.** witness.py: 126 933 checks, 0 failures, about 7 s; `--mutations` detects all six named mutations (A-drop-child, L-min-first, B-forget-sides, E2-drop-p2, polygon-reflection, Der-min-fixed). Note on mutation strength: L-min-first and B-forget-sides are caught by the injectivity check before the naturality check is reached; no mutation here is caught by naturality alone.

**Corrections during writing.** Page locators re-derived from form-feed positions before integration (Def. 1.17 and the "F = G" convention p. 21, Theorem 2.15 p. 39, Ex. 1.10 p. 24); a first draft had 𝒫 non-rigid from n = 4, corrected to n = 2 (the pair {a, b}).

**Outcome.** One record, library/constructions/ch1-presentations.md. Inventory consequence: §1.1.1, §1.1.4, §1.1.5, §1.1.7 now cited as locators in library/, and Remark 1.5 no longer open.

## 2026-12-07 — concurrent overlap found at integration, and a rescue

**What happened.** At the second rebase, master had gained #58 (investigation `species-foundations--ch1-descriptions-and-axioms`, mechanism distinct from this one), a record library/laws/species-descriptions.md covering §1.1.4, §1.1.5, §1.1.7 and Remark 1.5, derived concurrently and without sight of this record. Read it in full. Its verdicts agree with this record's on every shared point (algorithmic B and Figure 1.7, asymmetry and Z_B, E·Der = S, E³, H, Bal, polygons with Z(D_n) and 2P ≡ C_{≥3} ≄ 2P, Remark 1.5). It leaves open exactly this record's main result, existence and uniqueness for the §1.1.6 equations, and also the cancellation of a factor G with G[∅] = ∅.

**Decision.** Keep §1–§3 (the guarded characterisation, the explicit isomorphisms and series, the non-uniqueness) as the contribution; shorten §4–§6 to agreement notes pointing to species-descriptions with only the additions not there; take the first case of its open cancellation question, under this investigation's question ("the open items it leaves"), since it uses the same S_n-set decomposition.

**Cancellation, frozen rule.** Only a hand proof settles a case; the computation over subgroup classes (cancellation.py) illustrates. Result: proved for G whose lowest non-empty component is a free S_k-set (G = X, Xᵏ, L_k, any rigid G); computational evidence, no proof, for single orbits E₂ (n ≤ 4), E₃, C₃ (n ≤ 3); the general case stays open. Output in cancellation-output.txt.

**Corrections.** Relative links in the record pointed to library/constructions/ instead of library/laws/; fixed. The inventory count was already 34 of 34 on master after #58, so the delta no longer claims to move it.
