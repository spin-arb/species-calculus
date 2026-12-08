# The calculus on totally ordered label sets: ordinal product, integral, and uniquely solvable differential equations

- **id:** `ordered-label-calculus`
- **kind:** law (two operations that need an order, the ordinal product and the integral, with their natural isomorphisms; an existence and uniqueness theorem for combinatorial differential equations; the action of restriction from species to ordered labels)
- **notation:** 𝕃 is the category of finite totally ordered sets and increasing bijections. An **L-species** is a functor F from 𝕃 to finite sets; F[U] is its set of structures on U, F[σ] its transport. [n] = {1 < ⋯ < n}. For U nonempty, min U is its least element and U₋ = U ∖ {min U}. U = U₁ ⊕ U₂ means U₁ is an initial segment of U and U₂ the complementary final segment. {0} ⊕ U adjoins a new least element 0. ρ is restriction along the inclusion 𝕃 → 𝔹 (finite sets and bijections): for a species F, ρF[U] = F[U] with transport only along increasing bijections. F₊ is F with its structures on ∅ removed; F(0) is the set F[∅]. 1, X, E are the L-species with one structure on ∅, on each one-element set, on every set. F ∘_min G is the substitution of [noncommutative-weights](noncommutative-weights.md) §4: partition, G-structure on each block, F-structure on the set of blocks ordered by their minima. f_n = |F[[n]]|; F(x) = Σ f_n xⁿ/n! (exponential series) and F̂(x) = Σ f_n xⁿ (ordinary series).
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** (1) An L-species is determined up to natural isomorphism by its counts f_n, and natural transformations F → G are exactly families of maps F[[n]] → G[[n]] (§1). So an L-species law asserts a *construction*: a choice-free rule, uniform in U, with an inverse; agreement of series establishes isomorphism but no construction. (2) The **ordinal product** (F ⊙ G)[U] = Σ_{U = U₁ ⊕ U₂} F[U₁] × G[U₂] is associative with unit 1, distributes over +, injects into F·G, and has counts Σ f_k g_{n−k}, so F̂ turns ⊙ into multiplication while F(x) turns · into multiplication (§2). (3) With the derivative F′[U] = F[{0} ⊕ U] (new least element) and the **integral** (∫F)[U] = F[U₋] (U ≠ ∅), (∫F)[∅] = ∅: ∫F = X ⊙ F; (∫F)′ = F exactly; ∫(F′) ≅ F₊ by renaming 0 as min U; (F·G)′ ≅ F′·G + F·G′; (F ⊙ G)′ ≅ F′ ⊙ G + F(0)·G′; ∫(F′·G) + ∫(F·G′) ≅ (F·G)₊ (§3). (4) For every two-sort L-species H, the equation Y′ ≅ H(X, Y), Y[∅] = ∅ has a solution, Y[U] = H(X, Y)[U₋], and every solution is isomorphic to it by an isomorphism built recursively from the given one; the solution is the L-species of increasing H-enriched trees. Systems behave the same. This proves, for this class of equations, `bll-2013` Remark 2.30 (p. 47) (§4). (5) ρ commutes with +, ·, ×, ′ and pointing, and ρ(F ∘ G) = ρF ∘_min ρG. Every species solution Y of Y′ ≅ H, Y[∅] = ∅ has ρY ≅ ∫ρH, so the m pairwise non-isomorphic solutions of `bll-2013` Exercise 2.37 (p. 68) all restrict to one L-species; ∫ρ(X·E₃) exists although Y′ = X·E₃ has no species solution (`bll-2013` Remark 2.29, p. 46). Non-uniqueness and non-existence live entirely in the symmetric-group actions that ρ forgets (§5).
- **hypotheses:** unweighted L-species with finite F[U], unless §6 says otherwise. In F ∘_min G and in H(X, Y), G[∅] = ∅ and Y[∅] = ∅. No hypothesis on H in §4: H[∅, ∅] may be nonempty.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text, not image-checked: Definition 2.22 (the species derivative, p. 43); Remark 2.29 (p. 46: species solutions of Y′ = F(X), Y(0) = 0 can be many, and Y′ = X·E₃(X), Y(0) = 0 has none); Remark 2.30 (p. 47: for L-species, introduced in ch. 5 of the 1998 monograph, existence and uniqueness of solutions of combinatorial differential equations coincide with the power-series setting; no proof is given there); Exercise 2.37 (p. 68, citing Labelle [183]); bibliography entries [183] (Labelle, *On combinatorial differential equations*, 1986) and [217] (Leroux and Viennot, *Combinatorial resolution of systems of differential equations I*, 1986). `bll-1998` ch. 5 is not accessible to this participant: none of its locators is cited, and whether its definitions, names or theorems match §2–§4 is *unknown*. [183] and [217] were not read and are not evidence here.
- **dependencies:** [noncommutative-weights](noncommutative-weights.md) §4 (∘_min, the new-least-element derivative, the one-sided chain rule); [derivative-as-restriction](derivative-as-restriction.md) §4 (antiderivatives of species, the X·E₃ case and the Exercise 2.37 count); [pointing](pointing.md) (F• = X·F′). Finite checks: [witness.py](../../research/structural-operations/ordered-label-calculus/witness.py); range and count in §7.

