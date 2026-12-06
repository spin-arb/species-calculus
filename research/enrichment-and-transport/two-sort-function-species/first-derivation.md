<!-- First version of library/laws/two-sort-function-species.md (commit c3e24f5), written before library/laws/two-sort-species.md was read. Kept verbatim as the evidence for the concordance in §5 of that record; its relative links point from library/laws/. -->
# Two-sort species of functions, cycles, graphs and trees: bll-2013 §3.2.1 and Exercises 3.14–3.17, 3.23–3.27

- **id:** `two-sort-function-species`
- **kind:** law (natural isomorphisms of two-sort species, their three associated series, a freeness criterion for types according to a sort, three reading corrections and two obstructions)
- **notation:** a two-sort species F = F(X, Y) assigns to each pair of finite sets (U, V) a finite set F[U, V] and to each pair of bijections (σ, τ) a transport F[σ, τ] (bll-2013 Definition 3.20). F(x, y), F̃(x, y) and Z_F(x₁, x₂, …; y₁, y₂, …) are the generating, type generating and cycle index series of Definition 3.27; t_{Y;y}F is the species of types according to Y with weight y^{|V|} (Definition 3.30) and t_Y F its value at y = 1 when defined. E, E₊, L, C, S, ε = X·E and ℘^{[2]} are the unisort species of sets, nonempty sets, lists, oriented cycles, permutations, elements and 2-subsets; Φ, Inj, Sur, Bij the species of functions, injections, surjections and bijections from the X-set to the Y-set; Γ and Γ_mult graphs and multigraphs with X-vertices and Y-labelled edges; B(X, T) rooted trees with internal vertices of sort X and leaves of sort T; □ is functorial composition. z_λ = Π_i i^{λ_i}λ_i!; φ is Euler's function; S(n, k) Stirling numbers of the second kind; B_n Bell numbers.
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** Functions, injections, surjections and bijections are E(E(X)Y), E((1+X)Y), E(E₊(X)Y) and E(XY), and their partial-derivative identities (Exercise 3.14 b) are explicit natural bijections, not only series identities. Alternating octopuses are C(A·B) with A = X·L(YX)·(1+Y), B = Y·L(XY)·(1+X), and the printed series hold exactly when an octopus with a single tentacle is *not* alternating. S(X)S(Y)S^mix(X, Y) = S(X+Y) and C(X+Y) = C(X) + C(Y·L(X)) are natural, with all printed series. For any two-sort species, t_{Y;y}F(x) = F(x, y) if and only if permutations of the Y-set act freely on every F[U, V]; Γ, Sur and Bij are Y-free, Φ, Inj and S(X+Y) are not. Types of surjections according to Y are partitions weighted by y^{blocks}, giving S(n, k) = |Sur[n, k]|/k!, Touchard's identity from Φ = Sur·E(Y), and Dobinski's formula. For S(X+Y), (t_{Y;y}S)(x) = (1−y)/(1−x−y)·Π_{j≥1}(1−y^j)^{−1}, with type series Π_j(1−x^j−y^j)^{−1} and cycle index Π_j(1−x_j−y^j)^{−1}. Tri-chromatic graphs are not F(X+Y+Z). B(X, T) is polynomial in neither sort; bounding fan-out by k makes it polynomial in T only; bounding fan-out between 2 and k makes it polynomial in both. Exercise 3.17 b holds only when ε(Y) and ℘^{[2]}(X) are read as E(X)·ε(Y) and ℘^{[2]}(X)·E(Y); "degree" in Exercise 3.27 must mean the number of children; Exercise 3.27 refers to "Exercise 5" for B(X, T), which is Exercise 3.18.
- **hypotheses:** finite sets, unweighted species except where a weight y counts Y-points; multisort operations as in bll-2013 §3.2.2 (Definition 3.25, p. 88; functorial composition and partial derivatives, pp. 88–89); series as in Definition 3.27 and (3.13)–(3.14) (p. 90). "Natural" means commuting with transport along every pair of bijections (σ, τ).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text, printed page = PDF leaf − 4: §3.2.1 with Example 3.17, Definitions 3.18–3.20, 3.22, Remarks 3.21, 3.23 (pp. 84–87); Definitions 3.24–3.25 (pp. 87–88); Definition 3.27 and (3.13)–(3.14) (p. 90); Examples 3.28–3.29 (pp. 91–92); Definitions 3.30–3.31, Example 3.32 (pp. 92–93); (3.15) (p. 94); Exercise 2.23 a (p. 65, Oct = C(L₊)); Exercises 3.14 (pp. 103–104), 3.15–3.17 (pp. 104–105), 3.18 (p. 105), 3.23–3.25 (pp. 106–107), 3.26–3.27 (p. 107); pp. 105 and 107 also read as page images (PDF leaves 109, 111) to confirm the printed forms behind Reading correction 8 and §9. `bll-1998` was not read; its locators for the same material are `unknown`.
- **dependencies:** [differentiation-and-forgetting](differentiation-and-forgetting.md) and [species-differential-operators](species-differential-operators.md) for the unisort derivative conventions; [functorial-composition](functorial-composition.md) for □ in one sort; no result of theirs is used beyond definitions. Evidence: [witness](../../research/enrichment-and-transport/two-sort-function-species/witness.py) (5983 finite checks, 0 failures, sections §1–§10 below), [log](../../research/enrichment-and-transport/two-sort-function-species/log.md).

