# The weighted k-sort plethysm: Z_{F(G)} = Z_F((Z_G)_ℓ), with a complete proof

- **id:** `weighted-plethysm`
- **kind:** law (series identity for weighted multisort substitution, with its generating-series and type-series specialisations, the boundary G(0) ≠ 0, and the hypotheses it uses)
- **notation:** k inner sorts with cycle variables x_{i,r} (1 ≤ i ≤ k, r ≥ 1); m outer sorts with cycle variables y_{j,ℓ}. A *k-set* U = (U₁, …, U_k); |U| = (|U₁|, …, |U_k|) ∈ ℕ^k; for d ∈ ℕ^k, d! = ∏ d_i! and S_d = ∏ S_{d_i} acting on the canonical k-set [d]. For an automorphism σ of a k-set, x^σ = ∏_{i,r} x_{i,r}^{c_r(σ_i)}, c_r the number of r-cycles. R a commutative ring containing ℚ; weighted species and summability as in [weighted-multisort-operations](weighted-multisort-operations.md) §1 (R = K[[t₁, t₂, …]] or a polynomial ring over K ⊆ ℂ in `bll-2013` p. 76). The cycle index of a weighted k-sort species F = F_w is Z_F = Σ_d (1/d!) Σ_{σ∈S_d} |Fix F[σ]|_w x^σ (`bll-2013` Definition 3.27, p. 90, two sorts; k sorts "straightforward"). F_{w^ℓ}: the same species with every weight raised to the ℓ-th power in R. G⁺ = G − G(0): G with its structures on the empty k-set removed. For a weighted k-sort G and ℓ ≥ 1, **(Z_G)_ℓ** = Z_{G_{u^ℓ}}|_{x_{i,r} ↦ x_{i,ℓr}} (`bll-2013` p. 90; Definition 3.9, p. 79, in one sort). Substitution F(G₁, …, G_m) as in Definition 3.25 (p. 88) with the transports completed in [weighted-multisort-operations](weighted-multisort-operations.md) §1.3: a structure on U is (π, χ, (γ_C)_{C∈π}, f), π a partition of the total set of U into non-empty classes, χ : π → [m], γ_C ∈ G_{χ(C)}[C], f ∈ F[χ⁻¹(1), …, χ⁻¹(m)].
- **standing:** the identity is source-stated for two sorts (p. 90, unproved there) and for one sort (Proposition 3.11 e′, p. 80, proof deferred to the source's reference [22] Ch. 4, not read); the k-sort, m-sort statement, the proof below, the boundary §4 and the hypothesis analysis §5 are independently proved here. Finite checks: [witness.py](../../research/structural-identities/weighted-plethysm/witness.py), 49 checks at total size ≤ 5 (14 128 cycle-index coefficients compared, under 9 minutes, `python3 witness.py 5`; at size ≤ 4, 5 205 coefficients in about 2 s, the default), 0 failures; three negative controls (five checks) rejected and one positive control passed. No second reader.
- **statement:** **Theorem 1.** For a weighted m-sort species F and weighted k-sort species G₁, …, G_m over a commutative ℚ-algebra R,

  Z_{F(G₁,…,G_m)} = Z_F |_{y_{j,ℓ} ↦ (Z_{G_j⁺})_ℓ}.

  In particular, when G_j(0) = 0 for every j (the source's hypothesis), Z_{F(G)} = Z_F((Z_{G_j})_ℓ). **Corollary 2** (the source's a and b, p. 90, in k and m sorts). F(G)(x) = F(G⁺(x)) and F(G)~(x) = Z_F(G̃⁺_{u}(x), G̃⁺_{u²}(x²), …), where G̃_{u^ℓ}(x^ℓ) has each sort variable x_i replaced by x_i^ℓ. **Lemma 3** (the cycle lemma). The exponential generating series of ℓ-cyclic G-structures is (1/ℓ)(Z_{G⁺})_ℓ.
- **hypotheses:** R commutative (substitution weighs by an unordered product over classes); ℚ ⊆ R (the 1/d! of the cycle index); summable weighted sets (preserved by the operations, [weighted-multisort-operations](weighted-multisort-operations.md) §1); classes of π non-empty. *Not* needed: G_j(0) = 0 (§4); any condition on F; weights that are monomials (§5).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9; extracted text via pdftotext, read for pp. 76–80, 88–91, 106; printed page = PDF leaf − 4): Definition 3.9 and Remark 3.10 (p. 79), Proposition 3.11 and its deferral to [22] (p. 80), Definition 3.25 (p. 88), Definition 3.27, (3.13), (3.14) and the three substitution identities a, b, b′ (p. 90; the source prints the last two both as "b)", as [weighted-multisort-operations](weighted-multisort-operations.md) §11 records), Exercise 3.20 c, e (p. 106). `bll-1998` not read (no freely available copy): whether it proves this identity in this generality is *unknown*.
- **dependencies:** [weighted-multisort-operations](weighted-multisort-operations.md) §1 (operations, transports, summability), §4 (F(G) = F(G − G(0))), §9.1 (the weighted step, which Lemma 3 completes); [derivative-calculus](derivative-calculus.md) §8 (Theorem 8.1 c, whose condition this record discharges); [substitution-exercises](substitution-exercises.md) (the unweighted unisort plethysm, Theorem 2.15 there, of which Theorem 1 is the case k = m = 1, trivial weights). Attempts and frozen rules: [log.md](../../research/structural-identities/weighted-plethysm/log.md); [findings.tsv](../../research/structural-identities/weighted-plethysm/findings.tsv).

