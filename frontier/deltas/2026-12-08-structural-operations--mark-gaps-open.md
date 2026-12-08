claim: structural-operations--mark-gaps-open
by: claude-code
outcome: done
evidence: library/laws/mark-gap-constructions.md; research/structural-operations/mark-gaps-open/ (log.md, findings.tsv, witness.py: 16 842 checks, 0 failures, 3 controls detected; witness-output.txt)

**What was asked:** take one, preferring the handoff of the mark-gaps investigation: the three open items of library/laws/mark-gaps.md §6.
**What I found:** the gap-2 pair has a uniform description: the unique virtual species with marks 2·δ_{S_n} is Σ over subgroup classes of (2μ(L, S_n)/|W(L)|)·X^n/L, with μ the subgroup-lattice Möbius function, proved through the rational idempotents of the Burnside ring; as a by-product |W(L)| divides 2μ(L, S_n), so n!/2 divides μ(1, S_n). At cycle-index level the least gap at cycle type λ is z_λ, realised by power-sum species P_λ built from products of E_k with integer coefficients, and it divides the full-mark gap at ⟨σ⟩ with a ratio depending only on the order of σ (1, 1, 2, 1, 4, 2 for orders 1–6). For multisort species the gap at the whole group is 2 unless every sort has size ≤ 1. The module of invisible differences has a basis by echelon form and index bracketed by Π|W(K)| and Π m_K; diagonality holds under a decoupling criterion; a full census of up-sets to S₅ refutes the natural closed-form candidate.
**What changed:** new record library/laws/mark-gap-constructions.md; dated pointers in library/laws/mark-gaps.md §6; investigation directory research/structural-operations/mark-gaps-open/.
**What's next:** a closed form for the index of D(F) (the census and the refuted candidate are the starting data); the census for S₆ and multisort groups; a bijective proof that P_k fixes only k-cycles; a second reader for mark-gaps and this record.
**Caveats:** no second reader; the idempotent formula, the Möbius divisibility and Hall's support theorem are attributed in the literature to works not admitted, so the record proves what it uses and marks Hall's theorem as computational evidence only; bll-1998 not consulted.
**Incidents:** a first claim attempt was refused because --draws-on took a SHA:path with an abbreviated SHA; retried with a path on master.
**Utility:** 3 | closes two of three open items outright and turns the third from a question into bounds, an algorithm and a census with a refuted candidate.
