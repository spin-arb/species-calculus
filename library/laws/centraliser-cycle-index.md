# Centralisers at the cycle index: composite orders by descent to one prime

- **id:** `centraliser-cycle-index`
- **kind:** construction and law. The construction restricts the cycle index to a divisor-closed set D of cycle lengths, where substitution becomes composition of triangular formal maps and the substitution Lie algebra becomes vector fields. The law reduces every composite cyclic order to a single prime: one rigid prime factor, or decoupling, makes the vertical part of a centraliser element vanish. Together with [centraliser-prime-order](centraliser-prime-order.md) this reaches the whole cycle index for a named class of species, including X + E₂, X + E₂ + E₃, X + C₃, X + X·E₂, X + 3E₃ and every free species.
- **notation:** as in [centraliser-prime-order](centraliser-prime-order.md) and [substitution-lie-algebra](substitution-lie-algebra.md): R, δ_W, {A, B}, W_G = log α_G(X), ξ = W_G, 𝔠(ξ), w = w_G, c_k = |G_k[k]|/k!, ρ(G) = Res 1/w. Z_F is the cycle index of F in x₁, x₂, …; ψ_d is the Adams operation x_j ↦ x_{jd}. A finite set D of positive integers is **divisor-closed** if it contains every divisor of each of its elements; Div(m) is the set of divisors of m. π_D sets x_e = 0 for e ∉ D, and Z_F|_D = π_D Z_F. A monomial's **support** is the set of indices of the variables it contains. I_m is the span of monomials in x_d (d | m) whose support has least common multiple m. For q prime, f(z, y) = Z_ξ|_{{1,q}} with z = x₁, y = x_q, f = Σ_j y^j f_j(z) and f₀ = w. This is the C_q mark series of ξ: the normalisations agree, because both are |F[n]^σ|/|centraliser of σ| on monomials.
- **standing:** §1–§4 independently proved. §5 contains computational evidence (exact truncated linear algebra, never a proof) and one conjecture. The checks are in research/construction-discovery/centraliser-cycle-index/witness.py: 42 checks, about 3 minutes. Three named mutations are each detected. No second reader.
- **statement:** (1) **Restriction.** For divisor-closed D, Z_{F∘G}|_D = Z_F|_D(Φ_G^D), where Φ_G^D[d] = π_D ψ_d Z_G. The Lie algebra maps to vector fields ν_W^D = Σ_{d∈D} π_D ψ_d(Z_W) ∂_d, brackets to brackets. Z_F|_{Div(m)} records |F[n]^σ| for every σ whose order divides m. (2) **Vertical reduction.** Let V ∈ 𝔠(ξ), t as in centraliser-prime-order Theorem 3 a, and U = V − tξ. If Z_U|_{Div(m′)} = 0 for every proper divisor m′ of m, then at Div(m) ν_U = φ∂₁, with φ = Z_U|_{Div(m)} ∈ I_m solving ν_ξ(φ) = φ ∂₁ξ₁. Write K_m(G) for the space of such φ and S_D(G) ⊇ K_m(G) for the same equation on Q[[x_D]] without the ideal condition. (3) **Descent.** If S_{{1,q}}(G) = 0 for a prime q, then S_D(G) = 0 for every divisor-closed D ∋ q. So K_m(G) = 0 for every m divisible by q. (4) **Prime kernel.** Every φ ∈ S_{{1,q}} has φ(z, 0) = λw(z). If ord_z f₁ < k − 1, then λ = 0. If in addition ρ(G) ≠ 0, then S_{{1,q}}(G) = 0. If G is decoupled at q (Z_G|_{{1,q}} involves x₁ only), then w(z) ∈ S_{{1,q}}. At primes, [x_q]Z_ξ = [x_q]Z_G. (5) **Decoupled systems.** If Z_G|_D involves x₁ only, then φ ∈ S_D with φ(z, 0, …, 0) = 0 is zero, whatever ρ(G) is. (6) **Cycle-index rigidity.** If every prime at which the species G is not decoupled satisfies the hypotheses of (4) (or more generally has S_{{1,q}}(G) = 0), then 𝔠(ξ) is the line through ξ at the cycle index. A species H with H[∅] = ∅ and G∘H = H∘G then has Z_H = 0 or Z_H = Z_{G^⟨t⟩}, t = |H[k]|/|G[k]|.
- **hypotheses:** species in the sense of `bll-2013` Definition 1.3 (p. 9), with finite F[U]. Substitution needs G[∅] = ∅. In (2)–(6), G = X + G_k + ⋯ is a genuine species with G_k ≠ 0, k ≥ 2. Statement 5 uses only the restriction of G to D, so it applies to virtual species whose restriction is decoupled. The cycle index sees only cyclic subgroups: nothing is claimed about marks at non-cyclic subgroups, so the conclusion is equality of cycle indices, not isomorphism or equality of all marks.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), extracted text, used only for definitions and the plethysm already located by drawn-on records: Definition 1.3 (p. 9) and Theorem 2.15 c (p. 39, Z_{F∘G} = Z_F ∘ Z_G, as located in [cardinality-restriction](cardinality-restriction.md)). Neither source is read here for centralisers. [commuting-species](commuting-species.md) records that `bll-2013` does not discuss them. `bll-1998` was *not read* (no freely available copy), so whether it states any of this is `unknown`. The Dirichlet-series description of the linear part is standard algebra, written out in Lemma 7. No priority is claimed.
- **dependencies:** [centraliser-prime-order](centraliser-prime-order.md) (Theorem 3 a–c, Theorem 4, ρ, and the C_p series that §1 generalises), [substitution-lie-algebra](substitution-lie-algebra.md) (Proposition 2, Theorem 4, Theorem 5 a, persistence of laws for virtual ℚ-species), [commuting-species](commuting-species.md) (Theorem 1: H = 0 or H₁ = X, H_j = 0 for 1 < j < k), [iteration-times](iteration-times.md) (G^⟨t⟩).

