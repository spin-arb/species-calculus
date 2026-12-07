# Pointing: the operator X·D and what it counts

- **id:** `pointing`
- **kind:** law (an operator with its natural isomorphisms, series transfer, a higher-order expansion, and the probabilistic readings it supports)
- **notation:** F• (F dot) is pointing: an F•-structure on U is a pair (f, u), f ∈ F[U], u ∈ U, transported by σ·(f, u) = (F[σ]f, σ(u)). F′ is the derivative: F′[U] = F[U + {∗}], transported along σ + id_∗. F^(k) is the k-th derivative, with k distinct external points ∗₁, …, ∗_k, each fixed by transport. F^{•n} is pointing iterated n times. fix F[σ] is the number of F-structures on [n] fixed by σ ∈ S_n; c₁(σ) its number of fixed points. For a species F = G(H), H[∅] = ∅, the members of an F-structure are the blocks of its partition. S(n, k) and s(n, k) are the Stirling numbers of the second and (signed) first kind. A = rooted trees, a = trees, V = vertebrates, Bal = ballots L(E₊), Oct = octopuses C(L₊), Par = set partitions E(E₊), G = simple graphs, F^c the connected F-structures.
- **standing:** mixed, marked on each assertion. One second reading (research/structural-operations/pointing-second-reading, 2026-12-07): every argument re-derived and every locator checked against the page images, no error found; it added the complements marked *second reading* below and an independent witness.
- **statement:** Pointing is the species form of the operator x d/dx. (1) F• ≅ X·F′ by moving the distinguished point outside the set, naturally; from this the rules of Exercise 2.38 (additivity, a product rule and a chain rule (F∘G)• ≅ (F′∘G)·G•) hold with explicit natural maps. (2) σ fixes a pointed structure exactly when it fixes the structure and the point, so fix F•[σ] = c₁(σ)·fix F[σ], which is Proposition 2.33 for all three series. (3) Joyal's vertebrate argument, given explicitly: a bipointed tree is a nonempty list of rooted trees, V ≅ L₊(A); cutting off the head gives V ≅ A + A·V and hence n^n = Σ_{k<n} C(n,k) k^k (n−k)^{n−k−1}, with 0⁰ = 1; V and End₊ are equipotent but not isomorphic, already at n = 2. (4) Bal• ≅ Bal²·E• and Oct• + L(2X) ≅ L·L(2X), with explicit maps; the second needs the pointed reading of Exercise 2.40 b. (5) Order-n pointing: F^{•n} ≅ Σ over set partitions π of [n] of X^{|π|}·F^{(|π|)}, hence Σ_k S(n,k) X^k F^{(k)}, naturally; the inverse expansion X^n F^{(n)} = Σ_k s(n,k) (XD)^k F holds as a genuine isomorphism once its negative terms are moved across. (6) For F = G(H) under the uniform distribution on F[[n]], the number θ_n of members has E(θ_n) = |G•(H)[n]|/|F[n]| and E(θ_n²) = |G••(H)[n]|/|F[n]|, with G•• ≅ X·G′ + X²·G″. This gives the source's formulas (2.22) to (2.25) for components, the variance H_n − H_n^{(2)} of the number of cycles of a random permutation, and, for cyclic assemblies, E(θ_n) = |L₊(H)[n]|/|C(H)[n]|; for octopuses the mean number of tentacles is n·2^{n−1}/(2^n − 1).
- **hypotheses:** species of structures (finite sets, bijections, F[U] finite); G[∅] = ∅ wherever F∘G or F(G) is formed; |F[n]| ≠ 0 wherever an expectation over F[[n]] is taken; F = E(F^c) with F^c[∅] = ∅ for components.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text, page numbers from the running heads; the locators below and the readings of §10 were image-checked in the second reading (pdftoppm renders of pp. 47–50, 65–66, 68–69): §2.3.1 (pp. 47–50): Definition 2.31 and Example 2.32 (p. 47), F• = X·F′ (p. 48), Proposition 2.33 (p. 48), Example 2.34 (pp. 49–50), formulas (2.22)–(2.25) (p. 50); Definition 2.14 (p. 37, substitution); Example 2.12 and (2.10) (pp. 35–36, ballots); Example 2.26 (p. 44, Par′); Exercise 1.7 (p. 24, octopuses introduced) and Exercise 2.23 (pp. 65–66, Oct = C(L₊)), both cited by Ex. 2.40; Exercises 2.38 and 2.39 a (p. 68), 2.39 b, 2.40, 2.41, 2.42, 2.43 (p. 69). `bll-1998` is not accessible to this participant; whether it states any result below, and where, is *unknown*.
- **dependencies:** [cartesian-product](cartesian-product.md) §1 (F• = F × (X·E) and pointing distributes over ×, source-stated there); [species-differential-operators](species-differential-operators.md) (the generalised pointing of Exercise 3.29 and the Weyl relation F(D)(X·G) ≅ X·F(D)G + F′(D)G, of which §2's (XD)² = XD + X²D² is the case F = X); [derivative-as-restriction](derivative-as-restriction.md) (the derivative as restriction to S_{n−1}); [dissymmetry-trees](dissymmetry-trees.md) (trees and rooted trees); [one-hole-word-contexts](../constructions/one-hole-word-contexts.md) §2 (L′ ≅ L·L); [cartesian-product](cartesian-product.md) (C(2X) ≅ Oct + C, used in §6 c). Finite checks in [witness.py](../../research/structural-operations/pointing-exercises/witness.py) (92 748 checks, 0 failures, about 3 s; ranges per section below). Log: [research/structural-operations/pointing-exercises/log.md](../../research/structural-operations/pointing-exercises/log.md). Second reading: [log](../../research/structural-operations/pointing-second-reading/log.md) and an independent [witness](../../research/structural-operations/pointing-second-reading/witness.py) (249 858 checks, 0 failures, about 4 s).

## 1. Source anchors

*Source-stated.* Pointing is defined (Def. 2.31, p. 47) as above, with F•[U] = F[U] × U and |F•[n]| = n|F[n]|; it corresponds to x d/dx on exponential series (p. 47). Pointing trees gives rooted trees, a• = A (Ex. 2.32, p. 47). The point of an F•-structure lies in U, the ∗ of an F′-structure outside it, and F• = X·F′ (p. 48, by a figure; Exercise 2.40 is cited there for the main properties, apparently meaning Exercise 2.38: see §10). Proposition 2.33 (p. 48) gives F•(x) = x d/dx F(x), F̃•(x) = x (∂/∂x₁ Z_F)(x, x², x³, …) and Z_{F•} = x₁ ∂/∂x₁ Z_F. Example 2.34 (pp. 49–50) is Joyal's count: V = a•• = A•, ν_n = n²α_n, V = L₊(A), V ≡ S₊(A) = End₊ (equipotence), hence ν_n = n^n, α_n = n^{n−2} (Cayley) and a_n = n^{n−1}; Z_V = Z_A/(1 − Z_A), while Z_{End₊} = Π_k 1/(1 − Z_A(x_k, x_{2k}, …)) − 1, so V ≠ End₊. For F = E(F^c), the mean number of components of a random F-structure on n elements is κ_n(F) = |(F^c·F)[n]|/|F[n]| (2.22), because E• = X·E; for Par, S and G this gives (2.23) B_{n+1}/B_n − 1, (2.24) 1 + 1/2 + … + 1/n ∼ log n and (2.25) 2^{−C(n,2)} Σ_{i=1}^n C(n,i) 2^{C(n−i,2)} |G^c[i]| (p. 50).

The exercises (pp. 68–69) ask for: the three rules of §3 (Ex. 2.38); V = A + V·A by cutting the head off non-degenerate vertebrates, and the identity of §5 (Ex. 2.39); Bal• = Bal²·E• and the octopus identity of §6 (Ex. 2.40); F^{•n} = Σ_k S(n,k) X^k F^{(k)} via (XD)^n = Σ_k S(n,k) X^k D^k, and X^n D^n in terms of the (XD)^k and s(n,k) (Ex. 2.41); formulas (2.23)–(2.25) (Ex. 2.42); the mean and variance of the number of members of a G-assembly of H-structures, and the cyclic case G = C (Ex. 2.43).

## 2. Pointing is X times the derivative

**Theorem 2.1.** *Independently proved* (the isomorphism is source-stated on p. 48; this is the explicit form). For every species F, F• ≅ X·F′.

- **Forward.** On U, Φ(f, u) = ({u}, u, F[τ_u]f), where τ_u : U → (U ∖ {u}) + {∗} sends u to ∗ and fixes the rest. The middle entry is the X-structure on {u}; the last is an F′-structure on U ∖ {u}.
- **Inverse.** Ψ({u}, u, g) = (F[τ_u⁻¹]g, u).
- **Inverse checks.** ΨΦ and ΦΨ are the identity because F[τ_u⁻¹]F[τ_u] = F[id] by functoriality.
- **Naturality.** For σ : U → U′, τ_{σ(u)}∘σ = (σ|_{U∖u} + id_∗)∘τ_u, so F[τ_{σu}]F[σ]f is the F′-transport of F[τ_u]f; the other two entries move by σ.
- **Boundary.** U = ∅: both sides are empty. What is forgotten: nothing; the point is renamed ∗ and remembered as the X-factor.

*Computational evidence.* For F ∈ {E, L, C, S, a, E(E₊)}: bijective for n ≤ 5 (S: n ≤ 4), natural under every permutation for n ≤ 4 (witness §1).

**Corollary 2.2.** *Independently proved.* (F•)• ≅ X·F′ + X²·F″, that is (XD)² = XD + X²D². By Theorem 2.1 twice, (F•)• ≅ X·(X·F′)′, and the product rule for the derivative, (X·K)′ ≅ K + X·K′ (the ∗ is either the X-point or lies in the K-part), gives the claim. This is the case F = X, G = F of the Weyl relation recorded in [species-differential-operators](species-differential-operators.md). *Computational evidence:* the counts n²|G[n]| = n|G[n]| + n(n−1)|G[n]| for G ∈ {E, C, L, a}, n ≤ 5 (witness §8). Only counts are checked here; the isomorphism rests on the argument.

## 3. The rules of Exercise 2.38

*Independently proved.* Each is a natural isomorphism by an explicit map whose inverse is the evident reassembly; naturality holds because each map uses only membership of the point, which transport preserves.

- **(a) Additivity.** ((i, s), u) ↦ (i, (s, u)) gives (F + G)• ≅ F• + G•.
- **(b) Product rule.** An (F·G)•-structure is (U₁, U₂, f, g, u). Send it to (U₁, U₂, (f, u), g) in F•·G if u ∈ U₁, and to (U₁, U₂, f, (g, u)) in F·G• otherwise. The two cases are disjoint and exhaust U.
- **(c) Chain rule.** Hypothesis G[∅] = ∅. An (F∘G)•-structure on U is (π, f, (g_B)_{B∈π}, u), π a partition of U into blocks, f ∈ F[π], g_B ∈ G[B]. Let B₀ be the block containing u. Send it to the pair formed by (π ∖ {B₀}, F[τ]f, (g_B)_{B≠B₀}) ∈ (F′∘G)[U ∖ B₀], where τ : π → (π ∖ {B₀}) + {∗} sends B₀ to ∗, and (g_{B₀}, u) ∈ G•[B₀]. The inverse puts B₀ back in place of ∗. Naturality: σ sends B₀ to the block of σ(u).

These also follow from Theorem 2.1 and the corresponding rules for the derivative, (F·G)′ = F′·G + F·G′ and (F∘G)′ = (F′∘G)·G′, by multiplying by X; the direct maps above avoid the detour. The source's (b) lacks an opening parenthesis in the extracted text (§10).

*Computational evidence.* (a) for (E, C), (L, a); (b) for (E, C), (L, a), (C, C); (c) for (E, C), (L, E₊), (C, L₊), (E, a), (a, E₊): bijective for n ≤ 5, natural for n ≤ 4 (witness §2).

## 4. Series: what a permutation fixes

**Proposition 4.1.** *Independently proved.* fix F•[σ] = c₁(σ)·fix F[σ] for σ ∈ S_n.

σ fixes (f, u) iff F[σ]f = f and σ(u) = u; the two conditions are independent, so the fixed pointed structures are the pairs of a fixed structure and a fixed point.

Since Z_F = Σ_n (1/n!) Σ_{σ∈S_n} fix F[σ] x₁^{c₁(σ)} x₂^{c₂(σ)} …, multiplying each term by c₁(σ) is applying x₁ ∂/∂x₁: this is Proposition 2.33 c. Setting x₁ = x, x_k = 0 (k ≥ 2) in c gives a; setting x_k = x^k in c gives b, because Burnside's lemma counts the unlabelled F•-structures of size n as (1/n!) Σ_σ fix F•[σ]. The source derives the proposition from F• = X·F′ instead (p. 48).

*Computational evidence.* The fixed-point identity for every σ ∈ S_n, and the orbit count of F•[n] by enumeration against (1/n!) Σ_σ c₁(σ) fix F[σ], for F ∈ {E, C, a, E(E₊)} (n ≤ 5) and {L, S, L(E₊)} (n ≤ 4) (witness §3).

## 5. Vertebrates, Cayley's formula and cutting off the head

**Theorem 5.1 (spine decomposition).** *Independently proved* (the equation V = L₊(A) is source-stated, p. 49, by a figure; this is its explicit form). V ≅ L₊(A).

- **Forward.** A vertebrate is (T, t, h): a tree with tail t and head h. Let t = v₀, v₁, …, v_k = h be the path from tail to head (k = 0 when the vertebrate is degenerate). Deleting the k spine edges leaves k + 1 subtrees; the one containing v_i, rooted at v_i, is an A-structure R_i. Send (T, t, h) to the list (R₀, …, R_k) of rooted trees on the partition of U by their vertex sets.
- **Inverse.** From a nonempty list (R₀, …, R_k) with roots r₀, …, r_k, join r_{i−1} to r_i for each i and take tail r₀, head r_k.
- **Inverse checks.** The joined graph is a tree (k edges between k + 1 trees, connecting them in a path) whose tail-to-head path is exactly r₀, …, r_k, so the forward map returns the list; conversely, the spine edges are exactly the joins.
- **Naturality.** Paths, components and roots are carried by any relabelling.

Then Z_V = Z_{L₊}∘Z_A = Z_A/(1 − Z_A), as the source states. V ≡ S₊(A) ≅ End₊ is only an equipotence: it replaces L₊ by the equipotent S₊ (*source-stated*, p. 49).

*Independently proved.* V and End₊ differ already in degree 2: on U = {1, 2} the transposition fixes no vertebrate (it would have to fix both the tail and the head), and fixes two endofunctions (the identity and the transposition itself, the only maps commuting with it). So fix V[(12)] = 0 ≠ 2 = fix End₊[(12)], and the cycle indices differ at x₂.

**Theorem 5.2 (cutting off the head; Ex. 2.39 a).** *Independently proved.* V ≅ A + A·V. A degenerate vertebrate (t = h) is a rooted tree (T, t). Otherwise let p be the neighbour of h on the spine; deleting the edge {p, h} leaves the subtree containing h, rooted at h, and a vertebrate on the rest, with tail t and new head p. The inverse joins the head of the vertebrate to the root of the rooted tree. It is natural for the reasons of Theorem 5.1, and is that theorem's L₊ = X + X·L₊ (detach the last entry of the list). The source writes V·A; the product is commutative up to natural isomorphism.

**Corollary 5.3 (Ex. 2.39 b).** *Independently proved.* For n ≥ 1, n^n = Σ_{k=0}^{n−1} C(n, k) k^k (n − k)^{n−k−1}, with the convention 0⁰ = 1. Taking cardinalities in Theorem 5.2 with ν_k = k^k and a_m = m^{m−1} (Example 2.34): ν_n = a_n + Σ_{k=1}^{n−1} C(n,k) ν_k a_{n−k}. The term k = n vanishes because A[∅] = ∅. The term a_n is the k = 0 summand of the source's sum only if 0⁰ = 1, which the exercise uses without stating it. *Computational evidence:* n ≤ 39 (witness §5b); counts ν_n = n^n (n ≤ 5), a_n = n^{n−1} and α_n = n^{n−2} (n ≤ 6) by enumeration of trees (witness §4).

*Computational evidence.* Theorems 5.1 and 5.2: bijective for n ≤ 5, natural for n ≤ 4 (witness §4, §5a).

## 6. Ballots and octopuses (Ex. 2.40)

**(a) Bal• ≅ Bal²·E•.** *Independently proved.* A pointed ballot is a list of nonempty blocks (B₁, …, B_k) with a point u in some B_i. Send it to the triple: the ballot (B₁, …, B_{i−1}), the ballot (B_{i+1}, …, B_k), and the pointed set (B_i, u). The inverse concatenates. This is the chain rule of §3 for Bal = L(E₊), with L′ ≅ L·L and E₊• = E•. *Series check:* x d/dx (2 − eˣ)⁻¹ = x eˣ/(2 − eˣ)². *Computational evidence:* bijective n ≤ 5, natural n ≤ 4 (witness §6a).

**(b) Oct• + L(2X) ≅ L·L(2X).** *Independently proved*, on the pointed reading (§10). Oct = C(L₊) is source-stated (Ex. 2.23 a, p. 65): an octopus is a cycle of nonempty lists (tentacles). L(2X) is the species of words in which each letter carries one of two colours. Define Φ on the summand L(2X) by w ↦ (∅, (), w). On Oct•, let the point u sit in tentacle T = (t₁, …, t_m) at position i. Send (octopus, u) to the pair formed by the nonempty list (t₁, …, t_i) and the coloured word made of t_{i+1}, …, t_m in colour 0, followed by the other tentacles in their cyclic order after T, each written with its first letter in colour 1 and the rest in colour 0.

- **Inverse.** Given (ℓ, w) with ℓ empty, it came from the summand L(2X). Otherwise split w before each letter of colour 1. The first piece, of colour 0 only, completes ℓ to the pointed tentacle, with u the last letter of ℓ. Each further piece is a tentacle, in cyclic order.
- **Why this is the chain rule.** Oct• ≅ L(L₊)·(L₊)• by §3, and (L₊)• ≅ L·X·L. The isomorphism L(2X) ≅ L·L(X·L) reads colour 1 as "starts a new block".
- **Naturality.** Only positions and colours are used.
- **Counts.** |Oct[n]| = (n − 1)!(2^n − 1) (*computational evidence*, n ≤ 6; the source's Ex. 2.23 d i gives the generating series). So |Oct•[n]| + |L(2X)[n]| = n!(2^n − 1) + n!·2^n = n!(2^{n+1} − 1) = |(L·L(2X))[n]|.

*Computational evidence:* bijective n ≤ 5, natural n ≤ 4 (witness §6b).

**(c) The cancellation-free core.** *Independently proved (second reading).* The map of (b) sends Oct• onto exactly the pairs (ℓ, w) with ℓ nonempty, so it is a natural isomorphism

  Oct• ≅ L₊·L(2X) = X·L·L(2X),

and Ex. 2.40 b is this isomorphism plus L(2X) on both sides, since L·L(2X) = L(2X) + L₊·L(2X) (split L = 1 + L₊). A second, independent route: pointing the isomorphism C(2X) ≅ Oct + C of [cartesian-product](cartesian-product.md) (a cycle of 2-coloured letters, colour 1 marking the first letter of each tentacle, the all-colour-0 cycles forming C) gives Oct• + C• ≅ C(2X)•, and C• ≅ X·L (open the cycle at the point) on both sides, so

  Oct• + X·L ≅ 2X·L(2X),

by writing the pointed octopus as a 2-coloured cycle and opening it at the point. Both are natural because they use only positions and colours. *Computational evidence:* both maps bijective with explicit inverse (first map) and commuting with a transposition and an n-cycle, hence with S_n, for n ≤ 6 (second-reading witness §A, §B).

## 7. Pointing of order n (Ex. 2.41)

**Theorem 7.1.** *Independently proved.* F^{•n} ≅ Σ_{π ∈ Π[n]} X^{|π|}·F^{(|π|)}, summed over the set partitions π of [n] = {1, …, n}; grouping by the number of blocks, F^{•n} ≅ Σ_{k=0}^{n} S(n, k) X^k F^{(k)}.

An F^{•n}-structure is (f, (u₁, …, u_n)), a sequence of n points of U with repetitions allowed. Let π be the partition of [n] by equal values, with blocks P₁, …, P_k listed by least element, and w_j the common value on P_j. Send the structure to the summand π, with the X^k-structure (w₁, …, w_k) (k distinct points of U, as a list) and the F^{(k)}-structure obtained from f by renaming w_j to ∗_j. The inverse renames ∗_j to w_j and sets u_i = w_j for i ∈ P_j. π is unchanged by transport, which acts on U and not on the positions 1, …, n, so the map is natural.

Taking cardinalities, n-fold pointing multiplies |F[m]| by m^n = Σ_k S(n,k) m(m − 1)⋯(m − k + 1). The source's hint, (XD)^n = Σ_k S(n,k) X^k D^k, is the operator form. Stirling numbers can be avoided: the natural index set is Π[n].

**Corollary 7.2 (Ex. 2.41 b).** *Independently proved.* X^n F^{(n)} = Σ_k s(n,k) (XD)^k F with signed Stirling numbers of the first kind, as an identity of series, and as an isomorphism of species after the negative terms are moved across:

X^n F^{(n)} + Σ_{n−k odd} |s(n,k)| F^{•k} ≅ Σ_{n−k even} |s(n,k)| F^{•k}.

By Theorem 7.1 both sides are isomorphic to Σ_j c_j X^j F^{(j)}. On the left c_j = δ_{jn} + Σ_{n−k odd} |s(n,k)| S(k,j); on the right c_j = Σ_{n−k even} |s(n,k)| S(k,j). These are equal by the orthogonality relation Σ_k s(n,k) S(k,j) = δ_{nj}. Equal nonnegative multiplicities give isomorphic sums.

*Computational evidence.* Theorem 7.1's map: bijective n ≤ 4, natural n ≤ 3, for (F, n) ∈ {(E, 2), (E, 3), (L, 2), (C, 3), (a, 2)}; S(n,k) as partition counts for n ≤ 8; orthogonality for n ≤ 12; Corollary 7.2 on counts for F ∈ {E, L, C, a}, m, n ≤ 5 (witness §9).

## 8. Expected number of components: (2.22)–(2.25), Ex. 2.42

*Independently proved* (the formulas are source-stated, p. 50). Hypotheses: F ≅ E(F^c), F^c[∅] = ∅, |F[n]| ≠ 0, and the uniform distribution on F[[n]].

- **(2.22).** Σ_{s∈F[[n]]} (number of components of s) = |E•(F^c)[n]|, since an E•(F^c)-structure is an F-structure with one distinguished component. By Theorem 2.1, E• ≅ X·E, so E•(F^c) ≅ F^c·E(F^c) ≅ F^c·F. At n = 0 both numerator and κ₀ are 0. Note that E•(F^c), with the point on the outer level, is not (E(F^c))• = F•, which points a vertex.
- **(2.23) Par = E(E₊).** |(E₊·Par)[n]| = Σ_{i=1}^n C(n,i) B_{n−i} = B_{n+1} − B_n by the Bell recurrence B_{n+1} = Σ_i C(n,i) B_{n−i}.
- **(2.24) S = E(C).** |(C·S)[n]| = Σ_{i=1}^n C(n,i)(i−1)!(n−i)! = n! Σ_{i=1}^n 1/i, so κ_n(S) = H_n. The source's H_n ∼ log n is the standard harmonic asymptotic, not argued here.
- **(2.25) G = E(G^c).** |(G^c·G)[n]| = Σ_{i=1}^n C(n,i) |G^c[i]| 2^{C(n−i,2)}, divided by |G[n]| = 2^{C(n,2)}.

*Computational evidence.* Averages by brute enumeration of all partitions and permutations (n ≤ 6) and all graphs (n ≤ 6, 32 768 graphs at n = 6), equal to the closed forms; (2.23) and (2.24) in counting form for n ≤ 30 (witness §7).

## 9. Members of a random assembly: mean and variance (Ex. 2.43)

**Theorem 9.1.** *Independently proved.* Let F = G(H), H[∅] = ∅, |F[n]| ≠ 0, s uniform in F[[n]], and θ_n(s) the number of members (blocks) of s. Then

E(θ_n) = |G•(H)[n]|/|F[n]|,  E(θ_n²) = |G••(H)[n]|/|F[n]|,  Var(θ_n) = |G••(H)[n]|/|F[n]| − E(θ_n)²,

which is the source's (i) and (ii). A G•(H)-structure is an F-structure with one distinguished member, so Σ_s θ_n(s) = |G•(H)[n]|. A G••(H)-structure is an F-structure with an ordered pair of distinguished members, possibly equal, so Σ_s θ_n(s)² = |G••(H)[n]|. Pointing G, rather than F, is what points members.

By Corollary 2.2, G••(H) ≅ H·G′(H) + H²·G″(H), so E(θ_n²) = (|H·G′(H)[n]| + |H²·G″(H)[n]|)/|F[n]|, which needs only first and second derivatives of G.

- **G = E (components).** E′ = E″ = E, so Var = (|F^c·F[n]| + |(F^c)²·F[n]|)/|F[n]| − κ_n². For permutations, the second count is n! Σ_{i+j≤n, i,j≥1} 1/(ij), and Var(cycles of a random permutation) = H_n − H_n^{(2)}, with H_n^{(2)} = Σ_{i≤n} 1/i². *Computational evidence:* the variance by enumeration for n ≤ 8 (witness §8). The closed form is derived via the generating function, not checked symbolically.
- **G = C (cyclic assemblies, Ex. 2.43 b).** C′ ≅ L and C″ ≅ L′ ≅ L², so C•(H) ≅ H·L(H) ≅ L₊(H) and H²·L(H)² ≅ L₊(H)². Pointing a member of a cyclic assembly opens it into a linear assembly that starts at that member:

  E(θ_n) = |L₊(H)[n]|/|C(H)[n]|,  E(θ_n²) = (|L₊(H)[n]| + |L₊(H)²[n]|)/|C(H)[n]|.

  For H = X, θ_n = n deterministically: E = n!/(n−1)! = n and Var = 0. For octopuses (H = L₊, θ = number of tentacles), with |L₊(L₊)[n]| = n!·2^{n−1} and |L₊(L₊)²[n]| = n!(n−1)2^{n−2}:

  E(θ_n) = n·2^{n−1}/(2^n − 1),  Var(θ_n) = n(n+1)2^{n−2}/(2^n − 1) − n²4^{n−1}/(2^n − 1)², n ≥ 1.

  The mean is about n/2. The variance formula holds already at n = 1 (where it gives 0); the earlier bound n ≥ 2 was needlessly strong (*second reading*; enumeration for 1 ≤ n ≤ 7, second-reading witness §D).

*Computational evidence.* Mean and variance by enumeration of all F-structures, against both counts, for (G, H) ∈ {(E, C), (E, E₊), (C, L₊), (C, X), (C, E₊), (E, a)} (n ≤ 6; (E, a) n ≤ 5) and (L, E₊) (number of levels of a ballot, n ≤ 5); the octopus closed forms against enumeration for 2 ≤ n ≤ 6 (witness §8).

## 10. Readings and source defects

- **Ex. 2.38 b** shows "F · G)•" in the extracted text: an opening parenthesis is missing. Read as (F·G)•. Typographical; confirmed in the page image (second reading).
- **Ex. 2.38 c** does not restate G[∅] = ∅, which substitution requires (Definition 2.14, p. 37).
- **Ex. 2.39 a** refers to "Example 3" for vertebrates. The vertebrates are Example 2.34 (p. 49). This reads as a stale cross-reference; "Example 3" is printed as plain text, not a live reference (page image, second reading).
- **Ex. 2.39 b** needs 0⁰ = 1 for its k = 0 term (§5).
- **Ex. 2.40 b** in the extracted text shows a dot on the line above "Oct", at the same offset as the dot over "Bal" in part a. The pointed reading Oct• + L(2X) = L·L(2X) is the true one. The unpointed reading fails at n = 2: |Oct[2]| + |L(2X)[2]| = 3 + 8 = 11 ≠ 14 = |(L·L(2X))[2]|. The page image (second reading) shows the dot as a superscript on Oct, exactly as on Bal in part a, so the source states the pointed, true form; this is no longer a reading but the printed statement. The right-hand side is printed L(X)·L(2X).
- **p. 48** cites Exercise 2.40 for "the main properties of the operation of pointing"; the rules are Exercise 2.38. Exercise 2.40 is about ballots and octopuses. The page image (second reading) shows "2.40" as a live cross-reference, so it is not a text-extraction artefact. *Unknown* whether this is a misnumbering or refers to the uses in 2.40; recorded as a reading.
- **(2.22)** is stated for n ≥ 0 with |F[n]| ≠ 0; it also requires F^c[∅] = ∅, implicit in F = E(F^c).

## 11. Open items

- *Unknown:* where `bll-1998` treats pointing, vertebrates and the expectation formulas, and whether the defects of §10 are present there.
- The species-level meaning of Corollary 7.2 without cancellation, as an identity of virtual species, is not developed here.
- Higher moments: E(θ_n^r) = |G^{•r}(H)[n]|/|F[n]| follows from Theorem 7.1 in the same way, since r-fold pointing of G distinguishes an r-tuple of members. Factorial moments are then E((θ_n)_r) = |H^r·G^{(r)}(H)[n]|/|F[n]|. *Independently proved by the same argument.* The second reading checked r = 3 for octopuses (C‴ = 2L³, so E((θ_n)₃) = n!·2·C(n−1, 2)·2^{n−3}/|Oct[n]|) by enumeration, 1 ≤ n ≤ 7 (second-reading witness §D).
