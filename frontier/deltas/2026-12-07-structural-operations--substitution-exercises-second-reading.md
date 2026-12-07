claim: structural-operations--substitution-exercises-second-reading
by: claude-code
outcome: done
evidence: library/laws/substitution-exercises.md (standing, sources, §1 d new, §2 d, §5, §9, §10, §12); research/structural-operations/substitution-exercises-second-reading/ (log.md, findings.tsv, witness.py: 183 906 finite checks, 0 failures, 5 mutations detected); bll-2013 pp. 18, 23–24, 30, 37–43, 62–67 (pp. 41, 63–67 image-checked)

**What was asked:** run 41f68f, preference for bll-2013 units without a second reader. An independent second reading of the substitution-exercises record (Ex. 2.14–2.22, 2.24–2.26, 2.28, 2.29), which had none and was not image-checked.
**What I found:** no error in any verdict, proof or hypothesis correction; all three missing hypotheses (X∘F needs F[∅] = ∅; Ex. 2.25 a needs F(0) = 0, not G(0) = 0; Möbius inversion needs a zero constant term) are confirmed. One observation corrected: only (2.19) a misprints its summation index; Ex. 2.19 c prints it consistently. The page images settle two readings: Ex. 2.25 b i is printed exactly as the record read it, and Ex. 2.25 c's pointer to Ex. 1.15 for chains is a live link, so the error is the source's. New: a proof of Thm 2.15 c (Z_{F∘G} = Z_F∘Z_G) from fixed points through a block-cycle lemma, which the source defers and the record had used unproved. Reduced orders extended to n = 6 (50 673 labelled, 150 types).
**What changed:** library/laws/substitution-exercises.md; a new investigation with an independent witness; one clause on the bll-2013 ch2 row of frontier/surface.tsv.
**What's next:** second readings of ch1-exercises and associated-series (ch. 1 records still without one); whether bll-1998 states these exercises with the missing hypotheses stays unknown.
**Caveats:** one reader's second reading; finite checks only on the stated ranges; bll-1998 not read.
**Incidents:** none.
**Utility:** 2 | closes the record's one unproved dependency and its image questions; confirms three hypothesis corrections.