## 1. The cycle index restricted to a divisor-closed set

**Lemma 1.** For divisor-closed D and virtual ℚ-species F, G with G[∅] = ∅: Z_{F∘G}|_D = Z_F|_D(Φ_G^D), with Φ_G^D[d] = π_D ψ_d Z_G for d ∈ D.

*Proof.* By the plethysm (`bll-2013` Theorem 2.15 c, p. 39), Z_{F∘G} = Z_F(ψ₁Z_G, ψ₂Z_G, …), and π_D is a ring homomorphism. For e ∉ D, ψ_e Z_G contains only variables x_{je}. Since D is divisor-closed, je ∈ D would force e ∈ D, so none of these variables survives. Z_G has no constant term, so π_D ψ_e Z_G = 0. Hence π_D Z_{F∘G} = (π_D Z_F)(π_D ψ_d Z_G : d ∈ D). The identity is linear in F and polynomial in the coefficients of G, so it persists to virtual ℚ-species by the density argument of [substitution-lie-algebra](substitution-lie-algebra.md) §1. ∎

For D = {1, p} this is Lemma 1 of [centraliser-prime-order](centraliser-prime-order.md), with z = x₁ and y = x_p. The map Φ_G^D is triangular for divisibility: its d-component involves only the x_e with d | e. Its size-grading (x_d of size d) is unipotent, because ψ_d Z_G = x_d + (terms of size ≥ kd).

**Proposition 2 (Lie map).** ν_W^D = Σ_{d∈D} π_D ψ_d(Z_W) ∂_d satisfies Z_{δ_W F}|_D = ν_W^D(Z_F|_D) and sends {A, B} to [ν_A^D, ν_B^D]. The field of ξ is log Φ_G^D, and its components satisfy ξ^{(d)} = π_D ψ_d ξ^{(1)}.

