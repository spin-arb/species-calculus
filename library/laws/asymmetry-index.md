# The asymmetric part of a species and its index series Γ_F

- **id:** `asymmetry-index`
- **kind:** operator and law: a subspecies operation with its interaction with every operation of `bll-2013` ch. 2, an index series that is compatible with sum, product, substitution, derivative and pointing, two exact obstructions, and the place of that series in the invariant hierarchy
- **notation:** For an F-structure s on U, Aut(s) = {σ ∈ S_U : F[σ](s) = s} (`bll-2013` Definition 1.4, p. 9). s is *asymmetric* if Aut(s) = {id}. **F̄** is the species of asymmetric F-structures, ā_n the number of isomorphism types of asymmetric F-structures of size n, ā(x) = Σ ā_n xⁿ. For H ≤ S_n, Fix F[H] is the set of F-structures on [n] fixed by every element of H, μ(1, H) is the Möbius function of the lattice of subgroups of S_n from the trivial group to H, and x_H = Π_{O ∈ [n]/H} x_{|O|} is the product of x_k over the H-orbits O of [n], of size k. A *colouring* of a structure on U is a map χ : U → A into a colour set A with weights w : A → monomials, finitely many colours of each weight; the weight of (s, χ) is Π_{u∈U} w(χ(u)); p_k = Σ_{a∈A} w(a)^k. A coloured structure is an F(X_A)-structure in the notation of [coloured-cycles-lyndon](coloured-cycles-lyndon.md); its automorphisms are the σ ∈ Aut(s) with χσ = χ. X^n/K (K ≤ S_n) is the molecular species of [derivative-as-restriction](derivative-as-restriction.md); X·C₃ = X⁴/⟨(234)⟩, E₂(X²) = X⁴/⟨(13)(24)⟩, V₄ the regular Klein subgroup {id, (12)(34), (13)(24), (14)(23)}, A₄ the alternating group.
- **standing:** mixed, marked on each assertion. The operation, its index series and all the laws below are proved here from the definitions of `bll-2013`; the series Γ_F is known in the literature (see *Sources*), which this participant could not read, so nothing is attributed to it and no correspondence with it is asserted. Computational evidence from one [witness](../../research/structural-operations/asymmetry-index/witness.py) (1 130 checks, 0 failures; four mutations detected). Nothing here has had a second reader.
- **statement:** (1) F̄ is a subspecies of F, idempotent, and asymmetric species are exactly the sums Σ ā_n Xⁿ, so F̄ ≅ ā(X), F̄(x) = F̄~(x) = ā(x) and Z_{F̄} = ā(x₁). F ↦ F̄ is functorial for natural transformations that are injective on structures, not for all (L₂ → E₂). (2) It commutes with sum and product, \overline{F+G} = F̄ + Ḡ and \overline{F·G} = F̄·Ḡ, but not with substitution, derivative, pointing or Cartesian product, where only inclusions F̄(Ḡ) ⊆ \overline{F(G)}, (F̄)′ ⊆ \overline{F′}, (F̄)• ⊆ \overline{F•}, F̄ × G ∪ F × Ḡ ⊆ \overline{F × G} hold, each strict. The exact rule for substitution: an F(G)-structure is asymmetric iff every inner G-structure is asymmetric and the outer F-structure, coloured by the isomorphism types of the inner ones, is asymmetric. (3) The **asymmetry index series** Γ_F = Σ_n (1/n!) Σ_{H ≤ S_n} μ(1, H) |Fix F[H]| x_H counts asymmetric coloured types: Γ_F(p₁, p₂, …) is the inventory of isomorphism types of asymmetric coloured F-structures, and ā(x) = Γ_F(x, x², x³, …). It satisfies Γ_{F+G} = Γ_F + Γ_G, Γ_{F·G} = Γ_F·Γ_G, **Γ_{F(G)} = Γ_F ∘ Γ_G** (plethysm, G(0) = 0), Γ_{F′} = ∂Γ_F/∂x₁, Γ_{F•} = x₁∂Γ_F/∂x₁, with Γ_X = x₁, Γ_E = exp Σ_k (−1)^{k+1}x_k/k, Γ_L = 1/(1 − x₁), Γ_C = Σ_k (μ(k)/k) log 1/(1 − x_k), Γ_S = Γ_E ∘ Γ_C, and ā_S = 1 + x. For rooted trees A = X·E(A) it gives the asymmetric rooted trees by ā(x) = x exp Σ_k (−1)^{k+1} ā(x^k)/k. (4) Γ_{F×G} and Γ_{F□G} are not determined by the factors' Γ-series; for × not even by (Z, Γ) of the factors. (5) In degree n, Γ and Z each map the Burnside ring B(S_n) ⊗ ℚ onto the p(n)-dimensional space of degree-n polynomials, with different kernels: Z_F = Z_G does not imply Γ_F = Γ_G nor conversely (first in degree 3). Together they separate all species of degree ≤ 3 and none beyond: the joint rank is 1, 2, 4, 8, 12 against c(n) = 1, 2, 4, 11, 19 classes of subgroups, n = 1, …, 5.
- **hypotheses:** species of finite structures (finite sets and bijections); G(0) = 0 (G[∅] = ∅) for substitution, as in `bll-2013` Definition 2.14; colour sets with finitely many colours of each weight; the derivation of the laws (3) from coloured counts uses the standard fact that power sums in infinitely many variables are algebraically independent (as in [coloured-cycles-lyndon](coloured-cycles-lyndon.md) Prop. 2.3; not proved here).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, fetched and verified 2026-12-08), read in extracted text (`pdftotext -layout`), not image-checked, printed pages from the running heads: Introduction (p. 2: asymmetric enumeration named among the series a species carries; equation (1) A = X E(A)); Definition 1.4 (p. 9: isomorphism and automorphism); Definitions 2.1 (p. 29), 2.9 (p. 32), 2.14 (p. 37), 2.22 (p. 43), 2.31 (p. 47), 2.35 (p. 51), 2.40 (p. 55) for the operations; S = E∘C (Example 2.19, p. 40); Exercise 3.7 c, g (pp. 96–97: asymmetric coloured cycles and permutations). The 2013 bibliography lists G. Labelle, *On asymmetric structures*, Discrete Math. 99 (1992) 141–164 (entry [186]); it and `bll-1998` (whose ch. 4 contents name asymmetric structures) are **not accessible** to this participant: whether and how they state the results below is `unknown`.
- **dependencies:** [coloured-cycles-lyndon](coloured-cycles-lyndon.md) (Cor. 2.2 c: asymmetric coloured cycles are Lyndon words; §3: automorphisms of assemblies, which §2 below generalises from E to any F); [pointing](pointing.md) (F• ≅ X·F′); [series-invariant-hierarchy](series-invariant-hierarchy.md) (Z as the cyclic part of the marks; the degree-3 pair L₃ + 2E₃, 2X·E₂ + C₃); [cartesian-product](cartesian-product.md), [functorial-composition](functorial-composition.md) (their marks rules); [type-generation](../realisations/type-generation.md) (asymmetric rooted trees counted by direct enumeration, compared in §4). Evidence: [log](../../research/structural-operations/asymmetry-index/log.md), [witness](../../research/structural-operations/asymmetry-index/witness.py), [output](../../research/structural-operations/asymmetry-index/witness-output.txt), [mutations](../../research/structural-operations/asymmetry-index/mutation-output.txt), [findings](../../research/structural-operations/asymmetry-index/findings.tsv).

