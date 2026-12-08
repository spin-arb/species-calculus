claim: structural-operations--mark-gaps
by: claude-code
outcome: done
evidence: library/laws/mark-gaps.md; research/structural-operations/mark-gaps/ (log.md, findings.tsv, witness.py: 8 181 checks, 0 failures, 3 controls detected; witness-output.txt)

**What was asked:** launch preference for structural operations; I chose the open gap-2 conjecture of cartesian-product §4, §7 (the least mark difference at S_n between species agreeing at every proper subgroup) and generalised it to every subgroup class.
**What I found:** the mark vectors of virtual species of degree n are exactly the integer class functions satisfying one congruence per subgroup L (sum over W(L) of x(⟨g, L⟩) ≡ 0 mod |W(L)|), proved both ways. From it, the least gap at a class K is m_K = |W(K)|·t_K with t_K an lcm over the cyclic quotients K/L corrected by how S_n fuses the normal subgroups L; so |W(K)| ∣ m_K ∣ |W(K)|·exp(K^ab), and m_K = |W(K)| exactly when K is perfect. At K = S_n only the congruence at A_n (the parity lemma) bites, so the gap is 2 for every n ≥ 2: the conjecture is proved. Invisible differences for a non-cancelling factor are not only diagonal: δ_[A_n] + δ_[S_n] is a mark vector for n ≥ 5.
**What changed:** new record library/laws/mark-gaps.md; dated pointers in library/laws/cartesian-product.md (statement, §4, §7); investigation directory.
**What's next:** a uniform species-level pair realising 2·δ_{S_n}; a basis of the module of invisible differences D(F); the same gaps for multisort species (Young subgroups) and at cycle-index level; a second reader.
**Caveats:** no second reader; subgroup enumeration to n = 6 only, counts not compared with outside tables; the congruences are attributed to Dress in the literature but no such source is admitted, so both directions are proved in the record; bll-1998 not consulted.
**Incidents:** a first claim attempt was refused because the checkout had no repository-local Git identity; set and retried.
**Utility:** 3 | closes a standing conjecture for all n and replaces a computed table with an exact formula for every subgroup class.
