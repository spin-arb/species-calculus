# Colouring: F(X_τ) ≅ F × E(X_τ), what it commutes with, and how many colours the coloured types need

- **id:** `colouring-identity`
- **kind:** law (a natural isomorphism with its inverse and both naturalities; a characterisation of the inner species for which it holds; its interaction with the operations; the coloured type series as Young-orbit counts, and a sharp bound on the number of colours that determine the cycle index)
- **notation:** R a ring of formal power series over K ⊆ ℂ (bll-2013 Definition 3.6, p. 77). τ = (t₁, …, t_k) distinct variables; X_{t} the singleton species of weight t; X_τ = X_{t₁} + … + X_{t_k}, so an X_τ-structure on {u} is a colour i ∈ [k] of weight t_i. More generally, for an R-weighted set (A, v) (summable), X_A is the weighted species with X_A[{u}] = A and X_A[U] = ∅ for |U| ≠ 1. E(X_τ)[U] is the set of colourings c : U → [k], of weight t^c = Π_{u∈U} t_{c(u)}. T = 1_{t₁} + … + 1_{t_k}, the weighted species with k structures on ∅ of weights t_i and none elsewhere. p_j = Σ_i t_i^j, m_μ the monomial symmetric polynomial, h_n, e_n the complete and elementary ones. For a composition α = (α₁, …, α_ℓ) of n, S_α = S_{α₁} × ⋯ × S_{α_ℓ} ≤ S_n is the Young subgroup permuting the first α₁ points, the next α₂, …; t^α = t₁^{α₁}⋯t_ℓ^{α_ℓ}; ℓ(μ) the number of parts. For an S_n-set M (here M = F[n]), |M/H| is its number of H-orbits.
- **standing:** mixed, marked per assertion. The identity and (3.9) are *source-stated* (bll-2013 Example 3.15); every proof below is *independent*. The symmetric-function facts in Lemma 5.1 are *standard* and not proved here. Witness: [witness.py](../../research/structural-identities/colouring-identity/witness.py), 712 checks, 0 failures, 4 of 4 negative controls detected, under a second ([witness-output.txt](../../research/structural-identities/colouring-identity/witness-output.txt)). No second reader.
- **statement:** (1) Φ : F(X_τ) → F × E(X_τ), which relabels an F-structure on the set of singleton blocks by their points and keeps the colours, is an isomorphism of weighted species, natural in the underlying set and in F; Φ⁻¹ puts the F-structure back on the blocks. Equivalently F(X_{t₁} + … + X_{t_k}) ≅ F × E(X_{t₁})⋯E(X_{t_k}) (the source's form). (2) For a weighted G with G(0) = 0 the following are equivalent: F(G) ≅ F × E(G) for every species F; it holds for F = X; G is concentrated on singletons, G ≅ X_A with A = G[{1}]. Any H with F(G) ≅ F × H for every F is ≅ E(G). (3) Colouring commutes with +, · and ∘ (inner G(0) = 0) and with pointing; (F(X_τ))′ ≅ T·F′(X_τ); F(X_τ) × G(X_σ) ≅ (F × G)(X_{τσ}) with the product palette, so colouring with one fixed palette is not compatible with ×. (4) The coloured types of content α are in natural bijection with F[n]/S_α; hence Z_{F_n}(p₁, …, p_n) = Σ_{μ⊢n} |F[n]/S_μ| m_μ, which is (3.9) read monomial by monomial. (5) The Young-orbit counts (|F[n]/S_μ|)_{μ⊢n} and Z_{F_n} determine each other; k colours record exactly the counts with ℓ(μ) ≤ k, so they determine Z_{F_n} for every F if and only if k ≥ n. For every n ≥ 2 an explicit pair of species built from products of E_m's agrees on every Young-orbit count except at 1ⁿ, where the labelled counts differ by one.
- **hypotheses:** finite species, or weighted species with summable weighted sets (Definition 3.6); substitution as in bll-2013 Table 3.1 (p. 79), which requires G(0) = 0; isomorphism of weighted species = natural weight-preserving bijections (Definitions 3.3, 3.6). For (2), "concentrated on singletons" means G[U] = ∅ as a set when |U| ≠ 1 (zero inventory does not suffice). The palette may be infinite (t₁, t₂, …) wherever only summability is used; the witness takes k ≤ 5.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in text extracted from the pinned PDF, printed page = running header: Definitions 3.2–3.4 (pp. 76–77), Definition 3.6 (p. 77), Definition 3.8 with the type-series formula b) (p. 78), Table 3.1, Definition 3.9, Remark 3.10 (p. 79), Proposition 3.11 (p. 80); **Example 3.15** (pp. 81–83): the identity F(X_τ) = F × (E(X_{t₁})⋯E(X_{t_k})) shown by Figure 3.2 (p. 82), Z_{F(X_τ)} = Z_F(x₁p₁, x₂p₂, …) (pp. 81–82), formula (3.9) (p. 82), h_n = Z_{E_n}(p) and Σ h_n = exp Σ p_k/k (p. 82), the remark that with infinitely many variables (3.9) characterises Z_F, the Frobenius reading and Z_S(p) = Π 1/(1 − p_k) (p. 83). `bll-1998` was not read (no freely available copy; sources/registry.tsv), so whether it states (2)–(5) is *unknown*.
- **dependencies:** [weighted-species-exercises](weighted-species-exercises.md) (conventions of Table 3.1; Z_{S} = Π_k (1 − x_k)^{−1}, (3.5) c at α = 1); [weighted-plethysm](weighted-plethysm.md) (the general plethysm; used only as a cross-check of §4, which is proved directly); [sort-types](sort-types.md) (types according to sorts, the multisort reading of §4); [mark-calculus](mark-calculus.md) §2 control (b) (Young *marks*, which are a different invariant); [multiplicative-species](multiplicative-species.md) (Young stabilisers). Evidence: [log](../../research/structural-identities/colouring-identity/log.md), [findings](../../research/structural-identities/colouring-identity/findings.tsv).

