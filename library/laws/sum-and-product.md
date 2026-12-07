# Sum and product of species: laws, series, infinite families

- **id:** `sum-and-product`
- **kind:** law (operator definitions with transport; natural isomorphisms with explicit inverses; series identities; a corrected characterisation of multiplicable families; a non-isomorphism)
- **notation:** A species F gives a finite set F[U] for each finite set U and a bijection F[σ] : F[U] → F[V] for each bijection σ : U → V, functorially. F_n is F restricted to cardinality n (F_n[U] = F[U] if |U| = n, else ∅); F₊ = F − F₀ (F₊[∅] = ∅, F₊[U] = F[U] otherwise). "(F)₀ = 1" means F[∅] has exactly one element. 0 is the empty species, 1 the species with one structure on ∅ only, n = 1 + … + 1 (n copies), X the singleton species, E sets, E_k k-sets, L linear orders, S permutations, Der derangements, C cyclic permutations, ℘ subsets, ℘^[k] k-subsets, Bal ballots (ordered set partitions), Bal^[k] ballots with k blocks, S^⟨k⟩ permutations all of whose cycles have length k. F(x), F̃(x), Z_F are the exponential, type and cycle index series. For a permutation σ of cycle type (n₁, n₂, …), fix F[σ] = |{s ∈ F[U] : F[σ](s) = s}| and aut(n₁, n₂, …) = Π_k k^{n_k} n_k!; Z_F = Σ fix F[σ] x₁^{n₁} x₂^{n₂} … / aut, one term per cycle type.
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** (1) Sum and product are associative, commutative and unital up to explicit natural isomorphisms (never identities: F·G and G·F are different sets), 0 absorbs for product, product distributes over sum, and n·F ≅ F + … + F; the passage to F(x), F̃(x), Z_F turns them into + and ×, because fixed points of a product are counted over σ-invariant splittings. (2) Restriction to even and odd cardinalities is the substitution x_k ↦ (−1)^k x_k in Z_F, since that substitution multiplies the degree-n part by (−1)^n. (3) n!·E_n ≅ X^n exactly when n ≤ 1, although both have n! structures on an n-set. (4) Exercise 2.9 b and c are **false as literally stated**: a family whose product is the empty species (some F_i = 0, or infinitely many F_i[∅] = ∅) is multiplicable, yet may violate (i) and make (F_j)_{j∈J} non-multiplicable. A non-empty family is multiplicable iff its product is 0 or the stated conditions (i)–(iii) hold; in the second case (c) holds. (5) S ≅ Π_k S^⟨k⟩ and L ≅ Π_i (1 + X^{2^i}) (binary cutting of a linear order) by explicit natural maps; Bal is **not** isomorphic to Π_n (1 + E_n + E_n² + …), not even equinumerous (13 against 10 on three points), because the product orders only blocks of equal size.
- **hypotheses:** species of structures in the sense of `bll-2013` Definition 1.1 (finite sets, bijections, F[U] finite). Infinite sums require summability (Def. 2.5) and infinite products multiplicability (Ex. 2.9).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text; pp. 35 and 62 also image-checked at 110 dpi: §2.1 introduction and Table 2.1 (pp. 27–29); §2.1.1 Definition 2.1, Remark 2.2 (p. 29), Proposition 2.3, Example 2.4 with (2.2), Definition 2.5 with (2.3)–(2.5) (p. 30), Definition 2.6, Examples 2.7, 2.8, the species n (p. 31); §2.1.2 (2.6), Definition 2.9 (p. 32), Proposition 2.10 (p. 33), Example 2.11 with (2.8) and the derangement formula, n·F, ℘ = E·E, ℘^[k] = E_k·E (pp. 33–35), finite products, Example 2.12 with (2.9), (2.10) (pp. 35–36), Example 2.13 (p. 36); Exercises 2.1 (p. 60), 2.3 (pp. 60–61), 2.4, 2.5, 2.6 (p. 61), 2.7, 2.8, 2.9, 2.10 (p. 62), 2.11, 2.12, 2.13 (p. 63); Theorem 1.13 (p. 18) for F(x) = Z_F(x, 0, 0, …) and F̃(x) = Z_F(x, x², x³, …). `bll-1998` was not consulted.
- **dependencies:** finite checks in [witness.py](../../research/structural-operations/sum-and-product/witness.py) (2688 checks, 0 failures, about 2 s; ranges per section below); unit-by-unit dispositions in [coverage.tsv](../../research/structural-operations/sum-and-product/coverage.tsv). Related: [cartesian-product](cartesian-product.md) §1 (species isomorphism is S_n-set isomorphism in each degree), used in §2.4 below.

