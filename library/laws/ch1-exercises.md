# Chapter 1's open exercises: transport by image, species by axioms, chains, octopuses, small trees, coefficient extraction as an operator image, limits

- **id:** `ch1-exercises`
- **kind:** law (a package: the remaining Examples and Exercises of `bll-2013` chapter 1, each stated, proved or refuted with a finite check)
- **notation:** F[U] the F-structures on a finite set U, F[σ] the transport along a bijection σ : U → V, written σ·s. ℘^[2][U] the 2-element subsets of U. For a relation, set or set system s built from elements of U, σ·s is its *image*: replace every element u occurring in s by σ(u). type(σ) = (σ₁, σ₂, …), σ_k the number of k-cycles. K a commutative ring of coefficients; θ_i = x_i ∂/∂x_i the Euler operator in x_i, which multiplies the monomial x^m by m_i. For multi-indices, x^n = x₁^{n₁}⋯x_k^{n_k}, and m ≤ n componentwise.
- **standing:** mixed, marked per assertion. Finite checks in research/species-foundations/ch1-exercises/witness.py (74 349 checks, 0 failures, about 2 s; ten mutations, each detected). Nothing here has had a second reader.
- **statement:** (1) Transport by image is functorial for every species defined by set-theoretic axioms whose axioms mention no particular element (Ex. 1.1 for graphs; Ex. 1.4 for G^c, D, a, ℘, Par, Inv, S, C, L; transport of E, ε, X, 1, 0 in Ex. 1.3). (2) Example 1.1's rooted tree has automorphism group S₃ (its three leaves under c), so its isomorphism class on its 6-set has 120 members; Figure 1.4's automorphism is a 3-cycle of those leaves. (3) Chains (Ex. 1.5) are path graphs; forgetting the orientation of a linear order is a natural 2-to-1 map L_{≥2} → Cha_{≥2}; |Cha[n]| = n!/2 for n ≥ 2, one type per n ≥ 1, and Z_Cha = x₁ + Σ_{n≥2} ½(x₁ⁿ + x₁^{n mod 2} x₂^{⌊n/2⌋}). (4) Octopuses (Ex. 1.7) are, by axioms, the connected endofunctions in which each point has at most one non-recurrent preimage; this species is naturally isomorphic to the constructive description (a cyclic order of tentacles, each a nonempty linear order), and |Oct[n]| = (n − 1)!(2ⁿ − 1). (5) Ex. 1.9: 0, 1, 1, 3, 16 trees on ∅, [1], …, [4] (listed), and 1, 1, 1, 2, 3, 6, 11 unlabelled trees on 1, …, 7 vertices (listed). (6) Coefficient extraction is linear, and c_n[x^n]H = (c_n / n₁!⋯n_k!)·(∂₁^{n₁}⋯∂_k^{n_k}H)(0) (Ex. 1.20). (7) Over a ℚ-algebra, [x^n]h = 0 iff h = (Σ_i (θ_i − n_i)²) w for some w (Ex. 1.21 a, c); the general comparison of two coefficients is the same statement at the index n + m (Ex. 1.21 b, d). The exercise names no hypothesis on K, and the statement fails over ℤ and over every field of positive characteristic; the squares in c) are necessary as soon as k ≥ 2. (8) Convergence of species implies convergence of all three associated series (Ex. 1.22 b); the converse fails already for the generating series (L and S).
- **hypotheses:** Definition 1.3 (finite sets, bijections, finite F[U]). For (7): K a ℚ-algebra (every nonzero integer invertible); see §8 for the counterexamples otherwise. Conventions where the source leaves the empty set open are named where used (§3, §5, §6).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text, with printed pp. 7, 23, 24, 25–26 image-checked (leaves 11, 27, 28, 29–30; printed page = PDF leaf − 4): Example 1.1 and Figures 1.2–1.4 (pp. 6–7); Example 1.2 with equations (1.1), (1.2) (pp. 7–8); Definitions 1.3, 1.4 (p. 9); the species defined by axioms, §1.1.2, with (1.5) and the End transport (pp. 10–11); the explicit constructions E, ε, X, 1, 0, §1.1.3 (p. 11); equations (1.7)–(1.9) (pp. 14–15), (1.10) j)–l) (p. 15); (1.14), Definitions 1.20, 1.21 (pp. 22–23); Exercises 1.1, 1.3–1.5 (p. 23), 1.7, 1.9 (p. 24), 1.20, 1.21 a (p. 25), 1.21 b–d, 1.22 (p. 26); Cayley's count stated for n ≥ 1 (p. 49). `bll-1998` was not read (no accessible copy); any correspondence with it is unknown.
- **dependencies:** [species-axioms-and-cycle-types](species-axioms-and-cycle-types.md) (Ex. 1.2: transports are bijections; types are orbits; class sizes), [associated-series](associated-series.md) (fixed points of E, ε, X, 1, 0, G, D, End, Inv, C, L, S, ℘ and the series they give, used and not restated), [derivative-exercises](derivative-exercises.md) §3 and [two-sort-species](two-sort-species.md) §2 (octopuses as C(L₊), their derivative and alternating variant).