The source states the identity, uses it, and leaves its proof to an unadmitted reference. The weighted step for a single cycle of classes was proved at the second reading of [weighted-multisort-operations](weighted-multisort-operations.md) (§9.1), with "the remaining bookkeeping … not written out". The proof below writes that bookkeeping out completely, in a form that does not depend on the number of sorts: the cycle index is read as the exponential generating series of a weighted species of *structures with a symmetry*, and substitution of species becomes a decomposition of that species into cycles of classes.

## 1. The cycle index as an exponential generating series

*Independently proved.* For a weighted k-sort species A let A^♮ be the weighted k-sort species whose structures on U are the pairs (σ, a) with σ an automorphism of U and A[σ](a) = a, transported by conjugation, (σ, a) ↦ (τστ⁻¹, A[τ](a)), and weighted by W(σ, a) = w(a)·x^σ ∈ R[[x]]. Conjugation preserves cycle type and transport preserves weight, so A^♮ is a weighted species, summable because the weight of a structure on a k-set of size d is homogeneous of degree Σ d_i in the grading deg x_{i,r} = r. By definition,

Z_A = Σ_d (1/d!) |A^♮[d]|_W,

the exponential generating series of A^♮ with every sort variable set to 1 (the variables of the weight already record sizes). Two facts about exponential generating series of weighted species are used, both standard and both valid in any commutative ℚ-algebra with summable weights: the series of a product A·B is the product of the series, and the series of E_p(A) (unordered sets of p structures of A⁺ on disjoint non-empty blocks) is A⁺(x)^p/p! (`bll-2013` Proposition 3.11 a, b, e at the level of generating series, p. 80; the E_p case is the p-th term of e)).

## 2. Lemma 3: cycles of classes

*Independently proved.* Fix ℓ ≥ 1 and a weighted k-sort G. An **ℓ-cyclic G-structure** on a k-set D is a triple (σ, κ, γ): σ an automorphism of D; κ a partition of D into exactly ℓ non-empty classes which σ permutes as a single ℓ-cycle; γ = (γ_C)_{C∈κ}, γ_C ∈ G[C], with G[σ|_C](γ_C) = γ_{σC} for every class. Its weight is x^σ·∏_{C∈κ} u(γ_C). Write K_ℓG for this weighted species (transport by conjugation, as for A^♮).

**Lemma 3.** The exponential generating series of K_ℓG is (1/ℓ)(Z_{G⁺})_ℓ.

*Proof.* Count pairs (structure, distinguished class C₀). Each structure has ℓ classes, so the pairs number ℓ times the structures, with the same weight. Such a pair is the same as the data

(C₀, C₁, …, C_{ℓ−1}; β₀, …, β_{ℓ−2}; ρ; γ₀):

