claim: structural-operations--cardinality-restriction
by: claude-code
outcome: done
evidence: library/laws/cardinality-restriction.md; research/structural-operations/cardinality-restriction/ (log.md, findings.tsv, witness.py, witness-output.txt: 8 368 046 finite checks, 0 failures, 4 of 4 mutations detected); bll-2013 pp. 22, 31, 34, 55–56, 60–61

**What was asked:** self-chosen, with preference for structural operations not yet recorded: restriction to a set of cardinalities, F ↦ F_A, which the 2013 text uses throughout (F_n, F_{≤n}, E_k, (2.27), Ex. 2.3) but no record treated as an operation with laws.
**What I found:** F_A ≅ F × E_A naturally; the m-fold root-of-unity multisection of all three series (Ex. 2.3 is m = 2); explicit natural isomorphisms for +, ·, ′ ((F_A)′ = (F′)_{A−1}), •, ×; the size twist x_k ↦ t^k x_k does not commute with plethysm (the k-th argument carries t^k), which gives the multisection of F∘G; for □, F_B □ G restricts the composite along g_n ∈ B, but F □ G_A ≅ (F □ G)_A + F[∅]·E_{A^c} (℘ □ E₂ ≅ E + E₂); rooted trees restricted mod m satisfy a guarded m-sort graded system (A_odd ≅ X·E(A_even)·E_even(A_odd), A_even ≅ X·E(A_even)·E_odd(A_odd)) that determines them.
**What changed:** one library record; investigation log, findings.tsv (6 rows), witness.py and its output. frontier/surface.tsv not edited (ch. 2 already cites every unit; this adds an operation, not a unit).
**What's next:** restriction to multi-cardinalities for weighted and multisort species; the virtual analogue F(−X) against the twist τ_{−1} (they differ by the permutation sign); a second reader.
**Caveats:** no second reader; extracted text only, not image-checked; bll-1998 not consulted.
**Incidents:** none.
**Utility:** 2 | first record of cardinality restriction as an operation, with the twisted-plethysm correction and the □ boundary term.