## 0. Multisort species (§3.2.1)

*Source-stated (Definitions 3.18–3.20, pp. 85–86):* a k-set is a k-tuple U = (U₁, …, U_k) of finite sets, with multicardinality (|U₁|, …, |U_k|) and total cardinality ‖U‖ = Σ|U_i|; a multifunction is a k-tuple of functions, bijective when each is; a k-sort species assigns a finite set F[U] to each k-set and a transport F[σ] to each bijective multifunction, functorially. Isomorphic structures and unlabelled structures are defined as in one sort. *Source-stated (Definition 3.22, p. 87):* X_i[U] = {U} when U_i is a singleton and every other U_j is empty, and ∅ otherwise. *Source-stated (Example 3.17, Figures 3.4–3.6, pp. 84–85):* tri-chromatic graphs and rooted trees with internal and leaf sorts, where transport must preserve sorts. *Source-stated (pp. 86–87):* a structure need not contain elements of every sort, so a k-sort species is also a species on more sorts.

**Proposition 0 (independently proved; the equivalence that Remark 3.21 states and that Exercise 3.19 a asks for).** Write 𝔹^k for k-sets with bijective multifunctions, and 𝔹/[k] for pairs (W, χ), χ : W → [k], with sort-preserving bijections. R(U) = (U₁ + ⋯ + U_k, χ_U) with χ_U(u) = i on U_i (disjoint union U_i × {i}), R(σ) = σ₁ + ⋯ + σ_k; S(W, χ) = (χ⁻¹(1), …, χ⁻¹(k)), S(f) = (f|_{χ⁻¹(i)})_i. Then S∘R(U) = (U_i × {i})_i, naturally isomorphic to U by α_U = (u ↦ (u, i))_i⁻¹, and R∘S(W, χ) = (Σ_i χ⁻¹(i), …) with β(w, i) = w, a sort-preserving bijection natural in (W, χ). So k-sort species are the same as functors 𝔹/[k] → finite sets, and every statement below can be read in either form. *Boundary:* the empty k-set corresponds to (∅, ∅ → [k]); a k-set with some empty U_i to a χ that is not surjective, which is why species of k sorts embed in species of more sorts.

## 1. Functions, injections, surjections, bijections (Exercise 3.14)

*Source-stated (p. 103):* Φ[U, V] = V^U with Φ[σ, θ](f) = θ∘f∘σ⁻¹, and the subspecies Inj, Sur, Bij.

**Theorem 1 (independently proved).** (a) Φ = E(E(X)·Y), Inj = E((1+X)·Y), Sur = E(E₊(X)·Y), Bij = E(X·Y); more generally, for a unisort R, Φ_R := E(R(X)·Y) is "functions with an R-structure on each fibre" (Exercise 3.14 e).