## 1. Transport by image (Ex. 1.1, Example 1.2, Ex. 1.3, Ex. 1.4)

*Independently proved.* Let s be built from elements of U by finitely many set and tuple formations (an edge set, a set of ordered pairs, a set of blocks, a subset). Define σ·s by replacing each element u by σ(u). Then id·s = s, and (τ∘σ)·s = τ·(σ·s) because both replace u by τ(σ(u)) at every occurrence. This is all Exercise 1.1 asks of graphs: for g = (γ, U), σ·γ = {{σx, σy} : {x, y} ∈ γ} is again a set of 2-subsets of V (σ injective, so σx ≠ σy), and (1.1), (1.2) are the two identities just shown. *Finite check:* well-definedness and (1.1)–(1.2) on all graphs and all pairs of permutations for n ≤ 3, on generators for n ≤ 5, and through three distinct label sets U → V → W.

**When an axiom system defines a species (§1.1.2).** If the axioms A are set-theoretic formulas in U and s that mention no specific element (they may quantify over elements, subsets or families of subsets of U, as G^c and Par do), then a bijection σ carries models of A on U to models on V: σ extends to the sets built from U by image, and that extension preserves membership, so it preserves every such formula, so F[U] = {models on U} with transport by image is a species. This is the whole content of "transport is carried out in the natural fashion"; the hypothesis that A names no element is what fails for, say, "the subsets containing 1".

**Ex. 1.3, the explicit species (§1.1.3).** *Independently proved; checked n ≤ 5.*

| species | F[U] | F[σ] | fix F[σ] |
|---|---|---|---|
| E | {U} | U ↦ V | 1 |
| ε | U | u ↦ σ(u): the transport is σ itself | σ₁ |
| X | {U} if |U| = 1, else ∅ | U ↦ V when |U| = 1, else the empty map | 1 if n = 1, else 0 |
| 1 | {∅} if U = ∅, else ∅ | the identity of {∅} when U = ∅ (the only bijection ∅ → ∅), else the empty map | 1 if n = 0, else 0 |
| 0 | ∅ | the empty map ∅ → ∅ | 0 |

ε is the species whose transports are the bijections themselves; its cycle type is type(σ). E, X and 1 are the cases in which F[U] has at most one element, so every transport is forced.

**Ex. 1.4, axioms and transports.** Each is a model class on U; transport is by image in every case. *Proved (transport by the paragraph above); counts checked against an independent route.*

| species | shape of s | axioms | check (n ≤ N, against) |
|---|---|---|---|
| G^c | γ ⊆ ℘^[2][U] | U ≠ ∅, and every ∅ ≠ S ⊊ U is crossed by an edge | N = 5, against c_n = g_n − Σ_{k<n} C(n−1, k−1) c_k g_{n−k} (the component of a fixed vertex), g_n = 2^{C(n,2)}: 0, 1, 1, 4, 38, 728 |
| D | ψ ⊆ U × U | none (loops allowed, as (1.10) k) D(x) = Σ 2^{n²}xⁿ/n! requires) | N = 3, against 2^{n²} |
| a | γ ⊆ ℘^[2][U] | connected (as for G^c) and |γ| = |U| − 1 | N = 5, against n^{n−2} (n ≥ 1) |
| ℘ | S ⊆ U | none | N = 5, against 2ⁿ |
| Par | π ⊆ ℘[U] | blocks nonempty, pairwise disjoint, union U | N = 4, against B_{n+1} = Σ C(n, k) B_k |
| Inv | ψ as in (1.5) | ψ∘ψ = Id | N = 5, against t_n = t_{n−1} + (n−1)t_{n−2} |
| S | ψ as in (1.5) | ψ injective | N = 5, against n! |
| C | ψ as in (1.5) | U ≠ ∅, ψ injective, and for all x, y some ψ^k(x) = y | N = 5, against (n−1)! |
| L | ≤ ⊆ U × U | reflexive, antisymmetric, transitive, total | N = 3, against n! |