*Proof.* As in centraliser-prime-order Proposition 2: Z_{X+tW}|_D = x₁ + tZ_W|_D. Lemma 1 gives Z_{F∘(X+tW)}|_D = Z_F|_D(x_d + t π_Dψ_d Z_W), and the t-linear coefficient is the field applied to Z_F. The bracket statement is componentwise. ∎ (W1 checks exp(log Φ) = Φ and the Adams relation at D = Div(12) for three species.)

## 2. Vertical reduction and descent

**Theorem 3 (vertical reduction).** Let V ∈ 𝔠(ξ) and U = V − tξ (centraliser-prime-order Theorem 3 a gives t, with u = 0). Suppose Z_U|_{Div(m′)} = 0 for every proper divisor m′ of m. Then ν_U^{Div(m)} = φ∂₁ with φ = Z_U|_{Div(m)} ∈ I_m, and ν_ξ(φ) = φ ∂₁ξ^{(1)}.

*Proof.* For d | m with d > 1, π_{Div(m)} ψ_d = ψ_d π_{Div(m/d)}, because jd | m if and only if j | m/d. So the d-component is ψ_d(Z_U|_{Div(m/d)}) = 0. A monomial survives restriction to Div(m′) exactly when the lcm of its support divides m′. Since Z_U vanishes there for every proper m′, only monomials with support lcm m remain, so φ ∈ I_m. The ∂₁-component of [ν_ξ, φ∂₁] = 0 is the stated equation. ∎

By induction on m, starting from u = 0 at m = 1: **if K_m(G) = 0 for every m ≥ 2, then Z_U = 0**, so Z_V = tZ_ξ.

**Lemma 4 (descent at a maximal element).** Let D be divisor-closed, M ∈ D with M > 1 and no proper multiple in D, and φ ∈ S_D(G) non-zero. Let r₀ be the lowest power of x_M in φ, with coefficient φ_{r₀}. Then φ_{r₀} ∈ S_{D∖{M}}(G).

*Proof.* D ∖ {M} is divisor-closed, and setting x_M = 0 restricts the system to it (Lemma 1). The M-component is π_D ψ_M Z_ξ. Only its x_M-terms survive, because jM ∉ D for j ≥ 2, so it equals w(x_M) = O(x_M^k). Then w(x_M)∂_Mφ = O(x_M^{r₀+k−1}). Every other x_M-dependence (in ξ^{(d)} for d ≠ M and in ∂₁ξ^{(1)}) multiplies by a positive power of x_M. So the coefficient of x_M^{r₀} in the equation is the equation of the restricted system for φ_{r₀}. ∎

**Theorem 5 (one rigid prime factor).** If S_{{1,q}}(G) = 0 for a prime q, then S_D(G) = 0 for every divisor-closed D containing q. In particular K_m(G) = 0 for every m divisible by q.

*Proof.* Induction on |D|. If D = {1, q}, there is nothing to prove. Otherwise let M be the largest element of D outside {1, q}. Every element above M lies in {1, q}, so M has no proper multiple in D. A non-zero φ ∈ S_D would give a non-zero φ_{r₀} ∈ S_{D∖{M}} by Lemma 4. D ∖ {M} still contains q, so φ_{r₀} = 0 by induction, which is a contradiction. Finally K_m ⊆ S_{Div(m)}. ∎

This is what resolves the "powers of the free-orbit variable" left open at C_{p²} in centraliser-prime-order §4. The lowest coefficient in x_{p²} solves the *unconstrained* C_p problem, and everything turns on whether that problem has a solution beginning with w(z).

## 3. The prime kernel and the linear part

