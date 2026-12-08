# Investigation log: which species satisfy the two-sort cut law

Investigation `structural-identities--two-sort-cut-law`, mechanism `two-sort-cut-characterisation`. Append-only. Draws on (provenance only): 7f38f555ed22:library/laws/cut-and-glue.md (open PR #71, §6 second item), library/laws/two-sort-species.md at master bef7553.

## 2026-12-08 — question, rule and budget (declared at acquisition, about 01:11Z)

**Question** (lease text). Which species G with G(0) = 1 satisfy the two-sort cut law G(X+Y) ≅ G(X)·G(Y·L(X)) (cut before every point of the second sort and glue), which S and L satisfy? Classify at the cycle-index level and decide by exhaustive Burnside-ring search through small total degree whether S and L (and their products) are the only species solutions; also the additive form F(X+Y) ≅ F(X) + F(Y·L(X)) for F(0) = 0.

**How chosen.** Launch preference: derivative, context and cancellation laws for cutting a permutation's cycles into pieces and gluing them back, as in mibz2's in-block parallel decoding. The one-cut and k-hole laws, the marker forms and the classification of G′ ≅ L·G are held by `structural-identities--cut-and-glue` (live hold, PR #71); this investigation takes only the question that record leaves open in its §6: whether the two-sort law, of which G′ ≅ L·G is the linear part in Y, characterises S and L. Every bll-2013 row of frontier/surface.tsv has a first pass and bll-1998 has no freely available copy, so the coverage ordering does not redirect the choice. No dead end matches (`frontier.py evidence` for "two-sort cut", "G(X+Y)").

**Sources allowed.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9) only through locators already recorded in the library records drawn on; no new reading is planned. `bll-1998` is not read; what it states is *unknown*.

**Accuracy and completeness rule (frozen).** Every assertion carries a standing. Independently proved needs a complete written argument. Computational evidence alone does not prove a general law and is labelled as such, with its degree bound. Species isomorphism means equality in the Burnside ring B(S_n) (one sort) or B(S_n × S_m) (two sorts), tested by marks on every subgroup; this tests existence of an isomorphism, not naturality of a given map. The characterisation question is settled through degree N either by showing S and L are the only solutions with G(X) of the stated kind or by exhibiting every other solution with its marks.

**Witness design (frozen before running).** One self-contained script, `witness.py`, standard library only. (A) All subgroups of S_k, k ≤ 5, by closure under joins from cyclic subgroups; conjugacy classes; tables of marks; split into transitive and intransitive classes. (B) For a candidate G given by mark vectors in degrees < N, the two-sort law at (n, m), n + m = N, n, m ≥ 1, prescribes the mark of G_N at every subgroup of S_n × S_m; compute the right-hand side marks by enumerating the invariant (U₁, lists on V) data. (C) Exhaustive search, degree by degree through N = 5 (c = G₁ = 1) and N = 4 (c = 2), of every genuine G (nonnegative integer coefficients on transitive S_N-sets) satisfying the law at every (n, m) with n + m ≤ N, branching over the free coefficients. (D) The same for the additive law with F(0) = 0. (E) Cross-checks: S, L, products of solutions and E of additive solutions are found; the cycle index of each solution has the predicted product form. Named mutations (E in place of L in Y·L(X); nonempty lists L₊ in place of L; S tested against the additive law; the product factor G(X) dropped) must each be detected.

**Budget.** One working session inside the 4-hour lease and one integrated PR. Degree 6 only if degree 5 runs in under a minute. Anything unsettled is recorded as `unknown` or an open row.

## 2026-12-08 — results

**Method.** witness.py to the frozen design, with one change made before the first full run: the search branches only on the coefficients of transitive S_N-sets and solves the rest from the prescribed intransitive marks, which is Theorem 3.1 of the record (proved before it was used), instead of enumerating all S_N-sets. First run (degree 4): 525 checks, 0 failures. Degree 5 ran in about 80 s, dominated by the c = 2 multiplicative search to degree 4, so degree 6 was not attempted (the frozen budget allowed it only under one minute). Diagnostics added afterwards (the a-sequences of partial solutions with no extension; c = 3 for the additive law); final run 536 checks, 0 failures, 4/4 mutations detected (witness-output.txt).

**Findings.** The multiplicative law does not characterise S and L (10 solutions with |G[1]| = 1 through degree 5); every solution has product-form cycle index; the law fixes exactly the intransitive marks; the additive law with |F[1]| = 1 forces C (a group-theoretic induction on regular subgroups), so S is the only exponential solution; L is the only solution with no symmetric structures. For c = 2 the additive analogue fails. Record: library/laws/two-sort-cut-law.md; findings.tsv.

**Not done.** Degree 6; closed forms for the other solutions; integrality of a_j in general. Listed in the record's §7.

**Budget.** Within the frozen bound.
