# The derivative calculus, condensed

- **id:** `derivative-calculus`
- **kind:** law (a condensation: two master chain rules with their specialisations, an explicit natural isomorphism, and the boundaries where the unity breaks)
- **notation:** Sorts X₁, …, X_k; a *k-set* U = (U₁, …, U_k); ∂_i = ∂/∂X_i. Outer species F(Z₁, …, Z_m) in sorts Z_r; inner species G₁, …, G_m in the sorts X_i, with G_r(0) = 0; F(G₁, …, G_m) the multisort substitution (each Z_r-point of F is a G_r-structure, blocks partitioning U). F_r = ∂F/∂Z_r. One sort: F′, F∘G. R the weight ring; R^op its opposite; C(R) = R ⊗ R^op acting on R by ρ(u ⊗ v)(z) = uzv (the context monoid of [one-hole-word-contexts](../constructions/one-hole-word-contexts.md) §4). μ : C(R) → R, u ⊗ v ↦ uv, defined when R is commutative. A species is *naturally ordered* when it carries a natural transformation α : F → L to linear orders of its points.
- **standing:** mixed, marked on each assertion. The two master statements (§2, §3) are independently proved here or in the cited records; every specialisation is derived here by a written argument. Nothing has had a second reader. Finite checks: [witness.py](../../research/structural-identities/derivative-calculus/witness.py), 30 097 checks, 0 failures, about 1.3 s.
- **statement:** One definition (add a fixed point ∗ of sort i, transport by σ⁺) carries one combinatorial argument (∗ lies in exactly one block) that proves every derivative law recorded in the library. With commutative weights it gives the multisort chain rule ∂_i F(G₁, …, G_m) ≅ Σ_r F_r(G₁, …, G_m)·∂_i G_r for every outer F, by an explicit natural, weight-preserving isomorphism (§2), here written out and exhaustively checked for the first time in this library; the sum rule and the Leibniz rule are its instances F = Z₁ + Z₂ and F = Z₁·Z₂, and the classical single-sort rules are its case k = m = 1. With noncommutative weights the same map is weight-preserving exactly when the outer species is naturally ordered, provided the derivative keeps the hole's two-sided context in C(R): ∂_i F(G) ≅ Σ_r (∂_{Z_r}F)(G) ∗ ∂_i G_r (§3). On the overlap (naturally ordered F, commutative R) the two masters are the same isomorphism and μ sends the second to the first. The unity breaks in six located places (§5): symmetric outer species with noncommutative weights, the one-sided form, min-ordered and cyclic substitution, functorial composition, and type series.
- **hypotheses:** species of finite structures (finite sets and bijections); G_r(0) = 0 for substitution; weights in an associative unital ring R, commutative in §2, arbitrary in §3; x central in generating series.
- **sources:** No source is read directly here; every locator is as recorded in the cited record, and says so. `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9): Definition 2.22 (p. 43), Example 2.24 (pp. 43–44), Proposition 2.25 (p. 44), Example 2.27 (p. 45), Remark 2.29 (p. 46), Exercise 2.32 (p. 67), §3.1 Definitions 3.2–3.9 and Proposition 3.11 (pp. 76–80), §3.2.2 (p. 89), Exercises 3.21–3.22 (p. 106), 3.31–3.32 (pp. 108–109). `bll-1998` (Cambridge University Press 1998, consulted printing "transferred to digital printing 2004"; edition-pinned, no bytes): Definition 1.4.5 (pp. 47–48), eq. 1.4.28 (p. 49), Proposition 1.4.8 (p. 49), eq. 1.4.37 (p. 50), Remark 1.4.10 (p. 52, eq. 1.4.42).
- **dependencies:** [derivative-as-restriction](derivative-as-restriction.md), [differentiation-and-forgetting](differentiation-and-forgetting.md), [one-hole-word-contexts](../constructions/one-hole-word-contexts.md), [multisort-species](multisort-species.md), [two-sort-species](two-sort-species.md), [noncommutative-weights](noncommutative-weights.md), [noncommutative-evaluation](noncommutative-evaluation.md), [noncommutative-newton-strahler](noncommutative-newton-strahler.md) §1.2, [species-differential-operators](species-differential-operators.md), [functorial-composition](functorial-composition.md), [functorial-composition-as-restriction](functorial-composition-as-restriction.md), [newton-iteration-virtual-species](newton-iteration-virtual-species.md). Attempts and frozen rules: [log.md](../../research/structural-identities/derivative-calculus/log.md).

## 1. One definition

*Source-stated.* An F′-structure on U is an F-structure on U + {∗}, ∗ ∉ U, transported along σ : U → V by σ⁺, which extends σ by ∗ ↦ ∗ (`bll-2013` Def. 2.22, p. 43; `bll-1998` Def. 1.4.5, pp. 47–48; both as recorded in [one-hole-word-contexts](../constructions/one-hole-word-contexts.md) §1). In k sorts, ∂_i F adds a point ∗_i of sort i (`bll-2013` §3.2.2, p. 89, as recorded in [multisort-species](multisort-species.md) §2 and [species-differential-operators](species-differential-operators.md)). A weighted structure keeps its weight (`bll-2013` §3.1, as recorded in [noncommutative-weights](noncommutative-weights.md) §2, where it is shown to need no commutativity).

Four readings of this one definition are already proved in the library; they are the same object seen four ways.

| reading | statement | where proved (standing there) |
|---|---|---|
| functor | α : F → G natural gives α′ : F′ → G′ natural; (βα)′ = β′α′ | [differentiation-and-forgetting](differentiation-and-forgetting.md) §2 (independently proved) |
| restriction | F′[n − 1] is the S_n-set F[n] restricted to the stabiliser S_{n−1} of n; (X^n/H)′ ≅ Σ over H-orbits O of X^{n−1}/K_O | [derivative-as-restriction](derivative-as-restriction.md) §1 (independently proved) |
| operator | X(D)G ≅ G′ and X^n(D)G ≅ G^{(n)}, inside the operator calculus F(D) | [species-differential-operators](species-differential-operators.md) §2 (independently proved) |
| series | F′(x) = dF(x)/dx, Z_{F′} = ∂Z_F/∂x₁ (`bll-1998` Prop. 1.4.8, p. 49; `bll-2013` Prop. 2.25, p. 44); not on type series | [differentiation-and-forgetting](differentiation-and-forgetting.md) §1, §3 (source-stated; the type-series failure independently proved) |

*Independently proved, from the definition.* **Higher and mixed derivatives.** ∂_i∂_j F[U] = F[U + {∗_j} + {∗_i}] with both points fixed by transport, so ∂_i∂_j F = ∂_j∂_i F as species (same sets, same transports), the equality recorded in [multisort-species](multisort-species.md) §2. In one sort F^{(k)} restricts S_n to the pointwise stabiliser of k points ([derivative-as-restriction](derivative-as-restriction.md) §1, "Higher derivatives").

## 2. Master law A: the multisort chain rule with commutative weights

**Theorem.** *Independently proved.* Let R be commutative, F(Z₁, …, Z_m) an R-weighted species in m sorts and G₁, …, G_m R-weighted species in the sorts X₁, …, X_k with G_r(0) = 0. Then, for each i,

∂_i F(G₁, …, G_m) ≅ Σ_{r=1}^{m} F_r(G₁, …, G_m) · ∂_i G_r,

by a natural, weight-preserving isomorphism φ.

- **A structure.** An F(G)-structure on U + {∗_i} is (π, κ, f, (γ_B)): a partition π of the k-set U + {∗_i} into nonempty blocks, a kind κ(B) ∈ {1, …, m} for each block, γ_B ∈ G_{κ(B)}[B], and an F-structure f whose Z_r-points are the blocks of kind r. Its weight is w(f)·∏_B w(γ_B).
- **Forward φ.** ∗_i lies in exactly one block B; let r = κ(B). Then γ_B ∈ G_r[(B − {∗_i}) + {∗_i}] is a ∂_i G_r-structure on B − {∗_i}. Rename the Z_r-point B of f to the fixed point ∗_{Z_r} of F_r; the result f̂ is an F_r-structure whose remaining points are the other blocks, so (π − {B}, κ, f̂, (γ_{B′})_{B′ ≠ B}) is an F_r(G)-structure on U − (B − {∗_i}). The pair is a structure of the r-th summand, the product being split as (U − (B − {∗_i})) + (B − {∗_i}).
- **Inverse ψ.** From the r-th summand, a split U = U′ + W, an F_r(G)-structure on U′ and a ∂_i G_r-structure γ on W: put the block B = W + {∗_i} with structure γ and kind r, and rename ∗_{Z_r} in the outer structure to B. W may be empty (B = {∗_i}); then γ is a G_r-structure on the one-point k-set {∗_i}, which ∂_i G_r(0) counts.
- **Inverse checks.** ψφ = id: B is recovered as the hole block and ∗_{Z_r} is renamed back to it. φψ = id: in ψ's output ∗_i lies in B, so φ selects B and renames it to ∗_{Z_r}.
- **Naturality.** For a multibijection σ of U, σ⁺ fixes ∗_i, so the block containing ∗_i in σ⁺·s is σ⁺(B), of the same kind, with the transported structures; renaming commutes with transport because ∗_{Z_r} is fixed by every transport of F_r.
- **Weights.** w(f) = w(f̂) (renaming a point is a transport, and transports preserve weights) and the block weights are carried unchanged; the right-hand weight is w(f̂)·∏_{B′≠B} w(γ_{B′})·w(γ_B), equal to the left-hand one because R is commutative.

*Relation to the records.* For m = 2, k = 2 and trivial weights this is `bll-2013` Exercise 3.21 b (p. 106, as recorded in [multisort-species](multisort-species.md) §2), whose record proved the bijection in words and checked it at cycle-index level only, noting "the explicit bijection is not implemented". The surface row for 2013 ch. 3 listed "the explicit multisort chain-rule bijection" as open. *Computational evidence:* φ implemented literally (witness `chain_map`), well defined, injective, onto the enumerated right-hand side, natural under every multibijection, and weight-preserving with commutative weights, for F ∈ {Z₁ + Z₂, Z₁·Z₂, Φ (functions Z₁ → Z₂), C(Z₁ + Z₂), E(Z₁)·L(Z₂), E₂(Z₁)·Z₂}, G = X_a + X·Y_b, H = Y_c + (X²)_d, on every (U, V) with |U| + |V| ≤ 4 (witness W1, 1 905 structures); a deliberately wrong map (the hole block not split off) is rejected on all 58 structures tried (W5).

### 2.1 Specialisations, each derived from the theorem

*Independently proved, by evaluating the theorem.*

1. **Sum rule.** F = Z₁ + Z₂: F₁ = 1, F₂ = 1, so ∂_i(G + H) ≅ ∂_i G + ∂_i H. φ is here the identity on structures up to the bookkeeping of the outer point: an equality of species, as recorded ([multisort-species](multisort-species.md) §2).
2. **Leibniz rule.** F = Z₁·Z₂: F₁ = 1·Z₂ (the Z₁-slot is the fixed point) and F₂ = Z₁·1, so ∂_i(G·H) ≅ H·∂_i G + G·∂_i H, which is ∂_i G·H + G·∂_i H after the commutativity isomorphism of the product. It is the multisort Leibniz rule of [multisort-species](multisort-species.md) §2 and, in one sort, (F·G)′ = F′·G + F·G′ (`bll-2013` Remark 2.29, p. 46, and Exercise 2.32, p. 67, as recorded in [newton-iteration-virtual-species](newton-iteration-virtual-species.md); `bll-1998` Remark 1.4.10, p. 52, as recorded in [one-hole-word-contexts](../constructions/one-hole-word-contexts.md) §1). The witness runs the Leibniz and sum rules through the same `chain_map` (W2).
3. **One sort.** k = m = 1 gives (F∘G)′ ≅ (F′∘G)·G′ for G(0) = 0 (`bll-2013` Remark 2.29, p. 46; `bll-1998` Remark 1.4.10, p. 52, eq. 1.4.42; as recorded in [one-hole-word-contexts](../constructions/one-hole-word-contexts.md) §1). *Computational evidence:* (E∘(X + E₂))′ on [n] has the I(n + 1) structures of involutions, (C∘X)′ has n!, (L∘(X + L₂))′ matches an independent recurrence, n ≤ 4, and φ passes all of W1's checks on them (W3).
4. **Base cases are not chain-rule instances.** E′ = E, C′ = L (`bll-1998` eq. 1.4.28, p. 49; `bll-2013` Example 2.24, pp. 43–44) and L′ = L·L (`bll-1998` eq. 1.4.37, p. 50; `bll-2013` Example 2.27, p. 45), as recorded in [differentiation-and-forgetting](differentiation-and-forgetting.md) and [one-hole-word-contexts](../constructions/one-hole-word-contexts.md) §2, are computed from §1 (restriction to S_{n−1}; [derivative-as-restriction](derivative-as-restriction.md) §1 "Instances" derives all three from the molecular formula). The chain rule then carries them through substitution: (E∘G)′ ≅ (E∘G)·G′, (L∘G)′ ≅ (L∘G)²·G′ in the commutative case.
5. **Pointing and the Euler operator.** F^• = X·F′ in one sort (as recorded in [functorial-composition](functorial-composition.md) §2.1 and, with its explicit map and the pointing product and chain rules of `bll-2013` Ex. 2.38, in [pointing](pointing.md) §2, §3). In k sorts Σ_i X_i ∂_i F is total pointing, and X_j ∂_i F recolours one element (`bll-2013` Ex. 3.22, as recorded and proved in [multisort-species](multisort-species.md) §2). These are uses of §1 together with Leibniz for X_i·(−), not separate laws.
6. **Two-sort substitution in Newton iteration.** The chain rule ∂_Y F(G) = F′(G)·∂_Y G closes the contact induction of [newton-iteration-virtual-species](newton-iteration-virtual-species.md) (case k = 2, m = 1); the Schur-complement step of [block-newton-substitution](block-newton-substitution.md) applies it to vectors of sorts. Both use it, extended to virtual species by bilinearity, as those records state; the extension is theirs and is not re-proved here.

## 3. Master law B: the two-sided chain rule for naturally ordered outer species

**Theorem.** *Independently proved, assembling [noncommutative-weights](noncommutative-weights.md) §5, [noncommutative-evaluation](noncommutative-evaluation.md) §4 and [noncommutative-newton-strahler](noncommutative-newton-strahler.md) §1.2.* Let R be an associative unital ring, F naturally ordered (α : F → L), and G₁, …, G_m R-weighted with G_r(0) = 0. Weight an F(G)-structure by w(f)·∏ w(γ_B), the blocks taken in α(f)-order. Then the map φ of §2 is a natural bijection

∂_i F(G₁, …, G_m) ≅ Σ_r (∂_{Z_r}F)(G₁, …, G_m) ∗ ∂_i G_r,

in which an element of the r-th summand carries the two-sided weight left ⊗ right^op ∈ C(R), with left = w(f̂) times the ordered product of the block weights before the outer point ∗_{Z_r} in α(f̂), and right the ordered product of those after it, and ∗ is the action z ↦ ρ(left ⊗ right^op)(z) = left·z·right on the weight z of the ∂_i G_r-structure. φ preserves weights in this sense: w(s) = left·w(γ_B)·right.

*Argument.* φ and ψ are those of §2, which used no commutativity in their construction or naturality. By naturality of α, the order α(f̂) is α(f) with B renamed ∗_{Z_r}, so the blocks before and after ∗_{Z_r} are exactly those before and after B; with w(f̂) = w(f), the weight w(f)·∏ splits as left·w(γ_B)·right. No centrality is needed because w(f) stays leftmost. (The one-sided rule of §5.3 does need central outer weights, because there the hole's block is moved in front of w(f).) ∎

- **Specialisations.** *Independently proved, by evaluation.* (a) F = Z₁·Z₂ gives the ordered Leibniz rule ∂(F·G) ≅ (1 ⊗ G^op) ∗ ∂F + (F ⊗ 1^op) ∗ ∂G ([noncommutative-newton-strahler](noncommutative-newton-strahler.md) §1.2 rule 2; [noncommutative-weights](noncommutative-weights.md) §2 in one sort; on words, ∂_a(pq) = (1, q) ∗ ∂_a p + (p, 1) ∗ ∂_a q, [one-hole-word-contexts](../constructions/one-hole-word-contexts.md) §5). (b) F = L in one sort: (L∘G)′ ≅ (L∘G)·G′·(L∘G), series d/dx (1 − G)⁻¹ = (1 − G)⁻¹G′(1 − G)⁻¹ ([noncommutative-weights](noncommutative-weights.md) §5; [noncommutative-evaluation](noncommutative-evaluation.md) §4). (c) F = Σ_k Φ_k L_k (every naturally ordered species, [noncommutative-weights](noncommutative-weights.md) §3): rule 3 of [noncommutative-newton-strahler](noncommutative-newton-strahler.md) §1.2. (d) Word morphisms h : A* → B*: the chain rule ∂_b h(w) = Σ C(h)(c) ∗ d of [one-hole-word-contexts](../constructions/one-hole-word-contexts.md) §5 is the case in which every structure is a word and the outer species is L.
- **Overlap with master A.** *Independently proved.* If R is commutative, ρ(u ⊗ v)(z) = uvz, so applying μ to the context recovers §2's weight w(f̂)·∏_{B′≠B} w(γ_{B′})·w(γ_B). On naturally ordered F with commutative weights, A and B are the same isomorphism φ with the same weights. *Computational evidence:* for F ∈ {L(Z₁ + Z₂), L(Z₁)·L(Z₂), Z₁·Z₂}, word weights over {a, b, c, d}, G = X_a + (X²)_b, H = Y_c + X_d·Y, |U| + |V| ≤ 3: the same `chain_map` is two-sided weight-preserving on all 542 structures, and its abelianisation equals the commutative weight (W4).

## 4. Polynomial closure: the operator calculus

*As recorded, independently proved in [species-differential-operators](species-differential-operators.md).* For F of bounded degree, F(D)G[U] = ⊔_n (F[n] × G[U + [n]])/S_n. X^n(D) = d^n/dX^n (§2 there), (F·K)(D) ≅ F(D)∘K(D) (§3), the Weyl relation F(D)(X·G) ≅ X·F(D)G + F′(D)G (§4), the Leibniz rule F(D)(G·K) ≅ F(Y₁ + Y₂)(D₁, D₂)(G, K) (§5) and the molecular formula (§6).

*Independently proved here, by evaluation.* At F = X the Weyl relation is (X·G)′ ≅ G + X·G′, the Leibniz rule of §2.1 with one factor X. At F = X the operator Leibniz rule is X(Y₁ + Y₂) = Y₁ + Y₂, giving G′·K + G·K′: §2.1 again. At F = X^n it is the binomial rule for (G·K)^{(n)}, which §2.1 gives by induction. At k = 1 the molecular formula is the restriction formula of §1 (the record says so). So the operator calculus extends the derivative from X to every F of bounded degree, and its laws restrict to §2.1 at F = X. Beyond F = X^n the extension is not a chain rule: E₂(E₂)(Y₁ + Y₂) already has a component whose group is not a product ([species-differential-operators](species-differential-operators.md) §5).

## 5. Where the unity breaks

Each item is a located failure or a different law, not a specialisation.

1. **Symmetric outer species, noncommutative weights.** *As recorded, independently proved in [noncommutative-weights](noncommutative-weights.md) §3.* No transport-invariant ordered weighting of E∘(X_a + X_b) reproduces the exponential formula; a natural block order exists only when every F-structure is asymmetric. So neither master covers (symmetric F, noncommutative R). Averaging over block orders restores the series law but the weight is no longer an ordered product.
2. **The one-sided form, noncommutative weights.** *As recorded.* (F′∘G)·G′ has the right underlying species but the wrong weights: d(G²)/dx at G = ax + bx²/2 ([noncommutative-weights](noncommutative-weights.md) §5); (L∘G)′ against (L∘G)²·G′ on a 2-set ([noncommutative-evaluation](noncommutative-evaluation.md) §4). *Computational evidence here:* the one-sided order differs from the true weight for each of the three ordered outer species of W4, while their abelianisations agree.
3. **Min-ordered substitution on totally ordered labels.** *As recorded, independently proved in [noncommutative-weights](noncommutative-weights.md) §4.* (F ∘_min G)′ = G′·(F′ ∘_min G) for central outer weights: one-sided, because the hole's block has the least minimum and always comes first. It is not an instance of master B (the order is that of labels, not a natural order of F), and it needs transport only along increasing bijections. With commutative weights its series identity is that of the one-sort case of master A. How it matches `bll-1998` ch. 5 is *unknown* (that record did not read it, and neither does this one).
4. **Cyclic outer species.** *As recorded, independently proved in [noncommutative-evaluation](noncommutative-evaluation.md) §4.* C is not naturally ordered, but C′ ≅ L is, so trace values lift: (C∘G)′ ≅ G′·(L∘G), an equality of words. There is no natural C∘C → 1 + C: traces of traces do not compose.
5. **Functorial composition.** *As recorded, independently proved in [functorial-composition](functorial-composition.md) §2.1 and [functorial-composition-as-restriction](functorial-composition-as-restriction.md) §3.* (F□G)′ = F□G′ and F′□G = F□(G + E): no chain rule, because the added point enlarges the set of inner structures rather than landing in one block.
6. **Type series.** *As recorded, independently proved in [differentiation-and-forgetting](differentiation-and-forgetting.md) §3.* X² and E₂ have equal type series and derivatives with different ones, so no derivative law holds on type series; the coarsest series that carries all derivative type series is Z_F(y, x², x³, …) (§4 there).

## 6. Index of recorded derivative laws

The frozen completeness rule (log.md) took every match of "chain rule", "Leibniz" or "product rule" in library/ at master 97c0a48, plus the derivative laws of functorial composition and of the operator calculus. Each is condensed below.

| record, place | statement there | condensed as |
|---|---|---|
| multisort-species §2 | sum, Leibniz, mixed partials; chain rule (Ex. 3.21 b), cycle-index check only | §1; §2 theorem and §2.1.1–2, now with explicit φ |
| multisort-species §2 | Euler operator, recolouring (Ex. 3.22) | §2.1.5 |
| two-sort-species "Not examined" | partial derivatives and chain rule of §3.3 not examined there | §2 (the chain rule); the other items stay with that record |
| one-hole-word-contexts §1 | sum, product, chain rules (source anchors) | §2.1.2–3 |
| one-hole-word-contexts §5 | ordered product rule, chain rule for word morphisms | §3 (a), (d) |
| noncommutative-weights §2 | ordered Leibniz rule | §3 (a) |
| noncommutative-weights §4 | one-sided chain rule for ∘_min | §5.3 |
| noncommutative-weights §5 | two-sided chain rule for ∘_α; one-sided failure | §3 (b), (c); §5.2 |
| noncommutative-evaluation §4 | two-sided chain rule; cyclic lift; C∘C obstruction | §3 (b); §5.4 |
| noncommutative-newton-strahler §1.2 | rules 1–4 for ∂^nc | §3 theorem and (a), (c) |
| noncommutative-newton-strahler §8 | min-ordered Newton step unknown | §5.3 (left unknown) |
| newton-iteration-virtual-species, newton-iteration-strahler, molecular-algebra | product and chain rules used, extended to virtual species by bilinearity | §2.1.2–3, §2.1.6 (extension theirs) |
| block-newton-substitution §5 | matrix chain rule in the Schur step | §2.1.6 |
| species-differential-operators §2–§6 | X^n(D), Weyl relation, Leibniz via F(Y₁ + Y₂), molecular formula | §4 |
| derivative-as-restriction §1, §4 | restriction formula; product rule used for (X·E₄)′ | §1; §2.1.2 |
| differentiation-and-forgetting §2–§3 | functoriality; product rule for (X²)′; type-series failure | §1; §2.1.2; §5.6 |
| functorial-composition §2.1; functorial-composition-as-restriction §3 | (F□G)′ = F□G′ | §5.5 |
| pointing §3 (integrated after this index was frozen, master b4a1f83) | product and chain rules for pointing, (F∘G)• ≅ (F′∘G)·G• (Ex. 2.38) | §2.1.5: F• = X·F′ turns master A's one-sort case into the pointing rules |
| substitution-exercises §11 (likewise) | F′[σ] := F[σ⁺] well defined without choosing ∗ (Ex. 2.29) | §1 (the one definition) |
| multisort-newton-strahler §7 (likewise) | multisort product and partial chain rules extended to virtual species | §2.1.6 (extension theirs) |

## 7. Open from here

- *Unknown.* A single statement containing both masters: a context-valued derivative for symmetric outer species would need a natural block order, which §5.1 excludes; whether a partially commutative weight ring (commuting exactly the weights that symmetries exchange) admits one is open, as in [noncommutative-evaluation](noncommutative-evaluation.md) §6.
- *Unknown.* The multisort cycle-index form of master A (Z of ∂_i F as a derivative of Z_F in the sort-i variables) is not recorded in the library; this record does not supply it.
- *Unknown.* Whether master A holds, with the same φ, for weights in a commutative semiring without subtraction (nothing in the argument subtracts; not checked).