**Lemma 6 (prime kernel).** Let q be prime and φ ∈ S_{{1,q}}(G).
- (a) φ(z, 0) = λw(z) for some λ ∈ ℚ.
- (b) If e = ord_z f₁ < k − 1, then λ = 0, so S_{{1,q}} = K_q.
- (c) If (b) applies and ρ(G) ≠ 0, then S_{{1,q}}(G) = 0.
- (d) If G is decoupled at q, then f = w(z) and w(z) ∈ S_{{1,q}}.

*Proof.* (a) At y⁰ the equation is wφ₀′ = φ₀w′, so φ₀ = λw.

(b) Put Ψ = φ/f in ℚ((z))[[y]]. As in centraliser-prime-order Theorem 3 c, Ψ_z = −w(y)φ_y/f², and the right side is O(y^k). So Ψ₀ = λ, and Ψ_s = μ_s is constant for 1 ≤ s < k. At y^k the right side is −c_k φ₁/w², with φ₁ = λf₁ + μ₁w. Hence

  Ψ_k = −c_k λ ∫ f₁/w² − c_k μ₁ ∫ 1/w + μ_k.

Here ∫ is the formal Laurent antiderivative. Its existence is a residue condition, and if that condition fails there is already a contradiction. Now φ_k = Σ_{j<k} μ_j f_{k−j} + Ψ_k w must be a power series, so Ψ_k may have a pole of order at most k. ∫ 1/w has a pole of order k − 1. ∫ f₁/w² has leading term proportional to z^{e−2k+1}, with non-zero coefficient because e − 2k ≠ −1. Its pole order is 2k − 1 − e > k. So λ = 0.

(c) Then y | φ, and centraliser-prime-order Theorem 3 c gives φ = 0.

(d) Decoupled means Φ_G^{{1,q}} = (g(z), g(y)), so the log field is w(z)∂_z + w(y)∂_y. Then φ = w(z) satisfies w·w′ + 0 = w·w′. ∎

**Lemma 7 (linear part and low sizes).**
- (a) For a prime q, [x_q]Z_ξ = [x_q]Z_G = |G[q]^c|/q, where c is a q-cycle.
- (b) Z_ξ and Z_G − x₁ agree on every monomial of size < 2k − 1.

*Proof.* (a) The linear part of Φ_G on all variables is x_d ↦ x_d + Σ_{j≥2} g_j x_{jd}, with g_j = [x_j]Z_G. This is multiplication by the Dirichlet series γ = 1 + Σ_{j≥2} g_j j^{−s} under x_d ↔ d^{−s}. Linear parts compose, and the linear part of exp(ν) is exp of the linear part of ν, so the linear part of ξ is log γ. Every term of (γ − 1)^i for i ≥ 2 is supported on products j₁⋯j_i with j's ≥ 2, so it misses the primes.

(b) Φ* − I raises size by at least k − 1. The terms (Φ* − I)^i x₁ with i ≥ 2 therefore have size ≥ 2k − 1. ∎

(W2 checks (a) at q = 2, 3, 5, 7, 11 for five species. At a composite it fails: for X + E₂, [x₄]Z_ξ = −1/8 (*mutation M3*).)

So the hypothesis of Lemma 6 b is explicit. For k = 2 it says that G has a structure on q points fixed by a q-cycle. For general k and q ≤ k it says that [x₁^a x_q]Z_G ≠ 0 for some a ≤ k − 2. Such a monomial has size a + q ≤ 2k − 2, so Lemma 7 b applies.

## 4. Decoupled systems and the assembly

**Theorem 8 (decoupled systems).** Suppose Z_G|_D involves x₁ only, say Z_G|_D = g(x₁). Then every φ ∈ S_D(G) without pure-x₁ part is zero, whatever ρ(G) is. In particular K_m(G) = 0 whenever G is decoupled on Div(m), m ≥ 2. This covers every free species at every m.