## 1. The asymmetric part as an operation

**Proposition 1.1 (independently proved).** (a) For σ : U → V and s ∈ F[U], Aut(F[σ]s) = σ Aut(s) σ⁻¹. Hence F̄[U] ⊆ F[U] is closed under transport and F̄ is a subspecies of F; \overline{F̄} = F̄.
(b) A species is asymmetric (equal to its asymmetric part) iff it is isomorphic to Σ_n a_n Xⁿ for cardinals a_n, and then a_n is its number of isomorphism types of size n. In particular F̄ ≅ Σ ā_n Xⁿ, |F̄[n]| = n!·ā_n, F̄(x) = F̄~(x) = ā(x) and Z_{F̄} = ā(x₁).
(c) If α : F → G is a natural transformation injective on each F[U], then α maps F̄ into Ḡ. Without injectivity this fails.

*Proof.* (a) τ ∈ Aut(F[σ]s) iff F[τσ]s = F[σ]s iff F[σ⁻¹τσ]s = s (functoriality). Idempotence: Aut does not depend on the ambient subspecies. (b) S_n acts freely on F̄[n], so F̄[n] is a disjoint union of regular orbits, one per type; a regular S_n-set is the Xⁿ-structures on [n] (linear orders, on which S_n acts simply transitively), and choosing one structure in each type gives an equivariant bijection, natural because types are preserved by transport. Conversely Xⁿ is asymmetric (a permutation fixing a linear order fixes each element), and sums of asymmetric species are asymmetric (Proposition 2.1 a). Each type of size n has n!/|Aut| = n! labellings, so the labelled and type series coincide; every σ ≠ id fixes nothing, so Z_{F̄} = Σ ā_n x₁ⁿ. (c) α(F[σ]s) = G[σ]α(s), so G[σ]α(s) = α(s) iff α(F[σ]s) = α(s) iff F[σ]s = s by injectivity: Aut(α s) = Aut(s). Counterexample without injectivity: L₂ → E₂, (a, b) ↦ {a, b}, sends the asymmetric L₂-structures to the symmetric E₂-structure (witness §6). ∎

