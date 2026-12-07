# Species fixed by differentiation

- **id:** `derivative-fixed-points`
- **kind:** law (a classification with a completeness proof, its multisort and weighted forms, a cycle-index characterisation, and a consequence for the exponential intertwiner)
- **notation:** F′ is the derivative, F′[U] = F[U + {∗}], F′[σ] = F[σ + id_∗] (`bll-2013` Definition 2.22, p. 43); F^{(k)} the k-th derivative; ∂/∂X the partial derivative of a species in several sorts (`bll-2013` §3.2, Ex. 3.21, p. 106). G_n is the degree-n part of G, an S_n-set. For a residue r mod k, F_{≡r} = Σ_{n ≡ r (mod k)} F_n. E is the species of sets, E_n its degree-n part. sgn is the sign of a permutation. **Ω**, the species of *signed orientations*, is defined in §1. "Restriction" of an S_{n+k}-set to S_n is along σ ↦ σ + id on the k extra points.
- **standing:** mixed, marked on each assertion. **Second reading** (2026-12-07, a different participant; [log](../../research/structural-operations/derivative-fixed-points-second-reading/log.md)): every locator, theorem and proof re-derived and agreed. One false count corrected (§1: the natural isomorphisms Ω′ ≅ Ω are not two but a torsor under ∏_n C₂) and two wordings tightened (§1, inverse of φ; §6, Ω gives 2e^h). Two unknowns settled by the second reader: the multisort cycle-index analogue is false (§4, counterexample) and the virtual solutions are classified (§9).
- **statement:** (1) Ω[U] is a two-element set for every finite U, including ∅, on which σ acts by its sign; Ω′ ≅ Ω by appending ∗ last. (2) **G′ ≅ G iff G ≅ aE + bΩ** for unique a, b ≥ 0. More generally G^{(k)} ≅ G iff G ≅ Σ_{r mod k} (a_r E_{≡r} + b_r Ω_{≡r}). (3) For species, the series condition already suffices: ∂Z_G/∂x₁ = Z_G iff G′ ≅ G, although many series satisfy the differential equation, and the exponential generating series alone does not suffice. (4) In several sorts, ∂G/∂X ≅ G iff G ≅ Θ(T), for a species T in the other sorts with a natural involution, where Θ(T)[U; V] = (Ω[U] × T[V])/C₂. The solutions are not all of the form E(X)·A(Y) + Ω(X)·B(Y): Ω(X + Y) is one that is not. (5) Weighted: G ≅ Σ_w (a_w E + b_w Ω) with structures of weight w. (6) The regrouping (G(H)·F)′ ≅ G(H)·(F′ + H′·F), for all F and all H with H(0) = 0, holds exactly when G ≅ aE + bΩ. This settles the unknown of [derivative-exercises](derivative-exercises.md) §6: Ω is a species other than a multiple of E with Ω′ ≅ Ω.
- **hypotheses:** species of structures (finite sets and bijections, F[U] finite). No hypothesis on G[∅]. Substitution G(H) needs H[∅] = ∅ (`bll-2013` Definition 2.14, p. 37).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text, not image-checked: Definition 2.14 (p. 37), Definition 2.22 (p. 43), Exercise 2.36 (p. 68), §3.2 and Exercise 3.21 (pp. 84–88, 106). The question itself comes from [derivative-exercises](derivative-exercises.md) §6 and §9, not from the source. Neither the species Ω nor any statement below is located in `bll-2013`. `bll-1998` was not consulted: whether it treats this question is *unknown*. One standard fact of group theory is used: for N ≥ 5 the normal subgroups of S_N are 1, A_N and S_N.
- **dependencies:** [derivative-as-restriction](derivative-as-restriction.md) §1 (a species is, degree by degree, an S_n-set; the derivative is restriction to S_{n−1}); [derivative-exercises](derivative-exercises.md) §6 (the regrouping and the open question); [multisort-species](multisort-species.md) (two-sort species and partial derivatives); [cartesian-product](cartesian-product.md) (marks; the cycle index is not a complete invariant from degree 3); finite checks in [witness.py](../../research/structural-operations/derivative-fixed-points/witness.py) (76 255 checks, 0 failures) and the independent second-reading [witness.py](../../research/structural-operations/derivative-fixed-points-second-reading/witness.py) (10 892 checks, 0 failures).

