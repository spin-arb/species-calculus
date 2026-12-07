# Structured words, structured relations and pure complexes

- **id:** `structured-words-and-complexes`
- **kind:** law (a fixed-point theorem for F-structured words with closed labelled, type and cycle-index series; the fixed-point exponent of F-structured relations; pure complexes as a functorial composite, corrected; solutions of `bll-2013` Exercises 2.57–2.59)
- **notation:** F □ G functorial composition (`bll-2013` Definition 2.40, p. 55; [functorial-composition](functorial-composition.md)). ℘ subsets, ℘^[k] k-subsets, E sets, E₊ nonempty sets, L linear orders, C cyclic orders, S permutations, E^• = X·E. Φ[m, V] the maps [m] → V. For a permutation σ: σ_k its number of k-cycles, c(σ) its number of cycles, ω = ω(σ) its order, f_k = fix σ^k = Σ_{d|k} d σ_d, φ Euler's function. Z_{F_m} is the degree-m part of the cycle index (`bll-2013` Definition 1.11, p. 17): Z_{F_m}(x₁, x₂, …) = (1/m!) Σ_{β ∈ S_m} fix F[β] Π_k x_k^{β_k}. Types are isomorphism classes (unlabelled structures). F × G is the Cartesian product ([cartesian-product](cartesian-product.md)).
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** (1) **Words.** For every species F and m ≥ 0, fix F^<m>[σ] = Z_{F_m}(f₁, f₂, …) (Exercise 2.58 a), by a fixed-orbit lemma for commuting actions. Consequently Z_{F^<m>} = Z_{F_m}(θ₁, θ₂, …) Z_E with the commuting diagonal operators θ_k = Σ_{d|k} d x_d ∂/∂x_d; F^<m> ≅ F^<m>₊ · E (letters used, letters unused); F^<m>(x) = Σ_n Z_{F_m}(n, n, …) x^n/n! = e^x Σ_k b_{m,k} x^k/k! and F̃^<m>(x) = (1 − x)⁻¹ Σ_k a_{m,k} x^k, where b_{m,k} and a_{m,k} are the numbers of types of size m of F × E₊^k and of F × E_k(E₊) (F-structures with an ordered, respectively unordered, partition into k blocks) (Exercise 2.58 b). (2) **Relations.** fix Rel_F^[m][σ] = 2^{(1/ω) Σ_{d|ω} φ(ω/d) Z_{F_m}(f_d, f_{2d}, …)} (Exercise 2.59 b), and for F = L this exponent equals Σ_{i₁,…,i_m} i₁⋯i_m σ_{i₁}⋯σ_{i_m}/lcm(i₁, …, i_m) (Exercise 2.59 a). (3) **Complexes.** Exercise 2.57 a is false as stated: C^[m] ≇ ℘ □ ℘^[m+1], already on a one-element set for every m. The corrected law is E · C^[m] ≅ ℘ □ ℘^[m+1] (C^[m] is the species of coverings by (m+1)-subsets, through facets). Hence fix (E · C^[m])[σ] = 2^{P_m(σ)} with P_m(σ) = c(℘^[m+1][σ]), while fix C^[m][σ] = Σ_W (−1)^{c(σ|U∖W)} 2^{P_m(σ|W)} over σ-stable W ⊆ U is not a power of 2 in general (41 for the identity of a 4-set, m = 1), so Exercise 2.57 b also fails for C^[m] as stated. P_m has total degree m + 1 and integral coefficients in the basis of products of binomials Π_i C(σ_i, M_i), but not in the monomial basis for m ≥ 1 (P_m(n, 0, 0, …) = C(n, m+1)); it has infinitely many monomials, so "P_m ∈ ℤ[σ₁, σ₂, …]" holds only in a loosened sense and only for m = 0.
- **hypotheses:** species of structures (finite sets and bijections, F[U] finite); m ≥ 0; no hypothesis on F[∅].
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9): Definition 1.11 (p. 17); §2.3.2, Cartesian product of species of structures (pp. 51–55: Definition 2.35, Remark 2.36, Example 2.37, Proposition 2.38, Example 2.39); §2.4 (Definition 2.40, p. 55; Example 2.45, p. 57); Exercises 2.50 a (p. 71), 2.56 a (p. 72), 2.57, 2.58, 2.59 (pp. 72–73). Exercises 2.57–2.59 were read in the page image (PDF leaves 76–77) as well as in extracted text; the rest in extracted text only. Reference [74], cited by Exercise 2.58, is not admitted and was not read. `bll-1998` is not freely available and was not consulted: whether it states, corrects or omits any of these exercises is *unknown*.
- **dependencies:** [functorial-composition](functorial-composition.md) §2.6 (the covering argument, reused for complexes) and §5 (the cycle-count recursion c(β) = (1/ω) Σ_{d|ω} φ(ω/d) fix β^d, Exercise 2.50 a, with its proof); [cartesian-product](cartesian-product.md) (which covers §2.3.2); finite checks in [witness.py](../../research/structural-operations/structured-words-and-complexes/witness.py) (2131 checks, 0 failures, about 1 s); log in [log.md](../../research/structural-operations/structured-words-and-complexes/log.md).