*Boundary.* F̄[∅] = F[∅] (S_∅ is trivial) and F̄[1] = F[1]. So the asymmetric part never removes structures of size 0 or 1.

## 2. Automorphisms under the operations

**Proposition 2.1 (independently proved).** (a) *Sum.* Aut of an (F + G)-structure is Aut of the summand structure: \overline{F + G} = F̄ + Ḡ, as subspecies (identity maps).
(b) *Product.* For (U₁, U₂, f, g) ∈ (F·G)[U] (`bll-2013` Def. 2.9, p. 32), Aut = Aut(f) × Aut(g) (σ is an automorphism iff σU₁ = U₁, σ|_{U₁} ∈ Aut f and σ|_{U₂} ∈ Aut g, because transport moves the splitting). Hence \overline{F·G} = F̄·Ḡ.
(c) *Cartesian product.* For (f, g) ∈ (F × G)[U] (Def. 2.35, p. 51), Aut = Aut(f) ∩ Aut(g). So F̄ × G ∪ F × Ḡ ⊆ \overline{F × G}, strictly in general: for F = G = X·E₂ on [3], f = (1, {2, 3}) and g = (2, {1, 3}) have automorphism groups ⟨(23)⟩ and ⟨(13)⟩ meeting trivially; the witness finds 6 such pairs on [3] (§6).
(d) *Derivative and pointing.* An F′-structure is an F-structure s on U + {∗} with transport F[σ + id] (Def. 2.22, p. 43), so its automorphism group is Aut(s) ∩ Stab(∗); an F•-structure (s, u) (Def. 2.31, p. 47) has Aut(s) ∩ Stab(u). Hence (F̄)′ ⊆ \overline{F′} and (F̄)• ⊆ \overline{F•}, strictly: C̄ = X (a cycle is an automorphism of itself, so only the 1-cycle is asymmetric), (C̄)′ = 1, while C′ ≅ L is asymmetric, so \overline{C′} = C′ (witness §6: |(C̄)′[n]| = 1, 0, 0, 0, 0 against n!).

*Proof.* Each is the stated description of automorphisms, read off from the transport of the operation. (a): the summand index is invariant. (c): F × G transports componentwise on the same set. ∎

**Theorem 2.2 (automorphisms of a substitution; independently proved).** Let G[∅] = ∅ and s = (π, f, (g_B)_{B∈π}) an F(G)-structure on U (Def. 2.14, p. 37: π a partition of U, f ∈ F[π], g_B ∈ G[B]). Every σ ∈ Aut(s) permutes the blocks, inducing σ̂ ∈ Aut(f), and σ ↦ σ̂ is a homomorphism Aut(s) → Aut(f) with kernel Π_B Aut(g_B). If every g_B is asymmetric, it is injective with image Aut(f, χ) = {ρ ∈ Aut(f) : χ(ρB) = χ(B) for all B}, where χ(B) is the isomorphism type of g_B. Consequently

s is asymmetric ⟺ every g_B is asymmetric and the coloured F-structure (f, χ) is asymmetric.

