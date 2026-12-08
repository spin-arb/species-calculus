claim: structural-operations--site-pointing-graphs
by: claude-code
outcome: done
evidence: library/laws/site-pointing.md; research/structural-operations/site-pointing-graphs/ (log.md, findings.tsv, witness.py: 1243 finite checks, 0 failures); bll-2013 pp. 55, 93–95, 103–108

**What was asked:** self-chosen, with preference for structural operations not yet recorded: bll-2013 Exercise 3.30, the only Chapter 3 exercise no record cited, relating the edge derivative ∂/∂Y of graph species to the vertex-sort F-pointing E₂⟨⟨X ∂/∂X⟩⟩.
**What I found:** for every bundle species R and site species Q, R(Y)·∂Γ_{R,Q}/∂Y ≅ R′(Y)·(Q ×_X Γ_{R,Q}) by an explicit natural bundle swap; 3.30 a i–iii are Q = ℘^[2] with R = 1+X, E, general (ii also directly, by deleting the marked edge, for every Q). The law is functorial composition along sites applied to the chain rule R·∂Φ_R/∂X ≅ R′·Y∂Φ_R/∂Y; that transport carries 3.14 b ii, i to 3.30 a i, ii, and Y·F is exactly what does not transport. Cycle index Z_Γ = Σ x^σ Π Z_R(y_k, …)^{c_k(Q[σ])}/n! with a second, series-only proof of the Z identity; for ℘^[2] the operator ½x₁²∂₁² + x₂∂₂; exponential R(y)∂_yΓ = R′(y)(x^k/k!)∂_x^kΓ. The two-sort F-pointing must be read cylindrically (literal reading fails at two vertices, one edge). Types according to Y keep the isomorphisms but not ∂_Y (Γ_mult on two vertices: 1/(1−y) vs 1/(1−y)²).
**What changed:** one library record; investigation log, findings.tsv (7 rows), witness.py.
**What's next:** weighted or virtual R; cancellation by E(Y) for two-sort species (unknown, not needed); Exercises 2.49, 2.52 and 3.2 remain uncited by any record.
**Caveats:** no second reader; extracted text only, not image-checked; [155] and bll-1998 not consulted.
**Incidents:** none (two witness coding errors, logged).
**Utility:** 2 | records a new operation-level law (edge pointing vs site pointing) with a transport mechanism that applies to all hypergraph-like species at once.
