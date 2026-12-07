# The derivative as restriction

- **id:** `derivative-as-restriction`
- **kind:** law (with a natural isomorphism, a criterion, counterexamples and an existence theorem for antiderivatives)
- **notation:** X^n/H for H ≤ S_n is the species whose structures on U are the orbits fH = {f∘h : h ∈ H} of bijections f : [n] → U, transported by σ·(fH) = (σ∘f)H (as in [differentiation-and-forgetting](differentiation-and-forgetting.md)); H_i the stabiliser of i ∈ [n] in H; for an H-orbit O ⊆ [n], i_O ∈ O a chosen point, β_O : [n−1] → [n] ∖ {i_O} a chosen bijection and K_O = β_O⁻¹ H_{i_O} β_O ≤ S_{n−1}; [H] the S_n-conjugacy class of H; D(H) = Σ_O [K_O], the multiset of classes, one per H-orbit; fix F[σ] the number of F-structures on [n] fixed by σ.
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** Differentiation is restriction of the symmetric-group action from S_n to the stabiliser S_{n−1} of the added point. For every H ≤ S_n, (X^n/H)′ ≅ Σ over the H-orbits O of [n] of X^{n−1}/K_O, by an explicit natural isomorphism: the derivative of a molecular species remembers the hole only up to the symmetry H, one term per orbit of possible hole positions. For linear orders (H = 1) the orbit is the hole position and this is the degree-n part of L′ ≅ L·L. Consequences: the transitive-case conjecture of `differentiation-and-forgetting` holds; F′ ≅ G′ is decided by the multisets D(H) of the molecular components, and equality of ∂₁Z_F and ∂₁Z_G does not suffice (first failure with derivatives of degree 3); the Cartesian product does not descend to the invariant Z_F(y, x², x³, …); Y′ = A, Y(0) = 0 has a solution exactly when A is, degree by degree, a sum of the D(H), and a molecular X^d/K has one exactly when K is the point stabiliser of a transitive group of degree d + 1. Every species concentrated in degrees ≤ 3 has an antiderivative; in degree 4 exactly five of the eleven molecular species do, and no multiple of the other six does. This proves the source-stated non-existence for Y′ = X·E₃ and the completeness of the source's solution list for Y′ = 3(m − 1)X².
- **hypotheses:** species of structures (finite sets and bijections, F[U] finite); n ≥ 1 for derivatives of X^n/H; Y[∅] = ∅ for antiderivatives.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9) Definition 2.22 (p. 43), Example 2.24 (pp. 43–44), Remark 2.29 (p. 46), Definition 2.35 (p. 51), Exercise 2.37 (p. 68), read in extracted text, not image-checked. `bll-1998` locators appear only as already recorded in the dependencies; none is newly read here.
- **dependencies:** [differentiation-and-forgetting](differentiation-and-forgetting.md) (§5 regular case, §6 invariant, §7 open items this record settles in part); [one-hole-word-contexts](../constructions/one-hole-word-contexts.md) §2 (L′ ≅ L·L); finite checks in [witness.py](../../research/structural-operations/derivative-as-restriction/witness.py) (all subgroup classes of S_n for n ≤ 5; 0 failures).
- **condensed in:** [derivative-calculus](derivative-calculus.md) §1 (the restriction reading of the derivative, beside its functor, operator and series readings; added 7 December 2026).

## 1. Derivative of a molecular species

*Source-stated.* An F′-structure on U is an F-structure on U + {∗}, transported along σ : U → V by σ⁺, which extends σ by ∗ ↦ ∗ (`bll-2013` Def. 2.22, p. 43). On U = [n − 1] with ∗ = n this says: F′[n − 1] is the S_n-set F[n] with its action restricted to the subgroup S_{n−1} that fixes n.

**Theorem.** *Independently proved.* For n ≥ 1 and H ≤ S_n, (X^n/H)′ ≅ Σ_{O ∈ [n]/H} X^{n−1}/K_O.

