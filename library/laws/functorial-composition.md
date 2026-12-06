# Functorial composition as restriction along a homomorphism

- **id:** `functorial-composition`
- **kind:** law (a natural molecular decomposition, interaction laws with every other operation, two descent obstructions, a faithfulness theorem with an explicit inverse, and solutions of source exercises)
- **notation:** F □ G is the functorial composite, (F □ G)[U] = F[G[U]], (F □ G)[σ] = F[G[σ]] (`bll-2013` Definition 2.40, p. 55). g_n = |G[n]|. For each n a labelling λ : [g_n] → G[n] is fixed and ρ_n : S_n → S_{g_n}, ρ_n(σ) = λ⁻¹ G[σ] λ; ρ_n is a homomorphism by functoriality of G. X^m/K (K ≤ S_m) is the molecular species of K-orbits fK of bijections f : [m] → U, transported by σ·fK = (σf)K (as in [derivative-as-restriction](derivative-as-restriction.md)). ℘ subsets, ℘^[k] k-subsets, ℘₊ nonempty subsets, E^• = X·E pointed sets, E^k = E(kX) k-colourings (functions U → [k]), (E^•)^{×m} the m-fold Cartesian power, C cyclic orders, C_p its restriction to cardinality p. c(β) is the number of cycles of a permutation β, fix β its number of fixed points, ω(σ) the order of σ, φ Euler's function. Z_F(y, x², x³, …) is the invariant of `differentiation-and-forgetting` §6 (x₁ := y, x_k := x^k for k ≥ 2).
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** The degree-n part of F □ G is the S_{g_n}-set F[g_n] with its action *restricted along ρ_n*. Hence (X^m/K) □ G is, in degree n, the sum over the double cosets ρ_n(S_n) t K of X^n/ρ_n⁻¹(tKt⁻¹), by an explicit natural isomorphism, and every stabiliser contains ker ρ_n (for n ≥ 5 either ρ_n is faithful or the whole degree-n part is a sum of E_n and X^n/A_n). The derivative passes inside: (F □ G)′ = F □ G′ (an equality, and for all higher derivatives). ℘ □ (G₁ + G₂) ≅ (℘ □ G₁) × (℘ □ G₂), and likewise for every E^k; with right distributivity over × and Cartesian powers F^{×k} = (E^•)^{×k} □ F ≅ (Σ_j S(k, j) X^j E) □ F this gives a closed calculus: graphs satisfy G′ ≅ ℘ × G (graphs with loops *are* the derivative of graphs) and G^{(k)} ≅ 2^{C(k,2)} (℘^{×k} × G); m-ary relations satisfy a Cartesian binomial rule. Functorial composition does not descend to Z_F(y, x², …) in either argument, and the species F □ G is not determined by Z_G although its cycle index is. But ℘ □ G ≅ ℘ □ G′ iff Z_G = Z_{G′}: ℘ □ — (and E^k □ —, k ≥ 2) forgets exactly the difference between species with equal cycle index, and Z_G is recovered from Z_{℘□G} by an explicit φ-recursion.
- **hypotheses:** species of structures (finite sets and bijections, F[U] finite); no hypothesis on G[∅] for □; G[∅] = ∅ wherever substitution F ∘ G appears.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9): Definition 2.14 (p. 37), F^• = X·F′ (p. 48), Definition 2.31 (p. 47), Definition 2.35 (p. 51), §2.4 (pp. 55–59: Definition 2.40, Example 2.41, Propositions 2.42, 2.44, 2.46, Example 2.45, Lemma 2.48), Exercises 2.50, 2.51, 2.53, 2.54, 2.55, 2.56 (pp. 71–72), the multisort remark of §3.2.2 (p. 88); read in extracted text, not image-checked. `bll-1998` not accessible to this participant: whether it states any result below is *unknown*.
- **dependencies:** [derivative-as-restriction](derivative-as-restriction.md) §1 ("Every species": the orbit decomposition of a species, used in §1 here) and §3 (the fixed-point counts of C₄ and X⁴/V₄); [differentiation-and-forgetting](differentiation-and-forgetting.md) §6 (the invariant Z_F(y, x², …)); finite checks in [witness.py](../../research/structural-operations/functorial-composition/witness.py) (42 checks, 0 failures).

