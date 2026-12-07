# Structured words, pure complexes and structured relations

- **id:** `structured-words`
- **kind:** law (a construction, F<m>, with its fixed-point theorem and both series; two functorial composites with ℘; one false source statement corrected; one source polynomiality claim sharpened)
- **notation:** F □ G is functorial composition, (F □ G)[U] = F[G[U]] (`bll-2013` Definition 2.40, p. 55). ℘ subsets, ℘^[k] k-subsets, E sets, E₊ nonempty sets, E_k(E₊) partitions into k blocks, E^• = X·E pointed sets, (E^•)^{×m} the m-fold Cartesian power. F_m is F restricted to cardinality m. For a permutation σ, σ_k is its number of k-cycles, c(σ) = Σ_k σ_k its number of cycles, fix σ its number of fixed points, ω(σ) its order, φ Euler's function, [i₁, …, i_m] a least common multiple. Z_F is the cycle index series and F̃ the type series. Φ[m, V] = V^[m] is the set of functions [m] → V.
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** (1) **Pure complexes.** A pure m-complex is the same as a covering by (m+1)-subsets, through its maximal simplices, so **E·C^[m] ≅ ℘ □ ℘^[m+1]**, by an explicit natural isomorphism. `bll-2013` Exercise 2.57 a states C^[m] = ℘ □ ℘^[m+1], which is false from n = 1 on (m = 0, n = 1: 1 against 2); the missing factor E holds the vertices outside every simplex, exactly as in Exercise 2.56 a for coverings. Exercise 2.57 b, fix = 2^{P_m}, holds for ℘ □ ℘^[m+1] = E·C^[m] and fails for C^[m] (41 pure 1-complexes on four labelled points); P_m(σ) = c(℘^[m+1][σ]) is a polynomial of total degree m + 1 in σ₁, σ₂, … in the sense of a finite sum of products of binomials C(σ_ℓ, j), integer-valued but with rational coefficients (P₁ contains σ₁²/2) and, for m ≥ 1, infinitely many monomials, so it is not an element of Z[σ₁, σ₂, …] as written. For C^[m] itself, fix C^[m][σ] = Σ_W (−1)^{c(σ|W)} 2^{P_m(σ|U∖W)} over σ-invariant W ⊆ U. (2) **Structured words.** F<m>[V] = (F[m] × V^[m])/S_m is a species, and **fix F<m>[σ] = Z_{F_m}(fix σ, fix σ², fix σ³, …)** (Exercise 2.58 a), by a de Bruijn counting lemma. Hence |F<m>[n]| = Z_{F_m}(n, n, …) = Σ_k C(n, k)·v_k and F<m>(x) = e^x Σ_k v_k x^k/k!, with v_k the number of unlabelled (F × E₊^k)-structures of size m; and F̃<m>(x) = (1 − x)⁻¹ Σ_k t_k x^k, with t_k the number of unlabelled (F × E_k(E₊))-structures of size m (Exercise 2.58 b). L<m> ≅ (E^•)^{×m} naturally, so ℘ □ L<m> is Example 2.45's ℘ □ (E^•)^{×m}. (3) **Structured relations.** fix (℘ □ F<m>)[σ] = 2^{c(F<m>[σ])}, and both of Exercise 2.59's cycle-count formulas hold as stated.
- **hypotheses:** species of structures (finite sets and bijections); m ≥ 0 an integer; in (1) simplices are nonempty, as in the source's definition.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text (not image-checked): §2.3.2 (pp. 51–54), Proposition 2.38 b (p. 52) and Example 2.39 (p. 53, fix ℘[σ] = 2^{c(σ)}); §2.4, Definition 2.40 (p. 55), Proposition 2.42 (p. 56), Example 2.45 (p. 57); Exercises 2.56 (p. 72), 2.57 (pp. 72–73), 2.58 and 2.59 (p. 73). Exercise 2.58 refers to the source's reference [74] (H. Décoste, G. Labelle and P. Leroux, *The functorial composition of species*), which is not admitted and was not read. `bll-1998` not accessible to this participant: whether it states any result below is *unknown*.
- **dependencies:** [functorial-composition](functorial-composition.md) §2.1 (m-ary relations, G_l = ℘ □ (℘^[2] + ℘^[1])) and §2.6 (coverings, the same E factor); [cartesian-product](cartesian-product.md) §1 (S_n-sets, products of species); finite checks in [witness.py](../../research/structural-operations/functorial-words-and-complexes/witness.py) (47 450 checks, 0 failures, about 4 s).

## 1. Pure m-complexes (Exercise 2.57)

