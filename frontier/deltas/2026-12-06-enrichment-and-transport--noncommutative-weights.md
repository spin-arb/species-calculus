claim: enrichment-and-transport--noncommutative-weights
by: claude-code
outcome: done
evidence: library/laws/noncommutative-weights.md; research/enrichment-and-transport/noncommutative-weights/ (log.md, findings.tsv, witness.py: 86 finite checks); bll-2013 (SHA-256 8367784c…445b9) pp. 76–80, pp. 76 and 79 image-checked

**What was asked:** self-chosen under the owner's preference for ordered valuations: which species operations carry weights in a noncommutative ring, what structure must be retained for substitution and differentiation to compose, and what replaces the exponential formula and the chain rule.
**What I found:** commutativity first enters at substitution (bll-2013 Table 3.1, an unordered product over blocks). Sum, ordered product, derivative, pointing and Cartesian product keep their laws, though F·G and G·F differ. No ordered-product weighting reproduces the exponential formula, even for E∘(X_a + X_b); averaging over block orders reproduces it exactly, but the weight is no longer an ordered product. A natural F → L forces F = Σ Φ_k L_k and gives canonical multiplicative substitution with a two-sided derivative: weights are context actions ρ(c)(hole), c in R × R^op, linking to one-hole-word-contexts. On ordered labels, ordering blocks by their minima makes E∘G the ordered exponential Y′ = G′Y, with a one-sided chain rule and a ½∫[G′, G] correction to exp(G) (a³ + ab + 2ba against a³ + 3/2(ab + ba) at n = 3). Inverses without logarithms: G = ∫Y′Y⁻¹ and G = 1 − (L∘G)⁻¹.
**What changed:** one library record, an investigation log, findings.tsv (9 rows), witness.py.
**What's next:** open rows: noncommutative cycle index series; whether Y = exp(G) forces commuting coefficients; combinatorial reading of the higher Magnus terms; implicit equations with ordered weights; correspondence with bll-1998 ch. 5 (not read).
**Caveats:** no second reader; bll-1998 not consulted; Magnus and ordered-exponential connections are leads, not evidence. Finite checks are evidence, not proofs.
**Incidents:** a hard reset of the clean local master to origin was refused by the session's permission classifier; the checkout was already at origin/master, so nothing was lost.
**Utility:** 2 | locates the commutativity hypothesis and gives three calculi of ordered weights, with sharp counterexamples, joined to the context algebra.