## 1. The sum

*Source-stated* (p. 29, Def. 2.1, Remark 2.2). (F + G)[U] is the disjoint union F[U] + G[U], realised as tagged pairs (s, 1), (t, 2) when the two sets meet; transport acts on the untagged component with F[σ] or G[σ]. *Source-stated* (p. 30). Associativity, commutativity and the unit 0 are asserted and left to the reader; Exercise 2.1 a asks for the isomorphisms.

**Ex. 2.1 a.** *Independently proved.* With tags 1, 2:

- **Associativity** α : (F + G) + H → F + (G + H): ((s, 1), 1) ↦ (s, 1); ((t, 2), 1) ↦ ((t, 1), 2); (u, 2) ↦ ((u, 2), 2). The inverse reads the same three clauses backwards; both composites are the identity clause by clause.
- **Commutativity** γ : F + G → G + F swaps the tag 1 ↔ 2; γ∘γ = id.
- **Unit** F + 0 → F, (s, 1) ↦ s (there is no tag-2 element), inverse s ↦ (s, 1); likewise on the left.
- **Naturality.** Each map changes only tags, and transport acts only on the untagged component, so α ∘ ((F+G)+H)[σ] = (F+(G+H))[σ] ∘ α, and likewise for γ and the unit, for every bijection σ : U → V.
- **Boundary.** U = ∅ is not special: the maps are the same clauses on F[∅], G[∅], H[∅].

*Computational evidence.* For F, G, H = C, L, E: bijective, mutually inverse, natural along every permutation of U and a relabelling, |U| ≤ 4 (witness s1:Ex2.1a).

**Prop. 2.3, Ex. 2.1 b.** *Independently proved.* A σ-fixed (F + G)-structure is a σ-fixed F- or G-structure, so fix(F + G)[σ] = fix F[σ] + fix G[σ], whence Z_{F+G} = Z_F + Z_G, and (a), (b) by the specialisations of Theorem 1.13 (p. 18). *Computational evidence:* for (F, G) = (C, L), (E, Der), (℘, Bal), counts, types and Z through degree 5 (s1:Prop2.3).

**Summable families and the canonical decomposition** (Def. 2.5, 2.6, pp. 30–31). *Source-stated:* (Σ F_i)[U] = ∪ F_i[U] × {i}, transport on the first component; F = Σ_n F_n. *Independently proved.* Summability makes (Σ F_i)[U] finite; transport is functorial because it is componentwise; the canonical decomposition F → Σ F_n, s ∈ F[U] ↦ (s, |U|), is natural because transport preserves cardinality. (Ex. 2.2, the summability of the associated series, is treated by a peer record and not repeated here.) *Computational evidence:* the canonical decomposition, for C, Par, Bal, |U| ≤ 5 (s1:Def2.6).

**Example 2.8.** *Source-stated* (p. 31): S = Σ_k S^[k], Par = Σ_k Par^[k] (by number of cycles, of blocks). *Independently proved:* both families are summable since S^[k][U] = ∅ for k > |U| (k ≥ 1) and S^[0][U] = ∅ for U ≠ ∅; the isomorphism tags a structure with its number of cycles or blocks, which transport preserves. *Computational evidence:* Σ_k |S^[k][n]| = n!, n ≤ 5 (s1:Ex2.8).

**The species n** (p. 31). *Source-stated:* n = 1 + … + 1 has n structures on ∅ and none elsewhere, embedding ℕ. *Computational evidence* (s1:n1).