Checked for each: transport of a model is a model and the image of F[U] is F[V] (every σ ∈ S_n), and functoriality. For End, transport by image of the functional digraph equals σ∘ψ∘σ⁻¹, as the source derives on pp. 10–11 (checked for every ψ and σ, n ≤ 4). *Conventions:* G^c, a and C are empty on ∅ because the axiom asks U ≠ ∅; the source's later use G = E(G^c) and its statement of Cayley's count for n ≥ 1 (p. 49) are consistent with that choice, but chapter 1 does not state it. Par[∅] = {∅} and L[∅] = {∅} are what the axioms give.

## 2. Example 1.1: the rooted tree of Figure 1.2

*Reading of a raster figure (printed p. 7), then independently checked.* The tree s on U = {a, …, f} is rooted at d with children a and c, and c has the three children b, e, f. The dashed arrows of Figure 1.2 give σ: a ↦ x, b ↦ 4, c ↦ u, d ↦ v, e ↦ 5, f ↦ 3, and σ·s is the tree rooted at v with children x and u, u having children 4, 5, 3, which is what the lower panel shows. The text says "Figure 1.1" for this bijection (pp. 6–7); Figure 1.1 is the earlier pair of examples (a rooted tree and an oriented cycle), and the bijection is drawn in Figure 1.2.

*Proved.* Aut(s) consists of the permutations of {b, e, f} (an automorphism fixes the root, so fixes d; it preserves depth and subtree shape, and a, c have non-isomorphic subtrees, so both are fixed; the leaves under c may be permuted freely). Hence |Aut(s)| = 6, and the isomorphism class of s on U has 6!/6 = 120 members. Figure 1.4's automorphism sends b ↦ f ↦ e ↦ b. *Finite check:* enumeration of all 6⁵ = 7776 rooted trees on U (Cayley's n^{n−1}), the 120-element class found by canonical form and again as the orbit of s, the automorphism group by brute force over S₆.

## 3. Chains (Ex. 1.5)

*Definition (independently formulated; the source asks for one).* Cha[U] is the set of path graphs on U: edge sets γ ⊆ ℘^[2][U] that form a tree (§1, axioms of a) in which every vertex has degree at most 2; transport by image. Figure 1.12 (raster, printed p. 23, leaf 27) shows five vertices joined in a line, with no arrows and no labels, which is what this definition describes. Cha[∅] = ∅ here, by the tree axiom; a convention admitting an empty chain would add 1 to the series and nothing else.

*Proved.* (a) Forgetting the direction: a linear order u₁ < ⋯ < u_n gives the path {u₁u₂, …, u_{n−1}u_n}. This map L[U] → Cha[U] is natural (it commutes with transport by image), surjective, and its fibres are {λ, reversed λ}, of size 2 when n ≥ 2 and 1 when n = 1. Hence |Cha[n]| = n!/2 for n ≥ 2 and 1 for n = 1, and Cha(x) = x + x²/(2(1 − x)). (b) All chains on an n-set are isomorphic (L has one type and the map is natural), so the type series is x/(1 − x). (c) fix Cha[σ] for n ≥ 2: a chain is fixed by σ ≠ id iff σ is its end-to-end reversal, an involution of type 1^{n mod 2} 2^{⌊n/2⌋}; for such an involution with m = ⌊n/2⌋ two-cycles, the fixed chains are counted by ordering the m pairs outward from the centre (m!), choosing a side for each (2^m), and identifying a chain with its reversal (÷ 2): 2^{m−1}·m!. Dividing by z = 2^m·m! gives the coefficient ½, so

Z_Cha = x₁ + Σ_{n≥2} ½(x₁ⁿ + x₁^{n mod 2} x₂^{⌊n/2⌋}).

Specialising x_k = x^k gives one type per n, as (b) requires. (d) For n ≥ 2, 2·Cha_n and L_n are equipotent but not isomorphic as S_n-sets: L[n] is a free orbit, while every chain is fixed by its reversal. *Finite check:* counts n ≤ 6, naturality of the forgetful map n ≤ 5, fixed points for every σ (n ≤ 5) and every cycle type (n = 6), one orbit per n, non-free action.

## 4. Octopuses (Ex. 1.7)

*Reading of a raster figure (printed p. 24, 80 dpi).* Figure 1.13 shows an oriented cycle (arrows along it) with a path, possibly of length zero, hanging from each cycle vertex.

