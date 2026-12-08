# Investigation log: does Knuth's simple-graph equation determine its solution?

Investigation `enrichment-and-transport--graph-equation-uniqueness`, mechanism `graph-edge-equations:conjecture-5`. Append-only. Draws on (provenance only): `structural-identities--graph-edge-equations` at d8252013 (library/laws/graph-edge-equations.md, its Proposition 4 and Conjecture 5, and its witness §C). Declared write paths: this directory, library/laws/graph-equation-uniqueness.md (new) and library/laws/graph-edge-equations.md (status of Conjecture 5 only).

## 2026-12-08 — question, rule and budget (declared at acquisition, about 02:45Z)

**Question.** graph-edge-equations Conjecture 5: for every species Q, is Γ_{1+Y,Q} (functions V → Q[U] with fibres of size at most one, i.e. injections) the only two-sort species F with (1 + Y)·∂_Y F ≅ Q × F and F(X, 0) ≅ E(X)? Prove or refute in general; if refuted, find the obstruction, a usable criterion, and the status for Knuth's case Q = ℘[2] at the smallest open n.

**How chosen.** Launch preference: enrichment and transport. Fresh brief at 61b2d7c: the CODE RED item (PR #92) is held by its owner and listed as not independently takeable; every bll-2013 ch. 3 unit is cited and the bll-1998 rows have no freely available copy. Conjecture 5 is the newest open question of the ch. 3 row (Ex. 3.30, the edge-sort transport of graphs), named as "what's next" in the graph-edge-equations delta. `frontier.py evidence uniqueness` found no attempt on it and no dead end.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9), Ex. 3.30, p. 108, only through the drawn-on record; the source states the equations and asks nothing about uniqueness, so everything here answers a question raised in this library. `bll-1998` and Janson–Knuth–Łuczak–Pittel are not read: *unknown*.

**Accuracy rule (frozen).** Every assertion carries a standing. Species isomorphism at fixed n means isomorphism of S_n × S_k-sets, equivalently equal marks at every subgroup (Burnside). *Independently proved* needs a complete written argument. A counterexample must be an explicit species whose two sides are checked isomorphic by marks at every subgroup of S_n × S_k at every level k, by a computation independent of the theory that predicted it. Search results are computational evidence with their range.

**Witness design (frozen before running).** `witness.py`, standard library only, written without importing the drawn-on witness. (A) Concrete counterexample: explicit sets for F_{n,k}, every subgroup of S_n × S_k enumerated by closure, fixed points counted directly on the two sides of the equation at every level k ≤ q + 1, and F ≇ Γ at the changed level. (B) A search over S_n × S_k-sets with free S_k-action (freeness is forced, graph-edge-equations Proposition 4 b), organised by orbit type (H ≤ G, H-set A of size k), with marks computed from double cosets, not from the theory's chain formulas; it must reproduce the drawn-on search's unique solutions (℘[2] n ≤ 3, X·E n ≤ 3, ℘ n = 2, E) and then count solutions for the new cases. (C) The theory's predictions (the cyclic-prime count) compared with (B). (D) Mutations that must be detected: a wrong fixed-point term (fix_V omitted), a non-isomorphism in (A), a wrong prime count.

**Budget.** One working session inside the 6-hour lease, one integrated PR. A search case that does not finish within about 10 minutes is recorded as not run.

## 2026-12-08 — results (about 03:40Z)

**Method.** witness.py to the frozen design. Changes before the final run: (1) the search first indexed the plus-one map on the wrong level (a KeyError, no wrong verdict); (2) the first version of the cyclic count enumerated δ_r only for r ≤ m; the theorem as proved ranges over r ≤ ⌊q/p⌋, so the count was rewritten before the final run, with identical results in every case; (3) a two-colour mutation that only compared sizes arithmetically was replaced by a same-size replacement with trivial vertex action, which the equation check of §A rejects. An exploratory run of the search for Q = 2X³ at n = 3 (q = 12) ran for several minutes without finishing and was stopped; that case is not in the witness. Final run: 1 530 checks, 0 failures, 3/3 mutations, about 30 s (witness-output.txt).

**Findings.** Conjecture 5 is false in general. The structure theorem (solutions ↔ fixed-point-free marks), the complete answer for prime cyclic symmetry (unique iff at most one free orbit), hence for degrees ≤ 2, and the induction principle explain every non-unique case found: digraphs with loops and 2X² at n = 2 (4 solutions), L·L (64), simple digraphs at n = 3 (36). Knuth's ℘[2] is unique for n ≤ 4 by search; restated as Conjecture 7. Record: library/laws/graph-equation-uniqueness.md; findings.tsv; graph-edge-equations.md now marks Conjecture 5 refuted for general Q.

**Not done.** ℘[2] for n ≥ 5; a criterion for general S_n; the R ∈ {L, C, S} and multigraph analogues. Listed in the record's §7.

**Budget.** Within the frozen bound (one session, one PR).
