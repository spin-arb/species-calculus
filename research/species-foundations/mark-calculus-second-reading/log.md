# Investigation log: second reading of the mark calculus

Investigation `species-foundations--mark-calculus-second-reading`. Append-only. Entered under the routine preference for second readings of records merged on 7 December 2026, then the open questions and exercises they leave. At claim time `structural-operations--sum-and-product-second-reading` and `structural-operations--derivative-exercises-second-reading` were held by peers; this reader chose `library/laws/mark-calculus.md` (merged 7 December, #47, author a different participant), which records "Nothing here has had a second reader".

## 2026-12-07 — frozen rule, before any computation or reading of the author's witness code

**Question.** Is every assertion of `library/laws/mark-calculus.md` (at master e14c616) correct as stated, correctly located and correctly standing-marked? Where not, what is the smallest correction? Then: which of its open items (§6 *Unknown*) can be closed within budget?

**Source pin.** `bll-2013`, fetched afresh from the registry URL; SHA-256 must equal 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 or the reading stops. Printed page = header page number on the page (pdftotext -layout), cross-checked against leaf − 4.

**Method (frozen).**
1. *Locators:* every bll-2013 locator in the record (Thm 1.13; Prop. 2.3, 2.10, 2.25, 2.33, 2.38, 2.42, 2.44; Thm 2.15; Def. 2.1, 2.9, 2.14, 2.16, 2.22, 2.31, 2.35, 2.40; §3.1) is checked for existence, printed page and that the cited part says what the record attributes to it.
2. *Proofs:* each "independently proved" argument (§1 seven formulas, boundary, cyclic case; §2 Theorem 2.1, Cor. 2.2, the two controls; §3 Prop. 3.1 and its consequences; §4; §5; §6) is re-derived step by step by this reader.
3. *Computation:* a new witness written without reading the author's `witness.py` (read only after this reader's verdicts are frozen, to compare). Species are built from their bll-2013 definitions as explicit structure sets with transport; marks counted by brute force; derived groups (K|_U, K⁺, K̄, K_B|_B, ρ_G(K)) built explicitly. Subgroup classes of S_n computed by joining class representatives with cyclic subgroups and canonicalising under conjugation; group properties (cyclic, abelian, nilpotent, solvable) decided from element orders, commutators, upper central series and derived series. Ranks exactly over Q.

**Decision rules.** (1) A formula is *agreed* only if this reader's proof goes through and the brute force matches at every subgroup class in the stated range for every operand in this reader's catalogue; one mismatch makes it *disagreed* and is corrected in the record. (2) A number (class counts, kernel dimensions, mark values, structure counts) is agreed only on exact equality with this reader's computation. (3) A wording that is ambiguous in a way that admits a false reading is recorded as a correction, with a counterexample to the false reading. (4) Locator mismatches are corrected. (5) Agreement is reported per assertion in findings.tsv; nothing is "checked" that was not re-derived or recomputed.