## 1. Molecular decomposition

*Source-stated.* (F □ G)[U] = F[G[U]] with transport F[G[σ]] (Definition 2.40, p. 55); |(F □ G)[n]| = |F[g_n]| (p. 55); fix (F □ G)[σ] = fix F[G[σ]] and the cycle type of G[σ] is determined by Z_G through (G[σ])_k = (1/k) Σ_{d|k} μ(k/d) fix G[σ^d] (Proposition 2.42, p. 56), whence Z_{F□G} = Z_F □ Z_G (Definition 2.43, Proposition 2.44, p. 57).

**Restriction.** *Independently proved.* On [n], σ acts on (F □ G)[n] = F[G[n]] by F[G[σ]] = F[λ ρ_n(σ) λ⁻¹]. Transporting along λ, the degree-n part of F □ G is the S_{g_n}-set F[g_n] with S_n acting through ρ_n. It depends only on the degree-g_n part of F and on ρ_n up to conjugacy in S_{g_n}, that is, on G[n] up to isomorphism of S_n-sets.

**Theorem 1.** *Independently proved.* Let n ≥ 0, m = g_n, K ≤ S_m. Then the degree-n part of (X^m/K) □ G is isomorphic to Σ_{D ∈ ρ_n(S_n)∖S_m/K} X^n/H_D, where for a chosen representative t_D of the double coset D, H_D = ρ_n⁻¹(t_D K t_D⁻¹).

- **Orbits.** A structure on G[n] is hK with h : [m] → G[n] a bijection; writing h = λt identifies the structures with the left cosets tK, and σ acts by σ·tK = ρ_n(σ)tK (since G[σ]λ = λρ_n(σ)). The S_n-orbits are therefore the double cosets ρ_n(S_n)tK, and the stabiliser of tK is {σ : ρ_n(σ) ∈ tKt⁻¹} = ρ_n⁻¹(tKt⁻¹).
- **Inverse** ψ_U(D, gH_D) = (F □ G)[g](λ t_D K) = G[g] λ t_D K, for bijections g : [n] → U. Well defined: for h ∈ H_D, G[gh]λt_D K = G[g]λρ_n(h)t_D K = G[g]λt_D K.
- **Forward** φ_U(hK): pick a bijection u : [n] → U; t := λ⁻¹ G[u]⁻¹ h ∈ S_m; D := ρ_n(S_n)tK; write t = ρ_n(τ) t_D k (τ ∈ S_n, k ∈ K) and put φ_U(hK) = (D, uτ H_D). Independent of k and τ: ρ_n(τ)t_D k = ρ_n(τ′)t_D k′ forces ρ_n(τ′⁻¹τ) ∈ t_D K t_D⁻¹, so τ′⁻¹τ ∈ H_D. Independent of u: replacing u by uα replaces t by ρ_n(α)⁻¹t, hence τ by α⁻¹τ and uτ is unchanged. Independent of the representative h of hK: right multiplication by K changes only k.
- **Inverse checks.** ψφ(hK) = G[uτ]λt_D K = G[u]λρ_n(τ)t_D K = G[u]λ t k⁻¹ K = hK. φψ(D, gH_D): with u = g one gets t = t_D, τ = 1, so φ = (D, gH_D).
- **Naturality.** For σ : U → V, (F □ G)[σ](hK) = G[σ]hK; using the labelling σu, t, D and τ are unchanged, so φ_V(G[σ]hK) = (D, σuτH_D) = σ·φ_U(hK).
- **Boundary.** m = 0 (G[n] = ∅): one double coset, H = S_n, so 1 □ G has an E_n in each degree with G[n] = ∅ and nothing else. n = 0: S₀ is trivial, so the degree-0 part is m!/|K| copies of 1.

**Every F.** *Independently proved.* By [derivative-as-restriction](derivative-as-restriction.md) §1 ("Every species") F_m ≅ Σ X^m/Stab(s) over the S_m-orbits of F[m]; □ is additive in its left argument ((F₁ + F₂) □ G = F₁ □ G + F₂ □ G, an equality of disjoint unions), so the degree-n part of F □ G is computed orbit by orbit of F[g_n] by Theorem 1.