## 1. What an isomorphism of L-species is

**Lemma 0.** *Independently proved.* Between two n-element totally ordered sets there is exactly one increasing bijection, and the only increasing bijection of U to itself is the identity. So 𝕃 is equivalent to the discrete category on ℕ, with [n] as representatives. Consequently (i) an L-species is determined up to isomorphism by the sequence of finite sets F[[n]], with F[U] := F[[n]] transported along the unique U → [n]; (ii) a natural transformation α : F → G is the same as an arbitrary family of maps α_n : F[[n]] → G[[n]], since the naturality square for the unique increasing bijection U → V *defines* α_V from α_U; (iii) F ≅ G iff f_n = g_n for every n.

*Consequences.* The type of a structure (its orbit under relabelling) is the structure itself, so the type series of an L-species is its ordinary series F̂, and F(x), F̂(x) and the count sequence are each complete invariants. Exercise 2.37's phenomenon (equal derivatives, non-isomorphic antiderivatives) cannot occur. What an L-species identity contributes beyond its series is a construction: a rule, written once for every ordered U, that uses U only through its order, together with its inverse. That is what composes with weights (§6), what an algorithm executes, and what the records below supply.

*Boundary.* Lemma 0 fails as soon as structures carry information not transported by 𝕃 alone: for weighted L-species, isomorphism means equal weighted inventories per size, and with noncommutative weights the order in which a construction multiplies weights is visible (§6).

## 2. The ordinal product

**Definition.** (F ⊙ G)[U] = Σ_{k=0}^{|U|} F[first k elements of U] × G[last |U| − k elements]; transport by restricting σ to the two segments, which is increasing on each.

**Proposition 1.** *Independently proved.*
1. **Associativity.** ((f, g), h) on (U₁ ⊕ U₂) ⊕ U₃ ↦ (f, (g, h)) on U₁ ⊕ (U₂ ⊕ U₃), with the evident inverse: both sides are cuttings of U into three consecutive segments.
2. **Unit and zero.** 1 ⊙ F ≅ F ≅ F ⊙ 1 (the empty segment carries the unique 1-structure); 0 ⊙ F = 0.
3. **Distributivity.** F ⊙ (G + H) ≅ F ⊙ G + F ⊙ H, and on the other side likewise, by moving the summand tag outside.
4. **Injection into the product.** A segmentation is a splitting, so (U₁, U₂, f, g) ↦ (U₁, U₂, f, g) embeds F ⊙ G in F·G; the image is the splittings in which every element of U₁ precedes every element of U₂.
5. **Counts.** |(F ⊙ G)[[n]]| = Σ_k f_k g_{n−k}, so (F ⊙ G)^ = F̂·Ĝ. In contrast (F·G)(x) = F(x)G(x), counts Σ C(n, k) f_k g_{n−k}.
6. **Commutativity up to isomorphism only.** F ⊙ G ≅ G ⊙ F by Lemma 0, the counts being symmetric; no construction uniform in F, G is claimed. With noncommutative weights the inventories w(f)v(g) and v(g)w(f) differ (§6).
7. **Powers and sequences.** X^{⊙k} has exactly one structure on k-element sets, so Σ_k X^{⊙k} ≅ E (the set is read off as its increasing list). For G with G[∅] = ∅, the ordinal sequences Σ_k G^{⊙k} are segmentations of U into consecutive nonempty pieces carrying G-structures; with G = E₊ these are compositions, 2^{n−1} on n ≥ 1 elements.

The ordinal product has no counterpart on species: it needs an order to say which elements form the initial segment.

## 3. Derivative and integral