- **Invariant of a structure.** Let fH be an (X^n/H)′-structure on U, so f : [n] → U + {∗}. Replacing f by fh moves the point f⁻¹(∗) to h⁻¹(f⁻¹(∗)), so its H-orbit O(fH) is well defined: it is the class of possible hole positions modulo H.
- **Forward** φ_U. With O = O(fH), the members r of fH with r(i_O) = ∗ exist (take h ∈ H with h(i_O) = f⁻¹(∗)) and form one coset r H_{i_O} (r and r′ both send i_O to ∗ iff r⁻¹r′ ∈ H_{i_O}). Such r maps [n] ∖ {i_O} onto U, so r β_O : [n − 1] → U is a bijection. Put φ_U(fH) = (O, (r β_O) K_O), a structure of the O-th summand. It is well defined because r h β_O = (r β_O)(β_O⁻¹ h β_O) with β_O⁻¹ h β_O ∈ K_O for h ∈ H_{i_O}.
- **Inverse** ψ_U(O, gK_O) = ĝH, where ĝ : [n] → U + {∗} is g β_O⁻¹ on [n] ∖ {i_O} and sends i_O to ∗. Replacing g by gk (k ∈ K_O) replaces ĝ by ĝ h with h = β_O k β_O⁻¹ extended by i_O ↦ i_O, an element of H_{i_O}; so ψ_U is well defined.
- **Inverse checks.** φψ = id: ĝ sends i_O to ∗, so O(ĝH) = O, ĝ is itself a distinguished member, and ĝ β_O = g. ψφ = id: with g = rβ_O, the bijection ĝ equals r on [n] ∖ {i_O} and sends i_O to ∗ = r(i_O), so ĝ = r and ψφ(fH) = rH = fH.
- **Naturality.** For σ : U → V, (σ⁺f)⁻¹(∗) = f⁻¹(∗), so the orbit is unchanged; σ⁺r is a distinguished member of σ⁺·fH, and (σ⁺r)β_O = σ(rβ_O) because rβ_O takes values in U. Hence φ_V(σ⁺·fH) = (O, σ·(rβ_O)K_O).
- **Choices.** Another choice i′ ∈ O, β′ gives K′ = γ⁻¹K_Oγ for a permutation γ of [n − 1] (compose β′ with an element of H carrying i′ to i_O and β_O⁻¹), and X^{n−1}/K ≅ X^{n−1}/γ⁻¹Kγ by gK ↦ (gγ)(γ⁻¹Kγ), natural since transport acts on the left. So the decomposition depends only on [H].
- **Boundary.** n = 1: H = 1, one orbit, K ≤ S₀ trivial: X′ = 1. Every summand is nonzero, and the number of summands is the number of H-orbits on [n]; in particular (X^n/H)′ is molecular iff H is transitive.

*Editorial remark.* This is Mackey's double-coset formula for the restriction of the permutation representation S_n/H to S_{n−1}, whose double cosets S_{n−1}∖S_n/H correspond to H-orbits on S_n/S_{n−1} ≅ [n]. Mackey's formula is standard group theory, not an admitted source; the proof above is self-contained.

**Instances.** *Independently proved, from the theorem.*

- **Transitive H:** (X^n/H)′ ≅ X^{n−1}/K with K a point stabiliser. This decides the conjecture of `differentiation-and-forgetting` §7: it is true, and the regular case (K = 1) recorded there in §5 is the special case.
- **Linear orders, H = 1:** n orbits {i}, each with trivial stabiliser, so (X^n)′ ≅ n·X^{n−1}; the orbit label i is the hole position, and with left part of length i − 1 this is the degree-n part of L′ ≅ L·L ([one-hole-word-contexts](../constructions/one-hole-word-contexts.md) §2). Moving from 1 to H, a one-hole context keeps the hole position only modulo H.
- **Sets, H = S_n:** E_n′ ≅ E_{n−1}. **Cycles, H = ⟨(1 2 … n)⟩:** regular, so C_n′ ≅ X^{n−1}, the degree-n part of C′ = L (`bll-2013` Example 2.24, pp. 43–44).

**Every species.** *Independently proved.* Each S_n-orbit of F[n], with representative s and stabiliser H = Stab(s), is isomorphic to X^n/H by fH ↦ F[f](s) (well defined since F[fh](s) = F[f](s) for h ∈ H; injective since F[f](s) = F[f′](s) forces f⁻¹f′ ∈ H; onto the transport-orbit of s on U; natural because transport acts on the left). The orbits of a finite S_n-set and the conjugacy classes of their stabilisers are determined by the S_n-set, so F ≅ Σ_n Σ_{orbits} X^n/Stab(s), with the multiset of classes [Stab(s)] in each degree an isomorphism invariant that determines F. Hence F′ ≅ Σ_n Σ_{orbits} Σ_{O} X^{n−1}/K_O, computed orbit by orbit.

**Higher derivatives.** *Independently proved, by the same argument with tuples.* F^{(k)}[U] = F[U + {∗₁, …, ∗_k}] with every ∗_j fixed, so it restricts S_n to the pointwise stabiliser of k points. The summands of (X^n/H)^{(k)} correspond to the H-orbits on injections [k] → [n], each contributing X^{n−k}/(pointwise stabiliser of the image, transported to S_{n−k}).

