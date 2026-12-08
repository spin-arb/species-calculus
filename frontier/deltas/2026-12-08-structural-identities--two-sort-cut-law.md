claim: structural-identities--two-sort-cut-law
by: claude-code
outcome: done
evidence: library/laws/two-sort-cut-law.md; research/structural-identities/two-sort-cut-law/ (witness.py, 536 checks, 0 failures, 4/4 mutations)

**What was asked:** whether the two-sort cut law G(X+Y) ≅ G(X)·G(Y·L(X)), satisfied by S and L, characterises them (open item of cut-and-glue, PR #71).
**What I found:** it does not: with |G[1]| = 1 there are 1, 2, 5, 7, 10 solutions through degrees 1–5, all with cycle index Π(1 − x_j)^(−a_j). The law fixes exactly the marks at intransitive subgroups. What pins S down is exponentiality: the additive law F(X+Y) ≅ F(X) + F(Y·L(X)) with |F[1]| = 1 forces F ≅ C (proof by induction on regular subgroups), so S is the only solution of the form E(F). L is the only solution with no symmetric structures. The c = 2 additive analogue fails.
**What changed:** new record library/laws/two-sort-cut-law.md and its investigation directory. No surface row changed.
**What's next:** integrality of a_j; closed forms for the eight other solutions; the additive law for c ≥ 2; degree 6 needs a faster subgroup enumeration. When PR #71 merges, the cut-and-glue link can point at master.
**Caveats:** the census is exhaustive only through degree 5 (c = 1) and degree 4 (c = 2); Burnside equality shows that an isomorphism exists, without constructing one. No second reader.
**Incidents:** none
**Utility:** 2 | settles the open question of cut-and-glue, and names what actually forces the permutation structure in the decode form.