*Proof.* A function f : U → V is the same as the family of its fibres (f⁻¹(v))_{v∈V}, a partition of U indexed by V with possibly empty blocks; equivalently a set (E) of pairs (v, f⁻¹(v)), each an E(X)·Y-structure (a Y-singleton times an arbitrary X-set). The map f ↦ {({v}, f⁻¹(v)) : v ∈ V} is bijective (inverse: send each u to the v whose block contains it) and commutes with (σ, θ), since the fibre of θ∘f∘σ⁻¹ over θ(v) is σ(f⁻¹(v)). Injective, surjective and bijective functions are those whose fibres have size ≤ 1, ≥ 1, = 1, giving 1 + X, E₊(X), X. Replacing "an X-set" by "an R-structure on the fibre" gives Φ_R. Empty case: Φ[∅, V] has one element (the empty function, all fibres empty), Φ[U, ∅] = ∅ for U ≠ ∅; the same for E(E(X)Y) because every block needs its Y-point. ∎

**Theorem 2 (independently proved: explicit natural bijections for Exercise 3.14 b).** Write ∗ for the new X-point of ∂/∂X (bll-2013 p. 89) and read Y·∂F/∂Y as "an F-structure with a distinguished Y-point".

1. ∂Φ/∂X ≅ Y·∂Φ/∂Y by g ↦ (g|_U, g(∗)); inverse (f, v) ↦ f ∪ {∗ ↦ v}.
2. (1+X)·∂Inj/∂X ≅ Y·∂Inj/∂Y by (f, v) ↦ f ∪ {∗ ↦ v} ∈ Inj[U+∗, V] if v ∉ f(U), and ↦ (u, (f with u renamed ∗)) ∈ X·∂Inj/∂X if v = f(u); inverse: forget ∗, respectively rename ∗ back to u, and point v = image of ∗.
3. ∂Sur/∂X ≅ Y·Sur + Y·∂Sur/∂Y: for g ∈ Sur[U+∗, V], let v = g(∗); if g⁻¹(v) = {∗} send g to (v, g|_U) with g|_U ∈ Sur[U, V∖v]; otherwise to (g|_U, v), a surjection with a distinguished point. Inverse: add ∗ ↦ v.
4. ∂Bij/∂X ≅ Y·Bij by g ↦ (g(∗), g|_U); symmetrically ∂Bij/∂Y ≅ X·Bij; and Bij(X, Y) ≅ Bij(Y, X) by f ↦ f⁻¹, transported by swapping (σ, θ).

Each map is bijective with the stated inverse, and commutes with transport because transport acts on U and V by relabelling and ∗ is fixed. *Computational evidence:* bijectivity and naturality under every (σ, θ) for |U|, |V| ≤ 3 (≤ 4 for 2 and 4a) (witness §1).

**Theorem 3 (independently proved from the composition formulas of §3.2.2 (p. 90), which are source-stated; the derivation is a direct substitution).** With Z_E = exp(Σ_m x_m/m) and Z_{E(G)} = exp(Σ_n ψ_n Z_G / n) (ψ_n multiplying all indices by n):

- Z_Φ = exp(Σ_{n≥1} (y_n/n)·exp(Σ_{m≥1} x_{nm}/m)) and Φ̃ = Π_{m≥0}(1 − x^m y)⁻¹ (Exercise 3.14 c);
- Z_Inj = exp(Σ_n y_n(1 + x_n)/n), Inj̃ = (1−y)⁻¹(1−xy)⁻¹, Inj(x, y) = e^{y(1+x)};
- Z_Sur = exp(Σ_n (y_n/n)(exp(Σ_m x_{nm}/m) − 1)), Sur̃ = Π_{m≥1}(1 − x^m y)⁻¹, Sur(x, y) = e^{y(e^x − 1)};
- Z_Bij = exp(Σ_n x_n y_n/n), Bij̃ = (1−xy)⁻¹, Bij(x, y) = e^{xy} (Exercise 3.14 d);
- Z_{Φ_R} = exp(Σ_n (y_n/n)·Z_R(x_n, x_{2n}, …)), Φ̃_R = Π_{m≥0}(1 − x^m y)^{−r̃_m} with r̃_m the number of R-types on m points, Φ_R(x, y) = e^{y R(x)} (Exercise 3.14 e).

