# Site pointing: marking an edge equals marking a site, after swapping one bundle

- **id:** `site-pointing`
- **kind:** law (a natural isomorphism for every species of R-enriched Q-site structures, the functorial-composition transport that produces it, and its series)
- **notation:** Two-sort species F(X, Y) with structures F[U, V] and transport F[σ, τ] as in `bll-2013` Definition 3.20. In this record X is the sort of *vertices* (U) and Y the sort of *edges* (V); ∗ is an added edge. For a unisort species R, R′ is its derivative, R(Y) the two-sort species that is R on V and empty unless U = ∅. For a unisort species Q (the *sites*), **Γ_{R,Q}** is the two-sort species with

  Γ_{R,Q}[U, V] = functions f : V → Q[U] together with an R-structure on every fibre f⁻¹(p), p ∈ Q[U] (empty fibres included),

  transported along (σ, τ) by f ↦ Q[σ] ∘ f ∘ τ⁻¹ and R[τ] on the fibres. The *bundle* at a site p is its fibre with its R-structure. **Q ×_X G** := (Q(X)·E(Y)) × G is the Cartesian product in the vertex sort only: a G-structure on (U, V) together with a Q-structure on U. For Q = P·E it is the F-pointing P⟨⟨X ∂/∂X⟩⟩G of `bll-2013` Exercise 3.29 extended to two sorts (§0). ℘^{[k]} = E_k·E is the species of k-subsets; Z_F(x₁, x₂, …; y₁, y₂, …) is the two-sort cycle index (Definition 3.27); c_k(ρ) is the number of k-cycles of a permutation ρ; x^σ = Π x_k^{c_k(σ)}.
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** For every unisort R and Q there is a natural isomorphism

  **R(Y) · ∂Γ_{R,Q}/∂Y ≅ R′(Y) · (Q ×_X Γ_{R,Q}).**

  The left side is an edge-labelled structure with one marked edge ∗ and a spare R-structure on some edges W; the right side is the same kind of structure with a marked site p and a spare R′-structure. The map swaps two things: the bundle at the site of ∗ (an R-structure on B + {∗}, i.e. an R′-structure on B) leaves the graph, and the spare R-structure on W becomes the new bundle at that site. Exercise 3.30 a of `bll-2013` is the case Q = ℘^{[2]}: R = 1 + Y gives (1 + Y)∂Γ/∂Y ≅ E₂⟨⟨X ∂/∂X⟩⟩Γ for edge-labelled graphs, R = E(Y) gives ∂Γ_mult/∂Y ≅ E₂⟨⟨X ∂/∂X⟩⟩Γ_mult for multigraphs (directly, by deleting the marked edge), and general R gives iii. The law is not special to graphs: Γ_{R,Q} is the functorial composite Φ_R □ (edges, Q-sites), and functorial composition along sites carries the chain-rule identity R(X)·∂Φ_R/∂X ≅ R′(X)·Y∂Φ_R/∂Y for the species of R-fibred functions to it; in particular Exercise 3.14 b ii and b i transport to Exercise 3.30 a i and ii. The cycle index is Z_{Γ_{R,Q}} = Σ_n (1/n!) Σ_{σ ∈ S_n} x^σ Π_k Z_R(y_k, y_{2k}, …)^{c_k(Q[σ])}, and the law becomes Z_R · ∂Z_Γ/∂y₁ = (∂Z_R/∂y₁) · (Z_Q ×_x Z_Γ), where ×_x multiplies the coefficient of x^σ by fix Q[σ]. For Q = ℘^{[2]} the right factor is the operator ½x₁²∂²/∂x₁² + x₂∂/∂x₂, and the exponential form is R(y)∂Γ/∂y = R′(y)·(x²/2)∂²Γ/∂x², the equation the source attributes to Janson, Knuth, Łuczak and Pittel. Passing to types according to the edge sort keeps every isomorphism here but does not commute with ∂/∂Y unless S_V acts freely.
