# Weights that do not commute

- **id:** `noncommutative-weights`
- **kind:** law (with constructions, obstructions and inverses)
- **notation:** R an associative unital ring, not assumed commutative (for instance ℚ⟨a, b⟩ or a monoid ring ℚ[M]); x a central variable; F_w(x) = Σ_n |F[n]|_w xⁿ/n! the generating series of an R-weighted species; f_k = |F[k]|_w; X_a the species of singletons with weight a; Φ_k the fibre of α : F → L over the standard order of [k]; F ∘_α G, F ∘_min G and F ∘_sym G substitution with block weights multiplied along the order given by α, along increasing block minima, or averaged over all block orders; [p, q] = pq − qp.
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** The definitions of weighted species, sum, product, derivative, pointing and Cartesian product, and their series laws, need no commutativity, provided factors keep their order; F·G and G·F then differ. Substitution does not survive as it stands: `bll-2013` multiplies block weights over the unordered set of blocks. Three remedies, with different costs. (i) Averaging over block orders keeps Fw∘Gv(x) = Fw(Gv(x)) exactly but gives up multiplicativity; no weighting by ordered products can reproduce the exponential formula, even for E∘(X_a + X_b). (ii) An outer species with a natural map to linear orders orders the blocks canonically; such species are exactly the sums of weighted copies of L_k, and for them the substitution law holds with coefficients on the left, while the derivative of a composite is two-sided: it records where the hole sits among the blocks, the context monoid R × R^op of [one-hole-word-contexts](../constructions/one-hole-word-contexts.md). (iii) On totally ordered label sets, ordering blocks by their minima is canonical for every F and G; then E ∘_min G is the ordered exponential, the solution of Y′ = G′Y, which differs from exp(G) by commutator corrections beginning with ½∫[G′, G]. Here the chain rule is one-sided, (F ∘_min G)′ = G′·(F′ ∘_min G) for central outer weights, because the hole always sits in the first block. Each composite has an inverse that recovers G without logarithms: G = ∫Y′Y⁻¹ and G = 1 − (L∘G)⁻¹.
- **hypotheses:** finite sets F[U] (no summability questions); R associative and unital; ℚ ⊆ R where 1/k! appears; G(0) = 0 for substitution; in §4 label sets totally ordered and transport only along increasing bijections.
- **sources:** `bll-2013` (SHA-256 8367784c…445b9) §3.1: Definition 3.2 (p. 76), Definition 3.3 (p. 76), Definition 3.6 (p. 77), Definition 3.8 (p. 78), Table 3.1 (p. 79), Definition 3.9 (p. 79), Proposition 3.11 (p. 80), Examples 3.12–3.13 (p. 80). Pages 76 and 79 checked against rendered leaves 80 and 83; pp. 77, 78 and 80 read in extracted text.
- **dependencies:** [one-hole-word-contexts](../constructions/one-hole-word-contexts.md) (§4, the context monoid C(M) = M × M^op and its action ρ; §5, the ordered product and chain rules for words); [differentiation-and-forgetting](differentiation-and-forgetting.md) (differentiation as a functor). Finite checks in [witness.py](../../research/enrichment-and-transport/noncommutative-weights/witness.py) (86 checks, series truncated at x⁶).
- **condensed in:** [derivative-calculus](derivative-calculus.md) §3 (ordered Leibniz and two-sided chain rule as instances of one two-sided law), §5.1–§5.3 (the obstruction, the one-sided failure, min-ordered substitution; added 7 December 2026).

## 1. Where commutativity enters the classical treatment

*Source-stated.* Weights are taken in R, "a ring of formal power series in an arbitrary number of variables, with coefficients in K", K ⊆ ℂ an integral domain (`bll-2013` p. 76, before Definition 3.2), so R is commutative. An R-weighted species assigns a weighted set (F[U], w_U) to each U, with weight-preserving transports (Definition 3.6, p. 77); its generating series is Σ |F[n]|_w xⁿ/n! (Definition 3.8, p. 78). Table 3.1 (p. 79) weights a product structure (f, g) by w(f)v(g) and a substitution structure s = (π, f, (γ_p)_{p∈π}) by w(f) ∏_{p∈π} v(γ_p). Proposition 3.11 (p. 80) gives the series laws, including (e) (Fw∘Gv)(x) = Fw(Gv(x)) for Gv(0) = 0. Isomorphic weighted sets have equal inventories (observation after Definition 3.3, p. 76).

