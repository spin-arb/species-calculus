# Strided power-matrix certificates: survivor #10 is weight-multiplicative, direct walk models, and root-crossing obstructions

- **id:** weighted-multiplicative-strided-certificates
- **kind:** law (strided positive-recurrence and 2 × 2 matrix certificates over any commutative monoid, parity-rounding and direct combinatorial walk models without subtraction, proof that survivor #10 is weight-multiplicative with its exact stride profile, uniform certification of the entire WMS §7 census, necessary spectral conditions, local obstructions and a strict three-way certificate hierarchy, and a Perron–Frobenius root-crossing obstruction ruling out rational/integral matrix and monomial removable-cycle certificates even when all necklaces are non-negative)
- **notation:** as in [weighted-multiplicative-species](weighted-multiplicative-species.md) (WMS), [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) (WMC), [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) (WMSv) and [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) (WMS10). M is a commutative monoid, ℤ[M] its monoid ring with basis [m], ℕ[M] elements with non-negative integer coefficients, and ℝ_{≥0}[M] elements with non-negative real coefficients. For E(s) = 1 + c₁s + c₂s² ∈ ℕ[M][s], P_E(x) = x² − c₁x + c₂, Δ = c₁² − 4c₂, p_k = φ_E(p_k) (p₀ = 2, p₁ = c₁, p_k = c₁p_{k−1} − c₂p_{k−2}), and P_E⁽ᵐ⁾(x) = x² − p_m x + c₂^m is the m-th power polynomial. Write D_m := p_m² − 4c₂^m and b_{m,k} := 2p_{k+m} − p_m p_k in ℤ[M]. For monomial weights M = (t^ℕ, ·), ℕ[M] = ℕ[t], [t^e]f is the coefficient of t^e, and f ≥ g means f − g ∈ ℕ[t] (or ℝ_{≥0}[t] where stated). Survivor #10 is E₁₀ = 1 + (3 + t + t²)s + (2 + t + 3t²)s².
- **standing:** mixed, marked per assertion. Theorems 1, 2, 6 and Propositions 4, 5, 7 have written proofs here. Corollary 3 rests on Theorems 1–2 and exact finite polynomial/matrix identities checked in the witness. Finite checks: research/enrichment-and-transport/strided-power-certificates/witness.py (4 981 checks, 0 failures, about 3.6 s; 5 named mutations M1–M5, each detected). No second reader. *Concurrent same-swarm reconciliation:* while this PR (#158, head `1d8dc3c`, opened 02:37Z) awaited CI, peers merged [weighted-multiplicative-shifted-removable-factors](weighted-multiplicative-shifted-removable-factors.md) (#157), [weighted-multiplicative-survivor-ten-positivity](weighted-multiplicative-survivor-ten-positivity.md) (#159) and [weighted-multiplicative-power-decimation](weighted-multiplicative-power-decimation.md) (#160), independently proving survivor #10 weight-multiplicative; in particular #160 independently derived the symmetric/asymmetric strided recurrence (its Theorem 2), survivor #10 at m = 5 and m = 4 (its Corollary 4) and the Perron–Frobenius repeated-root obstruction over ℝ_{≥0}[t] when Δ is non-square in ℝ[t] (its Theorem 8). This record records the independent agreement and retains its own trace-boundary/parity-rounding formulation, full 895-pair census classification, circle-dominance necessity, strict three-way separation E_sep, and unconditional monomial removable-cycle refutation E_irr (Theorem 6(b) and Proposition 7).
- **statement:** (1) **Strided positive-recurrence certificate (Theorem 1; independently proved in #160 Theorem 2(b)):** over any commutative monoid M, if for some stride m ≥ 1 and threshold k₀ ≥ 0 we have c₂, p_m, D_m ∈ ℕ[M], p_k ∈ ℕ[M] for 1 ≤ k < k₀ + m, and b_{m,s} ∈ ℕ[M] for k₀ ≤ s < k₀ + m, then p_k ∈ ℕ[M] for every k ≥ 1, so F_E is weight-multiplicative. (2) **Asymmetric strided 2 × 2 trace-boundary certificates, parity rounding and direct walk models (Theorem 2):** any A ∈ M₂(ℝ_{≥0}[M]) with tr A = p_m, det A = c₂^m and boundary matrices W_s ∈ M₂(ℝ_{≥0}[M]) (k₀ ≤ s < k₀ + m) with tr W_s = p_s, tr(W_s A) = p_{s+m} give p_{s+qm} = tr(W_s A^q) ∈ ℕ[M] for all q ≥ 0 (avoiding the diagonal-order asymmetry of #160 Proposition 7(2)). Parity rounding upgrades Theorem 1 to integral A, W_s ∈ M₂(ℕ[M]) whenever D_m − ε_m² ∈ ℕ[M] and b_{m,s} − ε_m ε_s ∈ ℕ[M] (ε_k = p_k mod 2). When A, W_s ∈ M₂(ℕ[M]), F_E admits a direct subtraction-free combinatorial walk model generalising WMC Proposition 8 from m = 1 to stride m. (3) **Survivor #10 is weight-multiplicative (Corollary 3; independently proved in #157, #159, #160):** Theorem 1 certifies E₁₀ at m = 5, k₀ = 4 (and Theorem 2(b) gives integral 2 × 2 matrices at m = 5, k₀ = 4). The exact stride profile of #10 is: no matrix certificate of any size over ℝ_{≥0}[t^{±1/r}] for P₁₀⁽¹⁾ or P₁₀⁽²⁾ (support closure); no 2 × 2 certificate over ℝ_{≥0}[t] for P₁₀⁽³⁾ (AM–GM on [t²](ad) ≤ 36 < 42); minimal 2 × 2 integral certificate at m = 4, k₀ = 3 (asymmetric, since [t³]D₄ = −64); minimal symmetric certificate at m = 5, k₀ = 4. All ten census survivors are uniformly certified by Theorem 1 and integral Theorem 2(b) (strides m* ∈ {2, 3, 5, 7}), and **all 895 weight-multiplicative pairs of the WMS §7 census** are certified by integral 2 × 2 strided certificates (860 by Theorem 1 with m ≤ 7; all 35 remaining by Theorem 2 at m = 1). (4) **Necessary spectral conditions (Proposition 4):** weight-multiplicativity over ℕ[t] forces Δ(t) ≥ 0 for all real t > 0 and circle dominance max(|α(re^{iθ})|, |β(re^{iθ})|) ≤ α(r) for all r > 0, θ ∈ ℝ. (5) **Obstructions to symmetric strided certificates and strict three-way separation (Proposition 5):** symmetric Theorem 1 fails for every m ≥ 1 whenever Δ has a positive real root (root crossing) or when Δ(0) > 0 with lower-root slope dominance α_r = 0, β₀β_r > 0 (and symmetrically at t = ∞); these two obstructions account for all 35 symmetric failures in the WMS §7 census (23 root-crossing only, 10 slope-0 only, 2 both, 0 unexplained). E_sep = 1 + (3 + t + 2t² + t³)s + (2 + 2t + 3t⁴)s² strictly separates asymmetric strided certificates (integral 2 × 2 at m = 2, k₀ = 0) from both ordinary matrix certificates of any size over ℝ_{≥0}[t^{±1/r}] and symmetric strided certificates of any stride m ≥ 1 (strictly stronger than #160 Proposition 7(1)'s m = 1 diagonal example). (6) **Perron–Frobenius root-crossing obstruction for rational/integral matrices and monomial removable cycles (Theorem 6 & Proposition 7):** if P_E is irreducible over ℚ[t] and Δ(t₀) = 0 for some t₀ > 0, then no matrix of any size over ℚ_{≥0}[t] has characteristic polynomial x^j P_E⁽ᵐ⁾(x) for any m ≥ 1 (extending #160 Theorem 8 to the ℚ[t]-irreducible, ℝ[t]-square regime), nor x^j P_E(x)∏(x^{d_i} − ε_i w_i)^{μ_i} whenever every |w_i(t₀)|^{1/d_i} ≤ α(t₀). For E_irr = 1 + (4 + 4t)s + (2 + 12t + 2t²)s² (Δ = 8(t − 1)²), F_{E_irr} is **proved** weight-multiplicative (real alphabet over ℝ_{>0}[t]) and has every necklace component a_n ∈ ℕ[t] for **all** n ≥ 1 (**proved**), yet has no matrix certificate of any size over ℚ_{≥0}[t] at any stride m ≥ 1 and no monomial removable-cycle certificate of WMSv Theorem 3 or WMS10 Theorem 1's kind. This unconditionally refutes WMSv §5 Open item #2 and proves (unlike #160's E_*, whose weight-multiplicativity and full necklace positivity stay unknown) that the simple Perron condition at every t > 0 is indispensable in any weighted Kim–Ormes–Roush converse.
- **hypotheses:** those of WMS and WMC: weighted species of finite sets, weight-preserving natural isomorphisms, commutative weight monoid M (with M = (t^ℕ, ·) for §§3–6), one sort (WMS Theorem 3). For r = 2, F_E is weight-multiplicative iff c₂ ∈ ℕ[M] and every p_k ∈ ℕ[M] (WMS Theorem 6).
- **sources:** no new source reading. Definitions are inherited from WMS (pinned at 0e532e1c, fixed against `bll-2013` SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, pp. 76–79 and 88). `bll-1998` was not read (no freely available copy); whether it treats any of this is *unknown*. External, cited as standard: the Perron–Frobenius theorem that the spectral radius of an irreducible non-negative real matrix is a simple root of its characteristic polynomial; unique factorisation in ℚ[t][x]; Cayley–Hamilton for 2 × 2 matrices over a commutative ring.
- **dependencies:** [weighted-multiplicative-species](weighted-multiplicative-species.md) Lemma 1, Theorem 4, Theorem 6, Proposition 7, Proposition 9 and §7 census; [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) Theorem 1, Corollary 2, Theorem 6, Proposition 8 and §6; [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) Theorem 1, Corollary 1.1, Theorem 3, §4.1 and §5; [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) Theorem 1 and §4 (pinned at 0e532e1c); concurrent same-swarm records [weighted-multiplicative-shifted-removable-factors](weighted-multiplicative-shifted-removable-factors.md) (#157, 2f4294d), [weighted-multiplicative-survivor-ten-positivity](weighted-multiplicative-survivor-ten-positivity.md) (#159, bc3c076) and [weighted-multiplicative-power-decimation](weighted-multiplicative-power-decimation.md) (#160, 275d02d).

## 1. Strided positive-recurrence certificates

Passing from a single-step matrix A (tr A^k = p_k) to a stride m ≥ 1 breaks the power-trace constraint that forced WMSv Theorem 1's support-closure obstruction on survivor #10, while keeping the exact two-term recurrence along each residue class modulo m.

**Theorem 1 (strided positive-recurrence certificate).** *Independently proved.* Let M be a commutative monoid and E(s) = 1 + c₁s + c₂s² ∈ ℕ[M][s], with power sums p_k = φ_E(p_k) ∈ ℤ[M] (p₀ = 2, p₁ = c₁, p_k = c₁p_{k−1} − c₂p_{k−2}). Set D_m := p_m² − 4c₂^m and b_{m,k} := 2p_{k+m} − p_m p_k in ℤ[M]. Suppose there exist integers m ≥ 1 and k₀ ≥ 0 such that:
1. p_m ∈ ℕ[M] and D_m ∈ ℕ[M];
2. p_k ∈ ℕ[M] for all 1 ≤ k < k₀ + m;
3. b_{m,s} ∈ ℕ[M] for all s ∈ {k₀, k₀ + 1, …, k₀ + m − 1}.

Then p_k ∈ ℕ[M] and b_{m,k} ∈ ℕ[M] for every k ≥ k₀; hence p_k ∈ ℕ[M] for every k ≥ 1, and F_E is weight-multiplicative.

*Proof.* Work first in the universal ring Λ₂ = ℤ[α, β]^{S₂} with e₁ = α + β, e₂ = αβ, p_k = α^k + β^k. In ℤ[α, β],
  b_{m,k} = 2(α^{k+m} + β^{k+m}) − (α^m + β^m)(α^k + β^k) = (α^m − β^m)(α^k − β^k)
and D_m = (α^m + β^m)² − 4(αβ)^m = (α^m − β^m)². Hence, for every k ≥ 0,
  2 p_{k+m} = p_m p_k + b_{m,k},
  2 b_{m,k+m} = (α^m − β^m)·2(α^{k+m} − β^{k+m}) = (α^m − β^m)[(α^m − β^m)(α^k + β^k) + (α^m + β^m)(α^k − β^k)] = D_m p_k + p_m b_{m,k}.
Applying the ring homomorphism φ_E : Λ₂ → ℤ[M] (e₁ ↦ c₁, e₂ ↦ c₂), both identities hold identically in ℤ[M] for every k ≥ 0. Since ℤ[M] is a free ℤ-module on M, 2x ∈ ℕ[M] implies x ∈ ℕ[M] for any x ∈ ℤ[M]. For each s ∈ {k₀, …, k₀ + m − 1} we have p_s ∈ ℕ[M] (using p₀ = 2 if s = 0, and hypothesis (2) otherwise) and b_{m,s} ∈ ℕ[M] (hypothesis (3)). By induction on q ≥ 0, the two identities with p_m, D_m ∈ ℕ[M] give 2p_{s+(q+1)m}, 2b_{m,s+(q+1)m} ∈ ℕ[M], hence p_{s+(q+1)m}, b_{m,s+(q+1)m} ∈ ℕ[M]. Thus p_k ∈ ℕ[M] for all k ≥ k₀, and hypothesis (2) supplies 1 ≤ k < k₀. Since c₂ ∈ ℕ[M], WMS Theorem 6 makes F_E weight-multiplicative. ∎

*Check (W1):* both identities and the strided two-term recurrence p_{k+2m} = p_m p_{k+m} − c₂^m p_k verified over ℤ[t] on survivor #10, #1, E_sep, E_irr and 15 random pairs for m ≤ 6, k ≤ 12.

## 2. Asymmetric strided 2 × 2 certificates, parity rounding and direct walk models

Theorem 1 corresponds to the symmetric matrix M = [[p_m/2, 1], [D_m/4, p_m/2]] over (1/4)ℕ[M]. Allowing an asymmetric diagonal splitting a + d = p_m strictly enlarges the certificate class and produces integral matrices over ℕ[M] that give direct combinatorial models with no walk subtraction.

**Theorem 2 (asymmetric strided 2 × 2 certificates and walk models).** *Independently proved.* Let M be a commutative monoid and E(s) = 1 + c₁s + c₂s² ∈ ℕ[M][s].
(a) *Matrix certificate.* Suppose m ≥ 1, k₀ ≥ 0, A ∈ M₂(ℝ_{≥0}[M]) satisfies tr A = p_m and det A = c₂^m, and for each s ∈ {k₀, …, k₀ + m − 1} there is W_s ∈ M₂(ℝ_{≥0}[M]) with tr W_s = p_s and tr(W_s A) = p_{s+m}. Then for every such s and every q ≥ 0,
  p_{s+qm} = tr(W_s A^q) ∈ ℝ_{≥0}[M] ∩ ℤ[M] = ℕ[M].
If also p_k ∈ ℕ[M] for 1 ≤ k < k₀, then F_E is weight-multiplicative. (When m lies in {k₀, …, k₀ + m − 1}, W_m = A works automatically; when k₀ = 0, W₀ = I works automatically.)
(b) *Parity-rounding criterion.* For p_k ∈ ℕ[M], split p_k = ⌊p_k/2⌋ + ⌈p_k/2⌉ componentwise on M, and write ε_k := ⌈p_k/2⌉ − ⌊p_k/2⌋ ∈ {0, 1}[M] for its parity element. Put a = ⌊p_m/2⌋, d = ⌈p_m/2⌉,
  A = [[a, [1]], [ad − c₂^m, d]],   W_s = [[⌊p_s/2⌋, 0], [p_{s+m} − ⌊p_s/2⌋a − ⌈p_s/2⌉d, ⌈p_s/2⌉]].
Then 4(ad − c₂^m) = D_m − ε_m² and 2(W_s)_{21} = b_{m,s} − ε_m ε_s in ℤ[M]. Consequently A, W_s ∈ M₂(ℕ[M]) if and only if D_m − ε_m² ∈ ℕ[M] and b_{m,s} − ε_m ε_s ∈ ℕ[M].
(c) *Direct combinatorial walk model.* Suppose A, W_s ∈ M₂(ℕ[M]) satisfy (a) and p_k ∈ ℕ[M] for 1 ≤ k < k₀. Read A as a 2-vertex directed multigraph G_A with edge weights in M, and each W_s as a multiset of directed boundary edges on {1, 2} with weights in M. Define a weighted species F^{(m,A,W)}[U] as the set of triples (A₁, A₂, δ) with U = A₁ + A₂ (ordered), |A₁| ≥ |A₂|, and decoration δ depending on k = |A₁| − |A₂|:
- for k = 0: δ is the empty decoration, of weight [1];
- for 1 ≤ k < k₀: δ is an element of a fixed finite weighted set of inventory p_k;
- for k ≥ max(1, k₀): write k = s + qm uniquely with s ∈ {k₀, …, k₀ + m − 1} and q ≥ 0; δ is a pair (e₀, w) where e₀ is a boundary edge u → v of W_s and w is a walk v → u of length q in G_A (when q = 0, u = v and w is the empty walk at u), of weight [wt e₀]·[wt w].

Give (A₁, A₂, δ) total weight [c₂]^{|A₂|}·[wt δ], and let relabelling act by σ·(A₁, A₂, δ) = (σA₁, σA₂, δ). Then F^{(m,A,W)} ≅ F_E as weighted species.

*Proof.* (a) By Cayley–Hamilton over the commutative ring ℝ[M], A² − p_m A + c₂^m I = 0. Multiplying on the left by W_s and on the right by A^{q−2} (q ≥ 2) and taking trace yields tr(W_s A^q) = p_m tr(W_s A^{q−1}) − c₂^m tr(W_s A^{q−2}). In Λ₂, (α^m + β^m)(α^{s+(q−1)m} + β^{s+(q−1)m}) − (αβ)^m(α^{s+(q−2)m} + β^{s+(q−2)m}) = α^{s+qm} + β^{s+qm}; applying φ_E shows that p_{s+qm} satisfies the same recurrence in ℤ[M]. Since tr W_s = p_s and tr(W_s A) = p_{s+m}, induction gives tr(W_s A^q) = p_{s+qm} for all q ≥ 0. Entrywise non-negativity of W_s and A gives tr(W_s A^q) ∈ ℝ_{≥0}[M], hence in ℕ[M].
(b) From 2a = p_m − ε_m and 2d = p_m + ε_m we get 4ad = p_m² − ε_m², so 4(ad − c₂^m) = D_m − ε_m². Similarly 4(⌊p_s/2⌋a + ⌈p_s/2⌉d) = (p_s − ε_s)(p_m − ε_m) + (p_s + ε_s)(p_m + ε_m) = 2p_s p_m + 2ε_s ε_m, so 2(p_{s+m} − ⌊p_s/2⌋a − ⌈p_s/2⌉d) = (2p_{s+m} − p_m p_s) − ε_m ε_s = b_{m,s} − ε_m ε_s. Since ad − c₂^m and (W_s)_{21} already lie in ℤ[M], division by 4 or 2 preserves ℕ[M].
(c) By WMC Proposition 8's orbit decomposition (from WMS Proposition 5), F_E ≅ Σ_{a ≥ b} φ_E(m_{(a,b)}) E_{(a,b)} with φ_E(m_{(b,b)}) = c₂^b and φ_E(m_{(a,b)}) = c₂^b p_{a−b} for a > b. For k = a − b = s + qm, the total weight of all pairs (e₀, w) is Σ_{u,v} (W_s)_{uv}(A^q)_{vu} = tr(W_s A^q) = p_k by (a). Transport fixes δ, so each stratum (a, b) consists of φ_E(m_{(a,b)}) weighted copies of E_{(a,b)}. By WMS Lemma 1 this gives F^{(m,A,W)} ≅ F_E. ∎

*Remark (parity slack is genuinely required).* In (b), D_m ∈ ℕ[M] alone does not imply D_m − ε_m² ∈ ℕ[M]. For E = 1 + (1 + t + t² + t³)s + t³s², Theorem 1 holds at m = 1, k₀ = 0 with D₁ = 1 + 2t + 3t² + 3t⁴ + 2t⁵ + t⁶ ∈ ℕ[t], yet ε₁ = 1 + t + t² + t³ has [t³]ε₁² = 4, so the parity-rounded entry is ad − c₂ = −t³ ∉ ℕ[t] (witness mutation M4).

*Reading.* Unlike the removable-cycle reading of WMSv §3, where tr A^k counts closed walks and two monochromatic walks must be subtracted at even k, F^{(m,A,W)} counts every structure positively with no omitted walks. The trade-off is that walk steps advance the size difference |A₁| − |A₂| in blocks of m, with one boundary edge from W_s fixing the residue class s mod m.

## 3. Survivor #10 is weight-multiplicative, and its exact stride profile

**Corollary 3 (survivor #10 and the WMS §7 census).** *Independently proved (finite polynomial/matrix identities checked exactly in W2, W3, W4).*
(a) **Survivor #10 is weight-multiplicative.** For E₁₀(s) = 1 + (3 + t + t²)s + (2 + t + 3t²)s²:
  - Theorem 1 applies at m = 5, k₀ = 4: p₁, …, p₈ ∈ ℕ[t], p₅ = 33 + 80t + 10t² + 30t³ + 30t⁴ + 31t⁵ + 25t⁶ + 20t⁷ + 10t⁸ + 5t⁹ + t¹⁰, D₅ = p₅² − 4c₂⁵ ∈ ℕ[t] (all 21 coefficients positive, minimum 1 at t²⁰), and b_{5,s} ∈ ℕ[t] for s = 4, 5, 6, 7, 8 (minimum coefficient 1 in each). Theorem 2(b) also holds at m = 5, k₀ = 4, giving explicit integral 2 × 2 matrices A₅, W₄, …, W₈ ∈ M₂(ℕ[t]).
  - Hence p_k(E₁₀) ∈ ℕ[t] for every k ≥ 1, and F_{E₁₀} is weight-multiplicative.
(b) **Exact stride profile of survivor #10.**
  - *m = 1:* no matrix certificate of any size over ℝ_{≥0}[t^{±1/r}] (WMSv Corollary 1.1: [t]p₂ = 4 > 0 while [t²]p₄ = 0).
  - *m = 2:* no matrix certificate of any size over ℝ_{≥0}[t^{±1/r}] for P₁₀⁽²⁾(x) = x² − p₂x + c₂². Its trace sequence is q_n = p_{2n}, which has [t]q₁ = 4 > 0 and [t²]q₂ = 0, violating WMSv Theorem 1 (support closure at (1, 1) ↦ (2, 2)).
  - *m = 3:* no 2 × 2 matrix certificate over ℝ_{≥0}[t] for P₁₀⁽³⁾. Any [[a, b], [c, d]] over ℝ_{≥0}[t] with a + d = p₃ = 9 + 12t + 0t² + 7t³ + 3t⁴ + 3t⁵ + t⁶ and ad ≥ c₂³ = 8 + 12t + 42t² + ⋯ must satisfy [t²]a = [t²]d = 0 (since [t²]p₃ = 0), hence [t²](ad) = ([t]a)([t]d) ≤ (([t]a + [t]d)/2)² = (12/2)² = 36 < 42 = [t²](c₂³), contradiction. (Whether P₁₀⁽³⁾ admits a ≥ 3 × 3 certificate over ℕ[t] is *unknown*; its necklaces are non-negative for d ≤ 10.)
  - *m = 4 (minimum 2 × 2 stride):* symmetric Theorem 1 fails ([t³]D₄ = −64 < 0, and D₁, D₂, D₃ also have negative coefficients, so m* = 5 is exact for Theorem 1), yet asymmetric Theorem 2(a) succeeds at m = 4, k₀ = 3 with the integral 2 × 2 matrices A₄ = [[a₄, 1], [c₄, d₄]] and W₃, W₄ = A₄, W₅, W₆ ∈ M₂(ℕ[t]) given by
      a₄ = 2 + 16t + 16t³ + 2t⁴ + 12t⁵ + 6t⁶ + t⁷ + t⁸,
      d₄ = 15 + 16t + 7t⁴ + 3t⁷,
      c₄ = a₄d₄ − c₂⁴ = 14 + 240t + 136t² + 88t³ + 11t⁴ + 96t⁵ + 12t⁶ + 121t⁷ + 12t⁸ + 100t⁹ + 90t¹⁰ + 13t¹¹ + 43t¹² + 18t¹³ + 3t¹⁴ + 3t¹⁵,
    together with W_s = [[w₁₁, 0], [w₂₁, w₂₂]] (s = 3, 5, 6) whose diagonal splittings are:
      W₃: w₁₁ = 2 + 5t + 4t³ + t⁴ + t⁵,  w₂₂ = 7 + 7t + 3t³ + 2t⁴ + 2t⁵ + t⁶,
      W₅: w₁₁ = ⌊p₅/2⌋,  w₂₂ = ⌈p₅/2⌉,
      W₆: w₁₁ = ⌊p₆/2⌋,  w₂₂ = ⌈p₆/2⌉,
    and w₂₁ = p_{s+4} − w₁₁a₄ − w₂₂d₄ ∈ ℕ[t] (exact polynomials checked in W2). Together with p₁, p₂ ∈ ℕ[t], this proves #10 weight-multiplicative and realises F_{E₁₀} by the direct 2-vertex walk model of Theorem 2(c) (enumerated and matched against c₁^n and each φ_{E₁₀}(m_{(a,b)}) on [n], n ≤ 8, in W3).
(c) **Uniform certification of all ten census survivors and the entire WMS §7 census.** Every one of the ten census survivors of WMS §7 is certified by Theorem 1 and by parity-rounded integral 2 × 2 matrices (Theorem 2(b)) at the same minimal symmetric stride m* and threshold k₀*:

| survivor | (c₁, c₂) | m* (Thm 1 & Thm 2(b)) | k₀* |
|---|---|---|---|
| #1 | ((1 + t)², 3t²) | 3 | 2 |
| #2 | (2 + t + t², 1 + 2t²) | 2 | 2 |
| #3 | (2 + t + 2t², 1 + 3t²) | 2 | 2 |
| #4 | (2 + 2t + t², 3t + 3t²) | 7 | 4 |
| #5 | (2 + 2t + t², 1 + 3t²) | 2 | 0 |
| #6 | (2 + 2t + t², 1 + t + 3t²) | 2 | 0 |
| #7 | (3 + t + t², 1 + 3t²) | 2 | 2 |
| #8 | (3 + t + t², 1 + t + 3t²) | 3 | 2 |
| #9 | (3 + t + t², 2 + 3t²) | 3 | 0 |
| #10 | (3 + t + t², 2 + t + 3t²) | 5 (4 asym.) | 4 (3 asym.) |

Across the entire WMS §7 census (3 969 pairs, 895 with p₁, …, p₄₀ ∈ ℕ[t]; W4): 860 pairs are certified by symmetric Theorem 1 with m ≤ 7, and all 35 remaining pairs have asymmetric m = 1 integral 2 × 2 certificates. Hence **every one of the 895 census passers is now proved weight-multiplicative** by integral 2 × 2 strided certificates (Theorem 2), closing the census completely.

## 4. Necessary spectral conditions for r = 2 weight-multiplicativity

**Proposition 4 (real non-negative discriminant and circle dominance).** *Independently proved.* Let E(s) = 1 + c₁(t)s + c₂(t)s² ∈ ℕ[t][s] with c₂ ≠ 0, and let α(t), β(t) be the roots of P_E(x) = x² − c₁(t)x + c₂(t). If F_E is weight-multiplicative (p_k ∈ ℕ[t] for all k ≥ 1), then:
(a) Δ(t) = c₁(t)² − 4c₂(t) ≥ 0 for every real t > 0, so α(t) ≥ β(t) > 0 are real on (0, ∞);
(b) for every real r > 0 and every θ ∈ ℝ,
  max(|α(re^{iθ})|, |β(re^{iθ})|) ≤ α(r).

*Proof.* (a) Suppose Δ(t₀) < 0 for some t₀ > 0. Since c₁(t₀), c₂(t₀) > 0, the roots at t₀ are R e^{±iφ} with R = √c₂(t₀) > 0 and φ = arccos(c₁(t₀)/(2R)) ∈ (0, π/2). Put k = ⌊π/(2φ)⌋ + 1 ≥ 2. Then π/2 < kφ ≤ π/2 + φ < π, so p_k(t₀) = 2R^k cos(kφ) < 0, contradicting p_k ∈ ℕ[t].
(b) Fix r > 0 and θ ∈ ℝ, and let z₁, z₂ be the roots of P_E at re^{iθ} with ρ = max(|z₁|, |z₂|) ≥ ρ′ = min(|z₁|, |z₂|). Since p_n ∈ ℕ[t], the triangle inequality gives |p_n(re^{iθ})| ≤ p_n(r) = α(r)^n + β(r)^n ≤ 2α(r)^n for every n ≥ 1. If ρ′ < ρ, then |p_n(re^{iθ})| ≥ ρ^n − ρ′^n, so ρ^n − ρ′^n ≤ 2α(r)^n for all n, forcing ρ ≤ α(r). If ρ′ = ρ > 0, write z_j = ρ e^{iψ_j} and δ = (ψ₁ − ψ₂)/2, so |p_n(re^{iθ})| = 2ρ^n |cos(nδ)|. For every real x, if |cos x| < 1/2 then |cos(2x)| = |2cos²x − 1| > 1/2, so max(|cos(kδ)|, |cos(2kδ)|) ≥ 1/2 for every k ≥ 1. Hence for each k ≥ 1 at least one n ∈ {k, 2k} satisfies ρ^n ≤ |p_n(re^{iθ})| ≤ 2α(r)^n. Taking n → ∞ yields ρ ≤ α(r). ∎

*Check (W7):* circle dominance checked on a 24-angle grid across five radii for #10 and E_irr, and the explicit negative witness k = ⌊π/(2φ)⌋ + 1 verified on four polynomials with Δ(t₀) < 0.

## 5. Obstructions to symmetric strided certificates and three-way separation

Why did 35 of the 895 census pairs fail symmetric Theorem 1? Two elementary local obstructions explain all 35 with nothing left over, and separate symmetric from asymmetric strided certificates.

**Proposition 5 (local obstructions to Theorem 1 and three-way separation).** *Independently proved (finite checks in W4, W5).* Let E(s) = 1 + c₁(t)s + c₂(t)s² ∈ ℕ[t][s] with c₂ ≠ 0 and Δ ≢ 0.
(a) *Positive-root (root-crossing) obstruction:* if Δ(t₀) = 0 for some real t₀ > 0, then D_m ∉ ℕ[t] for every m ≥ 1.
(b) *Boundary-slope obstruction:* suppose Δ(0) > 0, so the roots α(t) = Σ_{j≥0} α_j t^j and β(t) = Σ_{j≥0} β_j t^j expand in ℝ[[t]] with α₀ > β₀ ≥ 0. Let r ≥ 1 be minimal with (α_r, β_r) ≠ (0, 0). If α_r = 0 and β₀β_r > 0, then
  [t^r] D_m = −2m(α₀^m − β₀^m) β₀^{m−1} β_r < 0   for every m ≥ 1,
so D_m ∉ ℕ[t] for every m ≥ 1. The symmetric statement holds at t = ∞ by polynomial reversal.
(c) *Completeness on the WMS §7 census:* among the 35 weight-multiplicative pairs of the WMS §7 census where Theorem 1 fails, 23 satisfy (a) only, 10 satisfy (b) only, and 2 satisfy both (0 unexplained; exact rational gcd and root-slope verification in W4).
(d) *Strict three-way separation:* the polynomial
  E_sep(s) = 1 + (3 + t + 2t² + t³)s + (2 + 2t + 3t⁴)s²
is weight-multiplicative and satisfies all three properties:
  1. no matrix certificate of any size over ℝ_{≥0}[t^{±1/r}] exists ([t²]p₁ = 2 > 0 while [t⁴]p₂ = 0, failing WMSv Theorem 1; also [t⁴]a₂ = −1 < 0);
  2. no symmetric strided certificate (Theorem 1) exists for any m ≥ 1 (at t = 0: α₀ = 2, β₀ = 1, α₁ = 0, β₁ = 1, so [t]D_m = −2m(2^m − 1) < 0 for every m ≥ 1);
  3. an asymmetric integral 2 × 2 strided certificate (Theorem 2(a)) exists at m = 2, k₀ = 0: A = [[a, 1], [ad − c₂², d]], W₀ = I, W₁ = [[w₁₁, 0], [w₂₁, w₂₂]] over ℕ[t], with
       a = 4 + 6t² + 5t³ + 2t⁵,
       d = 1 + 2t + 7t² + 5t³ + 2t⁵ + t⁶,
       ad − c₂² = 30t² + 37t³ + 40t⁴ + 63t⁵ + 33t⁶ + 26t⁷ + 17t⁸ + 5t⁹ + 4t¹⁰ + 2t¹¹,
       w₁₁ = 2 + t²,   w₂₂ = 1 + t + t² + t³,
       w₂₁ = 19t² + 21t³ + 7t⁴ + 19t⁵ + 3t⁶ + t⁷ + 3t⁸.

*Proof.* (a) D_m = Δ·h_{m−1}², where h_{m−1} = (α^m − β^m)/(α − β) ∈ ℤ[t]. If h_{m−1} ≡ 0, then since c₁(t) > 0 on (0, ∞) and Δ ≢ 0 we may choose t₁ > 0 with Δ(t₁) ≠ 0; if Δ(t₁) > 0 then α(t₁) > β(t₁) ≥ 0 gives h_{m−1}(t₁) = Σ_{j=0}^{m−1} α(t₁)^j β(t₁)^{m−1−j} > 0, and if Δ(t₁) < 0 then c₁² − 4c₂ < 0 on an open interval where arg(α/β) varies continuously so α^m ≠ β^m for some t₁. Thus D_m ≢ 0. Yet D_m(t₀) = Δ(t₀)h_{m−1}(t₀)² = 0 at t₀ > 0, which is impossible for a non-zero polynomial in ℕ[t].
(b) Since α_j = β_j = 0 for 1 ≤ j < r, we have α(t)^m = α₀^m + mα₀^{m−1}α_r t^r + O(t^{r+1}) and β(t)^m = β₀^m + mβ₀^{m−1}β_r t^r + O(t^{r+1}). Squaring their difference gives [t^r]D_m = 2m(α₀^m − β₀^m)(α₀^{m−1}α_r − β₀^{m−1}β_r), which equals −2m(α₀^m − β₀^m)β₀^{m−1}β_r < 0 when α_r = 0 and β₀β_r > 0.
(c) and (d) follow from (a), (b), WMSv Theorem 1, Theorem 2(a) and the exact identities checked in W4 and W5. ∎

Thus symmetric strided certificates (Theorem 1) and ordinary m = 1 matrix certificates are incomparable (survivors #1 and #10 have Theorem 1 but no real matrix of any size; weighted alphabets with a root crossing such as (1 + (1 + t)s)(1 + (1 + t²)s) and slope-obstructed pairs such as (3 + t + t², 2 + 2t) have m = 1 matrices but no Theorem 1), while asymmetric strided 2 × 2 certificates (Theorem 2) strictly contain both, witnessed by E_sep.

## 6. Perron–Frobenius root-crossing obstruction and weighted Kim–Ormes–Roush

Can asymmetric strided 2 × 2 certificates, larger rational/integral matrices, or removable-cycle certificates reach every r = 2 weight-multiplicative species? A root crossing of an irreducible quadratic rules out all of them at once.

**Theorem 6 (Perron–Frobenius root-crossing obstruction).** *Independently proved.* Let E(s) = 1 + c₁(t)s + c₂(t)s² ∈ ℕ[t][s] with c₂ ≠ 0. Suppose Δ(t) = c₁(t)² − 4c₂(t) is not a square in ℚ[t] (equivalently, P_E(x) is irreducible in ℚ[t][x]) and Δ(t₀) = 0 for some real t₀ > 0, with α₀ = c₁(t₀)/2 > 0. Then:
(a) For every m ≥ 1, P_E⁽ᵐ⁾(x) = x² − p_m(t)x + c₂(t)^m is irreducible in ℚ[t][x], and **no** matrix A of any size over ℚ_{≥0}[t] has characteristic polynomial x^j P_E⁽ᵐ⁾(x).
(b) More generally, for any polynomial R(x) ∈ ℚ[t][x] whose roots at t = t₀ all have modulus at most α₀, **no** matrix A of any size over ℚ_{≥0}[t] has characteristic polynomial x^j P_E(x) R(x). In particular, if t₀ = 1 and α₀ ≥ 1 (or whenever |w_i(t₀)|^{1/d_i} ≤ α₀ for every factor), E has **no** removable-cycle certificate of WMSv Theorem 3 or WMS10 Theorem 1's kind (over ℚ_{≥0}[t] or ℕ[t], with any finite collection of monomial factors (x^{d_i} − ε_i t^{e_i})^{μ_i}).
(c) Even over ℝ_{≥0}[t], any 2 × 2 matrix A = [[a, b], [c, d]] with characteristic polynomial P_E⁽ᵐ⁾(x) has b ≡ 0 or c ≡ 0, forcing Δ(t) to be a square in ℝ[t].

*Proof.* (a) and (b). For (a), D_m = Δ·h_{m−1}² with h_{m−1}(t₀) = mα₀^{m−1} > 0, so h_{m−1} ≢ 0. Since Δ is not a square in the UFD ℚ[t], neither is D_m, so P_E⁽ᵐ⁾ is irreducible in ℚ[t][x]. Now treat (a) and (b) together: let Q(x) be either P_E⁽ᵐ⁾(x) (with R = 1, ρ₀ = α₀^m) or P_E(x) (with R as in (b), ρ₀ = α₀), so Q is irreducible in ℚ[t][x], Q(x)|_{t=t₀} = (x − ρ₀)², and every root of det(xI − A(t₀)) has modulus ≤ ρ₀. Decompose the directed graph of A (an edge i → k iff A_{ik} ≢ 0 in ℚ[t]) into strongly connected components S₁, …, S_q. Then det(xI − A) = ∏_r det(xI − A_{S_r}) in ℚ[t][x]. By unique factorisation in ℚ[t][x] and irreducibility of Q, some single component S_r satisfies Q(x) | det(xI − A_{S_r}), so |S_r| ≥ 2. Because every entry of A_{S_r} lies in ℚ_{≥0}[t] and t₀ > 0, an entry is non-zero in ℚ[t] if and only if its value at t₀ is strictly positive. Hence the non-negative real matrix A_{S_r}(t₀) has the same strongly connected support graph on |S_r| ≥ 2 vertices, so it is irreducible. Its characteristic polynomial is divisible by (x − ρ₀)² while all its eigenvalues have modulus ≤ ρ₀, so its spectral radius is ρ₀ > 0 with algebraic multiplicity at least 2. This contradicts the Perron–Frobenius theorem, which states that the spectral radius of an irreducible non-negative matrix is a simple root of its characteristic polynomial.
(c) Evaluating D_m = (a − d)² + 4bc at t₀ > 0 gives 0 = (a(t₀) − d(t₀))² + 4b(t₀)c(t₀). Since a, b, c, d ∈ ℝ_{≥0}[t] and t₀ > 0, we get b(t₀)c(t₀) = 0, hence b ≡ 0 or c ≡ 0. Then D_m = Δ·h_{m−1}² = (a − d)² in ℝ[t] with h_{m−1} ≢ 0, so Δ is a square in ℝ[t]. ∎

**Proposition 7 (an irreducible weight-multiplicative witness with all necklaces non-negative).** *Independently proved (finite checks in W6).* Let
  E_irr(s) = 1 + (4 + 4t)s + (2 + 12t + 2t²)s².
Then:
1. E_irr is **weight-multiplicative**: it factors over ℝ_{>0}[t] as E_irr(s) = (1 + α(t)s)(1 + β(t)s) with α(t) = (2 − √2) + (2 + √2)t and β(t) = (2 + √2) + (2 − √2)t, so WMC Theorem 6 applies (and it has the 2 × 2 real diagonal certificate diag(α, β) over ℝ_{≥0}[t]).
2. **Every necklace component** a_n(E_irr) lies in ℕ[t] for **all** n ≥ 1.
3. Δ(t) = 8(t − 1)² is not a square in ℚ[t] and vanishes at t₀ = 1 with α₀ = 4 > 1. By Theorem 6, E_irr has **no** matrix certificate of any size over ℚ_{≥0}[t] for x^j P_{E_irr}⁽ᵐ⁾(x) at any stride m ≥ 1, and **no** removable-cycle certificate of WMSv Theorem 3 or WMS10 Theorem 1's kind (with any finite collection of monomial factors x^{d_i} ∓ t^{e_i}).

*Proof.* (1) With u = 2 − √2 > 0 and v = 2 + √2 > 0, u + v = 4, uv = 2 and u² + v² = 12, giving α + β = 4 + 4t and αβ = 2 + 12t + 2t².
(2) First, a_n ∈ ℤ[t] for all n ≥ 1: in ℤ[t][[z]], P(z) = 1 − c₁z + c₂z² has constant term 1, so expanding 1/P(z) = ∏_{n≥1, e≥0} (1 − t^e z^n)^{−a_{n,e}} extracts unique integers a_{n,e} ∈ ℤ inductively by z-degree, and taking −z(d/dz)log gives p_n = Σ_{d|n} d·ψ^{n/d}(a_d). Second, c₁, c₂ are palindromic, so a_n is palindromic of degree n; it suffices to prove [t^e]a_n ≥ 0 for 0 ≤ e ≤ n/2.
- *e = 0:* [t⁰]p_n = u^n + v^n = tr [[2, 1], [2, 2]]^n, so WMC Theorem 1 applied to [[2, 1], [2, 2]] ∈ M₂(ℕ) gives [t⁰]a_n ∈ ℕ for all n ≥ 1.
- *e = 1:* gcd(n, 1) = 1, so n[t]a_n = [t]p_n = n(u^{n−1}v + v^{n−1}u) = 2n(u^{n−2} + v^{n−2}) > 0.
- *2 ≤ e ≤ n/2:* put L_k := u^k + v^k (L₀ = 2, L₁ = 4, L_k = 4L_{k−1} − 2L_{k−2}). By induction L_k − L_{k−1} = 3L_{k−1} − 2L_{k−2} > L_{k−2} > 0, so 0 < L₀ < L₁ < L₂ < ⋯. For any q | g := gcd(n, e),
    [t^e]ψ^q(p_{n/q}) = C(n/q, e/q)(u^{(n−e)/q}v^{e/q} + v^{(n−e)/q}u^{e/q}) = C(n/q, e/q)·2^{e/q}·L_{(n−2e)/q},
  since uv = 2 and n − e ≥ e. Write W(n, e) := C(n, e)2^e, the number of length-n words over {0, 1_a, 1_b} with e non-zero letters. Concatenating q words of length n/q with e/q non-zero letters injects into length-n words with e non-zero letters, so W(n/q, e/q)^q ≤ W(n, e), hence W(n/q, e/q) ≤ W(n, e)^{1/2} for all q ≥ 2 dividing g. Moreover C(n, e) ≥ C(2e, e) ≥ 2^e (induction from C(4, 2) = 6 ≥ 4), so W(n, e) ≥ 4^e and W(n, e)^{1/2} ≥ 2^e > e > g − 1 ≥ #{q | g : q ≥ 2}. Therefore Σ_{q|g, q≥2} W(n/q, e/q) < W(n, e). Since 0 < L_{(n−2e)/q} ≤ L_{n−2e}, Möbius inversion gives
    n[t^e]a_n = W(n, e)L_{n−2e} + Σ_{q|g, q≥2} μ(q) W(n/q, e/q) L_{(n−2e)/q} ≥ L_{n−2e}(W(n, e) − Σ_{q|g, q≥2} W(n/q, e/q)) > 0.
Hence a_n ∈ ℕ[t] for all n ≥ 1.
(3) Δ(t) = (4 + 4t)² − 4(2 + 12t + 2t²) = 8(t − 1)²; 8 is not a square in ℚ, Δ(1) = 0, and α₀ = 4 > 1 = |t^{e_i/d_i}|_{t=1}, so Theorem 6 applies. ∎

*Consequence for open problems.* Proposition 7 answers WMSv §5 Open item #2 ("whether every r = 2 polynomial with all p_k ∈ ℕ[t] has a certificate of Theorem 3's kind, possibly with several removable cycles") in the **negative**. It also sharpens WMC §6 Open item #2 and WMS10 §4 Open item #2 (a weighted Kim–Ormes–Roush converse): non-negative necklace components for all n ≥ 1 together with totally positive real roots at every t > 0 (and weight-multiplicativity itself) do **not** suffice for an ℕ[t] or ℚ_{≥0}[t] matrix realisation; a strictly simple Perron root at every t > 0 is genuinely necessary.

## 7. Open

- *Unknown.* Whether survivor #10's removable-cycle target P₁₀(x)(x² + t) (or P₁₀(x)(x⁴ − t²)) admits an ℕ[t] matrix certificate at some size ≥ 5. Survivor #10 itself is now proved weight-multiplicative by Corollary 3, so that target is no longer needed to decide #10; it remains open as a realisation question for weighted graph zeta functions. Likewise whether P₁₀⁽³⁾ admits a ≥ 3 × 3 matrix certificate over ℕ[t] is *unknown*.
- *Unknown.* An analytic converse to Theorem 1: if E(s) = 1 + c₁s + c₂s² ∈ ℕ[t][s] is weight-multiplicative, has Δ(t) > 0 for all t > 0 (no root crossing), satisfies strict circle dominance (up to periodicity in t), and avoids the boundary-slope obstructions at t = 0 and t = ∞, does D_m ∈ ℕ[t] hold for all sufficiently large m? The WMS §7 census (860/860 without local obstructions pass with m ≤ 7) suggests yes, as does Pólya-type positivity of Δ·h_{m−1}², but no proof is given here.
- *Unknown.* Whether every weight-multiplicative r = 2 polynomial over ℕ[t] admits a strided 2 × 2 certificate over ℝ_{≥0}[t] (Theorem 2(a)), allowing irrational real entries as in E_irr's diagonal m = 1 certificate.
- *Unknown.* Extensions of strided certificates to r ≥ 3, where WMS Proposition 5 requires positivity of all m_λ with fewer than r parts (not just the power sums p_k).
- *Pointers to update (outside this hold's write surface):* WMS §7/§9, WMC §6, WMSv §4–§5 and WMS10 §4 still mark survivor #10 as *unknown* and WMSv §5 Open item #2 as *unknown*; a later edit can link them here.
