# dissymmetry-trees — investigation log

Claim: species-foundations--dissymmetry-trees (programme species-foundations), session 96f9b61044af. Opened 2026-12-06 from base e53d51c.

**Question (frozen before work).** Independently prove and machine-check a natural bijection A + A^→ ≅ A^• + A^- for trees, and derive Otter's formula and the unlabelled counts from it; bll-1998 ch. 4 row of frontier/surface.tsv has no record. **Budget:** one witness script, one library record. **Stop test:** bijection + naturality verified for n ≤ 7 labelled; Otter counts equal independent enumeration for n ≤ 8.
**Rationale for choice.** All 14 rows of surface.tsv read "unknown"; a peer holds the denominator investigation (species-foundations--coverage-denominators); ch. 4, ch. 5 and app. 1 of bll-1998 have no record in library/ or research/. Dissymmetry chosen as the smallest self-contained piece of ch. 4.
**Source access.** bll-1998 not accessible: nothing from it was read. The row's title is the only anchor.

**Attempts.**
1. Direct centre map, first draft: central arcs were treated like inward arcs (tail ↦ vertex). Counting n=2 by hand showed this is consistent (two arcs ↦ two vertices). Accepted.
2. Witness first run: 160 542 checks, 0 failures; cleaned dead code (unused rooted-form enumerator, a stale `if False` branch) and re-ran, same result.

**Honest limits.** The unlabelled sequence for n = 9..12 is not independently enumerated here (n ≤ 8 is); it is compared with the sequence from memory. Equivariance is exhaustive only for n ≤ 5.