## 1. The natural isomorphism (Example 3.15)

**Construction.** By Table 3.1 an F(X_τ)-structure on U is a triple (π, f, (γ_B)_{B∈π}): a partition π of U, an F-structure f on the set π, and an X_τ-structure γ_B on each block, of weight w(f)·Π_B t_{γ_B}. Since X_τ has structures only on singletons, π is forced to be the partition into singletons {u}, and γ is a colouring c : U → [k], c(u) = γ_{{u}}. Let ι_U : π → U, {u} ↦ u.

- Φ_U(π, f, γ) = (F[ι_U](f), c), an element of (F × E(X_τ))[U] = F[U] × E(X_τ)[U];
- Ψ_U(g, c) = (π_U, F[ι_U⁻¹](g), γ_c) with π_U the singleton partition and γ_c({u}) = c(u).

**Theorem 1.1 (identity source-stated, Example 3.15 and Figure 3.2, p. 82; this proof independent).** Φ is an isomorphism of weighted species F(X_τ) ≅ F × E(X_τ), with inverse Ψ, natural in U and in F. Since a colouring c : U → [k] is the same as the ordered decomposition (c⁻¹(1), …, c⁻¹(k)) of U, E(X_τ) ≅ E(X_{t₁})⋯E(X_{t_k}) and the source's form follows.

*Proof.* Ψ_U Φ_U = id because π is forced and F[ι_U⁻¹]F[ι_U] = id (functoriality); Φ_U Ψ_U = id likewise. Weights: w(f) = w(F[ι_U] f) since transport preserves weights (Definition 3.6 ii), and Π_B t_{γ_B} = t^c; the weight of a Cartesian product structure is the product (Table 3.1). Naturality in U: for σ : U → V, transport of the triple sends π to σ(π) through the induced bijection σ̄ : π → σ(π), f to F[σ̄] f, and colours along σ̄; since ι_V ∘ σ̄ = σ ∘ ι_U, F[ι_V]F[σ̄] f = F[σ]F[ι_U] f, which is the transport of Φ_U(π, f, γ) in F × E(X_τ). Naturality in F: for a species morphism α : F → F′ (a family α_U commuting with transports), α_U(F[ι_U] f) = F′[ι_U](α_π f), so Φ_{F′} ∘ α(X_τ) = (α × 1) ∘ Φ_F. Empty set: π = ∅, one colouring of weight 1, both sides are F[∅]. ∎