**Kernel constraint.** *Independently proved.* ker ρ_n ⊆ ρ_n⁻¹(anything), so every molecular summand X^n/H of the degree-n part of F □ G has H ⊇ ker ρ_n, and ker ρ_n is the intersection of the point stabilisers of the S_n-set G[n]. In particular X^n (regular) occurs only if ρ_n is faithful. For n ≥ 5 the normal subgroups of S_n are 1, A_n and S_n (standard: A_n is simple), so either ρ_n is faithful or the degree-n part of F □ G (and of G itself) is a sum of copies of E_n and X^n/A_n. Example: ℘^[2] has ρ₂ trivial (one 2-subset), so graphs on two vertices are 2E₂; for n ≥ 3 the action on pairs is faithful.

**Graphs.** *Computational evidence.* (℘ □ ℘^[2]) in degree 4 has 11 molecular summands: by Theorem 1 these are the unlabelled graphs, each X⁴/Aut (witness §1).

*Computational evidence.* Theorem 1 against brute-force orbit decomposition for 75 cases (every K ≤ S_m up to conjugacy with m = g_n ≤ 5, for G among E^•, ℘^[2], 2L₂, C, E^•×E^•, E₂ + E^•, ℘, E₃ + E^•, C₃ in degrees 1–4); the kernel constraint on the same cases; ψ well defined, natural and bijective for (X³/K) □ ℘^[2] on a 3-set, every K ≤ S₃ (witness §1).

## 2. Interaction laws

### 2.1 Derivative

**Law.** *Independently proved.* (F □ G)′ = F □ G′, an equality of species. (F □ G)′[U] = F[G[U + {∗}]] = F[G′[U]], and (F □ G)′[σ] = F[G[σ⁺]] = F[G′[σ]] with σ⁺ fixing ∗ (`bll-2013` Definition 2.22, p. 43). By induction (F □ G)^{(k)} = F □ G^{(k)}. Pointing: (F □ G)^• = X·(F □ G′) by F^• = X·F′ (p. 48), and (F □ G)^• = (F □ G) × E^•.

The derivative of a functorial composite is thus never a chain rule: the outer species is untouched and only the set of inner structures grows, G′[U] = G[U + {∗}] ⊇ (the structures that do not involve ∗).

**Graphs.** *Independently proved.* (℘^[2])′ ≅ ℘^[2] + E^• (a 2-subset of U + {∗} avoids ∗, or is {u, ∗} ↦ u; natural). With the exponential law (§2.2) and E^• neutral (§2.4), G′ ≅ (℘ □ ℘^[2]) × (℘ □ E^•) = G × ℘: a graph on U + {∗} is a graph on U with the neighbourhood of ∗. More generally (℘^[2])^{(k)} ≅ ℘^[2] + k E^• + C(k,2) E, and ℘ □ E = 2E (subsets of a one-point set), so

G^{(k)} ≅ 2^{C(k,2)} · (℘^{×k} × G),

which on cardinalities is 2^{C(n+k,2)} = 2^{C(k,2)} 2^{kn} 2^{C(n,2)}.

**Graphs with loops are the derivative of graphs.** *Independently proved.* G_l = ℘ □ (℘^[2] + ℘^[1]) with ℘^[1] ≅ E^•, so G_l ≅ ℘ × G ≅ G′ (a loop at u corresponds to an edge u–∗). This also proves `bll-2013` Exercise 2.51a(i) (p. 71).

**m-ary relations.** *Independently proved.* Rel^[m] = ℘ □ (E^•)^{×m} (Example 2.45, p. 57). ((E^•)^{×m})′[U] = (U + {∗})^m ≅ Σ_{S ⊆ [m]} U^{[m]∖S} (S the positions holding ∗; natural), so ((E^•)^{×m})′ ≅ Σ_j C(m, j) (E^•)^{×(m−j)} with (E^•)^{×0} = E, and

(Rel^[m])′ ≅ ×_{j=0}^{m} (Rel^[m−j])^{×C(m,j)}, Rel^[0] = ℘ □ E = 2E.

For directed graphs D = Rel^[2]: D′ ≅ 2(℘ × ℘ × D).