- **hypotheses:** unweighted species of structures (finite sets and bijections, finite structure sets); R and Q arbitrary unisort species with Q[U] finite. When R[∅] = ∅ every site must carry at least one edge. Γ_{R,Q} is defined with the cylindrical reading of the two-sort functorial composite (§0). Series identities are identities of formal power series.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text, not image-checked, printed page = PDF leaf − 4: Definition 2.40 (functorial composition, p. 55); Definitions 3.20, 3.25, 3.27 and the partial derivatives (pp. 86–90); Definition 3.30 and Example 3.32 (pp. 92–94); Exercises 3.14 (pp. 103–104), 3.17 (pp. 104–105), 3.29 (pp. 107–108), 3.30 (p. 108); bibliography entry [155]. `bll-1998` is not accessible to this participant; none of its locators is cited, and whether it contains this exercise is unknown.
- **dependencies:** [two-sort-species](two-sort-species.md) §1 (Φ_R = E(R(X)·Y), Proposition 1.2 ii and i, Z_{Φ_R}); [two-sort-function-species](two-sort-function-species.md) §1 (Y-freeness) and §2 (the cylindrical reading of Exercise 3.17 b); [species-differential-operators](species-differential-operators.md) (the unisort F-pointing of Exercise 3.29 and its step-i cycle-index reading, §7). Finite checks: [witness.py](../../research/structural-operations/site-pointing-graphs/witness.py); range and count in §7.

## 0. Setting and readings

*Source-stated.* Example 3.32 (pp. 93–94): Γ[U, V] is the set of graphs with vertex set U whose edges, all distinguishable, form the set V. Exercise 3.17 (pp. 104–105): Γ_mult allows multiple edges; Γ = Inj □ (ε(Y), ℘^{[2]}(X)), Γ_mult = Φ □ (ε(Y), ℘^{[2]}(X)); for unisort R, Γ_R = Φ_R □ (ε(Y), ℘^{[2]}(X)) are multigraphs with an R-enrichment on the edges having the same endpoints, and Γ_R(x, y) = Σ_n R(y)^{n(n−1)/2} xⁿ/n!. Exercise 3.29 (pp. 107–108): for unisort F, G, F⟨⟨X d/dX⟩⟩G = (F(X)·E(X)) × G(X), "the F-pointing of G". Exercise 3.30 (p. 108) asks to show, for "the species Γ, Γ_mult and Γ_R of Exercise 4" and citing [155]:

- i) (1 + Y) ∂Γ/∂Y = E₂⟨⟨X ∂/∂X⟩⟩Γ;
- ii) ∂Γ_mult/∂Y = E₂⟨⟨X ∂/∂X⟩⟩Γ_mult;
- iii) R(Y) ∂Γ_R/∂Y = R′(Y) E₂⟨⟨X ∂/∂X⟩⟩Γ_R;

and b) to write the implied relations for the generating and index series.

*Observation (located).* The species named "of Exercise 4" are defined in Exercise 3.17, not Exercise 3.4 (which asks to establish Proposition 11 of §3.1 on weighted sets; p. 95). Bibliography entry [155] is S. Janson, D. E. Knuth, T. Łuczak and B. Pittel, *The Birth of the Giant Component*, Random Structures and Algorithms 4 (1993); the source writes "Knuth [155]". That paper was not consulted here; what it states is unknown to this record.

**Reading of the two-sort F-pointing (independently argued).** Exercise 3.29 defines P⟨⟨X d/dX⟩⟩ only for unisort G. For two-sort G the only reading under which Exercise 3.30 can hold is P⟨⟨X ∂/∂X⟩⟩G = ((P·E)(X)·E(Y)) × G, the Cartesian product in which the Y-set goes whole to G. Under the literal reading, with (P·E)(X) the two-sort species that is empty unless V = ∅, the right side of i vanishes on ({a, b}, {e}), while the left side has one structure: e is the Y-singleton and ∂Γ[{a, b}, ∅] is the single graph whose only edge is ∗. This is the same cylindrical-versus-literal distinction that [two-sort-function-species](two-sort-function-species.md) §2 settles for Exercise 3.17 b.

**Γ_{R,Q} (independently proved).** Under the cylindrical reading, Φ_R □ (E(X)·ε(Y), Q(X)·E(Y))[U, V] = Φ_R[V, Q[U]], the R-fibred functions from the edges to the sites, transported by Φ_R[τ, Q[σ]]; this is Γ_{R,Q} by definition. Q = ℘^{[2]} gives Γ_R of Exercise 3.17 c; R = 1 + X (fibres of size at most one) gives Γ, since Φ_{1+X} = Inj; R = E gives Γ_mult. Other instances: Q = X²·E (ordered pairs of distinct vertices) gives directed graphs without loops and their multigraph versions; Q = ℘^{[k]} gives k-uniform hypergraphs; Q = ℘ gives hypergraphs whose hyperedges are arbitrary subsets, the empty one included; Q = X·E = ε gives loops only, and Γ_{R,ε}[U, V] = Φ_R[V, U], the species of R-fibred functions with its sorts exchanged.

