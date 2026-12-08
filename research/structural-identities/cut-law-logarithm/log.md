# Investigation log: the cut law through the virtual logarithm

Investigation `structural-identities--cut-law-logarithm`, mechanism `cut-law-virtual-logarithm`. Append-only. Draws on (provenance only): library/laws/two-sort-cut-law.md and library/laws/mark-calculus.md at master c5d992a.

## 2026-12-08 — question, rule and budget (declared at acquisition, about 11:05Z)

**Question** (lease text). Does the multiplicative cut law G(X+Y) ≅ G(X)·G(Y·L(X)) reduce, through the virtual logarithm F = E⁻¹(G), to the ℤ-linear additive law F(X+Y) ≅ F(X) + F(Y·L(X)); and what does that give: integrality of a_j, closure under products, the solution group and its rank by degree, and whether the genuine partial solutions that fail to extend (two-sort-cut-law §5) extend virtually?

**How chosen.** Routine preference for run 20261208T105835Z-68cba6: structural-identities. The surface ordering does not redirect the choice: every bll-2013 row has a first pass and every bll-1998 row is obstructed (no freely available copy). The first open item of two-sort-cut-law §7 is integrality of a_j; its §4 already proves Lemma 4.3 (E injective) for genuine two-sort species, which suggests the multiplicative law is the exponential of a linear one. No live hold or dead end touches the cut law (`frontier.py evidence "cut law"`; brief at c5d992a).

**Sources allowed.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9) only through locators already recorded in the records drawn on; no new reading planned. `bll-1998` not read; what it states is *unknown*.

**Accuracy and completeness rule (frozen).** Every assertion carries a standing. *Independently proved* needs a complete written argument. Computational evidence is labelled with its degree bound and never stated as a general law. Isomorphism of (virtual) species means equality of marks on every subgroup (Burnside ring). A lattice statement (rank, index) is reported only from exact integer arithmetic.

**Witness design (frozen before running).** `witness.py`, standard library only, importing the earlier witness (two-sort-cut-law/witness.py at c5d992a, unmodified) for subgroups, tables of marks, right-hand sides and the genuine census. (W1) E on virtual one-sort species by marks (K-invariant set partitions, one block per K-orbit with its stabiliser), and E⁻¹ degree by degree; checks E⁻¹(S) = C, E(C) = S, E(E⁻¹ G) = G, and the cycle index of E⁻¹(L). (W2) For every genuine multiplicative solution of the earlier census (c = 1 through degree 5, c = 2 through degree 4), E⁻¹(G) satisfies the additive law; and E of each additive solution satisfies the multiplicative law. (W3) The additive law as an integer matrix on the coefficient lattice ⊕_{k≤N} B(S_k); its integer kernel A_N; rank by degree; index of the truncation image A_N → A_{N−1}. (W4) The two genuine partial solutions with no extension to degree 5: is E⁻¹ of each in the truncation image (virtual extension)? (W5) Integrality: the number of S_n-orbits of every solution equals [tⁿ] Π_j (1 − t^j)^{−a_j}; products of solutions are solutions. Named mutations (E without block stabilisers; L₊ in place of L in the additive law; a non-solution, E itself, through E⁻¹) must each be detected.

**Budget.** One working session inside the 4-hour lease, one integrated PR. Degree 6 for W3 only if the S_6 subgroup tables build in under 15 minutes. Anything unsettled is recorded as `unknown` or an open row.

## 2026-12-08 — results

**Method.** Proofs first (Lemmas 1.1–1.2, Theorem 1.3, Theorem 2.1), then witness.py to the frozen design. First full run: 41 checks, 0 failures, 3/3 mutations detected, about 2 minutes (most of it the inherited genuine census). The S₆ subgroup tables of the inherited enumerator had not finished after 15 minutes of wall time, so the degree-6 lattice was not computed and the job was stopped, as the frozen budget required.

**Findings.** The multiplicative cut law is equivalent to the additive law for the virtual logarithm; solutions form a group; a_j is the type series of the logarithm, hence an integer (two-sort-cut-law §7 first item closed). Λ = Log L is virtual, not genuine. Through degree 5 the virtual additive solutions form a free lattice of rank Σ t(k) with every truncation onto; the two non-extending genuine partial solutions extend virtually. Record: library/laws/cut-law-logarithm.md; findings.tsv.

**Not done.** Degree 6; a proof that truncation is always onto; a canonical basis and the positive cone. Listed in the record's §5.

**Budget.** Within the frozen bound.
