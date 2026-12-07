# Differentiation under forgetting

- **id:** `differentiation-and-forgetting`
- **kind:** law (with counterexamples and an obstruction to transport)
- **notation:** F′ the derivative; F(x) the exponential series; F̃(x) the type series; Z_F(x₁, x₂, …) the cycle index series; ∂₁ = ∂/∂x₁; fix F[σ] the number of F-structures on [n] fixed by σ ∈ S_n; fp(σ) the number of fixed points of σ; X^n/H the species whose structures on U are the orbits {f∘h : h ∈ H} of bijections f : [n] → U under a subgroup H ≤ S_n, transported by σ·f = σ∘f (notation defined here; its `bll-1998` §2.6 counterpart is not checked).
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** Differentiation commutes with every forgetting that is a natural transformation. It descends to exponential series and cycle index series but not to type series. The type series of all iterated derivatives of F are together equivalent to the single series Z_F(y, x², x³, …), which records fix F[σ] only through the number of fixed points of σ; this invariant lies strictly between the type series and the cycle index. At the level of cycle indices the derivative forgets exactly the values of fix F[σ] on fixed-point-free permutations. That invariant is not a congruence for substitution: C₄ and X⁴/V₄ agree in every derivative type series and even have isomorphic derivatives, yet C₄(X + X²) and (X⁴/V₄)(X + X²) have 2 and 3 isomorphism types of size 6.
- **hypotheses:** species of structures (finite sets and bijections); formal power series over ℚ; G(0) = 0 for substitution.
- **sources:** `bll-1998` Definition 1.2.6 (p. 17, eq. 1.2.14), Theorem 1.2.8 (p. 18, eq. 1.2.16), Theorem 1.4.2 (p. 43, eq. 1.4.5), Definition 1.4.5 (pp. 47–48), eq. 1.4.28 (p. 49), Proposition 1.4.8 (p. 49, eq. 1.4.31), Exercise 1.4.24 (p. 58); `bll-2013` Definition 1.11 (p. 17), Theorem 1.13 (p. 18), Theorem 2.15 (p. 39), Definition 2.22 (p. 43), Proposition 2.25 (p. 44).
- **dependencies:** companion construction [one-hole-word-contexts](../constructions/one-hole-word-contexts.md) (its §5–§6 are the word-level counterpart: multiplication forgets the hole); finite checks in [witness.py](../../research/structural-operations/list-contexts-and-forgetting/witness.py).
- **condensed in:** [derivative-calculus](derivative-calculus.md) §1 (functoriality, series), §5.6 (type series; added 7 December 2026).

## 1. Source anchors

*Source-stated.* Z_F = Σ_n (1/n!) Σ_{σ ∈ S_n} fix F[σ] x₁^{σ₁} x₂^{σ₂} ⋯, with σ_k the number of k-cycles of σ (`bll-1998` Def. 1.2.6, p. 17). F(x) = Z_F(x, 0, 0, …) and F̃(x) = Z_F(x, x², x³, …) (Theorem 1.2.8, p. 18; `bll-2013` Theorem 1.13, p. 18). F′(x) = dF(x)/dx, F̃′(x) = (∂₁Z_F)(x, x², x³, …) and Z_{F′} = ∂₁Z_F (Proposition 1.4.8, p. 49; `bll-2013` Proposition 2.25, p. 44). For G(0) = 0, the type series of F∘G is Z_F(G̃(x), G̃(x²), G̃(x³), …) (Theorem 1.4.2(b), p. 43; `bll-2013` Theorem 2.15, p. 39). Y′ = 3(m − 1)X², Y(0) = 0 has the m nonisomorphic solutions 3kC₃ + (m − 1 − k)X³, k = 0, …, m − 1 (Exercise 1.4.24, p. 58: stated as an exercise, not proved there).

## 2. Natural forgetting commutes with differentiation

*Independently proved.* For a natural transformation α : F → G put α′_U = α_{U+{∗}} : F[U + {∗}] → G[U + {∗}]. For σ : U → V,

α′_V ∘ F′[σ] = α_{V+∗} ∘ F[σ⁺] = G[σ⁺] ∘ α_{U+∗} = G′[σ] ∘ α′_U,

so α′ : F′ → G′ is natural, and (βα)′ = β′α′, id′ = id: differentiation is a functor on species with natural transformations, and preserves componentwise injectivity and surjectivity. Hence for any forgetting that is natural, differentiating then forgetting equals forgetting then differentiating. Example: forgetting the order, L → E, differentiates to L′ ≅ L·L → E′ ≅ E, sending a one-hole context (left order, right order) to the underlying set: the hole position and both orders are forgotten together.

## 3. Which series carry the derivative

- **Exponential series and cycle index: yes.** *Source-stated* (§1): F′(x) and Z_{F′} are functions of F(x) and Z_F.
- **Type series: no.** *Independently proved.* X² and E₂ both have type series x²: one type on a 2-set, though X² has two structures exchanged by the transposition and E₂ one structure fixed by it. Their derivatives are (X²)′ = X·1 + 1·X = 2X (product rule) and E₂′ = X, with type series 2x and x. Marking a point breaks the swap symmetry of X² and not that of E₂, and the type series has already forgotten which. In cycle indices, Z_{X²} = x₁² and Z_{E₂} = (x₁² + x₂)/2.

*Computational evidence.* Brute-force cycle indices and derivatives of X², E₂, C₃, X³, C₄ and X⁴/V₄ agree with Proposition 1.4.8(c); the type series claims above (witness §6).

## 4. The coarsest series invariant for derivative types

*Independently proved; novelty unknown.* For every species F, in ℚ[[x, t]],

Z_F(x + t, x², x³, …) = Σ_{k ≥ 0} F̃^{(k)}(x) t^k / k!.

