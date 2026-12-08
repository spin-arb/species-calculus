# The Cartesian exponential: species of functions between structures

- **id:** `cartesian-exponential`
- **kind:** law (a structural operation not defined in either admitted source: construction, transport, the adjunction with the Cartesian product, exponent laws, examples, interactions, the three series and the obstructions they leave)
- **notation:** For species F and G, the **Cartesian exponential** G^F is the species with G^F[U] = the set of *all* functions φ : F[U] → G[U], and transport along σ : U → V by conjugation, G^F[σ] (φ) = G[σ] ∘ φ ∘ F[σ]⁻¹ : F[V] → G[V]. Write f_n = |F[n]|, f̃_n for the number of isomorphism types of F_n, fix F[σ] for the number of F-structures fixed by σ, and c_k(F[σ]) for the number of k-cycles of the permutation F[σ] of F[U] (bll-2013 writes (F[σ])_k). × is the Cartesian product (bll-2013 Def. 2.35, p. 51), □ functorial composition (Def. 2.40, p. 55), F′ the derivative, kE = E + ⋯ + E (k copies: k structures on every set, all fixed), E• the species of pointed sets (E•[U] ≅ U), ℘ subsets, ℘^[2] two-element subsets, End endofunctions, X² = L₂ the lists of length 2, E₂ the 2-sets, F_A the restriction of F to cardinalities in A ⊆ ℕ. Nat(F, G) is the set of natural transformations (families of equivariant maps F[n] → G[n]). "Cartesian exponential" and "subobject classifier" are names used here; their general-category sense is background vocabulary only, no source outside the admitted ones is evidence, and whether these results are published for species is *unknown*.
- **standing:** mixed, marked on each assertion. No second reader.
- **statement:** (1) **Construction.** G^F is a species, |G^F[n]| = g_n^{f_n} (with 0⁰ = 1), and G^F[∅] = G[∅]^{F[∅]}. (2) **Exponential.** Species are Cartesian closed: there is a bijection Nat(H × F, G) ≅ Nat(H, G^F), natural in F, G and H, given by currying, with natural evaluation G^F × F → G; E is terminal. The exponential is computed pointwise because every arrow of 𝔹 is invertible. (3) **Laws, with explicit natural maps.** G^E ≅ G; E^F ≅ E; G^0 ≅ E; G^{F+H} ≅ G^F × G^H; (G × K)^F ≅ G^F × K^F; (G^F)^H ≅ G^{F×H}; 0^F = E restricted to the degrees where F[n] = ∅. The ordinary product has no exponent law: (2E)^{E•·E•} has 4096 structures on a 3-set, (2E)^{E•}·(2E)^{E•} has 64. (4) **Examples.** End ≅ E•^{E•}; ℘ ≅ E·E ≅ (2E)^{E•}; E^k ≅ (kE)^{E•}; (kE)^F ≅ E^k □ F, so (2E)^F ≅ ℘ □ F and the species of simple graphs ℘ □ ℘^[2] of Example 2.41 is (2E)^{℘^[2]}. (5) **Other operations.** (G^F) □ H = (G □ H)^{F□H} and (G^F)′ = (G′)^{F′}, as species (same structures, same transport); G_A^{F_A} = (G^F)_A + E_{ℕ∖A}. (6) **Series.** fix G^F[σ] = Π_{k≥1} (fix G[σ^k])^{c_k(F[σ])}, with c_k(F[σ]) = (1/k)Σ_{d|k} μ(k/d) fix F[σ^d] (bll-2013 Prop. 2.42); hence Z_{G^F} is determined by Z_F and Z_G, the exponential series is Σ g_n^{f_n} xⁿ/n!, and the type series is determined by Z_F and Z_G but not by the type series of F and G. For End this gives the fixed-point count Π_k (Σ_{d|k} d σ_d)^{σ_k}. More generally the mark of G^F at K ≤ S_n is |Hom_K(F[n], G[n])|, so every section-closed marks invariant μ_𝒞 of mark-calculus is compatible with exponentiation: G^F is an eighth operation for that record's compatibility theorem, and the cycle-index statement is its cyclic case. (7) **Natural transformations and subspecies.** Nat(F, G) ≅ Π_n Fix_{S_n} G^F[n], and |Fix_K G^F[n]| = Π over K-orbits of F[n] of |Fix_{Stab_K(t)} G[n]| for every subgroup K ≤ S_n. 2E classifies subspecies: subspecies of F correspond to natural maps F → 2E, F_n has 2^{f̃_n} subspecies, and ℘ □ F ≅ (2E)^F is the power object. The cycle index does not count natural transformations: for the cycle-index twins A = X³ + 2E₃, B = 2X·E₂ + C₃ (Z_A = Z_B), |Nat(A, A)| = 32 and |Nat(B, A)| = 8, so A^A ≇ A^B although Z_{A^A} = Z_{A^B}.
- **hypotheses:** species of structures (finite sets and bijections, F[U] finite); no condition on F[∅] or G[∅]. Weighted, multisort and virtual species are not treated.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, re-fetched and verified 2026-12-08), read in extracted text (`pdftotext -layout`; printed page = PDF leaf − 4), for the definitions and species used, not for the operation: species and transport (Def. 1.1, p. 5); End with transport σ∘ψ∘σ⁻¹ (p. 10); the series (§1.2, pp. 13–20); Cartesian product (Def. 2.35, p. 51); functorial composition (Def. 2.40, p. 55), simple graphs G = ℘ □ ℘^[2] (Example 2.41, p. 55), ℘ = E·E and (2.27) (p. 56), the □-unit E• (p. 56), the cycle counts (G[σ])_k by Möbius inversion (Prop. 2.42, (2.28), p. 56). Neither `bll-2013` nor any library record defines G^F; a search of the 2013 text for "Hom", "adjoint", "terminal" and "functions from F" found nothing relevant. `bll-1998` is not accessible to this participant; whether it treats G^F is *unknown*.
- **dependencies:** [cartesian-product](cartesian-product.md) (×); [functorial-composition](functorial-composition.md) (□, ℘ □ F); [induced-cycle-arithmetic](induced-cycle-arithmetic.md) (cycle types of induced permutations); [derivative-as-restriction](derivative-as-restriction.md) §2 (the cycle-index twins A, B) and §1 (the derivative as restriction along U ↦ U + {∗}); [mark-calculus](mark-calculus.md) §0 and Corollary 2.2 (marks; section-closed classes; used in §§6–7); [compatible-invariants](compatible-invariants.md) (marks as the complete invariant). Distinct from [two-sort-function-species](two-sort-function-species.md), whose functions go between two sorts of *labels*; here they go between sets of *structures*. Evidence in [research/structural-operations/cartesian-exponential/](../../research/structural-operations/cartesian-exponential/) (`log.md`, `findings.tsv`, `witness.py`, `witness-output.txt`: 46 873 checks, 0 failures, about 6 s; both mutated fixed-point rules detected).

