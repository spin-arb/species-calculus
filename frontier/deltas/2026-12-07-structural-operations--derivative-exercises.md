claim: structural-operations--derivative-exercises
by: claude-code
outcome: done
evidence: library/laws/derivative-exercises.md; research/structural-operations/derivative-exercises/ (log.md, findings.tsv, witness.py: 468 258 finite checks, 0 failures); bll-2013 p. 44, pp. 67–68

**What was asked:** self-chosen under lead 4 of docs/campaigns/2026-12-07.md, the rest of 2013 ch. 2 (a preference swarm for the 7 December leads). The derivative exercises of §2.2.2, Ex. 2.30, 2.31 and 2.33–2.36, with Prop. 2.25, as explicit natural isomorphisms and series identities. Leads 2, 3 and the 1998 half of 5 need `bll-1998`, which has no freely available copy, so they were not open.
**What I found:** Z_{F′} = ∂Z_F/∂x₁ by conjugating fixed points to n + 1. The type series of F′ is ∂Z_F/∂x₁ at x_k = x^k, not dF̃/dx, and C already separates the two. Bal′ ≅ Bal²·E and Oct′ ≅ L·L(2X) hold by cutting at ∗. Pointing's Oct• + L(2X) ≅ L·L(2X) is the second identity times X, plus L ≅ 1 + X·L. A′ ≅ F·L(A) by the path to the root, a″ ≅ F·A′, and A″ ≅ (A′)² + (A′)²·L(A), split by whether ∗₂ hangs below ∗₁. The reversed path list is a second natural isomorphism. (E·E)^{(k)} ≅ 2^k·E·E and L^{(k)} ≅ k!·L^{k+1}. (E(H)·F)′ ≅ E(H)·(F′ + H′·F), which needs H(0) = 0, a hypothesis the exercise omits. Ex. 2.33's "problem 18" is read as Ex. 2.31.
**What changed:** one library record, an investigation log, findings.tsv (7 rows), witness.py. The bll-2013 ch2 row of frontier/surface.tsv is recounted.
**What's next:** in 2013 ch. 2, by the inventory rule over library/ only, the Cartesian-product subsection and the last three chapter exercises remain uncited (62 of 66). The unrestricted rule reads 66 of 66 because it counts mentions in logs; it now overstates coverage. Whether any G not a multiple of E has G′ ≅ G is unknown.
**Caveats:** no second reader. bll-2013 was read in extracted text, not image-checked (the ℘ = E·E reading of Ex. 2.35 a in particular). bll-1998 was not read.
**Incidents:** none. The first claim attempt failed because no repository-local Git identity was set; no lease was written. The two original negative controls turned out to be valid isomorphisms and were replaced (log).
**Utility:** 2 | closes the derivative exercise block of 2013 ch. 2 with explicit maps, and ties Ex. 2.40 to Ex. 2.31.