*Proof.* Φ_G^D sends x_d ↦ g(x_d), so ν_ξ = Σ_{d∈D} w(x_d)∂_d, with w(x) = Σ_{j≥k} c_j x^j. Write z = x₁, x′ for the other variables, and Ψ = φ/w(z) = Σ_α x′^α Ψ_α(z). Each Ψ_α is Laurent with pole order ≤ k, because φ_α = wΨ_α is a power series. The equation becomes w(z)Ψ_z + Σ_{d≠1} w(x_d)Ψ_{x_d} = 0, that is,

  w(z)Ψ_α′ = −Σ_{d≠1} Σ_{j≥k} c_j (α_d − j + 1) Ψ_{α−(j−1)e_d}.

Let r₀ = min{|α| : Ψ_α ≠ 0}. Since φ has no pure-z part, r₀ ≥ 1. For |α| = r₀ the right side vanishes, so Ψ_α = L_α is a constant. By induction on |α|, Ψ_α has pole order ≤ |α| − r₀: the j-term contributes a pole of order ≤ |α| − r₀ − (j − k) to Ψ_α. Writing L_α for the coefficient of z^{−(|α|−r₀)}, the j = k terms give, for |α| > r₀,

  (|α| − r₀) L_α = Σ_{d≠1} (α_d − k + 1) L_{α−(k−1)e_d}.

A step from β to γ = β + (k − 1)e_d carries the weight (γ_d − k + 1)/(|γ| − r₀) = β_d/(|γ| − r₀) ≥ 0. So L_γ is a non-negative combination of the L_α with |α| = r₀ and γ = α + (k − 1)β′, |β′| = (|γ| − r₀)/(k − 1).

Choose d* such that some α with L_α ≠ 0 has α_{d*} > 0. Order x′ lexicographically with d* first, and let α* be the largest α with |α| = r₀ and L_α ≠ 0. Then α*_{d*} ≥ 1. Take γ = α* + (k − 1)M e_{d*}. Any decomposition γ = α + (k − 1)β′ with |β′| = M has α_{d*} = α*_{d*} + (k − 1)(M − β′_{d*}) ≥ α*_{d*}, with equality only when β′ = M e_{d*}. A strict inequality would make α lexicographically larger than α*. So only α* contributes, along the single path of d*-steps, and

  L_γ = L_{α*} ∏_{i=1}^{M} (α*_{d*} + (i − 1)(k − 1)) / (i(k − 1)) ≠ 0.

Hence Ψ_γ has pole order M(k − 1), which exceeds k for M large. That contradicts pole order ≤ k, so Ψ = 0. ∎

For D = {1, p} this is centraliser-prime-order Theorem 4. The pure-z part is essential: w(z) itself is a solution (*mutation M2*: without that constraint, the Div(6) kernel for X + X² has a solution of weight 2).

**Lemma 9 (decoupling is prime-local for genuine species).** If a species G is decoupled at every prime q | m, then Z_G|_{Div(m)} involves x₁ only.

*Proof.* Suppose a monomial of Z_G|_{Div(m)} contains some x_d with d > 1. Then a permutation σ of that cycle type fixes a G-structure. Let L be the lcm of its cycle lengths and q a prime dividing L. Then σ^{L/q} has order q, so its cycles have lengths 1 and q, with at least one q-cycle. It fixes the same structure, which gives a positive coefficient of some x₁^a x_q^b with b ≥ 1. So G is not decoupled at q. ∎

**Theorem 10 (cycle-index rigidity).** Let G = X + G_k + ⋯ be a species such that every prime q at which G is not decoupled has S_{{1,q}}(G) = 0. By Lemma 6 it is enough that ρ(G) ≠ 0 and ord_z f₁ < k − 1 at each such q. Then K_m(G) = 0 for all m ≥ 2, and Z_V = tZ_ξ for every V ∈ 𝔠(ξ). A species H with H[∅] = ∅ and G∘H = H∘G has Z_H = 0 or Z_H = Z_{G^⟨t⟩} with t = |H[k]|/|G[k]|.

