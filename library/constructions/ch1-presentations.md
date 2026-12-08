# Ways of presenting a species: the general definition, algorithms, operations, functional equations, figures (bll-2013 §1.1.1, §1.1.4–§1.1.7, Remark 1.5)

- **id:** `ch1-presentations`
- **kind:** construction (a package: the five recursive species of §1.1.6 as unique solutions of guarded equations, with explicit natural isomorphisms and series; the algorithmic species of §1.1.4; the operation-built species of §1.1.5; polygons, §1.1.7; Remark 1.5 made exact)
- **notation:** F[U] the F-structures on a finite set U, σ·s = F[σ](s). "F = G" is the source's *combinatorial equality*, i.e. an isomorphism F ≃ G of species (Def. 1.17 and the convention on p. 21), not identity. For a construction H on species, H(Y) is the species obtained by applying it to Y. Y_{⊊U} is the data of Y on the proper subsets of U and the transports between them. Z_F is the cycle index; for Z_F involving x₁ only, F is *rigid* (every F-structure has trivial automorphism group). 𝒫 (script) is commutative parenthesizations (§1.1.6); P (italic) is polygons (§1.1.7): the page images show two distinct glyphs, and the extracted text merges them.
- **standing:** mixed, marked per assertion. Finite checks in research/species-foundations/ch1-section-1-1/witness.py (126 933 checks, 0 failures, about 7 s; six named mutations, each detected) and cancellation.py (§8). §4–§6 are an independent concurrent derivation agreeing with [species-descriptions](../laws/species-descriptions.md), merged first; that is a second computation, not a review. No second reader.
- **statement:** (1) Each equation of §1.1.6, A = X·E(A), L = 1 + X·L, A_L = X·L(A_L), B = 1 + X·B², 𝒫 = X + E₂(𝒫), is *guarded*: H(Y)[U] depends only on Y_{⊊U}. Every guarded equation has a solution, and between any two solutions F ≅ H(F), G ≅ H(G) there is exactly one isomorphism commuting with the structure maps; it is built by recursion on |U|. (2) The named species satisfy their equations by explicit natural isomorphisms (§2), so each is *the* solution in this sense. (3) Series: |A[n]| = n^{n−1}; |L[n]| = n!; |A_L[n]| = n!·Cat_{n−1}; |B[n]| = n!·Cat_n; |𝒫[n]| = (2n − 3)!! (n ≥ 2); L, A_L and B are rigid, so Z_L = 1/(1 − x₁), Z_{A_L} = (1 − √(1 − 4x₁))/2 and Z_B = (1 − √(1 − 4x₁))/(2x₁); A and 𝒫 are not, with Z_A = x₁ exp Σ_k Z_A(x_k, x_{2k}, …)/k and Z_𝒫 = x₁ + ½(Z_𝒫² + Z_𝒫(x₂, x₄, …)). (4) The uniqueness in (1) is not uniqueness of the isomorphism alone: L, A_L and B have non-identity natural automorphisms (reversal, child-order reversal, left–right mirror). (5) The algorithmic species B of §1.1.4 (nested triples with ∅ for the empty tree) is the term solution of B = 1 + X·B², and its transport by renaming letters is functorial; Figure 1.7 and the transported example are B-structures. (6) §1.1.5's examples hold (agreeing with species-descriptions §3). (7) Polygons on n ≥ 3 points: |P[n]| = (n − 1)!/2, one type per n, and an explicit dihedral cycle index; forgetting orientation is a natural 2-to-1 map C_{≥3} → P, yet C_{≥3} and 2·P are equipotent and not isomorphic. The source does not say what a polygon on 0, 1 or 2 points is. (8) Remark 1.5 holds exactly (agreeing with species-descriptions §5). (9) G·F ≅ G·H ⇒ F ≅ H whenever the lowest non-empty component of G is a free S_k-set (G = X in particular), settling the first case species-descriptions §3 leaves open; the general G[∅] = ∅ case stays open here (settled in general, for every G ≠ 0, by [product-cancellation](../laws/product-cancellation.md), 8 December 2026).
- **hypotheses:** Definition 1.3. Substitution F(G) only for G[∅] = ∅ (Theorem 2.15's hypothesis); every equation here meets it automatically (§1). Guardedness as defined in §1. Polygons: n ≥ 3 by convention (§5).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, re-fetched and verified 7 December 2026), read in extracted text, with printed pp. 9, 12, 13 image-checked at 90 dpi (leaves 13, 16, 17; printed page = PDF leaf − 4): §1.1.1 with Definition 1.3, (1.3), (1.4) and Definition 1.4 (p. 9); §1.1.4 with Figure 1.7 and the transported example (pp. 11–12); §1.1.5 (p. 12); §1.1.6 (pp. 12–13); §1.1.7 with Figure 1.8 and Remark 1.5 (p. 13); the cross-reference on p. 14; Def. 1.17 and the convention "F = G in place of F ≃ G" (p. 21); Exercises 1.2 (p. 23), 1.10, 1.12, 1.19 (p. 24); Example 2.7 (p. 31); Examples 2.12, 2.13 on ballots (pp. 35–36); Theorem 2.15 and Definition 2.16 (p. 39). `bll-1998` was not read (no freely available copy): whether it proves these characterisations, and how its implicit species theorem is stated, is unknown.
- **dependencies:** [species-descriptions](../laws/species-descriptions.md) (§2–§5: the same §1.1.4, §1.1.5, §1.1.7 and Remark 1.5 material, derived concurrently; §3 cancellation for G[∅] ≠ ∅, extended in §8 here), [species-axioms-and-cycle-types](../laws/species-axioms-and-cycle-types.md) (§1 transport is bijective, Ex. 1.2; §2 species as families of S_n-sets, used for Remark 1.5), [ch1-exercises](../laws/ch1-exercises.md) §1 (§1.1.2 and §1.1.3, the species by axioms and the explicit species, not repeated here), [associated-series](../laws/associated-series.md) (Z_C, Z_E, Z_S used), [sum-and-product](../laws/sum-and-product.md) (S = E·Der, ballots), [substitution-exercises](../laws/substitution-exercises.md) (plethysm, Theorem 2.15 c used as source-stated), [newton-iteration-virtual-species](../laws/newton-iteration-virtual-species.md) and [newton-iteration-strahler](../laws/newton-iteration-strahler.md) (how fast iteration of these equations converges, not repeated).

## 1. Guarded equations have unique solutions (§1.1.6)

*Independently proved.* §1.1.6 says the five species are "described or characterized recursively by functional equations" (p. 12) and gives no argument; the convention that "=" means isomorphism is introduced only on p. 21. A characterisation needs two things: the species satisfies the equation, and every solution is isomorphic to it.

**Guarded.** Call a construction H on species *guarded* if, for every finite U, the set H(Y)[U] and the transports H(Y)[σ] for σ : U → V are built from Y_{⊊U} alone, naturally: a natural transformation φ : Y → Y′ defined only on proper subsets already determines H(φ)_U, and H(φ)_U is a bijection when every φ_V (V ⊊ U) is.

**The five equations are guarded.** An X·E(Y)-structure on U is a point r ∈ U with a set of Y-structures on the blocks of a partition of U − {r}; every block is a proper subset. X·L(Y): the same with the blocks ordered. 1 + X·Y: on ∅ the 1-structure, otherwise r with a Y-structure on U − {r}. 1 + X·Y²: r with an ordered pair of Y-structures on (U₁, U₂), U₁ + U₂ = U − {r}, either part possibly empty. X + E₂(Y): on a singleton the X-structure; otherwise an unordered pair of Y-structures on the two blocks of a 2-block partition of U, both non-empty and proper. Substitution into E, L, E₂ is defined only when Y[∅] = ∅ (Theorem 2.15's hypothesis, p. 39); each equation forces it for any solution, since X·(anything)[∅] = ∅ and E₂(Y)[∅] has no 2-block partition of ∅ to use.

**Existence.** Define T[U] := H(T_{⊊U})[U] by recursion on |U|, with transports likewise. Then T = H(T) as an identity of species: the *term solution*.

**Uniqueness with a canonical isomorphism.** Let α : F → H(F) and β : G → H(G) be isomorphisms. Define θ_U : F[U] → G[U] by recursion on |U|:

  θ_U = β_U⁻¹ ∘ H(θ_{⊊U})_U ∘ α_U.

This is well-founded because H(θ)_U uses θ only on proper subsets. By induction on |U|: θ_U is a composite of bijections, hence a bijection; it is natural because α, β and H(θ_{⊊U}) are (for σ : U → V, H(θ)_V ∘ H(F)[σ] = H(G)[σ] ∘ H(θ)_U by functoriality of H applied to the natural family θ on smaller sets). It satisfies β ∘ θ = H(θ) ∘ α by construction, and any natural ψ with β ∘ ψ = H(ψ) ∘ α equals θ, by the same induction. So every two solutions are isomorphic, and the isomorphism is unique once it is required to respect the structure maps.

**Without guardedness the conclusion fails.** Y = Y has every species as a solution; Y = 1 + Y² has none (|Y[∅]| = 1 + |Y[∅]|² has no solution in ℕ). *Remark, not a source claim:* if the hypothesis Y[∅] = ∅ were dropped for 𝒫 and E₂(Y)[∅] read naively as the 2-subsets of Y[∅], the constant term would satisfy m = C(m, 2), whose solutions are 0 and 3; substitution's hypothesis is what rules out the spurious value.

The implicit species theorem of `bll-1998` (not read) is not compared here; the argument above uses only guardedness, which also covers B = 1 + X·B², whose right-hand side has a non-zero constant term.

## 2. The five species and their isomorphisms

*Independently proved*, with *computational evidence* for every isomorphism (bijective, inverse, natural under all σ ∈ S_n for n ≤ 4 and twelve random σ at n = 5, n ≤ 5), and for the canonical isomorphism θ to the term solution built from the equation alone (n ≤ 5).

| species (p. 13) | structure on U, generated independently in the witness | α : F → H(F) | inverse |
|---|---|---|---|
| A, rooted trees, A = X·E(A) | a root r and a parent function on U − {r} without cycles | (r, {subtree at c : c a child of r}) | attach each subtree's root to r |
| L, linear orders, L = 1 + X·L | an ordering u₁ … u_n | ∅ ↦ the 1-structure; (u₁, u₂ … u_n) | prepend |
| A_L, ordered rooted trees, A_L = X·L(A_L) | a rooted tree with a linear order on each vertex's children | (r, (subtrees at the children of r, in order)) | attach, keeping the order |
| B, binary rooted trees, B = 1 + X·B² | ∅ on ∅; otherwise a root and, for each other vertex, a parent and a side L or R, each (parent, side) used once, without cycles | ∅ ↦ 1; (r, (left subtree, right subtree)), an empty side giving the empty tree | attach left and right |
| 𝒫, commutative parenthesizations, 𝒫 = X + E₂(𝒫) | the set of clusters formed by repeatedly merging two current clusters, starting from the singletons (a binary hierarchy on U) | singleton ↦ X; otherwise {restriction to U₁, restriction to U₂}, U₁, U₂ the two maximal proper clusters | union of the two hierarchies with U |

Each α is natural because it is defined from the structure without naming elements (the subtrees at the children of the root, the first element, the two maximal proper clusters), and σ carries each of these to the corresponding item of σ·s. For 𝒫, the two maximal proper clusters partition U: U was formed by merging exactly two clusters, and every other cluster lies inside one of them by laminarity.

**Counts and series.** *Computational evidence* (labelled counts n ≤ 6 for L, A, 𝒫 and n ≤ 5 for A_L, B; cycle indices compared term by term through weighted degree 6 or 5, fixed-point counts of the independently generated structures against the equation solved by plethysm, Definition 2.16; type series to degree 6). *Independently derived* from the equations by Theorem 2.15 (source-stated):

| | F(x) | f_n | F̃(x) (first terms) |
|---|---|---|---|
| A | A = x e^{A} | n^{n−1} | 1, 1, 2, 4, 9, 20 (n = 1 … 6) |
| L | 1/(1 − x) | n! | 1 for every n |
| A_L | (1 − √(1 − 4x))/2 | n!·Cat_{n−1} | Cat_{n−1}: 1, 1, 2, 5, 14, 42 |
| B | (1 − √(1 − 4x))/(2x) | n!·Cat_n | Cat_n: 1, 1, 2, 5, 14, 42, 132 (n = 0 … 6) |
| 𝒫 | 1 − √(1 − 2x) | (2n − 3)!! for n ≥ 2, 1 for n = 1 | 1, 1, 1, 2, 3, 6 (n = 1 … 6) |

The 𝒫 type series satisfies 𝒫̃(x) = x + ½(𝒫̃(x)² + 𝒫̃(x²)), from Z_{E₂} = ½(x₁² + x₂).

**Rigidity.** *Independently proved.* In a binary tree an automorphism fixes the root (the only vertex without parent), hence maps the left child to the left child and the right to the right; by induction on the subtrees it is the identity. The same argument with ordered children gives A_L, and with the first element gives L. A species is rigid exactly when fix F[σ] = 0 for σ ≠ id, i.e. when Z_F involves x₁ only; so Z_B = B(x₁), Z_{A_L} = A_L(x₁), Z_L = L(x₁), and F̃ has coefficients f_n/n!. A and 𝒫 have structures with non-trivial automorphisms from n = 3 and n = 2 respectively (two leaves under one parent; the parenthesization {a, b}, fixed by exchanging a and b), and their cycle indices involve x₂.

## 3. The isomorphism between solutions is not unique without the structure maps

*Independently proved; computational evidence for B (n ≤ 4, all σ).* Reversal of a linear order, reversal of every child order in an ordered rooted tree, and exchange of left and right at every vertex of a binary tree are natural automorphisms, not the identity for n ≥ 2. So "the species B is the solution" holds up to an isomorphism that is unique only among those commuting with α and β (§1); composing θ with the mirror gives another natural isomorphism that does not.

## 4. Algorithmic description (§1.1.4) and operation-built species (§1.1.5)

*Independent concurrent derivation.* [species-descriptions](../laws/species-descriptions.md) §2–§3 (merged 7 December 2026 as #58, derived without sight of this record and vice versa) proves the algorithmic B a species with B ≅ 1 + X·B², asymmetric, Z_B = Σ Cat(n) x₁ⁿ; reads Figure 1.7 as (left, root, right); and treats E³, 1 + E₊ = E, E·Der = S, H = L(A) and Bal = L(E₊). This record agrees with every one of those verdicts and adds:
- The algorithmic B is exactly the *term solution* of B = 1 + X·B² (§1), and the canonical isomorphism of §1 identifies it with the axiomatic binary trees of §2 (witness: unfold bijective onto the terms generated from the equation alone, n ≤ 5). This is why B[∅] holds the empty tree and |B[n]| = n!·Cat_n: every vertex has a left and a right slot, each possibly empty.
- E³ ≅ 3-colourings by (U₁, U₂, U₃) ↦ (u ↦ i for u ∈ U_i), checked natural n ≤ 5; Z_H = 1/(1 − Z_A) and Z_Bal = 1/(2 − Z_E) from fixed points of independently generated lists, through degree 5; ordered Bell numbers 1, 1, 3, 13, 75, 541, 4683.

## 5. Polygons (§1.1.7)

*Independent concurrent derivation, agreeing with* [species-descriptions](../laws/species-descriptions.md) §4 on every point: polygons as edge sets of Hamiltonian cycles, none on ≤ 2 points (the source gives no convention, and Example 2.7, p. 31, writes P = P₀ + P₁ + P₂ + … without deciding it); |P[n]| = (n − 1)!/2; one type per n ≥ 3; Z_{P_n} = Z(D_n) = (1/2n) Σ_{d|n} φ(d) x_d^{n/d} + ½ x₁ x₂^{(n−1)/2} (n odd) or ¼(x₂^{n/2} + x₁² x₂^{(n−2)/2}) (n even); forgetting orientation C_{≥3} → P natural and 2-to-1; C_{≥3} and 2·P equipotent and not isomorphic (at n = 3, (x₁³ + 2x₃)/3 against (x₁³ + 3x₁x₂ + 2x₃)/3). Here the counts are checked n ≤ 7, the cycle index through degree 6, and a mutation halving the reflection terms wrongly is detected.

## 6. Remark 1.5: species are functors 𝔹 → 𝔼

*Independent concurrent derivation, agreeing with* [species-descriptions](../laws/species-descriptions.md) §5: Definition 1.3 is the definition of a functor 𝔹 → 𝔼; every such functor sends arrows to bijections (Ex. 1.2), so it factors through 𝔹; Def. 1.17's isomorphism (p. 21) is a natural isomorphism; 𝔹 is equivalent to its skeleton, so species are, up to equivalence, families of finite S_n-sets ([species-axioms-and-cycle-types](../laws/species-axioms-and-cycle-types.md) §2). One use of non-invertible natural transformations already occurs in this record: the 2-to-1 map C_{≥3} → P of §5.

## 7. Locators and text observations

*Source-stated, confirmed against the page:* every identifier in the sources line is where it is cited. *Observations, typographical, not mathematical errata:*
- p. 14: "(See Exercise 1.12)" is given for the fact that transports are bijections; p. 9 cites Exercise 1.2 for the same fact, and Exercise 1.12 (p. 24) asks instead that the type series of Par and S coincide. Exercise 1.2 is meant. (Extracted text; p. 14 not image-checked.)
- p. 24: Exercise 1.10 labels both of its parts "a)" (extracted text).
- p. 11: an index-macro fragment, "emptyspecies!empty species", appears in the running text; p. 10 "thesagittal", p. 13 "oflinear" (the last image-checked).
- p. 13: 𝒫 (commutative parenthesizations) and P (polygons) are distinct glyphs on the page; plain-text extraction merges them.

## 8. Cancellation of a factor with an empty constant term

[species-descriptions](../laws/species-descriptions.md) §3 proves G·F ≅ G·H ⇒ F ≅ H when G[∅] ≠ ∅ and leaves G[∅] = ∅ open, the first case being G = X. *Independently proved here:* cancellation holds whenever the lowest non-empty component of G is a free S_k-set (every G-structure of minimal size k has trivial automorphism group), in particular for G = X, Xᵏ, L_k, or any rigid G ≠ 0.

*Proof.* Let k be least with G_k ≠ ∅, and G_k ≅ m·S_k (m ≥ 1 free orbits). As S_{n+k}-sets,

(G·F)_{n+k} = Ind_{S_k × S_n}^{S_{n+k}}(G_k × F_n) ⊔ R_n, R_n = ⊔_{j > k} Ind_{S_j × S_{n+k−j}}^{S_{n+k}}(G_j × F_{n+k−j}),

and R_n depends, up to isomorphism, only on F₀, …, F_{n−1}. Writing F_n ≅ ⊔_K a_K · S_n/K over conjugacy classes of subgroups K ≤ S_n, the first term is m · ⊔_K a_K · S_{n+k}/K̂, where K̂ is K acting on the last n of n + k points and fixing the first k. *Claim:* K̂ and K̂′ conjugate in S_{n+k} implies K and K′ conjugate in S_n. If g K̂ g⁻¹ = K̂′, then g maps Fix(K̂) onto Fix(K̂′), and both contain the first k points [k]. Choose a permutation π of Fix(K̂′), identity elsewhere, with π(g(i)) = i for i ∈ [k]. π commutes with every element of K̂′, which acts trivially on Fix(K̂′), so h = πg also satisfies h K̂ h⁻¹ = K̂′, and h fixes [k] pointwise; h restricted to the last n points conjugates K to K′ in S_n. So the multiplicities a_K are read off from those of (G·F)_{n+k} once R_n is removed (multiplicities of orbit types add under ⊔). By induction on n, from F₀ (n = 0, R₀ = ∅), G·F ≅ G·H gives F_n ≅ H_n for every n, and isomorphisms of S_n-sets assemble into a species isomorphism.

*Computational evidence:* for every conjugacy class of subgroups K of S_n, n ≤ 4, the induced classes in S_{n+1} (G = X) and S_{n+2} (G = X²) are distinct (1, 1, 2, 4, 11 classes). The same injectivity holds, without proof here, for the single non-free orbits G_k = E₂ (n ≤ 4), E₃ and C₃ (n ≤ 3), so the general G[∅] = ∅ case is *open*, with no counterexample in that range (research/species-foundations/ch1-section-1-1/cancellation.py).

*Settled later (8 December 2026).* The general case holds: G·F ≅ G·H ⇒ F ≅ H for every G ≠ 0, by unique factorisation of molecular species into atomic ones, which embeds the species semiring in a graded polynomial domain ([product-cancellation](../laws/product-cancellation.md) Theorem 3; its witness W5 checks full rank of M ↦ G_k·M for every G_k with at most two orbits, k + m ≤ 6, including E₂, E₃, C₃). The proof above remains the direct argument for a free lowest component.

## 9. Not done

- §1.1.2 and §1.1.3 are in [ch1-exercises](../laws/ch1-exercises.md) §1 and not repeated.
- A precise statement of guardedness as a property of a syntax of constructions (which combinations of +, ·, ∘ and the derivative are guarded) is given here only for the five equations; *unknown* in general beyond the informal criterion "every occurrence of Y is applied to proper subsets".
- How `bll-1998` states and proves the implicit species theorem, and whether it records the non-uniqueness of §3: unknown (not read).