## 1. §2.3.2 by locator

*Source-stated.* §2.3.2 (pp. 51–55) defines the Cartesian product F × G (Definition 2.35), contrasts it with the product F · G (Remark 2.36, Example 2.37), states its series laws (Proposition 2.38, proof left as an exercise) and computes C × ℘ (Example 2.39). Every one of these is recorded, with proofs where the source leaves them, in [cartesian-product](cartesian-product.md) §§1–5, which cites the section by its definitions and page numbers. Nothing further is asserted here.

## 2. F-structured words (Exercise 2.58)

*Source-stated (Exercise 2.58, pp. 72–73).* F^<m>[V] = (F[m] × Φ[m, V])/S_m, the orbits of β·(s, ϕ) = (F[β]s, ϕ ∘ β⁻¹); a bijection σ : V → V′ acts by (s, ϕ) ↦ (s, σ ∘ ϕ). L^<m>, E^<m> and C^<m> are named the species of words, abelian words and circular words of length m.

*Independently proved.* The transport is well defined on orbits and functorial, because post-composition with σ commutes with the S_m-action (σ ∘ (ϕ ∘ β⁻¹) = (σ ∘ ϕ) ∘ β⁻¹). For F = L the map [(s, ϕ)] ↦ ϕ ∘ s (reading s ∈ L[m] as a bijection [m] → [m], the order s(1) < … < s(m)) is well defined (β·(s, ϕ) gives (ϕ ∘ β⁻¹) ∘ (β ∘ s) = ϕ ∘ s), bijective (S_m acts freely and transitively on L[m], so each orbit has exactly one representative with s the identity, and that representative is ϕ itself) and natural (σ ∘ ϕ ∘ s), so L^<m>[V] ≅ V^m = (E^•)^{×m}[V], and Rel^[m] = ℘ □ L^<m> agrees with Example 2.45 (p. 57). *Computational evidence:* m, n ≤ 3 (witness).

### 2.1 Fixed points (Exercise 2.58 a)

