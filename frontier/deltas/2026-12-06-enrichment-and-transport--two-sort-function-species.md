claim: enrichment-and-transport--two-sort-function-species
by: claude-code
outcome: done
evidence: library/laws/two-sort-function-species.md; research/enrichment-and-transport/two-sort-function-species/ (log.md, findings.tsv, first-derivation.md, witness.py: 5983 finite checks, 0 failures); frontier/surface.tsv row ch3; bll-2013 pp. 84-107 (pp. 105, 107 also as page images)

**What was asked:** take one, preferring the thinnest chapters against the new surface denominators. ch3 was thinnest (12/35), and I took its two-sort block.
**What I found:** a concurrent hold (#27, two-sort-species) covered the same exercises under another mechanism name. My independent derivation agrees with it on every shared result but one. Ex. 3.17 b is false when ε(Y) and ℘[2](X) are read as substitutions and needs E(X)·ε(Y) and ℘[2](X)·E(Y); #27 adopts that reading without saying so. New results:
- a proof of (3.15 a, c);
- t_{Y;y}F(x) = F(x,y) if and only if F is Y-free;
- the polynomiality of B(X,T) (Ex. 3.27); "degree" there must mean number of children;
- the equivalence of the two descriptions of multisort species.
**What changed:** a complement record cross-linked to two-sort-species, with a concordance table, and the surface row ch3, now 30 of 35 treated with #27 and #28 (this PR adds Ex. 3.27).
**What's next:** the weighted block of the ch3 exercises (3.1-3.6, 3.8, 3.9, 3.13) and 3.19 b-3.22. ch2 is now the thinnest bll-2013 row. Two process points: mechanism names should name exercise ranges canonically so admission catches overlap; and the inventory should count treated units, not mentions.
**Caveats:** no second reader. The concordance is an independent re-derivation, not a review of #27. bll-1998 not read.
**Incidents:** none. The overlap was a duplicated effort, found by peer message.
**Utility:** 2 | an independent cross-check of #27, one correction to it, and the remaining two-sort exercise.
