# Investigation log: block decomposition of connected graphs as a species construction

Investigation `construction-discovery--graph-blocks`, run 20261208T123330Z-308e2c. Append-only. Draws on (provenance only, pinned at 7970956): library/laws/dissymmetry-trees.md (centre argument), library/laws/substitution-exercises.md (Example 2.20, connected parts by logarithm).

## 2026-12-08 — frozen rule

Written before any proof, record or witness.

**Question.** `bll-2013` §0.1 (p. 2) names "the decomposition of graphs into 2-connected components" (Norman, Robinson) as the inspiration of the dissymmetry theorem but gives no statement; `bll-1998` §4.2 ("connected graphs and blocks", by its printed contents) is not freely readable. Build the decomposition as a species construction from the 2013 definitions: (1) for an arbitrary species B with B[U] = ∅ for |U| ≤ 1, the species T_B of B-block trees, with explicit natural isomorphisms T_B• ≅ X·E(B′(T_B•)) and T_B + T_B•·B′(T_B•) ≅ T_B• + B(T_B•); (2) for B a subspecies of connected graphs on ≥ 2 vertices, the exact condition on B under which the union map T_B → graphs is injective, and under which it is an isomorphism onto connected graphs, with an explicit counterexample otherwise; (3) recovery of B from T_B (and the failure of recovery from T_B• alone), computed for blocks at cycle-index level.

**Hypotheses fixed in advance.** Species in the sense of `bll-2013` Definition 1.3; product, substitution, derivative, pointing as in `bll-2013` ch. 2 (Def. 2.14 p. 37 needs G[∅] = ∅); graphs simple, undirected, on finite label sets; a *block* is a connected graph on ≥ 2 vertices without a cut vertex (K₂ included). Virtual species and compositional inverses only at the level of cycle-index series unless the record proves more.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9), extracted text with pdftotext -layout; every new locator checked in that text. `bll-1998`: body not available; anything it states is `unknown`. Outside works (Robinson, Norman, Harary, OEIS) are not admitted and nothing rests on them.

**Accuracy rule.** Source-stated only with a checked locator; independently proved only with the complete argument written in the record; computational evidence only for what witness.py checks, with its range printed; a finite check never upgrades a general claim.

**Decision rules for computation.** (i) The union-map criterion is predicted from the proof *before* the run for each test class B, and the witness compares prediction with exhaustive computation for n ≤ 6. (ii) Z_Blk obtained by inversion from Z_C must equal the brute-force cycle index of blocks coefficient by coefficient up to the frozen degree; any disagreement is a failure, not a tuning target. (iii) Each named mutation must be detected.

**Budget.** One working session (about three hours), witness runtime ≤ 10 minutes; explicit maps for n ≤ 5 (6 where cheap), cycle indices to degree 7. Anything not settled is recorded as open.

## Exploration and attempts

1. Plan (before computing). Abstract block trees for any species B vanishing on sets of size ≤ 1, so that the recursion and the dissymmetry are statements about one tree (the element–block incidence tree) and graphs enter only through the union map. Observation that fixed the dissymmetry: every leaf of the incidence tree is an element, so the diameter is even and the centre is a single node; no edge-centred case, unlike the tree record. Predictions frozen here for §B of the witness: union injective iff B ⊆ Blk; onto connected graphs iff Blk ⊆ B; image C_B when B ⊆ Blk. Test classes: Blk, K₂, complete, polygons+K₂, odd-order blocks (predicted injective, not onto); P₃, Blk+P₃, all connected (predicted not injective; the last two onto). Two-copy construction predicted to give the first failure for P₃ at n = 5.
2. First run (4 min): 1 536 840 checks, 1 failure: the check ∂Z_B/∂p₁ = Z_{B′} compared series truncated at degree 7, where the derivative of the degree-7 part lands in degree 6 but Z_{B′} is cut at 7. A witness bug, not a mathematical failure (Z_Blk itself agreed with brute force in every degree ≤ 7). Fixed by comparing degrees ≤ 6. Added two checks to §D after seeing the type counts of oriented and 2-coloured trees agree in odd degree: the difference is (Z_{X²} − Z_{2E₂})∘Z_{T•} = −Z_{T•}(p₂, p₄, …).
3. Record written after the first run; one correction while writing: the reason both inner species are empty on ∅ in Theorem 8 is B′[∅] = B[{∗}] = ∅, not T•[∅] = ∅.

## Results against the frozen rule

**Outcome.** Record library/laws/graph-blocks.md: Theorems 1, 3, 6, 7, 8, Proposition 2 and Lemmas 0, 3, 4, 5 independently proved; §5 computational evidence. Final run: 1 536 848 checks, 0 failures, about 4 minutes (witness-output.txt).

**Decision rule (i).** All eight graph classes matched the frozen prediction on injectivity, image and surjectivity, n ≤ 6 (n ≤ 5 for three classes). First failures: P₃ at n = 5 (as predicted by the two-copy bound 2·3 − 1), Blk + P₃ and connected at n = 3 (P₃ is both a member and a union of two K₂; not predicted in advance as a size, consistent with the criterion).
**Decision rule (ii).** Z_Blk by inversion equals brute force coefficient by coefficient in every degree ≤ 7.
**Decision rule (iii).** Mutations M1–M6 all detected.

**Not settled.** A species-level (virtual) form of §5; weighted and 3-connected refinements; whether bll-1998 §4.2 states any of this (body unread).

## 2026-12-08 — concurrent integration found at the merge gate

4. While PR #144's checks ran, origin/master gained two records derived concurrently by other participants of the same swarm run: library/laws/block-dissymmetry.md (#140, graph classes of blocks, root decomposition, dissymmetry, cycle-index inversion with its two kernels, checks to degree 6) and library/laws/block-decomposition.md (#143, arbitrary block species, the same two isomorphisms, connected graphs as assemblies, instances). Both contain this investigation's Theorems 1, 3, 6 and Corollary 3.1 (first draft numbering), and both use the observation that the incidence tree's centre is a single node. All three derivations agree on every shared statement and count (trees, E_{≥2}/complete, cacti, B_G). Decision: rebase and rewrite graph-blocks.md as a complement. It cites those records for the shared theorems and keeps only what neither contains: the exact union criterion with the two-copy collision (Theorem 2), the species-level determination of B by K_B and the X²/2E₂ example (Theorem 3; block-decomposition §8 left the transfer unchecked, and block-dissymmetry stated it only at cycle-index level for graph classes), and the degree-7 check of Z_Blk (block-dissymmetry listed degree 7 as next). The witness is unchanged; its re-checks of the shared statements are reported as a further computation, not a review.