## 1. The species Ω of signed orientations

*Independently proved.* For a finite set U with n elements, let S_n act on Bij([n], U) × {+1, −1} by π·(f, ε) = (f∘π⁻¹, sgn(π)·ε), and let Ω[U] be the set of orbits. Transport along a bijection σ : U → V is [f, ε] ↦ [σ∘f, ε]. This is well defined because σ acts on the left and π on the right. It is functorial because composing on the left is.

- **Two structures on every set.** S_n acts freely on Bij([n], U), so each orbit has n! elements. There are 2·n! pairs, hence two orbits, including n = 0 (the empty bijection with ε = ±1) and n = 1.
- **The action is the sign.** For σ ∈ S(U) and any f, σ∘f = f∘(f⁻¹σf), so σ·[f, ε] = [f, sgn(f⁻¹σf)·ε] = [f, sgn(σ)·ε]. So in degree n ≥ 2, Ω_n is the transitive S_n-set S_n/A_n, that is X^n/A_n. In degrees 0 and 1, Ω_n = 2E_n.
- **Interpretation.** Ω[U] is the set of orientations of the real vector space ℝ^U, with the usual convention that the zero space has two orientations, and permutation matrices act by their determinant.
- **Series.** fix Ω[σ] = 2 if σ is even and 0 if odd. Hence Z_Ω = exp(Σ_{k≥1} x_k/k) + exp(Σ_{k≥1} (−1)^{k−1} x_k/k) = Z_E + Σ_n (1/n!) Σ_{σ∈S_n} sgn(σ) x^σ. The generating series is Ω(x) = 2e^x and the type series is Ω̃(x) = 1/(1 − x) + 1 + x: two types in degrees 0 and 1, one from degree 2 on.

*Computational evidence.* Functoriality on all pairs of permutations of [n], n ≤ 5, and along composable bijections between three distinct label sets, n ≤ 4. The orbit definition and the count of two structures, n ≤ 5. Z_Ω against brute-force fixed-point counts, degree ≤ 7. Number of types, degree ≤ 6. (witness §1)

### The derivative of Ω

*Independently proved.* φ_U : Ω[U] → Ω[U + {∗}], [f, ε] ↦ [f ⊕ ∗, ε], where f ⊕ ∗ : [n + 1] → U + {∗} extends f by n + 1 ↦ ∗.

- **Well defined.** For π ∈ S_n, (f∘π⁻¹) ⊕ ∗ = (f ⊕ ∗)∘(π + id)⁻¹ and sgn(π + id) = sgn(π).
- **Inverse.** Every g : [n + 1] → U + {∗} is (f ⊕ ∗)∘π for some π ∈ S_{n+1} moving the position of ∗ to n + 1 and a bijection f : [n] → U determined by π (π itself is not unique); send [g, ε] to [f, sgn(π)·ε], which does not depend on the choice of π by the orbit relation. Both composites are identities by the orbit relation.
- **Naturality.** (σ + id_∗)∘(f ⊕ ∗) = (σ∘f) ⊕ ∗, so φ_V ∘ Ω[σ] = Ω′[σ] ∘ φ_U for every bijection σ : U → V.
- **Boundary.** U = ∅: φ sends [∅, ε] to the orientation of the singleton {∗} with sign ε.
- **Higher derivatives.** Appending ∗₁, …, ∗_k in a fixed order gives Ω ≅ Ω^{(k)} by the same argument. Appending ∗ first instead of last is also a natural isomorphism. It differs from φ by the sign (−1)^n. These are two of many: a natural transformation of species is a family of equivariant maps, one per degree, with no condition linking degrees, and each Ω_n has exactly two S_n-automorphisms (identity and negation). So Aut(Ω) ≅ ∏_{n≥0} C₂ and the natural isomorphisms Ω′ ≅ Ω form a torsor under it, uncountably many. (The first reading said "two natural isomorphisms"; corrected at the second reading. *Computational evidence:* exactly two S_n-equivariant bijections Ω′_n → Ω_n for n ≤ 5; second-reading witness §2.)

