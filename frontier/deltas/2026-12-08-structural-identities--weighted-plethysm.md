claim: structural-identities--weighted-plethysm
by: claude-code
outcome: done
evidence: library/laws/weighted-plethysm.md; research/structural-identities/weighted-plethysm/ (log.md, findings.tsv, witness.py: 49 checks, 14 128 cycle-index coefficients at total size ≤ 5, 0 failures, 3 negative controls rejected and 1 positive control passed); bll-2013 pp. 79–80, 88–90, 106

**What was asked:** launch preference "structural identities and natural isomorphisms". Recovery (PR #71) is held by its owner and the bll-1998 rows have no free copy, so I took the open item two deltas of 7 December named next: the full proof of the weighted multisort plethysm Z_{F(G)} = Z_F((Z_G)_ℓ), which the source states for two sorts and defers to an unadmitted reference, and on which derivative-calculus Theorem 8.1 (c) was conditional.
**What I found:** it holds for weighted m-sort F and k-sort G over any commutative ℚ-algebra. The proof reads a cycle index as the exponential series of "structures with a fixing automorphism"; substitution then splits over the cycles of the induced permutation of classes into ℓ-cyclic G-structures, whose series is (1/ℓ)(Z_{G⁺})_ℓ by distinguishing one class (the weight u(γ₀)^ℓ is a ring power, cycle lengths multiplied by ℓ). The outer structure sums out as a function of cycle type and reassembles Z_F. G(0) = 0 is idle: the identity holds with G⁺ = G − G(0). The type and generating series follow by specialisation.
**What changed:** new record library/laws/weighted-plethysm.md; dated closing notes in weighted-multisort-operations.md (§9.1, §10) and derivative-calculus.md (§7, §8), no prior verdict changed; the ch3 row of surface.tsv; investigation directory.
**What's next:** whether the decomposition lifts to a natural isomorphism of weighted species (record §8); a second reader for this record and for derivative-calculus §8.
**Caveats:** no second reader; finite checks at total size ≤ 5 (≤ 3 with graphs or three sorts); bll-1998 not read.
**Incidents:** none.
**Utility:** 3 | turns a deferred, source-stated identity into a local proof in full multisort weighted generality and removes the one condition in the derivative calculus.