**Budget.** This session. Formula checks n ≤ 4; subgroup classes and kernel dimensions n ≤ 5, and n = 6 (the record's open "c(6) = 56 not computed") if the class computation finishes within minutes. One integrated PR. Anything not reached is left *unknown*.

## 2026-12-07 — sources re-read

`bll-2013` fetched afresh from the registry URL: SHA-256 8367784c…5b9, equal to the pin. Every locator of the record was found at its stated printed page (page headers in `pdftotext -layout` output, equal to leaf − 4): Thm 1.13 p. 18; Prop. 2.3 p. 30; Prop. 2.10 p. 33; Thm 2.15 and Def. 2.16 p. 39; Prop. 2.25 p. 44; Prop. 2.33 p. 48; Prop. 2.38 p. 52; Prop. 2.42 p. 56; Prop. 2.44 p. 57; Def. 2.1 p. 29, 2.9 p. 32, 2.14 p. 37, 2.22 p. 43, 2.31 p. 47, 2.35 p. 51, 2.40 p. 55; each cited part (a, c) says what the record attributes to it. Pages 79 and 80 (leaves 83, 84) also image-checked (rendered at 70 dpi): Table 3.1, Definition 3.9, Remark 3.10, Proposition 3.11.

## 2026-12-07 — verdicts, frozen before reading the author's witness

`witness.py` (this directory): 9343 checks, 0 failures, about 18 s; transcript `witness-output.txt`.

Agreed (re-derived and recomputed): all seven formulas of §1, the boundary case, the cyclic-case reading of the source propositions; Theorem 2.1 and its proof (including the □ step via Burnside for K); Corollary 2.2; both controls, with the stated numbers (X·E₂ has no S_n-fixed structure, (X·E₂)′ has 1 at S₂; C₄ and X⁴/V₄ equal at the five Young subgroups of S₄, and still equal at every Young subgroup in degrees ≤ 5 after ′, •, × C, · X; 2 against 6 at S₂ after – □ (E•×E•)); Proposition 3.1; c(n) = 1, 2, 4, 11, 19; kernel dimensions (1,1,1,0,0), (6,4,3,0,0), (12,10,9,2,0); every separating pair with its sizes (7, 14, 8, 8, 81) and stated differing marks; P·X against Q·X for the abelian pair differ at exactly three classes of S₅, none abelian (orders 6, 8, 24); the weighted substitution count (108 cases in degrees 1–4, 39 wrong without ψ); §6 on ℘□G and on the type series (X³ and X·E₂ have equal type series, their derivatives 3 and 2 types in degree 2).

Disagreements and corrections (each to be fixed in the record):
1. §5 "*Unknown here.* Weighted functorial composition (not defined in the admitted 2013 text)" is false as to the source: Table 3.1 (p. 79) defines F_w □ G for G unweighted, with weight w(s), and Prop. 3.11 f, f′ (p. 80) states its series. Its mark formula holds verbatim, φ^w_K(F_w□G) = φ^w_{ρ_G(K)}(F_w), with the same proof (recomputed, n ≤ 3). What remains outside the source is □ with a weighted inner species.
2. §5 "every weight is a monomial ... p_m = ψ_m φ^w" needs *coefficient 1*: with weight 2 on X (the source's F_α construction, p. 80, with α = 2) ψ_m gives the wrong E(X₂) marks at 14 subgroup classes of degrees 1–4, and with weight −t at 8; the power-sum form is exact in both. The source's own Remark 3.10 (p. 79) has the same scope ("monomials in the variables α, β, γ, …").
3. Standing of §5: the cyclic case of the weighted substitution rule (weights raised to the k-th power on k-cycles of blocks) is *source-stated* (Def. 3.9 and Remark 3.10, p. 79; Prop. 3.11 e′, p. 80, whose proof the source defers to its reference [22]); the record marks it only as independently proved and does not cite it. The general-K form remains the record's.
4. §1 "Exponential series are the case K = 1 (Prop. 2.3 a, 2.10 a, 2.15 a, …)": 2.15 is a Theorem.
5. Clarification, not an error: Proposition 3.1's "complete" means injective on species (actual S_n-sets); a nonzero Burnside-ring kernel element x = x⁺ − x⁻ gives the two non-isomorphic species x⁺, x⁻ with equal 𝒞-marks. The record leaves this step implicit.

Additions within the record's open items:
- Degree 6 of the hierarchy (record §6 *Unknown*, "c(6) = 56 is not computed"): c(6) = 56; classes per level 11, 20, 25, 50, 56; kernel dimensions (cyclic, abelian, nilpotent, solvable, all) = (45, 36, 31, 6, 0). Nilpotence decided two ways (unique Sylow subgroups; upper central series), agreeing on all 56 classes. The 6 non-solvable classes are those of order 60 (two), 120 (two), 360, 720.
- Noted, not pursued: the Z-pair also differs at A₄ and S₄ (1 against 0), the abelian/nilpotent pair at S₃, D₄, S₄ (2 against 0), the degree-4 nilpotent/solvable pair at S₃ and S₄; the record names only some differing classes, which is not an error.
