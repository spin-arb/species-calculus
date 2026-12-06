# The flow of substitution iterates

- **id:** `substitution-flow`
- **kind:** law (a natural isomorphism, its polynomial continuation, a one-parameter group under substitution, its generator, and sharp failure conditions)
- **notation:** G⟨n⟩ the n-th iterate under substitution, G⟨0⟩ = X, G⟨n+1⟩ = G∘G⟨n⟩ (`bll-2013` §2.2.1, p. 42). G₊ = G minus its degree ≤ 1 part. A **G₊-hierarchy** on U is a rooted tree whose leaves are the elements of U and each of whose internal nodes carries a G₊-structure on its set of children; the species of these is A = X + G₊(A). A **levelling** of a hierarchy is a map ℓ from its internal nodes to positive integers with ℓ(parent) > ℓ(child). T_k is the species of hierarchies with a levelling **onto** [k] = {1, …, k}. C(t, k) = t(t − 1)⋯(t − k + 1)/k!. Z_F is the cycle index series; (f)_c = f(x_c, x_{2c}, …) its c-th Adams substitution (`bll-2013` Def. 2.16, p. 39).
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** If G[∅] = ∅ and G has exactly one structure on a one-element set, every iterate is a binomial combination of genuine species: G⟨n⟩ ≅ Σ_k C(n, k)·T_k by an explicit natural isomorphism, where T_k (towers of k levels, each level used) is the k-th finite difference of the iterates and is concentrated in degrees ≥ k + 1. Replacing n by an indeterminate t gives a family G⟨t⟩ with Z_{G⟨s⟩}∘Z_{G⟨t⟩} = Z_{G⟨s+t⟩} for all rational s, t: G⟨−1⟩ = Σ_k (−1)^k T_k is the substitutional inverse of G, G⟨1/2⟩ a compositional square root, and λ(G) = Σ_{k≥1} (−1)^{k−1}/k·T_k the infinitesimal generator, satisfying ∂_t Z_{G⟨t⟩} = Z_λ∘Z_{G⟨t⟩} = Σ_c ∂_{x_c}Z_{G⟨t⟩}·(Z_λ)_c. The parameter t is a multiplicity, not a weight: reading it as a weight in the sense of `bll-2013` Def. 3.9 breaks the flow law. Exercise 2.27 ((L₊)⟨n⟩ = X·L(nX)) follows by a flattening bijection, and λ(L₊) = X². Both hypotheses are necessary for polynomial dependence on n.
- **hypotheses:** species of structures (finite sets and bijections); G[∅] = ∅ (needed for substitution, `bll-2013` Def. 2.14, p. 37); |G[{u}]| = 1 for one-element sets (§1, §6).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9): Def. 1.20 (p. 22), Def. 1.21 (p. 23), Def. 2.14 (p. 37), Thm 2.15 and Def. 2.16 (p. 39), §2.2.1 iterates and associativity of substitution (p. 42), Exercise 2.27 (p. 66), Def. 3.9 (p. 79), Prop. 3.11 (p. 80), read in extracted text, not image-checked. `bll-1998`: not accessible to this participant; whether and where it treats iterates, their interpolation or the generator is *unknown*.
- **dependencies:** none in the library. Finite checks in [witness.py](../../research/structural-operations/substitution-flow/witness.py) (182 checks, 0 failures); log in [log.md](../../research/structural-operations/substitution-flow/log.md).

## 1. Iterates are levelled hierarchies

*Source-stated.* For G[∅] = ∅ the iterates G⟨0⟩ = X, G⟨n+1⟩ = G∘G⟨n⟩ are defined and substitution is associative up to isomorphism (`bll-2013` p. 42). A (G∘H)-structure on U is a partition π of U, a G-structure on the set of blocks and an H-structure on each block (Def. 2.14, p. 37).

*Independently proved.* If |G[{u}]| = 1 for every singleton, the unique structures on singletons form a summand isomorphic to X (transport between singletons is forced), so G ≅ X + G₊ with G₊ concentrated in degrees ≥ 2. This is the only use of the hypothesis.

**Theorem 1.** *Independently proved.* G⟨n⟩ is naturally isomorphic to the species of G₊-hierarchies with a levelling in [n]. Consequently G⟨n⟩ ≅ Σ_{k≥0} C(n, k)·T_k.