*Proof.* Transport along σ sends π to σπ, f to F[σ̂]f and g_B to G[σ|_B]g_B on σB; so σ ∈ Aut(s) iff σπ = π, σ̂ ∈ Aut f and G[σ|_B]g_B = g_{σB} for each B. Restriction to blocks is multiplicative, giving the homomorphism; σ̂ = id means σB = B for all B with σ|_B ∈ Aut(g_B), which is the kernel. If an inner g_B has an automorphism τ ≠ id, τ on B and the identity elsewhere is an automorphism of s: so asymmetric s needs asymmetric inner structures. Then the kernel is trivial; σ̂ preserves χ because σ|_B is an isomorphism g_B → g_{σB}; conversely for ρ ∈ Aut(f, χ), g_B and g_{ρB} have the same type, so there is an isomorphism τ_B : B → ρB, unique since g_B is asymmetric, and σ = ∪ τ_B is an automorphism with σ̂ = ρ. ∎

So F̄(Ḡ) ⊆ \overline{F(G)} (an asymmetric f stays asymmetric when coloured), strictly: in E(2X), with 2X = X + X two coloured singletons, the 2-set {a, b} with a and b of different colours is asymmetric, but Ē = 1 + X has no 2-sets: |\overline{E(2X)}[n]| = 1, 2, 2, 0 against |Ē(2X)[n]| = 1, 2, 0, 0 for n = 0, …, 3 (witness §6). [coloured-cycles-lyndon](coloured-cycles-lyndon.md) Prop. 3.1 is the case F = E, where Aut(f, χ) is the product of symmetric groups on equal colours.

## 3. The index series Γ_F

**Lemma 3.1 (free orbits; independently proved).** A finite group K acting on a finite set Ω has (1/|K|) Σ_{H ≤ K} μ(1, H) |Fix_Ω(H)| orbits on which it acts freely.

*Proof.* For ω ∈ Ω, Σ_{H ≤ Stab ω} μ(1, H) = [Stab ω = 1] by the defining recursion of μ. Summing over ω: Σ_H μ(1, H) |Fix(H)| = Σ_ω [Stab ω = 1] = |K|·(number of free orbits). ∎

**Definition 3.2.** Γ_F(x₁, x₂, …) = Σ_{n≥0} (1/n!) Σ_{H ≤ S_n} μ(1, H) |Fix F[H]| x_H.

**Theorem 3.3 (meaning; independently proved).** For every weighted colour set A, Γ_F(p₁, p₂, …) is the inventory (sum of weights) of isomorphism types of asymmetric A-coloured F-structures. With one colour of weight x, ā(x) = Γ_F(x, x², x³, …).

*Proof.* Fix n and a weight monomial m. S_n acts on Ω_m = {(s, χ) : s ∈ F[n], χ : [n] → A of weight m}, a finite set, and its free orbits are the asymmetric coloured types of weight m. By Lemma 3.1 their number is (1/n!) Σ_H μ(1, H)|Fix_{Ω_m}(H)|. A pair is fixed by H iff s ∈ Fix F[H] and χ is constant on H-orbits; summing weights over m, the H-invariant colourings have inventory Π_{O} Σ_a w(a)^{|O|} = Π_O p_{|O|}, the value of x_H. ∎

The Möbius values the witness uses are computed from the subgroup lattices themselves (156 subgroups of S₅; μ(1, S_n) = 1, −1, 3, −12, 60 for n = 1, …, 5) and checked against the defining sums; Theorem 3.3 is checked against direct counts of coloured structures with trivial stabiliser for 2 colours (n ≤ 5) and 3 colours (n ≤ 4) on twelve species (witness §2), a computation that uses no Möbius function.

**Theorem 3.4 (Γ is compatible with the operations; independently proved).** For species F, G:
(a) Γ_{F+G} = Γ_F + Γ_G; (b) Γ_{F·G} = Γ_F·Γ_G; (c) if G[∅] = ∅, Γ_{F(G)} = Γ_F ∘ Γ_G, that is Γ_F(Γ_G(x₁, x₂, …), Γ_G(x₂, x₄, …), Γ_G(x₃, x₆, …), …); (d) Γ_{F′} = ∂Γ_F/∂x₁; (e) Γ_{F•} = x₁ ∂Γ_F/∂x₁.