*Source-stated.* A simplicial complex on U is a family C of subsets of U with {u} ∈ C for every u ∈ U and T ∈ C whenever ∅ ≠ T ⊆ S ∈ C; it is a pure m-complex when its maximal simplices all have m + 1 elements. Exercise 2.57 asks for (a) C^[m] = ℘ □ ℘^[m+1] and (b) fix C^[m][σ] = 2^{P_m(σ₁, σ₂, …)} with P_m ∈ Z[σ₁, σ₂, …] of total degree m + 1 (pp. 72–73).

**The isomorphism.** *Independently proved.* Send a set 𝒮 of (m+1)-subsets of U to (V, ↓𝒮, U ∖ V), where V = ∪𝒮 and ↓𝒮 is the family of nonempty subsets of members of 𝒮. ↓𝒮 is a simplicial complex on V (singletons of V lie below members, and it is closed under nonempty subsets), and its maximal simplices are exactly 𝒮, because distinct sets of one size are incomparable; so it is pure of dimension m. Conversely a pure m-complex K on V gives back 𝒮 as its set of maximal simplices, which cover V (each {u} lies below a maximal simplex) and all have size m + 1. The two maps are inverse, and both commute with relabelling, since union, down-closure and maximality are defined from ⊆ alone. So

**℘ □ ℘^[m+1] ≅ E · C^[m]**, natural, the E-factor being the vertices in no simplex.

The source's (a) drops this factor and is false: for m = 0 the only pure 0-complex on U is the family of singletons, so C^[0] = E, while ℘ □ ℘^[1] ≅ ℘ □ E^• ≅ ℘ has 2^n structures; the smallest failure is n = 1 (1 against 2). For every m ≥ 0 and n ≥ 1 the empty family of (m+1)-subsets is a ℘ □ ℘^[m+1]-structure that is no complex on U. The correct form is exactly parallel to Exercise 2.56 a, E·Cov = ℘ □ ℘₊ ([functorial-composition](functorial-composition.md) §2.6); C^[m] is the subspecies of Cov of coverings by (m+1)-sets.

**Counts.** *Independently proved.* Binomial inversion of 2^{C(n, m+1)} = Σ_k C(n, k)|C^[m][k]| gives |C^[m][n]| = Σ_i (−1)^i C(n, i) 2^{C(n−i, m+1)}. For m = 1 this is 1, 0, 1, 4, 41, 768, 27 449 for n = 0, …, 6: C^[1] is the species of graphs without isolated vertices, and G = E·C^[1]. For m = 2: 1, 0, 0, 1, 11, 958, 1 042 642. C^[0] = E, and C^[m][U] = ∅ for 1 ≤ |U| ≤ m. *Computational evidence:* the complexes enumerated from the definition (all 2^{2^n − 1} families) for n ≤ 4 and 0 ≤ m ≤ 4 against the formula and against the map, which is checked to be bijective, inverse to taking maximal simplices, and natural under a transposition and an n-cycle (witness, Ex. 2.57 a block).

**Exercise 2.57 b.** *Independently proved.* By Proposition 2.42 and fix ℘[τ] = 2^{c(τ)}, fix (℘ □ ℘^[k])[σ] = 2^{c(℘^[k][σ])}. Put P_{k−1}(σ) = c(℘^[k][σ]), the number of ⟨σ⟩-orbits of k-subsets. A k-subset meets a set T of at most k cycles of σ (its *support*), and ⟨σ⟩ preserves supports; the number N(ℓ₁, …, ℓ_r) of orbits with a given support depends only on the multiset of its cycle lengths. Hence

P_{k−1}(σ) = Σ_{r ≤ k} Σ_{{ℓ₁ ≤ … ≤ ℓ_r}} N(ℓ₁, …, ℓ_r) Π_ℓ C(σ_ℓ, multiplicity of ℓ),

a finite sum for each σ, of total degree k: every term has degree r ≤ k, and r = k occurs, with N(1, …, 1) = 1 and leading part σ₁^k/k!. For k = 2:

P₁(σ) = Σ_ℓ ⌊ℓ/2⌋ σ_ℓ + Σ_a a·C(σ_a, 2) + Σ_{a<b} gcd(a, b) σ_a σ_b

(pairs inside one ℓ-cycle form ⌊ℓ/2⌋ orbits; pairs across an a-cycle and a b-cycle form ab/lcm(a, b) = gcd(a, b) orbits). On identities P₁ = C(σ₁, 2) = σ₁(σ₁ − 1)/2, and an integer polynomial function on N^r has a unique polynomial, so P₁ ∉ Z[σ₁, σ₂, …]: the source's "P_m ∈ Z[σ₁, σ₂, …]" holds only in the weaker sense of integer-valued with rational coefficients. Its first sum has infinitely many monomials, so P_m (m ≥ 1) is a bounded-degree formal series rather than a polynomial in finitely many variables; on any one σ only finitely many terms are nonzero. The degree claim, m + 1, holds.