**Definition.** F′[U] = F[{0} ⊕ U], transported by extending σ with 0 ↦ 0 (increasing). This is ρ of the derivative of `bll-2013` Definition 2.22 (p. 43) when F is a species, with the added point ∗ placed below U; it is the Y′ of [noncommutative-weights](noncommutative-weights.md) §4. Placing the new point above U gives a second derivative with the same counts, exchanged with the first by order reversal. (∫F)[U] = F[U₋] for U ≠ ∅, (∫F)[∅] = ∅, transported by restricting σ to U₋.

**Theorem 2.** *Independently proved.*
1. **∫F = X ⊙ F.** The only segmentation with a one-element initial segment takes U₁ = {min U}, and X[{min U}] is a single structure; so (x, f) ↦ f, with inverse f ↦ (min U, f).
2. **(∫F)′ = F,** literally: (∫F)′[U] = (∫F)[{0} ⊕ U] = F[U], because 0 is the least element removed by ∫.
3. **∫(F′) ≅ F₊.** On U ≠ ∅, (∫F′)[U] = F[{0} ⊕ U₋]; transport along the increasing bijection {0} ⊕ U₋ → U that sends 0 to min U. The inverse transports back. Naturality: an increasing σ : U → V sends min U to min V and U₋ to V₋, so the two renamings commute with transport.
4. **Fundamental theorem.** Hence every L-species F has an antiderivative, ∫F, and if Y′ ≅ F with Y[∅] = A then Y ≅ A + ∫F, by Y = Y(0) + Y₊ ≅ Y(0) + ∫(Y′) ≅ A + ∫F. The isomorphism is built from the given Y′ ≅ F and the renaming of item 3.
5. **Leibniz rule for ·.** (F·G)′ ≅ F′·G + F·G′: on {0} ⊕ U the new point lies in exactly one factor's set; remove it there and read that factor's structure as a derivative structure. Inverse: put 0 back into the factor it came from. Same argument as for species.
6. **Leibniz rule for ⊙.** (F ⊙ G)′ ≅ F′ ⊙ G + F(0)·G′. On {0} ⊕ U a nonempty initial segment contains 0, giving F′ ⊙ G; otherwise the initial segment is empty, F contributes a structure on ∅, and G a structure on {0} ⊕ U, giving the constant set F(0) times G′. Asymmetric because 0 is the least element; with the max-derivative the roles of F and G are exchanged.
7. **Integration by parts.** ∫(F′·G) + ∫(F·G′) ≅ ∫((F·G)′) ≅ (F·G)₊ by 5 and 3.
8. **Taylor expansion.** F^{(k)}[∅] = F[{0₁ < ⋯ < 0_k}] (k added least points) is in canonical bijection with F[U] for every k-element U, so F ≅ Σ_k F^{(k)}(0) · X^{⊙k}, with F^{(k)}(0) a constant set.

*Series.* ∫ becomes ∫₀ˣ on F(x) and multiplication by x on F̂; ′ becomes d/dx on F(x) and (F̂ − f₀)/x on F̂.

*Pointing versus integrating a derivative.* For species, F• = X·F′ marks any of the n points, so |F•[n]| = n f_n. On ordered labels ∫(F′) marks the least point, which is canonical, so it forgets nothing and ∫(F′) ≅ F₊. *Independently proved* from item 3 and ρ(F•) = X·(ρF)′ (§5).

*Examples.* *Independently proved.* C′ ≅ L by cutting the cycle at 0 (the species identity, restricted); ∫L ≅ C₊ = C by writing the cycle from its least element: (min U, λ) ↦ the cycle min U → λ₁ → ⋯ → λ_{n−1} → min U. This is the ordered-label form of the C′ = L of `bll-2013` Example 2.24 (pp. 43–44), now with an antiderivative construction.

## 4. Differential equations have unique solutions

**Two-sort substitution.** For a two-sort L-species H (structures on pairs of ordered sets), H(X, Y)[U] consists of a subset U_X ⊆ U, a partition π of U ∖ U_X, a Y-structure on each block (with the induced order) and an H-structure on (U_X, π), where π is ordered by the minima of its blocks. Requires Y[∅] = ∅.

