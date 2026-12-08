claim: structural-operations--context-derivation
by: claude-code
outcome: done
evidence: library/laws/context-derivation.md; research/structural-operations/context-derivation/ (log.md, findings.tsv, witness.py: 389 661 finite checks, 0 failures, three mutations detected; witness-output.txt); bll-2013 pp. 10, 32, 37, 39, 41, 42, 44, 46, 47, 63, 73, 81–83, 88

**What was asked:** take one, preferring structural operations; chose the derived-BWT lead 16 (is derivation at a context a species operation; is D_v∘D_w = D_{η(v)w} a chain rule or substitution), which no record treated.
**What I found:** derivation is de-substitution: cutting at occurrences is a natural isomorphism C^{(w)} ≅ C(R_w) with R_w the return code, and D_w reads it over the derived alphabet. R_w* = P_w, with P_w = c_w(x) + x^m/(1 − kx) by autocorrelation, giving necklace and word counts through (2.20). Naturality alone makes Aut(T) = Aut(D_w(T)), so exponents (not just primitivity) are preserved. Occurrence-pointing is outer pointing, C^•(R_w) ≅ L₊(R_w), the w-rows; position-pointing is the chain rule, (C(R_w))^• ≅ L(R_w)·R_w^•. Row order agrees when return words are ordered by uw (ordering by u fails: w = b, bba). Composition is associativity of substitution plus the code identity η_w(R_v) = R_{η(v)w}, not a chain rule; occurrence-pointing obeys Leibniz only for |w| = 1.
**What changed:** one library record; investigation log, findings.tsv (8 rows), witness.py, witness-output.txt.
**What's next:** return codes of a prefix code of contexts (children ending inside a return word); row order for the extended BWT and the Gessel–Reutenauer correspondence (lead 15); weighted-letter witness; second reading.
**Caveats:** no second reader; the lead's notes are repository documents used for the question only; bll-1998 not consulted.
**Incidents:** none.
**Utility:** 2 | answers a derived-BWT lead with a negative-and-positive verdict: derivation and its composition law are substitution and associativity, with the chain rule confined to position-pointing.