So 2.57 b is true of ℘ □ ℘^[m+1] = E·C^[m], the species the source's (a) names, and false of C^[m]: fix C^[1][id₄] = 41. For C^[m] itself, *independently proved*: Z_{E⁻¹} = exp(−Σ x_k/k) gives fix E⁻¹[τ] = (−1)^{c(τ)}, and the product rule for fixed points gives

fix C^[m][σ] = Σ_{W ⊆ U, σW = W} (−1)^{c(σ|W)} 2^{P_m(σ|U∖W)}.

*Computational evidence:* P_{k−1} by the support formula (N computed by brute force) and P₁ in closed form, against direct orbit counts, for every σ ∈ S_n, n ≤ 7, k ≤ 4; the alternating fixed-point formula against direct counts of fixed pure complexes for every σ ∈ S_n, n ≤ 4, 0 ≤ m ≤ 4; negative controls (the literal (a) at n = 1, 41 not a power of two, P₁ without its 1/2) fail as they should (witness).

## 2. F-structured words (Exercise 2.58)

*Source-stated.* F<m>[V] = (F[m] × Φ[m, V])/S_m, the S_m-orbits under β·(s, ϕ) = (F[β]s, ϕβ⁻¹); L<m>, E<m>, C<m> are words, abelian words and circular words of length m; asked: (a) fix F<m>[σ] = Z_{F_m}(fix σ, fix σ², …), (b) the series F<m>(x) and F̃<m>(x) (p. 73).

**F<m> is a species.** *Independently proved.* A bijection σ : V → W acts by [s, ϕ] ↦ [s, σϕ]. This is well defined because σ acts on the other side of ϕ from β: β·(s, σϕ) = (F[β]s, σϕβ⁻¹) = σ·(β·(s, ϕ)). Functoriality is that of composition. F<0> = |F[∅]|·E; F<m> is not concentrated in any cardinality.

**Counting lemma.** *Independently proved (standard, de Bruijn).* Let a finite group G act on a finite set Y and τ be a permutation of Y commuting with G. Then τ permutes the G-orbits, and the number of orbits τ fixes is (1/|G|) Σ_{g∈G} |{y : τy = gy}|. Proof: for y fixed, {g : gy = τy} is empty unless τy ∈ Gy, which holds iff τ fixes the orbit Gy (as τ(Gy) = G·τy), and is then a coset of the stabiliser, of size |G|/|Gy|; summing over y in a fixed orbit gives |G|, over any other orbit 0.

**Exercise 2.58 a.** *Independently proved.* Apply the lemma with G = S_m, Y = F[m] × V^[m] and τ(s, ϕ) = (s, σϕ). The condition τ(s, ϕ) = β·(s, ϕ) is F[β]s = s and σϕ = ϕγ with γ = β⁻¹. On a cycle a₁ → a₂ → … → a_ℓ of γ the second condition says ϕ(a_{i+1}) = σϕ(a_i), so ϕ is fixed by its value v at a₁, subject only to σ^ℓ v = v: fix σ^ℓ choices. γ and β have the same cycle type, so

fix F<m>[σ] = (1/m!) Σ_{β ∈ S_m} fix F[β] Π_ℓ (fix σ^ℓ)^{β_ℓ} = Z_{F_m}(fix σ, fix σ², …).

**L<m> is a Cartesian power.** *Independently proved.* S_m acts freely and transitively on L[m], so each orbit [s, ϕ] has a unique representative with s the identity order, and ϕ ↦ [id, ϕ] is a natural isomorphism (E^•)^{×m} ≅ L<m>. Hence Example 2.45's m-ary relations ℘ □ (E^•)^{×m} (p. 57) are the ℘ □ L<m> of Exercise 2.59. Likewise E<m> is multisets of size m, and E<2> ≅ ℘^[2] + ℘^[1], so ℘ □ E<2> is the species G_l of graphs with loops ([functorial-composition](functorial-composition.md) §2.1).

**Exercise 2.58 b.** *Independently proved.* Taking σ the identity, |F<m>[n]| = Z_{F_m}(n, n, …), so F<m>(x) = Σ_n Z_{F_m}(n, n, …) xⁿ/n!. Grouping a word by its image K ⊆ V, a function [m] → V onto K is an E₊^K-structure on [m], so F<m>[V] = ⊔_K (F × E₊^K)[m]/S_m and

