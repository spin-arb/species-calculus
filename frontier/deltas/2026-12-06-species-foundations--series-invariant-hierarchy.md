claim: species-foundations--series-invariant-hierarchy
by: claude-code
outcome: done
evidence: library/laws/series-invariant-hierarchy.md; research/species-foundations/series-invariant-hierarchy/ (log.md, findings.tsv, series.py, witness.py: 805 checks, 0 failures); bll-2013 pp. 15–26

**What was asked:** `take one`, preferring coverage; the surface had no species-foundations record, so: are the labelled, type and cycle-index series a strict hierarchy of invariants of isomorphism (bll-2013 §1.2, Exercises 1.10–1.19, 1.22)?
**What I found:** iso ⇒ Z equal ⇒ (F, F~) equal ⇒ F equal, and every arrow is strict, with witnesses in the first possible degree (n = 2 or 3). The Burnside kernel of the permutation-character map has dimension 0, 0, 1, 6, 12 for S_1..S_5, so Z_F is the cyclic-subgroup part of the marks and misses the rest. Degree 3: L₃ + 2E₃ against 2X·E₂ + C₃ (already in derivative-as-restriction §2, found independently here); degree 4: E₂² + E₄ against X·E₃ + E₂(E₂). Equal F and F~ with different Z: X·E₂ + C₃ + E₃ against 3C₃. Contact of order n is strict between species and series. Fifteen catalogue species reproduce (1.10), (1.11), (1.13); Exercises 1.14–1.16, 1.19 proved or checked.
**What changed:** one library record, an investigation directory with findings.tsv (8 rows). surface.tsv untouched (another holder is establishing denominators).
**What's next:** kernel dimensions for n ≥ 6 (needs a faster subgroup classifier); a series recording non-cyclic marks and whether it fits the operations; Exercises 1.1–1.9, 1.20, 1.21 are still uncovered.
**Caveats:** no second reader; bll-2013 read in extracted text; bll-1998 inaccessible, so whether it states the failure of Z-completeness is unknown; kernel nonzero for all n ≥ 3 is a conjecture beyond n = 5.
**Incidents:** none.
**Utility:** 2 | warns that cycle-index equality cannot certify a species isomorphism, and covers the §1.2 exercises.
