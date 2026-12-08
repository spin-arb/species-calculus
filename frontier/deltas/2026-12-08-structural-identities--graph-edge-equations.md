claim: structural-identities--graph-edge-equations
by: claude-code
outcome: done
evidence: library/laws/graph-edge-equations.md; research/structural-identities/graph-edge-equations/ (witness.py, 390 236 checks, 0 failures, 4/4 mutations)

**What was asked:** bll-2013 Ex. 3.30 (Knuth's graph equations) with explicit isomorphisms and series, and whether the equations characterise the graph species.
**What I found:** the law and the series were already proved, in the same generality, by library/laws/site-pointing.md (merged shortly before this acquisition; my coverage search missed it). My independent implementation re-checks its Theorem 1, Proposition 5 and Corollary 6 and agrees. New here is the uniqueness question with F(X, 0) = E(X). The multigraph equation ∂F/∂Y ≅ E₂⟨⟨X∂/∂X⟩⟩F does not determine Γmult: Σ_k ℘[2]^{×k}(X)E_k(Y), with edges that carry labels but are ignored by symmetries, also solves it and differs from n = 3 on. The graph equation forces the sizes, a free action of edge relabellings and the top component Inj([q], Q[n]), and an exhaustive Burnside search found Γ the only solution in every case tried. Full uniqueness is conjectured.
**What changed:** new record library/laws/graph-edge-equations.md and its investigation directory; frontier/surface.tsv ch3 row (one clause added after the site-pointing citation).
**What's next:** prove or refute the uniqueness conjecture (open marks: subgroups with 0 ≤ fix_Q − fix_V < q − k); the full solution set of the multigraph equation; R ∈ {L, C, S}. site-pointing.md could link to the uniqueness section (its owner's path, not edited here).
**Caveats:** search range small (groups of order up to about 800); bll-1998 and Janson–Knuth–Łuczak–Pittel not read. No second reader.
**Incidents:** none (a duplicated derivation caused by a truncated evidence search; recorded in the log, no incident class applies)
**Utility:** 2 | answers a question the source does not ask, with a clean counterexample for multigraphs and a sharp conjecture for graphs.
