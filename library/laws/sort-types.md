# Types according to a sort: weighted k-sort species, transport, series, operations and summability

- **id:** `sort-types`
- **kind:** law (an operator on weighted multisort species, τ_{X_i;x_i}, with its transport; its series in k sorts with weights; the operations it commutes with by explicit natural maps; three operations it does not respect; iterated and total passage; an exact criterion for setting x_i := 1)
- **notation:** k sorts X₁, …, X_k; a *k-set* U = (U₁, …, U_k), a *multibijection* σ = (σ₁, …, σ_k). For a fixed sort i write U = (U°, U_i), where U° is the (k − 1)-set of the other sorts, and σ = ρ ⊕ θ with ρ a multibijection of the other sorts and θ : U_i → U′_i. R = K[[t₁, t₂, …]] or a polynomial ring over an integral domain K ⊆ ℂ (`bll-2013` Definition 3.6, p. 77), commutative. F = F_v a weighted k-sort species: summable R-weighted sets (F[U], v_U) and weight-preserving transports F[σ], functorial (`bll-2013` Definition 3.24, p. 87). Z_F(x_{1,1}, x_{1,2}, …; …; x_{k,1}, x_{k,2}, …) = Σ_{n} (1/n!) Σ_{σ} |Fix F[σ]|_v Π_{j,m} x_{j,m}^{σ_{j,m}}, n = (n₁, …, n_k), n! = n₁!⋯n_k!, σ ranging over S_{n₁} × ⋯ × S_{n_k}, σ_{j,m} the number of m-cycles of σ_j; this is Definition 3.27 (p. 90, two sorts) with the weighted inventory of Definition 3.8 (p. 78) in place of the count.
- **standing:** mixed, marked on each assertion. The source states the two-sort definition (Definition 3.30), the polynomiality condition (Definition 3.31), (3.15) and Exercise 3.28's three questions; it leaves the transport to the reader and states no proof. Every proof below is this record's. Finite checks: [witness.py](../../research/enrichment-and-transport/sort-types/witness.py), 49 130 checks, 0 failures, three negative controls rejected, exhaustive on every box of total size ≤ 4, about 7 s (§8). **Second reading 8 December 2026** by one reader (§10): every locator confirmed but one (Exercise 3.17, now located), every proof re-derived without finding an error, an independent witness green.
- **statement:** (1) The type of a k-sort structure according to X_i is its S(U_i)-orbit, weighted v(s)·x_i^{|U_i|}; transported by ρ ⊕ Id, these types form a (k − 1)-sort R[[x_i]]-weighted species τ_{X_i;x_i}F (§1). (2) Its cycle index is Z_F with x_{i,m} := x_i^m for every m, so x_i behaves like a weight; this is (3.15) in k sorts, with weights (§2). (3) Passages commute and compose: τ_{X_j}τ_{X_i} ≅ τ_{X_i,X_j} ≅ τ_{X_i}τ_{X_j}. Passing through every sort leaves a weighted set whose inventory is the type generating series F̃_v(x₁, …, x_k) (§3). (4) The passage commutes with +, ·, derivative and pointing in another sort. It also commutes with substitution, τ_{X_i}(F(G₁, …, G_m, X_i)) ≅ (τ_T F)(τ_{X_i}G₁, …, τ_{X_i}G_m), whenever no τ_{X_i}G_j has a structure on the empty (k − 1)-set; without that hypothesis the right side is undefined (§4). (5) It is not a congruence for ×, nor for derivative or pointing in X_i itself: τ_Y L₂(Y) ≅ τ_Y E₂(Y), but the two species separate after × L₂, after ∂/∂Y and after Y-pointing (§5). (6) x_i := 1 gives an R-weighted species τ_{X_i}F exactly when, for every U° and every monomial μ of R, [μ]v vanishes on all structures with |U_i| large enough. The source's two sufficient conditions are "finitely many types" and "polynomial in X_i". The first implies the second. For unweighted species both are equivalent to the criterion; for weighted species both are strictly stronger. Under Definition 3.25 the source's alternative notation F(X, 1) would denote F(X, 0), which is a different species (§6).
- **hypotheses:** finite sets; summable weighted sets in the sense of `bll-2013` Exercise 3.1 (p. 94); R commutative; x_i a new variable not occurring in R. §4's substitution needs the G_j to have no structure whose other-sort part is empty.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9; extracted text via `pdftotext -layout`, figures not seen; printed page = PDF leaf − 4): Definition 3.6 (p. 77), Definition 3.8 (p. 78), Definition 3.9 and Remark 3.10 (p. 79), Definition 3.24 (p. 87), Definition 3.25 (p. 88), Definition 3.27 with (3.13), (3.14) (p. 90), the canonical decomposition by multicardinality (p. 92), Definition 3.30 (pp. 92–93), Definition 3.31 (p. 93), Example 3.32 and (3.15) (pp. 93–94), Exercise 3.1 (p. 94), Exercise 3.17 (pp. 104–105), Exercise 3.28 (p. 107). `bll-1998` not read (no free copy); [163] (Joyal), cited on p. 93 for the notation F(X, 1), not read.
- **dependencies:** [multisort-species](multisort-species.md) §3 (the two-sort unweighted orbit-counting argument for (3.15 a), which §2 extends); [two-sort-species](two-sort-species.md) §0 and §§4, 7, 8 (instances: t_Y Γ, t_Y Sur, t_Y S; its "Not examined here" lists types according to X_i); [two-sort-function-species](two-sort-function-species.md) §1 (t_{Y;y}F(x) = F(x, y) iff S_V acts freely); [weighted-multisort-operations](weighted-multisort-operations.md) §1 (the weighted k-sort operations used in §4, §5); [weighted-species-exercises](weighted-species-exercises.md) (summability).