*Computational evidence.* The derivative law literally (equal structure sets and transports) for four pairs, n ≤ 2, and the second derivative for graphs; G′, G″, G‴ for graphs (n ≤ 3, 2, 1); G_l ≅ G′ (n ≤ 3); the relation rule for m = 1, 2, 3 (witness §2).

### 2.2 Sums: the exponential law

- **Left argument.** *Independently proved.* (F₁ + F₂) □ G = F₁ □ G + F₂ □ G (§1).
- **Right argument, general form.** *Introduced here; independently proved.* For a two-sort species H(X, Y) and species G₁, G₂ put (H □ (G₁, G₂))[U] = H[G₁[U], G₂[U]], transported by H[G₁[σ], G₂[σ]]. Since (G₁ + G₂)[U] = G₁[U] ⊔ G₂[U] with transport preserving the parts, F □ (G₁ + G₂) = F(X + Y) □ (G₁, G₂). (`bll-2013` p. 88 says functorial composition extends to multisort species "in the same manner"; this mixed form, two-sort outside and one-sort inside, is not stated there.)
- **Exponential law.** *Independently proved.* If F(X + Y) ≅ H₁(X)·H₂(Y) then F □ (G₁ + G₂) ≅ (H₁ □ G₁) × (H₂ □ G₂), because (H₁(X)H₂(Y))[A, B] = H₁[A] × H₂[B]. ℘(X + Y) = ℘(X)℘(Y) and E^k(X + Y) = E^k(X)E^k(Y), so

  ℘ □ (G₁ + G₂) ≅ (℘ □ G₁) × (℘ □ G₂), E^k □ (G₁ + G₂) ≅ (E^k □ G₁) × (E^k □ G₂).

  Directly: S ↦ (S ∩ G₁[U], S ∩ G₂[U]), inverse the union, natural because G₁[σ] ⊔ G₂[σ] preserves the parts.
- **Exercise 2.51a(ii).** *Independently proved.* E^• × E^• ≅ E^• + X²·E (diagonal and ordered pairs of distinct points), so D = ℘ □ (E^• × E^•) ≅ ℘ × (℘ □ X²E) = ℘ × D_w.
- **Failure.** *Independently proved.* For F = L: L □ (E^• + E^•) has 2 structures on a one-point set, (L □ E^•) × (L □ E^•) = L × L has 1.

*Computational evidence.* The exponential law for ℘ and E³ on four pairs (n ≤ 3, n ≤ 2 for E³), the two-sort form, Exercise 2.51a, E^• × E^• ≅ (X + X²)E, and the failure for L (witness §2).

### 2.3 Cartesian product

- **Right distributivity** (`bll-2013` Exercise 2.53c, p. 72). *Independently proved.* ((F₁ × F₂) □ H)[U] = F₁[H[U]] × F₂[H[U]] with componentwise transport: an equality.
- **Left distributivity fails** (Exercise 2.53d). *Independently proved.* ℘ □ (E × E) = ℘ □ E = 2E, while (℘ □ E) × (℘ □ E) = 4E. This is the smallest kind of failure: it occurs on every set, already on ∅.
- **When it holds.** *Independently proved.* If F carries isomorphisms F[A × B] ≅ F[A] × F[B] natural in pairs of bijections (α, β) (acting on A × B by α × β), then F □ (G × H) ≅ (F □ G) × (F □ H), because (G × H)[σ] = G[σ] × H[σ]. E, E^• and their Cartesian powers qualify. Conversely, if F □ (G × H) ≅ (F □ G) × (F □ H) for all G, H, then |F[1]| = |F[1]|² (take G = H = E, for which F □ E = |F[1]|·E), and if F[1] = ∅ then F □ E = 0, so F = F □ E^• ≅ F □ (E × E^•) ≅ (F □ E) × F = 0. Hence a nonzero left-distributive F has |F[1]| = 1; similarly |F[∅]| ≤ 1 (take G = H = 0). A full characterisation is *unknown*.
- **Cartesian powers are composites** (Exercise 2.53e and its extension). *Independently proved.* (E^•)^{×k} □ F = F^{×k}, an equality: (E^•)^{×k}[A] = A^k with diagonal transport. A k-tuple of points of A is the same as a set partition of [k] (which entries coincide) with an injection of its blocks, ordered by least elements, into A, naturally; so (E^•)^{×k} ≅ Σ_j S(k, j) X^j·E with S(k, j) Stirling numbers of the second kind, and

  F^{×k} ≅ (Σ_j S(k, j) X^j E) □ F, in particular F × F ≅ ((X + X²)·E) □ F.