## 1. Construction and transport

*Independently proved.* For σ : U → V and φ : F[U] → G[U], G^F[σ] (φ) = G[σ] ∘ φ ∘ F[σ⁻¹] is a function F[V] → G[V]. For τ : V → W, G^F[τ] (G^F[σ] (φ)) = G[τ]G[σ] ∘ φ ∘ F[σ⁻¹]F[τ⁻¹] = G[τσ] ∘ φ ∘ F[(τσ)⁻¹] by functoriality of F and G, and G^F[id] = id. So G^F is a species. The definition uses σ⁻¹; it is available because 𝔹 has only bijections as arrows (Def. 1.1, p. 5), and §2 shows it is the reason the exponential is computed pointwise.

*Independently proved.* |G^F[U]| = |G[U]|^{|F[U]|}, with one (empty) function when F[U] = ∅ whatever G[U] is, and none when F[U] ≠ ∅ = G[U]. In particular G^F[∅] = G[∅]^{F[∅]}.

*Computational evidence.* For 24 pairs (G, F), among them (E•, E•), (2E, ℘^[2]), (2E, C), (2E, L), (C, E•), (A, A) and degenerate pairs with 0, 1, E, n ≤ 4 where the literal function set has at most 60 000 elements (the degrees covered are printed in witness-output.txt): cardinality, identity and functoriality on random pairs of permutations, closure (witness `sec1`, 18 096 checks).