*Located observation.* Nothing in Definitions 3.2, 3.3 and 3.6 uses commutativity. The first place it is needed is the product ∏_{p∈π}, taken over the set π, which has no order. The product w(f)v(g) is ordered, first factor first.

## 2. What survives unchanged

*Independently proved.* Let R be any associative unital ring and the F[U] finite.

- **Product.** Transport σ·(f, g) = (σ|_{U₁}·f, σ|_{U₂}·g) preserves w(f)v(g) term by term, so F·G is R-weighted. Its inventory on [n] is Σ_{U₁+U₂=[n]} |F[U₁]|_w |G[U₂]|_v. Distributivity alone gives Σ_{f,g} w(f)v(g) = (Σ_f w(f))(Σ_g v(g)), and transport invariance gives |F[U₁]|_w = f_{|U₁|}. So the inventory is Σ_k C(n, k) f_k g_{n−k}, the coefficient of xⁿ/n! in F_w(x)·G_v(x) when x is central.
- **Product no longer commutes.** X_a·X_b and X_b·X_a have inventories 2ab and 2ba on a 2-set. Isomorphic weighted sets have equal inventories, so if ab ≠ ba there is no weight-preserving isomorphism between them at all, not merely no canonical one.
- **Derivative, pointing, sum and Cartesian product.** F′[U] = F[U + {∗}] with weight w(s), transported by σ⁺. So |F′[n]|_w = |F[n + 1]|_w and F′_w(x) = dF_w(x)/dx. Pointing gives |F•[n]|_w = n·|F[n]|_w with n central. The sum is immediate, and the Cartesian product (f, g) ↦ w(f)v(g) gives the coefficientwise product of inventories, in order.
- **Ordered Leibniz rule.** (F·G)′ ≅ F′·G + F·G′ as weighted species. The point ∗ lies in exactly one factor, and the order of the factors, and hence of the weights, is unchanged.

*Computational evidence.* Product law (n ≤ 6) and derivative law (n ≤ 5) for a three-term weighted F and G with weights in ℚ⟨a, b, c⟩; the X_a·X_b inventories (witness §2).

## 3. Substitution: what must be retained to multiply block weights

An **ordered weighting** of F ∘ G assigns to each structure s = (π, f, (γ_p)) a weight w(f) v(γ_{p₁}) ⋯ v(γ_{p_k}) for some ordering p₁, …, p_k of π, and is transport-invariant.