*Computational evidence.* Right distributivity (three triples), the failure, left distributivity for E, E^•, E^• × E^•, F^{×2} and F^{×3} as composites for four species, (E^•)^{×3} ≅ (X + 3X² + X³)E (witness §2).

### 2.4 Units, associativity, constants

*Independently proved.* (F □ G) □ H = F □ (G □ H) literally (Exercise 2.53a). E^• is a two-sided unit up to isomorphism (Exercise 2.53b): E^•[G[U]] = G[U] with transport G[σ], and F[E^•[U]] = F[U]. Constants: F □ E = |F[1]|·E; F □ 1 = |F[1]|·1 + |F[∅]|·E₊; E □ G = E; 1 □ G = Σ_{n : g_n = 0} E_n; X □ G = Σ_{n : g_n = 1} E_n.

*Computational evidence.* Associativity for three triples (n ≤ 2), the unit for four species (n ≤ 3) (witness §2).

### 2.5 Substitution inside functorial composition (Exercise 2.55)

*Observation.* In the extracted text Exercise 2.55b (p. 72) reads "If G(0) ≠ 0, show that F ∘ G is a subspecies of (F·E) □ (G·E)"; F ∘ G is defined only when G[∅] = ∅ (Definition 2.14, p. 37). The glyph has not been image-checked; the statement is proved below under G[∅] = ∅.

**Embedding.** *Independently proved.* For G[∅] = ∅ define ε_U : (F ∘ G)[U] → ((F·E) □ (G·E))[U] on (π, ϕ, (γ_B)) by S = {(B, γ_B) : B ∈ π} ⊆ (G·E)[U] (each element a G-structure on B with the E-structure on U ∖ B), and the F-structure on S transported from ϕ along B ↦ (B, γ_B), with the E-structure on (G·E)[U] ∖ S. ε is natural (transport acts blockwise on both sides) and injective (π, γ and ϕ are read off S). Its image is exactly the structures whose chosen (G·E)-structures have supports partitioning U, so F ∘ G is *the* subspecies of (F·E) □ (G·E) cut out by that condition. With F = E, G = E₂ in the graph form (2.27) this embeds perfect matchings among graphs as the graphs whose edges are disjoint and cover U (Exercise 2.55c).

**Exercise 2.55a.** *Computational evidence, with the comparison independently proved.* (F·E) □ G puts an F-structure on a subset of G[U]; F □ (E·G) puts one on the set of all G-structures on all subsets of U. Neither is a subspecies of the other in general: for F = E^•, G = L the sizes are 4 < 5 in degree 2 and 192 > 16 in degree 3.

*Computational evidence.* ε injective, natural and onto the stated image for four pairs (F, G) including matchings in graphs (n ≤ 4); the 2.55a sizes (witness §2).

### 2.6 Coverings (Exercise 2.56a)

*Independently proved.* A ℘ □ ℘₊-structure on U is a set 𝒮 of nonempty subsets; with V = ∪𝒮, 𝒮 ↦ (V, 𝒮, U ∖ V) is a natural isomorphism onto (Cov·E)[U], and the same map gives E·Cov^[m] ≅ ℘^[m] □ ℘₊. Taking cardinalities, 2^{2^n − 1} = Σ_k C(n, k)|Cov[k]|, and binomial inversion gives |Cov[n]| = Σ_i (−1)^i C(n, i) 2^{2^{n−i} − 1} (Exercise 2.56b(i)); likewise C(2^n − 1, m) for b(ii).

*Computational evidence.* The isomorphism (n ≤ 3) and the count (n ≤ 4) (witness §2).

## 3. Cyclic orders on cyclic orders (Exercise 2.54)