*Proof.* By algebraic independence of the p_k over an infinite colour set (hypotheses), it suffices to prove each identity after evaluating at x_k = p_k, that is, as an identity of inventories of asymmetric coloured types (Theorem 3.3).
(a) The types are a disjoint union.
(b) By Proposition 2.1 b, applied to coloured structures (colours restrict to U₁, U₂), a coloured product is asymmetric iff both coloured factors are. Isomorphism types of (F·G)-structures are pairs of types (an isomorphism maps splitting to splitting; conversely two isomorphisms on U₁, U₂ assemble), and weights multiply.
(c) Colour the points of U. A coloured F(G)-structure is an F-structure on the blocks with coloured G-structures inside. By Theorem 2.2 applied with coloured inner structures (Aut now preserves colours, and the proof is unchanged), it is asymmetric iff each inner coloured G-structure is asymmetric and the F-structure on blocks, coloured by the types of the inner structures, is asymmetric. Two such structures are isomorphic iff their coloured outer structures are (⇒: an isomorphism induces one on blocks preserving inner types; ⇐: assemble isomorphisms of inner structures, which exist because the types agree), and every coloured outer structure with asymmetric-type colours is realised (place representatives on disjoint sets). So the asymmetric coloured F(G)-types are the asymmetric F-types coloured from the colour set A′ of asymmetric coloured G-types, with weight Π_B w(χ(B)). By Theorem 3.3 their inventory is Γ_F(p′₁, p′₂, …) with p′_k = Σ_{t∈A′} w(t)^k. Each w(t) is a monomial in the colour weights, so w(t)^k is w(t) with every colour weight raised to the k-th power, under which p_j becomes p_{jk}; hence p′_k = Γ_G(p_k, p_{2k}, …). A′ has finitely many types of each weight and no type of weight 1 because G[∅] = ∅, so the substitution is summable.
(d) Add one colour ε of weight y. An A-coloured F′-structure on U is an F-structure on U + {∗} coloured with ∗ ↦ ε and no other ε; its automorphisms in either reading are the colour-preserving σ fixing ∗ (Proposition 2.1 d), and isomorphisms correspond likewise, since ∗ is the only ε-point. So the inventory of asymmetric coloured F′-types is the coefficient of y¹ in Γ_F(p₁ + y, p₂ + y², …), which is ∂Γ_F/∂x₁ (p) because each y^k with k ≥ 2 contributes only to y² and beyond.
(e) F• ≅ X·F′ naturally ([pointing](pointing.md) §1; `bll-2013` p. 48), isomorphic species have equal Γ (Fix is invariant under isomorphism), Γ_X = x₁, and (b), (d). ∎

*Computational evidence* (witness §4, all identities as truncated series of weighted degree ≤ 5): (a), (b) on five pairs; (c) on 26 composites F(G) with F among E, C, E₂, L, X·E₂, S and G among X, E₊, C, E₂, X·E₂; (d) and (e) on seven species. The structure sets of the composites are built explicitly, with transport, and their Γ computed from stabilisers, independently of the plethysm. Mutating (c) to omit the shift x_k ↦ x_{jk} gives 22 failures; replacing Γ_{F′} by Γ_{(F̄)′} gives 6.

**Proposition 3.5 (basic series; independently proved).**
- Γ_1 = 1, Γ_X = x₁, and Γ_{F̄} = Z_{F̄} = ā(x₁).
- **Sets.** Two points of the same colour in a set are exchanged by a transposition that is an automorphism; so a coloured set is asymmetric iff its colouring is injective, with inventory Π_a (1 + w(a)) = exp Σ_k (−1)^{k+1} p_k/k. Hence Γ_E = exp Σ_{k≥1} (−1)^{k+1} x_k/k, and Γ_{E_n} is its degree-n part: Γ_{E₂} = (x₁² − x₂)/2, Γ_{E₃} = x₁³/6 − x₁x₂/2 + x₃/3. Ē = 1 + X.
- **Lists.** A permutation fixing a list fixes each entry, so every coloured list is asymmetric: Γ_L = Σ x₁ⁿ = 1/(1 − x₁), L̄ = L.
- **Cycles.** Asymmetric coloured cycles correspond to Lyndon words ([coloured-cycles-lyndon](coloured-cycles-lyndon.md) Cor. 2.2 c, `bll-2013` Ex. 3.7 c): Γ_C = Σ_k (μ(k)/k) log 1/(1 − x_k); Γ_{C₃} = (x₁³ − x₃)/3. C̄ = X.
- **Permutations.** S = E∘C (`bll-2013` Example 2.19, p. 40), so Γ_S = Γ_E ∘ Γ_C by Theorem 3.4 c, the inventory of injective assemblies of asymmetric coloured cycles (`bll-2013` Ex. 3.7 g). A permutation σ commutes with itself, so σ ∈ Aut(σ): S̄ = 1 + X, ā_S = 1 + x.

