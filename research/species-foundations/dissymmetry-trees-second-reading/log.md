# Investigation log: second reading of the dissymmetry theorem for trees

Investigation `species-foundations--dissymmetry-trees-second-reading`. Append-only. Self-chosen under the routine preference for second readings and open questions in species foundations: [dissymmetry-trees](../../../library/laws/dissymmetry-trees.md) says "Nothing here has had a second reader", leaves three honest limits (unlabelled counts n = 9..12 from memory, exhaustive equivariance only n ≤ 5, source anchoring by chapter title only) and an open end (ii), whether the identity lifts to weighted or enriched trees. Its row (bll98-ch4 in frontier/surface.tsv) is among the thinnest.

## 2026-12-08 — frozen rule, before running anything

**Range.** The record as on master at 66ca297e, its statement and §§1–4, and the first witness (read only after this reader's witness has run). Source: `bll-2013` (SHA-256 8367784c…445b9, re-downloaded from the registry URL and hash-verified 2026-12-08), searched in full extracted text for "dissymm", "enrich", "Otter", "centre/center". `bll-1998` remains inaccessible.

**Reading rule.** A locator is *agreed* only if the item stands on the cited page (printed page = PDF leaf − 4); an argument is *agreed* only if re-derived here without contradiction. Each finding goes to findings.tsv as agreed / corrected / added / open.

**Questions.**
Q1. Is the centre bijection of §2 correct and natural? Naturality reduces to a finite check: Φ commutes with transport along σ and τ implies it commutes along στ, so commuting with the generators (1 2) and (1 2 … n) of S_n gives naturality for all of S_n. Check that exhaustively on all labelled trees for n ≤ 8 (n^{n−2} trees), not on samples.
Q2. Are the unlabelled counts 1,1,1,2,3,6,11,23,47,106,235,551 correct for n ≤ 12? Independent enumeration: free trees as centre-rooted canonical forms built from an exhaustive list of rooted canonical forms, compared with Otter's formula computed from the rooted-tree recurrence.
Q3 (open end ii). For a species R on one sort, an *R-enriched tree* on U is a tree t on U with, at each vertex v, an R-structure on the neighbourhood N(v). Claim to prove: the same centre map gives A_R + A_R^→ ≅ A_R^• + A_R^-, and cutting gives A_R^• ≅ X·R(B), A_R^- ≅ E₂(B), A_R^→ ≅ B², with B = X·R′(B); hence A_R = X·R(B) + E₂(B) − B² as virtual species. For R = E this is Otter (B = rooted trees). Weighted forms: any weight function of the enriched tree is carried unchanged, because Φ does not change the tree or its enrichment.

**Method (frozen).** witness.py, own code: labelled trees from Prüfer codes; centre by leaf stripping; Φ and Φ⁻¹ explicit; equivariance on generators for every tree n ≤ 8. Q3 checked (a) labelled, for R ∈ {E≤3, E≤4, C, L, leaf-weighted E (R_t = 1 + tX + E≥2)}, by summing Π_v |R[N(v)]| (with weights) over all labelled trees n ≤ 8 against n![xⁿ] of the formula computed by series iteration; (b) unlabelled, for R ∈ {E≤3, E≤4, C, leaf-weighted E}, by Burnside over Aut(t) for each free tree t, n ≤ 9 (fixed enrichments counted from the actual action of automorphisms on R-structures, not from cycle-index formulas), against the type series of the formula computed with explicit cycle indices Z_R, Z_{R′} (B̃(x) = x·Z_{R′}(B̃(x), B̃(x²), …)). (c) the three cutting isomorphisms separately, labelled, n ≤ 7, by counting each side.

**Decision rules.** (1) Naturality is claimed for n ≤ 8 only if every tree passes both generators; beyond that it rests on the proof. (2) A count agrees only if equal as exact integers (or exact polynomials in t). (3) Remembered OEIS values are oracles, not evidence. (4) Each witness section has a mutation that must be detected (centre computed wrongly for bicentral trees; E₂(B) replaced by B²/2; R′ replaced by R in B; Burnside dropping non-identity automorphisms).

**Budget.** One session; n ≤ 8 labelled, n ≤ 9 Burnside (extend to 10 only if cheap), series to n = 12; one integrated PR.

## 2026-12-08 — results against the frozen rule

**Source.** bll-2013 p. 3 (PDF leaf 7), extracted text, states A + E₂(A) = a + A² (A rooted trees, a trees), names it the dissymmetry theorem for trees, derives Otter's formula and 2(n−1)n^{n−2} = Σ C(n,k)k^{k−1}(n−k)^{n−k−1} from it, and cites Leroux [213] and Leroux–Miloudi [215]. No proof, no centre argument, and no tree chapter elsewhere in the manuscript ("dissymm" occurs once; "enrich" occurs only for Φ_R in Ex. 3.14 e and Γ_R in Ex. 3.30, and in bibliography titles). Recorded as the source anchor.

**Q1.** Re-derived; agreed. Witness A: Φ bijective, Φ⁻¹ correct and Φ commuting with (1 2) and (1 2 … n) on every labelled tree n ≤ 8 (262 144 trees at n = 8). Decision rule (1) met.

**Q2.** Agreed. Witness B enumerates rooted trees n ≤ 12 (1,1,2,4,9,20,48,115,286,719,1842,4766), reroots each at its centre, and gets 1,1,1,2,3,6,11,23,47,106,235,551 distinct free trees, equal to Otter's formula. Read afterwards: the first witness's docstring says its AHU enumeration covers n ≤ 12, but its code enumerates n ≤ 8 and compares n ≤ 12 with a remembered list; the record had stated this correctly. Its bicentral encoding concatenates two primitive balanced words without a separator, which is unambiguous by unique factorisation. First witness re-run green (160 542 checks).

**Q3 (open end ii).** Proved (record §5): the centre map lifts to R-enriched trees because it moves only the pointer, and cutting gives A_R^• ≅ X·R(B), A_R^- ≅ E₂(B), A_R^→ ≅ B², B = X·R′(B). Commutative weights invariant under transport are carried for free; weights through the enrichment are R_ρ. Witness C (labelled, n ≤ 8, with the three cutting isomorphisms separately for n ≤ 7) and witness D (unlabelled Burnside over Aut(t), n ≤ 9) agree with the formula for E, E_{≤3}, E_{≤4}, 1 + C, L and leaf-weighted E, exactly (polynomials in t). Not settled: noncommutative (ordered) weights and multisort trees.

**Method note.** The first full run took over 20 minutes and was stopped: summing weights tree by tree and, in D, applying automorphisms to every L- or C-structure on a degree-8 neighbourhood were the costs. Section C now aggregates labelled trees by degree sequence (same sum), and D caches each fixed-structure count by the cycle type of the permutation on the neighbourhood, still computed by applying a permutation of that type to every structure; transport makes the count a class function, so the cache changes no value. The decision rules were not changed.

**Mutations.** M1 bicentral tree centred at a vertex; M2 E₂(B) replaced by B²/2; M3 R′ replaced by R in B; M4 Burnside over the identity only: each detected.

**Transcript (witness-output.txt, about 2 minutes).** 280 657 checks, 0 failures.

**Not done.** bll-1998 ch. 4 itself; connected graphs, blocks and cacti dissymmetry; noncommutative weights; multisort enriched trees; the Leroux–Miloudi paper.