## 2. Even and odd parts (Exercise 2.3, Example 2.4)

**Proposition 2.1.** *Independently proved.* With F_even = F₀ + F₂ + … and F_odd = F₁ + F₃ + …,

Z_{F_even} = ½(Z_F(x₁, x₂, x₃, …) + Z_F(−x₁, x₂, −x₃, …)), Z_{F_odd} = ½(Z_F(x₁, x₂, …) − Z_F(−x₁, x₂, −x₃, …)).

*Argument.* The substitution x_k ↦ (−1)^k x_k multiplies the monomial x₁^{n₁}x₂^{n₂}… by (−1)^{Σ k n_k} = (−1)^n, where n = Σ k n_k is its degree. Every monomial of Z_F of degree n comes from F_n (Z_F = Σ_n Z_{F_n}, by §1). So Z_F ± Z_F(−x₁, x₂, −x₃, …) = 2 Σ_{n even/odd} Z_{F_n}. *Computational evidence:* for E, L, C, Der, ℘, Par, Bal, through degree 5 (s1:Ex2.3).

**Example 2.4, (2.2).** *Source-stated* (p. 30): E = E_even + E_odd, and its three series identities. *Independently proved from Proposition 2.1 with F = E.* (a) Specialising x₁ = x, x_k = 0 (k ≥ 2): e^x = cosh x + sinh x. (b) Specialising x_k = x^k: Z_E(x, x², …) = 1/(1 − x) and Z_E(−x, x², −x³, …) = 1/(1 + x) (the substitution sends x to −x), so Ẽ_even = 1/(1 − x²), Ẽ_odd = x/(1 − x²). (c) Z_E = exp(Σ_{k even} x_k/k)·exp(Σ_{k odd} x_k/k) and the substitution negates only the odd sum, so Z_{E_even} = exp(Σ_{even}) cosh(Σ_{odd}), Z_{E_odd} = exp(Σ_{even}) sinh(Σ_{odd}). *Computational evidence:* all three through degree 5 (s1:(2.2)).

## 3. The product

*Source-stated* (p. 32, Def. 2.9). An (F·G)-structure on U is (f, g) with f ∈ F[U₁], g ∈ G[U₂] for an ordered decomposition U = U₁ + U₂; transport (F[σ|U₁](f), G[σ|U₂](g)). The decomposition is part of the structure: it is recoverable from (f, g) only through the underlying sets, so the realisation used here and in the witness stores ((U₁, U₂), (f, g)) explicitly (this matters for 1·F, where f ∈ 1[∅] carries no labels). *Source-stated* (p. 33): associativity and commutativity up to isomorphism, F·G and G·F not identical, unit 1, absorbing 0, distributivity, left to the reader; Exercise 2.4 asks for them.

**Ex. 2.4 a.** *Independently proved.* Write structures as ((U₁, U₂), (f, g)).

- **Associativity.** (((U₁, U₂), (f, g)), h) on (U₁ + U₂, U₃) ↦ (f, ((U₂, U₃), (g, h))) on (U₁, U₂ + U₃); the inverse regroups the other way. Both composites are the identity because the triple (U₁, U₂, U₃) and (f, g, h) are kept.
- **Commutativity.** ((U₁, U₂), (f, g)) ↦ ((U₂, U₁), (g, f)), an involution. The two sets differ (an ordered pair is not its reverse), which is why only isomorphism holds.
- **Unit.** F·1 → F: a structure must have U₂ = ∅ (1[V] = ∅ for V ≠ ∅), so ((U, ∅), (f, ∗)) ↦ f, inverse f ↦ ((U, ∅), (f, ∗)).
- **Absorption.** (F·0)[U] = ∅ = (0·F)[U] since 0[V] = ∅ for every V: the unique map between empty sets.
- **Distributivity** F·(G + H) → F·G + F·H: ((U₁, U₂), (f, (t, i))) ↦ (((U₁, U₂), (f, t)), i), moving the tag outward; the inverse moves it back.
- **Naturality.** Transport restricts σ to the blocks and acts componentwise; each map only regroups blocks, components and tags, and σ maps the regrouped blocks to the regrouped images ((σ(U₂ + U₃) = σU₂ + σU₃)). Hence each commutes with transport.
- **Boundary.** On U = ∅ every block is ∅; the maps are the same clauses.