*Proof of the type series.* An unlabelled E(G)-structure is a multiset of unlabelled G-structures; for G = E(X)Y the G-types are indexed by the fibre size m ≥ 0, each of type monomial x^m y, so Φ̃ = Π_m (1−x^m y)⁻¹; the other cases restrict m, or allow r̃_m types of size m. ∎ *Computational evidence:* |Fix F[σ, θ]| against z_λ z_μ [x^λ y^μ] Z for every pair of cycle types with |U|, |V| ≤ 4, for Φ, Inj, Sur, Bij and Φ_R with R = L, C (|U|, |V| ≤ 3); orbit counts against the type series for |U|, |V| ≤ 4; the printed form of Z_Φ (witness §1).

## 2. Alternating octopuses (Exercise 3.15)

*Source-stated:* Oct = C(L₊) (Exercise 2.23 a, p. 65); an alternating octopus is one in which "adjacent elements are of different sort", and Exercise 3.15 a–b (p. 104) asserts Oct_alt = C_alt(X·L(YX)·(1+Y), Y·L(XY)·(1+X)) with labelled series log((1−xy)²/(1 − xy(3+x+y))), type series Σ_n (φ(n)/n) log((1−x^n y^n)²/(1 − x^n y^n(3 + x^n + y^n))) and the same cycle index with x_n, y_n. *Source-stated (Example 3.29, pp. 91–92):* C_alt(X, Y) = C(X·Y).

**Theorem 4 (independently proved).** Call an octopus (a cycle of nonempty lists) alternating when consecutive elements of each tentacle differ in sort and consecutive tentacle bases around the body differ in sort, where a body of length 1 makes its base adjacent to itself. Then Oct_alt ≅ C(A·B) with A = X·L(Y·X)·(1+Y) (tentacles starting with an X) and B = Y·L(X·Y)·(1+X), and all three printed formulas hold.

*Proof.* A tentacle is an alternating list; it is determined by its first element's sort and its length, so the tentacles beginning with X form X·L(YX)·(1+Y) (X, then YX pairs, then an optional final Y), and those beginning with Y form B. The body condition says the bases alternate in sort around the cycle, so the body is an alternating cycle of A- and B-tentacles, a C_alt(A, B)-structure; a body of length 1 is excluded (its base would be adjacent to itself) and every alternating cycle has even length ≥ 2. C_alt(A, B) ≅ C(A·B) by pairing each A-tentacle with the B-tentacle after it (Example 3.29). Transport relabels elements and preserves all of this, so the bijection is natural. Series: A(x, y) = x(1+y)/(1−xy), B(x, y) = y(1+x)/(1−xy), and 1 − AB = (1 − xy(3+x+y))/(1−xy)², so C(AB)(x, y) = −log(1 − AB) is b i. A and B are built from X, Y, L and sums and products, so they are asymmetric and Z_A = A(x₁, y₁), Z_B = B(x₁, y₁); Z_C = Σ_n (φ(n)/n) log(1/(1−x_n)) composed with Z_{AB} gives b iii, and specialising x_n ↦ x^n, y_n ↦ y^n gives b ii. ∎

**Observation 5 (computational evidence and proof).** The printed formulas force the convention that an octopus with one tentacle is never alternating: on ({x}, {y}) the coefficient of xy in b i is 1 (the two-tentacle octopus), whereas allowing one-tentacle octopuses would also count the lists (x, y) and (y, x). Allowing them adds exactly the one-tentacle octopuses whose tentacle is an alternating list; the first is the single point on (∅, {y}). *Computational evidence:* fixed points of every (σ, θ) and labelled counts for |U|, |V| ≤ 3, and the closed form b i as a series identity; under the loose convention the only extra structures are one-tentacle octopuses, the first on (∅, {y}) (witness §2).

## 3. Mixed permutations (Exercise 3.16)

**Proposition 6 (independently proved).** S(X)·S(Y)·S^mix(X, Y) ≅ S(X+Y), where S^mix has every cycle containing both sorts: a permutation of U + V splits uniquely into its cycles inside U, inside V and mixed, and transport preserves each class. Hence, dividing by the invertible series of S(X)S(Y), S^mix(x, y) = (1−x)(1−y)/(1−x−y), S̃^mix = Π_n (1−x^n)(1−y^n)/(1−x^n−y^n) and Z_{S^mix} = Π_n (1−x_n)(1−y_n)/(1−x_n−y_n), using Z_{S(X+Y)} = Z_S(x_n + y_n) = Π_n (1−x_n−y_n)⁻¹ (Exercise 3.16 b i–iii, p. 104). *Computational evidence:* fixed points and the split count for |U|, |V| ≤ 3 (witness §3).

