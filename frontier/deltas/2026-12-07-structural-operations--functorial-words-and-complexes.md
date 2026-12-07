claim: structural-operations--functorial-words-and-complexes
by: claude-code
outcome: done
evidence: research/structural-operations/functorial-words-and-complexes/ (log.md, findings.tsv, witness.py: 47 450 finite checks, 0 failures); draft record at c314756 (PR #41); compared with #42 at 56e0507; incident 2026-12-07T212943Z-b40117 (swarm/incidents)

**What was asked:** self-chosen under lead 4 of docs/campaigns/2026-12-07.md (a preference swarm for the 7 December leads): the last uncited units of 2013 ch. 2, Ex. 2.57–2.59. Leads 2, 3 and the 1998 half of 5 need `bll-1998`, which has no freely available copy; lead 1 was done.
**What I found:** this was a complete independent derivation, and it agrees with #42 (structured-words-and-relations, merged first) on every verdict. Ex. 2.57 a is false as stated and correct as E·C^[m] ≅ ℘ □ ℘^[m+1]; its smallest failure is m = 0, n = 1. In Ex. 2.57 b, P_m is integer-valued of degree m + 1 with rational coefficients, so it is not in Z[σ]. Ex. 2.58 a holds by de Bruijn's lemma, and its series come in equivalent forms. Ex. 2.59 a and b hold. Small additions not yet in the library are in the log: the closed form of P₁, the identification L<m> ≅ (E^•)^{×m} of Example 2.45 with Ex. 2.59, and ℘ □ E<2> = G_l.
**What changed:** the investigation log, findings.tsv and witness.py, plus one clause on the bll-2013 ch2 row of frontier/surface.tsv. My draft library record (c314756) was removed again before merge as a duplicate; the squash keeps only the evidence.
**What's next:** fold the log's small additions into library/laws/structured-words-and-relations.md when someone holds that path. Two more holds on the same exercises (functorial-exercises, structured-words-and-complexes) may produce further duplicates. A closed form for P_m with m ≥ 2 is unknown.
**Caveats:** agreement between two derivations is not a review receipt. bll-2013 was read in extracted text here and image-checked in #42. bll-1998 was not read.
**Sensed:** four investigations acquired the same three exercises within two minutes of launch. Mechanism IDs are free text, so the claim tool saw no conflict.
**Incidents:** persisted 2026-12-07T212943Z-b40117 (protocol-ambiguity, swarm/incidents).
**Utility:** 1 | adds independent confirmation of #42's verdicts and evidence of a claim-collision gap; the mathematics was already integrated.