**Lemma.** *Independently proved.* A permutation β of an N-set fixes a cyclic order c (an N-cycle) iff βcβ⁻¹ = c iff β ∈ ⟨c⟩ (the centraliser of an N-cycle is the cyclic group it generates). So fix C[β] = 0 unless all cycles of β have one length w; if β has k cycles of length w (N = kw), then β = c^j exactly for the j with gcd(j, N) = k (there are φ(w)), and for each such j the number of N-cycles c with c^j = β is (N − 1)! · w^k k!/N! = w^{k−1}(k − 1)!. Hence fix C[β] = φ(w) w^{k−1} (k − 1)!.

**Cycle type of C_p[σ].** *Independently proved.* C_p[p] is the transitive S_p-set of (p − 1)! cyclic orders, with stabilisers the cyclic subgroups of order p (containing only 1 and p-cycles). If σ ≠ 1 is not a p-cycle, its order is prime to p, no power σ^ℓ ≠ 1 is a p-cycle, and C_p[σ] has (p − 1)!/ω(σ) cycles of length ω(σ). If σ is a p-cycle, it fixes the p − 1 cyclic orders generating ⟨σ⟩ and moves the rest in p-cycles.

**Answer.** *Independently proved, from the two facts.* With N = (p − 1)!, C □ C_p is concentrated in degree p, and

- (C □ C_p)(x) = (N − 1)! x^p/p!;
- Z_{C□C_p} = (1/p!) Σ_{σ ∈ S_p} fix C[C_p[σ]] x^σ with fix C[C_p[1]] = (N − 1)!, fix C[C_p[σ]] = φ(ω) ω^{N/ω − 1} (N/ω − 1)! for σ ≠ 1 not a p-cycle (ω = ω(σ)), and, for a p-cycle, 0 when p ≥ 5 (C_p[σ] then has both fixed points and p-cycles) and 1 when p = 3 (C₃[σ] is the identity of a 2-set);
- the type series is the specialisation x_k := x^k; for p = 2 and 3 the coefficient is 1, and for p = 5 it is (23! + 25·2¹¹·11! + 40·3⁷·7! + 60·4⁵·5! + 40·6³·3!)/120 = 215 433 472 841 076 376 032.

*Computational evidence.* The fixed-point lemma for every cycle type with N ≤ 7; the cycle types of C_p[σ] by brute force for p = 2, 3, 5, 7; the type counts for p = 5, 7 against the closed form; p = 3 by brute force (witness §2).

## 4. Descent

- **To the cycle index.** *Source-stated:* Z_{F□G} depends only on Z_F and Z_G (Proposition 2.44c, p. 57).
- **Not to Z(y, x², …), left argument.** *Independently proved.* C₄ and X⁴/V₄ agree on Z(y, x², …) (`derivative-as-restriction` §3). Take G = 2L₂: on a 2-set G has 4 structures and the transposition acts on them as a double transposition. fix C₄ = 2 and fix X⁴/V₄ = 6 at a double transposition (`derivative-as-restriction` §3), so the degree-2 parts of Z(y, x², …) are (6y² + 2x²)/2 for C₄ □ 2L₂ and (6y² + 6x²)/2 for X⁴/V₄ □ 2L₂.
- **Not to Z(y, x², …), right argument.** *Independently proved.* fix(℘ □ G)[σ] = 2^{c(G[σ])} (Proposition 2.46, p. 58). From the fixed-point counts, C₄[σ] has 4 cycles for a double transposition and 3 for a 4-cycle; X⁴/V₄[σ] has 6 and 3. The fixed-point-free part of Z_{℘□G}(y, x², …) in degree 4 is (3·2⁴ + 6·2³)/24 · x⁴ = 4x⁴ for G = C₄ and (3·2⁶ + 6·2³)/24 · x⁴ = 10x⁴ for G = X⁴/V₄. So the invariant that determines every derivative's type series is a congruence for neither argument of □; this settles the item left *unknown* in `derivative-as-restriction` §3 and §6.
- **Not to Z at species level.** *Independently proved.* A = X³ + 2E₃ and B = 2X·E₂ + C₃ have equal cycle index and are not isomorphic (`derivative-as-restriction` §2); E^• □ A = A ≇ B = E^• □ B. So F □ G is not determined up to isomorphism by Z_F and Z_G, although Z_{F□G} is.