*Two descriptions, independently formulated, and a natural isomorphism between them.* (i) **Constructive.** An octopus on U is a set partition of U into nonempty blocks (the tentacles), a linear order on each block (the first element is the one on the body), and a cyclic order on the set of blocks; transport by image. This is C(L₊) in the operations of chapter 2, as recorded in [derivative-exercises](derivative-exercises.md). (ii) **Axiomatic, inside End.** An octopus is an endofunction ψ of U ≠ ∅ whose functional digraph is connected and in which every point has at most one preimage outside the set R of recurrent points (R = the points on cycles of ψ). The map from (i) to (ii): send each tentacle head to the head of the next tentacle on the cycle, and every other element to its predecessor in its tentacle. Inverse: R is the single cycle of ψ (connectedness), the tentacle at r ∈ R is r followed by its chain of non-recurrent preimages (unique at each step by the axiom), and the cyclic order of blocks is that of ψ on R. Both constructions are made from the structure alone, so they commute with transport by image. *Finite check:* the two descriptions produce the same set of functional digraphs for n ≤ 5, closed under every transport.

*Proved.* |Oct[n]| = Σ_k C(n − 1, k − 1)·(n!/k!)·(k − 1)! (k tentacles: Lah number of linear orders on k blocks, times cyclic orders) = (n − 1)!·Σ_k C(n, k) = (n − 1)!(2ⁿ − 1), using C(n − 1, k − 1)/k = C(n, k)/n. Hence Oct(x) = log((1 − x)/(1 − 2x)), as − log(1 − x/(1 − x)) gives. Checked: n ≤ 5 by both descriptions, the Lah identity n ≤ 11. The reference [20] cited in the exercise was not consulted.

## 5. Small trees (Ex. 1.9)

*Computational evidence (complete enumeration), with independent counts.* (a) Trees in the sense of the species a (§1): on ∅ none (convention of §1; the exercise lists ∅, and if a tree on ∅ were admitted there would be exactly one, the empty graph), on {1} one, on {1, 2} one, on {1, 2, 3} three (the three paths), on {1, 2, 3, 4} sixteen (twelve paths and four stars). The full list is research/species-foundations/ch1-exercises/trees-labelled.tsv. (b) Unlabelled trees with 1, …, 7 vertices: 1, 1, 1, 2, 3, 6, 11, 25 in all, listed by a canonical centre code in research/species-foundations/ch1-exercises/trees-unlabelled.tsv with the number of labelled trees of each type, their edge count and maximum degree. *Checks:* labelled counts against n^{n−2}; types obtained as orbits of all labelled trees (Prüfer sequences) and their number compared with Otter's formula t_n = r_n − ½(Σ_{i+j=n} r_i r_j − [n even] r_{n/2}) from the rooted counts r_n (computed by their own recurrence); for n ≤ 6 the class sizes times |Aut| (brute force) equal n!.

## 6. Coefficient extraction (Ex. 1.20)

*Independently proved.* a) For a fixed index n, H ↦ c_n[x^n]H is a K-linear map K[[x]] → K, since addition and scalar multiplication of series act coefficientwise; (1.7) and (1.8) are the cases c = 1 and c_n = n! in one variable. b) Each ∂_i^{n_i} sends x^m to m_i(m_i − 1)⋯(m_i − n_i + 1) x^{m − n_i e_i}, so the product ∂₁^{n₁}⋯∂_k^{n_k} followed by evaluation at x = 0 kills every monomial except x^n, which goes to n₁!⋯n_k!. Hence c_n[x^n]H = (c_n/(n₁!⋯n_k!))·(∂₁^{n₁}⋯∂_k^{n_k} H)|_{x=0}, needing n₁!⋯n_k! invertible in K. For exponential series (c_n = n!) this is the Taylor formula stated after (1.8); for the index series, with c_{n₁,n₂,…} = 1^{n₁}n₁! 2^{n₂}n₂!⋯, the factor is ∏ k^{n_k}. Evaluation at 0 is itself the image of the projection onto constants, so the whole map is "differentiate, then take the constant term". *Finite check:* both statements on 60 random rational series in 1–3 variables.

## 7. The image of θ − n (Ex. 1.21)

