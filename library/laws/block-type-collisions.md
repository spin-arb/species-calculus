# Assemblies with equal type series: when two block species with the same derivative cannot be told apart by types

- **id:** `block-type-collisions`
- **kind:** law (an exact criterion with its leading-term obstruction) and counterexample (two explicit families of colliding pairs, one invisible to the cycle index and one visible to it)
- **notation:** As in [block-decomposition](block-decomposition.md) and [graph-blocks](graph-blocks.md): a *block species* B has B[S] = ∅ for |S| ≤ 1; K_B is the species of B-assemblies and R = K_B^• its rooted version, the unique solution of R ≅ X·E(B′(R)). F(x), F̃(x), Z_F are the labelled, type and cycle-index series; p_k power sums, with p_k of weight k. E_μ = E_{μ₁}E_{μ₂}⋯ for a partition μ, X = E₁. P_k is the power-sum species of [mark-gap-constructions](mark-gap-constructions.md) §1, the integer combination of the E_μ with Z_{P_k} = p_k. For a virtual species V, V_n is its degree-n part and t(V_n) = Z_{V_n}(1, 1, …) its number of types (positive minus negative).
- **standing:** Theorems 1–3 and Lemma 0 independently proved. Computational evidence for the construction of Theorem 3 (b) in [witness.py](../../research/construction-discovery/block-type-collisions/witness.py), exact integer arithmetic to degree 22, 340 checks, 0 failures, three mutations each detected ([witness-output.txt](../../research/construction-discovery/block-type-collisions/witness-output.txt)); frozen rule in [log.md](../../research/construction-discovery/block-type-collisions/log.md). No second reader.
- **statement:** Let B, B̃ be block species with B′ ≅ B̃′, and V = B − B̃ (a virtual species with V′ = 0, so Z_V ∈ ℚ[p₂, p₃, …]).
  1. K_B − K_B̃ = V∘R as virtual species. So K_B and K_B̃ always have the same labelled series, their cycle indices differ by Z_V∘Z_R, and their type series differ by **τ_V(x) = Z_V(0, R̃(x²), R̃(x³), …)** (Theorem 1).
  2. K̃_B = K̃_B̃ iff τ_V = 0. If n₀ is the least degree in which Z_B and Z_B̃ differ, then τ_V = (t(B_{n₀}) − t(B̃_{n₀}))·x^{n₀} + O(x^{n₀+1}). So equal type series of assemblies force equal type counts of B and B̃ in degree n₀, and n₀ ≥ 4 (Theorem 2).
  3. Both kinds of collision exist (Theorem 3): (a) *invisible:* B = E₂² + E₄ and B̃ = X·E₃ + E₂(E₂) have B′ ≅ B̃′ and Z_B = Z_B̃, so Z_{K_B} = Z_{K_B̃}, yet K_B ≇ K_B̃; (b) *visible:* there are block species B ≇ B̃ with B′ ≅ B̃′, Z_B ≠ Z_B̃ (they differ first in degree 4 by (p₄ − p₂²)/2) and K̃_B = K̃_B̃. B and B̃ are the positive and negative parts of V = ½(P₄ − P₂²) + Σ_{n≥5} t_n P_n, with the integers t_n fixed recursively. Up to degree 22 the only nonzero t_n are t₁₀ = 14, t₁₆ = 616 and t₂₂ = 70 350.
