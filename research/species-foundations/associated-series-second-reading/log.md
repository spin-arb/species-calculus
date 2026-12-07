# Second reading of library/laws/associated-series.md (investigation species-foundations--associated-series-second-reading)

**Question.** Is each assertion of the associated-series record (bll-2013 §1.2, pp. 13–22) correct, correctly located and correctly standed? Fix what is not, then close what the record leaves open within the same range.

**Source and pin.** `bll-2013`, re-fetched 2026-12-07 from the registered URL, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 (matches the registry). Text via `pdftotext -layout` (ignored `sources/cache/`); leaves 14–15, 17–26 and 61 read in text; leaves 19, 20, 21, 22 rendered with `pdftoppm` and read as images, with crops of Figures 1.9, 1.10 and four nodes of Figure 1.11 at 300–400 dpi. Printed page = leaf − 4. Nothing transcribed beyond labels, numbers and formula shapes needed to state agreement. The record under reading: origin/master cc16e5166d6b2a21d6ae99636c3a0b37e88a33c7:library/laws/associated-series.md.

**Frozen rule (set before reading).** For every assertion: *agreed* if I re-derive it from the source definitions without consulting the record's argument first, and the locator names the page on which the cited item begins; *corrected* if the mathematics holds but the wording or locator does not; *refuted* if a counterexample or failed derivation exists. A finite check is evidence, never a proof of a general law. The author's witness is not read before my own is written. Budget: one session, the record's page range plus the pages its locators name.

**Method.** (1) Read pp. 13–22 in text, then image-read pp. 15–18. (2) Re-derived §§1–5 by hand (below). (3) Wrote `witness.py` from scratch: species are explicit Python objects with literal transport; fixed points counted over all of S_n; closed cycle-index forms compared as exact truncated multivariate series to weight 7; the fundamental transformation implemented from the source's description, not the record's. Eight mutations (one per fix formula) each produce failures. Result: 29 880 checks, 0 failures, about 7 s.

**Re-derivations (agreed).**
- §1: Def. 1.10's "σ_k = 0 if k ≥ n" is false at k = n (an n-cycle); image-confirmed on p. 16. Agreed.
- §2 table: each row re-derived. C: centraliser of an n-cycle is the cyclic group it generates, so σ is a power of c, of type d^j; double counting pairs gives φ(d) d^{j−1}(j−1)!. Checked at n = 4, σ = (12)(34): two 4-cycles square to it. Inv: pairing k-cycles (k ways each), self-maps on a k-cycle are the identity or (k even) the half-turn; the generating function step j![y^j] exp(t_k y + k y²/2) checked by expansion. End, G, D: orbit counting on points, 2-subsets, ordered pairs; ⌊k/2⌋ orbits of 2-subsets within a k-cycle; gcd(i, j) orbits on A × B. Agreed.
- §3: Z_ε = x₁ Z_E via m₁/z_m = 1/z_{m−e₁}; Z_℘ = Z_E²; C~ = x/(1 − x) via Σ_{d|n} φ(d) = n; Inv~ = 1/((1 − x)(1 − x²)) since Σ t_k x^k/k + Σ x^{2k}/(2k) = log 1/(1−x) + log 1/(1−x²). Agreed; Inv(x) = exp(x + x²/2) is not stated in the source (p. 15 defers Inv). Agreed.
- §4: F ≡ G ⇔ F(x) = G(x), stated p. 20; the choice remark is the record's own and correct. Agreed.
- §5: the source's own instance gives (5,9,7)(3,8)(1,4,6,2), written in standard form as the record says. Kept arcs: n − 1 list arcs minus the k − 1 that enter a later left-to-right minimum = n − k. The obstruction argument needs some λ with α(λ) = id, which bijectivity supplies. Agreed.
- §6: 2 + 6 + 18 = 26 involutions on five points. Agreed.

**Corrections made in the record.**
1. D's locator: Example 2.45 (Directed graphs: D = ℘ □ (E^• × E^•)) is on p. 57 (leaf 61), not p. 58.
2. Example 1.12 begins on p. 17; only its formulas (1.13) are on p. 18.
3. The species list is pp. 10–11, not p. 10: E, ε, X, 1, 0 are defined in §1.1.3 on p. 11.
4. Notation: the source names the fundamental transformation ϕ_U, the same letter as Example 1.18; the record's ψ is its own label, now said. Example 1.9 writes the species of elements as ∈ (Example 1.7 and (1.13) write ε); now noted.

**Open item closed.** The record's §7 said the figures were not image-read. Figures 1.9–1.11 are now read (record §6): 1.9 agrees with its caption; 1.10 is (a b)(c d e) up to orientation; 1.11 has orbit lengths 6, 6, 6, 3, 3, 1, 1 with fixed involutions id and (a b), and one 3-orbit's labels read as (a b) times each matching of {c, d, e}. The witness reproduces exactly these orbit lengths and fixed involutions for σ = (a b)(c d e).

**Not done.** The other 21 involutions of Figure 1.11 were not read label by label. `bll-1998` not read. Z_Par stays for chapter 2 (substitution). The author's witness was re-run, not audited.
