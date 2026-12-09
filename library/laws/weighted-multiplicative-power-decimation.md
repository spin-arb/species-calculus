# Power-decimation positivity for two-root weighted multiplicative species: survivor #10 proved weight-multiplicative, 2-vertex open-walk models, and repeated-root obstructions

- **id:** weighted-multiplicative-power-decimation
- **kind:** law (a general power-decimation positivity criterion for two-root weighted species over any commutative monoid, in asymmetric and canonical symmetric forms; a positive rational generating function and explicit 2-vertex open-walk combinatorial model; proof that survivor #10 is weight-multiplicative, completing the two-root census; uniform proof of all ten census survivors; exact minimality of m = 4 for #10 and m = 2 for #1; infinite separation between symmetric and asymmetric decimation; an all-size, all-power Perron–Frobenius repeated-root obstruction)
- **notation:** as in [weighted-multiplicative-species](weighted-multiplicative-species.md) (WMS), [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) (WMC), [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) (WMSv) and [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) (WM10). M is a commutative monoid with monoid ring ℤ[M] and non-negative cones ℕ[M] ⊆ ℝ≥0[M] (for the census, M = {t^j : j ∈ ℕ}, ℕ[M] = ℕ[t]). For E(s) = 1 + c₁s + c₂s² with c₁ ∈ ℤ[M] and c₂ ∈ ℕ[M], P_E(x) = x² − c₁x + c₂, Δ = c₁² − 4c₂, and the power sums p_k = p_k(E) ∈ ℤ[M] satisfy p₀ = 2, p₁ = c₁ and p_k = c₁p_{k−1} − c₂p_{k−2} for k ≥ 2. For m ≥ 1, the m-th power polynomial is P_E^{(m)}(x) = x² − p_m x + c₂^m. The Chebyshev polynomials U_k ∈ ℤ[M] satisfy U₀ = 1, U₁ = c₁ and U_k = c₁U_{k−1} − c₂U_{k−2}. [t^e]f denotes the coefficient of t^e in f, and f ≥ 0 means every coefficient is non-negative. Survivor #10 is (c₁, c₂) = (3 + t + t², 2 + t + 3t²); survivor #1 is ((1 + t)², 3t²).
- **standing:** mixed, marked per assertion. Lemma 1, Theorem 2, Proposition 3, Corollary 4, Proposition 5, Proposition 6, Proposition 7 and Theorem 8 have written proofs here; Corollary 4 and Proposition 5 rest on finite exact polynomial identities checked in the witness. The status of E_* in §3 (whether every p_k(E_*) ∈ ℕ[t]) is *unknown* (computational evidence for k ≤ 200 and necklaces d ≤ 20). Finite checks: research/enrichment-and-transport/survivor-ten-power-decimation/witness.py (949 checks, 0 failures, under 2 s; 5 named mutations, each detected). No second reader.
- **statement:** (1) For any commutative monoid M and any r = 2 polynomial E(s) = 1 + c₁s + c₂s² with c₂ ∈ ℕ[M], if some m ≥ 1, N ≥ 0 and λ, μ ∈ ℝ≥0[M] satisfy λ + μ = p_m, ν := λμ − c₂^m ∈ ℝ≥0[M], p_k ∈ ℕ[M] for 1 ≤ k < N + m, and a_n := p_{n+m} − λp_n ∈ ℝ≥0[M] for N ≤ n < N + m, then p_k ∈ ℕ[M] for every k ≥ 1 and F_E is weight-multiplicative (Theorem 2(a)). In the canonical symmetric case λ = μ = p_m/2, the criterion reduces to p_m ∈ ℕ[M], p_m² − 4c₂^m = p_{2m} − 2c₂^m ∈ ℕ[M], p_k ∈ ℕ[M] for 1 ≤ k < N + m, and q_n := 2p_{n+m} − p_m p_n ∈ ℕ[M] for N ≤ n < N + m (Theorem 2(b)). (2) Integer data λ, μ, ν, a_n ∈ ℕ[M] yield a positive rational generating function and an explicit 2-vertex open-walk combinatorial model F^{M_m} ≅ F_E over ℕ[M], without closed walks or removable-cycle omissions (Proposition 3). (3) **Survivor #10 is weight-multiplicative** (Corollary 4): proved both canonically at m = 5, N = 4 (p₅² − 4c₂⁵ ∈ ℕ[t]) and by an explicit integer 2 × 2 matrix M₄ over ℕ[t] at m = 4, N = 3 with λ = 10 + 15t + 2t³ + t⁴ + 9t⁵. This settles the last open survivor of the WMS §7 two-root census: all ten survivors (#1–#10) are weight-multiplicative, and all ten satisfy Theorem 2(b) uniformly with m ≤ 7 (Proposition 5). Survivor #1 is likewise realised by a 2-vertex open-walk model at m = 2, N = 3. (4) For 2 × 2 power-decimation over ℝ≥0[t], m = 4 is exact minimal for #10, m = 2 for #1, and m = 3 for #4 (Proposition 6). (5) Symmetric half-trace and general 2 × 2 decimation are infinitely separated: E_sep(s) = (1 + (2 + t²)s)(1 + (1 + t)s) has Δ(t) = (1 − t + t²)² > 0 everywhere and a diagonal m = 1 certificate, yet [t](p_m² − 4c₂^m) = −2m(2^m − 1) < 0 for every m ≥ 1 (Proposition 7). (6) If c₁ ∈ ℕ[t] \ {0}, c₂ ∈ ℕ[t], Δ is not a square in ℝ[t], and Δ(t₀) = 0 for some t₀ > 0, then no n × n matrix over ℝ≥0[t] of any size n ≥ 1 has characteristic polynomial x^{n−2} P_E^{(m)}(x) for any m ≥ 1 (Theorem 8). Thus any weighted analogue of the Kim–Ormes–Roush theorem must require strict simplicity of the Perron eigenvalue on all of (0, ∞).
- **hypotheses:** those of WMS and WMC: weighted species of finite sets, isomorphisms preserving weight, commutative monoid M with ring ℤ[M] and cone ℕ[M], one sort (WMS Theorem 3). For r = 2, F_E is weight-multiplicative iff c₂ ∈ ℕ[M] and every p_k ∈ ℕ[M] (WMS Theorem 6). For the census and §§2–3, M = {t^j : j ∈ ℕ} so ℕ[M] = ℕ[t].
- **sources:** no new source reading. Definitions are those WMS fixed against `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), pp. 76–79 and 88. `bll-1998` was not read; whether it treats any of this is *unknown*. External, cited as standard: the Perron–Frobenius theorem (simplicity of the positive spectral radius of an irreducible non-negative real matrix) and unique factorisation in ℝ[t].
- **dependencies:** [weighted-multiplicative-species](weighted-multiplicative-species.md) Theorem 4, Theorem 6, §7 census; [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) Corollary 2, Proposition 8, §6; [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) Theorem 1, Theorem 3, §4–§5 (pinned at 0e532e1c); [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) §2–§4 (pinned at 0e532e1c).

## 1. Power-decimation positivity and 2-vertex open-walk models

Previous certificates for r = 2 sought a non-negative matrix A whose trace tr A^k matches p_k (or p_k plus a removable cycle). Because closed walks repeat, any trace certificate over ℝ≥0[t^{±1/d}] forces support closure (WMSv Theorem 1), obstructing survivors #1 and #10 at every matrix size, while removable-cycle certificates require exact spectral cancellation and integrality (WMSv Theorem 3; WM10 Theorem 1). Power-decimation instead realises the m-th power polynomial P_E^{(m)} by a 2 × 2 non-negative matrix M_m and propagates every residue class n (mod m) by **open walks** from a finite prefix. Open walks do not repeat, so neither support closure of (p_k)_{k ≥ 1} nor integrality is required.

**Lemma 1 (power-decimation identity).** *Independently proved.* Let R be any commutative ring, c₁, c₂ ∈ R, and define p₀ = 2, p₁ = c₁, p_k = c₁p_{k−1} − c₂p_{k−2} for k ≥ 2. Then for all integers n ≥ m ≥ 0,

  p_{n+m} + c₂^m p_{n−m} = p_m p_n.

In particular, setting n = m gives p_{2m} + 2c₂^m = p_m², hence p_m² − 4c₂^m = p_{2m} − 2c₂^m.

*Proof.* By induction on m. For m = 0, p_n + p_n = 2p_n = p₀p_n. For m = 1 and n ≥ 1, p_{n+1} + c₂p_{n−1} = c₁p_n = p₁p_n by definition. Assume the identity for m − 1 and m (m ≥ 1), and let n ≥ m + 1. Using p_{n+m+1} = c₁p_{n+m} − c₂p_{n+m−1} and c₂p_{n−m−1} = c₁p_{n−m} − p_{n−m+1},

  p_{n+m+1} + c₂^{m+1}p_{n−m−1}
    = c₁(p_{n+m} + c₂^m p_{n−m}) − c₂(p_{n+m−1} + c₂^{m−1}p_{n−m+1})
    = c₁p_m p_n − c₂p_{m−1}p_n = (c₁p_m − c₂p_{m−1})p_n = p_{m+1}p_n. ∎

**Theorem 2 (power-decimation positivity criterion).** *Independently proved.* Let M be a commutative monoid, E(s) = 1 + c₁s + c₂s² with c₁ ∈ ℤ[M] and c₂ ∈ ℕ[M], and p_k = p_k(E) ∈ ℤ[M].

(a) *General (asymmetric) form.* Suppose there exist integers m ≥ 1, N ≥ 0, and elements λ, μ ∈ ℝ≥0[M] such that:
1. λ + μ = p_m and ν := λμ − c₂^m ∈ ℝ≥0[M];
2. p_k ∈ ℕ[M] for 1 ≤ k < N + m;
3. a_n := p_{n+m} − λp_n ∈ ℝ≥0[M] for N ≤ n < N + m.

Then p_k ∈ ℕ[M] for every k ≥ 1, so F_E is weight-multiplicative. Moreover, setting M_m = [[λ, 1], [ν, μ]] ∈ ℝ≥0[M]^{2×2}, we have det(xI − M_m) = x² − p_m x + c₂^m, tr(M_m^k) = p_{km} for every k ≥ 1, and

  (p_{n+km}, a_{n+km})^T = M_m^k (p_n, a_n)^T    for all n ≥ 0, k ≥ 0.

(b) *Canonical symmetric (half-trace) form.* Let q_n := 2p_{n+m} − p_m p_n ∈ ℤ[M] (equivalently q_n = p_{n+m} − c₂^m p_{n−m} for n ≥ m). If p_m ∈ ℕ[M], p_m² − 4c₂^m ∈ ℕ[M] (equivalently p_{2m} − 2c₂^m ∈ ℕ[M]), p_k ∈ ℕ[M] for 1 ≤ k < N + m, and q_n ∈ ℕ[M] for N ≤ n < N + m, then p_k ∈ ℕ[M] and q_k ∈ ℕ[M] for every k ≥ N, hence p_k ∈ ℕ[M] for every k ≥ 1 and F_E is weight-multiplicative.

*Proof.* (a) For any n ≥ 0, Lemma 1 applied to n + m ≥ m gives p_{n+2m} = p_m p_{n+m} − c₂^m p_n. By definition p_{n+m} = λp_n + a_n, and

  a_{n+m} = p_{n+2m} − λp_{n+m} = (p_m − λ)p_{n+m} − c₂^m p_n
          = μ(λp_n + a_n) − c₂^m p_n = νp_n + μa_n.

Thus (p_{n+m}, a_{n+m})^T = M_m (p_n, a_n)^T for all n ≥ 0, giving the matrix-power identity by induction on k. Clearly tr M_m = λ + μ = p_m and det M_m = λμ − ν = c₂^m, so det(xI − M_m) = P_E^{(m)}(x) and tr(M_m^k) = p_{km} by Newton's identities. Now induct on n ≥ N: for N ≤ n < N + m, p_n ∈ ℕ[M] ⊆ ℝ≥0[M] by (2) and a_n ∈ ℝ≥0[M] by (3); for n ≥ N + m, p_n = λp_{n−m} + a_{n−m} ∈ ℝ≥0[M] and a_n = νp_{n−m} + μa_{n−m} ∈ ℝ≥0[M] since λ, μ, ν ∈ ℝ≥0[M]. Because p_n ∈ ℤ[M] ∩ ℝ≥0[M] = ℕ[M], every p_k lies in ℕ[M] for k ≥ 1 (combining with (2)). Since c₂ ∈ ℕ[M], WMS Theorem 6 yields that F_E is weight-multiplicative.

(b) Specialise (a) to λ = μ = p_m/2 ∈ ℝ≥0[M], so ν = (p_m² − 4c₂^m)/4 ∈ ℝ≥0[M] and q_n = 2a_n. Directly in ℤ[M], the recurrence reads

  2p_{n+m} = p_m p_n + q_n,    2q_{n+m} = (p_m² − 4c₂^m)p_n + p_m q_n,

so p_n, q_n ∈ ℕ[M] for all n ≥ N by induction without rational denominators. For n ≥ m, Lemma 1 gives p_m p_n = p_{n+m} + c₂^m p_{n−m}, so q_n = 2p_{n+m} − p_m p_n = p_{n+m} − c₂^m p_{n−m}. ∎

*Remark (m = 1).* When m = 1, condition (1) alone gives det(xI − M₁) = P_E(x), so tr(M₁^k) = p_k ∈ ℝ≥0[M] ∩ ℤ[M] = ℕ[M] for all k ≥ 1 without needing condition (3). Condition (3) is required only when m ≥ 2 to propagate the residue classes n ≢ 0 (mod m). *Check (W1):* Lemma 1, the identity p_m² − 4c₂^m = p_{2m} − 2c₂^m = Δ U_{m−1}², and both recurrences are verified for m ≤ 8 on survivor #10 and for m ≤ 4 over the two-variable monoid ring ℤ[t, u].

**Proposition 3 (positive rational generating function and 2-vertex open-walk model).** *Independently proved.* Under Theorem 2(a) with integer data λ, μ, ν ∈ ℕ[M] and a_n ∈ ℕ[M] for N ≤ n < N + m:

1. In ℤ[M][[z]],
   Σ_{k≥1} p_k z^k = Σ_{k=1}^{N−1} p_k z^k + (1, 0)(I − z^m M_m)^{−1} Σ_{n=N}^{N+m−1} z^n (p_n, a_n)^T,
   where every matrix entry and vector entry has non-negative integer coefficients in ℕ[M].
2. Let G(M_m) be the 2-vertex weighted multigraph on {1, 2} with adjacency matrix M_m (edges 1 → 1 of weight λ, 1 → 2 of weight 1, 2 → 1 of weight ν, 2 → 2 of weight μ, each monomial repeated by its integer coefficient). Define the weighted species F^{M_m} on a finite set U as the set of triples (A₁, A₂, τ) where U = A₁ + A₂ is an ordered partition with |A₁| ≥ |A₂|, d := |A₁| − |A₂|, and:
   - if d = 0, τ is the empty decoration of weight 1;
   - if 1 ≤ d < N, τ is a chosen term (with multiplicity) of p_d ∈ ℕ[M];
   - if d = N + km + r with k ≥ 0 and 0 ≤ r < m, τ = (w, η) where w is an open walk of length k in G(M_m) starting at vertex 1 and ending at vertex i ∈ {1, 2}, and η is a chosen term of p_{N+r} (if i = 1) or a_{N+r} (if i = 2).
   The weight is a chosen term of c₂^{|A₂|} times wt(τ), and transport acts on (A₁, A₂) while fixing τ. Then F^{M_m} ≅ F_E as weighted species over ℕ[M].

*Proof.* (1) Expanding (I − z^m M_m)^{−1} = Σ_{k≥0} z^{km} M_m^k, the coefficient of z^{n+km} (N ≤ n < N + m, k ≥ 0) on the right-hand side is (1, 0) M_m^k (p_n, a_n)^T = p_{n+km} by Theorem 2(a). (2) By WMS Proposition 5 and WMC Proposition 8, F_E ≅ Σ_{a≥b} φ_E(m_{(a,b)}) E_{(a,b)}, where φ_E(m_{(b,b)}) = c₂^b and φ_E(m_{(a,b)}) = c₂^b p_{a−b} for a > b. For d = N + km + r, the sum of weights of pairs (w, η) is (M_m^k)_{11} p_{N+r} + (M_m^k)_{12} a_{N+r} = (1, 0) M_m^k (p_{N+r}, a_{N+r})^T = p_d. Since transport fixes τ, each pair (A₁, A₂) of type (a, b) carries decorations of total weight c₂^b p_{a−b} (or c₂^b when a = b), forming orbits E_{(a,b)} with constant weight. By WMS Lemma 1 this agrees with F_E. ∎

*Check (W3):* the exact bivariate polynomial identity in ℤ[t][z] obtained by clearing denominators of (1) is verified for survivor #10 (m = 4, N = 3) and survivor #1 (m = 2, N = 3), and direct enumeration of all open walks in G(M_m) matches the marks and total weight c₁^n of F^{M_m}[n] for 0 ≤ n ≤ 6. Omitting the prefix 1 ≤ d < N is detected (M5).

## 2. Survivor #10 is weight-multiplicative; uniform settlement of the census

**Corollary 4 (survivor #10 is weight-multiplicative).** *Independently proved (finite polynomial identities verified exactly in W2).* Let E₁₀(s) = 1 + (3 + t + t²)s + (2 + t + 3t²)s². Then p_k(E₁₀) ∈ ℕ[t] for every k ≥ 1, so F_{E₁₀} is **weight-multiplicative**. Two proofs follow from Theorem 2:

1. *Canonical symmetric proof (m = 5, N = 4).* We have
   p₅ = 33 + 80t + 10t² + 30t³ + 30t⁴ + 31t⁵ + 25t⁶ + 20t⁷ + 10t⁸ + 5t⁹ + t¹⁰ ∈ ℕ[t],
   and
   p₅² − 4c₂⁵ = 961 + 4960t + 5780t² + 1500t³ + 2520t⁴ + 2642t⁵ + 1570t⁶ + 3060t⁷ + 2800t⁸ + 4070t⁹ + 3755t¹⁰ + 3610t¹¹ + 2785t¹² + 1980t¹³ + 1270t¹⁴ + 712t¹⁵ + 350t¹⁶ + 140t¹⁷ + 45t¹⁸ + 10t¹⁹ + t²⁰ ∈ ℕ[t]
   (every coefficient ≥ 1). Moreover p₁, …, p₈ ∈ ℕ[t] and q_n = 2p_{n+5} − p₅p_n ∈ ℕ[t] for n = 4, 5, 6, 7, 8 (in fact q₀ = 0 implies q₅ = (p₅² − 4c₂⁵) ∈ ℕ[t] automatically). Theorem 2(b) gives p_k ∈ ℕ[t] for all k ≥ 1.

2. *Minimal integer 2 × 2 realisation and 2-vertex open-walk model (m = 4, N = 3).* With p₄ = 17 + 32t + 16t³ + 9t⁴ + 12t⁵ + 6t⁶ + 4t⁷ + t⁸, set
   λ = 10 + 15t + 2t³ + t⁴ + 9t⁵ ∈ ℕ[t],
   μ = p₄ − λ = 7 + 17t + 14t³ + 8t⁴ + 3t⁵ + 6t⁶ + 4t⁷ + t⁸ ∈ ℕ[t].
   Then
   ν = λμ − c₂⁴ = 54 + 243t + 135t² + 2t³ + 42t⁴ + 2t⁵ + 16t⁶ + 52t⁷ + 129t⁸ + 102t⁹ + 41t¹⁰ + 60t¹¹ + 37t¹² + 9t¹³ ∈ ℕ[t]
   (every coefficient ≥ 2). Furthermore p₁, …, p₆ ∈ ℕ[t] and a_n = p_{n+4} − λp_n ∈ ℕ[t] for n = 3, 4, 5, 6 (every coefficient ≥ 1). By Theorem 2(a) and Proposition 3, p_k ∈ ℕ[t] for all k ≥ 1 and F_{E₁₀} is realised directly by the 2-vertex open-walk model F^{M₄} over ℕ[t] with M₄ = [[λ, 1], [ν, μ]].

*Check (W2):* every listed polynomial is recomputed from c₁, c₂ and compared coefficientwise; tr(M₄^k) = p_{4k} and (1, 0)M₄^k(p_n, a_n)^T = p_{n+4k} are verified for k ≤ 8, n ∈ {3, 4, 5, 6}. Perturbing λ by +t² is detected (M1), and lowering N to 2 is detected via [t²]a₂ = −10 < 0 (M2).

Together with WMC Proposition 3 (#2–#9) and WMSv Corollary 4 (#1), Corollary 4 completes the two-root census of WMS §7: **all ten survivors (#1–#10) are weight-multiplicative.** In fact, Theorem 2 settles all ten uniformly without searching for 3 × 3, 4 × 4 or removable-cycle certificates.

**Proposition 5 (uniform settlement of all ten census survivors, and a 2-vertex model for #1).** *Independently proved (finite identities verified in W4).* Every one of the ten census survivors satisfies the canonical symmetric criterion Theorem 2(b) at the minimal order m_sym shown below (and integer floor splitting λ = ⌊p_{m_sym}/2⌋ also satisfies ν ∈ ℕ[t] for every survivor). Each likewise satisfies Theorem 2(a) over ℕ[t] at the asymmetric order m_asym shown:

| survivor | (c₁, c₂) | m_sym | N_sym | m_asym | N_asym | integer λ at m_asym |
|---|---|---|---|---|---|---|
| #1 | ((1 + t)², 3t²) | 3 | 2 | 2 | 3 | 1 + 4t |
| #2 | (2 + t + t², 1 + 2t²) | 2 | 2 | 2 | 2 | 1 + 2t + t² + t³ |
| #3 | (2 + t + 2t², 1 + 3t²) | 2 | 2 | 2 | 2 | 1 + 2t + t² + 2t³ |
| #4 | (2 + 2t + t², 3t + 3t²) | 7 | 4 | 3 | 10 | t + 4t³ + 8t⁴ + 5t⁵ |
| #5 | (2 + 2t + t², 1 + 3t²) | 2 | 0 | 2 | 0 | 1 + 4t + t² + 2t³ |
| #6 | (2 + 2t + t², 1 + t + 3t²) | 2 | 0 | 2 | 0 | 1 + 3t + t² + 2t³ |
| #7 | (3 + t + t², 1 + 3t²) | 2 | 2 | 2 | 2 | 3 + 3t + t³ |
| #8 | (3 + t + t², 1 + t + 3t²) | 3 | 2 | 2 | 3 | 5 + 2t |
| #9 | (3 + t + t², 2 + 3t²) | 3 | 0 | 2 | 3 | 1 + 2t + t² + t³ + t⁴ |
| #10 | (3 + t + t², 2 + t + 3t²) | 5 | 4 | 4 | 3 | 10 + 15t + 2t³ + t⁴ + 9t⁵ |

In particular, survivor #1 has the 2-vertex integer decimation matrix

  M₂ = [[1 + 4t, 1], [4t³(1 + t)², 4t³ + t⁴]] ∈ ℕ[t]^{2×2}

at m = 2, N = 3 (det(xI − M₂) = x² − p₂x + 9t⁴), giving a direct 2-vertex open-walk model F^{M₂} ≅ F_{E₁} over ℕ[t] without the 4 × 4 removable cycle and walk omission of WMSv Corollary 4.

## 3. Exact minimality and general obstructions

**Proposition 6 (exact minimality of m for #10, #1 and #4).** *Independently proved (bounds verified in W5).*

1. *Survivor #10:* no matrix of any size over ℝ≥0[t^{±1/d}] has characteristic polynomial x^{n−2} P_{10}^{(m)}(x) for m = 1 or m = 2; no 2 × 2 matrix over ℝ≥0[t] has characteristic polynomial P_{10}^{(3)}(x); and symmetric half-trace fails at m = 4. Thus m = 4 is exact minimal for 2 × 2 power-decimation over ℝ≥0[t], and m = 5 is exact minimal for symmetric half-trace.
2. *Survivor #1:* no matrix of any size over ℝ≥0[t^{±1/d}] realizes P₁^{(1)}, and symmetric half-trace fails at m = 2. Thus m = 2 is exact minimal for 2 × 2 power-decimation over ℝ≥0[t], and m = 3 is exact minimal for symmetric half-trace.
3. *Survivor #4:* no 2 × 2 matrix over ℝ≥0[t] realizes P₄^{(2)}, so m = 3 is exact minimal for 2 × 2 power-decimation over ℝ≥0[t] (and m = 7 for symmetric half-trace).

*Proof.* (1) For m ∈ {1, 2}, a matrix A with charpoly x^{n−2} P_{10}^{(m)}(x) has tr A^k = p_{mk}. At m = 1, [t]tr A² = [t]p₂ = 4 > 0 while [t²]tr A⁴ = [t²]p₄ = 0; at m = 2, [t]tr A = [t]p₂ = 4 > 0 while [t²]tr A² = [t²]p₄ = 0. Both contradict WMSv Theorem 1 (support closure). At m = 3, any 2 × 2 matrix over ℝ≥0[t] with charpoly P_{10}^{(3)} has diagonal λ, μ ∈ ℝ≥0[t] summing to p₃ = 9 + 12t + 0t² + 7t³ + 3t⁴ + 3t⁵ + t⁶ and satisfying λμ − c₂³ ∈ ℝ≥0[t]. Since [t²]p₃ = 0, non-negativity forces [t²]λ = [t²]μ = 0, so [t²](λμ) = ([t]λ)(12 − [t]λ) ≤ 36 < 42 = [t²]c₂³, a contradiction. At m = 4, [t³](p₄² − 4c₂⁴) = −64 < 0.

(2) For #1 at m = 1, [t]p₁ = 2 > 0 while [t²]p₂ = 0 contradicts WMSv Theorem 1. At m = 2, [t⁴](p₂² − 4c₂²) = −2 < 0.

(3) For #4, p₂ = 4 + 2t + 2t² + 4t³ + t⁴ and c₂² = 9t² + 18t³ + 9t⁴. Write λ_i = [t^i]λ and μ_i = [t^i]μ = [t^i]p₂ − λ_i ∈ [0, [t^i]p₂]. On [0, 4] × [0, 2], the bilinear function λ₀(2 − λ₂) + λ₂(4 − λ₀) is maximised at the corners, with maximum 8 attained only at (4, 0) and (0, 2); meanwhile λ₁(2 − λ₁) ≤ 1 with equality iff λ₁ = 1. Hence [t²](λμ) ≤ 8 + 1 = 9 = [t²]c₂², forcing λ₁ = μ₁ = 1 and (by symmetry between λ and μ) λ₀ = 4, λ₂ = 0, μ₀ = 0, μ₂ = 2. Then [t³](λμ) = 4μ₃ + 1·2 ≤ 4·4 + 2 = 18 = [t³]c₂², forcing μ₃ = 4, λ₃ = 0. Finally [t⁴](λμ) = 4μ₄ + 1·4 ≤ 4·1 + 4 = 8 < 9 = [t⁴]c₂², a contradiction. ∎

**Proposition 7 (infinite separation of symmetric and asymmetric decimation; asymmetry of the initial cone).** *Independently proved (verified in W6).*

1. Let E_sep(s) = (1 + (2 + t²)s)(1 + (1 + t)s) = 1 + (3 + t + t²)s + (2 + 2t + t² + t³)s². Then Δ(t) = (1 − t + t²)² > 0 for all t ∈ ℝ, and E_sep is weight-multiplicative with the m = 1 diagonal 2 × 2 certificate M₁ = diag(2 + t², 1 + t) (λ = 1 + t, μ = 2 + t², ν = 0; tr M₁^k = p_k ∈ ℕ[t]). Yet the canonical symmetric condition p_m² − 4c₂^m ∈ ℕ[t] fails for **every** m ≥ 1, with
   [t](p_m² − 4c₂^m) = −2m(2^m − 1) < 0.
   Moreover, for λ = 1 + t at m = 1, the companion-cone sequence a_n = p_{n+1} − λp_n = (1 − t + t²)(2 + t²)^n has [t]a_n = −2^n < 0 for every n ≥ 0, confirming that at m = 1 the trace identity tr(M₁^k) = p_k strictly outperforms the companion-cone condition.
2. For m ≥ 2, condition (1) of Theorem 2(a) is symmetric in (λ, μ) while condition (3) is not. For survivor #10 at m = 4, λ_bad = 16 + 27t + 4t³ + 4t⁴ + 2t⁵ + 6t⁶ satisfies μ_bad = p₄ − λ_bad ∈ ℕ[t] and λ_bad μ_bad − c₂⁴ ∈ ℕ[t], yet [t⁰]a_n = −15 < 0 for every n ≥ 0 because λ_bad(0) = 16 = α(0)⁴. Swapping to λ = μ_bad (so λ(0) = 1 = β(0)⁴) yields a_n ∈ ℕ[t] for all n ≥ 8.

*Proof.* (1) With α = 2 + t² and β = 1 + t, p_m² − 4c₂^m = (α^m − β^m)². Modulo t², α^m ≡ 2^m and β^m ≡ 1 + mt, so α^m − β^m ≡ (2^m − 1) − mt (mod t²), whose square has t-coefficient −2m(2^m − 1) < 0. Likewise a_n = (α − β)α^n = (1 − t + t²)(2 + t²)^n ≡ 2^n − 2^n t (mod t²). (2) At t = 0, p_k(0) = 2^k + 1, so p_{n+4}(0) − 16p_n(0) = (2^{n+4} + 1) − 16(2^n + 1) = −15 for all n ≥ 0. The swapped certificate at N = 8 is a finite check (W6; unswapped rejected in M3). ∎

Finally, power-decimation cannot reach every irreducible two-root polynomial whose discriminant touches zero on (0, ∞); in fact, no non-negative matrix of any size and any power can.

**Theorem 8 (all-size, all-power Perron–Frobenius repeated-root obstruction).** *Independently proved.* Let E(s) = 1 + c₁s + c₂s² with c₁ ∈ ℕ[t] \ {0} and c₂ ∈ ℕ[t]. Suppose Δ(t) = c₁(t)² − 4c₂(t) is not a square in ℝ[t] and Δ(t₀) = 0 for some real t₀ > 0. Then for **every** power m ≥ 1 and **every** size n ≥ 1, no n × n matrix A(t) over ℝ≥0[t] has characteristic polynomial x^{n−2} P_E^{(m)}(x). In particular, no 2 × 2 power-decimation over ℝ≥0[t] exists for any m ≥ 1.

*Proof.* Step 1: P_E^{(m)}(x) = x² − p_m(t)x + c₂(t)^m is irreducible in ℝ[t][x] for every m ≥ 1. Its discriminant is D_m(t) = p_m(t)² − 4c₂(t)^m = Δ(t) U_{m−1}(t)² (in the splitting field with roots α, β, (α^m − β^m)² = (α − β)²((α^m − β^m)/(α − β))²). At t₀ > 0, c₁(t₀) > 0 since c₁ ∈ ℕ[t] \ {0}, and Δ(t₀) = 0 gives c₂(t₀) = r² where r := c₁(t₀)/2 > 0. By induction on the recurrence U_k(t₀) = 2r U_{k−1}(t₀) − r² U_{k−2}(t₀) with U₀(t₀) = 1, U₁(t₀) = 2r, we obtain U_{m−1}(t₀) = m r^{m−1} > 0, so U_{m−1} ≢ 0. Because ℝ[t] is a UFD and Δ is not a square in ℝ[t], D_m = Δ U_{m−1}² is not a square in ℝ[t], so the monic quadratic P_E^{(m)}(x) is irreducible in ℝ[t][x].

Step 2: Suppose A(t) ∈ ℝ≥0[t]^{n×n} has det(xI − A(t)) = x^{n−2} P_E^{(m)}(x). Since every entry of A(t) has non-negative real coefficients and t₀ > 0, an entry A_{ij}(t) is the zero polynomial iff A_{ij}(t₀) = 0. Hence A(t) and the non-negative real matrix A(t₀) have the exact same directed graph and strongly connected components S₁, …, S_ℓ. Ordering the components topologically gives det(xI − A(t)) = ∏_{j=1}^ℓ det(xI − A_{S_j}(t)) in ℝ[t][x].

Step 3: Since P_E^{(m)}(x) is irreducible in ℝ[t][x], it divides det(xI − A_S(t)) for a single strongly connected component S, and every other factor is a power of x. Because deg P_E^{(m)} = 2, |S| ≥ 2, so A_S(t₀) is an irreducible non-negative real matrix with characteristic polynomial x^{|S|−2}(x − r^m)² and positive spectral radius ρ(A_S(t₀)) = r^m > 0. By the Perron–Frobenius theorem, the spectral radius of an irreducible non-negative real matrix with positive spectral radius is a simple root of its characteristic polynomial (algebraic multiplicity 1), contradicting algebraic multiplicity 2. ∎

*Remark (Puiseux extension).* The same proof extends verbatim to ℝ≥0[t^{±1/d}] whenever Δ has a non-zero complex root of odd multiplicity (so Δ(u^d) remains non-square in ℝ[u]).

**Example (implication for a weighted Kim–Ormes–Roush converse).** Let E_*(s) = 1 + (4 + 4t + 4t²)s + (3 + 10t + 10t² + 10t³ + 3t⁴)s². Then Δ(t) = 4(1 − t)²(1 + t²) vanishes at t₀ = 1 and has simple roots ±i, so Δ is not a square in ℝ[t] (nor in ℝ[t^{1/d}]). By Theorem 8, no matrix of any size over ℝ≥0[t^{±1/d}] realizes P_{E_*}^{(m)} for any m ≥ 1. Yet E_* has non-negative power sums p_k(E_*) ∈ ℕ[t] for all k ≤ 200 and non-negative necklace components a_d(E_*) ∈ ℕ[t] for all d ≤ 20 (W7; whether p_k(E_*) ∈ ℕ[t] for all k ≥ 1 is *unknown*). Notice that E_* satisfies strict Perron separation on (0, 1) ∪ (1, ∞) and real non-negative roots on all of [0, ∞), failing simplicity only at t₀ = 1. Thus any weighted analogue of the Boyle–Handelman or Kim–Ormes–Roush realisation theorem (WMC §6, WM10 §4) must include strict simplicity of the Perron root at every t > 0 as a hypothesis.

## 4. Open

- *Unknown.* Whether every weight-multiplicative two-root species E with Δ(t) > 0 on all of (0, ∞) admits a 2 × 2 power-decimation certificate (Theorem 2(a)) for some m ≥ 1. Note that Δ(t) > 0 on [0, ∞) alone is not sufficient for weight-multiplicativity: c₁ = 4 + t², c₂ = 3 + 2t + t² has Δ(t) = 4(1 − t)² + t⁴ > 0 on [0, ∞) yet [t]p₂ = −4 < 0 (mutation M4).
- *Unknown.* Whether E_* = 1 + (4 + 4t + 4t²)s + (3 + 10t + 10t² + 10t³ + 3t⁴)s² is weight-multiplicative (p_k ∈ ℕ[t] for k ≤ 200, necklaces a_d ∈ ℕ[t] for d ≤ 20). If it is, Theorem 8 separates weight-multiplicativity from all-power non-negative matrix realisability over ℝ≥0[t^{±1/d}].
- *Unknown.* Whether P₁₀(x)(x² + t) itself admits a removable-cycle matrix certificate over ℕ[t] of size ≥ 5 (the open question of WM10 §4 and WMSv §4.1). That question is no longer needed to decide whether survivor #10 is weight-multiplicative, which Corollary 4 settles in the affirmative.
- *Unknown.* Power-decimation analogues for r ≥ 3 controlling all monomial symmetric functions φ_E(m_λ), not only power sums.
- *Pointers for follow-up (not edited here; held or outside this investigation's paths).* [weighted-multiplicative-species](weighted-multiplicative-species.md) §7 and §9, [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) §6, [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) §4–§5 and [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) §4 can now note that survivor #10 is proved weight-multiplicative by Corollary 4 here, completing the two-root census.
