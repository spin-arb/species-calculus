# functorial-types: isomorphism types of functorial composites F □ G, counted, ranked at a fixed permutation and sampled uniformly

Investigation `computational-realisation--functorial-types`, mechanism `functorial-composition:type-realisation`. Append-only.

## Frozen before substantive work (2026-12-08, 03:15Z)

**Question.** Four realisation records leave functorial composition untreated: [fixed-structures](../../../library/realisations/fixed-structures.md) §5 ("Fix(F□G)[σ] = Fix F[G[σ]], which needs the cycle type of G[σ] on G[U], computable but not realised here"), [polya-sampling](../../../library/realisations/polya-sampling.md) §7, [type-generation](../../../library/realisations/type-generation.md) §4 ("a rule through ρ_G(Aut) is a candidate, not attempted") and [type-ranking](../../../library/realisations/type-ranking.md) §6. Can the library's species expressions be closed under □ for (a) labelled counting, enumeration, transport and a natural labelled ranking; (b) fix (F□G)[λ] for every cycle type λ, hence Z_{F□G} and the type counts; (c) a natural ranking of Fix (F□G)[σ] for a given σ; (d) exactly uniform random isomorphism types of F□G (graphs, digraphs, relations, hypergraphs and nested composites included); and at what cost?

**Plan.** (b) by the source's own route (Prop. 2.42: the cycle type of G[σ] from fix G[σ^d] by Möbius inversion) on top of fixrank.fix_count, which already handles every other operation, so □ nests inside and outside the other operations; (c) by listing G[U] in G's natural labelled rank order, computing the permutation G[σ] of that list, and ranking Fix F at it with fixrank's natural ranking on the label tuple G[U]; (d) by fixed-structures Theorem 3.1, which holds for any species, applied unchanged. No partition-free sampler is attempted: the type series of F□G is not a function of type series (functorial-composition §§4–5), so the λ-sum stays.

**Sources.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, re-fetched from the registry URL and hash-verified 2026-12-08), read in extracted text, with p. 58 (printed) image-checked for (2.31): Def. 2.40 (p. 55), Example 2.41 (pp. 55–56: G = ℘□℘^[2] = (E·E)□(E₂·E), (2.27)), the remark on E^• as neutral element (p. 56), Prop. 2.42 and (2.28)–(2.30) (pp. 56–57), Def. 2.43, Prop. 2.44 (p. 57), Example 2.45 (p. 57), Prop. 2.46, Example 2.47 with (2.31)–(2.34) (p. 58), Lemma 2.48 (p. 59). `bll-1998` is not accessible to this participant: whether it samples or ranks types of functorial composites is `unknown`. Uniform random unlabelled graphs by Burnside sampling (Dixon–Wilf; Wormald) is related literature neither admitted nor read here; this record claims no priority for the graph case.

**Frozen accuracy and completeness rule.** Zoo: at least 12 composites including ℘□℘^[2] (graphs), ℘□(E^•×E^•) (digraphs), ℘□(E^•)^{×3} (ternary relations), ℘□℘ (hypergraphs), F□E^• and E^•□F (neutral element), C□℘^[2], S□X·E, L□℘^[2], E₂□℘, a composite nested inside another operation (E(℘□℘^[2]) is not admissible since (℘□℘^[2])[∅] ≠ ∅; use X·(℘□℘^[2]) and (℘□℘^[2])′ and ℘□(℘□℘^[2]) at small n), and an inner species that is itself recursive or a substitution (℘□A, A rooted trees; ℘□E₂(X·E)).
- (F1) fix counts: fix (F□G)[λ] equals the brute-force number of σ-fixed structures of F[G[n]] (definitional enumeration, transport along G[σ]) for every λ ⊢ n up to the brute-force limit (|F[G[n]]| ≤ 70 000);
- (F2) ranking: fix_unrank at every r < fix count is injective, lands in Fix, and is natural: transporting along two random relabellings τ onto foreign labels equals ranking at (τU, τστ⁻¹);
- (F3) source formulas: the cycle type of G[σ] from (2.28) equals the directly computed cycle type of G[σ] on the enumerated G[n] for every λ ⊢ n, n ≤ 7 where enumerable, for every inner species of the zoo; (2.31), (2.32), (2.33) (m = 3) and Lemma 2.48 (2.35), (2.36) equal it/each other for every λ ⊢ n, n ≤ 12;
- (F4) uniform types: for each zoo species and each n up to the limit, every brute-force S_n-orbit of F[G[n]] receives exactly n! of the n!·t_n values of R under type_unrank;
- (F5) independent counts: type totals of graphs, digraphs and ternary relations from the realisation equal an independently written Burnside count from (2.31)–(2.33) to n = 16 (graphs), 12, 8;
- (F6) at least five deliberately wrong rules (Möbius dropped, G[U] listed by label instead of rank, λ weighted without n!/z_λ, the natural order of G[U] replaced by a label sort, fixed points of G[σ] used as its cycle count), each detected by F1, F2 or F4;
- (F7) scale (observation): preprocessing and per-sample times for unlabelled graphs at n = 10, 20, 30 and hypergraphs at n = 5, 6.
Finite checks are evidence; the proofs establish. A failure is recorded, not retried unchanged.

**Budget.** About 2 hours of session time; witness under 5 minutes.

## Attempts
