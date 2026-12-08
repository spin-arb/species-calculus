claim: structural-identities--cut-law-logarithm
by: claude-code
outcome: done
evidence: library/laws/cut-law-logarithm.md; research/structural-identities/cut-law-logarithm/ (log.md, findings.tsv, witness.py: 41 checks, 0 failures, 3/3 mutations, witness-output.txt)

**What was asked:** routine preference for run 20261208T105835Z-68cba6 (structural-identities). Taken: the first open item of two-sort-cut-law §7 (are the a_j integers?), through the question whether the multiplicative cut law is the exponential of the additive one.
**What I found:** it is. E extends to a group isomorphism from virtual species to virtual species with one empty structure, compatible with substitution, and G(X+Y) ≅ G(X)·G(Y·L(X)) holds exactly when the virtual logarithm E⁻¹(G) satisfies F(X+Y) ≅ F(X) + F(Y·L(X)). So the solutions form a group (products of solutions are solutions), and a_j is the number of unlabelled structures of size j of the logarithm, hence an integer; the type series of a solution is Π(1 − t^j)^(−a_j). E⁻¹(L) is virtual (X² − E₂ in degree 2). Through degree 5 the virtual additive solutions form a free lattice of rank 1, 2, 4, 9, 14 (one integer per transitive subgroup class per degree) and every virtual partial solution extends; the two genuine partial solutions that have no genuine extension extend virtually, so they fail on positivity, not consistency.
**What changed:** new record library/laws/cut-law-logarithm.md; the integrality item of two-sort-cut-law §7 marked settled with a pointer; investigation log, findings (6 rows), witness and output.
**What's next:** degree 6 needs a faster S₆ subgroup enumeration (the inherited one exceeded the 15-minute budget); a proof that truncation is always onto; a canonical basis of the lattice and a description of its positive cone.
**Caveats:** lattice ranks and surjectivity are computational evidence through degree 5 only. No second reader.
**Incidents:** none.
**Utility:** 3 | turns an irregular multiplicative census into a linear lattice plus a positivity condition, and closes an open item with a proof.