*Computational evidence:* each formula against the Möbius computation from explicit structures, degree ≤ 5 (witness §3); the mutation Γ_E = exp Σ μ(k)x_k/k is detected.

## 4. A consequence: asymmetric tree-like structures from their equations

Applying Theorem 3.4 to a recursive species equation gives an equation for its asymmetric types, with no enumeration of automorphisms. For rooted trees A = X·E(A) (`bll-2013` (1), p. 2), Γ_A = x₁·(Γ_E ∘ Γ_A), and at x_k = x^k:

ā(x) = x·exp Σ_{k≥1} (−1)^{k+1} ā(x^k)/k, that is, a root with a set of pairwise non-isomorphic asymmetric subtrees.

*Independently proved* from Theorem 3.4 and Proposition 3.5 (A[∅] = ∅, so (c) applies; uniqueness of the solution by the usual coefficient recursion, the coefficient of xⁿ on the right involving only ā_k with k < n). *Computational evidence:* the recursion gives 1, 1, 1, 2, 3, 6, 12, 25, 52, 113, 247, 548, 1226 for n = 1, …, 13, which agrees with the counts that [type-generation](../realisations/type-generation.md) obtained by generating rooted-tree types and testing them for automorphisms (witness §explicit; independent methods). Every other recursive species of the library with G(0) = 0 substitution inherits the same treatment: replace Z by Γ and the Pólya exponential by the alternating one.

## 5. Where the series fail: Cartesian product and functorial composition

**Proposition 5.1 (independently proved, with explicit witnesses).** Γ_{F×G} is not a function of (Γ_F, Γ_G), and not even of (Z_F, Γ_F, Z_G, Γ_G). Γ_{F□G} is not a function of Γ_F and G.

*Proof by witnesses* (each computed from explicit species, witness §7 and §explicit):
- Γ_{X·E₂} = x₁(x₁² − x₂)/2 = Γ_{C₃} + Γ_{E₃} (Proposition 3.5), but Γ_{(X·E₂)×C₃} − Γ_{(C₃+E₃)×C₃} = x₃. By hand: in degree 3 the only subgroups with a single orbit are A₃ and S₃, with μ(1, A₃) = −1 and μ(1, S₃) = 3, so the coefficient of x₃ in Γ_F is (3|Fix F[S₃]| − |Fix F[A₃]|)/6. A₃ fixes none of the 6 structures of X·E₂ × C₃ on [3], all 4 of C₃ × C₃ and both of E₃ × C₃; S₃ fixes none of them. So the coefficients are 0 and −1.
- F₁ = E₂(X²) + X⁴/A₄ and F₂ = X·C₃ + X⁴/V₄ have equal Z and equal Γ (Z equal means equal marks at every cyclic subgroup; they differ at non-cyclic subgroups, in a combination that Γ weighs to zero), but Γ_{F₁×X⁴/V₄} − Γ_{F₂×X⁴/V₄} = −2x₄.
- E₂(X²) + 2E₂² and 2X²E₂ have equal Γ (both x₁⁴ − x₁²x₂, by Theorem 3.4 and Proposition 3.5) and different Z; functorially composed with G = 2L₂ (four structures on a 2-set, exchanged in two pairs by the transposition), the degree-2 parts of their Γ differ by −4x₂. ∎