E′ ≅ E by the unique map E[U] → E[U + {∗}], so (aE + bΩ)′ ≅ aE + bΩ for all a, b.

*Computational evidence.* φ bijective with both inverse composites, n ≤ 5. Naturality for every bijection from [n] onto three label sets, n ≤ 5. The k-fold map is natural, k ≤ 3, n ≤ 4. A negative control that flips the sign when the least label is odd fails naturality, as it must. (witness §2)

## 2. Classification of G′ ≅ G and G^{(k)} ≅ G

**Lemma A (small index).** *Standard, with proof.* Let N ≥ 5 and let H ≤ S_N have index m < N. Then H = S_N or H = A_N. *Proof.* The action on the m cosets of H is a homomorphism ρ : S_N → S_m with ker ρ ⊆ H. ker ρ is normal, so it is 1, A_N or S_N. It is not 1, because |S_N| = N! > m! ≥ |ρ(S_N)|. So A_N ⊆ ker ρ ⊆ H. *Computational evidence:* every homomorphism S_N → S_m enumerated through the Coxeter presentation has image of order at most 2, for (N, m) with N = 5, m ≤ 4; N = 6, m ≤ 5; N = 7, m ≤ 4 (2, 10 and 26 homomorphisms at (5, 2), (5, 4) and (6, 5)). As a control, S₄ → S₄ admits an isomorphism. (witness §3)

**Theorem 1.** *Independently proved.* Let k ≥ 1. A species G satisfies G^{(k)} ≅ G if and only if

G ≅ Σ_{r=0}^{k−1} (a_r E_{≡r} + b_r Ω_{≡r})

for non-negative integers a_r, b_r, and these are unique. For k = 1: G′ ≅ G iff G ≅ aE + bΩ.

- **Sufficiency.** E_{≡r}^{(k)} = E_{≡r}, because E_{n}^{(k)} ≅ E_{n−k}. Likewise Ω_{≡r}^{(k)} ≅ Ω_{≡r} by the k-fold map of §1, which preserves degree residues.
- **Restriction.** G^{(k)} ≅ G says that, for every n, the S_n-set G_n is isomorphic to the restriction of G_{n+k} to S_n ([derivative-as-restriction](derivative-as-restriction.md) §1). By induction G_n is isomorphic to the restriction of G_{n+jk}, for every j ≥ 0.
- **Bounded size.** In particular |G_{n+k}| = |G_n|, so |G_n| ≤ M := max_{r<k} |G_r| for all n.
- **Large degrees.** Fix N ≥ max(5, M + 1). Every orbit of G_N has size at most M < N, so by Lemma A its stabiliser is S_N or A_N. The orbit is therefore E_N or Ω_N, and G_N ≅ α_N E_N + β_N Ω_N, and likewise for every larger degree.
- **Constancy.** E_{n+k} restricts to E_n and Ω_{n+k} to Ω_n (the sign of σ + id is the sign of σ). For n ≥ 2, E_n and Ω_n are non-isomorphic transitive S_n-sets, so the decomposition into them is unique. Hence α_n = α_{n+k} and β_n = β_{n+k} for n ≥ N. Call the common values along the residue class of r: a_r and b_r.
- **Low degrees.** For n < N with n ≡ r, choose j with n + jk ≥ N. Then G_n is isomorphic to the restriction of a_r E_{n+jk} + b_r Ω_{n+jk}, which is a_r E_n + b_r Ω_n.
- **Assembly.** A family of S_n-equivariant bijections G_n ≅ (a_r E + b_r Ω)_n, one for each n, determines an isomorphism of species, by transport along the bijections U ≅ [n] ([derivative-as-restriction](derivative-as-restriction.md) §1). The isomorphism is not canonical. Each degree-n bijection is chosen.
- **Uniqueness.** a_r and b_r are read off any degree n ≡ r with n ≥ 2, as the multiplicities of E_n and Ω_n.