## 1. The law

**Theorem 1 (independently proved).** For all unisort species R and Q, the following maps are inverse natural isomorphisms R(Y)·∂Γ_{R,Q}/∂Y ≅ R′(Y)·(Q ×_X Γ_{R,Q}).

*The two sides on (U, V).* A left-hand structure is a triple (W, r, g): W ⊆ V, r ∈ R[W], and g ∈ Γ_{R,Q}[U, (V ∖ W) + {∗}]. A right-hand structure is a quadruple (B, s, p, h): B ⊆ V, s ∈ R′[B] = R[B + {∗}], p ∈ Q[U], and h ∈ Γ_{R,Q}[U, V ∖ B].

*Forward.* Given (W, r, g), let p be the site of ∗ in g, let B + {∗} be its fibre and s ∈ R[B + {∗}] the R-structure carried there. Let h be g with the bundle at p replaced by (W, r): the fibre of p becomes W with structure r, every other site is unchanged. The edge set of h is ((V ∖ W) ∖ B) + W = V ∖ B, because B ⊆ V ∖ W. Send (W, r, g) to (B, s, p, h).

*Inverse.* Given (B, s, p, h), let (W, r) be the bundle of h at p, and let g be h with the bundle at p replaced by (B + {∗}, s). The edge set of g is ((V ∖ B) ∖ W) + B + {∗} = (V ∖ W) + {∗}. Send (B, s, p, h) to (W, r, g).

*Inverse check.* Both maps exchange the bundle at one site with the spare structure and leave every other site's bundle untouched. Applying forward then inverse: the site of ∗ is p, its bundle in h is (W, r), and putting (B + {∗}, s) back restores g. Applying inverse then forward: ∗ lies in the bundle that was installed at p, so the forward map reads off (B, s) and reinstalls (W, r), restoring h. The site p is recovered in both directions, as the site of ∗ or as the stored point.

*Naturality.* Transport along (σ, τ) acts on sites by Q[σ], on edges by τ (fixing ∗) and on bundles by R[τ]. The site of τ-transported ∗ is Q[σ]p, its bundle is the transported bundle, and replacing a bundle commutes with transporting all of them. So the forward map commutes with transport.

*Boundary cases.* If Q[U] = ∅ both sides are empty: the left side needs a site for ∗. If W = ∅, then r ∈ R[∅], and the new bundle at p is empty; this is possible exactly when R[∅] ≠ ∅, which is also when empty fibres are admissible on the right. If B = ∅, the marked edge ∗ was alone at its site and s ∈ R[{∗}] = R′[∅]. When R[∅] = ∅ every site of every structure carries at least one edge on both sides, and the swap keeps it so, since r ∈ R[W] forces W ≠ ∅. ∎

*What is preserved, what moves.* Every vertex, every site and every bundle except one is unchanged; the edges are repartitioned between the graph and the spare structure by exactly the swap B ↔ W. No information is forgotten, and none is created: the R(Y) factor on the left and R′(Y) on the right are the two halves of the exchanged bundle. When R is not an exponential, neither factor can be dropped. *Computational evidence (witness §6):* the plain law ∂Γ_{R,Q}/∂Y ≅ Q ×_X Γ_{R,Q} already fails in cardinality for R = 1 + X and R = L on three vertices with one edge, and for R = C on two vertices with two edges.

**Corollary 2 (Exercise 3.30 a; independently proved).** With Q = ℘^{[2]} = E₂·E, so that Q ×_X G = E₂⟨⟨X ∂/∂X⟩⟩G:

- iii) is Theorem 1.
- i) R = 1 + X has R′ = 1. The map reads: for a graph with a marked pair {a, b}, if {a, b} is not an edge, add the new edge ∗ there (the case W = ∅); if it is the edge e, take e out as the Y-singleton and rename it ∗ (the case W = {e}).
- ii) R = E has R′ = E and the bundle carries no structure. Here the direct map *delete ∗ and remember its site* is already a natural isomorphism ∂Γ_mult/∂Y ≅ E₂⟨⟨X ∂/∂X⟩⟩Γ_mult, inverse *add ∗ to the bundle at the marked site*: for E-bundles, adding or removing one edge is always defined. The same holds for every Q: ∂Γ_{E,Q}/∂Y ≅ Q ×_X Γ_{E,Q}. Theorem 1 with R = E gives only E(Y)·∂Γ_mult/∂Y ≅ E(Y)·E₂⟨⟨X ∂/∂X⟩⟩Γ_mult. Whether multiplicative cancellation by E(Y) is valid for two-sort species in general is not settled here (*unknown* to this record); the direct bijection makes it unnecessary.