|F<m>[n]| = Σ_k C(n, k) v_k, F<m>(x) = e^x Σ_{k=0}^{m} v_k x^k/k!,

with v_k the number of unlabelled (F × E₊^k)-structures of size m, a Cartesian product whose type series is the Hadamard product of cycle indices at x_i = x^i (§2.3.2, Proposition 2.38 b, p. 52). For the type series, S_n acts on [m] → [n] with orbits the kernels, set partitions of [m] into at most n blocks, so the unlabelled F<m>-structures on n points are the S_m-orbits on F[m] × {partitions of [m] into at most n blocks}:

F̃<m>(x) = Σ_n (Σ_{k ≤ min(n, m)} t_k) xⁿ = (1 − x)⁻¹ Σ_{k=0}^{m} t_k x^k,

with t_k the number of unlabelled (F × E_k(E₊))-structures of size m. Instances: F = L gives v_k = k!·S(m, k), |L<m>[n]| = nᵐ, and t_k = S(m, k) (Stirling numbers of the second kind); F = E gives t_k = p(m, k), the partitions of m into k parts, so unlabelled abelian words are partitions of m into at most n parts. Equivalently F̃<m>(x) = Z_{F<m>}(x, x², …) with fix F<m> from (a).

*Computational evidence:* F<m>[V] built literally as orbits, for F ∈ {L, E, C, ℘, G, X·E₂}, m ≤ 4 (≤ 3 for ℘, G, X·E₂) and |V| ≤ 4 (≤ 3 when m = 4); for every σ ∈ S_V the transport is closed and its fixed points equal Z_{F_m}(fix σ, fix σ², …); the labelled counts equal both labelled formulas and the type counts equal Σ_{k ≤ n} t_k; L<m> ≅ (E^•)^{×m} is bijective and natural for m, n ≤ 3; the control that puts fix σ in every argument fails (witness, Ex. 2.58/2.59 block).

## 3. F-structured relations (Exercise 2.59)

*Source-stated.* Rel^[m] = ℘ □ L<m> and Rel_F^[m] = ℘ □ F<m>; asked: (a) fix Rel^[m][σ] = 2^{Σ_{i₁, …, i_m ≥ 1} i₁⋯i_m σ_{i₁}⋯σ_{i_m}/[i₁, …, i_m]}, (b) fix Rel_F^[m][σ] = 2^{(1/ω) Σ_{d|ω} φ(ω/d) Z_{F_m}(f_d, f_{2d}, …)}, with f_k = fix σ^k = Σ_{d|k} dσ_d and ω the order of σ (p. 73).

*Independently proved.* By Proposition 2.42 and fix ℘[τ] = 2^{c(τ)}, fix (℘ □ G)[σ] = 2^{c(G[σ])}, so both parts are cycle counts.

- **(a)** L<m>[U] ≅ U^m with the diagonal action (§2). An m-tuple of cycles of σ with lengths i₁, …, i_m spans i₁⋯i_m words, permuted by σ in orbits of size [i₁, …, i_m]; there are σ_{i₁}⋯σ_{i_m} such ordered tuples (a cycle may repeat). Summing gives the exponent. True as stated.
- **(b)** The cycles of F<m>[σ] are the orbits of ⟨σ⟩, of order ω, so by Burnside c(F<m>[σ]) = (1/ω) Σ_{j=0}^{ω−1} fix F<m>[σ^j]. If gcd(j, ω) = d then σ^j generates the same subgroup as σ^d, hence has the same powers' fixed-point counts, and φ(ω/d) values of j share each d (j = 0 counts with d = ω). By 2.58 a, fix F<m>[σ^d] = Z_{F_m}(f_d, f_{2d}, …). True as stated, with f_k = Σ_{d|k} dσ_d the standard count of fixed points of σ^k. For F = L, (a) and (b) are two expressions of the same number.

*Computational evidence:* both formulas against direct cycle counts of F<m>[σ] over the ranges of §2 (witness).

## 4. Boundaries and what is open

- m = 0: C^[0] = E; F<0> = |F[∅]|·E; Rel_F^[0] = ℘ □ F<0> = 2^{|F[∅]|}·E. *Independently proved*, and inside the witness ranges.
- For 1 ≤ n ≤ m, C^[m][n] = ∅ while ℘ □ ℘^[m+1] has the single empty family: the E·C^[m] form absorbs it as the all-uncovered summand.
- *Unknown.* A closed form for N(ℓ₁, …, ℓ_r), hence for P_m with m ≥ 2, beyond the support formula; whether the bll-1998 text states Exercise 2.57 a with the E factor; the content of reference [74].