*Source-stated (Exercise 3.28, p. 107).* For an R-weighted k-sort species F_v and 1 ≤ i ≤ k: (a) define the type t_{X_i}s of an F_v-structure s according to X_i and its weight in R[[x_i]]; (b) define the R[[x_i]]-weighted species τ_{X_i;x_i}F_v of types according to X_i; (c) give finiteness conditions under which τ_{X_i}F_v = τ_{X_i;x_i}F_v|_{x_i=1} exists. The source's own text (pp. 92–93) does this for two sorts, leaves the transport "to the reader", and announces the k-sort version as this exercise. Its sentence on p. 93 writes the result as τ_{X_i;x_i}F_w(X₁, …, X_{i−1}, X_{i+1}, …, X_k), a (k − 1)-sort species.

## 1. The types and the species τ_{X_i;x_i}F (Ex. 3.28 a, b)

*Source-stated (Definition 3.30, pp. 92–93, two sorts).* s ∈ F[U, V] and t ∈ F[U′, V′] have the same type according to Y when U = U′ and t = F[Id_U + θ](s) for a bijection θ : V → V′; the class t_Y s has weight v(s)·y^{|V|}, and |t_Y F[U]|_w = F̃_v[U, Y)(y), the type generating series of the one-sort species V ↦ F[U, V].