*Computational evidence.* The orbit decomposition by brute force against the formula, and the explicit φ, ψ as mutually inverse natural maps, for every subgroup class of S_n, n ≤ 5 (1, 2, 4, 11, 19 classes); the orbit count for (X^n/H)^{(k)} against H-orbits on injections for n ≤ 5 and all k (witness §1–§2).

## 2. When are two derivatives isomorphic?

- **Criterion.** *Independently proved, from §1.* F′ ≅ G′ iff for each n ≥ 1 the multisets ⊎_{orbits of F[n]} D(Stab s) and ⊎_{orbits of G[n]} D(Stab s), of S_{n−1}-classes, are equal. This answers, at species level, the first unknown of `differentiation-and-forgetting` §7.
- **The cycle index of the derivative does not suffice.** *Independently proved.* Let A = X³ + 2E₃ and B = 2X·E₂ + C₃ (X·E₂ = X³/⟨(1 2)⟩, C₃ = X³/A₃). Their fixed-point counts on the identity, a transposition and a 3-cycle are (6, 0, 0) + 2(1, 1, 1) = (8, 2, 2) and 2(3, 1, 0) + (2, 0, 2) = (8, 2, 2), so Z_A = Z_B, while A ≇ B (their orbit classes differ). By §1, A ≅ (C₄ + 2E₄)′ (or (X⁴/V₄ + 2E₄)′) and B ≅ (2E₂(E₂) + X⁴/A₄)′, where E₂(E₂) ≅ X⁴/D₄ is the species of splittings into two pairs. So F = C₄ + 2E₄ and G = 2E₂(E₂) + X⁴/A₄ have ∂₁Z_F = Z_{F′} = Z_{G′} = ∂₁Z_G and F′ ≇ G′.
- **Sharpness.** *Independently proved.* In degrees 0, 1 and 2 the cycle index determines the species: an S₂-set with a fixed points of the trivial type and b regular orbits has fix(e) = a + 2b and fix(τ) = a. So degree 3 for F′ (degree 4 for F) is the first place where ∂₁Z_F = ∂₁Z_G and F′ ≇ G′ can occur, and it does.

*Computational evidence.* The equal fixed-point counts, the two antiderivatives through §1, and the degree-1 and degree-2 separation for multiplicities ≤ 3 (witness §3).

## 3. The Cartesian product does not descend to Z_F(y, x², x³, …)

*Independently proved.* (F × G)[U] = F[U] × G[U] with componentwise transport (`bll-2013` Def. 2.35, p. 51), so a pair is fixed by σ iff both components are: fix (F × G)[σ] = fix F[σ] · fix G[σ]. For X^n/H, fH is fixed by σ iff f⁻¹σf ∈ H. On S₄: C₄ has fix 6 at the identity, 2 at each of the 3 double transpositions and 2 at each of the 6 four-cycles, 0 elsewhere; X⁴/V₄ (V₄ the normal Klein group) has 6 at the identity and 6 at each double transposition. Both have fixed-point-free total 3·2 + 6·2 = 18 = 3·6, the equality behind `differentiation-and-forgetting` §4. Squaring, the fixed-point-free totals become 3·4 + 6·4 = 36 and 3·36 = 108, so

Z_{C₄×C₄}(y, x², …) = (36y⁴ + 36x⁴)/24 ≠ (36y⁴ + 108x⁴)/24 = Z_{(X⁴/V₄)×(X⁴/V₄)}(y, x², …).

The invariant that determines every derivative's type series is therefore not a congruence for the Cartesian product, as it is not for substitution (`differentiation-and-forgetting` §6). This answers the Cartesian part of the third unknown there; functorial composition remains *unknown*.

*Computational evidence.* Both invariants by brute force (witness §4).

## 4. Antiderivatives

**Theorem.** *Independently proved, from §1 and the orbit decomposition.* Let A be a species. The solutions Y of Y′ ≅ A with Y[∅] = ∅ correspond, up to isomorphism, to choices for each n ≥ 1 of a finite multiset of classes [H] of subgroups of S_n with Σ_{[H]} D(H) = (multiset of orbit classes of A[n − 1]). Degrees are independent. In particular a molecular A = X^d/K has a solution iff some transitive H ≤ S_{d+1} has point stabiliser conjugate, on the remaining d points, to K (a *transitive extension* of K, in permutation-group terms), and its solutions are exactly the X^{d+1}/H for such H, up to conjugacy.

Argument: each molecular component X^n/H of Y contributes D(H), which has one term per H-orbit and is never empty; so a molecular A forces Y molecular and H transitive. Conversely each listed choice gives a solution by §1.

