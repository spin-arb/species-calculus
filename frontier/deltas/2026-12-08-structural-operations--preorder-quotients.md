claim: structural-operations--preorder-quotients
by: claude-code
outcome: done
evidence: library/laws/preorder-quotients.md; research/structural-operations/preorder-quotients/ (log.md, findings.tsv, witness.py: 37 745 finite checks, 0 failures, mutated rule detected; witness-output.txt); bll-2013 pp. 39, 40, 42 (image-read), 44, 46, 66

**What was asked:** self-chosen, with preference for structural operations not yet recorded: bll-2013 Example 2.21 (p. 42), Preo = Ord(E₊) with its three series, which no library record cited.
**What I found:** Preo ≅ Ord(E₊) by an explicit natural isomorphism (classes with the induced order; inverse pulls the block order back), commuting with order reversal. a)–c) follow from Theorem 2.15; the source's "Theorem 2" means 2.15. The naive type rule Õrd(x/(1−x)) is wrong (10 vs 9 at n = 3). Λ = Σ μ(k)/k log(1+x_k) is the plethystic inverse of Z_{E₊}, so Z_Ord = Z_Preo∘Λ, Ord(x) = Preo(log(1+x)) and |Ord[n]| = Σ s(n,k)|Preo[k]|. Every subspecies S ⊆ Ord transfers (equivalence relations = Par, total preorders = Bal, connected = Ord^c(E₊)); with Ex. 2.28, Preo ≅ Red(L₊(E₊)); Preo′ ≅ Ord′(E₊)·E by the class of the extra point.
**What changed:** one library record; investigation log, findings.tsv (8 rows), witness.py, witness-output.txt.
**What's next:** a virtual-species reading of Λ (E₊^{⟨−1⟩}); Examples 2.28 (trees) and 2.37 (cycles × trees) are not named as Examples by any record (pattern search); second reading.
**Caveats:** no second reader; series computed to n = 6 only, no closed form (the source calls it open); counts not compared with external tables; bll-1998 not consulted.
**Incidents:** none.
**Utility:** 2 | records an unrecorded example of the manuscript as a full natural isomorphism and makes posets and preorders interconvertible at all three series levels.
