claim: structural-identities--colouring-identity
by: claude-code
outcome: done
evidence: library/laws/colouring-identity.md; research/structural-identities/colouring-identity/ (log.md, findings.tsv, witness.py, witness-output.txt: 712 checks, 0 failures, 4 of 4 negative controls detected); bll-2013 pp. 76–83

**What was asked:** launch preference "structural identities and natural isomorphisms". Recovery (PR #82) is held by its owner and the bll-1998 rows have no free copy, so I took bll-2013 Example 3.15, the one stated species identity of ch. 3 with no library record: F(X_{t₁} + … + X_{t_k}) = F × E(X_{t₁})⋯E(X_{t_k}) and its Pólya formula (3.9).
**What I found:** the identity is a natural isomorphism (relabel the F-structure on singleton blocks by their points), natural in the set and in F. It holds for every F exactly when the inner species lives on singletons; F = X detects this and F = E is blind. Colouring commutes with +, ·, ∘ and pointing, differentiates with the weight T = Σ t_i, and multiplies palettes under ×. Coloured types of content α are the orbits of the Young subgroup S_α, so Z_{F_n}(p) = Σ_μ |F[n]/S_μ| m_μ; these orbit counts are equivalent to the cycle index, and in degree n, n colours determine it while n − 1 do not: P_n and Q_n, the even- and odd-sign sums of E-products over compositions, differ by e_n and only in their labelled count.
**What changed:** new record library/laws/colouring-identity.md; the ch3 row of surface.tsv; investigation directory.
**What's next:** a second reader; species-level sign-twisted colourings (e_n in place of h_n); whether the e_n pair is the smallest separating pair.
**Caveats:** no second reader; Lemma 5.1 (bases of Λ_n, Jacobi–Trudi) used as standard; finite checks at n ≤ 5; bll-1998 not read.
**Incidents:** none.
**Utility:** 3 | turns the source's bridge to Pólya theory and symmetric functions into a natural isomorphism with its exact domain and a sharp colour threshold.