- **hypotheses:** finite label sets; B, B̃ block species with B′ ≅ B̃′. Theorem 1 and Theorem 2 need nothing more. The pairs of Theorem 3 are specific.
- **sources:** this record answers the open item of [graph-blocks](graph-blocks.md) §5 ("for which pairs B ≇ B̃ with B′ ≅ B̃′ do K_B and K_B̃ have equal type series?"), and it has no source locator of its own. Every source fact it uses is located in a dependency: the type series and cycle index of a substitution, `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9) Theorem 2.15, p. 39, as located and proved in [substitution-exercises](substitution-exercises.md) (d); Z_{F′} = ∂Z_F/∂p₁ in [derivative-calculus](derivative-calculus.md). `bll-1998` was not read; whether it says anything about this question is `unknown`.
- **dependencies:** [block-decomposition](block-decomposition.md) (Theorem 1, uniqueness of R; Theorem 2 with Corollary 5, K_B + R·B′(R) ≅ R + B(R), and its series); [graph-blocks](graph-blocks.md) (Theorem 3: K_B ≅ K_B̃ ⇒ B ≅ B̃; the X²/2E₂ example, which is the case Z_V = −p₂); [mark-gap-constructions](mark-gap-constructions.md) §1 (P_k, its integrality and Z_{P_k} = p_k); [series-invariant-hierarchy](series-invariant-hierarchy.md) (the degree-4 pair E₂² + E₄, X·E₃ + E₂(E₂) with equal cycle index, not isomorphic); [species-descriptions](species-descriptions.md) §3 and [product-cancellation](product-cancellation.md) Corollary 5 (sums cancel; the ring of virtual species); [derivative-calculus](derivative-calculus.md) (Leibniz and chain rules, Z_{F′} = ∂₁Z_F).

## 1. The difference of the assemblies

**Theorem 1.** *Independently proved.* Let B′ ≅ B̃′ and V = B − B̃. Then V′ = 0, Z_V ∈ ℚ[p₂, p₃, …], and in virtual species

  K_B − K_B̃ = V∘R, R = K_B^• ≅ K_B̃^•.

Hence K_B(x) = K_B̃(x), Z_{K_B} − Z_{K_B̃} = Z_V∘Z_R, and K̃_B(x) − K̃_B̃(x) = Z_V(R̃(x), R̃(x²), …) = Z_V(0, R̃(x²), R̃(x³), …) =: τ_V(x).

*Proof.* The rooted equation R ≅ X·E(B′(R)) involves B only through B′, and it has a unique solution ([block-decomposition](block-decomposition.md) Theorem 1), so K_B^• ≅ K_B̃^•. Call it R. The dissymmetry with its cuts (Corollary 5 there) gives K_B + R·B′(R) ≅ R + B(R) and K_B̃ + R·B̃′(R) ≅ R + B̃(R), and R·B′(R) ≅ R·B̃′(R). Subtracting in the ring of virtual species gives K_B − K_B̃ = B(R) − B̃(R). Substitution into R (R[∅] = ∅) is additive in the outer species, so B(R) − B̃(R) is V∘R. V′ = B′ − B̃′ = 0, so ∂Z_V/∂p₁ = Z_{V′} = 0, and Z_V contains no monomial with p₁. The series follow from Theorem 2.15 of `bll-2013`, extended additively to virtual species. The labelled series of V is the p₁ⁿ part of Z_V, which is zero, so V(R(x)) = 0. In the type series, the argument p₁ ↦ R̃(x) never occurs. ∎

[graph-blocks](graph-blocks.md) §3 computed this difference for the single pair X², 2E₂, where Z_V = −p₂ and τ_V = −R̃(x²). Theorem 1 is the general form.

## 2. The criterion and its leading term

**Theorem 2.** *Independently proved.* In the setting of Theorem 1, K̃_B = K̃_B̃ iff τ_V = 0. Write Z_V = Σ_n W_n with W_n of degree n. If Z_B = Z_B̃, then τ_V = 0, and even Z_{K_B} = Z_{K_B̃}. Otherwise let n₀ be the least n with W_n ≠ 0. Then

  τ_V(x) = W_{n₀}(1, 1, …)·x^{n₀} + O(x^{n₀+1}), with W_{n₀}(1, 1, …) = t(B_{n₀}) − t(B̃_{n₀}).

So equal type series of assemblies require B and B̃ to have the same number of types in degree n₀, and n₀ ≥ 4.

*Proof.* The first sentence is Theorem 1. If Z_V = 0, then τ_V = 0 and Z_V∘Z_R = 0. Otherwise, R[1] has one structure and R[∅] = ∅, so R̃(x) = x + O(x²), and R̃(x^k) = x^k(1 + O(x)). A monomial p_λ of W_m, with every part ≥ 2, becomes Π_i R̃(x^{λ_i}) = x^m(1 + O(x)). The components W_m with m < n₀ are zero, so the lowest term of τ_V is W_{n₀}(1, 1, …)x^{n₀}. Since F̃(x) = Z_F(x, x², …), the number W_{n₀}(1, 1, …) is the coefficient of x^{n₀} in the difference of the type series of B and B̃, that is t(B_{n₀}) − t(B̃_{n₀}). In degrees 2 and 3 the only partition without a part 1 is (n), so W_n = c·p_n with c ≠ 0 and c = W_n(1, 1, …). Hence n₀ ∈ {2, 3} gives τ_V ≠ 0. ∎

Only the first degree of difference is constrained. In the pair of Theorem 3 (b), B and B̃ have 7 168 and 7 154 types in degree 10, and their assemblies still have equal type series.

**Corollary.** *Independently proved.* In degree 4 a colliding pair with n₀ = 4 has W₄ = c(p₄ − p₂²) for some c ≠ 0. Degree 4 has exactly two partitions without a part 1, (4) and (2, 2), and their coefficients must sum to 0.

## 3. Both kinds of collision occur

**Lemma 0 (power-sum species have zero derivative).** *Independently proved.* In the ring of integer combinations of the E_μ, with derivative E_j′ = E_{j−1} (E₀ = 1) extended by the Leibniz rule, P₁′ = 1 and P_k′ = 0 for k ≥ 2.

*Proof.* [mark-gap-constructions](mark-gap-constructions.md) §1 obtains the P_k as the coefficients of Σ_k P_k t^k/k = log H(t), H(t) = Σ_{j≥0} E_j t^j. That is a formal identity in the polynomial ring in the E_j, so it holds before taking cycle indices. The derivative is a derivation that commutes with t, so d/dX log H(t) = H′(t)/H(t), and H′(t) = Σ_{j≥1} E_{j−1}t^j = t·H(t). So Σ_k P_k′ t^k/k = t. ∎ (The witness also checks P_k′ = 0 directly in the E_μ basis for 2 ≤ k ≤ 8.)

**Theorem 3.** *Independently proved; (b) also computational evidence to degree 22.*

**(a) Invisible collisions.** Let B = E₂² + E₄ and B̃ = X·E₃ + E₂(E₂). Both are block species concentrated in degree 4. B′ = 2X·E₂ + E₃ and B̃′ = E₃ + X·E₂ + E₂(E₂)′, with E₂(E₂)′ = E₂′(E₂)·E₂′ = E₂·X by the chain rule. So B′ ≅ B̃′. Z_B = Z_B̃ ([series-invariant-hierarchy](series-invariant-hierarchy.md); the witness rechecks it by plethysm), so Z_{K_B} = Z_{K_B̃} by Theorem 2. But B ≇ B̃, so K_B ≇ K_B̃ by [graph-blocks](graph-blocks.md) Theorem 3 (a). The assemblies are thus a pair of non-isomorphic species with equal cycle index, in the sense of the hierarchy's last arrow. More generally, any invisible difference B − B̃ (Z_B = Z_B̃, B ≇ B̃; [mark-gap-constructions](mark-gap-constructions.md) §4 counts them) between block species gives assemblies with equal cycle index that are not isomorphic. Here B′ ≅ B̃′ is not needed for equal series, since by [block-decomposition](block-decomposition.md) Corollary 5 the cycle index of K_B depends on Z_B alone.

**(b) Visible collisions.** Put

  V₄ = ½(P₄ − P₂²) = 2E₄ + 4X²·E₂ − 2X·E₃ − 3E₂² − X⁴, Z_{V₄} = ½(p₄ − p₂²),

and define integers t₅, t₆, … recursively. Given V_{<n} = V₄ + Σ_{5≤m<n} t_m P_m, let B_{<n} be its positive part in the E_μ basis, let R̃ be the rooted type series for B_{<n}, and set t_n = −[x^n] Z_{V_{<n}}(R̃(x), R̃(x²), …). Let V = V₄ + Σ_{n≥5} t_n P_n, and let B and B̃ be its positive and negative parts in the E_μ basis. Then B and B̃ are block species, B′ ≅ B̃′, Z_B ≠ Z_B̃, B ≇ B̃ and K̃_B = K̃_B̃.

*Proof.*
- *Genuine species with equal derivatives.* B and B̃ are sums of products E_μ with non-negative integer coefficients, so they are species. Every term has degree ≥ 4, so B and B̃ are block species. By Lemma 0 and the Leibniz rule, V′ = 0 (V₄′ = ½(P₄′ − 2P₂P₂′) = 0). So B′ and B̃′ are genuine species whose difference is zero in virtual species, and additive cancellation ([species-descriptions](species-descriptions.md) §3) gives B′ ≅ B̃′.
- *Non-isomorphic.* Z_V has degree-4 part ½(p₄ − p₂²) ≠ 0. The P_n with n ≥ 5 do not reach degree 4. So Z_B ≠ Z_B̃.
- *Equal type series.* By Theorem 1 it suffices that τ_V = 0. The coefficient of x^n in τ_V is fixed by the parts of V of degree ≤ n and by R̃ up to degree ⌊n/2⌋. A monomial p_λ with all parts ≥ 2 uses R̃ coefficients of index j with Σλ_i j_i = n, so j_i ≤ n/2. The coefficient of x^j in R̃ depends on Z_{B′} up to degree j − 1, hence on B up to degree j. Since ⌊n/2⌋ < n for n ≥ 1, the coefficients of R̃ that enter [x^n]τ_V are already fixed by V_{<n}. The term t_n P_n contributes t_n·R̃(x^n) = t_n x^n + O(x^{2n}), and later terms start at x^{m} with m > n. So [x^n]τ_V = [x^n]Z_{V_{<n}}(R̃, …) + t_n = 0 for every n ≥ 5. For n ≤ 3 both sides vanish, and at n = 4 the coefficient is ½(1 − 1) = 0. The coefficients are integers, because Z_{E_j}(R̃(x), R̃(x²), …) is the type series of E_j∘R and V is an integer combination of products of these. ∎

*The first correction by hand.* B₄ = 2E₄ + 4X²E₂, with B₄′ = 2E₃ + 8X·E₂ + 4X³, which has 14 types. B has no part in degrees 5 to 9, so R̃ = x + 14x⁴ + O(x⁷). Then τ_{V₄} = ½(R̃(x⁴) − R̃(x²)²) = ½(x⁴ − x⁴ − 28x¹⁰ + O(x¹⁶)) = −14x¹⁰ + …, so t₁₀ = 14, the witness value. Also by hand: K̃_B in degree 7 counts two blocks at a shared point, that is the point and an unordered pair of B′-structures of degree 3, so (14² + 14)/2 = 105 types, again the witness value.

*Computational evidence (witness §§1–3).* In exact integer arithmetic, the witness checks:
- the E_μ expansion of V₄ and the integrality of ½(P₄ − P₂²);
- B′ = B̃′ coefficient by coefficient in the E_μ basis, for V₄ and for the completed V to degree 22;
- the vanishing of the labelled counts of V;
- R̃ computed separately from B′ and from B̃′, with equal results;
- the type series of K_B and K_B̃ from Corollary 5, equal in every degree ≤ 22: 1, 0, 0, 6, 0, 0, 105, 0, 0, 10 710, 0, 0, 660 506, … for n = 1, 2, …;
- the nonzero corrections in that range, t₁₀ = 14, t₁₆ = 616, t₂₂ = 70 350.

*Observation (computational, not proved):* through degree 22, B, R̃ and τ live only in degrees ≡ 1 (mod 3), and the corrections only in degrees ≡ 4 (mod 6).

*Variant.* *Independently proved (no finite check).* The same recursion works with B = A + V⁺ and B̃ = A + V⁻ for any block species A, since A enters only through R̃. So every block species A sits under a visible colliding pair.

*Mutations (witness §5), each detected:*
- M1 drops t₁₀; the type series first differ in degree 10.
- M2 seeds with P₄ alone, type count 1; they differ in degree 4.
- M3 seeds with P₂², type count 1; they differ in degree 4.

## 4. Where this sits

- **Series hierarchy.** The pairs of (b) have equal labelled and type series but different cycle indices, by Theorem 1 and Z_V ≠ 0. So the assemblies realise the hierarchy's middle non-reversal, (F(x), F̃(x)) = (G(x), G̃(x)) without Z_F = Z_G. The pairs of (a) realise its last one, Z equal without isomorphism. In both cases this happens in a recursively defined species of tree-like structures, not only among small molecular species.
- **The two kernels of [block-dissymmetry](block-dissymmetry.md) Theorem 4.** The root equation is blind to ℚ[p₂, p₃, …]. Theorem 2 says how much of that blindness the type series of the unrooted assemblies removes: everything in degrees 2 and 3; in degree 4 and above, exactly the part of the lowest component with nonzero type count.

## 5. Open

- Whether a *finitely supported* pair with Z_B ≠ Z_B̃ and K̃_B = K̃_B̃ exists is `unknown`. With the seed V₄ and A = 0, corrections are needed at degrees 10, 16 and 22. Whether every such completion is infinite has not been proved.
- The pairs with B′ ≇ B̃′ but K̃_B = K̃_B̃ (different rooted assemblies, equal unrooted types) were not examined.
- In which degrees are K_B and K_B̃ of Theorem 3 (a) non-isomorphic? In degree 4 they are B and B̃, so not isomorphic. In degree 7 they are isomorphic (*independently proved*): there V∘R has only the term with one part R₄ and three parts X, which is the one-point part of V(X + Y) at Y = R₄, namely V′(X)·R₄ = 0. Degree 10 and beyond, where parts of V(X + Y) with two or more Y-points enter and V′ = 0 no longer decides, were not examined (no molecular computation was made).
