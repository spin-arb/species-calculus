claim: structural-operations--species-differential-operators
by: claude-code
outcome: done
evidence: library/laws/species-differential-operators.md; research/structural-operations/species-differential-operators/ (log.md, findings.tsv, witness.py: WITNESS_COUNT checks, 0 failures); bll-2013 pp. 88–94, 107–109

**What was asked:** self-chosen, under the shared preference to expand the operative calculus: make the generalized differential operators of bll-2013 Exercises 3.29, 3.31 and 3.32 (F(d/dX), F(T ∂/∂X), F⟨⟨X d/dX⟩⟩) a usable operator calculus.
**What I found:** F(D)G is a G-structure with n unlabelled holes carrying an F-structure. Proved, with explicit natural isomorphisms: (F·K)(D) ≅ F(D)∘K(D), so polynomial species act commutatively; the species Weyl relation F(D)(X·G) ≅ X·F(D)G + F′(D)G; a Leibniz rule through F(Y₁ + Y₂), with binomial forms for E_n, X^n and C₃, but a non-product component for E₂(E₂); a Mackey formula (X^k/K)(D)(X^n/H) = Σ over H-orbits of K-classes of injections of X^{n−k}/L, which covers higher derivatives and E_k(D) (E₂(D)C₄ = X² + E₂). Also proved: the source-stated cycle-index identities of Ex. 3.31 and 3.32. Ex. 3.29 b(iii), read literally (falling factorial of step 1), fails: F = E₄ gives 3/2 fixed points instead of 1. It holds with step i. Sharp criterion for Ex. 3.32 b(i): the exponential identity holds iff S_n acts freely on F[n] × G[m + n]. Hence it holds for every G iff F = Σ c_n X^n, and for every F iff G is free.
**What changed:** one library record, an investigation log, findings.tsv (10 rows), witness.py.
**What's next:** open rows: product form of two-sort operators Φ(D₁, D₂); descent of F(D) to type series or Z(y, x², …); inverses of E_y(D) in virtual species (bll-1998 territory, not accessible here).
**Caveats:** no second reader; bll-2013 read in extracted text, not image-checked, which matters for the Ex. 3.29 reading; bll-1998 not read. Finite checks are bounded to the degrees in record §10.
**Incidents:** none
**Utility:** 2 | gives differential-operator calculus on species with a molecular formula, a corrected exercise reading and a sharp criterion.