## 2. The exponential for the Cartesian product

*Independently proved.* The Cartesian product F × G (Def. 2.35) is the categorical product in species: the projections are natural, and natural maps a : H → F, b : H → G pair to the unique natural map H → F × G, x ↦ (a(x), b(x)). E is terminal: on each U there is exactly one map F[U] → E[U] (E has one structure on each set), and the family is natural.

**Evaluation.** *Independently proved.* ev_U : G^F[U] × F[U] → G[U], (φ, t) ↦ φ(t), is natural: ev(G^F[σ]φ, F[σ]t) = G[σ]φ(F[σ⁻¹]F[σ]t) = G[σ]φ(t).

**Currying.** *Independently proved.* Let h : H × F → G be natural and define (λh)_U(x) = (t ↦ h_U(x, t)) ∈ G^F[U] for x ∈ H[U]. Then, for σ : U → V,

  (G^F[σ] (λh(x)))(t′) = G[σ] h(x, F[σ⁻¹]t′) = h(H[σ]x, t′) = (λh(H[σ]x))(t′),

using naturality of h on the pair (x, F[σ⁻¹]t′). So λh : H → G^F is natural. Conversely, for natural k : H → G^F, the map (x, t) ↦ k(x)(t) is ev ∘ (k × id), natural as a composite. The two constructions are mutually inverse (pointwise currying of functions), and λ commutes with precomposition by natural maps H′ → H, F′ → F and postcomposition by G → G′, because each is applied pointwise. So Nat(H × F, G) ≅ Nat(H, G^F) naturally: species are Cartesian closed.

**Why pointwise.** In presheaves on a category with non-invertible arrows the exponential is not computed objectwise; here every arrow is invertible, so a function F[U] → G[U] can be transported to F[V] → G[V] by conjugation, and the objectwise function sets already form a species. This is the only point where the groupoid nature of 𝔹 is used.

*Computational evidence.* For nine triples (H, F, G) (among them (E•, E•, 2E), (2E, E•, E•), (C, E•, 2E), (A, 2E, E•), (L, E•, 2E)) and n ≤ 3: the number of S_n-equivariant maps H × F → G equals that of H → G^F, both counted by explicit orbit representatives; every equivariant h curries to an equivariant map that uncurries back to h, and every equivariant k uncurries to an equivariant map; evaluation is equivariant (witness `sec2`, 264 checks).

## 3. Laws

Each map below is pointwise and defined without choices, so it commutes with conjugation; the witness checks image, bijectivity and naturality on all of S_n for n ≤ 3 and on the generators (1 2), (1 2 … n) for n = 4 (witness `sec3`, 10 970 checks).