Further instances (*independently proved*, as instances of Theorem 1): directed graphs (R = 1 + X, Q = X²·E): (1 + Y)∂D/∂Y ≅ X²⟨⟨X ∂/∂X⟩⟩D; k-uniform hypergraphs: (1 + Y)∂Γ^{(k)}/∂Y ≅ E_k⟨⟨X ∂/∂X⟩⟩Γ^{(k)}; bundles of at most two unordered parallel edges (R = 1 + X + E₂, R′ = 1 + X): (1 + Y + E₂(Y))∂Γ/∂Y ≅ (1 + Y)·E₂⟨⟨X ∂/∂X⟩⟩Γ; ordered bundles (R = L, R′ = L²): L(Y)∂Γ_L/∂Y ≅ L(Y)²·(Q ×_X Γ_L).

## 2. Where the law comes from: functorial composition along sites

For a two-sort species F(X, Y), read X as a *domain* sort and Y as a *codomain* sort, and put T_Q F := F □ (E(X)·ε(Y), Q(X)·E(Y)), so that T_Q F[U, V] = F[V, Q[U]] with transport F[τ, Q[σ]]. Then Γ_{R,Q} = T_Q Φ_R.

**Lemma 3 (independently proved).** T_Q is additive, and there are natural isomorphisms

- T_Q(A(X)·F) ≅ A(Y)·T_Q F for every unisort A;
- T_Q(∂F/∂X) ≅ ∂(T_Q F)/∂Y;
- T_Q(Y·∂F/∂Y) ≅ Q ×_X T_Q F.

*Proof.* Each side is computed on (U, V) from the definitions. (A(X)·F)[V, C] = Σ_{W ⊆ V} A[W] × F[V ∖ W, C], because the unisort A(X) takes no codomain points; with C = Q[U] this is (A(Y)·T_Q F)[U, V]. (∂F/∂X)[V, C] = F[V + {∗}, C], which is T_Q F[U, V + {∗}]. (Y·∂F/∂Y)[V, C] = F[V, C] × C, the F-structures with one marked codomain point; with C = Q[U] a marked codomain point is a Q-structure on U. In each case the identification uses only the sorts, the added point and the marked point, so it commutes with transport along (σ, τ), the codomain being moved by Q[σ]. ∎

**Lemma 4 (chain rule for fibred functions; independently proved).** R(X)·∂Φ_R/∂X ≅ R′(X)·Y∂Φ_R/∂Y.

*Proof.* This is Theorem 1 for Q = ε, under the identification Γ_{R,ε}[U, V] = Φ_R[V, U] of §0, with the sorts renamed. Directly: a function with a marked domain point ∗ and a spare R-structure on W ⊆ domain goes to the R′-structure carried by the fibre of f(∗) without ∗, the marked codomain point f(∗), and the function with W installed as the new fibre over f(∗). ∎

**Theorem 1 is T_Q of Lemma 4 (independently proved).** Applying T_Q to Lemma 4 and using Lemma 3 three times gives R(Y)·∂Γ_{R,Q}/∂Y ≅ R′(Y)·(Q ×_X Γ_{R,Q}). The composite isomorphism is the explicit map of §1.

*Transported exercises (independently proved).* [two-sort-species](two-sort-species.md) Proposition 1.2 proves Exercise 3.14 b. Its item ii, (1 + X)∂Inj/∂X ≅ Y∂Inj/∂Y, is Lemma 4 for R = 1 + X; applying T_{℘^{[2]}} gives Exercise 3.30 a i. Its item i, ∂Φ/∂X ≅ Y∂Φ/∂Y, gives Exercise 3.30 a ii. So 3.30 is 3.14 b carried from functions to graphs.

*A boundary of the transport (independently argued).* Item iii of 3.14 b, ∂Sur/∂X ≅ Y·(1 + ∂/∂Y)Sur, contains Y·Sur. T_Q(Y·F)[U, V] = Σ_{p ∈ Q[U]} F[V, Q[U] ∖ {p}]: a marked site *removed* from the codomain. For F = Φ_R this is a Γ_{R,Q}-structure with one marked site whose bundle is forced to be empty, which is Q ×_X Γ_{R,Q} restricted to an empty marked bundle, not an operation on Γ_{R,Q} alone. Lemma 3 lists what transports cleanly; Y·F is not among them.

