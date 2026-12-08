claim: construction-discovery--compositional-roots
by: claude-code
outcome: done
evidence: library/laws/compositional-roots.md; research/construction-discovery/compositional-roots/ (log.md, findings.tsv, witness.py: 746 checks, 0 failures, 2 mutations detected, witness-output.txt); bll-2013 pp. 9, 37, 42

**What was asked:** take one, preferring construction discovery. substitution-cancellation §7 left compositional roots open: does G∘G ≅ H∘H force G ≅ H?
**What I found:** yes, and for every iterate: G^{∘r} ≅ H^{∘r} implies G ≅ H for all species with G[∅] = H[∅] = ∅, so a species has at most one compositional r-th root. A lowest-degree argument reduces it to homogeneous species (product cancellation closes each step). The homogeneous case is settled by a construction, *small-support probes*: a permutation group moving fewer than 2k points cannot move a block of size k, so in F∘G the outer structure is inert and the inner marks enter one block at a time; ordering subgroup classes by support makes the argument triangular. This gives more than asked: for homogeneous F, F′ of one degree with the same number of labelled structures, and inner species of one degree, F∘G ≅ F′∘G′ forces F ≅ F′ and G ≅ G′. The count condition is necessary: F(cX)∘G ≅ F∘(cG), e.g. E₂(2X²) ≅ (X² + 2E₂)∘X². Orderings by group order and fixed points were tried first and fail (log).
**What changed:** new record library/laws/compositional-roots.md; investigation log, findings and witness. No existing record edited.
**What's next:** existence of roots beyond the easy obstructions (X², 2X, E₄ have none); whether every coincidence F∘G ≅ F′∘G′ in one pair of degrees comes from colouring; iterates of different lengths and commuting species; multisort and weighted versions.
**Caveats:** no second reader. bll-2013 read in extracted text; bll-1998 not read, so whether it states these results is unknown; a web search found no statement, which is not evidence of novelty. substitution-cancellation §7 still says compositional roots are unknown (outside this investigation's paths; this record settles it). One first-choice mutation was undetected and replaced, another removed (log).
**Incidents:** none.
**Utility:** 3 | closes a stated open question of the library and adds a reusable probe that also reproves homogeneous right cancellation without the shift.
