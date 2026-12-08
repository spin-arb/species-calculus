# enrichment-and-transport--weighted-multiplicative-survivor-ten: investigation log (append-only)

## 2026-12-08 14:00Z: question, scope, frozen rules

**Question.** Run 20261208T135458Z-e35d05, with a preference for enrichment-and-transport. The open item left by weighted-multiplicative-survivors (#147, pinned at e7d8338) §5: is census survivor #10, E₁₀ = 1 + (3 + t + t²)s + (2 + t + 3t²)s², weight-multiplicative? A concurrent hold (wm-survivors-second-reading) owns the survivors record, so this investigation writes a separate record, library/laws/weighted-multiplicative-survivor-ten.md, and does not edit the survivors record or weighted-multiplicative-species.

**Sources.** No new source reading. Definitions are those of weighted-multiplicative-species (WMS), fixed against `bll-2013` pp. 76–79 and 88 (SHA-256 8367784c…445b9), and the certificates of weighted-multiplicative-certificates (WMC) and weighted-multiplicative-survivors (WMSv). `bll-1998` is not freely available; nothing is asserted about it.

**Hypotheses.** For r = 2, F_E is weight-multiplicative iff c₂ ∈ ℕ[t] and every p_k ∈ ℕ[t] (WMS Theorem 6). WMSv Theorem 3 (removable cycle) as written there.

**Plan.** Replace the matrix search by a search over path matrices of a rome (a set of vertices meeting every cycle): for an ℕ[t]-weighted digraph with rome R, det(I − zA) = det(I − F(z)), where F_{ij}(z) is the generating function of paths from i to j through no other rome vertex. Conversely any |R| × |R| matrix F over z·ℕ[t][z] is realised by a graph (subdivide each path monomial). So a certificate of E₁₀(x⁴ − t²) exists iff some F over z·ℕ[t][z] has det(I − F(z)) = (1 − c₁z + c₂z²)(1 − t²z⁴). This is a polynomial identity with few unknowns for |R| = 2, 3.

**Accuracy rule (frozen).** "Proved" only for an argument written in the record. A certificate counts once its characteristic polynomial (or the determinant identity of the rome reduction, together with a proof of that reduction) is verified exactly in the witness. Failed searches are exploratory and never evidence of non-existence. #10 is never called weight-multiplicative on finite p_k alone.

**Witness rule (frozen).** witness.py: pure Python standard library, exact integer polynomial arithmetic, self-contained; passes when every check passes and every named mutation is detected.

**Budget.** About two and a half hours, to 16:30Z (lease to 17:56Z).

## 14:05Z: attempt 1, rome annealing (exploratory, outside the repository)

Simulated annealing over 3 × 3 and 5 × 5 rome matrices F(z) over ℕ[t][z] with an exact integer objective (Kronecker-encoded determinants). The 3 × 3 runs drifted to entries with large cancelling multiplicities. The 5 × 5 runs, seeded with the layer design below and capped at multiplicity 2, did not improve on their seed (L1 error 148 weighted) in 10 minutes × 6 runs. As a sanity check, the same code did not find survivor #1's certificate in 90 s either, so it is a weak search; nothing is concluded from it. Package installation was refused in this environment, so no ILP or SAT solver was available.

## 14:10Z: attempt 2, layer analysis (the useful route)

Write A = A₀ + tA₁ + ⋯ and N_k = p_k + q_k. Then Σ_k [t]N_k z^k/k = tr(zBA₁) with B = (I − zA₀)^{−1}, and the t²-layer is tr(zBA₂) + tr((zBA₁)²)/2. For a reducible core (X loop ⊔ bouquet Y), every weight-t channel through Y factors through Y, so its contribution to the t²-layer is rank one: h(z)²/(1 − 2z)², where h = z − (1 − 2z)P and P counts the isolated weight-t cycles. A channel through X would give a pole at 1 in z/(1 − 2z), which is impossible. Enumerating P (p₁ = 1, p_j ≤ 2p_{j−1}, degree ≤ 7): the t²-layer gap 2L₂ − h²/(1 − 2z)² − Σ_iso is non-negative for many P. P = z + 2z² leaves exactly 2z + 4z⁵/(1 − z), which is U plus two t²-channels of length 5 through X. That gives a design exact to t² (det − Q = O(t³)), contradicting the impression that layer 2 obstructs.

Layer 3: in rome form (X, Y, Z, W₁, W₂, weight-0 part diag(z, 2z, 0, 0, 0)), the t³-residual of the determinant is R₃ = 2z³ − 2z⁴ − 4z⁵ − 2z⁶ + 2z⁷ + 4z⁸ once an X–Y cycle pair (X→Y: tz², Y→X: 2t²z³) is added. Without it, R₃(1) = 2, a negative residue, which needs exactly those mixed cycles. With it, R₃(1) = R₃(1/2) = 0 and R₃ = (1 − z)(1 − 2z)·2z³(1 + z)(1 + z + z²): pure t³-cycles. The 80-vertex realisation is A₃ of record Proposition 5 (witness W4).

Lemma (record Lemma 4): a layer is cancellable by diagonal additions iff r = R/((1 − z)(1 − 2z)) ≥ 0 and −R(1) ≥ 0. Greedy continuation, with t³-cycles at Z or at W₁: layer 4 is cancellable (r = 2z⁵ + 12z⁶ + 38z⁷ + ⋯ ≥ 0, −R(1) = 12). After the canonical layer-4 choice, layer 5 has −R(1) = −2, so it needs new X–Y cycles; the greedy was stopped there. The full determinant of the isolated-cycle design has t-degree 43 and z-degree 67 against Q's 4 and 6. Without consolidating cycles onto shared rome vertices, the layer process does not terminate.

## 14:20Z: attempt 3, component reduction

Q = P(1 − tz²)(1 + tz²) with P irreducible (its discriminant 1 + 2t − 5t² + 2t³ + t⁴ is not a square). Strongly connected components multiply determinants, so a certificate is strongly connected on its cycles or splits off one weight-t two-cycle, leaving a certificate of P_E(x)(x² + t). x² + t is itself removable with the sign ε = −1, because [t]p₂ = 4 ≥ 2·2 (record Theorem 1). So the smaller target, det = P(z)(1 + tz²), of z-degree 4, suffices by itself. Annealing on a 4-vertex rome for it, seeded with the layer design and also unseeded, found nothing in 8 runs × 8 minutes (exploratory).

## 14:45Z: verdict (frozen)

Proved and written in the record: Theorem 1, with several removable factors of either sign; Proposition 2, the component reduction to P_E(x)(x² + t); Proposition 3, the forced local structure; Lemma 4, the layer criterion. Exact finite identity: Proposition 5, A₃ exact mod t⁴ (W4). Survivor #10 stays *unknown*. Handoff: find a certificate of P_E(x)(x² + t), whose determinant is 1 − (3 + t + t²)z + (2 + 2t + 3t²)z² − (3t + t² + t³)z³ + (2t + t² + 3t³)z⁴, or a strongly connected certificate of P_E(x)(x⁴ − t²). Start from the layer design of Proposition 5 and consolidate its isolated cycles onto shared rome vertices. Alternatively, prove a weighted realisation theorem of Kim–Ormes–Roush type. All searches here are exploratory and are not evidence of non-existence. No second reader.

**Witness.** 990 checks, 0 failures, under 1 s; 4 mutations detected (witness-output.txt).
