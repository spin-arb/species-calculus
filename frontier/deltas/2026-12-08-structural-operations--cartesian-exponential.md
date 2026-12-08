claim: structural-operations--cartesian-exponential
by: claude-code
outcome: done
evidence: library/laws/cartesian-exponential.md; research/structural-operations/cartesian-exponential/ (log.md, findings.tsv, witness.py: 46 873 finite checks, 0 failures, 2/2 mutated fixed-point rules detected; witness-output.txt); bll-2013 pp. 5, 10, 13–20, 51, 55–56 (definitions and species only)

**What was asked:** self-chosen, with preference for structural operations not yet recorded. Every 2013 unit is cited and the 1998 book has no free copy, so the choice was an operation neither source defines: the species G^F of all functions F[U] → G[U], transported by conjugation.
**What I found:** species are Cartesian closed and G^F is the exponential for ×, computed pointwise because 𝔹 is a groupoid. Explicit natural maps give the exponent laws (G^{F+H} ≅ G^F × G^H, (G^F)^H ≅ G^{F×H}, …); none exists for the ordinary product. End ≅ E•^{E•}, ℘ ≅ (2E)^{E•}, (kE)^F ≅ E^k □ F, so graphs are (2E)^{℘[2]}; (G^F) □ H = (G □ H)^{F□H} and (G^F)′ = (G′)^{F′} on the nose. fix G^F[σ] = Π_k fix G[σ^k]^{c_k(F[σ])}, so Z_{G^F} is determined by Z_F and Z_G; more generally every section-closed marks invariant is compatible with G^F, an eighth operation for the mark-calculus theorem. Type series do not suffice. 2E classifies subspecies (2^{f̃_n} in degree n). The cycle index does not count natural maps: for the twins A, B, |Nat(A, A)| = 32 and |Nat(B, A)| = 8, so A^A ≇ A^B with equal cycle indices.
**What changed:** one library record; investigation log, findings.tsv (10 rows), witness.py, witness-output.txt.
**What's next:** which G^F are composites K □ F with the same F; multisort, weighted and virtual G^F; a right adjoint to – · F (unknown here); second reading.
**Caveats:** no second reader; the general compatibility of marks invariants is proved but witnessed only in its cyclic and full-group cases; published treatments outside the admitted sources not read, so priority is unknown; bll-1998 not consulted.
**Incidents:** none (one witness capacity fix and one withdrawn sentence, logged).
**Utility:** 2 | gives the calculus its internal hom, unifying End, subsets, graphs and subspecies, and extends the marks compatibility theorem to a new operation.