*Observation.* The proof determines G from its large-degree parts by restriction, so there are no "exotic" low-degree solutions. Ω_0 = 2·1 and Ω_1 = 2X, so G(0) = a_0 + 2b_0 in the k = 1 case. The constant term does not separate a from b; the degree-2 part does.

## 3. The cycle-index equation already forces it

**Lemma C.** *Independently proved.* If an S_n-set A has the cycle index of aE_n + bΩ_n, then A ≅ aE_n + bΩ_n. *Proof.* The cycle index gives fix_A(σ) = a + 2b = |A| for every even σ, so A_n fixes every point. Every stabiliser therefore contains A_n, and every orbit is E_n or Ω_n. For n ≥ 2 the number of E_n orbits is fix_A of a transposition, which is a. For n ≤ 1 both sides are a + 2b trivial points.

**Theorem 2.** *Independently proved.* For a species G and k ≥ 1, the following are equivalent: (i) G^{(k)} ≅ G; (ii) Z_{G^{(k)}} = Z_G, that is ∂^k Z_G/∂x₁^k = Z_G; (iii) G has the form of Theorem 1.

- (i) ⇒ (ii) holds always. (iii) ⇒ (i) is Theorem 1.
- (ii) ⇒ (iii). Z_{F′} = ∂Z_F/∂x₁ ([derivative-exercises](derivative-exercises.md) §2), and the degree-n part of Z_{G^{(k)}} is the cycle index of the restriction of G_{n+k}. Comparing coefficients of x₁^n gives |G_{n+k}| = |G_n|, so sizes are bounded. The large-degree step of Theorem 1 then uses sizes only, giving G_N ≅ α_N E_N + β_N Ω_N for N large. Equality of the cycle indices of G_N and of the restriction of G_{N+k} forces α and β to be constant along residues, because Z_{E_N} and Z_{Ω_N} are linearly independent for N ≥ 2. For lower n, Z_{G_n} equals the cycle index of a_r E_n + b_r Ω_n, so Lemma C gives the isomorphism.

*Why this is not automatic.* As series, ∂Z/∂x₁ = Z has the solutions e^{x₁}·Φ(x₂, x₃, …) for every Φ. Species realise only the two-parameter cone a·Z_E + b·Z_Ω. The cycle index is not a complete invariant in general: among S₄-sets of size at most 12 there are 32 pairs with equal cycle index that are not isomorphic, for instance 2·X⁴/D₄ + X⁴/A₄ and X⁴/V₄ + 2E₄, with V₄ the normal Klein group. Lemma C says that the particular sets aE_n + bΩ_n have no such twin. *Computational evidence:* no S₄-set of size at most 8 shares the cycle index of aE₄ + bΩ₄ without being isomorphic to it. Lemma C's mechanism checked on the 11 transitive S₄-sets. The 32 twin pairs, as a control that the search can find twins. (witness §6)

*Independently proved.* The generating series is not enough. Any species with |G_n| = 2 for all n has G(x) = 2e^x, and each G_n with n ≥ 2 may independently be 2E_n or Ω_n, because A_n is the only subgroup of index 2. For example, 2E_{≡0} + Ω_{≡1} (residues mod 2) has G(x) = 2e^x, but G′ ≅ 2E_{≡1} + Ω_{≡0} ≇ G. So ∂_x G(x) = G(x) does not imply G′ ≅ G. The type series separates this example, since G̃ counts 2 types in degree 2 and G̃′ one.

## 4. Several sorts: ∂G/∂X ≅ G

Let Y = (Y₁, …, Y_s) be further sorts, s ≥ 0, and let T be a species in Y with a natural involution ι, meaning ι_V : T[V] → T[V] with ι² = id and ι T[τ] = T[τ] ι. Define

Θ(T)[U; V] = (Ω[U] × T[V]) / C₂,

where C₂ acts by (o, t) ↦ (−o, ι t), and transport is componentwise. *Independently proved.* This is well defined because ι commutes with transport and negation of the orientation commutes with Ω[σ]. |Θ(T)[U; V]| = |T[V]|, since the action of C₂ is free. Choosing the + orientation of U as representative, (σ, τ) acts on T[V] by t ↦ ι^{[σ odd]} T[τ] t.

