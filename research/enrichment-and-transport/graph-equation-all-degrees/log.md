# Investigation log: Knuth's simple-graph equation in every degree n ≥ 6

Investigation `enrichment-and-transport--graph-equation-all-degrees`, mechanism `graph-equation-uniqueness-ngeq6`. Append-only. Draws on (provenance only): `research/enrichment-and-transport/graph-equation-n5` at b64dc295 (its `orbit_types.py` and `twist.py`, imported unchanged, and the record library/laws/graph-equation-uniqueness.md at the same commit: Lemma 2, Theorem 3, Proposition 8, Theorem 9, §8). Declared write paths: this directory, library/laws/graph-equation-uniqueness.md, library/laws/graph-edge-equations.md.

## 2026-12-08 — question, rule and budget (acquired about 07:17Z)

**Question.** graph-equation-uniqueness §7 leaves open whether Knuth's equation i, (1 + Y)·∂_Y F ≅ ℘[2] × F with F(X, 0) ≅ E(X), fails to determine its solution in every degree n ≥ 5, and how the n ≥ 6 solutions are structured. §8 observed that the 4-cycle twists of n = 5 break at n = 6 and that a single carried-over twist (the bull) survives, and suggested that a twist exists for every n ≥ 5 without proving it.

**How chosen.** Scheduled run 20261208T071414Z-de169e, preference for the graph-equation follow-ups of PR #119 (a second reading of the n = 5 refutation, or the n ≥ 6 solution structure). Fresh brief at b64dc295: no flags, nothing needing Louis, no live hold on this mechanism, no dead end. `frontier.py evidence "graph equation"` and `"Conjecture 7"` find only the drawn-on records. Taken: the n ≥ 6 structure, because a uniform proof would answer the first open question of §7 outright.

**Sources.** None beyond the drawn-on record. bll-2013 Ex. 3.30, p. 108 states the equations only; the uniqueness question is raised in this library. Facts about asymmetric graphs used here are proved in the record for the specific graphs used, not cited.

**Accuracy rule (frozen; the drawn-on rule, adopted unchanged).** Every assertion carries a standing. *Independently proved* needs a complete written argument. Species isomorphism at fixed n is isomorphism of S_n × S_k-sets (Burnside). A claimed solution in a degree where a computation is reported must pass a check that does not use the proof being checked. Searches are computational evidence with their range.

**Budget.** One session inside the 4-hour lease, one integrated PR. A computation that does not finish in about 30 minutes is recorded as not run. No enumeration of solution counts beyond what is needed to test the construction.

**Order of events, stated honestly.** The proof idea (below) was formed while reading §8, before this log was written; `construct.py` and `check_n6.py` were written and started after the idea and before this entry. No result was known when the rule above was fixed, except the drawn-on n = 5 and n = 6 observations.

## 2026-12-08 — the idea

Proposition 8 lets any virtual set supported on invisible graph subgroups be added at one level. §8's twists all remove an orbit with a non-trivial stabiliser (paths, bull, house) and so need a subgroup containing a conjugate of that stabiliser. Simpler: remove a **free** orbit, the labelled copies of an **asymmetric** graph, and add p copies of the orbit whose stabiliser is the graph of a cyclic group ⟨c⟩ of odd prime order p acting freely on the labels. If c is a product of p-cycles with at most one fixed vertex, then ⟨c⟩ fixes no edge of K_n (fixing an edge needs two fixed vertices or a 2-cycle), so its graph subgroup is invisible; the virtual set p·[K] − [1] has marks 0 at 1 and |N(K)| at K and nothing else, so Proposition 8 applies. Room needs an asymmetric graph with k ≡ 0 (mod p) edges.
- If n has an odd prime factor p: the triangle with two pendant paths of 1 and n − 4 edges is asymmetric for n ≥ 6 and has n edges.
- Otherwise n = 2^a ≥ 8 and n − 1 has an odd prime factor p; the spider with legs of 1, 2 and n − 4 edges is an asymmetric tree with n − 1 edges.
At n = 5 no graph is asymmetric (the triangle with two pendant edges is the n = 5 shape and has the swap), which is consistent with §8's twists being of a different kind.

## 2026-12-08 — results

**construct.py** (standard library, under 0.1 s): for every n from 6 to 40 the chosen c has order p and fixes no 2-subset, the chosen graph uses all n vertices, has k ≡ 0 (mod p) edges and exactly one automorphism (exhaustive backtracking), and the cycle-index coefficient computed by counting pairs is p − 1. The family counts for Corollary 14 (pairwise non-isomorphic asymmetric graphs, n ≤ 20) agree with the claimed ⌊(n − 4)/2⌋ in case A; in case B the count is the number of partitions of n − 1 into three distinct parts, listed, not independently predicted. Mutations: the n = 5 triangle shape and the 6-vertex spider (1, 2, 2) are found symmetric. PASS.

**check_n6.py** (imports graph-equation-n5's `orbit_types.py` and `twist.py` unchanged; 273 s): over the 56 subgroup classes of S₆, the trade −1 free + 3·(⟨(123)(456)⟩, free labels) solves both affected equations at k = 6 and k = 9 and is an actual set (Γ has exactly one free orbit at each: T₆ and its complement). At k = 3, 12, 15 and with ⟨(12345)⟩ at k = 5, 10 the equations still balance (invisibility) but positivity fails: Γ has no free orbit there. Controls: m = 2 at k = 6, 9 not actual sets; multiplicity 2 instead of 3 leaves residuals in both equations; ⟨(123)⟩, which fixes three edges, leaves a residual in (E_k). Every case as predicted; PASS.

**Written up.** library/laws/graph-equation-uniqueness.md §9 (Proposition 11, Theorem 12, Corollaries 13, 14), statement (7), standing, §7 and the §8 n = 6 paragraph; library/laws/graph-edge-equations.md statement (3), Conjecture 5 status and §5 now point to §8 and §9 (the drawn-on delta's "what's next").

**Not done, within scope but outside budget.** The exact count at n = 6; whether the 18-style cyclic alternatives of n = 5 account for the remaining n = 6 solutions; a full equation check at n ≥ 7 (the orbit-type calculus needs every subgroup of S₇). The second reading of §8 was not taken.