**Definition 1 (k sorts; this record's completion).** For s ∈ F[U°, U_i] the *type of s according to X_i* is its orbit
t_{X_i}s = { F[Id_{U°} ⊕ θ](s) : θ : U_i → U′_i a bijection },
a class of structures with the same other-sort sets U°. Its weight is w(t_{X_i}s) = v(s)·x_i^{|U_i|} ∈ R[[x_i]]. This is well defined because transports preserve weight and |U_i| is constant on the class. Put τ_{X_i;x_i}F[U°] = { t_{X_i}s : s ∈ F[U°, U_i] for some finite set U_i }, and choose one representative U_i = [n] for each n, so that this is a set. For a multibijection ρ : U° → W°, define
τ_{X_i;x_i}F[ρ](t_{X_i}s) = t_{X_i}(F[ρ ⊕ Id_{U_i}](s)).

**Proposition 1.1 (independently proved).** τ_{X_i;x_i}F is a (k − 1)-sort R[[x_i]]-weighted species.
*Proof.* *Well defined:* F[ρ ⊕ Id](F[Id ⊕ θ]s) = F[ρ ⊕ θ]s = F[Id ⊕ θ](F[ρ ⊕ Id]s) by functoriality, since ρ ⊕ Id and Id ⊕ θ commute in the product of symmetric groupoids. So equivalent structures go to equivalent structures. *Functorial:* τ[ρ′ρ] = τ[ρ′]τ[ρ] and τ[Id] = Id follow from the same identities for F. *Weight-preserving:* v(F[ρ ⊕ Id]s) = v(s) and |U_i| is unchanged. *Summable in R[[x_i]]:* a monomial of R[[x_i]] is μ·x_i^n with μ a monomial of R. A type with [μx_i^n]w ≠ 0 has |U_i| = n and contains some s ∈ F[U°, [n]] with [μ]v(s) ≠ 0. There are finitely many such s, because F[U°, [n]] is summable, so there are finitely many such types. ∎

*Boundary cases.* If F[U°, U_i] is empty for every U_i, then τF[U°] is empty. The empty set U_i = ∅ contributes the structures of F[U°, ∅] unchanged, with weight v(s)·x_i⁰. For k = 1 the result is a 0-sort species, that is a single weighted set (§3).

## 2. Series: (3.15) in k sorts with weights

*Source-stated ((3.15), p. 94, two sorts).* Z_{τ_{Y;y}F}(x₁, x₂, …) = Z_F(x₁, x₂, …; y, y², y³, …); the type and labelled generating series follow by (3.13), (3.14). [multisort-species](multisort-species.md) §3 proves (3.15 a) for unweighted two-sort species.

**Lemma 2.1 (independently proved; the weighted fixed-type identity).** Fix U°, a permutation ρ of U° (componentwise), and n. Then

Σ_{types τ with |U_i| = n, τ[ρ]τ = τ} v(τ) = (1/n!) Σ_{θ ∈ S_n} |Fix F[ρ ⊕ θ]|_v.

*Proof.* For each monomial μ of R let A_μ = { s ∈ F[U°, [n]] : [μ]v(s) ≠ 0 }. It is finite (summability) and stable under every F[ρ′ ⊕ θ′], because weights are invariant. It suffices to prove the identity for the coefficient of μ, where both sides only see A_μ. The group H = S_n acts on A_μ by θ ↦ F[Id ⊕ θ], and g = F[ρ ⊕ Id] commutes with this action (Proposition 1.1). Let O be an H-orbit. If gO = O, pick s ∈ O. Then gs = h₀s for some h₀ ∈ H, and the θ with F[ρ ⊕ θ]s = s are θ = h₀⁻¹·(Stab s), a coset of the stabiliser of s, with |Stab s| elements. Summing over s ∈ O gives |O|·|Stab s| = n! pairs. If gO ≠ O, then gO is another orbit (g commutes with H) and F[ρ ⊕ θ]s = θ·(gs) ∈ gO, so no s ∈ O is fixed. Since [μ]v is constant on O, (1/n!) Σ_θ Σ_{s fixed} [μ]v(s) = Σ_{O : gO = O} [μ]v(O). The orbits with gO = O are exactly the types fixed by τ[ρ]. ∎

**Theorem 2.2 (independently proved; (3.15) for weighted k-sort species).** Z_{τ_{X_i;x_i}F} = Z_F with x_{i,m} := x_i^m for every m ≥ 1, the other variables unchanged. Hence the generating series of τF is Z_F at x_{j,1} = x_j, x_{j,m} = 0 for m ≥ 2 (j ≠ i) and x_{i,m} = x_i^m. Its type generating series is Z_F at x_{j,m} = x_j^m for every j, which is F̃_v(x₁, …, x_k) itself (Definition 3.27, (3.14)).
*Proof.* Multiply Lemma 2.1 by x_i^n p_ρ/n°!, where p_ρ is the monomial of ρ's cycle type and n°! = Π_{j≠i} n_j!, and sum. On the right, x_i^n = Π_m (x_i^m)^{θ_m} for every θ ∈ S_n. ∎

*Consequence (independently proved).* x_i enters the cycle index as a weight in the sense of Definition 3.9 (p. 79). When τ_{X_i;x_i}F is later used as an inner species of a plethysm, x_i is raised to the ℓ-th power in the ℓ-th term, which matches x_{i,mℓ} ↦ x_i^{mℓ} = (x_i^ℓ)^m. So Theorem 2.2 commutes with plethysm at the series level. §4 gives the species-level statement and its hypothesis.

## 3. Iterated passage and the passage through every sort

**Proposition 3.1 (independently proved).** For i ≠ j there are natural weight-preserving isomorphisms of (k − 2)-sort R[[x_i, x_j]]-weighted species
τ_{X_j;x_j}(τ_{X_i;x_i}F) ≅ τ_{\{X_i,X_j\}}F ≅ τ_{X_i;x_i}(τ_{X_j;x_j}F),
where the middle species has as structures the S(U_i) × S(U_j)-orbits, with weight v(s)·x_i^{|U_i|}x_j^{|U_j|}.
*Proof.* A structure of the left side is an S(U_j)-orbit of S(U_i)-orbits; S(U_j) acts on S(U_i)-orbits by τ_{X_i}F[⊕ θ_j], which is well defined by Proposition 1.1. The map to the S(U_i) × S(U_j)-orbit of any representative is well defined and onto. It is injective because two representatives in the same product orbit are related by θ_i ⊕ θ_j = (Id ⊕ θ_j)(θ_i ⊕ Id), which is first an X_i-step and then an X_j-step. Weights agree, and naturality in the remaining sorts is Proposition 1.1 applied twice. The right isomorphism is the same with i and j exchanged. ∎

**Corollary 3.2 (independently proved).** Passing through all k sorts leaves a 0-sort species, that is one summable R[[x₁, …, x_k]]-weighted set: the isomorphism types of F, each weighted v·Π x_j^{n_j}. Its inventory is F̃_v(x₁, …, x_k). For k = 1 this is the weighted type series of Definition 3.8 (p. 78). So the type generating series of any weighted multisort species is the inventory of an iterated passage to types, and Theorem 2.2 applied k times gives (3.14).

## 4. Operations the passage respects

Operations are those of [weighted-multisort-operations](weighted-multisort-operations.md) §1. Each isomorphism below is a natural, weight-preserving bijection. Each is checked as a map in the witness (§8), not only through series.

**Proposition 4.1 (independently proved).** τ_{X_i}(F + G) = τ_{X_i}F + τ_{X_i}G, and τ_{X_i}(F·G) ≅ τ_{X_i}F·τ_{X_i}G.
*Proof of the product.* An (F·G)-structure on (U°, U_i) is a dissection (V°, V_i) + (W°, W_i) with f ∈ F[V°, V_i] and g ∈ G[W°, W_i]. Transport by Id ⊕ θ keeps (V°, W°) and moves V_i, W_i to θV_i, θW_i. Send the class to (V°, W°; t_{X_i}f, t_{X_i}g). *Well defined:* clear. *Injective:* if (V°, W°) agree and t f = t f′ via θ₁ : V_i → V′_i, t g = t g′ via θ₂ : W_i → W′_i, then θ₁ + θ₂ is a bijection U_i → U′_i carrying one structure to the other. *Onto:* represent the two types on disjoint sets. *Weight:* v(f)v(g)x_i^{|V_i|+|W_i|}. *Naturality in ρ:* ρ acts on (V°, W°) and on f, g compatibly. ∎

**Proposition 4.2 (independently proved).** For j ≠ i: τ_{X_i}(∂F/∂X_j) = ∂(τ_{X_i}F)/∂X_j (equality of structure sets and transports), and τ_{X_i}(F^{•X_j}) ≅ (τ_{X_i}F)^{•X_j}.
*Proof.* Both sides of the first identity have, on U°, the S(U_i)-orbits on F[U° + {∗}_j, U_i]. The transport is t(F[ρ⁺ ⊕ Id]s) on both sides, with ρ⁺ fixing ∗. For pointing, an orbit of (s, u) with u ∈ U_j is sent to (t s, u); θ ∈ S(U_i) does not move u. ∎

**Theorem 4.3 (independently proved; substitution).** Let F = F(T₁, …, T_m, T) be an (m + 1)-sort R-weighted species and G₁, …, G_m R-weighted k-sort species such that no G_j has a structure whose other-sort part U° is empty. Equivalently, τ_{X_i}G_j(0) = 0. Then
τ_{X_i;x_i}( F(G₁, …, G_m, X_i) ) ≅ (τ_{T;x_i}F)(τ_{X_i;x_i}G₁, …, τ_{X_i;x_i}G_m)
as (k − 1)-sort R[[x_i]]-weighted species, by a natural weight-preserving map. The case m = 0 is the identity. The case where every G_j has no points of sort X_i at all is substitution into the other sorts, τ_{X_i}F(G₁, …, G_m, X_i) ≅ (τ_T F)(G₁, …, G_m). When F has no sort T, the statement is τ_{X_i}(F ∘ G) ≅ F ∘ τ_{X_i}G.
*Proof.* A structure on (U°, U_i) consists of: a set of blocks partitioning part of U° + U_i, each block coloured j and carrying a G_j-structure; the remaining points of U_i, which form the T-points; and an F-structure f whose T_j-points are the blocks coloured j (Definition 3.25, p. 88). By hypothesis every block meets U°, and the blocks are disjoint, so a block is determined by its other-sort part B°. Id ⊕ θ fixes every B°, carries the U_i-part of each block, and the T-points, to their images, and transports f along the induced identification of blocks (identity on the B°) and θ on the T-points. Send the orbit to
( {B°}, colours, (t_{X_i}g_B)_B, t_T f ),
where f is read with blocks labelled by their B°. *Well defined:* the image is unchanged by Id ⊕ θ. *Injective:* if two structures have the same image, choose θ_B realising each g_B ~ g′_B and θ_T realising f ~ f′. Then θ = Σ_B θ_B + θ_T is a bijection U_i → U′_i carrying one structure to the other. This step needs the blocks to be identified by their B°, which is exactly the hypothesis. *Onto:* choose representatives on disjoint sets. *Weight:* v(f)·Π v(g_B)·x_i^{|U_i|}, with |U_i| = Σ_B |B_i| + #T-points. *Naturality in ρ:* ρ acts on every B° and on f's block labels compatibly. ∎
*The hypothesis cannot be dropped (independently proved).* For G = X + Y (two sorts, i = Y), τ_Y G has the structure of weight y on the empty X-set. The right side E(τ_Y G) is then undefined, and Definition 3.25's convention F(G) = F(G − G(0)) gives E(X), whereas τ_Y E(X + Y) = E(X)·Σ_n y^n. (The left side follows from Proposition 4.1 and τ_Y E(Y) = Σ_n y^n.)

## 5. Operations the passage does not respect

**Proposition 5.1 (independently proved).** The passage τ_{X_i} is not a congruence for ×, nor for ∂/∂X_i or X_i-pointing. No operation on τ_{X_i}F alone computes τ_{X_i}(F × L₂(X_i)), τ_{X_i}(∂F/∂X_i) or τ_{X_i}(F^{•X_i}).
*Proof.* Take k = 2, i = Y, F₁ = L₂(Y) and F₂ = E₂(Y). Each has one Y-type, on the empty X-set, of weight y², so τ_Y F₁ = τ_Y F₂. However:
- L₂ × L₂ has 4 structures on a 2-set, forming 2 orbits under S₂ (the diagonal pairs and the anti-diagonal pairs), while E₂ × L₂ has 2 structures in 1 orbit. So τ_Y(F₁ × L₂) = 2y² ≠ y² = τ_Y(F₂ × L₂).
- ∂L₂/∂Y = 2Y and ∂E₂/∂Y = Y, so the τ_Y are 2y and y.
- L₂^{•Y} has 4 structures on a 2-set in 2 orbits; E₂^{•Y} has 2 in 1 orbit. ∎

*Why (independently proved).* Theorem 2.2 replaces x_{i,m} by x_i^m. This substitution is not compatible with the Hadamard-type product of cycle indices behind ×, nor with ∂/∂x_{i,1}. Both need the separate variables x_{i,m}, and the substitution identifies them.

## 6. Setting x_i := 1 (Ex. 3.28 c)

*Source-stated (p. 93, two sorts).* One may sometimes set y = 1. Sufficient conditions are that every t_Y F[U] is finite, or that F is polynomial in Y (Definition 3.31: for each n there is N with F_{n,k} = 0 for k ≥ N). Then t_Y F = τ_{Y;y}F|_{y=1}, "which could also be denoted by F(X, 1)", with a reference to [163] §2.1. Example: Γ (graphs with labelled edges) is polynomial in Y, and t_Y Γ is the species of simple graphs.

**Theorem 6.1 (independently proved; exact criterion).** τ_{X_i}F := τ_{X_i;x_i}F|_{x_i=1} is an R-weighted (k − 1)-sort species (each τ_{X_i}F[U°] summable in R) if and only if

(B) for every (k − 1)-set U° and every monomial μ of R there is N with [μ]v(s) = 0 for every s ∈ F[U°, U_i] with |U_i| > N.

Then Z_{τ_{X_i}F} = Z_F with x_{i,m} := 1 for every m, and the substitution converges coefficientwise in R.
*Proof.* At x_i = 1 the weight of a type is v(s) ∈ R. (⇐) The types with [μ]v ≠ 0 have |U_i| ≤ N. For each n there are finitely many of them (Proposition 1.1), so finitely many in all. (⇒) If (B) fails for U° and μ, then for infinitely many n some type of size n has [μ]v ≠ 0. These types are distinct, so τF[U°] is not summable. For the series, the coefficient of μ·p_ρ in Z_{τ;x_i} is a polynomial in x_i by (B), so it can be evaluated at x_i = 1. Transport and functoriality are unchanged from Proposition 1.1. ∎

**Corollary 6.2 (independently proved; the source's two conditions).** "Finitely many types" ⇒ "polynomial in X_i" ⇒ (B). A non-polynomial F has infinitely many non-empty F[U°, n] and hence infinitely many types. Conversely, a polynomial F has finitely many n, and each F[U°, n]/S_n is summable. For unweighted species, and more generally for weights that are non-zero constants of K, all three conditions are equivalent, since F[U°, n] is then finite and every type contributes a non-zero constant. For weighted species both of the source's conditions are strictly stronger than (B). E_u(Y) with weight u^{|V|}, u a variable of R, is not polynomial in Y, yet satisfies (B): τ_Y E_u = Σ_n u^n = 1/(1 − u) on the empty X-set. A polynomial weighted F may have F[U°, n] infinite and summable, so finiteness of the type sets can also fail. *Edge case:* Exercise 3.1's summability allows infinitely many structures of weight 0. These are invisible to (B) but make the type sets infinite. The criterion is about weights, not cardinalities.

**Example 6.3 (independently proved).** Γ_mult (multigraphs with labelled edges, `bll-2013` p. 94; Exercise 3.17, pp. 104–105) fails (B) at U = {a, b}: for every k the multigraphs with k edges all joining a and b form exactly one Y-type. So t_Y Γ_mult does not exist, and the multigraph species needs the weight y, as the source says (p. 94). *(Second reading: the locator was "p. 94, Exercise 3.17"; the exercise is on pp. 104–105, and its part a iii, t_{Y;y}Γ_mult(x) = Σ_n (1/(1 − y))^{C(n,2)} xⁿ/n!, is this example's series: one factor 1/(1 − y) per pair of vertices, so at n = 2 the coefficient of y^k is 1 for every k.)*

*The notation F(X, 1) (independently proved; reading of p. 93).* Under the substitution convention of Definition 3.25 (p. 88), F(X, 1) = F(X, 1 − 1) = F(X, 0), the X-structures with no Y-points. That is not t_Y F. For F = Y·Y, t_Y F = 1 (one type, on the empty X-set) but F(X, 0) = 0. Already at the series level, t_Y F(x) = Z_F(x, 0, 0, …; 1, 1, 1, …) while F(x, 1) = Z_F(x, 0, 0, …; 1, 0, 0, …). The two agree exactly when S(V) acts freely on every F[U, V], as [two-sort-function-species](two-sort-function-species.md) §1 shows at the level of y. So F(X, 1) must be read in the sense of [163], not as an instance of Definition 3.25. *Unknown:* [163]'s own definition, which was not read.

## 7. Where this sits

The record makes two things explicit. First, Definition 3.30's passage is the general mechanism behind several earlier records' instances: t_Y Γ = G_y, t_Y Sur = Par_y and t_Y S in [two-sort-species](two-sort-species.md) §§4, 7, 8, and the Y-freeness criterion of [two-sort-function-species](two-sort-function-species.md) §1. Second, x_i is a weight in the full sense of §3.1: (3.15) is the statement that passing to types turns a sort into a weight that plethysm raises to powers, and §§4–5 list which operations survive that conversion. The iterated form (§3) also states Definition 3.8's and (3.14)'s type series as inventories of a passage, so the unlabelled enumeration of chapter 1 is the case "pass through every sort".

## 8. Computational evidence

*Computational evidence.* [witness.py](../../research/enrichment-and-transport/sort-types/witness.py), pure Python, explicit structures and transports: 49 130 checks, 0 failures, exhaustive on every box of total size ≤ 4 in all sorts (output in [witness-output.txt](../../research/enrichment-and-transport/sort-types/witness-output.txt); process notes in the [log](../../research/enrichment-and-transport/sort-types/log.md)). Finite checks corroborate the proofs; they prove nothing in general. The species used are Φ_t(X, Y) (functions, weight t^{|image|}), S_u(X + Y) (permutations, weight u^{#cycles}), Γ_t(X, Y) (graphs with labelled edges, weight t^{#isolated vertices}), H3_t(X, Y, Z) (a map Z → X together with a relation in X × Y, weight t^{|relation|}), their products, C_s(X) (cyclic orders, weight s^{n}), L₂(Y), E₂(Y), Y·Y and E_u(Y).

| claim | check |
|---|---|
| Prop. 1.1 | well-definedness on every structure, functoriality on all pairs, identity, weight under automorphisms and a relabelling; both sorts of every two-sort species, all three sorts of H3 |
| Lemma 2.1 / Thm 2.2 | the fixed-type identity for every ρ of every other-sort box and every n_i, exact polynomial comparison |
| Prop. 3.1 | both orders on H3, as explicit maps: injective, onto, weight, natural in X |
| Prop. 4.1 | Φ·Γ and S·Φ, explicit map: well defined on whole classes, injective, onto, weight |
| Prop. 4.2 | ∂/∂X and X-pointing for Φ, S, Γ: equal sets, weights and transports; pointing map bijective |
| Thm 4.3 | Φ(C_s(X), Y), Γ(C_s(X), Y); C_s(Φ⁺), E(Φ⁺), C_s(S⁺) with Φ⁺, S⁺ restricted to a non-empty X-part: explicit map well defined, injective, onto, weight, natural |
| Prop. 5.1 | the three separations, numerically |
| Thm 6.1, Ex. 6.3 | E_u(Y) inventory u^n; one Γ_mult type for each k ≤ 6; τ_Y(Y·Y) = 1 |

Negative controls, run by the same harness: (a) Theorem 2.2 with x_{i,m} := x_i in place of x_i^m; (b) the fixed points of F[ρ ⊕ Id] in place of the Burnside average; (c) Σ over |U_Z| of |τ_Y H3[U_X, U_Z]| in place of |τ_{Y,Z}H3[U_X]|.

## 9. Open

- *Not attempted:* a species-level description of τ_{X_i}(F(G₁, …, G_m)) when some G_j has structures with empty other-sort part. Only the series (Theorem 2.2 applied to the composite) is known here. The same holds for functorial composition. *(Second reading: the substitution case is closed by [sort-types-substitution](sort-types-substitution.md) Theorem 2; functorial composition remains not attempted.)*
- *Unknown:* `bll-1998`'s treatment, which was not read. Joyal [163]'s definition of F(X, 1) and the conditions stated there were also not read.
- Second reading: done once (§10); a second independent reader would still add standing.

## 10. Second reading (8 December 2026)

*One reader, independent of the author; log in [log.md](../../research/enrichment-and-transport/sort-types-second-reading/log.md), findings in [findings.tsv](../../research/enrichment-and-transport/sort-types-second-reading/findings.tsv).* Every assertion was re-read against `bll-2013` pp. 39, 64, 77–80, 87–94, 104–109 in extracted text (not image-checked). Every locator but one was confirmed; Exercise 3.17 is on pp. 104–105, not p. 94 (§6, corrected). Every "independently proved" argument was re-derived before the record's proof was read, with no error found: Lemma 2.1's coset count, Proposition 3.1's product-orbit argument, Theorem 4.3's identification of blocks by their other-sort part, the three separations of Proposition 5.1, and both directions of Theorem 6.1. The first witness re-runs green (49 130 checks, 0 failures).

A second witness, [witness.py](../../research/enrichment-and-transport/sort-types-second-reading/witness.py), was written without opening the first. It uses other species: injections Y → X weighted by uncovered points, Γ_mult, linear orders weighted by sort changes, set partitions weighted by mixed blocks, and S(X + Y). It checks, on boxes |U| ≤ 2, |V| ≤ 3: Lemma 2.1 for every ρ; Theorem 2.2 against the brute-force two-sort cycle index; Proposition 3.1 as an explicit map on functions Z → X + Y; Propositions 4.1 and 4.2 at the level of cycle indices; Theorem 4.3 for E, C, L over X·E(Y) with the extra sort; and the values of Proposition 5.1, Theorem 6.1 and Example 6.3. Two source-stated series follow from Theorem 2.2 and agree: Exercise 3.17 a iii (types of multigraphs, n ≤ 3, k ≤ 3) and Exercise 3.26 b (the cycle index Π_k 1/(1 − x_k − y^k) of t_{Y;y}S and its labelled series, as in [two-sort-species](two-sort-species.md) Corollary 8.2). Negative control (a), x_{i,m} := x_i, is rejected on Γ_mult, set partitions and S(X + Y).

*Not changed.* The sentence in §4 that calls F(G) = F(G − G(0)) "Definition 3.25's convention" is accurate in effect but is a consequence, not a stated convention: Definition 3.25 sums over partitions, whose classes are non-empty ([weighted-multisort-operations](weighted-multisort-operations.md) §4).

