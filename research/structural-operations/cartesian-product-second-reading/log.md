# Investigation log: second reading of the Cartesian product (bll-2013 §2.3.2, Exercises 2.44–2.47)

Investigation `structural-operations--cartesian-product-second-reading`. Append-only. Draws on `c5d992a96dbb712149eaf4fd9ddcc15021dbb350:library/laws/cartesian-product.md` (merged 6 December, extended by pointers on 8 December) and its investigation research/structural-operations/cartesian-product/.

## 2026-12-08 — question, rule and budget (frozen at acquisition, 11:10Z)

**Question.** (1) An independent second reading of library/laws/cartesian-product.md: re-derive each isomorphism, invariant and interaction law, check each proof step and each locator against the `bll-2013` page images, and correct what disagrees. (2) Then its open item (§7, third bullet): how does F × (G·H) compare with sums Σ_i (A_i × G)·(B_i × H) when F(X + Y) has a summand that is not a product, and how much of F(X + Y) does the functor (G, H) ↦ F × (G·H) see?

**How chosen.** Run 68cba6, launch preference structural operations. Every unobstructed row of frontier/surface.tsv has had a first pass; the 1998 rows have no free copy. Of the structural-operations records, cartesian-product.md states "Nothing here has had a second reader" and "read in extracted text (not image-checked)", and other records (multiplicative-species, mark-gaps, product-cancellation, species-division) now build on it. No live hold covers it.

**Sources allowed.** `bll-2013`, fetched 2026-12-08 from the registered URL into the ignored sources/cache/, SHA-256 8367784c…445b9 matched. Text by `pdftotext -layout`; page images by `pdftoppm` at 90 dpi of PDF pages 55–58 and 73–74 (book pp. 51–54, 69–70; offset +4), with a text check of pp. 65–66 (PDF 69–70). `bll-1998` is not accessible and is not cited.

**Rule.** Each section is re-derived from the definitions before its argument is compared. A disagreement becomes a correction (with evidence) or is recorded as a reading. Each locator is checked against the running head of the page that holds it. New claims carry their own standing. The independent witness shares no code with research/structural-operations/cartesian-product/witness.py (not opened before this witness was written). Mutation tests are run once and not kept.

**Budget.** The 4-hour lease and one integrated PR.

## 2026-12-08 — results

**Locators.** All correct against the running heads: Def. 2.35 (p. 51); Prop. 2.38 (p. 52); Example 2.39 (pp. 52–53); E neutral, canonical decomposition, distributed pointing (pp. 53–54); L × L = S × L (p. 54); Ex. 2.23 (p. 65, d ii on p. 66); Ex. 2.44 (a i on p. 69, the rest on p. 70); Ex. 2.45–2.47 (p. 70; 2.47 b ends p. 70, p. 71 opens "Exercises for Section 2.4"). Omissions added: Remark 2.36 and Example 2.37 (p. 51, Fig. 2.28 on p. 52); the 𝔞 × C paragraph (p. 54); Ex. 2.47 a's second form and 2.47 b.

**Page images.** Prop. 2.38 b prints the tilde over F × G (type series of the product), as the record reads it. p. 54 "mentioned in Example 6" is printed so; the species 𝔞 × C is Example 2.37: a stale reference in the source. p. 54 cites [22] (= bll-1998, ch. 4) for Z_𝔞, w₁, w₂.

**Arguments re-derived.** §1 (transport of equivariant bijections); §2 Theorem 2.1 (invariant, fibre r·L_D, Ψ, both composites, naturality) and every instance (the double cosets of ⟨(2 3)⟩ in S₃ have sizes 2 and 4; the L × L map; the contingency-table form; the cutting map); §3 (multiplicativity, Burnside triangularity, cycle index as cyclic marks; the pair A, B: marks 8, 2, 2 at 1, ⟨(1 2)⟩, A₃ and 2 against 0 at S₃); §4 (induction from the stabiliser, necessity by marks, free factors, cancellable factors, parity lemma, the series example with fix 5, 1, 2, idempotents); §5 (i)–(iv) including the necessity argument of Theorem 5.1 (bilinearity in the test marks, then g = 1) and the order-15 argument. No error found.

**Correction.** One range: the cancellable-factors corollary lists L (n ≥ 2), C (n ≥ 3), trees (n ≥ 3); C and the trees already fail at n = 0 (C[∅] = ∅). The criterion itself (every n ≥ 0) was stated correctly.

**Open item settled (Theorem 5.2).** F × (G·H) ≅ Σ_i (A_i × G)(B_i × H) for all G, H iff F(X + Y) ≅ Σ_i A_i(X)B_i(Y); such a family exists iff every Stab(s) ∩ (S_U × S_V) is a product (F separable). Proof by a diagonal construction (sufficiency) and an induction on |π₁L|·|π₂L| over the marks of Ind_{A×B} Res (necessity), using that F(X + Y) is restricted from S_n. C, S, graphs and set partitions are not separable from degree 4; free and multiplicative species are, and the class is closed under +, ·, ×, ′. Without the restriction the diagonal does not determine a two-sort species: a proved (not computed) pair in bidegree (6, 6) from the twisted diagonals of P = ⟨(1 2), (3 4)(5 6)⟩.

**Complement (§5a).** Z_{𝔞×C} = Σ n^{n−3}x₁ⁿ + Σ (2m)^{m−2}x₂^m, by the centre of a tree and a transversal count (2m)^{m−1} of trees fixed by a fixed-point-free involution; checked for every cycle type, n ≤ 7. The source's own series (bll-1998 ch. 4) not consulted.

**Witness.** witness.py: 10 908 checks, 0 failures, about 2.5 min. Sections A (Thm 2.1, maps, marks), B (instances, Ex. 2.47, 2.39 series and necklaces), C (gap, parity, Thm 4.1), D (interaction laws), E (separability, n ≤ 5, all splittings, all transitive species), F (𝔞 × C, n ≤ 7). The original witness re-runs green (33 937 checks). Mutation tests, run once: disabling the projection criterion in E (46 failures), shifting the fixed-tree count in F (1 failure), returning the coset rH instead of r·L_D from Φ in A (27 failures).

**Not done.** bll-1998 remains unread; Ex. 2.53 c–e (× with functorial composition) left to the functorial-composition records; whether separable species are closed under substitution is not examined.