- **Forward** φ_n, by induction on n. G⟨0⟩ = X: a single leaf, no internal node. For n ≥ 1, a G⟨n⟩-structure is a G-structure on the blocks of π with a G⟨n − 1⟩-structure on each block. If the G-structure lies in the X summand (so π = {U}), φ_n returns φ_{n−1} of the inner structure: nothing happens at level n. Otherwise it is a G₊-structure on |π| ≥ 2 blocks; φ_n creates a root at level n carrying that G₊-structure, whose children are the φ_{n−1}-images of the blocks.
- **Inverse** ψ_n. A hierarchy levelled in [n] either has its root internal at level n, or not. In the first case its children are levelled in [n − 1] by strictness: return the G₊-structure on their ψ_{n−1}-images. In the second case (a leaf, or a root at level < n) the whole hierarchy is levelled in [n − 1]: return the X-summand structure over its ψ_{n−1}-image. ψ_0 accepts only a single leaf.
- **Inverse checks.** The two cases of ψ_n are exactly the two cases of φ_n (root at level n ⇔ the outermost G-structure is in G₊), and by induction φ_{n−1}, ψ_{n−1} are inverse on blocks.
- **Naturality.** Neither map inspects labels: transport along σ : U → V acts only on the leaves, and both maps commute with relabelling leaves; the levels are untouched.
- **Binomial form.** The image S of a levelling ℓ in [n] has some size k; composing ℓ with the order-preserving bijection S → [k] gives a T_k-structure, and conversely (S, T_k-structure) determines ℓ. S is not acted on by transport, so G⟨n⟩ ≅ Σ_{S⊆[n]} T_{|S|} ≅ Σ_k C(n, k)·T_k, naturally.
- **Boundaries.** n = 0: only S = ∅, and T_0 = X (hierarchies without internal nodes are single leaves). A levelling onto [k] needs a chain of k internal nodes, each with ≥ 2 children, so T_k[U] = ∅ when |U| ≤ k. Hence the sum is finite in each degree, and T_1 = G₊ (one internal node, which must then be the only one, so the root has only leaf children).

**Finite differences are genuine.** *Independently proved, from Theorem 1.* Binomial inversion gives T_k ≅ Δ^k G⟨·⟩(0) = Σ_j (−1)^{k−j} C(k, j) G⟨j⟩ as virtual species: every finite difference of the sequence of iterates at 0 is an actual species, whose structures are towers of k levels in which every level contains a G₊-node.

**Contact.** *Independently proved.* Because T_k vanishes in degrees ≤ k, G⟨n⟩ has contact of order k (Def. 1.20, p. 22) with Σ_{j<k} C(n, j) T_j, and in degree m the number of structures, of types and every cycle-index coefficient is a polynomial in n of degree ≤ m − 1.

**Fixed points.** *Independently proved.* σ fixes a levelled hierarchy iff it fixes the hierarchy H and ℓ is constant on the ⟨σ⟩-orbits of internal nodes. A tree automorphism preserves parenthood, so these orbits form a rooted tree P_H/⟨σ⟩ and fix G⟨n⟩[σ] = Σ_{σH=H} Ω°(P_H/⟨σ⟩, n), with Ω°(P, n) the number of strict levellings of the poset P in [n]. The labelled count is Σ_H Ω°(P_H, n); using Ω°(P_H, n) on σ-fixed hierarchies overcounts (for G = E₊, |U| = 4, n = 3, σ = (12)(34): 24 against 20).

*Computational evidence.* For G₊ ∈ {E_{≥2}, L_{≥2}, X², E₂}, |U| ≤ 5 (≤ 4 for L_{≥2}), n ≤ 3: φ is a bijection onto the pairs (S, T_k-structure), ψ inverts it, and both commute with all of S_{|U|}; T_k = ∅ for k ≥ |U|; the overcount example (witness §1, §4, §6).

## 2. The continuation G⟨t⟩ and the flow law

**Definition.** For t in a Q-algebra, G⟨t⟩ := Σ_k C(t, k)·T_k, a species with coefficients C(t, k), finite in each degree; its associated series are Σ_k C(t, k) times those of T_k. For t = n ∈ N this is G⟨n⟩ (Theorem 1).

**Theorem 2.** *Independently proved.* In the cycle index series, with coefficients in Q[s, t] fixed by every Adams substitution,

Z_{G⟨s⟩} ∘ Z_{G⟨t⟩} = Z_{G⟨s+t⟩},

and likewise for the generating and type series.

*Proof.* For s, t ∈ N, associativity gives G⟨s⟩∘G⟨t⟩ ≅ G⟨s+t⟩, so the cycle indices agree (Thm 2.15, p. 39). Fix a monomial of weighted degree m. On either side its coefficient is a polynomial in s and t: only T_k with k < m contribute, and plethysm with Adams substitutions that fix s, t is polynomial in the coefficients. Two polynomials that agree on N × N are equal. The generating and type series are specialisations of the cycle index (Thm 2.15). ∎