The reason is structural. Γ and Z are linear in the marks |Fix F[H]|, and × multiplies marks pointwise (Proposition 2.1 c) while □ evaluates them at the image subgroups G[H] ([functorial-composition](functorial-composition.md)). Z survives both because it uses only cyclic H and the image of a cyclic group is cyclic; Γ uses every H, and the kernel of Γ is not an ideal for the pointwise product. Whether Γ_{F□G} is determined by (Z_F, Γ_F) and G is `unknown`: for the (Z, Γ)-equal pair F₁, F₂ above, six species G with g_n = 4 for some n ≤ 4 gave no difference (exploratory probe, not part of the witness).

The Cartesian mutation Γ_{F×G} = Γ_F·Γ_G is detected (witness, mutation `cart-product`).

## 6. Γ beside Z in the invariant hierarchy

**Proposition 6.1 (independently proved).** For each n, the polynomials Γ_{E_λ} = Π_i Γ_{E_{λ_i}}, λ ⊢ n, are a basis of the degree-n polynomials in x₁, x₂, …; so Γ maps B(S_n) ⊗ ℚ onto that p(n)-dimensional space, as Z does.

*Proof.* Γ_{E_k} = (−1)^{k+1} x_k/k + (terms in x₁, …, x_{k−1} of weight k) by Proposition 3.5. In the product over the parts of λ, choosing the leading term in every factor gives x_λ with coefficient Π (−1)^{λ_i+1}/λ_i ≠ 0, and any other choice gives a monomial x_ν with ν a strict refinement of λ. So the matrix in the monomial basis is triangular for refinement with nonzero diagonal. E_λ = Π E_{λ_i} is a species with Γ_{E_λ} = Π Γ_{E_{λ_i}} by Theorem 3.4 b. ∎

*Computational evidence* (witness §7, marks of all transitive S_n-sets X^n/K computed from cosets, n ≤ 5):

| n | c(n) classes of subgroups | p(n) | rank Z | rank Γ | rank (Z, Γ) |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 2 | 2 | 2 |
| 3 | 4 | 3 | 3 | 3 | 4 |
| 4 | 11 | 5 | 5 | 5 | 8 |
| 5 | 19 | 7 | 7 | 7 | 12 |

So, *observed for n ≤ 5:* Z and Γ have kernels of the same dimension c(n) − p(n) but **neither kernel contains the other**, and in degree n ≤ 3 the pair (Z_F, Γ_F) determines F up to isomorphism, while from degree 4 it does not. The first separating pairs are in degree 3 (witness §7): L₃ + 2E₃ and 2X·E₂ + C₃ have equal Z ([series-invariant-hierarchy](series-invariant-hierarchy.md)) and Γ differing by x₃; X·E₂ and C₃ + E₃ have equal Γ and Z differing by x₃. In degree 4, F₁ = E₂(X²) + X⁴/A₄ and F₂ = X·C₃ + X⁴/V₄ (§5) are non-isomorphic with equal Z and Γ. The table's minimality claims are the witness's exhaustive linear algebra over the classes, not a proof for all n.

Interpretation (*independently proved*, from Theorem 3.3 and its analogue for Z): Z_F(p) counts *all* types of coloured F-structures (the colour substitution x_k ↦ p_k of `bll-2013` Proposition 3.11 e′, p. 80, as used in [coloured-cycles-lyndon](coloured-cycles-lyndon.md) Prop. 2.3), Γ_F(p) only the asymmetric ones. Both are coloured counts of orbits, but of different kinds, and neither count determines the other.

## 7. Open items

- A second reading; image checks of the cited pages.
- Whether Γ_{F□G} is determined by (Z_F, Γ_F) and G (`unknown`; §5).
- Rank of (Z, Γ) for n ≥ 6 and its asymptotic gap to c(n) (`unknown`; only n ≤ 5 computed).
- Weighted and multisort Γ: the proofs of Theorem 3.4 use monomial colour weights; with structure weights in a commutative ring, Γ_{F_w} should be defined by weighted Fix counts as in `bll-2013` Definition 3.8, and (c) then needs the Adams-type power rule that [species-powers](species-powers.md) §6 locates for weighted substitution (`conjecture`, not examined).
- The asymmetric parts of the library's other recursive species (vertebrates V = L₊(A), the species of §1.1 descriptions, the dissymmetry decomposition of trees) by §4's method: not computed here.