## 3. Series

**Proposition 5 (cycle index; independently proved).** Z_{Γ_{R,Q}}(x; y) = Σ_{n ≥ 0} (1/n!) Σ_{σ ∈ S_n} x^σ Π_{k ≥ 1} Z_R(y_k, y_{2k}, y_{3k}, …)^{c_k(Q[σ])}.

*Proof.* Functorial composition gives fix Γ_{R,Q}[σ, τ] = fix Φ_R[τ, Q[σ]] (Definition 2.40, (2.26), p. 55, in each sort). [two-sort-species](two-sort-species.md) Proposition 1.3 gives Z_{Φ_R} = Π_k exp((y_k/k)·Z_R(x_k, x_{2k}, …)), the codomain marked by y. The coefficient of y^ρ/(Π_k k^{c_k} c_k!), for ρ of cycle type (c_k), is Π_k Z_R(x_k, x_{2k}, …)^{c_k}; that is, Σ_m (1/m!) Σ_{τ ∈ S_m} fix Φ_R[τ, ρ] x^τ = Π_k Z_R(x_k, …)^{c_k(ρ)}. Put ρ = Q[σ], rename the domain variables x as y, and sum over σ with weight x^σ/n!. ∎

Specialisations: Γ_{R,Q}(x, y) = Σ_n R(y)^{q_n} xⁿ/n!, with q_n = |Q[n]| (all x_k, y_k with k ≥ 2 set to 0, so only σ = id contributes and c₁(Q[id]) = q_n). For Q = ℘^{[2]} this is Exercise 3.17 c. For R = 1 + X, Q = ℘^{[2]}, the type series according to Y, Z_Γ(x; y, y², …), is Σ_n (1/n!) Σ_σ x^σ Π_k (1 + y^k)^{c_k(℘^{[2]}[σ])}: the cycle index of graphs counted by edges, in the form of Pólya's graph enumeration.

**Corollary 6 (Exercise 3.30 b; independently proved).** The law of Theorem 1 gives, writing Γ for Γ_{R,Q}:

- *cycle index:* Z_R(y)·∂Z_Γ/∂y₁ = (∂Z_R/∂y₁)(y)·(Z_Q ×_x Z_Γ), where Z_Q ×_x Z_Γ multiplies the coefficient of x^σ by fix Q[σ] (the Cartesian-product formula in the vertex sort, with Z_{∂F/∂Y} = ∂Z_F/∂y₁ and Z_{R′} = ∂Z_R/∂y₁);
- *for Q = P·E,* Z_Q ×_x Z_Γ = Z_P(x₁∂₁, 2x₂∂₂, 3x₃∂₃, …)Z_Γ, each power x_i^{a} ∂_i^{a} read with the step-i falling factorial of [species-differential-operators](species-differential-operators.md) §7. For Q = ℘^{[2]} this is (½x₁²∂²/∂x₁² + x₂∂/∂x₂)Z_Γ, since fix ℘^{[2]}[σ] = c₁(c₁ − 1)/2 + c₂;
- *exponential series:* R(y)·∂Γ(x, y)/∂y = R′(y)·Σ_n q_n γ_n(y) xⁿ/n!, where Γ(x, y) = Σ γ_n(y)xⁿ/n!. For Q = E_k·E, q_n γ_n = binom(n, k)γ_n and the right side is R′(y)·(x^k/k!)∂^kΓ/∂x^k. Exercise 3.30 a i–iii become (1 + y)∂Γ/∂y = (x²/2)∂²Γ/∂x², ∂Γ_mult/∂y = (x²/2)∂²Γ_mult/∂x² and R(y)∂Γ_R/∂y = R′(y)(x²/2)∂²Γ_R/∂x².

*Second proof of the cycle-index identity, independent of Theorem 1.* In Proposition 5, y₁ occurs only in the k = 1 factor Z_R(y₁, y₂, …)^{c₁(Q[σ])}. Its y₁-derivative is c₁(Q[σ])·Z_R^{c₁ − 1}·∂Z_R/∂y₁, and c₁(Q[σ]) = fix Q[σ]. Multiplying by Z_R gives the identity term by term.

## 4. Types according to the edge sort

