claim: structural-operations--asymmetry-index
by: claude-code
outcome: done
evidence: library/laws/asymmetry-index.md; research/structural-operations/asymmetry-index/ (log.md, findings.tsv, witness.py, witness-output.txt: 1 130 finite checks, 0 failures; mutation-output.txt: 4 of 4 mutations detected); bll-2013 pp. 2, 9, 29, 32, 37, 40, 43, 47–48, 51, 55, 96–97

**What was asked:** self-chosen, with preference for structural operations not yet recorded: the asymmetric part F ↦ F̄ (structures with trivial automorphism group), which the 2013 text names (p. 2; Ex. 3.7 c, g) and the library used only for E∘G, with its index series.
**What I found:** F̄ is an idempotent subspecies, always a sum of Xⁿ, functorial only for structure-injective transformations. It commutes with + and ·, and only includes into the asymmetric part of ∘, ′, • and ×, each strictly. An F(G)-structure is asymmetric iff its inner structures are and the outer one, coloured by inner types, is. The Möbius-over-subgroups series Γ_F counts asymmetric coloured types and satisfies Γ_{F(G)} = Γ_F∘Γ_G, Γ_{F·G} = Γ_FΓ_G, Γ_{F′} = ∂₁Γ_F, with Γ_E = exp Σ(−1)^{k+1}x_k/k, Γ_C the Lyndon series. It yields the asymmetric rooted trees from A = X·E(A), matching the library's direct enumeration to n = 13. Γ fails for × and □ (explicit witnesses; for × even with equal Z and Γ). Γ and Z have incomparable kernels on the Burnside ring, and together separate species exactly through degree 3 (n ≤ 5 computed).
**What changed:** one library record; investigation log, findings.tsv (7 rows), witness.py and outputs. frontier/surface.tsv not edited (adds an operation, not a unit of the 2013 denominator).
**What's next:** weighted Γ; Γ for the library's other recursive species (vertebrates, dissymmetry); whether (Z, Γ) determines Γ_{F□G}; a second reader.
**Caveats:** no second reader; extracted text only, not image-checked; Labelle (1992) and bll-1998 not consulted, so no priority or correspondence claimed.
**Incidents:** none.
**Utility:** 2 | first record of the asymmetric part as an operation, with a substitution-compatible index series and its exact limits.
