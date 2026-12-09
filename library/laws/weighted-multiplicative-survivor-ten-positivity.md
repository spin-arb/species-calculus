# Survivor #10 is weight-multiplicative: doubling-minorant certificates and algebraic obstructions for P₁₀(x)(x² + t)

- **id:** weighted-multiplicative-survivor-ten-positivity
- **kind:** law (a general doubling-minorant certificate for degree-2 weighted species over any commutative monoid; a sharp discriminant necessary condition; an unconditional proof that survivor #10 is weight-multiplicative, closing the WMS §7 two-root census; a uniform minorant table settling all ten census survivors; a purely algebraic 4 × 4 obstruction and deleted-vertex minor identity for P₁₀(x)(x² + t); forced high-t deficit structure at the t²-loop)
- **notation:** as in [weighted-multiplicative-species](weighted-multiplicative-species.md) (WMS), [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) (WMC), [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) (WMSv) and [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) (WM10). M is a commutative monoid, ℤ[M] and ℚ[M] its monoid rings, ℕ[M] and ℚ≥0[M] the elements with non-negative coefficients; f ≥ g means f − g ∈ ℚ≥0[M] (coefficientwise). For E(s) = 1 + c₁s + c₂s² with c₁, c₂ ∈ ℕ[M], P_E(x) = x² − c₁x + c₂, Δ = c₁² − 4c₂, and p_k = p_k(E) are its power sums (p₀ = 2, p₁ = c₁, p_k = c₁p_{k−1} − c₂p_{k−2}). For the census, M = (ℕ, +) so ℕ[M] = ℕ[t]. Survivor #10 is c₁ = 3 + t + t², c₂ = 2 + t + 3t², with P₁₀(x) = x² − c₁x + c₂. For an n × n matrix B over ℕ[t], det(xI − B) = Σ_{k=0}^n (−1)^k e_k(B) x^{n−k}, B₀ = B|_{t=0}, N_k = tr B^k, and B^{(−v)} denotes the (n − 1) × (n − 1) principal submatrix obtained by deleting row and column v.
- **standing:** independently proved throughout, marked per assertion. Theorems 1 and 5 and Propositions 2 and 6 have complete written proofs here. Corollaries 3, 5.1 and 5.2 and Proposition 4 combine those theorems with exact finite integer/rational checks verified in `research/enrichment-and-transport/survivor-ten-positivity/witness.py` (711 checks, 0 failures, 5/5 named mutations detected, under 1 s). No floating-point arithmetic and no SMT solver are used. No second reader.
- **statement:** (1) **Doubling-minorant certificate (Theorem 1):** for E(s) = 1 + c₁s + c₂s² over ℕ[M], if B ∈ ℚ≥0[M], γ ∈ ℚ with γ ≥ 2, and K₀ ≥ 1 satisfy B² ≥ c₂, (γ² − γ)B ≥ c₁, p_k ∈ ℕ[M] for 1 ≤ k < K₀, and p_k ≥ γB^k for K₀ ≤ k ≤ 2K₀ − 1 (all coefficientwise), then p_k ≥ γB^k for every k ≥ K₀, hence p_k ∈ ℕ[M] for all k ≥ 1 and F_E is weight-multiplicative. (2) **Necessary condition (Proposition 2):** over ℕ[t], if E is not a square (1 + Bs)², a doubling minorant exists only if Δ(t) > 0 for every real t > 0 (and γ = 2 whenever Δ(0) = 0 with c₂(0) > 0). The weight-multiplicative alphabet (1 + s)(1 + ts) has Δ(1) = 0 and therefore admits no doubling minorant. (3) **Survivor #10 is weight-multiplicative (Corollary 3):** taking B(t) = (19 + 4t + 11t²)/12, γ = 5/2 and K₀ = 25 settles survivor #10 unconditionally (exact integer verification for k ≤ 49). Every survivor of the WMS §7 two-root census is now proved weight-multiplicative; in fact, Theorem 1 settles all ten census survivors #1–#10 uniformly with K₀ ≤ 31 (Proposition 4). (4) **Algebraic 4 × 4 obstruction for P₁₀(x)(x² + t) (Theorem 5):** every n × n certificate B over ℕ[t] of x^{n−4}P₁₀(x)(x² + t) satisfies [t¹]e₄(B^{(−v_T)}) = 2 + m_{3,0}^{(v_T)} + m_{4,t}^{(v_T)} ≥ 2, where v_T is the unique t-loop vertex. At n = 4, B^{(−v_T)} is 3 × 3, so e₄(B^{(−v_T)}) = 0 < 2: this replaces WMSv §4.1 Proposition 4.3's uncertified SMT run with a six-line algebraic proof, and forces explicit cycle structure for every n ≥ 5. (5) **High-t deficit structure (Proposition 6):** for every n × n certificate of P₁₀(x)(x² + t) or P₁₀(x)(x⁴ − t²), the deficit generating function forces [t^{2k}]N_k = 1, [t^{2k−1}]N_k = k, [t^{2k−2}]N_k = C(k, 2) (k ≥ 2) and [t^{2k−3}]N_k = C(k, 3) + 2k (k ≥ 3). Consequently, whenever the t-loop and t²-loop coincide (v_U = v_T), that vertex lies on no 2-cycle of any weight, and every 3-cycle through it has weight exactly t³ (at most two in the graph); when v_U ≠ v_T, there is a unique 2-cycle of weight t³. Whether P₁₀(x)(x² + t) or P₁₀(x)(x⁴ − t²) admits a matrix certificate at some size n ≥ 5 remains *unknown*.
- **hypotheses:** those of WMS, WMC, WMSv and WM10: weighted species of finite sets, natural weight-preserving bijections, commutative monoid weights M (M = (ℕ, +) with ℕ[M] = ℕ[t] for the census), one sort. For r = 2, F_E is weight-multiplicative iff c₂ ∈ ℕ[M] and p_k(E) ∈ ℕ[M] for all k ≥ 1 (WMS Theorem 6).
- **sources:** no new source reading. Definitions are inherited from WMS (`bll-2013`, SHA-256 `8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9`, pp. 76–79 and 88). `bll-1998` was not read; whether it treats any of this is *unknown*. Everything else is elementary algebra over commutative monoid rings and cycle-cover expansions of principal minors.
- **dependencies:** [weighted-multiplicative-species](weighted-multiplicative-species.md) Theorem 6 and §7 census; [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) Corollary 2; [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) Theorem 1, Corollary 1.1 and §4.1 Proposition 4.3 (pinned at `0e532e1c`); [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) Theorem 1 and Propositions 2–3 (pinned at `0e532e1c`).

## 1. The doubling-minorant certificate

Every previous positivity certificate for r = 2 in this library relied on representing p_k as a matrix trace (WMS Proposition 7, WMC Proposition 3), a diagonal real alphabet (WMC Theorem 6, WMSv Proposition 2), or a matrix trace minus a removable cycle (WMSv Theorem 3, WM10 Theorem 1). For r = 2, however, the power sums satisfy exact doubling identities directly in ℤ[M]:

  p_{2k} = p_k² − 2 c₂^k,        p_{2k+1} = p_k p_{k+1} − c₁ c₂^k       (k ≥ 1).

Both follow by expanding (α^k + β^k)² = α^{2k} + β^{2k} + 2(αβ)^k and (α^k + β^k)(α^{k+1} + β^{k+1}) = α^{2k+1} + β^{2k+1} + (αβ)^k(α + β) in the universal ring ℤ[c₁, c₂] of symmetric polynomials in two variables. Because coefficientwise non-negativity in ℚ[M] is closed under addition and multiplication, any positive minorant B of the dominant root whose square dominates c₂ propagates itself inductively by doubling.

**Theorem 1 (doubling-minorant certificate).** *Independently proved.* Let M be a commutative monoid and E(s) = 1 + c₁s + c₂s² with c₁, c₂ ∈ ℕ[M]. Suppose there exist B ∈ ℚ≥0[M], a rational γ ≥ 2, and an integer K₀ ≥ 1 such that, coefficientwise in ℚ[M]:
1. B² ≥ c₂;
2. (γ² − γ)B ≥ c₁;
3. p_k(E) ∈ ℕ[M] for 1 ≤ k < K₀;
4. p_k(E) ≥ γ B^k for K₀ ≤ k ≤ 2K₀ − 1.

Then p_k(E) ≥ γ B^k coefficientwise for every k ≥ K₀. In particular, p_k(E) ∈ ℕ[M] for every k ≥ 1, so F_E is weight-multiplicative.

*Proof.* We show p_m ≥ γ B^m coefficientwise for all m ≥ K₀ by strong induction on m. The range K₀ ≤ m ≤ 2K₀ − 1 is hypothesis (4). Let m ≥ 2K₀ and assume the bound for all indices in [K₀, m − 1]. Because f ≥ g ≥ 0 and u ≥ v ≥ 0 in ℚ[M] imply fu − gv = (f − g)u + g(u − v) ≥ 0, hypothesis (1) and c₂ ≥ 0 give B^{2k} = (B²) ^k ≥ c₂^k for every k ≥ 1.
- If m = 2k is even, then k ≥ K₀, so p_k ≥ γ B^k ≥ 0. Squaring yields p_k² ≥ γ² B^{2k}. Combining with −2 c₂^k ≥ −2 B^{2k} and γ² − 2 ≥ γ (which holds for γ ≥ 2) gives
  p_{2k} = p_k² − 2 c₂^k ≥ (γ² − 2) B^{2k} ≥ γ B^{2k}.
- If m = 2k + 1 is odd, then K₀ ≤ k < k + 1 < m, so p_k ≥ γ B^k ≥ 0 and p_{k+1} ≥ γ B^{k+1} ≥ 0. Multiplying gives p_k p_{k+1} ≥ γ² B^{2k+1}. Since c₁ ≥ 0 and B^{2k} ≥ c₂^k, we have c₁ c₂^k ≤ c₁ B^{2k}. By hypothesis (2), γ² B − c₁ ≥ γ B, so
  p_{2k+1} = p_k p_{k+1} − c₁ c₂^k ≥ B^{2k}(γ² B − c₁) ≥ γ B^{2k+1}.

Since p_m ∈ ℤ[M] and γ B^m ∈ ℚ≥0[M], it follows that p_m ∈ ℕ[M] for all m ≥ K₀. Together with hypothesis (3), p_k(E) ∈ ℕ[M] for every k ≥ 1, and WMS Theorem 6 makes F_E weight-multiplicative. ∎

*Remark (why r = 2 is special).* For r ≥ 3, the identity p_{2k} = p_k² − 2 e₂(α^k) involves the power sum of the exterior square rather than a pure power c₂^k, so a single polynomial inequality B² ≥ c₂ does not control the subtracted term. Extending Theorem 1 to r ≥ 3 would require a simultaneous minorant/majorant bound for all elementary symmetric functions of the k-th powers.

**Proposition 2 (scope and sharp necessary condition).** *Independently proved.* Take M = (ℕ, +), so c₁, c₂ ∈ ℕ[t] with c₂ ≠ 0, and assume E is not a square (1 + B₀s)².
(a) If E admits a doubling-minorant certificate (B, γ, K₀) with B ∈ ℚ≥0[t], then the discriminant Δ(t) = c₁(t)² − 4c₂(t) satisfies Δ(t) > 0 for every real t > 0. Furthermore, if Δ(0) = 0 with c₂(0) > 0 (or if the leading-term discriminant vanishes), then necessarily γ = 2.
(b) Conversely, not every weight-multiplicative degree-2 species admits a doubling minorant: the alphabet E(s) = (1 + s)(1 + ts) = 1 + (1 + t)s + ts² has p_k = 1 + t^k ∈ ℕ[t] for all k ≥ 1, yet Δ(t) = (1 − t)² vanishes at t = 1, so no doubling minorant exists for it.

*Proof.* (a) By Theorem 1, p_k(t) ≥ γ B(t)^k ≥ 0 for all k ≥ K₀ and real t > 0. For any fixed t > 0, if Δ(t) < 0 then the roots of P_E(x) are non-real conjugates √c₂(t)·e^{±iθ} with θ ∈ (0, π), so p_k(t) = 2 c₂(t)^{k/2} cos(kθ) is negative for infinitely many k, contradicting p_k(t) ≥ 0. Hence Δ(t) ≥ 0 for all t > 0, with real roots α(t) ≥ β(t) ≥ 0. Taking k-th roots of γ B(t)^k ≤ α(t)^k + β(t)^k ≤ 2 α(t)^k and letting k → ∞ yields B(t) ≤ α(t), while B² ≥ c₂ gives √c₂(t) ≤ B(t). Suppose Δ(t₀) = 0 at some t₀ > 0. Then α(t₀) = β(t₀) = √c₂(t₀), forcing B(t₀) = α(t₀) and p_k(t₀) = 2 B(t₀)^k for all k ≥ K₀. Because p_k − γ B^k ∈ ℚ≥0[t] and γ ≥ 2, evaluating at t₀ > 0 forces γ = 2 and p_k(t) − 2 B(t)^k ≡ 0 identically as a polynomial in t for every k ≥ K₀. Now the universal identity
  p_k p_{k+2} − p_{k+1}² = (α^k + β^k)(α^{k+2} + β^{k+2}) − (α^{k+1} + β^{k+1})² = (αβ)^k(α − β)² = c₂^k Δ
vanishes at k = K₀ (since p_k = 2 B^k for k = K₀, K₀ + 1, K₀ + 2). Because c₂ ≠ 0 in the integral domain ℤ[t], Δ ≡ 0, so c₁² = 4c₂ and E = (1 + (c₁/2)s)², contradicting the hypothesis. At t = 0, if Δ(0) = 0 and c₂(0) > 0, then √c₂(0) ≤ B(0) ≤ α(0) = √c₂(0) forces B(0) = α(0) > 0 and 2 α(0)^k = p_k(0) ≥ γ B(0)^k = γ α(0)^k, whence γ ≤ 2 and so γ = 2; the leading-term argument is identical. (b) Immediate from (a) since E(s) = (1 + s)(1 + ts) is not a square and Δ(1) = 0. *Check (W3):* the discriminant identity is verified symbolically on survivor #10 for 0 ≤ k ≤ 14, and Δ((1 + s)(1 + ts)) = (1 − t)² with p_k = 1 + t^k for k ≤ 30. ∎

## 2. Survivor #10 is weight-multiplicative; the WMS §7 census is settled

**Corollary 3 (survivor #10 is weight-multiplicative).** *Independently proved (finite integer verification in W1).* For survivor #10, c₁ = 3 + t + t² and c₂ = 2 + t + 3t², Theorem 1 holds with

  B(t) = (19 + 4t + 11t²) / 12,        γ = 5/2,        K₀ = 25.

Hence p_k(E₁₀) ∈ ℕ[t] for every k ≥ 1, and F_{E₁₀} is weight-multiplicative.

*Proof.* Every condition of Theorem 1 is checked directly in exact integer arithmetic:
1. 144 B(t)² = (19 + 4t + 11t²)² = 361 + 152t + 434t² + 88t³ + 121t⁴ ≥ 288 + 144t + 432t² = 144 c₂(t), coefficientwise.
2. γ = 5/2 ≥ 2, and (γ² − γ)B(t) = (15/4)B(t) = 95/16 + (5/4)t + (55/16)t² ≥ 3 + t + t² = c₁(t), coefficientwise.
3. p_k(E₁₀) ∈ ℕ[t] for 1 ≤ k ≤ 24, and 2 · 12^k p_k(E₁₀) ≥ 5 (19 + 4t + 11t²)^k coefficientwise for 25 ≤ k ≤ 49 (W1).

Theorem 1 therefore gives p_k(E₁₀) ≥ (5/2) B(t)^k for all k ≥ 25, so p_k(E₁₀) ∈ ℕ[t] for all k ≥ 1. Since c₂ ∈ ℕ[t], WMS Theorem 6 makes F_{E₁₀} weight-multiplicative. ∎

*Check (W1, M1–M4):* W1 verifies conditions (1)–(3) in exact integer arithmetic, confirms the doubling identities for k ≤ 49, and confirms that 2 · 12^k p_k ≥ 5(19 + 4t + 11t²)^k continues through k = 100. Lowering B's t²-coefficient from 11/12 to 10/12 breaks B² ≥ c₂ (M1); lowering γ to 3/2 breaks γ ≥ 2 (M2); lowering K₀ to 24 fails at p₂₄ − (5/2)B²⁴ (M3); perturbing c₂ to 2 + t + 4t² fails the base check (M4).

Because survivors #2–#9 were proved in WMC Proposition 3 and survivor #1 in WMSv Corollary 4, Corollary 3 completes the WMS §7 two-root census: **all ten census survivors are weight-multiplicative**. In fact, Theorem 1 settles all ten uniformly without matrices or removable cycles.

**Proposition 4 (uniform doubling-minorant certificates for all ten census survivors).** *Independently proved (finite exact verifications in W2).* Every survivor of the WMS §7 census (numbered as in WMC §1) satisfies Theorem 1 with the explicit parameters below:

| survivor | (c₁, c₂) | B(t) | γ | K₀ (checks k ≤ 2K₀ − 1) |
|---|---|---|---|---|
| #1 | (1 + 2t + t², 3t²) | (1 + 9t + t²)/5 | 3 | 8 (k ≤ 15) |
| #2 | (2 + t + t², 1 + 2t²) | (5 + 5t + 3t²)/5 | 2 | 7 (k ≤ 13) |
| #3 | (2 + t + 2t², 1 + 3t²) | (5 + 3t + 7t²)/5 | 2 | 4 (k ≤ 7) |
| #4 | (2 + 2t + t², 3t + 3t²) | (9 + 17t + t²)/10 | 4 | 31 (k ≤ 61) |
| #5 | (2 + 2t + t², 1 + 3t²) | (5 + 7t + 3t²)/5 | 2 | 4 (k ≤ 7) |
| #6 | (2 + 2t + t², 1 + t + 3t²) | (5 + 6t + 4t²)/5 | 2 | 5 (k ≤ 9) |
| #7 | (3 + t + t², 1 + 3t²) | (9 + 2t + 4t²)/5 | 5/2 | 6 (k ≤ 11) |
| #8 | (3 + t + t², 1 + t + 3t²) | (9 + 2t + 4t²)/5 | 5/2 | 9 (k ≤ 17) |
| #9 | (3 + t + t², 2 + 3t²) | (9 + 2t + 4t²)/5 | 5/2 | 9 (k ≤ 17) |
| #10 | (3 + t + t², 2 + t + 3t²) | (19 + 4t + 11t²)/12 | 5/2 | 25 (k ≤ 49) |

Notice that survivors #2, #3, #5 and #6 have Δ(0) = 0 with c₂(0) = 1 > 0, and each indeed achieves γ = 2 with B(0) = 1, matching Proposition 2(a). Survivors #1 and #10 fail support closure (WMSv Corollary 1.1), so neither has a matrix certificate of any size over ℝ≥0[t^{±1/m}]; Theorem 1 bypasses closed-walk models altogether by working directly with the polynomial doubling identities.

## 3. Algebraic obstructions and forced structure for P₁₀(x)(x² + t) certificates

Although Corollary 3 settles survivor #10 unconditionally, the question left by WM10 and WMSv §4.1 — whether the removable-factor targets P₁₀(x)(x² + t) or P₁₀(x)(x⁴ − t²) admit an ℕ[t]-matrix certificate — remains open and bears on the weighted Kim–Ormes–Roush problem (WM10 §4). WMSv Proposition 4.3 excluded 4 × 4 certificates of P₁₀(x)(x² + t) by an uncertified SMT solver run. The following identity exploits the removable factor's coefficient [t¹]e₄ = [t⁰]c₂ = 2 to give a short, solver-free proof of that obstruction and a general constraint valid at every size n.

**Theorem 5 (deleted-v_T minor identity and algebraic 4 × 4 obstruction).** *Independently proved.* Let B be an n × n matrix over ℕ[t] whose characteristic polynomial is x^{n−4} P₁₀(x)(x² + t). Then B has a unique vertex v_T carrying a weight-t loop (multiplicity 1), and

  [t¹] e₄(B^{(−v_T)}) = 2 + m_{3,0}^{(v_T)} + m_{4,t}^{(v_T)} ≥ 2,

where m_{3,0}^{(v_T)}, m_{4,t}^{(v_T)} ∈ ℕ count directed weight-0 3-cycles and directed weight-t 4-cycles through v_T (with edge-weight multiplicities).

*Proof.* The target is P₁₀(x)(x² + t) = x⁴ − (3 + t + t²)x³ + (2 + 2t + 3t²)x² − (3t + t² + t³)x + (2t + t² + 3t³), so e₃(B₀) = [t⁰]e₃(B) = 0 and [t¹]e₄(B) = 2. Its traces satisfy N₁ = 3 + t + t², [t]N₂ = 2, [t²]N₃ = 0 and [t²]N₄ = 2 (W4).
1. From [t]N₁ = 1, there is a unique vertex v_T carrying a weight-t loop T (multiplicity 1).
2. From [t²]N₃ = 0, v_T carries no weight-0 loop L (else T·T·L has length 3 and weight t²) and lies on no weight-t 2-cycle C_{2,t} (else T·C_{2,t} has length 3 and weight t²).
3. Hence every weight-t closed walk of length 2 is a 2-cycle, so 2 Σ_{i<j}[t](b_{ij}b_{ji}) = [t]N₂ = 2: there is a unique weight-t 2-cycle C_{2,t} (multiplicity 1), avoiding v_T. Its square C_{2,t}², read from its two vertices, gives two closed walks of length 4 and weight t² avoiding v_T, which already exhaust [t²]N₄ = 2.
4. Because no cancellation occurs in tr B⁴, no closed walk of length 4 and weight t² can pass through v_T. Therefore v_T lies on no weight-0 2-cycle C_{2,0} (else T·T·C_{2,0} has length 4, weight t²) and on no weight-t 3-cycle C_{3,t} (else T·C_{3,t} has length 4, weight t²).

Now expand e₄(B) = Σ_{|S|=4} Σ_{σ ∈ Sym(S)} sgn(σ) ∏_{i ∈ S} b_{i, σ(i)}, where sgn(σ) = (−1)^{4 − cycles(σ)}, and extract [t¹]e₄(B) = 2. Partition the 4-element subsets S according to whether v_T ∈ S:
- **Terms with v_T ∉ S:** their sum is by definition [t¹]e₄(B^{(−v_T)}).
- **Terms with v_T ∈ S:** let C be the cycle of σ containing v_T, of length ℓ ∈ {1, 2, 3, 4}. Because all entries lie in ℕ[t] and the product has total t-degree 1, either C has weight t¹ and S \ C has weight t⁰, or vice versa.
  - *ℓ = 1:* by (1)–(2), [t⁰]b_{v_T, v_T} = 0 and [t¹]b_{v_T, v_T} = 1, so C is the loop T and σ|_{S \ {v_T}} is a weight-0 permutation on 3 vertices of V \ {v_T} with the same sign. Summing over S \ {v_T} gives e₃(B₀^{(−v_T)}). On the other hand, expanding e₃(B₀) = 0 by whether v_T ∈ S' (|S'| = 3): v_T carries no weight-0 loop and no weight-0 2-cycle, so the only terms with v_T ∈ S' are directed weight-0 3-cycles through v_T (sign +1). Hence 0 = e₃(B₀) = e₃(B₀^{(−v_T)}) + m_{3,0}^{(v_T)}, so e₃(B₀^{(−v_T)}) = −m_{3,0}^{(v_T)}.
  - *ℓ = 2:* C would be a weight-0 or weight-t 2-cycle through v_T, both forbidden by (2) and (4). Contribution: 0.
  - *ℓ = 3:* if C has weight t¹, it is forbidden by (4); if C has weight t⁰, then the remaining fixed point w ∈ S \ C would carry a weight-t loop, contradicting uniqueness of v_T in (1). Contribution: 0.
  - *ℓ = 4:* C is a directed weight-t 4-cycle through v_T, with sgn(σ) = (−1)^{4−1} = −1. Contribution: −m_{4,t}^{(v_T)}.

Summing both parts yields 2 = [t¹]e₄(B) = [t¹]e₄(B^{(−v_T)}) − m_{3,0}^{(v_T)} − m_{4,t}^{(v_T)}, which is the stated identity. ∎

*Check (W4, M5):* W4 verifies the identity on 30 random matrices of sizes 4, 5 and 6 over ℕ[t] satisfying the v_T hypotheses (with nontrivial m_{3,0}^{(v_T)} > 0 and m_{4,t}^{(v_T)} > 0 both exercised). Dropping the hypothesis that v_T lies on no weight-t 3-cycle breaks the identity on an explicit 4 × 4 matrix (M5).

**Corollary 5.1 (solver-free 4 × 4 obstruction).** *Independently proved.* No 4 × 4 matrix over ℕ[t] has characteristic polynomial P₁₀(x)(x² + t).

*Proof.* For n = 4, B^{(−v_T)} is 3 × 3, so e₄(B^{(−v_T)}) = 0, contradicting Theorem 5. ∎

**Corollary 5.2 (forced cycle structure for every n ≥ 5).** *Independently proved.* In any n × n certificate B of x^{n−4}P₁₀(x)(x² + t), the positive-sign terms of [t¹]e₄(B^{(−v_T)}) are solely (i) pairs of disjoint 2-cycles (the unique C_{2,t} and a weight-0 2-cycle avoiding v_T and C_{2,t}) and (ii) pairs (C_{3,t}, L) of a directed weight-t 3-cycle avoiding v_T and a weight-0 loop L outside C_{3,t} (no weight-0 3-cycle can pair with a weight-t loop in B^{(−v_T)}, because v_T is unique). Therefore

  #{C_{2,0} disjoint from C_{2,t} and v_T} + Σ_{C_{3,t} avoiding v_T} (Σ_{k ∉ C_{3,t}} [t⁰]b_{kk}) ≥ 2 + m_{3,0}^{(v_T)} + m_{4,t}^{(v_T)} ≥ 2.

In particular, in any certificate whose weight-0 part has no 2-cycle (for instance, diagonal (2, 1, 0, …, 0), the rome skeleton of WM10 §3), there must exist weight-t directed 3-cycles avoiding v_T whose complement weight-0 loop sum totals at least 2. ∎

**Proposition 6 (high-t deficit expansion and forced structure at v_U).** *Independently proved.* Let B be an n × n certificate over ℕ[t] of either x^{n−4}P₁₀(x)(x² + t) or x^{n−6}P₁₀(x)(x⁴ − t²), and define the **deficit** of a closed walk of length k and weight t^E to be δ = 2k − E. Then for every k ≥ 1:
- deg_t N_k = 2k, [t^{2k}]N_k = 1, [t^{2k−1}]N_k = k;
- [t^{2k−2}]N_k = C(k, 2) for all k ≥ 2;
- [t^{2k−3}]N_k = C(k, 3) + 2k for all k ≥ 3.

Let v_U be the unique vertex carrying the weight-t² loop U and v_T the unique vertex carrying the weight-t loop T. Then:
1. No closed walk of length k has t-degree > 2k (δ < 0), and the only closed walks of deficit 0 are U^k at v_U.
2. **If v_U = v_T:** the words in {U, T}^k at v_U already exhaust all 1, k and C(k, 2) closed walks of deficit 0, 1 and 2 for every k ≥ 2. Combined with the low-t forced structure (Theorem 5 steps 2–4 and WM10 Proposition 3):
   - vertex v_U = v_T lies on **no 2-cycle of any weight** (b_{v_U, j} b_{j, v_U} = 0 for every j ≠ v_U);
   - every 3-cycle through v_U = v_T has weight **exactly t³**, and there are at most two directed 3-cycles of weight t³ in the entire graph.
3. **If v_U ≠ v_T:** there is a unique 2-cycle of weight t³ (multiplicity 1), and no other 2-cycle of weight ≥ t².

*Proof.* Set t = 1/u and z = u²w in P₁₀(z, t) = 1 − (3 + t + t²)z + (2 + t + 3t²)z², so [u^j w^k](−log P₁₀(u²w, 1/u)) = ([t^{2k−j}]p_k)/k. Directly,

  P̃(w, u) := P₁₀(u²w, 1/u) = (1 − w − uw) − 3u²w(1 − w) + u³w² + 2u⁴w².

Dividing by 1 − w − uw = (1 − w)(1 − uw/(1 − w)) and working modulo u⁴:

  P̃(w, u) / (1 − w − uw) ≡ 1 − 3u²w(1 + uw/(1 − w)) + u³w²/(1 − w) = 1 − 3u²w − 2u³w²/(1 − w)   (mod u⁴).

Taking −log gives −log P̃(w, u) ≡ −log(1 − w − uw) + 3u²w + 2u³w²/(1 − w) (mod u⁴), while −log(1 − w − uw) = Σ_{k≥1} (w^k/k)(1 + u)^k. Extracting k[u^j w^k] yields [t^{2k}]p_k = 1, [t^{2k−1}]p_k = k, [t^{2k−2}]p_k = C(k, 2) + 3[k = 1], and [t^{2k−3}]p_k = C(k, 3) + 2k[k ≥ 2] for all k ≥ 1. Under the substitution, 1 + tz² = 1 + u³w² changes only (k, j) = (2, 3) (mod u⁶), and 1 − t²z⁴ = 1 − u⁶w⁴ = 1 + O(u⁶) changes none of j ≤ 3. This proves the four coefficient formulas for both targets.

(1) Since deg_t N_k = 2k and [t^{2k}]N_k = 1 while U^k already contributes 1, no other closed walk has δ ≤ 0. (2) When v_U = v_T, the words in {U, T}^k with j occurrences of T contribute C(k, j) distinct closed walks of length k and deficit j, exhausting j = 0, 1, 2 for all k ≥ 2. Hence no 2-cycle through v_U = v_T can have weight t² (δ = 2), t³ (δ = 1) or ≥ t⁴ (δ ≤ 0); weights t⁰ and t¹ at v_T are excluded by Theorem 5 steps 2 and 4 (and WM10 Proposition 3 for P₁₀(x)(x⁴ − t²)). Thus v_U = v_T lies on no 2-cycle of any weight. For 3-cycles through v_U = v_T: weights ≥ t⁴ have δ ≤ 2 and are exhausted by {U, T}³; weight t² is excluded by [t²]N₃ = 0; weight t¹ is excluded because T·C_{3,t} is a length-4 weight-t² walk through v_T, while [t²]N₄ is already exhausted by the weight-t 2-cycle square(s) avoiding v_T (2 walks for P₁₀(x)(x² + t), 4 for P₁₀(x)(x⁴ − t²)); weight t⁰ is excluded identically because U·C_{3,0} is a length-4 weight-t² walk through v_U = v_T. Thus every 3-cycle through v_U = v_T has weight exactly t³. At k = 3, [t³]N₃ = C(3, 3) + 6 = 7, T³ contributes 1, and each directed 3-cycle of weight t³ has 3 distinct rotations, so at most (7 − 1)/3 = 2 directed 3-cycles of weight t³ exist in the graph. (3) When v_U ≠ v_T, U·T does not exist, and [t³]N₂ = 2 cannot arise from loops (since the diagonal has sum 3 + t + t² and v_U ≠ v_T), so 2 Σ_{i<j}[t³](b_{ij}b_{ji}) = 2 gives a unique 2-cycle of weight t³. Weight t² is excluded by T² already exhausting [t²]N₂ = 1, and weights ≥ t⁴ by U² exhausting [t⁴]N₂ = 1 and deg_t N₂ = 4. *Check (W5):* the mod-u⁴ factorisation, all four coefficient formulas for k ≤ 30 on both targets, and the 2 × 2 splitting block [[t², 1], [t³, t]] with characteristic polynomial x(x − t − t²) (showing how Case 3 mimics Case 2 at every deficit order). ∎

## 4. Open

- **Settled here:** survivor #10 is **weight-multiplicative** (Corollary 3), completing the WMS §7 two-root census. Pointers in WMS §7/§9, WMSv §4–§5 and WM10 §4 can be updated in a later edit; those files are left untouched here to avoid write conflicts with concurrent holds.
- *Unknown.* Whether P₁₀(x)(x² + t) or P₁₀(x)(x⁴ − t²) admits an ℕ[t]-matrix certificate at some size n ≥ 5, and more generally whether a weighted Kim–Ormes–Roush realisation theorem holds (WM10 §4). Corollary 5.1 rules out n = 4 algebraically, and Theorem 5 / Proposition 6 narrow any n ≥ 5 candidate. If no certificate exists, survivor #10 is proved weight-multiplicative without even a removable-cycle walk model of that form.
- *Unknown.* A converse to Proposition 2: for an irreducible degree-2 polynomial E(s) = 1 + c₁s + c₂s² over ℕ[t], does Δ(t) > 0 for all t > 0 together with p_k(E) ∈ ℕ[t] for all k ≥ 1 imply the existence of a doubling-minorant certificate (B, γ, K₀)?
- *Unknown.* A doubling-minorant analogue for r ≥ 3 controlling all monomial symmetric evaluations φ_E(m_λ).