**Theorem 3.** *Independently proved.* Let G = G(X; Y) and k ≥ 1. Then ∂^k G/∂X^k ≅ G iff G ≅ Σ_{r mod k} Θ(T_r)_{≡r}, where Θ(T)_{≡r} keeps the X-degrees n ≡ r. The species-with-involution (T_r, ι_r) are unique up to isomorphism. For k = 1: ∂G/∂X ≅ G iff G ≅ Θ(T).

- **Sufficiency.** [o, t] ↦ [o ⊕ ∗, t], with the map φ of §1 on the orientation, is natural in (σ, τ) and well defined because φ commutes with negation.
- **Necessity.** Fix the Y-sizes m. The S_n × S_m-sets G_{n,m} have constant size along X-degree residues, as in Theorem 1. For n ≥ max(5, |G_{n,m}| + 1), let H be the stabiliser of a point. Then H ∩ (S_n × 1) has index at most |S_n × S_m : H| < n in S_n. So by Lemma A it contains A_n × 1. Hence the S_n × S_m-set is inflated along sgn × id from a C₂ × S_m-set, that is, from a set T_{r,m} with an S_m-action and a commuting involution, the image of an odd σ. Restriction from S_{n+k} to S_n commutes with this inflation, so T_{r,m} is constant along residues. Inflation along a surjective homomorphism is injective on isomorphism classes, so T_{r,m} is unique. The family (T_{r,m})_m is a species in Y with a natural involution, and lower X-degrees follow by restriction, as in Theorem 1.
- **Recovery of the single-sort case.** With no Y, T is a finite set with an involution, a fixed points and b two-element orbits. A fixed point contributes E and a free orbit contributes Ω, which recovers Theorem 1.
- **Familiar solutions.** ι = id gives Θ(A) ≅ E(X)·A(Y). T = 2B with the swap gives Ω(X)·B(Y). T = Ω(Y) with negation gives Ω(X + Y), the orientations of ℝ^{U+V}. The sign of (σ, τ) acting on U + V is sgn σ · sgn τ, which is the action on Θ(Ω(Y)).
- **Not every solution splits.** Ω(X + Y) is not isomorphic to any E(X)·A(Y) + Ω(X)·B(Y). In bidegree (2, 2), Ω(X + Y) has no point fixed by ((1 2), id) and two fixed by ((1 2), (1 2)). In E(X)·A(Y) + Ω(X)·B(Y), the fixed points of ((1 2), id) number |A[2]|, so that would force A[2] = ∅. The Ω(X)·B(Y) part has no point fixed by any ((1 2), τ), because the orientation changes sign. This would leave zero points fixed by ((1 2), (1 2)), not two. So the involution of T carries information that a sum decomposition cannot.

*Computational evidence.* Functoriality of Θ and naturality of ∂Θ/∂X ≅ Θ, for T = Ω(Y) with negation and T = 2L(Y) with the swap, n, m ≤ 3. Θ(Ω(Y), −) agrees with the joint sign, n, m ≤ 3. The fixed-point counts (0, 2) in bidegree (2, 2). (witness §4)

**Proposition 3′ (the multisort analogue of Theorem 2 is false).** *Independently proved at the second reading.* There is a two-sort species G(X; Y) with ∂Z_G/∂x₁ = Z_G (multisort cycle index) but ∂G/∂X ≇ G. Namely, with Y-degree 2 only,

G = [Ω(X)·L₂(Y) + 2E(X)·E₂(Y)]_{X-even} + [E(X)·L₂(Y) + Ω(X)·E₂(Y) + Ω(X + Y)]_{X-odd, Y-degree 2},

where L₂ is the species of linear orders restricted to 2-sets, E₂ of 2-sets, and the subscripts keep the stated parities of the X-degree.

