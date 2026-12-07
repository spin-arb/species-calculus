claim: structural-operations--structured-words-and-complexes
by: claude-code
outcome: done
evidence: library/laws/structured-words-and-complexes.md; research/structural-operations/structured-words-and-complexes/ (log.md, findings.tsv, witness.py: 2131 finite checks, 0 failures); bll-2013 pp. 51–55, 72–73 (Ex. 2.57–2.59 image-checked)

**What was asked:** self-chosen under lead 4 of docs/campaigns/2026-12-07.md, the rest of 2013 ch. 2 (a preference swarm for the 7 December leads): the last uncited units, §2.3.2 as a locator and Ex. 2.57–2.59. Leads 2, 3 and the 1998 half of 5 need `bll-1998`, which has no freely available copy.
**What I found:** fix F^<m>[σ] = Z_{F_m}(fix σ, fix σ², …) for every species, by a fixed-orbit lemma for commuting actions, so Z_{F^<m>} = Z_{F_m}(θ₁, θ₂, …) Z_E with diagonal operators θ_k. F^<m> ≅ F^<m>₊·E, F^<m>(x) = e^x Σ b_{m,k} x^k/k! and F̃^<m>(x) = (1 − x)⁻¹ Σ a_{m,k} x^k, with b, a the types of F × E₊^k and F × E_k(E₊). Ex. 2.59 b follows with the Ex. 2.50 a recursion; 2.59 a is its F = L case. Ex. 2.57 a is false as stated: C^[m] and ℘ □ ℘^[m+1] differ on a one-element set for every m. The correct law is E·C^[m] ≅ ℘ □ ℘^[m+1], as in Ex. 2.56 a. Ex. 2.57 b then fails for C^[m] (41 at id₄, m = 1). P_m has degree m + 1 and is integral only in the binomial basis, with infinitely many monomials.
**What changed:** one library record, an investigation log, findings.tsv (6 rows), witness.py. The bll-2013 ch2 row of frontier/surface.tsv is recounted: 66 of 66 units cited by library/ records (was 62).
**What's next:** 2013 ch. 2 is complete at citation level; ch. 1's open examples and exercises (1.1, 1.2, Ex. 1.3–1.5, 1.7, 1.9, 1.20–1.22) are now the least-covered freely available 2013 range. Whether bll-1998 states Ex. 2.57 with the factor E is unknown.
**Caveats:** no second reader. Only Ex. 2.57–2.59 were image-checked; the other locators were read in extracted text. bll-1998 and the exercise's reference [74] were not read.
**Incidents:** none. A sort-key slip in the witness gave transient failures before the fix (log).
**Utility:** 3 | finishes 2013 ch. 2 and corrects a misstated exercise with its smallest counterexample.
