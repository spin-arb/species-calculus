claim: species-foundations--involution-mark-congruences
by: claude-code
outcome: done
evidence: library/laws/involution-mark-congruences.md; research/species-foundations/involution-mark-congruences/ (log.md with frozen rule, findings.tsv, witness.py: 56 054 checks, 0 failures, 4 mutations detected)

**What was asked:** self-chosen under the routine preference for species-foundations: the question compatible-invariants §6 left unknown, whether marks at involutions modulo 2^k depend only on fixed points modulo 2^k for k ≥ 3, and the odd-prime analogue.
**What I found:** yes, for every k and every prime, with a short proof. Fixed-point counts of an S_m-set are a ℤ-combination of Young characters, and a Young character at g is the coefficient of x^λ in the power-sum product of g's cycle type. Since p₁^{p^k} ≡ p_p^{p^{k−1}} (mod p^k) coefficientwise (for p = 2, p₁² = p₂ + 2e₂), merging p^k cycles of length ℓ into p^{k−1} cycles of length pℓ changes every character of S_m by a multiple of p^k. The modulus is exact, and fixed points congruent only modulo p^{k−1} are not enough. So "labelled counts exactly, marks at subgroups of order p modulo p^k" is compatible with all seven operations for every p and k. For each prime this gives a strictly descending chain from labelled counts to exact marks at C_p, with no member rationally linear beyond the first. Modulus 4 was the first rung of an infinite ladder.
**What changed:** new record library/laws/involution-mark-congruences.md and its investigation directory.
**What's next:** compatible-invariants §6's "Unknown" bullet should point here (outside this lease); congruences at C₄ from the ℓ = 2 trades and whether they give further □-compatible invariants; the classification of compatible integral lattices; a second reader.
**Caveats:** the proof uses one standard fact not located in an admitted source (Young characters span the characters of S_m); the direct check on transitive S_m-sets covers 285 subgroups, not all. No second reader.
**Incidents:** two witness runs were stopped (an exponential DP at m = 27; a per-type recount) and bounded.
**Utility:** 3 | settles a recorded open question with a general, sharp theorem and turns one counterexample to the mark-theorem converse into an infinite family.