**Consequences.** *Independently proved, from Theorem 2 with G⟨0⟩ = X and G⟨1⟩ = G.*

- **Inverse.** G⟨−1⟩ = Σ_k (−1)^k T_k satisfies Z_G∘Z_{G⟨−1⟩} = Z_{G⟨−1⟩}∘Z_G = x₁. This expresses the substitutional inverse of G as an alternating sum of genuine species whose positive and negative parts are towers with even and odd numbers of levels.
- **Roots.** G⟨1/q⟩ is a q-th root of G under substitution. Its coefficients are rational. For G = E₊, |G⟨1/2⟩[m]| = 1, 1/2, 1/8, 0, 1/32, −7/128 for m = 1, …, 6 (*computational evidence*), so fractional iterates are virtual species with rational, sign-changing coefficients.
- **Uniqueness.** *Independently proved.* G⟨t⟩ is the only family whose series coefficients are polynomial in t and that agrees with the iterates at t ∈ N.

*Computational evidence.* For all four G₊, through weighted degree 6: Z_{G⟨n⟩} by iterated plethysm of Z_G equals Σ_k C(n, k) Z_{T_k} for n ≤ 4. The finite differences of iterated plethysm equal the brute-force Z_{T_k} wherever brute force reaches (degree ≤ 5, ≤ 4 for L_{≥2}) and have positive coefficients. G⟨−1⟩ is a two-sided inverse. The flow law holds at (s, t) = (1/2, 1/2), (1/3, −2/5), (2, −3/2), (−1, −1). For G = E₊, G⟨−1⟩ agrees with the independently known Σ_k μ(k)/k·log(1 + x_k) (witness §2).

## 3. The generator

**Definition.** λ(G) := ∂_t G⟨t⟩|_{t=0} = Σ_{k≥1} ((−1)^{k−1}/k)·T_k, since ∂_t C(t, k)|_{t=0} = (−1)^{k−1}/k. It is a virtual species with rational coefficients, finite in each degree. Since T_1 = G₊ and T_k starts in degree k + 1, λ(G) has contact of order 2 with G₊.

**Theorem 3 (forward and backward equations).** *Independently proved.* With Λ = Z_{λ(G)},

∂_t Z_{G⟨t⟩} = Λ ∘ Z_{G⟨t⟩} = Σ_{c≥1} (∂Z_{G⟨t⟩}/∂x_c) · (Λ)_c,

and at t = 1 the cycle-index Julia equation Λ∘Z_G = Σ_c (∂Z_G/∂x_c)·(Λ)_c.

*Proof.* Differentiate Theorem 2 at s = 0 and at t = 0. Plethysm is linear in its outer argument, so ∂_s at s = 0 gives Λ∘Z_{G⟨t⟩}. Because the Adams substitutions fix t, (Z_{G⟨t⟩})_c = x_c + t(Λ)_c + O(t²), so ∂_t at t = 0 gives Σ_c ∂_{x_c}Z_{G⟨s⟩}·(Λ)_c. Both equal the derivative of Z_{G⟨u⟩} in u. ∎

- **Labelled form.** *Independently proved.* Setting x₁ = x and x_c = 0 for c ≥ 2 kills (Λ)_c for c ≥ 2, leaving λ(G(x)) = G′(x)·λ(x) for the generating series.
- **Sharpness.** *Computational evidence.* The single-term species form Λ∘Z_G = Z_{G′}·Λ fails in the cycle index for G₊ = E_{≥2} and G₊ = E₂. It holds for L_{≥2} and X², whose cycle indices involve only x₁. So in general the cycle-index generator is not a "vector field" in the species derivative alone: the Adams terms (Λ)_c, c ≥ 2, carry the symmetric part (witness §3).
- **Lists.** *Independently proved* (with §5). λ(L₊) = X²: every T_k-structure is asymmetric, |T_k[m + 1]| = (m + 1)!·k!·S(m, k) (Stirling numbers of the second kind), and Σ_k (−1)^{k−1}/k·k!·S(m, k) = ∂_t t^m|_{t=0} = δ_{m,1}, using t^m = Σ_k C(t, k) k! S(m, k). An asymmetric virtual species is determined by its generating series, so λ(L₊) = X² holds as virtual species, matching the flow x/(1 − tx).
- **Sets.** *Independently proved* (by hand enumeration of T_k in degrees ≤ 3). λ(E₊) = E₂ + E₃ − ½·X·E₂ + (degree ≥ 4). In degree 3, T_1 = E₃ and T_2 = X·E₂ (a cherry at level 1 under a root at level 2). *Computational evidence:* this matches the cycle index, and through degree 6 the labelled generator is x²/2 − x³/12 + x⁴/48 − x⁵/180 + 11x⁶/8640. That generator agrees with an independent recursive solution of λ(eˣ − 1) = eˣ·λ(x). Its type series is x² + x³/2 + x⁴/6 + x⁵/4 + x⁶/30 (witness §3).