- **Why Lemma C fails here.** For n ≥ 2 every summand is inflated along sgn × id : S_n × S₂ → C₂ × S₂ = V, the Klein group ⟨ι, τ⟩ (ι the image of an odd σ). The inflations of V/1, V/V, V/⟨ι⟩, V/⟨τ⟩, V/⟨ιτ⟩ are Ω(X)L₂(Y), E(X)E₂(Y), E(X)L₂(Y), Ω(X)E₂(Y) and Ω(X + Y) in bidegree (n, 2), by their stabilisers: A_n × 1, everything, S_n × 1, A_n × S₂, and {(σ, τ) : sgn σ = sgn τ}. So the even part inflates P = V/1 + 2·V/V and the odd part Q = V/⟨ι⟩ + V/⟨τ⟩ + V/⟨ιτ⟩.
- **Same cycle index.** P and Q both have 6 points, and each involution of V fixes 2 points of each. Restriction from S_{n+1} × S₂ to S_n × S₂ commutes with inflation for n ≥ 2, so the degree-(n, 2) parts of G and of ∂G/∂X are inflations of P and Q in some order, with the same fixed-point counts for every (σ, τ). In X-degrees 0 and 1 both formulas give 2L₂(Y) + 2E₂(Y), and so does the restriction of either part. Hence Z_{∂G/∂X} = Z_G.
- **Not isomorphic.** Inflation along a surjection is injective on isomorphism classes and P ≇ Q (P has a free orbit, Q none). So the bidegree-(n, 2) parts of ∂G/∂X and G differ for every n ≥ 2.