*Computational evidence.* All four items (witness §3).

## 5. What ℘ □ G remembers

**Lemma (marks).** *Independently proved; standard (Burnside).* Finite S_n-sets M, M′ are isomorphic iff |Fix_H M| = |Fix_H M′| for every H ≤ S_n. Write M ≅ Σ a_K S_n/K over conjugacy classes. |Fix_H(S_n/K)| = #{tK : H ⊆ tKt⁻¹} is 0 unless H is conjugate into K, and for H = K it is |N(K)|/|K| > 0. Ordering classes by |K|, the matrix of marks is triangular with nonzero diagonal, so the marks determine every a_K.

**Theorem 2.** *Independently proved.* For species G, G′: ℘ □ G ≅ ℘ □ G′ iff Z_G = Z_{G′}. The same holds for E^k □ — for every k ≥ 2.

- (⇐) A subset of G[n] is fixed by H iff it is a union of orbits of H acting through ρ_n, so |Fix_H ℘[G[n]]| = 2^{|G[n]/H|}, and by Burnside's lemma |G[n]/H| = (1/|H|) Σ_{h∈H} fix G[h], which depends only on Z_G (fix G[h] depends on the cycle type of h). So Z_G = Z_{G′} gives equal marks in every degree, hence isomorphic degree-n parts by the lemma. For E^k, H-invariant colourings are constant on orbits: k^{|G[n]/H|}.
- (⇒) Isomorphism gives equal cycle indices, so 2^{c(G[σ])} = 2^{c(G′[σ])} and c(G[σ]) = c(G′[σ]) for all σ. **Recursion.** For any β with β^ω = 1, c(β) = (1/ω) Σ_{d|ω} φ(ω/d) fix β^d (`bll-2013` Exercise 2.50a, p. 71; proof: the cycles of β are the orbits of ⟨β⟩, counted by Burnside's lemma as (1/ω) Σ_{j<ω} fix β^j, and β^j generates the same subgroup as β^{gcd(j,ω)}, for φ(ω/d) values of j with gcd(j, ω) = d). With β = G[σ] and ω = ω(σ),

  fix G[σ] = (ω c(G[σ]) − Σ_{d|ω, d>1} φ(ω/d) fix G[σ^d]) / φ(ω),

  where every σ^d with d > 1 has smaller order. By induction on the order of σ, the cycle counts of G[σ] determine every fix G[σ], i.e. Z_G. Replacing 2 by k ≥ 2 gives the E^k case.
- **Consequences.** Z_G ↦ Z_{℘□G} is injective, with the explicit inverse above; Exercise 2.50b (fix(℘ □ G)[σ] = 2^{(1/ω)Σ φ(ω/d) fix G[σ^d]}) is the recursion read forwards. For A = X³ + 2E₃ and B = 2X·E₂ + C₃, ℘ □ A ≅ ℘ □ B and E³ □ A ≅ E³ □ B while A ≇ B: the outer ℘ forgets exactly the difference between species with equal cycle index, whereas the outer E^• forgets nothing and the outer E everything.

*Computational evidence.* ℘ □ A ≅ ℘ □ B and E³ □ A ≅ E³ □ B; invertibility of the marks of S_n, n ≤ 4; the recursion on seven species, n ≤ 4; ℘ □ G ≅ ℘ □ G′ ⇔ Z_G = Z_{G′} on all 253 pairs of S₃-sets with at most 6 points (witness §4).

## 6. Open items

- *Unknown.* Which F are *Z-faithful*, i.e. have |Fix_P F[A]| depending only on |A| and |A/P| for every permutation group P on A (so that F □ G depends on G only through Z_G)? Sums of colouring species Σ c_k E^k qualify; whether there are others is unknown. Which F make F □ — injective on cycle indices is likewise unknown beyond the E^k, k ≥ 2.
- *Unknown.* A full characterisation of the F that are left distributive over × (§2.3 gives sufficient and necessary conditions).
- *Unknown.* The molecular decomposition of ℘ □ G in closed form for families of G (beyond graphs, where it is the list of unlabelled graphs with their automorphism groups).
- *Unknown.* Whether `bll-1998` states any of the results above.