*Information.* Φ forgets nothing; the left side stores the colour on the block, the right side on the point. The weight t^c records the content (number of points of each colour); setting every t_i = 1 gives the unweighted F(kX) ≅ F × E(kX) = F × E(X)^k with |F[n]|·kⁿ structures.

*Witness §W1:* literal substitution data against F × E(X_τ) for E, X, L, C, S, Par, graphs, X²·E and E₂∘E₂ (as perfect matchings) on sets of size ≤ 4, k = 2: bijective, inverse, weight-preserving, commuting with all of S_n; naturality in F for L → E, S → E and C → S (a cycle as a cyclic permutation).

## 2. Which inner species admit the identity

**Proposition 2.1 (independently proved).** For a weighted species G with G(0) = 0 the following are equivalent:

1. F(G) ≅ F × E(G) for every species F;
2. X(G) ≅ X × E(G);
3. G[U] = ∅ whenever |U| ≠ 1; then G ≅ X_A for the weighted set A = G[{1}].

Moreover, if some H satisfies F(G) ≅ F × H for every F, then H ≅ E(G), so (3) holds.

*Proof.* (1 ⇒ 2) is a specialisation. (2 ⇒ 3): X(G) = G, while (X × E(G))[U] is empty unless |U| = 1 and is E(G)[{u}] = G[{u}] when it is; an isomorphism forces G[U] = ∅ for |U| ≥ 2 (a weighted isomorphism is a bijection, so emptiness, not just zero inventory, is forced). For (3), the bijections between singletons are unique, so transport along {1} → {u} identifies G[{u}] with A compatibly (functoriality) and preserving weights. (3 ⇒ 1) is the proof of Theorem 1.1 with the colour set [k] replaced by A: blocks are forced to be singletons, and Φ relabels the F-structure. For the last claim take F = E: E(G) ≅ E × H = H. ∎

*Boundary.* The test species matters: F = E is blind (E(G) ≅ E × E(G) holds for every G), so the identity for one F does not characterise. *Witness §W2:* G = X + E₂ fails at F = X exactly in size 2 and passes at F = E in sizes 1–3.

## 3. Colouring and the operations

Write Col_τ F = F(X_τ) ≅ F × E(X_τ).

**Proposition 3.1 (independently proved).**

1. Col_τ(F + G) ≅ Col_τ F + Col_τ G; Col_τ(F·G) ≅ Col_τ F · Col_τ G; Col_τ(F∘G) ≅ F∘(Col_τ G) when G(0) = 0.
2. (Col_τ F)′ ≅ T·Col_τ(F′), and (Col_τ F)• ≅ Col_τ(F•).
3. Col_τ F × Col_σ G ≅ Col_{τσ}(F × G), where τσ is the palette of pairs (i, j) with weights t_i s_j; in particular Col_τ F × Col_τ G is coloured with k² colours, and Col_τ(F × G) ≇ Col_τ F × Col_τ G in general.

*Proof.* Everything is restriction of a colouring. (1) A colouring of U restricts to the two parts of a product decomposition, and conversely glues; for substitution, a coloured (F∘G)-structure (π, f, (γ_B), c) is the same as (π, f, (γ_B, c|_B)), an F∘(Col_τ G)-structure, and weights agree by multiplicativity; transports are the restrictions of those of F∘G. (2) A structure of (Col_τ F)′ on U is (f, c) with f ∈ F[U + {∗}] and c a colouring of U + {∗}; send it to (c(∗), (f, c|_U)): the first factor is the T-structure of weight t_{c(∗)}, the second a Col_τ(F′)-structure; weights multiply to t^c·w(f); naturality holds because ∗ is fixed by every transport of F′. Pointing distinguishes a point of U and touches no colour, so (f, c, u) ↔ ((f, u), c). The two are consistent: F• = X·F′ and X·T ≅ X_τ, so Col_τ(F•) ≅ X_τ·Col_τ(F′) ≅ X·T·Col_τ(F′) ≅ X·(Col_τ F)′ = (Col_τ F)•. (3) A pair of colourings (c, d) of U is one colouring u ↦ (c(u), d(u)) by pairs, of weight t^c s^d = Π_u t_{c(u)} s_{d(u)}; on the F × G side the structure pair is kept. For the inequality, take F = L, G = C on a 3-set with k = 2: the inventories differ (witness control). ∎