*Computational evidence.* For (F, G, H) = (C, L, X): each map bijective, inverse, natural (|U| ≤ 4 or 5); F·G ≠ G·F as sets on a 3-set (s2:Ex2.4a).

**Prop. 2.10, Ex. 2.4 b.** *Independently proved.* (c) A product structure ((U₁, U₂), (f, g)) is fixed by σ iff σU₁ = U₁ (so σU₂ = U₂) and f, g are fixed by the restrictions. A σ-invariant U₁ is a union of cycles of σ: choosing j_k of the n_k k-cycles for each k,

fix(F·G)[σ] = Σ_{(j_k)} Π_k C(n_k, j_k) · fix F[σ|U₁] · fix G[σ|U₂],

with σ|U₁ of type (j_k), σ|U₂ of type (n_k − j_k). Dividing by aut(n_k) = Π k^{n_k} n_k! gives C(n_k, j_k)/(k^{n_k} n_k!) = 1/(k^{j_k} j_k!)·1/(k^{n_k−j_k}(n_k−j_k)!), so the coefficient of x^{(n_k)} in Z_{F·G} is the coefficient of that monomial in Z_F Z_G. (a), (b) follow by Theorem 1.13; (a) is also Table 2.1's binomial convolution (p. 28) by counting U₁. *Computational evidence:* (C, L), (E, Der), (℘, Bal), (X, Par): counts, types and Z through degree 5 (s2:Prop2.10).

**Ex. 2.4 c.** *Independently proved.* F + … + F (n copies) → n·F, (s, i) ↦ ((∅, U), ((∗, i), s)), where (∗, i) is the i-th structure of n on ∅ (n·F-structures must put all of U in the second block, since n[V] = ∅ for V ≠ ∅); the inverse reads off i and s; natural because transport fixes tags. (p. 34 states n F = n·F.) *Computational evidence:* F = C, n ≤ 3, |U| ≤ 4 (s2:Ex2.4c).

**Ex. 2.4 d.** *Independently proved.* n!·E_n ≅ X^n iff n ∈ {0, 1}. Both have n! structures on an n-set: n! tagged copies of the one set, and the n! ways of splitting U into an ordered n-tuple of singletons (a linear order). Every structure of n!·E_n is fixed by every permutation of U; a structure of X^n is fixed only by the identity (σ must fix each singleton block). For n ≥ 2 a natural isomorphism would carry a structure fixed by a transposition to one fixed by it, so none exists; the type numbers are n! and 1. For n = 0 both are 1; for n = 1 both are X (the single tag with E₁ ↦ the one singleton). *Computational evidence:* counts and type numbers n ≤ 5, explicit isomorphisms n ≤ 1 (s2:Ex2.4d).

**Permutations and derangements, (2.6), (2.8).** *Source-stated* (pp. 32–34): S = E·Der, hence (2.8) a–c for Der by division, and d_n = n! Σ_{i ≤ n} (−1)^i/i!. *Independently proved:* π ↦ ((Fix π, U − Fix π), (Fix π, π restricted to U − Fix π)) with inverse gluing the identity on the first block; natural because σπσ⁻¹ has fixed-point set σ(Fix π). *Computational evidence:* the isomorphism (|U| ≤ 5), d_n (n ≤ 7), unlabelled derangements = partitions of n without part 1 (n ≤ 6), Z_Der = exp(−Σ x_k/k)·Π 1/(1 − x_k) through degree 6 (s2:(2.6), (2.8)).

**Ex. 2.6.** *Independently proved.* By (2.8) c, Z_Der = Π_k [exp(−x_k/k)/(1 − x_k)], a product of one-variable factors, so the coefficient of Π x_k^{n_k} is Π_k Σ_{i ≤ n_k} (−1)^i/(k^i i!). Multiplying by aut = Π k^{n_k} n_k!:

fix Der[n₁, n₂, …] = Π_k n_k! Σ_{0 ≤ i_k ≤ n_k} (−1)^{i_k} k^{n_k − i_k}/i_k!,

which is the source's formula with the sum over (i_k) expanded as a product. *Computational evidence:* every cycle type of size ≤ 6 against enumeration (s2:Ex2.6).

**Subsets, Ex. 2.5, Ex. 2.7** (pp. 34–35, 61–62). *Independently proved.* B ↦ ((B, U − B), (B, U − B)) is a natural isomorphism ℘ → E·E with inverse ((U₁, U₂), ·) ↦ U₁; restricted to |B| = k it gives ℘^[k] ≅ E_k·E. A subset is σ-fixed iff it is a union of cycles of σ: fix ℘[σ] = 2^{n₁ + n₂ + …} (Ex. 2.5 b, the source's suggested argument), and a k-subset fixed by σ is a choice of k_i of the n_i cycles of length i with Σ i k_i = k, so fix ℘^[k][n₁, n₂, …] = Σ_{k₁ + 2k₂ + … = k} Π_i C(n_i, k_i) (Ex. 2.7). *Computational evidence:* the isomorphisms (|U| ≤ 5, k ≤ 4), both fix formulas for every cycle type of size ≤ 6, Z_℘ = Z_E², |℘^[k][n]| = C(n, k) and one type for n ≥ k (s2:Ex2.5, Ex2.7, P[k]).

*Source erratum (located).* p. 35, item b) of the ℘^[k] series writes the type series with argument k, ℘̃^[k](k) = x^k/(1 − x); the argument should be x (image-checked). The identity with argument x is the one proved and checked here.

**Ex. 2.8.** *Independently proved.* (F_m·G_n)[U] is the part of (F·G)[U] with |U₁| = m, |U₂| = n; it is empty unless m + n = |U|, so the family is summable, and tagging a structure with (|U₁|, |U₂|) is a natural isomorphism F·G → Σ F_m·G_n (transport preserves block sizes). Grouping by m + n: (F·G)_n = Σ_{i+j=n} F_i·G_j, the canonical decomposition of F·G. *Computational evidence:* F = C, G = Bal, n ≤ 5 (s2:Ex2.8).

## 4. Infinite products (Exercises 2.9–2.11, 2.13)