**Fixed-orbit lemma.** *Independently proved.* Let a finite group G act on a finite set X and let a permutation τ of X commute with the action. An orbit O is τ-stable (τO = O, equivalently a fixed point of the induced permutation of X/G) exactly when τx ∈ Gx for one, hence every, x ∈ O. The number of τ-stable orbits is (1/|G|) · |{(β, x) ∈ G × X : τx = βx}|. Proof: for x in a τ-stable orbit, {β : βx = τx} is a coset of Stab(x), of size |Stab(x)|, and summing over x ∈ O gives |O| · |Stab(x)| = |G|; for x in an unstable orbit the set is empty. (τ = identity is Burnside's lemma.)

**Theorem 1.** *Independently proved.* For every species F, m ≥ 0 and permutation σ of a finite set V, fix F^<m>[σ] = Z_{F_m}(f₁, f₂, f₃, …), f_k = fix σ^k.

Apply the lemma with G = S_m, X = F[m] × Φ[m, V], τ = σ ∘ —. A pair (β, (s, ϕ)) is counted when F[β]s = s and σ ∘ ϕ = ϕ ∘ β⁻¹. The first condition contributes fix F[β] choices of s. For the second, follow a cycle i₀, i₁ = β⁻¹(i₀), …, i_k = i₀ of β⁻¹ (whose cycle type is that of β): the condition reads ϕ(i_{j+1}) = σ(ϕ(i_j)), so ϕ(i_j) = σ^j(v) with v = ϕ(i₀), and closing the cycle requires σ^k(v) = v. Hence each k-cycle of β contributes f_k independent choices, and the count is (1/m!) Σ_β fix F[β] Π_k f_k^{β_k} = Z_{F_m}(f₁, f₂, …). Boundary: m = 0 gives F^<0> = |F[∅]| · E and Z_{F_0} = |F[∅]|; V = ∅ gives f_k = 0 and the constant term of Z_{F_m}, which is 0 for m ≥ 1 (every monomial has positive degree) and |F[∅]| for m = 0, as it must.

*Computational evidence.* Theorem 1 for F ∈ {L, E, C, S, ℘, E^•}, m ≤ 4 (S: m ≤ 3), |V| ≤ 3 and every σ, orbits computed by brute force, where |F[m]| · n^m · m! ≤ 300 000 (witness §2.58 a).

### 2.2 Series (Exercise 2.58 b)

**Cycle index.** *Independently proved.* Let θ_k = Σ_{d|k} d x_d ∂/∂x_d. On a monomial x^σ = Π_d x_d^{σ_d} it acts diagonally with eigenvalue Σ_{d|k} d σ_d = fix σ^k, so the θ_k commute and Z_{F_m}(θ₁, θ₂, …) is a well-defined operator. Since Z_E = Σ_n (1/n!) Σ_{σ ∈ S_n} x^σ, Theorem 1 gives

Z_{F^<m>} = Σ_n (1/n!) Σ_σ Z_{F_m}(fix σ, fix σ², …) x^σ = Z_{F_m}(θ₁, θ₂, θ₃, …) Z_E.

**Labelled series.** *Independently proved.* With σ the identity of [n], f_k = n for every k, so |F^<m>[n]| = Z_{F_m}(n, n, …), and F^<m>(x) = Σ_n Z_{F_m}(n, n, …) x^n/n!. A closed form: an F^<m>-structure on V determines the set W = ϕ([m]) of letters it uses (constant on orbits, and σ-equivariant), so F^<m> ≅ F^<m>₊ · E, with F^<m>₊[W] the orbits whose ϕ is onto W, by the natural map [(s, ϕ)] ↦ (W, [(s, ϕ)], V ∖ W). An orbit of (s, ϕ) with ϕ onto [k] is the same as an S_m-orbit of pairs (s, ordered partition of [m] into k nonempty blocks ϕ⁻¹(1), …, ϕ⁻¹(k)), that is a type of size m of F × E₊^k (E₊^k the k-fold product, ordered partitions into k nonempty blocks). Writing b_{m,k} for their number, |F^<m>₊[k]| = b_{m,k}, so

|F^<m>[n]| = Σ_k C(n, k) b_{m,k}, F^<m>(x) = e^x Σ_{k=0}^{m} b_{m,k} x^k/k!,

and Z_{F_m}(n, n, …) is a polynomial in n of degree at most m with these b_{m,k} as its forward differences at 0.

**Type series.** *Independently proved.* The types of F^<m> on an n-set are the S_m × S_n-orbits on F[m] × Φ[m, [n]]. Send the orbit of (s, ϕ) to the S_m-orbit of (s, π), π the partition of [m] into the nonempty fibres of ϕ. This is well defined, and injective: if (s, π) and (s′, π′) are S_m-related, the remaining datum is an injection of the blocks into [n], and S_n acts transitively on injections of a k-set into [n] (k ≤ n). It is onto the pairs with at most n blocks. So the number of types on an n-set is Σ_{k ≤ n} a_{m,k}, a_{m,k} the number of types of size m of F × E_k(E₊), and

F̃^<m>(x) = (1 − x)⁻¹ Σ_{k=0}^{m} a_{m,k} x^k.

By Burnside's lemma, the number of types of size m of a Cartesian product F × G is (1/m!) Σ_β fix F[β] fix G[β] = Σ_{λ ⊢ m} f_λ g_λ / z_λ, the Hall inner product of Z_{F_m} and Z_{G_m}; so a_{m,k} = ⟨Z_{F_m}, Z_{E_k(E₊)}⟩ and b_{m,k} = ⟨Z_{F_m}, Z_{E₊^k}⟩ in degree m. Example: F = E gives a_{m,k} = p(m, k), the partitions of m into k parts, so Ẽ^<m>(x) = (1 − x)⁻¹ Σ_k p(m, k) x^k counts multisets of size m on n unlabelled letters, as it should.

*Computational evidence.* For the same F and m: |F^<m>[n]| = Z_{F_m}(n, …) = Σ_k C(n, k) b_{m,k}; the type count = Σ_{k ≤ n} a_{m,k}; the surjective part on [k] has b_{m,k} structures (n, k ≤ 3; b_{m,k}, a_{m,k} computed as orbit counts, witness §2.58 b).

## 3. F-structured relations (Exercise 2.59)

*Source-stated (p. 73).* Rel^[m] = ℘ □ L^<m> and, by definition, Rel_F^[m] = ℘ □ F^<m>.

**Theorem 2.** *Independently proved.* fix Rel_F^[m][σ] = 2^{e(σ)}, e(σ) = (1/ω) Σ_{d|ω} φ(ω/d) Z_{F_m}(f_d, f_{2d}, f_{3d}, …), ω the order of σ (Exercise 2.59 b).

A σ-invariant subset of a finite set is a union of cycles of the induced permutation, so fix (℘ □ G)[σ] = 2^{c(G[σ])}. Put β = F^<m>[σ]; β^ω = F^<m>[σ^ω] = identity, so by the cycle-count recursion (`bll-2013` Exercise 2.50 a, p. 71, proved in [functorial-composition](functorial-composition.md) §5) c(β) = (1/ω) Σ_{d|ω} φ(ω/d) fix β^d, and fix β^d = fix F^<m>[σ^d] = Z_{F_m}(fix σ^d, fix σ^{2d}, …) by Theorem 1. Finally fix σ^k = Σ_{d|k} d σ_d, since a point of a d-cycle is fixed by σ^k exactly when d | k. ∎

**Exercise 2.59 a.** *Independently proved.* For F = L, Z_{L_m} = x₁^m, so e(σ) = (1/ω) Σ_{d|ω} φ(ω/d) f_d^m, the number of cycles of σ^{×m} on U^m. Count those cycles directly: choose cycles Z₁, …, Z_m of σ of lengths i₁, …, i_m (Π σ_{i_j} choices, with repetition); σ^{×m} acts on Z₁ × ⋯ × Z_m (i₁⋯i_m points) with every orbit of size lcm(i₁, …, i_m), the order of the action, which is free on each factor; so it has i₁⋯i_m / lcm(i₁, …, i_m) cycles there. Summing gives e(σ) = Σ_{i₁,…,i_m ≥ 1} i₁⋯i_m σ_{i₁}⋯σ_{i_m} / [i₁, …, i_m], the source's bracket being the least common multiple. (The sum is finite at any σ.)

*Computational evidence.* Theorem 2 against a brute-force count of cycles of F^<m>[σ], for F ∈ {L, E, C, S, ℘, E^•}, m ≤ 3, |U| ≤ 4 (within the same size bound), every σ, with f_k = Σ_{d|k} dσ_d checked against fix σ^k; the lcm formula for F = L on the same range; for ℘ □ C^<2>, the invariant subsets counted directly as 2^{cycles} (|U| ≤ 3) (witness §2.59).

## 4. Pure m-complexes (Exercise 2.57)

*Source-stated (pp. 72–73, image-checked).* A simplicial complex on U is a collection C of subsets of U such that {u} ∈ C for every u ∈ U and ∅ ≠ T ⊆ S ∈ C implies T ∈ C; dim S = |S| − 1; C is a pure m-complex when all its maximal simplices have dimension m. The exercise asks to show (a) C^[m] = ℘ □ ℘^[m+1] and (b) fix C^[m][σ] = 2^{P_m(σ₁, σ₂, …)} with P_m ∈ ℤ[σ₁, σ₂, …] a polynomial of total degree m + 1.

**Facets.** *Independently proved.* C ↦ (its maximal simplices) is a natural bijection from C^[m][U] onto the coverings of U by (m+1)-subsets (sets 𝒮 of (m+1)-subsets with ∪𝒮 = U). Forward: every simplex lies in a maximal one, and {u} ∈ C, so the facets cover U; they all have size m + 1 by purity. Inverse: 𝒮 ↦ the nonempty subsets of members of 𝒮, a complex (closed downward; contains each {u} since 𝒮 covers U) whose maximal simplices are exactly 𝒮, because distinct sets of equal size are incomparable. The composites are identities (a complex is the downward closure of its facets). Both maps commute with relabelling. Boundary: on ∅ the empty collection is the unique complex and is pure (no maximal simplices), so |C^[m][∅]| = 1.

**Exercise 2.57 a is false as stated.** *Independently proved.* On a one-element set, ℘ □ ℘^[m+1] has 2^{C(1, m+1)} structures: 2 for m = 0, 1 for m ≥ 1. C^[m] has 1 (the single vertex) for m = 0 and 0 for m ≥ 1 (a pure m-complex on a nonempty set needs a simplex of m + 1 elements). So the two species differ in degree 1 for every m, and agree in degree 0; degree 1 is the smallest counterexample. The discrepancy is the same as in Exercise 2.56 a (p. 72), which the source states correctly with a factor E: a set of (m+1)-subsets need not cover U.

**Corrected law.** *Independently proved.* E · C^[m] ≅ ℘ □ ℘^[m+1]: 𝒮 ↦ (V, the complex generated by 𝒮 on V, U ∖ V) with V = ∪𝒮, natural, with inverse (V, C, W) ↦ facets of C; this is the covering argument of [functorial-composition](functorial-composition.md) §2.6 with ℘^[m+1] in place of ℘₊. Hence 2^{C(n, m+1)} = Σ_k C(n, k) |C^[m][k]| and, by binomial inversion,

|C^[m][n]| = Σ_{i=0}^{n} (−1)^i C(n, i) 2^{C(n−i, m+1)};

for m = 1 these are the graphs without isolated vertices, 1, 0, 1, 4, 41 for n = 0, …, 4.

**Fixed points.** *Independently proved.* fix (E · C^[m])[σ] = fix (℘ □ ℘^[m+1])[σ] = 2^{P_m(σ)} with P_m(σ) = c(℘^[m+1][σ]), the number of orbits of ⟨σ⟩ on (m+1)-subsets. For C^[m] itself, the cycle index of E is invertible with Z_E⁻¹ = exp(−Σ x_k/k), whose coefficient gives the value (−1)^{c(τ)} at a permutation τ; so Z_{C^[m]} = Z_E⁻¹ · Z_{℘□℘^[m+1]} gives

fix C^[m][σ] = Σ_{W σ-stable} (−1)^{c(σ|U∖W)} 2^{P_m(σ|W)}.

This is not a power of 2 in general: for m = 1 and σ the identity of a 4-set it is 41. So Exercise 2.57 b is false for C^[m] as stated, and true, in the sense below, for E · C^[m]. For m = 0, C^[0] = E (the complex of singletons) and the formula gives Σ_r C(c, r)(−1)^{c−r} 2^r = 1.

**What kind of polynomial P_m is.** *Independently proved.* An orbit of ⟨σ⟩ on k-subsets (k = m + 1) meets some r ≤ k distinct cycles Z₁, …, Z_r of σ, in s_j ≥ 1 points each, Σ s_j = k. The number N((i₁, s₁), …, (i_r, s_r)) of orbits meeting a given family of cycles of lengths i_j in s_j points depends only on those data (the action there is a product of rotations). The number of ways to choose the cycles is Π_i σ_i!/((σ_i − M_i)! Π μ!), where M_i is the number of entries of length i and the μ are the multiplicities of equal entries (i, s); this equals Π_i C(σ_i, M_i) · M_i!/Π μ!. Hence

P_m(σ) = Σ N((i₁, s₁), …) Π_i C(σ_i, M_i) · M_i!/Π μ!,

an integral combination of the products of binomials Π_i C(σ_i, M_i) with Σ M_i = r ≤ m + 1, so of total degree at most m + 1; the term r = m + 1, all i = s = 1, is C(σ₁, m+1), so the degree is exactly m + 1. For m = 1 this reads P₁ = Σ_i (⌊i/2⌋ σ_i + i C(σ_i, 2)) + Σ_{i<j} gcd(i, j) σ_i σ_j. Two qualifications of the source's "P_m ∈ ℤ[σ₁, σ₂, …]": (i) P_m(n, 0, 0, …) = C(n, m+1) has leading coefficient 1/(m+1)!, so for m ≥ 1 its monomial coefficients are not all integers (it is integer-valued); (ii) the r = 1 terms N((i, m+1)) σ_i are nonzero for every i ≥ m + 1, so P_m has infinitely many monomials and is a polynomial only in the sense of a formal series of bounded degree, finite at every σ. For m = 0, P₀ = c(σ) = Σ_i σ_i has integer coefficients.

*Computational evidence.* All simplicial complexes on [n], n ≤ 4, enumerated from the definition: the facet bijection (m ≤ 3); the corrected law and the inversion formula on cardinalities; the failure of (a) at n = 1 for m ≤ 3 and agreement at n = 0; fix C^[m][σ] by the alternating formula and fix (E · C^[m])[σ] = 2^{P_m(σ)} for m ≤ 2 and every σ; the binomial-basis formula for P_m against orbit counts for every cycle type with n ≤ 7, m + 1 ≤ 3; the closed P₁ on the same range (witness §2.57).

## 5. Open from here

- *Unknown.* Whether `bll-1998` (its §2.4 exercises) carries Exercise 2.57 with the factor E, or with a different definition of complex that makes (a) true; not consulted.
- *Not attempted.* A natural (not only cardinal) description of F^<m>₊ as a sum of molecular species, and the analogue of Theorem 2 for E^k □ F^<m> (k-coloured relations), which follows by replacing 2 with k.