- **G^E ≅ G.** *Independently proved.* E[U] has one element ∗; φ ↦ φ(∗) is a bijection, and G[σ]φ(E[σ⁻¹]∗) = G[σ]φ(∗).
- **E^F ≅ E and G^0 ≅ E.** *Independently proved.* There is exactly one function into a one-element set and exactly one function out of ∅; both are fixed by conjugation.
- **0^F.** *Independently proved.* 0^F[U] has one element (the empty function) when F[U] = ∅ and none otherwise: 0^F is E restricted to the degrees where F[n] = ∅. Likewise 1^F = 1 + E restricted to the degrees n ≥ 1 with F[n] = ∅, and G^X = E_{ℕ∖{1}} + |G[1]|·X.
- **G^{F+H} ≅ G^F × G^H.** *Independently proved.* (F + H)[U] = F[U] ⊔ H[U] and transport preserves the summands; φ ↦ (φ|_{F[U]}, φ|_{H[U]}) is the universal property of the disjoint union, applied pointwise. In particular G^{kE} ≅ G^{×k}.
- **(G × K)^F ≅ G^F × K^F.** *Independently proved.* φ ↦ (pr₁ ∘ φ, pr₂ ∘ φ).
- **(G^F)^H ≅ G^{F×H}.** *Independently proved.* Φ ↦ ((t, x) ↦ Φ(x)(t)); conjugation on both sides is by G[σ] on values and by F[σ⁻¹] × H[σ⁻¹] on arguments.
- **No law for the ordinary product.** *Computational evidence, exact.* (2E)^{E•·E•} and (2E)^{E•}·(2E)^{E•} have 1, 1, 4, 4096 and 1, 4, 16, 64 structures for n = 0, …, 3; (E·E)^{E•} and E^{E•}·E^{E•} have 1, 2, 16, 512 and 1, 2, 4, 8. The ordinary product splits the label set; the exponential does not see splittings.

## 4. Examples among the 2013 species

Checked as natural isomorphisms for n ≤ 4 (witness `sec4`, 9 806 checks).

- **End ≅ E•^{E•}.** *Independently proved.* E•[U] = U (one structure per element, transported by σ), so E•^{E•}[U] is the set of functions U → U with transport σ ∘ ψ ∘ σ⁻¹, which is the transport of End stated on p. 10. The identification is the identity map.
- **℘ ≅ E·E ≅ (2E)^{E•}.** *Independently proved.* A subset B ⊆ U ↦ its indicator U → {0, 1}; the values are fixed by transport because 2E has trivial action, so conjugation is precomposition with σ⁻¹, which is the transport of subsets. (bll-2013 p. 56 records ℘ = E·E.)
- **E^k ≅ (kE)^{E•}.** *Independently proved.* An E^k-structure is an ordered k-tuple of disjoint sets covering U; it is a colouring U → [k], fibre by fibre.
- **(kE)^F ≅ E^k □ F, and (2E)^F ≅ ℘ □ F.** *Independently proved.* (kE)^F[U] = colourings of the set F[U] by [k], transported by F[σ], which is E^k placed on F[U] with transport E^k[F[σ]] (Def. 2.40, (2.26)). So every exponential with constant base is a functorial composite, and simple graphs ℘ □ ℘^[2] (Example 2.41) are (2E)^{℘^[2]}; directed graphs with loops are (2E)^{E•×E•}, since (E• × E•)[U] = U × U.

Every species is trivially a functorial composite (G ≅ G □ E•, p. 56), so the meaningful question is which exponentials G^F are composites K □ F with the *same* F; constant bases are one family, and no characterisation is attempted here.

## 5. Interaction with other operations

- **Functorial composition.** *Independently proved.* (G^F) □ H and (G □ H)^{F□H} both have, on U, the set of functions F[H[U]] → G[H[U]], transported by G[H[σ]] ∘ – ∘ F[H[σ]]⁻¹ (using H[σ]⁻¹ = H[σ⁻¹]). They are equal as species: precomposition with the endofunctor H of 𝔹 preserves exponentials. *Computational evidence:* five triples, n ≤ 4, identical structure sets and transports (witness `sec5`, 1 575 checks).
- **Derivative.** *Independently proved.* F′[U] = F[U + {∗}] with the transport of σ + id (derivative-as-restriction §1). Then (G^F)′[U] = functions F[U + ∗] → G[U + ∗] = (G′)^{F′}[U], with the same transport: (G^F)′ = (G′)^{F′}. Pointing does not commute: (G^F)• = G^F × E•, while (G•)^{F•} has functions F[U] × U → G[U] × U. *Computational evidence:* five pairs, n ≤ 3 (witness `sec5`, 4 242 checks).
- **Cardinality restriction.** *Independently proved.* For n ∈ A, (G_A)^{F_A}[n] = G^F[n]; for n ∉ A it is the single empty function: G_A^{F_A} = (G^F)_A + E_{ℕ∖A}. *Computational evidence:* three pairs, A = {1, 3}, n ≤ 4 (22 checks).