## 4. Graphs and multigraphs with labelled edges (Exercise 3.17)

*Source-stated (Example 3.32, pp. 93–94):* Γ[U, V] is the set of graphs on vertex set U whose edges are the distinguishable elements of V; Γ is polynomial in Y with N = C(n,2)+1, and t_{Y;y}Γ = G_v, simple graphs weighted by y^{edges}.

**Proposition 7 (independently proved).** With N = C(n, 2):

- |Γ[n, k]| = C(N, k)·k!, so Γ(x, y) = Σ_n (1+y)^N x^n/n!; and t_{Y;y}Γ(x) is the same series because Γ is Y-free (Proposition 11 below): a non-identity θ on edge labels moves some label to a different pair (Exercise 3.17 a i);
- |Γ_mult[n, k]| = N^k (any function from edge labels to pairs), so Γ_mult(x, y) = Σ_n (e^y)^N x^n/n! (a ii); t_Y-classes are multisets of k pairs, C(N+k−1, k) of them, so t_{Y;y}Γ_mult(x) = Σ_n (1−y)^{−N} x^n/n! (a iii);
- with fibre-wise R-structures, Γ_R(x, y) = Σ_n R(y)^N x^n/n! (c).

**Reading correction 8 (independently proved).** Exercise 3.17 b writes Γ = Inj □ (ε(Y), ℘^{[2]}(X)) and Γ_mult = Φ □ (ε(Y), ℘^{[2]}(X)). By the multisort functorial composition of p. 88, F □ (G₁, G₂)[U, V] = F[G₁[U, V], G₂[U, V]], and by substitution (Remark 3.23, Example 3.28) ε(Y)[U, V] = ∅ unless U = ∅, ℘^{[2]}(X)[U, V] = ∅ unless V = ∅. Read that way the right-hand side has one structure on ({u}, {e}) (the empty injection between empty sets) where Γ has none. The identity holds with the two-sort species that ignore the other sort, E(X)·ε(Y) and ℘^{[2]}(X)·E(Y): then F □ (…)[U, V] = F[V, ℘^{[2]}[U]], injections (respectively functions) from edge labels to pairs of vertices, which is Γ (respectively Γ_mult) by definition, naturally. *Computational evidence:* counts under both readings for |U| ≤ 4, |V| ≤ 3 (witness §10); the strict reading fails at (1, 1) and (2, 2), among others.

*Computational evidence for Proposition 7:* counts, t_Y-orbit counts and Y-freeness for |U| ≤ 4, |V| ≤ 3, and Γ_L (R = L) counts (witness §4).

## 5. Tri-chromatic graphs are not of the form F(X+Y+Z) (Exercise 3.23)

**Proposition 9 (independently proved).** If G^chro(X, Y, Z) ≅ F(X+Y+Z) for a unisort F, then G^chro[U₁, U₂, U₃] ≅ F[U₁ + U₂ + U₃] depends only on the total set, so |G^chro[{a}, {b}, ∅]| = |F[2]| = |G^chro[{a, b}, ∅, ∅]|. But two vertices of different colours admit two graphs (with or without the edge) and two of the same colour only the edgeless one: 2 ≠ 1. ∎ This is the argument of Example 3.29 (p. 91) for C_alt with a cardinality witness in place of the substitution Y := 0. *Computational evidence:* the two counts (witness §5).

## 6. Cycles on two sorts (Exercise 3.24)

*Source-stated (p. 92, Figure 3.10):* C(X+Y) = C(X) + C(Y·L(X)), by cutting a cycle with some Y-element into chains y x₁ … x_k.

**Proposition 10 (independently proved).** The cut map is a natural bijection: inverse "concatenate the chains in cyclic order"; a cycle without Y goes to C(X). The three series identities it yields are

- log 1/(1−x−y) = log 1/(1−x) + log 1/(1 − y/(1−x)) (labelled);
- Σ_k (φ(k)/k) log 1/(1−x^k−y^k) = Σ_k (φ(k)/k) log 1/(1−x^k) + Σ_k (φ(k)/k) log 1/(1 − y^k/(1−x^k)) (types);
- Σ_k (φ(k)/k) log 1/(1−x_k−y_k) = Σ_k (φ(k)/k) log 1/(1−x_k) + Σ_k (φ(k)/k) log 1/(1 − y_k/(1−x_k)) (cycle index),