Proof: Taylor's formula holds in each homogeneous component, a polynomial in x₁, so Z_F(x₁ + t, x₂, …) = Σ_k ∂₁^k Z_F(x₁, x₂, …) t^k/k!. Iterating Proposition 1.4.8(c) gives Z_{F^{(k)}} = ∂₁^k Z_F, and Theorem 1.2.8(b) applied to F^{(k)} turns the substitution x₁ = x, x_i = x^i into F̃^{(k)}(x).

**Consequently, for species F and G the following are equivalent:** (i) F̃^{(k)} = G̃^{(k)} for every k ≥ 0; (ii) Z_F(y, x², x³, …) = Z_G(y, x², x³, …). Each side of the displayed identity determines the other by the substitution y = x + t, which is legitimate degree by degree.

- **Meaning.** Z_F(y, x², x³, …) = Σ_n (1/n!) Σ_{σ ∈ S_n} fix F[σ] y^{fp(σ)} x^{n − fp(σ)}: it keeps fix F[σ] aggregated only by the number of fixed points of σ, forgetting the rest of the cycle type.
- **Finer than the type series and the exponential series.** Its value at y = x is F̃(x), and at x = 0 it is F(y).
- **Strictly coarser than the cycle index.** C₄ (oriented 4-cycles, X⁴/⟨(1234)⟩) and X⁴/V₄, with V₄ = {e, (12)(34), (13)(24), (14)(23)}, have Z_{C₄} = (x₁⁴ + x₂² + 2x₄)/4 and Z_{X⁴/V₄} = (x₁⁴ + 3x₂²)/4, which differ, while both specialise to (y⁴ + 3x⁴)/4: each group has the identity and three fixed-point-free elements.

*Computational evidence.* Both cycle indices by brute force from the definition, and the equality of the specialisations (witness §6).

## 5. What the derivative forgets

*Independently proved.* fix F[σ] depends only on the cycle type of σ: F[τστ⁻¹] = F[τ]F[σ]F[τ]⁻¹, so F[τ] maps the structures fixed by σ bijectively onto those fixed by τστ⁻¹. Hence ∂₁Z_F = ∂₁Z_G iff Z_F − Z_G has no monomial containing x₁, iff fix F[σ] = fix G[σ] for every permutation σ with at least one fixed point. At the level of cycle indices, differentiation forgets exactly how structures are fixed by fixed-point-free permutations.

- **Exercise 1.4.24, m = 2:** Z_{3C₃} − Z_{X³} = 2x₃, the 3-cycles only.
- **Regular actions.** *Independently proved.* If H ≤ S_n acts regularly (freely and transitively) on [n], then (X^n/H)′ ≅ X^{n−1} ≅ L_{n−1}. An (X^n/H)′-structure on U is an orbit of bijections f : [n] → U + {∗}; since h ↦ h(1) is a bijection H → [n], exactly one member r of the orbit has r(1) = ∗. Send the orbit to the order r(2) … r(n) of U; the inverse sends an order s₁ … s_{n−1} to the orbit of 1 ↦ ∗, i + 1 ↦ s_i. Both composites are identities, and naturality holds because σ⁺ fixes ∗, so σ⁺∘r is the distinguished member of the transported orbit. In particular C₄′ ≅ (X⁴/V₄)′ ≅ X³, while C₄ and X⁴/V₄ are not isomorphic, their cycle indices differing. This extends, by a different route, the case n = 3 of C′ = L (`bll-1998` eq. 1.4.28, p. 49).

*Computational evidence.* For C₄ and X⁴/V₄ on a 3-set, the distinguished member exists uniquely, the map is a bijection onto the six orders and it is natural under S₃ (witness §6).

## 6. Obstruction: the invariant does not survive substitution

*Independently proved, from Theorem 1.4.2(b).* The specialisation Z ↦ Z(y, x², x³, …) is a ring homomorphism, so the invariant of F + G and F·G is determined by those of F and G, given Z_{F+G} = Z_F + Z_G and Z_{F·G} = Z_F·Z_G (`bll-1998` §1.3; locators not checked here, so provisional). The same holds for pointing whenever Z_{F•} = x₁∂₁Z_F, since that specialises to y∂_y (the `bll-1998` §2.1 locator is not checked here; provisional). It does not hold for substitution. With G = X + X², so G̃(x) = x + x²,

Z_{C₄}(G̃(x), G̃(x²), …) − Z_{X⁴/V₄}(G̃(x), G̃(x²), …) = (G̃(x⁴) − G̃(x²)²)/2 = −x⁶,

and the coefficients of x⁶ are 2 and 3. Directly: the size-6 structures place two blocks of size 2 and two of size 1 on the four positions; rotations leave two patterns (1122 and 1212 up to rotation), while V₄ leaves three (pairs of positions {12, 34}, {13, 24}, {14, 23}). So two species that no derivative's type series can tell apart become distinguishable after one substitution: the coarsest invariant for the differential operations is not a congruence for composition. Supporting substitution as well requires information about fix F[σ] on fixed-point-free σ.

*Computational evidence.* The two coefficients from Theorem 1.4.2(b) (witness §6, last check); the direct count above was done by hand.

## 7. Open from here

- *Unknown.* A species-level description of when F′ ≅ G′; equal ∂₁Z_F does not obviously suffice.
- *Unknown.* The coarsest invariant containing Z_F(y, x², …) that is a congruence for substitution; whether it is the full cycle index.
- *Unknown.* Which other operations, Cartesian product and functorial composition in particular, descend to Z_F(y, x², …).
- *Conjecture.* For a transitive H ≤ S_n, (X^n/H)′ ≅ X^{n−1}/H₁ with H₁ the stabiliser of 1 restricted to the other points; §5 proves the regular case only.