*Proof.* Take m ≥ 2. If G is decoupled on Div(m), Theorem 8 applies. Otherwise, by Lemma 9, G is not decoupled at some prime q | m. That q is rigid by hypothesis, and Theorem 5 applies (this includes m = q). Theorem 3 then gives Z_U = 0. For H: commuting-species Theorem 1 gives H = 0 or H ∈ 𝒢 with W_H ∈ 𝔠(ξ). Then Z_{W_H} = tZ_ξ, and exponentiating (Proposition 2, x₁ ↦ Z_H) gives Z_H = Z_{G^⟨t⟩}. The value of t is read off at x₁^k as in centraliser-prime-order Corollary 5. ∎

**Corollary 11 (examples).**

| G | k | ρ | non-decoupled primes | why rigid |
|---|---|---|---|---|
| X + E₂ | 2 | 1 | 2 | [x₂] = ½ |
| X + E₂ + E₃ | 2 | 1/3 | 2, 3 | [x₂] = ½, [x₃] = ⅓ |
| X + C₃ | 3 | 3/2 | 3 | [x₃] = ⅔ (a = 0 ≤ 1) |
| X + X·E₂ | 3 | 3/2 | 2 | [x₁x₂] = ½ (a = 1 ≤ 1) |
| X + 3E₃ | 3 | 3/2 | 2, 3 | [x₁x₂] = 3/2, [x₃] = 1 |
| free G (X + X², L₊, …) | any | any | none | Theorem 8 |

For X + E₂, t = |H[2]| ∈ ℕ and G^⟨t⟩ = G^{∘t}. So **every species commuting with X + E₂ has the cycle index of an iterate of X + E₂**. Centraliser-prime-order Corollary 5 reached only the marks of order 1 or prime. For L₊ (ρ = 0) the cycle-index statement is new at the level of the virtual Lie centraliser. For genuine commuting species, [commuting-species](commuting-species.md) already proves more for free G with c_k = 1.

## 5. Evidence, conjecture and what remains

- **Prime kernels (computational evidence).** W3: at decoupled primes, w(z) solves the unconstrained equation exactly (X + E₂ at 3 and 5, X + C₃ at 2, X + X·E₂ at 3, L₊ at 2 and 3). W4: at the seven covered pairs (G, q), the truncated S_q has no solution of weight k, and its lowest weight rises with the truncation. *Mutation M1*, which replaces Φ by the non-plethystic map x_d ↦ g(x_d), makes w(z) a solution for X + E₂ at q = 2. It is detected.
- **Composite kernels (computational evidence).** W5 uses a rule frozen before the run: the lowest weight of the truncated K_m rises from Dw to Dw + 6. It held for 13 pairs (G, m) with m ∈ {4, 6, 8, 9, 12}. Earlier persistent-looking solutions (L₊ at 6 and 9, X + X·E₂ at 9) die at truncation 28–38 (log, attempt 2), as Theorems 5 and 8 require.
- **Conjecture (supported, not proved).** If ρ(G) ≠ 0 and G is not decoupled at q, then S_{{1,q}}(G) = 0 even when ord_z f₁ ≥ k − 1. Evidence: X + E₂ + E₄, X + E₂ + X·C₃ and X + E₂ + X²·C₃ at q = 3, at truncations 14, 20 and 26 (log, gaps). With Theorem 10 this would give cycle-index rigidity for every species with ρ ≠ 0.
- **ρ = 0, non-free.** Lemma 6 b still gives S_{{1,q}} = K_q under the order condition. So composite orders reduce to the open prime-order question. For example, the whole cycle-index problem for X + X² + 3C₃ reduces to K₃ = 0: q = 3 has [x₃] = 2, and every other prime is decoupled.
- Not done: non-cyclic subgroups (beyond the cycle index), G₁ = aX with a ≥ 2, multisort and weighted versions. No second reader. `bll-2013` is used only for definitions and the plethysm, and `bll-1998` was not read.