So Col_τ is a morphism of the (+, ·, ∘) structure, commutes with differentiation up to the constant weighted species T = X_τ′ (the chain rule (F(X_τ))′ = F′(X_τ)·X_τ′ made explicit), and is multiplicative in the palette under ×. *Witness §W6:* products L·C, E·S, X·Par; derivatives of L, C, S, graphs, Par; pointing of L, C, graphs; E(X_τ) × E(X_σ) ≅ E(X_{τσ}) for k = 2, 3 by explicit bijection; sizes ≤ 4.

## 4. Coloured types are Young orbits

**Theorem 4.1 (independently proved; (3.9) source-stated).** For each composition α of n with ℓ(α) ≤ k, the types of F(X_τ)-structures of content α (α_i points of colour i) are in bijection with F[n]/S_α. Hence

[t^α xⁿ] F̃(X_τ)(x) = |F[n]/S_α|, and Z_{F_n}(p₁, …, p_n) = Σ_{μ⊢n} |F[n]/S_μ| m_μ(t₁, …, t_k).

*Proof.* Let c_α be the colouring of [n] that gives the first α₁ points colour 1, the next α₂ colour 2, and so on. A coloured structure (g, c) on U of content α is isomorphic, along any bijection β : U → [n] with c_α ∘ β = c, to (F[β] g, c_α). Two structures (g, c_α), (g′, c_α) are isomorphic iff some σ ∈ S_n has F[σ] g = g′ and c_α ∘ σ⁻¹ = c_α, i.e. σ ∈ S_α. So types of content α ↔ F[n]/S_α. Conjugate Young subgroups (α a rearrangement of μ) have equally many orbits, which makes the polynomial symmetric. For the second form, the cycle index of Col_τ F is computed directly: σ ∈ S_n fixes (f, c) iff σ fixes f and c is constant on the cycles of σ, and a j-cycle of constant colour contributes Σ_i t_i^j = p_j, so |Fix (Col_τ F)[σ]|_w = |Fix F[σ]|·Π_j p_j^{σ_j} and Z_{Col_τ F} = Z_F(p₁x₁, p₂x₂, …) (the source's formula, pp. 81–82). By the weighted type-series formula (Definition 3.8 b, p. 78), F̃(X_τ)(x) = Z_F(p₁x, p₂x², …), whose coefficient of xⁿ is Z_{F_n}(p₁, …, p_n); comparing coefficients of t^μ with the first part gives the expansion. ∎

*Cross-check.* The same Z_{Col_τ F} is the weighted plethysm Z_F ∘ Z_{X_τ} with (Z_{X_τ})_j = p_j x_j (weights raised, Definition 3.9), proved in general in [weighted-plethysm](weighted-plethysm.md); the direct argument above does not need it.

*Examples (from the cycle indices).* E_n: every Young subgroup has one orbit, so h_n = Σ_μ m_μ = Z_{E_n}(p) (source, p. 82). Lₙ = Xⁿ: |S_n/S_μ| = n!/μ! orbits, p₁ⁿ = Σ_μ (n choose μ) m_μ, coloured lists are words. C_n: (1/n)Σ_{d|n} φ(d) p_d^{n/d}, k-coloured necklaces. S: Z_S(p) = Π_k (1 − p_k)^{−1} (source, p. 83), so the k-coloured permutation types on n points number Σ_{λ⊢n} k^{ℓ(λ)}.

*Not marks.* The coefficients are orbit counts of Young subgroups, not fixed-point counts (marks) at Young subgroups; [mark-calculus](mark-calculus.md) §2 control (b) shows that Young marks are not even compatible with the operations, whereas the orbit counts are equivalent to the cycle index (§5). The witness control replacing orbits by marks fails.

*Witness §W3, §W4:* weighted fixed points of coloured structures against |Fix F[σ]|·Π p_j^{σ_j} for every cycle type, nine species, n ≤ 5 (graphs ≤ 4), k = 3; Young-orbit counts against the m-coefficients of Z_{F_n}(p) computed from fixed points (n ≤ 4, k = n); coloured types by orbit enumeration against both, for every content (n ≤ 3 for all nine species, n = 4 for the six smaller ones).

## 5. How many colours determine the cycle index

**Lemma 5.1 (standard; not proved here).** The p_λ and the m_μ (λ, μ ⊢ n) are ℚ-bases of the degree-n symmetric functions Λ_n. Restriction to k variables sends m_μ to 0 when ℓ(μ) > k and keeps {m_μ : ℓ(μ) ≤ k} linearly independent. Jacobi–Trudi: e_n = Σ_{α ⊨ n} (−1)^{n−ℓ(α)} h_{α₁}⋯h_{α_ℓ}, and [m_μ] e_n = 1 if μ = 1ⁿ, 0 otherwise.

**Theorem 5.2 (independently proved from Lemma 5.1).**

1. For S_n-sets M, M′: Z_M = Z_{M′} iff |M/S_μ| = |M′/S_μ| for every μ ⊢ n.
2. The k-coloured type series of F in degree n records exactly the counts |F[n]/S_μ| with ℓ(μ) ≤ k. These determine Z_{F_n} for every F iff k ≥ n.
3. For n ≥ 2 let P_n = Σ E_{α₁}⋯E_{α_ℓ} over compositions α of n with n − ℓ(α) even, and Q_n the same sum with n − ℓ(α) odd. Then |P_n[n]/S_μ| = |Q_n[n]/S_μ| for every μ with ℓ(μ) ≤ n − 1, and |P_n[n]| − |Q_n[n]| = 1. So n − 1 colours (or fewer) cannot distinguish P_n from Q_n, whose cycle indices differ by e_n.

*Proof.* (1) By Theorem 4.1, Z_M(p) = Σ_μ |M/S_μ| m_μ, and the p_λ are a basis, so Z_M (a polynomial in p₁, …, p_n) and the vector of coefficients in the m-basis determine each other. (2) The first statement is Theorem 4.1 with Lemma 5.1's restriction. If k ≥ n, every μ ⊢ n has ℓ(μ) ≤ k, so (1) applies. If k ≤ n − 1, the pair in (3) agrees on all recorded counts. (3) Z_{E_m}(p) = h_m (Theorem 4.1 with one orbit per Young subgroup) and the cycle index of a product is the product, so Z_{P_n} − Z_{Q_n} = Σ_α (−1)^{n−ℓ(α)} h_α = e_n, whose only nonzero m-coefficient is at 1ⁿ, the labelled count |M/S_{1ⁿ}| = |M|. ∎

*Example.* n = 2: P₂ = X², Q₂ = E₂: one colour sees one type each, two colours separate them (X² has two types with one point of each colour, E₂ has one). The source (p. 83) notes that with infinitely many variables (3.9) characterises Z_F, by algebraic independence of the power sums; Theorem 5.2 locates the exact finite threshold: in degree n, n colours suffice and n − 1 do not. *Witness §W5:* P_n, Q_n built as ordered set partitions, Young-orbit counts compared for n = 2, …, 5.

## 6. Multisort reading

The k-sort species F(X₁ + … + X_k) has F(X₁ + … + X_k)[U₁, …, U_k] = F[U₁ + ⋯ + U_k]; Col_τ F is its specialisation in which every point of sort i carries the weight t_i. Its isomorphism types according to all sorts on (U₁, …, U_k) with |U_i| = α_i are, by the proof of Theorem 4.1 (bijections now preserve each sort), the orbits of F[n] under S_α. Thus Theorem 4.1 is the statement that passing to types according to every sort of F(X₁ + … + X_k) loses exactly what Young-orbit counts lose; [sort-types](sort-types.md) treats passage to types according to one sort.

## 7. Open

- Whether the e_n pair of Theorem 5.2 (3) is the smallest separating pair (fewest labelled structures) for n − 1 colours is unknown; for n = 2 it is (X², E₂).
- Which species F admit a colouring identity for an inner species with an internal symmetry, e.g. F(X·E(X_τ)) or F(C(X_τ)), as a Cartesian product with a species independent of F: Proposition 2.1 says never for all F, but for particular F (E, or exponential species) such identities exist.
- Sign-twisted colourings (weights giving e_n rather than h_n, as in the involution weights of Example 3.16) as a species-level identity.