- **Ordered weightings always exist; natural block orders need not.** *Independently proved.* Choose a representative s₀ of each isomorphism class and an ordering λ of its blocks; give σ·s₀ the transported ordering σ̄λ. This is well defined. If σ·s₀ = τ·s₀, then ρ = τ⁻¹σ is an automorphism of s₀; it maps each block p to ρ̄p with γ_{ρ̄p} = ρ·γ_p, hence v(γ_{ρ̄p}) = v(γ_p). So the weight sequences along ρ̄λ and along λ coincide. A *natural* order on blocks, by contrast, must be fixed by every automorphism. It fails to exist already for E ∘ X on a 2-set, where the transposition swaps the two blocks.
- **Obstruction: no ordered weighting gives the exponential formula.** *Independently proved.* Let a, b be noncommuting (free) and G = X_a + X_b, so G_v(x) = (a + b)x and exp(G_v)(x) has inventory (a + b)ⁿ on [n]. Its part of degree one in a is Σ_{i=0}^{n−1} bⁱ a b^{n−1−i}, n distinct words each with coefficient 1. On the E ∘ G side, the structures on [n] with exactly one block of kind a are n structures, all isomorphic (S_n is transitive). Under any ordered weighting they get one and the same word bⁱ a b^{n−1−i}, contributing n·bⁱ a b^{n−1−i}. For n ≥ 2 these differ. So Proposition 3.11(e) fails for E under every ordered weighting. *Computational evidence:* for n = 2 the two transport-invariant ordered weightings give aa + 2ab + bb and aa + 2ba + bb, against aa + ab + ba + bb (witness §3).
- **Averaging restores the series law exactly.** *Independently proved.* Let ℚ ⊆ R and weight s by W(s) = w(f)·(1/k!) Σ_τ v(γ_{p_{τ(1)}}) ⋯ v(γ_{p_{τ(k)}}), summed over all orderings τ of π. The sum is over all orders, so W is transport-invariant. Over the partitions of [n] into k blocks, Σ_f w(f) = f_k (transport invariance), and Σ_π (1/k!) Σ_τ ∏ = (1/k!) Σ over ordered partitions (B₁, …, B_k) of ∏_i |G[B_i]|_v. The number of ordered partitions with sizes (n₁, …, n_k) is n!/∏ n_i!, so this is n!·[xⁿ] G_v(x)^k/k!. Hence (F ∘_sym G)_W(x) = Σ_k f_k G_v(x)^k / k! = F_w(G_v(x)), with the coefficients of F on the left. By the obstruction above, W is not an ordered product of the block weights, and in a monoid ring ℚ[M] it is generally not an element of M. The classical formula therefore costs exactly the multiplicativity of the weight.
- **Naturally ordered outer species.** *Independently proved.* Let α : F → L be a natural transformation, so each F-structure linearly orders its underlying set.
  1. *Rigidity.* If σ ∈ Aut(s), then α(s) = α(σ·s) = σ·α(s). A permutation fixing a linear order is the identity, so every F-structure is asymmetric. Example: no natural C → L exists, since a 3-cycle is an automorphism of a cyclic order. *Computational evidence:* none of the 36 maps C[3] → L[3] is equivariant (witness §3).
  2. *Classification.* Let Φ_k = {φ ∈ F[k] : α(φ) = 1 < 2 < ⋯ < k}, with inherited weights. Then F ≅ Σ_k Φ_k·L_k as weighted species, Φ_k carrying its weights and L_k weight 1. Forward: s ∈ F[U] with α(s) = u₁ < ⋯ < u_k goes to (β⁻¹·s, α(s)), where β : [k] → U, i ↦ u_i. By naturality α(β⁻¹·s) = β⁻¹·α(s) is the standard order. Inverse: (φ, u₁ < ⋯ < u_k) ↦ β·φ. Both composites are identities. Naturality holds because transporting s along σ transports α(s) and replaces β by σβ. Weights agree because transport preserves them. In particular |F[k]|_w = k!·|Φ_k|_w.
  3. *Substitution law.* α(f) orders the blocks naturally, so the weight w(f) ∏_{in α(f)-order} v(γ_p) is canonical, with no choices. By 2, the structures of F ∘_α G on [n] are in weight-preserving bijection with triples (an ordered partition (B₁, …, B_k), φ ∈ Φ_k, G-structures on the B_i). The inventory is therefore Σ_k |Φ_k|_w · n![xⁿ] G_v(x)^k. That is, (F ∘_α G)_w(x) = Σ_k |Φ_k|_w G_v(x)^k = Σ_k (f_k/k!) G_v(x)^k: Proposition 3.11(e) with left coefficients, now for a multiplicative weight. For F = L: L ∘ G has series (1 − G_v)⁻¹. The inventory does not depend on the choice of α (reversing every order permutes the ordered partitions), though the weighted species does.

*Computational evidence.* Averaged weights against F(G(x)) for F ∈ {E, L, C}, and the list-ordered L ∘ G against (1 − G)⁻¹, n ≤ 6 with g₁ = a, g₂ = b, g₃ = 2c (witness §3).

## 4. Ordered labels: blocks ordered by their minima

On a totally ordered label set every partition is ordered by the minima of its blocks. **F ∘_min G** weights (π, f, (γ_p)) by w(f) ∏ v(γ_p), with the blocks taken in increasing order of their minima. This is invariant under increasing bijections, so it defines a weighted species on totally ordered sets. It is not invariant under all bijections: on {1, 2} the structures (1 ↦ a, 2 ↦ b) and (1 ↦ b, 2 ↦ a) of E ∘ (X_a + X_b) are exchanged by the transposition but get weights ab and ba. The retained distinction is the order of the labels. Write Y′ for the series of the structures on {0} ⊕ [n] with a new least element 0, so that y′_n = y_{n+1}, which is d/dx on exponential series. How this matches the L-species of `bll-1998` ch. 5 is *unknown*: that chapter was not read.