## 6. Series

**Fixed points.** *Independently proved.* φ ∈ G^F[U] is fixed by σ iff φ ∘ F[σ] = G[σ] ∘ φ. Let (t, F[σ]t, …, F[σ]^{k−1}t) be a k-cycle of F[σ]. An equivariant φ is determined on the cycle by φ(t), since φ(F[σ]^i t) = G[σ]^i φ(t), and this is consistent exactly when G[σ]^k φ(t) = φ(t), that is φ(t) ∈ Fix G[σ^k]. Choices on different cycles are independent. Hence

  fix G^F[σ] = Π_{k ≥ 1} (fix G[σ^k])^{c_k(F[σ])}, c_k(F[σ]) = (1/k) Σ_{d|k} μ(k/d) fix F[σ^d],

the second by bll-2013 Prop. 2.42 (p. 56). The same argument for an arbitrary subgroup K ≤ S_n gives |Fix_K G^F[n]| = |Hom_K(F[n], G[n])| = Π over K-orbits O of F[n] of |Fix_{Stab_K(t_O)} G[n]|.

**Cycle index.** *Independently proved.* fix F[σ^d] depends only on the cycle type of σ^d, which depends only on that of σ; so the right-hand side is a function of the cycle type of σ computed from the coefficients of Z_F and Z_G, and

  Z_{G^F} = Σ_n (1/n!) Σ_{σ ∈ S_n} Π_k (fix G[σ^k])^{c_k(F[σ])} x₁^{σ₁} x₂^{σ₂} ⋯

is determined by Z_F and Z_G. Setting σ = id: the exponential series is Σ g_n^{f_n} xⁿ/n!. The type series, (1/n!)Σ_σ fix G^F[σ] by Burnside, is determined by Z_F and Z_G as well.

**Endofunctions.** *Independently proved.* With F = G = E•, fix E•[σ^k] = Σ_{d|k} d σ_d and c_k(E•[σ]) = σ_k, so the number of endofunctions commuting with σ is Π_k (Σ_{d|k} d σ_d)^{σ_k}.

