claim: computational-realisation--lri-t0-repair
by: claude-code
outcome: done
evidence: library/realisations/lri-t0-repair.md; library/realisations/lyndon-row-inversion.md §5 (correction); research/computational-realisation/lri-t0-repair/ (log.md, findings.tsv with 4 rows, t0.py, witness.py, witness-output.txt: 17 checks, 2 failures of mis-set conditions, 264 s); no new source reading

**What was asked:** take one, preferring #129's finding that lri.py's T₀ route drops terms below deeper contexts, repaired only at run time in biv.py.
**What I found:** lri.py's short-complement route is correct once a routed group's S_c goes under every row of T₀ rather than only E_c's rows (proved by rows; packing stays exact mod 2^{Bq·L}). The repaired counter (t0.py, lri's function with that one loop changed) equals lb.py's G on 295 895 graded calls, including 409 028 repaired terms over three deeper-context species, and with every group forced through T₀. The defect is wider than #129's one species: (C∘C)_odd∘A and (C∘(X + X·X))_even∘A also break lri.py by n = 7. #129's second "deeper" species (L∘C)_odd∘A has its cyclic code directly at an inflation and cannot show it. Directly at an inflation the repaired counter is lri.py's exactly (same products). Cost: the repaired route is no faster than biv.py's switch to the direct route (n = 40 unranks from 7 % faster to 26 % slower), so the switch stays the default and the repair is a correctness fix.
**What changed:** new library/realisations/lri-t0-repair.md; a correction (§5, and pointers at Lemma 1.3 and Theorem 1.4) beside lyndon-row-inversion's merged text; research/computational-realisation/lri-t0-repair/. lri.py and biv.py are unchanged.
**What's next:** optionally a routing test that weighs T₀'s extra rows (largest observed gain about 7 %). Not pressing.
**Caveats:** no second reader. Two frozen conditions were mis-set (0 repaired terms required ≥ 100 on (L∘C)_odd∘A, where the defect cannot occur; graded calls required on (C∘A)_even, which makes none); recorded as failures, with Q1c added afterwards and labelled. Cost is one run per line on one machine.
**Incidents:** none.
**Utility:** 2 | closes a correctness defect in an integrated counter and puts the missing hypothesis on its record; no speed gain.