- **One-sided chain rule.** *Independently proved.* If the weights of F are central in R (for instance F unweighted), then (F ∘_min G)′ = G′·(F′ ∘_min G). On {0} ⊕ [n], the block B₀ containing 0 has the least minimum, so it comes first. Its G-structure is a G′-structure on B₀ ∖ {0}, by identifying 0 with ∗. The F-structure on π, with B₀ playing the role of ∗, is an F′-structure on the remaining blocks, which keep their min-order. The weight w(f) v(γ₀) ∏_{rest} equals v(γ₀)·w(f) ∏_{rest} when w(f) is central. Splitting [n] = S + T, with S = B₀ ∖ {0}, is a bijection onto pairs (G′-structure on S, F′ ∘_min G-structure on T), with factors in that order. Its inventory is the coefficient of the series product G′·(F′ ∘_min G). With a noncentral constant outer weight c, the weight is c·v(γ₀)·∏, so (E_c ∘_min G)′ = c·G′·(E ∘_min G), which differs from G′·(E_c ∘_min G).
- **Ordered exponential formula.** *Independently proved.* E′ = E gives Y = E ∘_min G as the unique solution of Y′ = G′Y, Y(0) = 1. Applying the chain rule to E_k (with E_k′ = E_{k−1}) gives Y = Σ_k I_k, with I₀ = 1 and I_k = ∫₀ˣ G′(t) I_{k−1}(t) dt, the iterated integral over 0 < t_k < ⋯ < t₁ < x of G′(t₁) ⋯ G′(t_k). I_k is the inventory of min-ordered partitions into k blocks. For unweighted F, F ∘_min G = Σ_k f_k I_k, since the weight of (π, f, γ) does not depend on f. Ordering blocks by decreasing minima instead gives Y′ = YG′.
- **Comparison with exp(G).** *Independently proved.* If the coefficients of G commute pairwise, then G′G = GG′, so (G^k/k!)′ = G′G^{k−1}/(k−1)!, and by induction I_k = G^k/k!, giving Y = exp(G). In general I₂ − G²/2 = ∫G′G − ½∫(G′G + GG′) = ½∫[G′, G], so log Y = G + ½∫[G′, G] modulo terms of degree ≥ 3 in the coefficients of G. Sharp instance: G = ax + bx²/2. On [3], E ∘_min G has inventory a³ + ab + 2ba (partitions 1|2|3, 1|23, 12|3, 13|2), while exp(G) gives a³ + (3/2)(ab + ba). The difference is ½(ba − ab) = ½[b, a].

*Computational evidence.* E ∘_min G against the solution of Y′ = G′Y, and min-descending against Y′ = YG′, n ≤ 6 (G with g₁ = a, g₂ = b, g₃ = 2c, and five random inner species). The one-sided chain rule for F ∈ {E, L, C} through x⁵, and its failure, with the corrected form, for E_c. log Y = G + ½∫[G′, G] through x³, with higher discrepancies present by x⁶. Equality with exp(G) when all coefficients lie in ℚ[a] (witness §4). *Computational observation:* the average of the two ordered exponentials (increasing and decreasing minima) is not exp(G). For the G above they agree through n = 4 and first differ at n = 5.

*Leads, not admitted.* The solution of Y′ = AY is the time-ordered exponential, and log Y is given by the Magnus expansion, whose second term is the ½∫[A, ·] correction above. Chen's iterated integrals. Neither has been checked against a source here.

## 5. Derivative of an ordered composite: the hole keeps its place

*Independently proved.* Let α : F → L be natural, so F ≅ Σ_k Φ_k L_k (§3). A structure of (F ∘_α G)′ on U is one on U + {∗}: an ordered partition (B₁, …, B_k), φ ∈ Φ_k and G-structures γ_i. Exactly one block B_{i+1} contains ∗. The structure is therefore equivalently: φ, the i blocks before it, a G′-structure on B_{i+1} ∖ {∗}, and the j = k − 1 − i blocks after it. Its weight is

w(φ)·v(γ₁) ⋯ v(γ_i) · v(γ_{i+1}) · v(γ_{i+2}) ⋯ v(γ_k) = ρ(w(φ)·v(γ₁) ⋯ v(γ_i), v(γ_{i+2}) ⋯ v(γ_k))(v(γ_{i+1})),

