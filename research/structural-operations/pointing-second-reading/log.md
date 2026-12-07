# Investigation log: second reading of pointing (bll-2013 §2.3.1, Exercises 2.38–2.43)

Investigation `structural-operations--pointing-second-reading`. Append-only. Draws on `e14c616e996591fb5a1515b3620674a53cd15a67:library/laws/pointing.md` (merged 7 December, #34) and its investigation research/structural-operations/pointing-exercises/.

## 2026-12-07 — question, rule and budget (frozen at acquisition, 22:09Z)

**Question.** An independent second reading of library/laws/pointing.md: re-derive each isomorphism and series identity, check each proof step and each locator against the `bll-2013` page images (including the Ex. 2.40 b dot), fix disagreements, then take its open consequences if budget remains.

**How chosen.** Run e66b26 asked for second readings of the records merged on 7 December. At 22:08Z live holds already covered the second readings of weighted-multisort-operations, mark-calculus, derivative-exercises, derivative-fixed-points and sum-and-product. The pointing record (#34) stated "no second reader" and "not image-checked", and named one specific image question (Ex. 2.40 b).

**Sources allowed.** `bll-2013`, fetched 2026-12-07 from the registered URL, SHA-256 8367784c…445b9 matched, into the ignored sources/cache/. Text by `pdftotext -layout`; page images by `pdftoppm` at 110–220 dpi of PDF pages 50–54 and 72–73 (book pp. 46–50, 68–69; offset +4), with text-located checks of pp. 24, 35, 37, 44, 65–66. `bll-1998` is not accessible and is not cited.

**Rule.** Each section of the record is re-derived from the definitions without consulting its argument first, then compared. A disagreement is either a correction (with evidence) or recorded as a reading. Each locator is checked against the running head of the page that holds it. New claims carry their own standing. The independent witness shares no code with the first one. Mutation tests are run once, not kept.

**Budget.** The 4-hour lease and one integrated PR.

## 2026-12-07 — results

**Locators.** All correct: Def. 2.31, Ex. 2.32 (p. 47); F• = X·F′ and Prop. 2.33 (p. 48); Ex. 2.34 (pp. 49–50); (2.22)–(2.25) (p. 50); Ex. 2.12 (p. 35), Def. 2.14 (p. 37), Ex. 2.26 (p. 44), Ex. 2.23 (p. 65, continuing to 66); Ex. 2.38, 2.39 a (p. 68); 2.39 b–2.43 (p. 69). Omission: Ex. 2.40 cites Exercises 1.7 (p. 24) and 2.23 for octopuses; the record cited only 2.23. Added.

**Page images.** Ex. 2.38 b: the opening parenthesis is missing in print, not only in extraction. Ex. 2.40 b: the dot is a superscript on Oct, as on Bal in a; the printed statement is the pointed, true one, and the right side is printed L(X)·L(2X). p. 48: "(see Exercise 2.40)" is a live (coloured) cross-reference, so the mismatch with 2.38 is in the source. Ex. 2.39 a: "Example 3" is plain uncoloured text, consistent with a stale hand-written reference. Prop. 2.33 b prints the tilde over F•, matching the record.

**Arguments re-derived.** §2 (Φ, Ψ, naturality identity τ_{σu}∘σ = (σ|+id_∗)∘τ_u; Corollary 2.2 via (X·K)′ = K + X·K′); §3 a–c; §4 (fixed points and Burnside for b); §5 (spine decomposition, its inverse, cutting off the head, 0⁰ = 1 in Ex. 2.39 b, the n = 2 transposition fixing 0 vertebrates and 2 endofunctions); §6 a, b (counts n!(2^n−1) + n!2^n = n!(2^{n+1}−1) re-derived, |Oct[n]| from Oct(x) = C(2x) − C(x)); §7 (partition-by-equal-values map; orthogonality); §8 (Bell recurrence, harmonic sum, (2.25)); §9 (G•• = X·G′ + X²·G″ composed with H; C′ = L, C″ = L²; the octopus counts n!2^{n−1}, n!(n−1)2^{n−2} from x/(1−2x) and its square). No error found.

**Corrections.** One: the octopus variance formula was stated for n ≥ 2; it holds for n ≥ 1 (both sides 0 at n = 1). Not an error in a stated claim, a needlessly narrow range.

**Complements.** (1) The map of Ex. 2.40 b restricts to a natural isomorphism Oct• ≅ L₊·L(2X); 2.40 b is this plus L(2X) on both sides. (2) Pointing C(2X) ≅ Oct + C (cartesian-product record) gives Oct• + X·L ≅ 2X·L(2X) by opening the coloured cycle at the point: a second explicit route. (3) The open item's factorial moments checked at r = 3 for octopuses (C‴ = 2L³).

**Witness.** research/structural-operations/pointing-second-reading/witness.py: 249 858 checks, 0 failures, about 4 s. Sections A, B (both maps bijective, inverse for A, commuting with a transposition and an n-cycle, n ≤ 6), C (Prop. 2.33 c applied twice to trees, giving fix V = c₁² fix a, for all σ ∈ S_n, n ≤ 4; the n = 2 V/End₊ separation), D (octopus moments 1 ≤ n ≤ 7), E (Ex. 2.39 b, n ≤ 60), F (Stirling identities, n, m ≤ 12). The original witness re-runs green (92 748 checks). Mutation tests, run once: a label-sorting variant of A was rejected (552 failures at n ≤ 4); a variant of B colouring the opened cycle's head 1 was rejected (8 failures).

**Not done.** `bll-1998` remains unread; the virtual-species reading of Cor. 7.2 remains open.