*Independently proved.* An isomorphism natural in both sorts descends to the species t_{Y;y} of types according to Y (Definition 3.30, pp. 92–93), since it maps Id × S_V-orbits to Id × S_V-orbits and preserves |V|. So each isomorphism above holds between types according to Y. The type of ∂F/∂Y has cycle index (∂Z_F/∂y₁)(x; y, y², …). This is not ∂/∂y of t_{Y;y}F in general. *Counterexample:* for Γ_mult on two vertices, t_{Y;y}Γ_mult has coefficient 1/(1 − y) at x²/2! (one multigraph for each number of unlabelled edges), with derivative 1/(1 − y)². The type of ∂Γ_mult/∂Y has coefficient 1/(1 − y) there (one marked edge and any number of unlabelled others). When S_V acts freely on every F[U, V] ("Y-free", [two-sort-function-species](two-sort-function-species.md) Proposition 1), t_{Y;y}F(x) = F(x, y) and the two agree. Γ = Γ_{1+X,Q} is Y-free for every Q, and so is ∂Γ/∂Y: a permutation of edge labels fixing a structure fixes each edge's site, and fibres have at most one element. So for simple graphs counted by edges, G_v = t_{Y;y}Γ, the source's identity holds in the form (1 + y)∂G_v/∂y = (x²/2)∂²G_v/∂x² with x exponential. For Γ_mult, the type-level law is t_{Y;y}(∂Γ_mult/∂Y) = ℘^{[2]} ×_X t_{Y;y}Γ_mult, with the left side the rooted-edge species, not a derivative of the type series.

## 5. What can be done with it

- *Any site species, any bundle species.* To compute the edge derivative of a hypergraph-like species built as R-bundles over Q-sites, multiply by R(Y), swap one bundle and read off R′(Y)·(Q ×_X −). Cartesian product with Q in the vertex sort is the vertex-side shadow of an edge derivative.
- *Transport of two-sort laws.* Any identity between two-sort species built from X-sums, products by unisort A(X), ∂/∂X and Y∂/∂Y transports by Lemma 3 to an identity for every site species Q at once; Y·F does not transport.
- *Generating-function PDEs.* The heat-type equation R(y)∂_yΓ = R′(y)(x^k/k!)∂_x^kΓ for k-uniform R-hypergraphs comes with an explicit bijection and a cycle-index refinement.

## 6. Open and unknown

- *Unknown:* what [155] states, and whether `bll-1998` contains Exercise 3.30 or its cross-reference "Exercise 4".
- *Unknown:* whether E(Y) can be cancelled multiplicatively in general for two-sort species; it is not needed (Corollary 2 ii). The unisort cancellation question is the subject of the investigation `construction-discovery--product-cancellation`, unmerged when this record was written; nothing here relies on it.
- *Not attempted:* weighted R or Q, virtual R, and a version for sites whose bundles interact (for instance, Q-structures on subsets carrying further constraints).

## 7. Evidence

*Computational evidence, [witness.py](../../research/structural-operations/site-pointing-graphs/witness.py), run 2026-12-08: 1243 checks, 0 failures.* §1 (945 checks): the map of Theorem 1 and its inverse computed on every (U, V) in range: image equal to the right side, both composites the identity, and equivariance under every (σ, τ) ∈ S_U × S_V. Pairs (R, Q, |U| ≤, |V| ≤): (1+X, ℘^{[2]}, 4, 2), (E, ℘^{[2]}, 4, 2), (L, ℘^{[2]}, 3, 3), (C, ℘^{[2]}, 3, 2), (E₊, ℘^{[2]}, 3, 3), (1+X+E₂, ℘^{[2]}, 3, 3), (1+X, ℘^{[3]}, 4, 2), (E, X²E, 3, 2), (L, X²E, 3, 2), (1+X, ℘, 3, 2), (E, ε, 3, 3), (1+X, ε, 3, 3), (L, ε, 3, 3). §2 (126): the direct deletion isomorphism of Corollary 2 ii for Q ∈ {℘^{[2]}, X²E, ℘^{[3]}}. §3 (8): Proposition 5 against brute-force fixed points, Z_R itself computed by brute force. §4 (21): the cycle-index identity of Corollary 6 with Z_{R′} computed from R[B + {∗}] directly, Z_{R′} = ∂Z_R/∂y₁, and the operator form for ℘^{[2]}. §5 (140): the exponential identity coefficientwise. §6 (3): the controls of §1. Ranges are those printed; agreement there is not a proof, and the general statements rest on the arguments above.