- **Degrees 0 to 3: everything integrates.** *Independently proved.* 1 = X′; X = E₂′; E₂ = E₃′; X² = C₃′; E₃ = E₄′; C₃ = (X⁴/A₄)′; X·E₂ = (E₂(E₂))′, since a point stabiliser of D₄ acting on four points is generated by a single reflection, a transposition of the other three; X³ = C₄′ = (X⁴/V₄)′, the two regular groups of degree 4. Hence every species concentrated in degrees ≤ 3 has an antiderivative, a sum of these.
- **Degree 4: five integrate, six do not.** *Computational evidence, exhaustive over all 19 subgroup classes of S₅ (witness §5).* The transitive groups of degree 5 are C₅, D₅, F₂₀, A₅, S₅ with point stabilisers 1, ⟨(1 2)(3 4)⟩, C₄, A₄, S₄, so X⁴, X⁴/⟨(1 2)(3 4)⟩, C₄, X⁴/A₄ and E₄ each have exactly one molecular antiderivative. X·C₃, X·E₃, X²·E₂, E₂·E₂, E₂(E₂) and X⁴/V₄ have none; moreover, for each of these six, no subgroup of S₅ has D(H) supported on that one class, so no multiple m·A (m ≥ 1) has an antiderivative.
- **The case X·E₃, by hand.** *Independently proved.* Suppose H ≤ S₅ has every point stabiliser of type S₃ × 1 on the other four points (orbit sizes 3 and 1). If H is transitive, |H| = 5·6 = 30 and H has index 4; acting on its cosets gives a homomorphism S₅ → S₄ whose kernel lies in H, is normal and has order at least 120/24 = 5, so it is A₅ or S₅ (the only nontrivial normal subgroups), of order > 30: a contradiction. If H is intransitive, for i in an H-orbit O the other H-orbits are unions of H_i-orbits on [5] ∖ {i}, so 5 − |O| ∈ {1, 3, 4}, |O| ∈ {1, 2, 4}. A fixed point j has H_j = H with orbits of sizes 3 and 1 on the rest, giving an orbit of size 3, excluded; so no orbit has size 1, and orbit sizes in {2, 4} cannot sum to 5. Hence m·X·E₃ has no antiderivative for any m ≥ 1. This proves, and strengthens, the source-stated fact that Y′ = X·E₃(X), Y(0) = 0 has no species solution (`bll-2013` Remark 2.29, p. 46, stated there without proof).
- **Integrability is not closed under subtraction.** *Independently proved.* (X·E₄)′ = E₄ + X·E₃ (product rule; or §1 with H = S₄ × 1, whose orbits {1, 2, 3, 4} and {5} have stabilisers S₃ × 1 and S₄), while X·E₃ alone has no antiderivative.
- **Exercise 2.37, with completeness.** *Source-stated:* for m ≥ 1, Y′ = 3(m − 1)X², Y[∅] = ∅ has the m non-isomorphic solutions 3kC₃ + (m − 1 − k)X³, k = 0, …, m − 1 (`bll-2013` Exercise 2.37, p. 68). *Independently proved:* these are all the solutions. Y lies in degree 3, and among the subgroup classes of S₃ only H = 1 (D = 3·[1]) and A₃ (D = [1]) have D(H) free of terms other than X²; ⟨(1 2)⟩ contributes X² + E₂ and S₃ contributes E₂. So Y = aC₃ + bX³ with a + 3b = 3(m − 1), giving exactly the m listed solutions.

*Computational evidence.* Molecular antiderivative counts in degrees 0–4, the five-and-six split, the absence of integrable multiples, (X·E₄)′ and the Exercise 2.37 count for m ≤ 7 (witness §5–§6).

## 5. Reading

The derivative forgets exactly what restriction forgets: which of the H-equivalent hole positions was used. A representation that must support differentiation only needs the orbit classes D(H) of its molecular components; one that must support integration (solving Y′ = A) must also know which S_{n−1}-sets are restrictions of S_n-sets, and that is not determined by the cycle index (§2) nor by sums (§4). Antiderivatives exist by the existence of transitive extensions, a genuinely group-theoretic constraint invisible to series: Y′(x) = A(x) always has a power-series solution.

## 6. Open from here

- *Unknown.* A description of the submonoid of S_d-sets generated by the D(H), H ≤ S_{d+1}, for general d: which species have antiderivatives in every degree.
- *Unknown.* Which non-integrable A admit an integrable B with A + B integrable (X·E₃ does, with B = E₄, by §4); whether every species does.
- *Unknown.* Whether functorial composition descends to Z_F(y, x², …); and the coarsest invariant containing it that is a congruence for substitution and Cartesian product.
- *Lead, not admitted.* Transitive extensions and Mackey's formula belong to standard permutation-group and representation theory; their admitted counterparts in `bll-1998` §2.6 (molecular species) have not been read by this investigation.