using Z_C = Σ_k (φ(k)/k) log 1/(1−x_k) and Z_{Y·L(X)} = y₁/(1−x₁). Each also follows termwise from 1 − x − y = (1−x)(1 − y/(1−x)), so the series identities carry no information beyond the bijection; the content is that the bijection is natural. *Computational evidence:* bijectivity and inverse for |U| + |V| ≤ 6, naturality for |U| + |V| ≤ 5, the cycle index identity and fixed points (witness §6).

## 7. Types according to a sort; surjections, Touchard and Dobinski (Exercise 3.25)

*Source-stated (Definition 3.30, p. 92; (3.15), p. 94):* s ∼_Y t when t = F[Id + θ](s); t_{Y;y}F has weight y^{|V|}; (3.15) a Z_{t_{Y;y}F}(x₁, x₂, …) = Z_F(x₁, x₂, …; y, y², …), b (t_{Y;y}F)~(x) = Z_F(x, x², …; y, y², …), c t_{Y;y}F(x) = Z_F(x, 0, 0, …; y, y², …), with proofs deferred to Exercise 3.20 d (not treated here).

**Proposition 11 (independently proved: (3.15) a and c, unweighted, and a freeness criterion).** (i) For the action of S_U × S_V on F[U, V] and σ ∈ S_U, the number of S_V-orbits fixed by σ is (1/|V|!) Σ_{θ∈S_V} |Fix F[σ, θ]|: for an orbit O with σO = O and s ∈ O, the θ with F[σ, θ]s = s form a coset of Stab(s), of size |V|!/|O|, and summing over s ∈ O gives |V|!; orbits not fixed by σ contribute nothing. Summing x^{cycle type of σ}/|U|! over σ and y^{|V|} over V gives (3.15 a); setting x₁ = x, x_i = 0 (i ≥ 2) gives (3.15 c). (ii) Hence t_{Y;y}F(x) = F(x, y) if and only if Σ_{θ≠id}|Fix F[Id, θ]| = 0 for all U, V, that is, if and only if S_V acts freely on every F[U, V] ("F is Y-free"). Γ, Sur and Bij are Y-free (a non-identity θ changes some edge label's pair, some non-empty fibre, some value); Φ, Inj and S(X+Y) are not (on (∅, {1, 2}) the empty function, the empty injection and the transposition (1 2) are fixed by the swap). *Computational evidence:* the criterion compared with orbit counts for Φ, Inj, Sur, Bij, S(X+Y), |U|, |V| ≤ 3 (witness §10).

**Proposition 12 (independently proved).** (a) t_{Y;y}Sur = Par_v with v(π) = y^{|π|}: an S_V-orbit of surjections U → V is the partition {f⁻¹(v)} of U, with |V| = number of blocks, and Sur is Y-free, so S(n, k) = |Sur[n, k]|/k! (Exercise 3.25 a–b). (b) Φ ≅ Sur·E(Y) by f ↦ (f : U → f(U), V ∖ f(U)), natural, with inverse the inclusion. Hence e^{y e^x} = e^{y(e^x−1)}·e^y, i.e. Σ_{n,k} k^n x^n y^k/(n! k!) = Σ_{n,k} S(n, k) y^k x^n/n! · Σ_j y^j/j! (Touchard's formula as printed, c). (c) For fixed n the coefficients of x^n/n! are entire functions of y: Σ_k k^n y^k/k! = e^y Σ_k S(n, k) y^k. At y = 1, B_n = (1/e) Σ_{k≥0} k^n/k! (Dobinski, d). *Computational evidence:* S(n, k) three ways for n ≤ 5, k ≤ 4; the count k^n = Σ_j C(k, j)|Sur[n, j]|; Dobinski for n ≤ 10 against 80-term exact partial sums to within 10^{−30} (witness §7).

## 8. Permutations with one sort made indistinguishable (Exercise 3.26)

**Proposition 13 (independently proved).** (a) A t_Y S-structure on U, for S(X, Y) = S(X+Y), is a permutation of U together with some indistinguishable extra points inserted into its cycles and forming extra cycles of their own: in a figure, a permutation diagram on U in which some nodes are blank dots, the blank cycles counted only up to their lengths and the dots in a mixed cycle only by their positions between labelled points. (b) By Proposition 11 (i) and Z_{S(X+Y)} = Π_j (1 − x_j − y_j)⁻¹:

- Z_{t_{Y;y}S} = Π_{j≥1} (1 − x_j − y^j)⁻¹;
- (t_{Y;y}S)~(x) = Π_{j≥1} (1 − x^j − y^j)⁻¹ (the types of S(X+Y), since passing to types in X after types in Y gives types for S_U × S_V);
- t_{Y;y}S(x) = (1−x−y)⁻¹ Π_{j≥2} (1−y^j)⁻¹ = (1−y)/(1−x−y) · Π_{j≥1} (1−y^j)⁻¹.

The last differs from S(x, y) = 1/(1−x−y) already at x⁰y²: two Y-types (one 2-cycle, two fixed points) against 2!/2! = 1, because S(X+Y) is not Y-free. *Computational evidence:* labelled t_Y orbit counts and type counts for |U| + |V| ≤ 6, and |Fix t_Y S[σ]| against the cycle index for |U| + |V| ≤ 5 (witness §8).

## 9. Polynomiality of trees with leaf sort (Exercise 3.27)

*Source-stated (Definition 3.31, p. 93):* F(X, Y) is polynomial in Y if for each n there is N with F_{n,k} = 0 for k ≥ N; symmetrically for X. *Source-stated (Exercise 3.18, p. 105; Figure 3.5, p. 85):* B(X, T), rooted trees with internal vertices of sort X and leaves (vertices with empty fibres) of sort T. Exercise 3.27 (p. 107) calls it "B = B(X, T) of Exercise 5"; Exercise 3.18 is the only definition of B(X, T) in the text, and Exercise 3.18 itself says "leaves of sort Y" while writing B(X, T). Both are read here as references to the same species.

**Proposition 14 (independently proved).** B = T + X·E₊(B), and, reading "degree" of an internal vertex as its number of children:

(a) B is polynomial in neither sort: for one leaf, the chain of n internal vertices is a structure for every n; for one internal vertex, the root with k leaf children is one for every k ≥ 1.

(b) F_k = T + X·Σ_{j=1}^{k} E_j(F_k) (fan-out ≤ k) is polynomial in T, because a tree with n internal vertices of fan-out ≤ k has at most (k−1)n + 1 leaves (count edges: leaves + n − 1 = Σ fan-outs ≤ kn); it is not polynomial in X, by the chains of (a), for every k ≥ 1.

(c) G_k = T + X·Σ_{j=2}^{k} E_j(G_k) is polynomial in both: n ≤ (number of leaves) − 1 because every internal vertex has at least two children (leaves + n − 1 ≥ 2n), and leaves ≤ (k−1)n + 1 as in (b). For k = 1 it is the species T. The exercise's part c writes "F = F(X, T)" for this subspecies; it is G.

Under the other reading, degree = number of incident edges (so a non-root internal vertex of fan-out j has degree j + 1), (b) fails for k = 1: only the single leaf and the root with one leaf child remain, a species polynomial in X. *Computational evidence:* the recursion against brute-force enumeration of parent functions for |U| + |V| ≤ 5; supports of B, F_k, G_k for k ≤ 3 and n, k ≤ 7 within the stated bounds; the graph-degree reading for k = 1, 2 (witness §9, §10). B(X, T) labelled counts for n ≤ 4 internal vertices and ≤ 4 leaves are printed by the witness (e.g. 1, 2, 6, 24 for one leaf: the n! labelled chains).

## 10. What this record does not settle

- `unknown`: whether bll-1998 states these exercises with the same numbering and conventions (in particular the one-tentacle convention and the readings of 3.17 b and 3.27); bll-1998 was not read.
- Not treated: Exercises 3.19 b, 3.20–3.22 (operations and derivatives in the weighted multisort context), the remaining parts of (3.15) b in the weighted case, and the weighted block of §3.3 (Exercises 3.1–3.6, 3.8, 3.9, 3.13).
- Finite checks bound nothing beyond their ranges; every general claim above rests on its written argument.