where ρ(u, v)(z) = uzv is the context action of [one-hole-word-contexts](../constructions/one-hole-word-contexts.md) §4, in the multiplicative monoid of R. Hence (F ∘_α G)′ ≅ Σ_k Σ_{i+j=k−1} Φ_k·G^i·G′·G^j as weighted species, and

d/dx (F ∘_α G)(x) = Σ_k |Φ_k|_w Σ_{i+j=k−1} G^i G′ G^j.

For F = L this is (L ∘ G)′ ≅ (L ∘ G)·G′·(L ∘ G), so d/dx (1 − G)⁻¹ = Y G′ Y with Y = (1 − G)⁻¹. It is the substitution counterpart of L′ = L·L and of the ordered product rule of that record's §5.

- **The one-sided chain rule fails.** For G = ax + bx²/2, the x² coefficient of d(G²)/dx = G′G + GG′ is (3/2)(ab + ba), while 2GG′ gives 2ab + ba and 2G′G gives ab + 2ba. The derivative must keep the pair (left part, right part), an element of R × R^op, before it acts on the hole. Multiplying it out to a single left or right factor is valid when G and G′ commute.
- **Contrast with §4.** Under min-ordering the hole's block always comes first, so its left context is just the outer weight, and a one-sided rule suffices for central outer weights. The two orderings retain the same structure; they differ in where the derivative puts the hole.

*Computational evidence.* (L ∘ G)′ enumerated on [n] + {∗}, with weights computed directly and as the context acting on the hole weight, against Σ G^i G′ G^j for n ≤ 5. The G² counterexample, and d/dx (1 − G)⁻¹ = Y G′ Y (witness §5).

*Lead, not admitted.* Splitting a noncommutative monomial at each occurrence of a variable into left and right parts is the free difference quotient into A ⊗ A^op; the relationship has not been checked.

## 6. Inverse operations

*Independently proved.*

- **Minimum-ordered sets of G-structures.** Y = E ∘_min G has Y(0) = 1, so it is invertible, and Y′ = G′Y gives G′ = Y′Y⁻¹. With G(0) = 0, G = ∫₀ˣ Y′Y⁻¹ is determined by Y. For decreasing minima, G = ∫ Y⁻¹Y′. The classical inverse log Y does not recover G in general (§4).
- **Lists of G-structures.** Y = (1 − G)⁻¹ satisfies Y = 1 + GY = 1 + YG, so G = 1 − Y⁻¹, the same on either side.
- **Averaged sets.** exp(G) lies in the closure of ℚ[G], a commutative subalgebra, so log exp G = G whenever ℚ ⊆ R.

*Computational evidence.* All three recoveries through x⁵ (L ∘ G through x⁶), and log Y ≠ G for the min-ordered composite (witness §6).

## 7. Valuations in a monoid

*Independently proved; immediate.* For a monoid M, take R = ℚ[M] and give each structure a weight in M. Sum, product, derivative and the ordered compositions F ∘_α G and F ∘_min G keep every structure's weight in M: each is an ordered product of weights in M, a valuation along the structure. Averaging does not. For (F ∘_α G)′ the weight of each structure is ρ(c)(m), with c ∈ C(M) = M × M^op the context of the hole and m ∈ M the weight of the hole's block. The context calculus of [one-hole-word-contexts](../constructions/one-hole-word-contexts.md) §4–§6 therefore applies verbatim to differentiated composites. In particular, whether two hole positions with equal contributions are distinguishable is governed by the kernel of ρ described there.

## 8. Open from here

- *Unknown.* The cycle index series with noncommutative weights. Within one cycle of σ on the blocks all block weights are equal (they are transported), so the v^k of `bll-2013` Definition 3.9 (p. 79) is order-independent, but distinct cycles do not commute; no law is claimed.
- *Unknown.* Necessity in §4: whether Y = exp(G) for E ∘_min G forces the coefficients of G to commute pairwise.
- *Unknown.* A combinatorial (sign-reversing or bijective) reading of the higher Magnus terms in terms of min-ordered partitions.
- *Unknown.* Implicit equations Y = H(X, Y) with noncommutative weights: which orderings of blocks make the implicit species theorem and Newton iteration go through.
- *Unknown.* How F ∘_min G and the derivative with a new least element correspond to the definitions of `bll-1998` ch. 5 (from p. 341), which was not read.
