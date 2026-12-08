claim: construction-discovery--block-type-collisions
by: claude-code
outcome: done
evidence: library/laws/block-type-collisions.md; research/construction-discovery/block-type-collisions/ (log.md, findings.tsv, witness.py, witness-output.txt: 340 checks, about 6 s, 0 failures, 3 mutations detected); master e7d8338

**What was asked:** take one, preferring synthesise (run 20261208T135458Z-e35d05). The synthesis pass found that graph-blocks §5 asks a question three other records together answer, so I opened this investigation for it.
**What I found:** for block species with B′ ≅ B̃′, the dissymmetry leaves K_B − K_B̃ = (B − B̃)∘R. So the assemblies always have equal labelled series, and their type series differ by Z_{B−B̃}(0, R̃(x²), R̃(x³), …). Equal type series force equal type counts of B and B̃ in the first degree where their cycle indices differ, and that degree is at least 4. Both kinds of collision occur. E₂² + E₄ against X·E₃ + E₂(E₂) gives non-isomorphic assemblies with equal cycle index. A recursively corrected pair built from power-sum species, seeded with ½(P₄ − P₂²), gives assemblies with equal type series and different cycle index. The power-sum species have zero derivative because d/dX log Σ E_j t^j = t.
**What changed:** new record library/laws/block-type-collisions.md; one-sentence pointer added to the graph-blocks §5 open item; investigation log, findings and witness.
**What's next:** whether a finitely supported visible pair exists; pairs with B′ ≇ B̃′; molecular check of the invisible pair's assemblies from degree 10.
**Caveats:** no second reader. The visible pair is checked to degree 22 only; its general correctness rests on the triangularity proof. bll-1998 §4.2 unread.
**Incidents:** none.
**Utility:** 2 | closes an open item with an exact criterion and both kinds of counterexample.
