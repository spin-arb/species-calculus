claim: structural-operations--functorial-words-and-complexes
by: claude-code
outcome: done
evidence: library/laws/structured-words.md; research/structural-operations/functorial-words-and-complexes/ (log.md, findings.tsv, witness.py: 47 450 finite checks, 0 failures); bll-2013 pp. 52–57, 72–73

**What was asked:** self-chosen under lead 4 of docs/campaigns/2026-12-07.md (a preference swarm for the 7 December leads): the last uncited units of 2013 ch. 2, Ex. 2.57–2.59 and §2.3.2 as a locator. Leads 2, 3 and the 1998 half of 5 need `bll-1998`, which has no freely available copy, so they were not open; lead 1 is done.
**What I found:** Ex. 2.57 a is false as stated. The correct law is E·C^[m] ≅ ℘ □ ℘^[m+1]: a pure m-complex is its set of maximal simplices, and the factor E holds the uncovered vertices. The smallest failure is m = 0, n = 1. Ex. 2.57 b therefore holds for E·C^[m] and fails for C^[m] (41 pure 1-complexes on 4 points). P_m is integer-valued of degree m + 1 but has rational coefficients (σ₁²/2 in P₁), so it is not in Z[σ] as written. P₁ has a closed form; fix C^[m] is an alternating sum. Ex. 2.58 a follows from de Bruijn's lemma. Ex. 2.58 b holds with two closed series forms. L<m> ≅ (E^•)^{×m} links Example 2.45 with Ex. 2.59, whose a and b both hold.
**What changed:** one library record, an investigation log, findings.tsv (9 rows), witness.py. The bll-2013 ch2 row of frontier/surface.tsv reads 66/66 by the library-only rule (was 62/66).
**What's next:** 2013 ch. 2 is cited throughout; depth is uneven, and no ch. 2 unit has a second reader. A closed form for the support counts N(ℓ₁, …, ℓ_r), hence P_m for m ≥ 2, is unknown. In 2013, ch. 1 (Examples 1.1, 1.2, Ex. 1.3–1.5, 1.7, 1.9, 1.20–1.22) and Ex. 3.20 a, b, e remain open.
**Caveats:** no second reader. bll-2013 was read in extracted text, not image-checked. bll-1998 and the source's reference [74] were not read.
**Incidents:** none.
**Utility:** 2 | closes the citation gap of 2013 ch. 2 and corrects a false exercise statement with its law.