*Independently proved, K a ℚ-algebra.* a) θ = t d/dt multiplies t^k by k, so (θ − n)w = Σ_k (k − n) w_k t^k. Its t^n coefficient is always 0; conversely, if u_n = 0, then w_k = u_k/(k − n) (k ≠ n) and w_n arbitrary solves (θ − n)w = u. So the image of θ − n is exactly {u : [t^n]u = 0}, and its kernel is K·t^n. b) Put U = n_{⟨n−k⟩}u − t^{n−k}v with n_{⟨n−k⟩} = n!/k!. Its t^n coefficient is (n!/k!)u_n − v_k, so by a) U lies in the image of θ − n iff n![t^n]u = k![t^k]v, which is the statement. c) In k variables, D = Σ_i (θ_i − n_i)² multiplies x^m by d(m) = Σ_i (m_i − n_i)², a nonnegative integer that vanishes only at m = n; so D's image is {h : [x^n]h = 0}, with w_m = h_m/d(m). d) *Formulated here.* For nonzero c_n, c_m and multi-indices n, m:

c_n[x^n]u = c_m[x^m]v  ⇔  c_n x^m u − c_m x^n v = Σ_i (θ_i − n_i − m_i)² w for some w,

because the coefficient of x^{n+m} on the left side is c_n u_n − c_m v_m; apply c) at the index n + m. When m ≤ n the same argument at the index n gives the form of b): (c_n/c_m)u − x^{n−m}v = Σ_i (θ_i − n_i)² w, which for one variable, c_n = n!, c_m = k! is b) exactly. *Finite check:* a)–d) on random rational series (solutions verified by applying the operator, converses by the vanishing coefficient).

*The hypothesis the exercise omits (refuted otherwise).* Over ℤ, u = t^{n+2} has [t^n]u = 0 but (θ − n)w = u needs 2w_{n+2} = 1. Over a field of characteristic p, θ − n multiplies t^{n+p} by p = 0, so u = t^{n+p} is not in the image (machine-checked exhaustively over 𝔽₂ and 𝔽₃, n ≤ 2, degree ≤ n + p + 1). c) fails in characteristic p as well, and in d) the division by c_m needs c_m invertible. The squares in c) matter: for k ≥ 2 the unsquared Σ_i(θ_i − n_i) kills x^m whenever Σ m_i = Σ n_i, so with m = n − e_i + e_j (n_i ≥ 1) the monomial x^m has zero x^n coefficient but is not in its image (checked at three indices).

## 8. Limits (Ex. 1.22)

*a) Definition, formulated here.* Index series Z_n converge to Z, lim Z_n = Z, if for every N ≥ 0 there is K with Z_n =_N Z for all n ≥ K, where =_N compares the truncations (1.14) to monomials of weight n₁ + 2n₂ + 3n₃ + ⋯ ≤ N. (The exercise's definition for one-variable series asks N > 0; nothing changes if N = 0 is included, since =_N implies =_{N′} for N′ ≤ N.)

*b) Independently proved.* The weight-≤N parts of F(x), F̃(x) and Z_F depend only on F_{≤N}: the coefficient of xᵏ in F(x) is |F[k]|/k!, in F̃(x) the number of orbits of S_k on F[k], and the weight-k part of Z_F is (1/k!)Σ_{σ∈S_k} fix F[σ] x^{type σ}. If F_n =_N F, then F_{n,≤N} = F_{≤N} as species (Definition 1.20; in the source "=" between species means isomorphism, p. 22), and isomorphic species have equal series ([species-axioms-and-cycle-types](species-axioms-and-cycle-types.md) §7). So F_n =_N F implies contact of order N for all three series, and convergence passes to the series with the same K. *Finite check:* for S and its truncations S_{≤M}, Z_{S≤M} =_K Z_S exactly for K ≤ M (n ≤ 5).

*The converse fails.* The constant sequence F_n = L has lim F_n(x) = S(x), since L(x) = S(x) = 1/(1 − x), but L ≄ S (two types against one on a 2-set), so no species limit. Whether convergence of the cycle index series alone forces convergence of species is not settled here: it would need two non-isomorphic species with equal cycle index series, i.e. S_n-sets with equal permutation character that are not isomorphic; this record does not establish whether such exist for the symmetric groups (*unknown*).

## 9. Coverage and what is not done

Covered here, with the standing marked above: Examples 1.1, 1.2; Exercises 1.1 (now proved, not only checked), 1.3, 1.4, 1.5, 1.7, 1.9, 1.20, 1.21, 1.22. With [species-axioms-and-cycle-types](species-axioms-and-cycle-types.md) and [associated-series](associated-series.md), every numbered Exercise of chapter 1 and every Example of §1.1–§1.2 now has a record. *Not done:* no second reader; the cycle index of Oct; the source's reference [20] for octopuses not consulted; the axiom-level transport argument is checked only for the listed species.