**Every marks invariant.** *Independently proved.* Let 𝒞 be a section-closed class (mark-calculus §0; subgroup-closed suffices) and K ≤ S_n in 𝒞. By the subgroup count above, φ_K(G^F) = |Hom_K(Res_K F[n], Res_K G[n])|. If μ_𝒞(F) = μ_𝒞(F′) and μ_𝒞(G) = μ_𝒞(G′), then Res_K F[n] ≅ Res_K F′[n] and Res_K G[n] ≅ Res_K G′[n] (mark-calculus Corollary 2.2, which rests on Burnside's theorem for K; every subgroup of K lies in 𝒞), and composing with these K-isomorphisms is a bijection Hom_K(F[n], G[n]) ≅ Hom_K(F′[n], G′[n]). So μ_𝒞(G^F) is determined by μ_𝒞(F) and μ_𝒞(G). 𝒞 = trivial groups is the exponential series, 𝒞 = cyclic groups the cycle index (the formula above is the explicit cyclic case), 𝒞 = all groups isomorphism. Compatibility is not a law for the marks of G^F in terms of those of F and G at the *same* K alone: the Hom count needs the K-set structure of F, that is the marks of F at all subgroups of K.

**The type series is not enough.** *Independently proved, exhibited.* X² and E₂ each have one type in degree 2, but (2E)^{X²} has 3 types there (functions from the free 2-element S₂-set to {0, 1}: 00, 11, and the swapped pair {01, 10}) and (2E)^{E₂} has 2. On the base side, with F = E•, (X²)^{E•} has 3 types in degree 2 and E₂^{E•} has 1. So neither the type series of F nor that of G determines the type series of G^F.

*Computational evidence.* For every pair of §1 and every σ ∈ S_n with n ≤ 4 where G^F is built literally: the formula equals the direct fixed-point count (696 checks), fixed-point counts are class functions, Burnside's count equals the number of orbits found by union-find, and the subgroup count agrees with the literal one for all cyclic subgroups and for S_n (808 checks). Two mutated rules are detected: fix G[σ]^{f_n} (ignoring the cycles of F[σ]) by 12 of 24 pairs, and fix G[σ]^{fix F[σ]} (keeping only fixed F-structures) by 14 (witness `sec6`).

## 7. Natural transformations, subspecies and an obstruction

**Global sections.** *Independently proved.* Nat(F, G) ≅ Nat(E, G^F) (§2 with H = E, using E × F ≅ F), and a natural map E → G^F picks an S_n-fixed point of G^F[n] in every degree. So Nat(F, G) ≅ Π_n Fix_{S_n} G^F[n], and |Nat(F_n, G_n)| = |Fix_{S_n} G^F[n]| = Π over orbits O of F[n] of |Fix_{Stab(t_O)} G[n]| (§6 with K = S_n). This is the count of equivariant maps by orbit representatives, read as a mark of G^F.

**Subobject classifier.** *Independently proved.* A subspecies of F is a family of subsets F₀[U] ⊆ F[U] closed under transport. Its indicator family χ_U : F[U] → {0, 1} = 2E[U] is natural exactly when F₀ is closed under transport (2E has trivial transport), and every natural F → 2E is such an indicator. So 2E classifies subspecies, and the subspecies of F_n correspond to unions of S_n-orbits: there are 2^{f̃_n} of them. The power object of F is (2E)^F ≅ ℘ □ F (§4): its global sections are exactly the subspecies of F. *Computational evidence:* eight species, n ≤ 4 (40 checks).

**The cycle index does not see natural transformations, nor G^F up to isomorphism.** *Independently proved.* Let A = X³ + 2E₃ and B = 2X·E₂ + C₃, whose cycle indices agree (fixed points (8, 2, 2) on the identity, a transposition and a 3-cycle; derivative-as-restriction §2). In degree 3, A has orbits with stabilisers {1}, S₃, S₃ and B has orbits with stabilisers ⟨(2 3)⟩ (twice, up to conjugacy) and A₃. Counting by orbit representatives with |A| = 8, |Fix_{S₃} A| = 2, |Fix_{⟨(2 3)⟩} A| = 2, |Fix_{A₃} A| = 2, |Fix_{S₃} B| = 0, |Fix_{⟨(2 3)⟩} B| = 2, |Fix_{A₃} B| = 2:

  |Nat(A, A)| = 8·2·2 = 32, |Nat(B, A)| = 2·2·2 = 8, |Nat(A, B)| = 8·0·0 = 0, |Nat(B, B)| = 2·2·2 = 8.

By §6, Z_{A^A} = Z_{A^B} and Z_{B^A} = Z_{B^B}; but their numbers of S₃-fixed points are 32 against 8 and 0 against 8, so A^A ≇ A^B and B^A ≇ B^B (S_n-sets with different marks are not isomorphic; compatible-invariants). The cycle index of G^F is a function of Z_F and Z_G, while the species G^F, and the number of natural maps F → G, depend on the marks of F and G at non-cyclic subgroups. *Computational evidence:* the four counts by the orbit construction, by `exp_marks`, and agreement of the cyclic-subgroup counts for F = A and F = B with each other and with the formula of §6 (witness `sec7`, 55 checks).

## 8. Open

- Which G^F are functorial composites K □ F with the same F, beyond constant bases (§4).
- Weighted, multisort and virtual versions: the conjugation formula carries over to multisort species unchanged, but none is checked here; whether exponent laws extend to virtual species is *unknown*.
- A right adjoint to – · F (an exponential for the ordinary product) is not treated; *unknown* in this library.
- Second reading.
