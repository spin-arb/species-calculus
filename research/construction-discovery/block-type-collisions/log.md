# Investigation log: when do assemblies of blocks have equal type series?

Investigation `construction-discovery--block-type-collisions`, run 20261208T135458Z-e35d05, taken from the recurring synthesise claim. Append-only. Draws on (provenance only, pinned at e7d8338): library/laws/graph-blocks.md (§3, Theorem 3 and the X²/2E₂ example; §5 open item), library/laws/block-decomposition.md (Theorem 1, Corollary 5 and its series), library/laws/mark-gap-constructions.md (power-sum species P_k, Z = p_k), library/laws/series-invariant-hierarchy.md (the invisible degree-4 pair E₂² + E₄ against X·E₃ + E₂(E₂)).

## 2026-12-08 — frozen rule

Written before any proof, record or witness.

**Question.** graph-blocks §5 asks: for which pairs of block species B ≇ B̃ with B′ ≅ B̃′ do K_B and K_B̃ have equal type series? Answer it by composing three records none of which states the answer: the dissymmetry of block-decomposition (which gives K_B − K_B̃ = (B − B̃)∘R), the kernel ℚ[p₂, p₃, …] of the root equation, and the integral power-sum species of mark-gap-constructions. Deliver (1) an exact criterion; (2) a necessary condition in the least degree where the cycle indices of B and B̃ differ; (3) whether pairs exist with equal type series of assemblies, separately for Z_B = Z_B̃ and Z_B ≠ Z_B̃.

**Hypotheses fixed in advance.** Block species: B[S] = ∅ for |S| ≤ 1. Virtual species as in species-descriptions §3 / product-cancellation Corollary 5. Type series of a substitution by bll-2013 Theorem 2.15 (as located and proved in substitution-exercises d). No result of bll-1998 is used (body unread).

**Accuracy rule.** Independently proved only with the full argument in the record; computational evidence only for what witness.py checks, with its range printed; a finite check never upgrades a general claim. Whether a finitely supported pair with Z_B ≠ Z_B̃ exists is to be recorded as unknown unless proved.

**Decision rules for computation.** (i) The species-level identity B′ ≅ B̃′ for the constructed pair is checked in the E_μ basis by the Leibniz rule (exact integer arithmetic), not through cycle indices. (ii) The type series of K_B and K_B̃, computed from block-decomposition Corollary 5, must agree in every degree ≤ the frozen N = 22 while the cycle indices differ; any disagreement is a failure. (iii) Named mutations each detected: omitting the first correction term; using P₄ alone as the seed; taking the seed's type count nonzero.

**Budget.** About two hours; witness ≤ 2 minutes, standard library only.

## Exploration and attempts

1. Composition found while reading graph-blocks §3 against series-invariant-hierarchy and mark-gap-constructions: with B′ ≅ B̃′ the dissymmetry leaves K_B − K_B̃ = (B − B̃)∘R, whose type series sees Z_V only at p₂, p₃, …, each replaced by R̃(x^k) = x^k(1 + O(x)). So the question is linear algebra on leading terms plus a triangular recursion. Invisible pairs answer it trivially; the real question is pairs with Z_B ≠ Z_B̃.
2. Seed chosen before computing: V₄ = ½(P₄ − P₂²), the only degree-4 direction with type count 0 (degree 2 and 3 give none). Predicted by hand: first correction at x¹⁰ equal to the number of types of B₄′, 14.
3. First run (6 s): 340 checks, 0 failures. Corrections 14, 616, 70 350 at degrees 10, 16, 22; first matches the prediction. While writing, the sign convention of t_n in the record draft was inconsistent with the witness; fixed in the record before commit (t_n = −[x^n] of the uncorrected difference, so t₁₀ = +14). Lemma 0 (P_k′ = 0) was first checked only in the E_μ basis to k = 8; the general proof is by d/dX log H(t) = t.

## Results against the frozen rule

**Outcome.** Record library/laws/block-type-collisions.md: Theorems 1–3, Lemma 0 independently proved; Theorem 3 (b) also computational evidence to degree 22.
**Decision rule (i).** B′ = B̃′ coefficient by coefficient in the E_μ basis, for V₄ and the completed V.
**Decision rule (ii).** K̃_B = K̃_B̃ in every degree ≤ 22, with Z_B ≠ Z_B̃ in degree 4.
**Decision rule (iii).** M1 (omit t₁₀) detected at degree 10; M2 (seed P₄) and M3 (seed P₂²) detected at degree 4.
**Not settled.** Finitely supported visible pairs (unknown); pairs with B′ ≇ B̃′; isomorphism of the invisible pair's assemblies from degree 10 on.