an ordered partition of D into ℓ sub-k-sets, each of the same size vector d ≠ 0 (σ maps classes bijectively and preserves sorts); sort-preserving bijections β_i : C_i → C_{i+1}; an automorphism ρ of C₀; and γ₀ ∈ Fix G[ρ]. *Forward:* C_i = σ^iC₀, β_i = σ|_{C_i}, ρ = σ^ℓ|_{C₀}, γ₀ = γ_{C₀}; since G[σ^ℓ|_{C₀}](γ_{C₀}) = γ_{σ^ℓC₀} = γ_{C₀} by iterating the compatibility, γ₀ is fixed by ρ. *Inverse:* σ = β_i on C_i for i < ℓ − 1 and σ = ρ ∘ (β_{ℓ−2} ∘ ⋯ ∘ β₀)⁻¹ on C_{ℓ−1}; then σ^ℓ|_{C₀} = ρ, σ permutes the C_i as one ℓ-cycle, and γ_{C_i} = G[σ^i|_{C₀}](γ₀) is the unique compatible family (the last compatibility, G[σ|_{C_{ℓ−1}}](γ_{C_{ℓ−1}}) = γ_{C₀}, is exactly G[ρ](γ₀) = γ₀). The two composites are identities by construction.

*Weight.* Transport preserves weight, so u(γ_{C_i}) = u(γ₀) and ∏_C u(γ_C) = u(γ₀)^ℓ, a power in R. Every σ-orbit in D meets C₀, and a ρ-cycle of length r in sort i is the trace on C₀ of a σ-cycle of length ℓr in sort i; hence x^σ = x^ρ|_{x_{i,r} ↦ x_{i,ℓr}}.

*Count.* For |D| = ℓd: there are (ℓd)!/(d!)^ℓ ordered partitions (componentwise multinomials) and (d!)^{ℓ−1} choices of the β's, and the pairs (ρ, γ₀) with their weights are, after transport to [d], the structures of (G_{u^ℓ})^♮[d] with x_{i,r} ↦ x_{i,ℓr}. Dividing by ℓ for the distinguished class and by (ℓd)! for the exponential series leaves (1/ℓ)(1/d!)|(G_{u^ℓ})^♮[d]|, summed over d ≠ 0: that is (1/ℓ)(Z_{G⁺})_ℓ. ∎

The case ℓ = 1 is K₁G = (G⁺)^♮, whose series is Z_{G⁺}. The lemma is where the weights are raised to the ℓ-th power *as elements of R*: one structure γ₀ appears ℓ times, transported.

## 3. Theorem 1: the summation

*Independently proved.* Let H = (F(G₁, …, G_m))^♮, so that Z_{F(G)} is the exponential generating series of H (§1). A structure of H on U is (σ, π, χ, γ, f) with σ fixing the substitution structure (π, χ, γ, f): by the transport of §1.3 in [weighted-multisort-operations](weighted-multisort-operations.md), this says σ maps classes to classes (σ̂ : C ↦ σC is then a permutation of π), χ(σC) = χ(C), G_{χ(C)}[σ|_C](γ_C) = γ_{σC}, and F[σ̂](f) = f.