**Theorem 3.** *Independently proved.* Let H be any two-sort L-species.
1. **Existence.** Define Y[∅] = ∅ and, for U ≠ ∅, Y[U] = H(X, Y)[U₋]. The right side refers to Y only on blocks contained in U₋, which have fewer elements than U, so the recursion on |U| is well founded; transport is defined by the same recursion. Then Y′ = H(X, Y) by Theorem 2.2.
2. **Uniqueness.** If Z[∅] = ∅ and α : Z′ ≅ H(X, Z), then Z ≅ ∫(Z′) ≅ ∫H(X, Z) by Theorem 2.3. Suppose β is an isomorphism Z ≅ Y on sets of fewer than n elements. Substitution is functorial in isomorphisms of its arguments, so β induces H(X, Z) ≅ H(X, Y) on sets of fewer than n elements (all blocks are smaller), hence ∫H(X, Z) ≅ ∫H(X, Y) = Y on sets of at most n elements. Composing extends β to size n. By induction Z ≅ Y, by an isomorphism determined by α.
3. **Increasing trees.** Unfolding the recursion, a Y-structure on U is a rooted tree whose root is labelled min U and carries an H-structure on (atoms, subtrees); every Y-subtree is again of this kind on its block. So every Y-node is labelled by the least label of its subtree: the solution is the L-species of **increasing H-enriched trees**, X-atoms appearing as labelled leaves.
4. **Systems.** For Y_i′ ≅ H_i(X, Y₁, …, Y_k), Y_i[∅] = ∅, the same recursion and the same induction give existence and uniqueness.

*Remark 2.30.* For equations of the form Y′ = H(X, Y), Y(0) = 0 (and systems), Theorem 3 proves the assertion of `bll-2013` Remark 2.30 (p. 47): solutions exist and are unique, exactly as for formal power series y′ = h(x, y), y(0) = 0, whose unique solution is the exponential series of Y. The species obstruction (Remark 2.29, p. 46) does not arise because ∫ exists for every L-species. *Unknown:* whether Remark 2.30 intends a wider class (initial values Y[∅] ≠ ∅, higher-order or implicit equations) and how ch. 5 of `bll-1998` states it; [217] is the likely source of the increasing-tree solution, not read.

*Examples.* *Independently proved* from item 3; counts are *computational evidence* (witness §4) and agree with the power-series solution.

| equation | increasing trees | counts n = 1, 2, … | series |
|---|---|---|---|
| Y′ = 1 + Y | increasing chains (one structure) | 1, 1, 1, … | eˣ − 1 |
| Y′ = E(Y) | recursive trees (unordered children) | (n − 1)! | log 1/(1 − x) |
| Y′ = L(Y) | plane recursive trees | (2n − 3)!! | 1 − √(1 − 2x) |
| Y′ = (1 + Y)² | increasing binary trees (left and right slots) | n! | x/(1 − x) |
| Y′ = 1 + Y² | increasing complete binary trees | 1, 0, 2, 0, 16, 0, 272 | tan x |
| Y′ = X + Y | chains ending in an X-leaf | 0, 1, 1, 1, … | eˣ − 1 − x |

By Theorem 3.2 any Z with Z′ ≅ E(Z), Z[∅] = ∅ is isomorphic to the recursive trees. ρC is one: over species C′ = L and E(C) = S (permutations), with L ≇ S, so C does not solve Y′ ≅ E(Y) as a species; on ordered labels ρL ≅ ρS, by Lemma 0 or explicitly by the fundamental transformation of [associated-series](associated-series.md) (`bll-2013` Example 1.19), which is natural on ordered sets. So ρC′ ≅ E(ρC), and ρC is isomorphic to the recursive trees. *Independently proved* from the cited records; the composite bijection was not separately checked.

## 5. Restriction from species

**Proposition 4.** *Independently proved.*
1. ρ(F + G) = ρF + ρG, ρ(F·G) = ρF·ρG, ρ(F × G) = ρF × ρG: the definitions use only the underlying sets.
2. ρ(F′) = (ρF)′, placing ∗ below U; and ρ(F•) = X·(ρF)′.
3. ρ(F ∘ G) = ρF ∘_min ρG: a species F sees the set of blocks, and ordering it by minima changes nothing in F[π].
4. Corollary (*independently proved*). If Y is a species with Y[∅] = ∅ and Y′ ≅ H, then ρY ≅ ∫ρH. For Exercise 2.37 (`bll-2013` p. 68), the m solutions 3k·C₃ + (m − 1 − k)·X³ (k = 0, …, m − 1) of Y′ = 3(m − 1)X², pairwise non-isomorphic as species, all restrict to ∫(3(m − 1)X²): 6(m − 1) structures on each 3-set. A 3-cycle of the labels fixes 6k of their structures, which separates them as species and is invisible to ρ.
5. **ρ does not reflect derivatives.** ∫ρ(X·E₃) exists, with 4 structures on 5-sets, and is isomorphic to ρ(4E₅) by Lemma 0; so (ρ(4E₅))′ ≅ ρ(X·E₃) while (4E₅)′ = 4E₄ ≇ X·E₃, and by Remark 2.29 (p. 46) and [derivative-as-restriction](derivative-as-restriction.md) §4 no species G has G′ ≅ X·E₃. Differentiation is restriction from S_{n+1} to the stabiliser S_n of the added point ([derivative-as-restriction](derivative-as-restriction.md)), so a species antiderivative of an S_n-set must be an S_{n+1}-set restricting to it, which need not exist; an increasing bijection group is trivial, so on ordered labels there is no action to extend and ∫ always exists.
6. *Observation.* Every L-species is isomorphic to some ρF (take F = Σ_n f_n E_n), so ρ is essentially surjective; it is not full, since ρ identifies non-isomorphic species.