**Ex. 2.9 a.** *Independently proved.* For a multiplicable family, (Π F_i)[U] is the finite set of families (U_i, s_i)_{i∈I} with s_i ∈ F_i[U_i], the U_i pairwise disjoint with union U (the source's convention, p. 62); transport (U_i, s_i) ↦ (σU_i, F_i[σ|U_i](s_i)). This is functorial because each component is. Only finitely many U_i are non-empty, so a structure is a finite product structure together with the choice of the element of F_i[∅] for every other i.

**Ex. 2.9 b, c as stated are false.** *Independently proved counterexamples.*

1. F_i = X for all i ∈ ℕ. A structure on U needs infinitely many pairwise disjoint non-empty U_i inside the finite U: none exists, so the set of structures on every U is empty, hence finite, and the family is multiplicable with product 0. But J = {i : (F_i)₀ = 1} = ∅ and I − J = ℕ is infinite: (i) fails. So "only if" in (b) fails.
2. F₁ = 0 and F_i = 2 (two structures on ∅) for i ≥ 2: the product is 0 (no F₁-structure), multiplicable, and again I − J is infinite.
3. F_i = X for odd i and F_i = 1 + X for even i: the product is 0 by the argument of 1, hence multiplicable, J = the even numbers, and (F_j)_{j∈J} is not multiplicable: on a singleton {a} there is one structure for each even j (U_j = {a}, s_j the X-structure). So the first claim of (c) fails, and (c) i has an infinite product on its right side.

**Theorem 4.1 (corrected Exercise 2.9 b, c).** *Independently proved.* Let (F_i)_{i∈I} be non-empty, K = {i : F_i[∅] = ∅}, J = {i : |F_i[∅]| = 1}.

- (Z) If K is infinite or some F_i = 0, then (Π F_i)[U] = ∅ for every U; the family is multiplicable with product 0.
- Otherwise the family is multiplicable iff (i) I − J is finite and (iii) the family ((F_j)₊)_{j∈J} is summable; then (F_j)_{j∈J} is multiplicable, Π_I F_i ≅ (Π_{I−J} F_i)·(Π_J F_j), and Π_J F_j ≅ 1 + Σ_{j} (F_j)₊ + Σ_{{j₁,j₂}} (F_{j₁})₊(F_{j₂})₊ + …, the sum over finite subsets of J.

*Argument.* (Z): in case K infinite, as in counterexample 1; if F_{i₀} = 0 no s_{i₀} exists. *Sufficiency* (holds without excluding (Z), so the source's "if" direction is true): fix U. At most |U| indices have U_i ≠ ∅. For j ∈ J with U_j ≠ ∅, F_j[U_j] ≠ ∅ puts j in the finite set A_V = {j ∈ J : F_j[V] ≠ ∅} for V = U_j, and U has finitely many subsets V. Let A be the finite set (I − J) ∪ ⋃_{∅ ≠ V ⊆ U} A_V. For i ∉ A we have i ∈ J and U_i = ∅, so s_i is the unique element of F_i[∅]. Structures on U therefore correspond to structures of the finite product Π_{i∈A} F_i on U, a finite set. *Necessity, outside (Z)*: K is finite and every F_i ≠ 0. Choose for each i ∈ K a size m_i with F_i[m_i] ≠ ∅ and let U₀ have Σ_{i∈K} m_i points; there is a structure on U₀ with U_i of size m_i for i ∈ K and U_i = ∅ otherwise (every F_i[∅] with i ∉ K is non-empty). If (i) fails, infinitely many i ∉ K have |F_i[∅]| ≥ 2; changing s_i at any one of them gives infinitely many structures on U₀. If (iii) fails, some non-empty V has F_j[V] ≠ ∅ for infinitely many j ∈ J; on U₀ + V, putting V at any one such j (all other J-blocks empty) gives infinitely many structures. *The product formulas:* outside (Z) with (i), (iii), a structure splits uniquely into its I − J part and its J part (a finite product), which is (c) i, natural because transport acts componentwise; (F_j)_J is multiplicable by sufficiency (for the family J, its own J is all of J and I − J is empty). In a Π_J F_j-structure the set D = {j : U_j ≠ ∅} is finite, each such s_j is an (F_j)₊-structure and the others are forced; tagging by D gives (c) ii, the D-term being the finite product Π_{j∈D} (F_j)₊ (unordered index set, so no ordering of D is needed). Transport preserves D.

*Standing of the source's claims.* (b) "if": true. (b) "only if" and (c): true under the added hypothesis "no F_i is 0 and only finitely many F_i[∅] are empty", false without it. Since a family satisfying (i) has finitely many i ∉ J, the source's conditions already force K finite; the gap is only the zero product.

**Ex. 2.10.** *Independently proved.* (S^⟨k⟩)₀ = 1 (the empty permutation has no cycle), so J = ℕ_{≥1}, I − J = ∅; (S^⟨k⟩)₊[U] ≠ ∅ only when k divides |U| ≥ 1, so at most |U| indices: summable. By Theorem 4.1 the family is multiplicable, and π ↦ (U_k, π|U_k)_k, U_k the union of the k-cycles of π, is a natural isomorphism S → Π_k S^⟨k⟩ with inverse the union of the components (conjugation by σ maps k-cycles to k-cycles). *Computational evidence:* on n-sets the factors k > n are forced trivial, so the truncation Π_{k ≤ n} S^⟨k⟩ is the whole product there; isomorphism checked n ≤ 5 (s3:Ex2.10).

**Ex. 2.13.** *Independently proved.* L ≅ 1 + X·L: the empty order, or (first element, rest). L ≅ Σ_k X^k: a linear order ℓ₁ < … < ℓ_k is the k-tuple of singletons ({ℓ₁}, …, {ℓ_k}), an X^k-structure (p. 36 states L_k = X^k). L ≅ Π_{i≥0}(1 + X^{2^i}): the family has J = ℕ and (1 + X^{2^i})₊ = X^{2^i} is summable (one i per size), so it is multiplicable; a structure on an n-set chooses for each binary digit i of n a block of size 2^i with a linear order on it, all other factors taking 1. Forward: cut the linear order into consecutive segments of sizes 2^i for the binary digits of n, in increasing i; inverse: concatenate the segments in increasing i. The sizes are forced by uniqueness of binary expansion, so both composites are identities; transport relabels within segments and preserves positions, so the map is natural. (The order of concatenation is a choice; any fixed order of the digits gives another isomorphism.) *Computational evidence:* all three, n ≤ 5 or 6 (s3:Ex2.13).

**Ex. 2.11.** *Independently proved:* Bal ≇ Π_{n≥1}(1 + E_n + E_n² + …). The right side is multiplicable (each factor has one structure on ∅; its positive part E_n + E_n² + … is non-empty on U only for n ≤ |U|), and a structure is a set partition of U with, for each block size n, a linear order of the blocks of size n: blocks of different sizes are not ordered against each other. So its exponential series is Π_n 1/(1 − x^n/n!), with counts 1, 1, 3, 10, 47, 246, 1602, 11481 for n = 0..7, against the ordered Bell numbers 1, 1, 3, 13, 75, 541, 4683, 47293 for Bal (Bal(x) = 1/(2 − e^x)). On three points: Bal has 3! = 6 ballots of singletons, 6 of a pair and a singleton (two orders × three pairs) and 1 with one block; the product has 6, 3 and 1, since the pair and the singleton are not ordered. The two species agree up to n = 2 and differ from n = 3 on. *Computational evidence:* counts of both sides by enumeration and by series, n ≤ 7 (Bal enumerated n ≤ 5, recurrence to 7) (s3:Ex2.11).

## 5. Ballots (Example 2.12, Exercise 2.12)

*Source-stated* (pp. 35–36): Bal^[k] = (E₊)^k with series (2.9); Bal = Σ_k Bal^[k] with series (2.10). *Independently proved.* A (E₊)^k-structure is a k-tuple of non-empty disjoint sets covering U, which is a ballot with k levels, by the identity of underlying data; the family is summable since Bal^[k][U] = ∅ for k > |U|. By §3, (2.9) is the k-th power of (e^x − 1, x/(1 − x), Z_E − 1), each with zero constant term, so the sum over k is a geometric series in the formal-series topology: Bal(x) = 1/(1 − (e^x − 1)) = 1/(2 − e^x), B̃al(x) = 1/(1 − x/(1 − x)) = (1 − x)/(1 − 2x), Z_Bal = 1/(2 − Z_E). The unlabelled count 2^{n−1} (n ≥ 1) is the number of compositions of n. *Computational evidence:* (2.9) a–c for k ≤ 3 and (2.10) a–c, through degree 5 (s3:(2.9), (2.10)).

## 6. Open, and remarks on the source

- *Source remark (located; editorial).* Def. 2.5 (p. 30) refers to "Exercise 2" for summability of the associated series; the exercise is numbered 2.2 (p. 60). p. 35 says an example of a multiplicable infinite family is given in Example 2.11; Example 2.11 (pp. 33–34) uses the infinite product Π_k 1/(1 − x_k) of series, while the first infinite product of species in the text is Example 2.13 (p. 36). Both remarks are from extracted text; the second is a reading, not an error claim.
- *Unknown.* Whether `bll-1998` states Exercise 2.9 b with the zero-product exception; not consulted.
- *Open.* The cycle index of an infinite product, Z_{Π F_i} = Π Z_{F_i} for multiplicable families (used implicitly by Example 2.11 c with E·Der but not stated for infinite families), is not proved here; it follows from Theorem 4.1's reduction to finite products degree by degree, which is recorded as the natural next step, not as a result.