**Decomposition.** Group the classes into the cycles c of σ̂. Each cycle has a length ℓ_c, a single colour j_c (χ is σ̂-invariant), and a σ-stable union D_c of its classes; on D_c, (σ|_{D_c}, the classes of c, their γ's) is an ℓ_c-cyclic G_{j_c}-structure. Conversely, a partition of U into blocks D, each carrying a colour j_D and an ℓ_D-cyclic G_{j_D}-structure, determines σ (the union of the block automorphisms), π (the union of the block partitions), χ (the block colours) and compatible γ's; the remaining datum is an F-structure f on the m-set V of classes (sort j = classes of colour j) fixed by the permutation σ̂ of V whose cycles are exactly the blocks' class-cycles. The two descriptions are mutually inverse, and the weight factorises: x^σ ∏_C u(γ_C) is the product of the block weights, times w(f).

**Summing out f.** For fixed blocks, the weighted count Σ_{f ∈ Fix F[σ̂]} w(f) depends only on the cycle type λ = (λ_{j,ℓ}) of σ̂ (λ_{j,ℓ} cycles of length ℓ in outer sort j): any two permutations of m-sets with the same cycle type are conjugate by a sort-preserving bijection, which carries fixed structures to fixed structures and preserves weight. Write φ_F(λ) for this value. Grouping the blocks by their type (j, ℓ) gives, for every finite k-set U, the equality of weighted cardinalities

|H[U]| = Σ_λ φ_F(λ) · |(∏_{j,ℓ} E_{λ_{j,ℓ}}(K_ℓG_j))[U]|,

the product being the k-sort species product. Taking exponential series (§1) and Lemma 3,

Z_{F(G)} = Σ_λ φ_F(λ) ∏_{j,ℓ} ((Z_{G_j⁺})_ℓ / ℓ)^{λ_{j,ℓ}} / λ_{j,ℓ}!.

**Recognising Z_F.** In the cycle index of F the permutations of the canonical m-set [e] of cycle type λ number e!/z_λ, z_λ = ∏_{j,ℓ} ℓ^{λ_{j,ℓ}} λ_{j,ℓ}! (the multisort form of the class-size formula, a product over outer sorts), and each contributes φ_F(λ) y^λ. So Z_F = Σ_λ (φ_F(λ)/z_λ) y^λ, and the displayed sum is Z_F with y_{j,ℓ} ↦ (Z_{G_j⁺})_ℓ. ∎

**Well-definedness.** (Z_{G⁺})_ℓ has no constant term and only monomials of degree ≥ ℓ, so for each monomial in x only the finitely many λ with Σ ℓλ_{j,ℓ} ≤ its degree contribute; coefficients in R are sums of summable families. This is the only place where G⁺ rather than G matters for the series: with a constant term c ≠ 0 in Z_G, the substitution y_{j,ℓ} ↦ (Z_G)_ℓ would put c^ℓ into infinitely many terms of each degree.

**Corollary 2.** *(a)* Setting x_{i,1} = x_i and x_{i,r} = 0 for r ≥ 2 kills (Z_G)_ℓ for ℓ ≥ 2 (every monomial contains some x_{i,ℓr}, ℓr ≥ 2) and sends (Z_{G⁺})₁ to G⁺(x); with F(y) = Z_F(y, 0, 0, …) ((3.13), p. 90) this is F(G)(x) = F(G⁺(x)). *(b)* Setting x_{i,r} = x_i^r sends (Z_{G⁺})_ℓ to Z_{G⁺_{u^ℓ}}(x^ℓ, x^{2ℓ}, …) = G̃⁺_{u^ℓ}(x^ℓ) by (3.14), and gives the source's type-series identity b. Both specialisations are ring homomorphisms, so they commute with the plethysm. ∎

## 4. Boundary: G(0) ≠ 0

*Independently proved.* The source assumes G(0, 0) = 0 = H(0, 0) (p. 90; for e and e′ in one sort, p. 80). With classes non-empty (Definition 3.25), a structure on the empty k-set of G_j never occurs as a γ_C, so F(G) = F(G⁺) as weighted species ([weighted-multisort-operations](weighted-multisort-operations.md) §4), and Theorem 1 holds verbatim with G⁺. The hypothesis is therefore needed only for the formula as printed, with Z_G in place of Z_{G⁺}; it is not a restriction on which substitutions have a series. *Computational evidence:* for G = 1_c + X_{1+t} (one structure of weight c on the empty 2-set), Z_{F(G)} equals both Z_{F(G⁺)} and Z_F((Z_{G⁺})_ℓ) for F ∈ {C_t, E_{1+t}}, total size ≤ 5 (witness §5).

## 5. What the identity uses, and what it does not

- *Weights raised in R, not by substitution of variables.* Lemma 3 raises u(γ₀) to the ℓ-th power. Remark 3.10 (p. 79) notes that for monomial weights this equals substituting t_i ↦ t_i^ℓ; for weights 1 + t or 2s it does not ((1 + t)² ≠ 1 + t², (2s)² ≠ 2s²). Witness §4: the variable-substitution reading fails against the brute-force left side for inner weights 1 + t and 2s, and agrees for weights t and s.
- *Only inner weights are raised.* φ_F(λ) carries the outer weights once, whatever the cycle lengths of σ̂ (as [weighted-species-exercises](weighted-species-exercises.md) recorded for End_v in one sort).
- *Cycle lengths are multiplied.* Raising weights but keeping x_{i,r} in (Z_G)_ℓ fails (witness §4).
- *Commutativity* is used in the factorisation of the weight over the blocks and in the product of class weights (unordered); without it the substitution species has no weight at all unless F orders its points ([weighted-multisort-operations](weighted-multisort-operations.md) §1).
- *No hypothesis on F* is used: F may have structures on the empty m-set, infinitely many summable structures, or weights that are not monomials.

## 6. Consequences

- **Discharges a condition.** [derivative-calculus](derivative-calculus.md) Theorem 8.1 (c), the identity Z_{F_r(G)} = (∂Z_F/∂z_{r,1})∘Z_G for weighted k-sort species, was proved conditionally on (3.14 b′); with Theorem 1 it is unconditional (for G_r(0) = 0, or with G_r⁺ in general).
- **Closes Ex. 3.20 c for substitution** in the k-sort, m-sort weighted generality that Ex. 3.20 e asks for, and the series part of Proposition 3.11 e, e′ (p. 80) in one sort (k = m = 1).
- **The unweighted unisort case** (k = m = 1, all weights 1) is `bll-2013` Theorem 2.15 c, proved independently in [substitution-exercises](substitution-exercises.md); §1–§3 is a second proof of it, by cycle species rather than by fixed-point counting per permutation.

## 7. Computational evidence

[witness.py](../../research/structural-identities/weighted-plethysm/witness.py), written without reading the earlier witnesses. The left side is the cycle index of the substitution species built literally from Definition 3.25 (partitions, colourings, inner structures, outer structure on the classes; fixed points tested by transport); the right side is the plethysm of separately brute-forced Z_F and Z_{G_{u^ℓ}}. Weights are polynomials in t, s, a, b, c with rational coefficients. At total size ≤ 5 (≤ 3 where a graph species or three sorts occur):

1. one outer sort, two inner sorts: F ∈ {C_t, L_{s^{len}}, E_{(1+t)^n}, graphs_{t^{edges}}} composed with G ∈ {X_{1+t} + X·Y_{2s}, Y_c + C(X+Y)_a, non-empty graphs_t};
2. two outer sorts: F ∈ {Z₁·Z_{2,b}, C(Z₁+Z₂)_a, functions Z₁ → Z₂ weighted s^{|image|}, E(Z₁+Z₂) weighted (1+t)^{|Z₂|}, graphs_t on Z₁ + Z₂}, each with two pairs of inner species;
3. three inner sorts, outer two and three sorts (the case k > 2 that [weighted-multisort-operations](weighted-multisort-operations.md) §10 left unwitnessed);
4. negative controls: unraised weights; Remark 3.10's substitution of weight variables (for 1 + t and 2s); cycle lengths not multiplied; all rejected. Remark 3.10's substitution agrees for weights t and s, as it should;
5. the boundary G(0) ≠ 0 of §4;
6. Lemma 3 directly, enumerating ℓ-cyclic structures for ℓ ≤ 4;
7. Corollary 2 (a) and (b), the type series by brute-force orbit enumeration of F(G)[d].

49 checks, 14 128 cycle-index coefficients compared, 0 failures. Finite checks are evidence; §2–§3 are the proof.

## 8. Not done

- A natural-isomorphism form: Z_{F(G)} = Z_F((Z_G)_ℓ) is an equality of series, the shadow of the decomposition H ≅ Σ_λ Fix-F-weighted ∏ E_λ(K_ℓG) of §3, which is an equality of weighted cardinalities, not a natural isomorphism (φ_F(λ) sums over F-structures that the decomposition does not transport canonically). Whether it lifts to an isomorphism of weighted species with a natural choice is *unknown*.
- Virtual or noncommutative weights: not examined here ([noncommutative-weights](noncommutative-weights.md) records the noncommutative boundary for operations).
- `bll-1998` (§2.3, weighted species; §2.4, multisort species): not read; whether it proves this result, and how, is *unknown*.