*Functorial composition.* F □ G applies F to the set G[U], which ρG does not order. By Lemma 0, ρ(F □ G) is determined up to isomorphism by the counts (|F[g_n]| structures on n-sets), but *whether* a construction on L-species, uniform in F and G, realises ρ(F □ G) without choosing orders on G[U] is *unknown*.

## 6. Weights

*Independently proved,* by the same maps. If F, G carry weights in an associative ring R (not assumed commutative), weight (f, g) ∈ (F ⊙ G)[U] by w(f)v(g), ∫F by w, F′ by w. Every isomorphism of §2–§3 then preserves weights, provided factors keep their order; associativity, distributivity, ∫F = X ⊙ F, (∫F)′ = F and ∫(F′) ≅ F₊ hold for weighted inventories. F ⊙ G and G ⊙ F are no longer isomorphic: X_a ⊙ (E₂)_b has inventory ab on 3-sets, (E₂)_b ⊙ X_a has ba (witness §2). This is the ordinal-product analogue of the noncommutative product of [noncommutative-weights](noncommutative-weights.md) §2; there, the chain rule for ∘_min with central outer weights (§4) completes Theorem 2's rule list.

## 7. Evidence and open questions

*Computational evidence.* `witness.py` implements every construction by its rule on arbitrary finite ordered sets of integers. Each isomorphism is checked as an explicit map: bijectivity, the inverse, and commutation with transport along the increasing bijection between random pairs of distinct ordered sets (n ≤ 5), so that naturality is not vacuous. Checked: transport closure for seven L-species; the ordinal-product count convolution and symmetric counts for 25 pairs; associativity (three triples), units, zero, distributivity, the injection into ·, ordinal powers of X, compositions as ordinal sequences of E₊; Theorem 2.1–2.3, the shift of counts by ∫, min- and max-derivative counts, for seven L-species; C′ ≅ L and ∫L ≅ C; the Leibniz rules for · (three pairs) and ⊙ (four pairs, including F(0) of size 0, 1 and 2); integration by parts by counts (three pairs); Taylor coefficients; the six equations of the table plus Y′ = X·E(Y) against the power-series solution (n ≤ 7, or 6), root = least label, and transport closure; a two-equation system; Exercise 2.37 for m ≤ 5 (counts, derivatives, and the 6k fixed points of a 3-cycle for m ≤ 4); ∫(X·E₃); the exponential product. 3358 checks, 0 failures, n ≤ 7. Mutations: integrating at the maximum, forbidding an empty initial segment in ⊙, and replacing F(0) by 1 in the ⊙ Leibniz rule are each detected (462, 267 and 108 failures). Ordering substitution blocks by decreasing minima is not detected, as it should not be: for unweighted structures it is another natural construction (Lemma 0), and it matters only with noncommutative weights ([noncommutative-weights](noncommutative-weights.md) §4).

- *Unknown.* The correspondence of §2–§4 with ch. 5 of `bll-1998` (its names, definitions, the form of its existence and uniqueness theorem, whether it uses ⊙ and ∫ as here).
- *Unknown.* Equations with Y[∅] ≠ ∅, where H(X, Y) needs Y-blocks of size 0 (finite when H has bounded Y-degree, as in Y′ = Y², Y(0) = 1, which the substitution Y = 1 + Z reduces to Theorem 3 with Z′ = (1 + Z)²).
- *Unknown.* Which species H admit a species solution of Y′ ≅ H(X, Y) at all: the restricted problem is always solvable, so the question is purely about lifting the ρ-solution to S_n-actions, the setting of [derivative-as-restriction](derivative-as-restriction.md) §4.
- *Unknown.* A uniform construction realising functorial composition on L-species (§5).
