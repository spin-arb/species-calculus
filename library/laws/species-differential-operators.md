# Species differential operators

- **id:** `species-differential-operators`
- **kind:** law (operator calculus: natural isomorphisms, a molecular formula, series identities, a sharp criterion and a corrected reading)
- **notation:** For finite sets, U + V is disjoint union; [n] = {1, …, n}; S_n acts on [n]. For a species F, F[n] is an S_n-set; fix F[τ] is the number of F-structures on [n] fixed by τ ∈ S_n; τ is *free on* a set when it fixes no element. X^n/H (H ≤ S_n) is the molecular species whose structures on U are the orbits fH of bijections f : [n] → U, transported by σ·fH = (σf)H (as in [derivative-as-restriction](derivative-as-restriction.md)). For F of bounded degree and any G, **F(D)G** is the species with
  F(D)G[U] = ⊔_{n ≥ 0} (F[n] × G[U + [n]]) / S_n,
  S_n acting on F[n] and on the [n]-part of U + [n]; transport along σ : U → V is induced by σ + id_[n]. Write [f, g]_n for the orbit of (f, g). The n points of [n] are the *holes*. Inj([k], [n]) is the set of injections [k] → [n]; for ι in it and K ≤ S_k, ιK = {ικ : κ ∈ K}.
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** The generalized differentiation F(d/dX) of `bll-2013` Exercise 3.32 is an operator calculus on species. F(D)G is a G-structure on U together with n unlabelled holes carrying an F-structure. The construction is additive in F and in G, sends 1 to the identity and X^n to the n-th derivative, and satisfies (F·K)(D) ≅ F(D)∘K(D), so polynomial species act on species, commutatively. Its commutation with multiplication by X is the species form of the Weyl relation: F(D)(X·G) ≅ X·F(D)G + F′(D)G. The Leibniz rule runs through the two-sort species F(Y₁ + Y₂); for E_n, X^n and C₃ this gives binomial-type rules, but E₂(E₂) already has a two-sort component whose group is not a product. On molecular species a Mackey formula holds: (X^k/K)(D)(X^n/H) is a sum, over H-orbits of K-classes of injections [k] → [n], of X^{n−k}/L, L being the stabiliser restricted to the points that are not holes. The source's cycle-index identity Z_{F(D)G} = Z_F(∂₁, 2∂₂, 3∂₃, …)Z_G and its two-sort companion (Exercise 3.31) are proved here. Exercise 3.29's pointing identity holds when the falling factorial for x_i has step i; with step 1, the literal reading of the source's notation fails, first for F = E₄. Finally, the exponential identity H(x) = F(d/dx)G(x) holds exactly when, for all m, n and every τ ≠ 1 in S_n, τ fixes no F-structure or id_m + τ fixes no G-structure. Hence it holds for every G iff F is a sum of copies of the X^n, and for every F iff no permutation other than the identity fixes a G-structure.
- **hypotheses:** species of structures (finite sets and bijections, finite structure sets); F of bounded degree (`bll-2013` Ex. 3.32 says "polynomial", F[U] = ∅ for |U| > N), or else weighted by y^n as in the source's t_{Y;y}; G arbitrary.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text, not image-checked: Definition 3.25 (p. 88; dissections and the two-sort product), the partial derivative ∂/∂X_i and the chain rule (p. 89), Example 3.28 (p. 91; G(X + Y) is G on the union of the sorts), Definition 3.30 (pp. 92–93; types according to Y), the definition of "polynomial in Y" (p. 93), formulas (3.15) (p. 94), Exercises 3.28 (p. 107), 3.29 (pp. 107–108), 3.31 (pp. 108–109) and 3.32 (p. 109). `bll-1998` is not accessible to this participant; none of its locators is cited.
- **dependencies:** [derivative-as-restriction](derivative-as-restriction.md) (§1 the derivative of X^n/H; this record's §6 contains it as k = 1); [differentiation-and-forgetting](differentiation-and-forgetting.md) (functoriality of the derivative). Finite checks: [witness.py](../../research/structural-operations/species-differential-operators/witness.py); its range and count are in §10.
- **condensed in:** [derivative-calculus](derivative-calculus.md) §4 (the operator calculus as the polynomial closure of the derivative; its laws at F = X are the Leibniz rule; added 7 December 2026).

## 0. The definition, unpacked

*Source-stated.* `bll-2013` Exercise 3.32 (p. 109) defines, for F polynomial in X and any G, F(d/dX)G(X) = t_Y[(E(X)·F(Y)) × G(X + Y)], Y an auxiliary sort. Exercise 3.31 (p. 108) defines the two-sort species F(T ∂/∂X)G(X) = (E(X)·F(T)) × G(X + T). Exercise 3.29 (p. 107) defines F⟨⟨X d/dX⟩⟩G(X) = (F(X)·E(X)) × G(X). The type t_Y of Definition 3.30 (p. 92) identifies two structures on (U, V) and (U, V′) when one is transported to the other along id_U + θ, θ : V → V′.

**Reduction.** *Independently proved from those definitions.* A two-sort (E(X)·F(Y))-structure on (U, V) is a dissection (U, V) = (U₁, V₁) + (U₂, V₂) (Def. 3.25) with an E(X)-structure on the first part, which forces V₁ = ∅, and an F(Y)-structure on the second, which forces U₂ = ∅. So it is an F-structure on V. A G(X + Y)-structure on (U, V) is a G-structure on U + V (Example 3.28). Hence F(T ∂/∂X)G[U, V] = F[V] × G[U + V], transported by (σ, θ) ↦ (F[θ], G[σ + θ]). Every type according to Y has a representative with V = [n], and two such representatives have the same type exactly when they differ by some θ ∈ S_n. This is the formula in the notation above. The weight y^{|V|} of t_{Y;y} is n on the n-th summand. When F has bounded degree the union is finite and y may be set to 1; this is the source's condition in Ex. 3.32 a). All later statements hold verbatim for the y-weighted version, since every bijection used preserves n.

## 1. Two orbit lemmas

Both are standard facts about group actions; the arguments are given so the record is self-contained.

**Lemma A (orbits through a transitive quotient).** *Independently proved.* Let a group Γ act on Ω, let π : Ω → C be Γ-equivariant with Γ transitive on C, fix c₀ ∈ C and let Γ₀ be its stabiliser. Then inclusion induces a bijection π⁻¹(c₀)/Γ₀ → Ω/Γ. *Proof.* Every orbit meets π⁻¹(c₀): move π(ω) to c₀. If ω, ω′ ∈ π⁻¹(c₀) and γω = ω′, then γc₀ = c₀, so γ ∈ Γ₀. If a group Σ acts on Ω commuting with Γ, preserving the fibres of π, the bijection is Σ-equivariant.

**Lemma B (fixed orbits).** *Independently proved.* Let a finite group Γ act on a finite set Ω and let σ be a permutation of Ω commuting with every element of Γ. Then the number of Γ-orbits fixed by σ is (1/|Γ|) Σ_{τ ∈ Γ} |{ω : σω = τω}|. *Proof.* If σ maps the orbit of ω to itself, {τ : σω = τω} is a coset of the stabiliser of ω, so summing over the orbit gives |orbit|·|stabiliser| = |Γ|. Otherwise no τ satisfies σω = τω for ω in that orbit.

## 2. Basic instances and additivity

*Independently proved.*

- **Additivity.** (F + K)(D)G ≅ F(D)G + K(D)G and F(D)(G + K) ≅ F(D)G + F(D)K: the S_n-sets split as disjoint unions, and orbits respect the splitting. Natural transformations α : G → G′ and β : F → F′ induce F(D)G → F′(D)G′ by [f, g] ↦ [β f, α g], well defined since α and β commute with transport. So F(D)G is a functor in each argument.
- **Unit.** 1(D)G ≅ G (only n = 0).
- **Ordinary derivatives.** X^n[n] = S_n acting on itself, freely and transitively. By Lemma A with C = S_n and c₀ = id, X^n(D)G[U] ≅ G[U + [n]] = G^{(n)}[U], naturally. So X(D) = d/dX, the source's partial derivative (p. 89) restricted to one sort.
- **Free operators.** If every F[n] is a free S_n-set then F[n] ≅ c_n copies of S_n, so F ≅ Σ c_n X^n and F(D)G ≅ Σ c_n G^{(n)}.
- **Unlabelled holes.** E_n(D)G[U] = G[U + [n]]/S_n: G-structures with n indistinguishable holes. Unlike X^n(D) = G^{(n)} this is not G^{(n)} divided by n!; §8 measures the difference.

## 3. The operator law: (F·K)(D) ≅ F(D)∘K(D)

**Theorem.** *Independently proved.* For F, K of bounded degree and any G, (F·K)(D)G ≅ F(D)(K(D)G) naturally, and therefore F(D)K(D)G ≅ K(D)F(D)G.

- **Unpack.** A structure of the right-hand side on U is an orbit [f, h]_a with f ∈ F[[a]] and h = [k, g]_b ∈ K(D)G[U + [a]], where k ∈ K[[b]] and g ∈ G[U + [a] + [b]]. S_a and S_b act on disjoint sets of holes and commute, so the right-hand side is ⊔_{a,b} (F[a] × K[b] × G[U + [a] + [b]])/(S_a × S_b). This is the quotient in stages.
- **Forward.** A left-hand structure is [p, g]_n with p ∈ (F·K)[n], that is, a split [n] = A + B with f ∈ F[A], k ∈ K[B], and g ∈ G[U + [n]]. The splits with |A| = a form one S_n-orbit. The stabiliser of the split ({1, …, a}, {a + 1, …, n}) is S_a × S_b. By Lemma A, applied to the map to splits, the a-th part of the left-hand side is (F[a] × K[b] × G[U + [n]])/(S_a × S_b), with [n] = [a] + (a + [b]). Sending (f, k, g) to the same triple, read as hole sets [a] and [b], gives the bijection.
- **Inverse, check and naturality.** The inverse reads a triple on [a] + [b] as one on [a + b] with the standard split. The two maps are mutually inverse on representatives and respect the group actions by construction. Transport along σ acts by σ + id on both sides, which commutes with every step.
- **Commutativity** follows from F·K ≅ K·F (swap the parts of the split) and the functoriality of §2.
- **Instances.** X^a(D)X^b(D) = X^{a+b}(D): iterated derivatives. E_a(D)E_b(D) ≅ (E_a·E_b)(D), and E_a·E_b ≅ X^{a+b}/(S_a × S_b) is not a multiple of E_{a+b} when a, b ≥ 1, so E_a(D)E_b(D) is not a multiple of E_{a+b}(D) as an operator. For example, on G = E it gives one structure on ∅ where E_{a+b}(D)E has one too, but on G = X^{a+b} it gives C(a + b, a) structures where E_{a+b}(D) gives one.

## 4. The commutation relation

**Theorem.** *Independently proved.* F(D)(X·G) ≅ X·F(D)G + F′(D)G, naturally. In operator form, [F(D), X·] = F′(D), the Weyl relation [F(∂), x] = F′(∂).

- **Split.** (X·G)[W] = ⊔_{w ∈ W} G[W ∖ {w}]. A structure of F(D)(X·G) on U is an S_n-orbit of (f, w, g) with f ∈ F[n], w ∈ U + [n] and g ∈ G[U + [n] − w]. The condition w ∈ U is S_n-invariant, so the orbit set splits in two.
- **w ∈ U.** For fixed w the orbits are F(D)G[U − w], and summing over w ∈ U gives (X·F(D)G)[U]: [f, w, g] ↦ (w, [f, g]). This is natural because transport moves w by σ.
- **w a hole.** The holes form one S_n-orbit, and the stabiliser of the hole n is S_{n−1}. By Lemma A, the orbits are (F[n] × G[U + [n − 1]])/S_{n−1}, with F[n] restricted to S_{n−1}. By the source's definition of the derivative, F[n] with its action restricted to S_{n−1} is F′[n − 1], with ∗ = n. So the orbits are F′(D)G[U] in degree n − 1. The map [f, n, g] ↦ [f, g] is natural, and its inverse puts the eaten point back as hole n.
- **Instances.** F = X gives (X·G)′ ≅ G + X·G′. With F = E_n: E_n(D)(X·G) ≅ X·E_n(D)G + E_{n−1}(D)G. With y-weighted E: E_y(D)(X·G) ≅ (X + y)·E_y(D)G, so E_y(D) shifts X by y unlabelled points. Indeed E_y(D)G = t_{Y;y}G(X + Y), since (E(X)·E(Y)) × G(X + Y) = G(X + Y).

## 5. The Leibniz rule

**Theorem.** *Independently proved.* For a two-sort species Φ(Y₁, Y₂) of bounded degree, define
Φ(D₁, D₂)(G, K)[U] = ⊔_{U₁ + U₂ = U} ⊔_{a, b} (Φ[[a], [b]] × G[U₁ + [a]] × K[U₂ + [b]])/(S_a × S_b).
Then F(D)(G·K) ≅ F(Y₁ + Y₂)(D₁, D₂)(G, K) naturally, the right side is additive in Φ, and A(Y₁)B(Y₂)(D₁, D₂)(G, K) ≅ A(D)G · B(D)K.

- **Proof.** A structure of F(D)(G·K) is an S_n-orbit of (f, W₁, g, k) with W₁ ⊆ U + [n], g ∈ G[W₁] and k ∈ K[complement]. Write U₁ = W₁ ∩ U and N₁ = W₁ ∩ [n]. Then (f, N₁, N₂) is an F(Y₁ + Y₂)-structure on (N₁, N₂), since F(Y₁ + Y₂)[N₁, N₂] = F[N₁ + N₂] (Example 3.28). Lemma A, applied to the map to splits (N₁, N₂) with |N₁| = a and stabiliser S_a × S_b, gives the formula. For Φ = A(Y₁)B(Y₂), the dissection of (N₁, N₂) forced by the product is (N₁, ∅) + (∅, N₂), and the quotient by S_a × S_b is taken factor by factor.
- **Instances.** E_n(Y₁ + Y₂) ≅ Σ_{i+j=n} E_i(Y₁)E_j(Y₂) gives E_n(D)(G·K) ≅ Σ_{i+j=n} E_i(D)G · E_j(D)K. For y-weighted E, E_y(D)(G·K) ≅ E_y(D)G · E_y(D)K: unlabelled holes make a multiplicative operator. (Y₁ + Y₂)^n ≅ Σ C(n, i) Y₁^i Y₂^{n−i} gives the binomial rule for (G·K)^{(n)}. C₃(Y₁ + Y₂) ≅ C₃(Y₁) + Y₁²Y₂ + Y₁Y₂² + C₃(Y₂): a cycle with two points of one sort and one of the other has no non-trivial symmetry preserving sorts. This gives C₃(D)(G·K) ≅ C₃(D)G·K + G″·K′ + G′·K″ + G·C₃(D)K.
- **Non-product components.** *Computational evidence (witness §2), also checkable by hand.* E₂(E₂) = X⁴/(S₂ ≀ S₂). In E₂(E₂)(Y₁ + Y₂), the pairing {{a, c}, {b, d}} with a, b of sort Y₁ and c, d of sort Y₂ has stabiliser in S₂ × S₂ of order 2, generated by (a b)(c d). Its projections to the two factors both have order 2, so it is not a product subgroup, and this term is not a product A(Y₁)B(Y₂).
- *Unknown.* Whether every Φ(D₁, D₂)(G, K) can be rewritten, naturally in G and K, as a finite sum of products A(D)G · B(D)K.

## 6. The molecular formula

**Theorem.** *Independently proved.* For K ≤ S_k and H ≤ S_n with k ≤ n,
(X^k/K)(D)(X^n/H) ≅ Σ_Ω X^{n−k}/L_Ω,
where Ω runs over the H-orbits on Inj([k], [n])/K (H acting by h·ιK = (hι)K). For a representative ι of Ω with image A, L_Ω is the image, under restriction to [n] ∖ A identified with [n − k] by a chosen bijection β, of H_{(ιK)} = {h ∈ H : hιK = ιK}. For k > n the result is 0.

- **Step 1: the outer quotient.** (X^k/K)[k] = S_k/K is transitive, and the stabiliser of the class K is K. By Lemma A, applied to the projection to F[k], (X^k/K)(D)G[U] ≅ G[U + [k]]/K, naturally in U: [f, g] is sent to the K-orbit of g after f has been moved to K. This holds for every G.
- **Step 2: the invariant.** For G = X^n/H, a structure on U + [k] is gH with g : [n] → U + [k]. Put ι_g = g⁻¹ restricted to [k], in Inj([k], [n]). Under g ↦ (σ + κ) g h it becomes h⁻¹ ι_g κ⁻¹. So the H-orbit of ι_g K is an invariant of the S(U)-orbit of the K-class of gH.
- **Step 3: one orbit per Ω.** If ι_g K and ι_{g′} K lie in the same H-orbit, replace g′ by (id + κ) g′ h so that ι_{g′} = ι_g. Then g′ g⁻¹ fixes [k] pointwise, so it equals σ + id for some σ ∈ S(U). So S(U) is transitive on each fibre, and every fibre is non-empty: extend a representative ι by any bijection from the complement to U.
- **Step 4: the stabiliser.** Fix g₀ with ι_{g₀} = ι and g₀ = β on [n] ∖ A. σ fixes the K-class of g₀H iff (σ + κ) g₀ = g₀ h for some κ ∈ K and h ∈ H. Then h = g₀⁻¹ (σ + κ) g₀ maps A to A, satisfies hι = ικ, so h ∈ H_{(ιK)}, and induces σ on the complement transported by β. Conversely every h ∈ H_{(ιK)} defines such σ and κ. So the stabiliser is L_Ω, and the fibre is the S(U)-set S(U)/L_Ω, that is, X^{n−k}/L_Ω.
- **The isomorphism.** It sends the class of gH to (Ω, the L_Ω-coset of the bijection U → [n − k] obtained by moving g to g₀ as in Step 3). Its inverse sends (Ω, τL_Ω) to the class of (τ + id)g₀H. Naturality holds because transport acts on the left, as in [derivative-as-restriction](derivative-as-restriction.md) §1. Another choice of ι in Ω, or of β, conjugates L_Ω in S_{n−k}, which gives an isomorphic summand.
- **What the holes absorb.** Elements of H_{(ιK)} that act trivially off A are lost in L_Ω. This kernel is the symmetry that unlabelled holes forget.
- **Instances.** K = 1 gives the k-th derivative: a sum over H-orbits of injective k-tuples, with pointwise stabilisers. For k = 1 this is [derivative-as-restriction](derivative-as-restriction.md) §1. K = S_k gives E_k(D)(X^n/H) ≅ Σ_{A ∈ ([n] choose k)/H} X^{n−k}/res(H_A), with H_A the setwise stabiliser. For example, E₂(D)C₄ ≅ X² + E₂: two adjacent holes leave the other two points ordered, and two opposite holes leave them interchangeable. By bilinearity (§2), the formula computes F(D)G for every F of bounded degree and every G from their molecular decompositions.
- *Computational evidence.* Witness §3 compares tables of marks for every pair of subgroup classes K ≤ S_k, H ≤ S_n with n ≤ 4, and a sample with n = 5 (§10).

## 7. Series

**Fixed points.** *Independently proved.* By Lemma B, with Γ = S_n acting on F[n] × G[U + [n]] and σ + id commuting with it, a permutation σ of U fixes (1/n!) Σ_{τ ∈ S_n} fix F[τ] · fix G[σ + τ] structures of degree n of F(D)G.

**Lemma C (power-sum derivatives).** *Independently proved.* Let φ be a class function on S_N and τ ∈ S_n of cycle type (t₁, t₂, …). Then Π_i (i ∂/∂x_i)^{t_i} applied to (1/N!) Σ_{ρ ∈ S_N} φ(ρ) x^{type ρ} equals (1/(N − n)!) Σ_{σ ∈ S_{N−n}} φ(σ + τ) x^{type σ}. *Proof.* Compare coefficients of x^μ for μ a cycle type of N − n, with λ = μ + t. On the left there are N!/z_λ permutations of type λ, with z_λ = Π i^{λ_i} λ_i!. Differentiating gives the coefficient φ(λ) Π i^{t_i} λ_i!/(z_λ μ_i!) = φ(λ)/z_μ. On the right there are (N − n)!/z_μ permutations of type μ, which gives the same value.

**Theorem (Ex. 3.32 b iii, Ex. 3.31 b iii).** *Source-stated as exercises (pp. 108–109); independently proved here.*
- Z_{F(T ∂/∂X)G}(x; t) = Z_F(t₁∂₁, 2t₂∂₂, 3t₃∂₃, …) Z_G(x), with ∂_i = ∂/∂x_i. The pair (σ, τ) fixes fix F[τ] · fix G[σ + τ] structures (§0), and Lemma C applies term by term.
- Z_{F(D)G} = Z_F(∂₁, 2∂₂, 3∂₃, …) Z_G. This follows from the fixed-point formula and Lemma C, or from the previous item at t_i = 1 by the source's formula (3.15 a) for Z_{t_{Y;y}}.
- The type and exponential series follow as Z(x, x², x³, …) and Z(x, 0, 0, …) (formulas (3.13), (3.14), p. 90, and their unisort analogues). For F = X^n, Z_F = x₁^n gives H(x) = G^{(n)}(x), the case the source singles out in Ex. 3.32 b(i).

**Generalized pointing (Ex. 3.29).** *Independently proved.* A structure of (F·E) × G on U is (A, f, g) with A ⊆ U, f ∈ F[A] and g ∈ G[U]. σ fixes it iff A is a union of cycles of σ, f is fixed by σ restricted to A, and g is fixed. So, writing φ_F(a) for fix F at a permutation of cycle type a, the number of fixed structures is fix G[σ] · Σ_a Π_i C(σ_i, a_i) · φ_F(a), the sum over cycle types a with a_i ≤ σ_i.

Now Z_F = Σ_a φ_F(a) x^a / z_a with z_a = Π i^{a_i} a_i!. The operator O_a = Π_i i^{a_i} x_i^{a_i} ∂_i^{a_i} multiplies x^σ by Π_i i^{a_i} σ_i!/(σ_i − a_i)!, and φ_F(a)/z_a times that number is φ_F(a) Π_i C(σ_i, a_i). Hence:

Z_{F⟨⟨X d/dX⟩⟩G} is obtained from Z_F by replacing each monomial Π x_i^{a_i} with the operator Π_i i^{a_i} x_i^{a_i} ∂_i^{a_i}, then applying it to Z_G.

The operator i^{a} x_i^{a} ∂_i^{a} equals u(u − i)(u − 2i) ⋯ (u − (a − 1)i) with u = i x_i ∂_i, a falling factorial *of step i*.

- **The source's notation.** *Source-stated:* Ex. 3.29 b) (p. 107) defines p⟨⟨u, v, …⟩⟩ by replacing u^j with u^{<j>} = u(u − 1) ⋯ (u − j + 1), and states iii) with the arguments x₁∂₁, 2x₂∂₂, 3x₃∂₃, …. *Computational evidence, witness §4:* read literally, with step 1, the identity fails. For F = E₄, G = E and σ of type (2, 2), it predicts 3/2 fixed structures instead of the true 1: the coefficient of x₂² would be 3/16 instead of 1/8. Agreement with the step-i reading was checked over the range in §10. For i = 1 the two readings coincide, so the exponential identity i) is unaffected. Whether the printed notation is a misprint, or intends a convention not visible in the extracted text, is *unknown*: the reading here is from extracted text, not checked against page images.

## 8. When the exponential series obey the classical formula

**Theorem.** *Independently proved.* Write f_n = |F[n]| and g_N = |G[N]|. For every m ≥ 0, |F(D)G[m]| ≥ Σ_n f_n g_{m+n}/n!, with equality iff for every n and every τ ∈ S_n ∖ {1}, fix F[τ] = 0 or fix G[id_m + τ] = 0, that is, iff S_n acts freely on F[n] × G[m + n] for every n. Hence H(x) = F(d/dx)G(x), the classical F(d/dx) acting on G(x), holds iff this holds for every m and n.

- **Proof.** An orbit of a finite group Γ on Ω has |Γ|/|stabiliser| ≤ |Γ| elements, so |Ω/Γ| ≥ |Ω|/|Γ|, with equality iff every stabiliser is trivial. The stabiliser of (f, g) is trivial for every pair iff no τ ≠ 1 fixes both an F-structure and a G-structure. Fixed points of a product are pairs of fixed points.
- **Corollary 1.** The identity holds for every G iff every F[n] is free, that is, iff F ≅ Σ c_n X^n. *Proof.* Sufficiency is the theorem. For necessity take G = E: |F(D)E[0]| = Σ |F[n]/S_n|, which exceeds Σ f_n/n! as soon as one F[n] is not free.
- **Corollary 2.** The identity holds for every F iff G is free, that is, no permutation other than the identity fixes a G-structure; L is an example. *Proof.* If ρ ≠ 1 fixes a G-structure, conjugate ρ to id_m + τ with τ ∈ S_n fixed-point-free and n ≥ 2. Then F = E_n fails, since fix E_n[τ] = 1.
- This makes `bll-2013` Ex. 3.32 b(i) sharp: the source states the identity for F = X^n and failure in general.
- *Computational evidence:* witness §5 checks the equivalence and the inequality over its range.

## 9. The two-sort refinement and what t_Y forgets

*Independently proved, by the argument of §6 without the final quotient.* G(X + T) ≅ Σ_k E_k(T ∂/∂X)G as two-sort species (Ex. 3.31 c, source-stated). For G = X^n/H, the component of bidegree (n − k, k) is Σ_{A ∈ ([n] choose k)/H} X^{n−k}T^k/H_A, where the setwise stabiliser H_A is embedded in S([n] ∖ A) × S(A). This follows from Lemma A with S(U) × S(V) acting on g : [n] → U + V, invariant g⁻¹(V) up to H. Applying t_T replaces H_A by its projection to the first factor, which is §6 with K = S_k. The difference between the two-sort Taylor coefficient and E_k(D)G is exactly the kernel of that projection.

## 10. Computational evidence and its range

[witness.py](../../research/structural-operations/species-differential-operators/witness.py) realises species as explicit structure sets with transport and computes F(D)G from the definition in §0. It tests isomorphism in degree m exactly, by tables of marks over a representative of every conjugacy class of subgroups of S_m (class counts 1, 1, 2, 4, 11 for m ≤ 4, checked). Its sections are: §0 instances of §2; §1 the operator law, commutativity and the commutation relation for F among X, E₂, X², C₃, X + E₂ and G among E, L, C, X·C and graphs, in degrees ≤ 2 (≤ 1 for the largest F); §2 the Leibniz instances of §5 and the non-product component of E₂(E₂)(Y₁ + Y₂); §3 the molecular formula for all subgroup classes with n ≤ 4, and seven subgroup classes of S₅ with K ∈ {1 ≤ S₁, 1 ≤ S₂, S₂}; §4 the cycle-index identities of §7 for 7 operators F and 5 species G (graphs only with F of degree ≤ 2), through degree 3 (degree 2 when F has degree ≥ 3), the step-i reading of Ex. 3.29 and the failure of the literal one; §5 the criterion of §8 for 7 operators F, 6 species G (graphs only with F of degree ≤ 2) and m ≤ 2. Full run: 693 checks, 0 failures.

## 11. Open

- *Unknown.* Whether every two-sort operator Φ(D₁, D₂) of §5 reduces to sums of products of one-sort operators.
- *Unknown.* Inverses. E_y(D)G contains G as its n = 0 summand, so E_y(D) is not surjective on species: no species G has E_y(D)G = X. Whether virtual species supply an inverse of the shift is not addressed here; the 2013 manuscript does not treat virtual species.
- *Unknown.* Which invariants coarser than the species the operators descend to. Z_{F(D)G} depends only on Z_F and Z_G (§7), so the cycle index is a congruence for every F(D). Whether F(D)G can differ for G, G′ with Z_G = Z_{G′} as species was not examined. Whether F(D) descends to the type series of G, or to Z_G(y, x², x³, …) of [differentiation-and-forgetting](differentiation-and-forgetting.md), was not examined either.
