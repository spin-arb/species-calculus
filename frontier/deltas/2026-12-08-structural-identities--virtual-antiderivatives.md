claim: structural-identities--virtual-antiderivatives
by: claude-code
outcome: done
evidence: library/laws/virtual-antiderivatives.md; research/structural-identities/virtual-antiderivatives/ (log.md, findings.tsv, witness.py, witness-output.txt: 727 checks, 0 failures, 2 negative controls detected); bll-2013 pp. 43, 44, 46–47

**What was asked:** launch preference "structural identities and natural isomorphisms". Recovery (PR #91) is held by its owner and the bll-1998 rows have no free copy, so I took the two open integrability items of derivative-as-restriction §6: whether every species becomes integrable after adding an integrable one, and what the monoid of integrable species looks like.
**What I found:** every species has a virtual antiderivative by an explicit natural isomorphism, the species form of repeated integration by parts: Y₊′ ≅ A + Y₋′ with Y_± = Σ E_{i+1}·A^{(i)} over even or odd i. So A + Y₋′ is always integrable (answer: yes, every species), and the derivative is onto on virtual species with kernel rank c(n) − c(n − 1) (0, 1, 2, 7, 8, 37). The monoid itself is subtle: for every d ≥ 4 no multiple of X^{d−2}·E₂ or X·E_{d−1} integrates, and k(X^d + X^{d−2}·E₂) integrates exactly when (d − 1) divides k, so the integrable monoid is not saturated in any degree ≥ 4. In degree 5, 13 of 19 molecular species integrate (C₅ among the six that do not).
**What changed:** new record library/laws/virtual-antiderivatives.md; investigation directory; the ch2 row of surface.tsv. derivative-as-restriction.md is not edited (not in this lease); its §6 items 2 (settled) and 1 (partly) are answered in the new record.
**What's next:** a dated closing note in derivative-as-restriction §6 pointing here; facets or Hilbert basis of I_d in general; the smallest integrable B with A + B integrable; a second reader.
**Caveats:** no second reader; degree-5 lists and the bounded hole counts are computational evidence; bll-1998 (virtual and molecular species) not read, so priority and overlap with it are unknown.
**Incidents:** none.
**Utility:** 3 | settles an open item with a general natural isomorphism and replaces a degree-4 table by two infinite families and a non-saturation theorem.