The general reason: the single-sort proof needs the large-degree parts to be sums of E_n and Ω_n, which have no cycle-index twins (Lemma C). In several sorts they are inflations of C₂ × S_m-sets, and C₂ × S_m is not cyclic for m ≥ 2, so twins exist. The analogue does hold where the Y-degrees m ≤ 1 (then C₂ × S_m is cyclic and Lemma C's argument goes through); that remark is *independently proved* only in outline. *Computational evidence:* functoriality, equal bivariate fixed-point counts per pair of cycle types, and non-isomorphism through stabiliser patterns modulo A_n, for X-degree n ≤ 5, with a negative control. (second-reading witness §4)

## 5. Weighted species

*Independently proved.* Let G be weighted with weights in a commutative ring, with transport preserving weights, and take the derivative to keep the weight of the structure on U + {∗} (the convention adopted here; its source locator is *unknown*). A weight-preserving G′ ≅ G restricts to each weight fibre G^{(w)} := {s : w(s) = w}, which is a subspecies. Each fibre therefore satisfies Theorem 1, and G ≅ Σ_w (a_w E + b_w Ω)·w, meaning the structures of that summand all have weight w. The sizes |G_n| are constant, so only finitely many w occur. The inventory is |G[U]|_w = Σ_w (a_w + 2b_w)·w, independent of U. Fibres are taken over the weight value, not over a monomial decomposition, so no hypothesis on the ring is needed.

## 6. The exponential intertwiner and its converse

[derivative-exercises](derivative-exercises.md) §6 proves (E(H)·F)′ ≅ E(H)·(F′ + H′·F) (`bll-2013` Ex. 2.36, p. 68, with the omitted hypothesis H(0) = 0). It notes that the general rule (G(H)·F)′ ≅ G′(H)·H′·F + G(H)·F′ regroups in this way once G′ ≅ G.

**Theorem 4.** *Independently proved.* The following are equivalent for a species G: (i) (G(H)·F)′ ≅ G(H)·(F′ + H′·F) for every F and every H with H(0) = 0; (ii) G′ ≅ G; (iii) G ≅ aE + bΩ.

- (ii) ⇒ (i): the Leibniz and chain rules give (G(H)·F)′ ≅ G′(H)·H′·F + G(H)·F′, and G′(H) ≅ G(H) because substitution respects isomorphism in its outer argument.
- (i) ⇒ (ii): take F = 1 and H = X.
- (ii) ⇔ (iii) is Theorem 1.

*Explicit map for Ω.* An (Ω(H)·F)-structure on U + {∗} is a partition of a subset of U + {∗} into H-blocks, an orientation of the set of blocks, and an F-structure on the rest. If ∗ is in the F-part, keep everything. If ∗ is in a block B₀, use the inverse of φ (§1) on the block set: reorder so that B₀ is last, correcting the sign, and drop B₀. The result is an orientation of the remaining blocks, together with B₀ ∖ {∗} carrying an H′-structure and the F-structure. *Computational evidence:* injective, with inverse, and natural, for H ∈ {E₊, X + X²} and F ∈ {E, L}, n ≤ 4 (naturality n ≤ 3). (witness §5)

So the operator identity behind Ex. 2.36 has exactly a two-parameter family of combinatorial lifts. Taking generating series, E gives e^{h} and Ω gives 2e^{h}, because Ω(x) = 2e^x. Only the cycle index, or the degree-2 part, sees the difference.

## 7. G′ ≅ m·G: what is known

- **Necessary.** *Independently proved.* |G_n| = m^n |G_0|, and the restriction of G_{n+1} is m copies of G_n.
- **Products and sums.** *Independently proved.* If G₁′ ≅ aG₁ and G₂′ ≅ bG₂, then (G₁·G₂)′ ≅ (a + b)G₁G₂ (Leibniz), and solutions for the same m are closed under sums. Since E′ ≅ E and Ω′ ≅ Ω, every product E^i·Ω^j with i + j = m is a solution, and so is G(mX) for G ∈ {E, Ω}, by the chain rule. In general, for an m-sort species G fixed by every ∂/∂X_i (Theorem 3 in each sort), the diagonal G(X, …, X) satisfies G′ ≅ mG.
- *Unknown.* Whether every solution of G′ ≅ mG, m ≥ 2, arises as such a diagonal. Lemma A no longer applies, because the sizes grow exponentially.

## 8. Unknowns

- *Settled at the second reading (negatively).* The multisort cycle-index analogue: Proposition 3′ (§4).
- *Unknown.* The classification of G′ ≅ mG for m ≥ 2 (§7).
- *Unknown.* Whether `bll-1998` mentions Ω or this classification.
- *Settled at the second reading.* Virtual species: G′ = G has many virtual solutions other than aE + bΩ (§9).

## 9. Virtual solutions

*Independently proved at the second reading.* Work in the ring of virtual species: formal differences of species, degree by degree the Burnside ring B(S_n) of S_n-sets. `bll-2013` does not define it (it cites Yeh's calculus of virtual species, reference [334], p. 130, bibliographically only); the derivative, sum, product and the Leibniz rule extend additively.

- **E is invertible.** E = 1 + E₊ with E₊ having no constant term, so E^{−1} = Σ_{k≥0} (−1)^k E₊^k is a finite sum in each degree. From E′ = E and Leibniz, (E^{−1})′ = −E^{−1}.
- **Reduction.** For a virtual species G put K = E^{−1}·G. Then G′ = E·(K + K′), so G′ = G iff K′ = 0. Hence *the virtual solutions of G′ = G are exactly E·K with K′ = 0*, and K′ = 0 means that each K_n lies in the kernel of restriction B(S_n) → B(S_{n−1}), with no condition linking degrees.
- **The kernel is large.** Ω₂ − 2E₂ is in the kernel in degree 2 (both restrict to 2X). Computed ranks of the kernel for n = 1, …, 5: 0, 1, 2, 7, 8 (that is, restriction is surjective after tensoring with ℚ and the kernel has rank c(n) − c(n − 1), with c(n) the number of conjugacy classes of subgroups of S_n: 1, 2, 4, 11, 19).
- **Example.** G = E·(Ω₂ − 2E₂) = E·Ω₂ − 2E·E₂ satisfies G′ = G. It is not aE + bΩ for any integers a, b: its degree-2 part Ω₂ − 2E₂ forces a = −2, b = 1, and in degree 3 its marks are (0, −2, 0, 0) on (1, C₂, C₃, S₃) while those of −2E₃ + Ω₃ are (0, −2, 0, −2).
- **Ω in this form.** Ω = E·(E^{−1}Ω), so E^{−1}Ω is a virtual species with zero derivative. Theorem 1 then says: E·K is an actual species iff K = a + b·E^{−1}Ω with a, b ≥ 0.

*Computational evidence.* G′ = G for G = E·Ω₂ − 2E·E₂ by marks over all conjugacy classes of subgroups of S_n, n ≤ 5; the difference from −2E + Ω in degree 3; the kernel ranks. (second-reading witness §5)