## 4. t is a multiplicity, not a weight

*Source-stated.* In plethysm of weighted species, the weights of the inner species are raised to the c-th power in the c-th Adams term (`bll-2013` Def. 3.9, p. 79; Prop. 3.11 e′, p. 80).

*Independently proved.* The coefficients C(t, k) of G⟨t⟩ must be fixed by the Adams substitutions (Theorem 2 used this). Reading them as weights is wrong already at integer t, because a structure of weight 2 is not two structures under plethysm. E₂(X + X) has cycle index 2x₁² + x₂, but E₂ of X with weight 2 has 2x₁² + 2x₂: the weighted rule gives 2² = 4 to the pair of points swapped in a 2-cycle, where the genuine count is 2. So the natural home of the flow is species with coefficients in the binomial ring Q[t], where t behaves like the number of colours in nX (as in Exercise 2.27), not R-weighted species with t ∈ R.

*Computational evidence.* For G = X + E₂, the weighted-plethysm reading of G∘G⟨t⟩ differs from Z_{G⟨t+1⟩} at t = 2 and t = 3 (witness §4).

## 5. Exercise 2.27 bijectively

*Source-stated.* For G = L₊ the iterates satisfy G⟨n⟩ = X·L(nX) (`bll-2013` Exercise 2.27, p. 66). The statement is the source's; the proof below is not.

*Independently proved.* An (L₊)⟨n⟩-structure is, by Theorem 1, an L_{≥2}-hierarchy levelled in [n]: nested lists. **Flatten** it to the linear order u₁ < ⋯ < u_m obtained by reading the leaves left to right. **Colour** each u_{i+1} by the level of the lowest internal node separating u_i from u_{i+1}, a value in [n]. The result is an X·L(nX)-structure: a first point, then a list of points coloured in [n].

- **Inverse.** At the top level n, cut the sequence before every point of colour n. If there are no such points, level n is trivial (the X summand). Otherwise the pieces are the children of a level-n node. Recurse into each piece with levels < n.
- **Inverse checks.** Cut points at level j are exactly the separations whose lowest separating node has level j. Strictness makes the recursion within a piece see only colours < j.
- **Naturality.** Relabelling commutes with flattening and leaves colours unchanged.
- **Newton decomposition.** T_k corresponds to colourings that use every colour of [k], giving the count in §3.

*Computational evidence.* The bijection, its inverse and naturality under all of S_m, for n ≤ 3 and m ≤ 4, with |X·L(nX)[m]| = m!·n^{m−1} (witness §5).

## 6. Failure conditions

- **|G[{u}]| ≠ 1.** *Independently proved.* If G has c ≠ 1 structures on a singleton, then |G⟨n⟩[1]| = cⁿ. For c ≥ 2 this is exponential. For c = 0 it is the sequence 1, 0, 0, …. Neither is a polynomial in n, so no polynomial continuation, finite-difference positivity or generator in the sense above exists. The hypothesis is necessary in degree 1 and sufficient in all degrees (Theorem 1).
- **G[∅] ≠ ∅.** *Source-stated.* Substitution into G is undefined (Def. 2.14, p. 37), so no iterates exist.
- **Weights.** See §4.
- **Generator as a species derivative.** See §3, sharpness.

*Computational evidence.* For G = E₊, the n-th differences of |G⟨n⟩[m]| vanish in degree m − 1 for m ≤ 5. The values 1; 0, 1, 2; 0, 1, 5, 12; 0, 1, 15, 60, 154; 0, 1, 52, 358, 1304, 3455 (n = 0, …, m) are printed by witness §6.

## 7. Open

- *Unknown.* Whether the type series of λ(E₊) has positive coefficients in all degrees (positive through degree 6 here).
- *Unknown.* Whether λ(G) admits a positive combinatorial description, for example via a sign-reversing involution on Σ (−1)^{k−1}/k·T_k, beyond the asymmetric case.
- *Unknown.* The relation of λ(G) to the logarithm and derivative of species in `bll-1998`, which this participant could not read.
- *Unknown.* Which G have a genuine species as half-iterate. *Independently proved:* the degree-2 part of G⟨1/2⟩ is ½ times that of G₊ (only T_1 reaches degree 2). So G⟨1/2⟩ is not genuine unless the degree-2 part of G₊ is twice a species. For E₊ and L₊ it is not genuine. For E₊ a coefficient is also negative in degree 6 (*computational evidence*).
