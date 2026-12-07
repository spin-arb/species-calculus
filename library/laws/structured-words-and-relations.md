# Structured words, structured relations and pure complexes

- **id:** `structured-words-and-relations`
- **kind:** law (fixed-point formulas with complete arguments, closed series, a natural factorisation, a corrected exercise, a separation result)
- **notation:** For a species F, F_m is its restriction to cardinality m, so F[m] is a finite S_m-set. Φ[m, V] is the set of maps [m] → V. F^<m>[V] = (F[m] × Φ[m, V])/S_m with β·(s, ϕ) = (F[β]s, ϕ∘β⁻¹), and σ ∈ S(V) acts on orbits by [s, ϕ] ↦ [s, σ∘ϕ]. For a permutation σ, σ_i is its number of i-cycles and f_k = fix σ^k = Σ_{d|k} dσ_d. F □ G is functorial composition, (F □ G)[U] = F[G[U]] (`bll-2013` Definition 2.40, p. 55). ℘ is the species of subsets, ℘^[k] that of k-subsets, Π_k the species of set partitions into exactly k blocks. [i₁, …, i_m] is the least common multiple. T_c(x) = Σ_k S(c, k)x^k is the Touchard polynomial (S the Stirling numbers of the second kind).
- **standing:** mixed, marked on each assertion. §§1–5 have had one second reader (research/structural-operations/structured-words-and-complexes/log.md, 7 December 2026: each argument read step by step against the page images of pp. 72–73, no error found, witness re-run green). Two further derivations, made concurrently and independently of this record (research/structural-operations/functorial-words-and-complexes/ and research/structural-operations/structured-words-and-complexes/), agree with it on every verdict. §7, folded in from those two derivations, has had no second reader.
- **statement:** (1) **Words.** fix F^<m>[σ] = Z_{F_m}(f₁, f₂, …) (Exercise 2.58 a), by a twisted Burnside count. Hence F^<m>(x) = e^x·(1/m!) Σ_β fix F[β]·T_{c(β)}(x) and F̃^<m>(x) = (1 − x)⁻¹ Σ_{k=0}^{m} t_k x^k with t_k the number of S_m-orbits on F[m] × Π_k[m] (Exercise 2.58 b). (2) **Factorisation.** F^<m> ≅ E·F^<m>_surj naturally, where F^<m>_surj takes only surjective ϕ, and the degree-m part of F^<m>_surj is F_m itself. So F^<m> ≅ G^<m> iff F_m ≅ G_m, although the cycle index of F^<m> sees only Z_{F_m}: for A = X³ + 2E₃ and B = 2X·E₂ + C₃, Z_A = Z_B and Z_{A^<3>} = Z_{B^<3>}, but A^<3> ≇ B^<3>. (3) **Relations.** Both fixed-point formulas of Exercise 2.59 hold as printed. (4) **Pure complexes.** Exercise 2.57 a is false under its own definition of a complex (each vertex of U a simplex): there E·C^[m] ≅ ℘ □ ℘^[m+1], and C^[m] = ℘ □ ℘^[m+1] holds exactly when the vertex condition is dropped. Under that reading 2.57 b holds with P_m of total degree m + 1, but P_m is an integer-valued polynomial in ℚ[σ₁, σ₂, …], not in ℤ[σ₁, σ₂, …]. (5) **Complements (§7).** Z_{F^<m>} = Z_{F_m}(θ₁, θ₂, …) Z_E with commuting diagonal operators θ_k = Σ_{d|k} d x_d ∂/∂x_d; the coefficients of both series of F^<m> are Hall inner products of Z_{F_m} with fixed species of set partitions; P₁ = Σ_i (⌊i/2⌋σ_i + i C(σ_i, 2)) + Σ_{i<j} gcd(i, j)σ_iσ_j, the source's eq. (2.31) summed over k; P_m has infinitely many monomials; L^<m> ≅ (E^•)^{×m} and E^<2> ≅ ℘^[2] + ℘^[1], so ℘ □ E^<2> is the species of graphs with loops.
- **hypotheses:** species of structures (finite sets and bijections, F[U] finite); m ≥ 0. No hypothesis G(0) = 0 is needed: □ and F ↦ F^<m> are defined for all species.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9): Exercises 2.57, 2.58, 2.59 (pp. 72–73), image-checked from PDF leaves 76–77; Exercise 2.56 (p. 72) for the covering analogue; Definition 2.40 (p. 55) and Example 2.45 (p. 57) in extracted text; Definition 1.11 (p. 17) in extracted text; Example 2.47, eq. (2.31) (p. 58), image-checked from PDF leaf 62 (for §7). Reference [74] of Exercise 2.58 is not admitted and was not read. `bll-1998` has no freely available copy and was not read: whether it states any result below is *unknown*.
- **dependencies:** [functorial-composition](functorial-composition.md) (§2.6, the covering form E·Cov ≅ ℘ □ ℘₊ that §4 below parallels; its Theorem 2, ℘ □ G determined by Z_G); [cartesian-product](cartesian-product.md) (which treats §2.3.2, pp. 51–54, item by item; marks as a complete invariant of S_n-sets, the cycle index as their cyclic part); finite checks in [witness.py](../../research/structural-operations/structured-words-and-relations/witness.py) (20 572 checks, 0 failures, about 1 s; ranges stated per section); for §7, the independent witnesses [functorial-words-and-complexes/witness.py](../../research/structural-operations/functorial-words-and-complexes/witness.py) (47 450 checks) and [structured-words-and-complexes/witness.py](../../research/structural-operations/structured-words-and-complexes/witness.py) (2176 checks), each with 0 failures; the fold is logged in [structured-words-condensation/log.md](../../research/structural-operations/structured-words-condensation/log.md).

## 1. F-structured words: the fixed-point formula (Exercise 2.58 a)

*Source-stated.* The definition of F^<m> above, the examples L^<m> (words of length m), E^<m> (abelian words, that is multisets) and C^<m> (circular words), and the formula fix F^<m>[σ] = Z_{F_m}(fix σ, fix σ², …) to be proved (`bll-2013` Exercise 2.58, p. 73).

**Lemma 1.1 (twisted Burnside).** *Independently proved.* Let a finite group G act on a finite set Y and let σ be a permutation of Y commuting with every g ∈ G. Then σ permutes the G-orbits, and the number of orbits fixed by σ is (1/|G|)·Σ_{g∈G} |{y : gy = σy}|.

*Proof.* Count pairs (g, y) with gy = σy. If the orbit O of y is not fixed, σy ∉ O and y contributes nothing. If O is fixed, σy ∈ O, so {g : gy = σy} is a left coset of Stab(y) and has |Stab(y)| elements; summing over y ∈ O gives |O|·|Stab(y)| = |G|. So the sum is |G| times the number of fixed orbits. ∎

**Theorem 1.2.** *Independently proved.* For every species F, m ≥ 0, finite V and σ ∈ S(V), fix F^<m>[σ] = Z_{F_m}(f₁, f₂, f₃, …), f_k = fix σ^k.

*Proof.* Apply Lemma 1.1 with G = S_m acting on Y = F[m] × Φ[m, V] and σ acting by ϕ ↦ σ∘ϕ, which commutes with β. For β ∈ S_m, β·(s, ϕ) = σ·(s, ϕ) means F[β]s = s and ϕ∘β⁻¹ = σ∘ϕ, that is ϕ(β⁻¹(i)) = σ(ϕ(i)) for all i ∈ [m]. Along a cycle (i, β⁻¹i, β⁻²i, …) of length k this forces ϕ(β⁻ʲi) = σʲ(ϕ(i)) and σ^k(ϕ(i)) = ϕ(i), and any v = ϕ(i) ∈ Fix(σ^k) extends uniquely along the cycle. So the number of admissible ϕ is Π_k (f_k)^{β_k}, β_k the number of k-cycles of β, and the count is (1/m!) Σ_β fix F[β] Π_k f_k^{β_k} = Z_{F_m}(f₁, f₂, …). The case m = 0 reads fix F^<0>[σ] = |F[∅]|; the case V = ∅ gives 0 unless m = 0. ∎

*Computational evidence.* The formula against literal orbit enumeration for F ∈ {L, E, C, S, ℘, graphs}, 0 ≤ m ≤ 4 (graphs m ≤ 3), 0 ≤ |V| ≤ 4 (|V| ≤ 3 when m = 4), every σ (witness, ex258).

Examples. L^<m>: Z_{L_m} = x₁^m, fix = f₁^m. E^<m>: fix = h_m(f₁, f₂, …) = the number of σ-stable multisets of size m. C^<m>: fix = (1/m)Σ_{d|m} φ(d) f_d^{m/d}, the necklace count at σ = id.

## 2. The two series (Exercise 2.58 b)

**Labelled series.** *Independently proved.* At σ = id_[n], f_k = n for all k, so |F^<m>[n]| = Z_{F_m}(n, n, …) = (1/m!) Σ_β fix F[β]·n^{c(β)}, c(β) the number of cycles. With Σ_n n^c x^n/n! = e^x T_c(x),

  F^<m>(x) = e^x · (1/m!) Σ_{β∈S_m} fix F[β]·T_{c(β)}(x),

an exponential times a polynomial of degree ≤ m. Its coefficients are explained by §3: the polynomial is Σ_k |F^<m>_surj[k]| x^k/k!. For L this is Σ_n n^m x^n/n!; for E it gives C(n + m − 1, m).

**Type series.** *Independently proved.* Unlabelled F^<m>-structures on n points are the S_m × S_n-orbits on F[m] × [n]^[m]. Such an orbit is determined by the S_m-orbit of (s, the partition of [m] into the nonempty fibres of ϕ), with k = |im ϕ| ≤ n blocks: relabelling V can send any two maps with the same fibre partition to each other, and the n − k unused points carry no information. So the number of types on n points is Σ_{k ≤ n} t_k with t_k = |(F[m] × Π_k[m])/S_m| = (1/m!) Σ_β fix F[β]·fix Π_k[β], and

  F̃^<m>(x) = (1 − x)⁻¹ Σ_{k=0}^{m} t_k x^k,

a rational function whose numerator counts the F_m-structures equipped with a partition into k blocks, up to isomorphism. For L, t_k = S(m, k) (L is free, so every pair has trivial stabiliser); for E, t_k = p(m, k), the partitions of m into k parts, recovering the counts of words and of multisets up to renaming the alphabet.

*Computational evidence.* The labelled count and Σ_k t_k against Burnside over σ (all six species, ranges of §1) and against a direct S_m × S_n orbit enumeration that does not use Burnside (n, m ≤ 3) (witness, ex258).

## 3. The factorisation F^<m> = E·F^<m>_surj, and what F^<m> remembers

**Proposition 3.1.** *Independently proved.* Let F^<m>_surj[W] be the orbits (s, ϕ) with ϕ : [m] → W surjective. Then [s, ϕ] ↦ (im ϕ; [s, ϕ] ∈ F^<m>_surj[im ϕ]; V ∖ im ϕ) is a natural isomorphism F^<m> ≅ F^<m>_surj · E. The image is well defined on orbits because ϕ∘β⁻¹ has the same image; it is natural because σ∘ϕ has image σ(im ϕ); its inverse forgets the E-part. F^<m>_surj vanishes above degree m, and its degree-m part is naturally F_m: on |W| = m, a surjection is a bijection, and [s, ϕ] ↦ F[ϕ](s) ∈ F[W] is well defined (F[ϕ∘β⁻¹](F[β]s) = F[ϕ]s), bijective (each orbit has a unique representative with ϕ any fixed bijection) and natural.

*Computational evidence.* |F^<m>[n]| = Σ_k C(n, k)|F^<m>_surj[k]|, |F^<m>_surj[m]| = |F[m]|, and |F^<m>_surj[k]| = (k!/m!) Σ_β fix F[β]·S(c(β), k) for the six species, m ≤ 3, n ≤ 4 (witness, ex258_surjective).

**Theorem 3.2.** *Independently proved.* F^<m> ≅ G^<m> as species iff F_m ≅ G_m.

*Proof.* If F_m ≅ G_m by α, then [s, ϕ] ↦ [α(s), ϕ] is a natural isomorphism. Conversely suppose E·H ≅ E·H′ with H = F^<m>_surj, H′ = G^<m>_surj. In degree n, (E·H)_n is the S_n-set H_n + Σ_{k<n} (E·H)_{n,k}, where the second summand, the structures whose H-part lives on a k-subset, is determined up to isomorphism by H_k. By induction on n, H_k ≅ H′_k for k < n, so H_n + Q ≅ H′_n + Q′ with Q ≅ Q′; finite S_n-sets decompose uniquely into transitive orbits, so H_n ≅ H′_n. At n = m this is F_m ≅ G_m by Proposition 3.1. ∎

**Corollary 3.3 (the cycle index of F^<m> forgets).** *Independently proved.* By Theorem 1.2, Z_{F^<m>} depends only on Z_{F_m}. Take A = X³ + 2E₃ and B = 2X·E₂ + C₃, whose cycle indices agree ([derivative-as-restriction](derivative-as-restriction.md) §2). Then Z_{A^<3>} = Z_{B^<3>}, but A_3 ≇ B_3, so A^<3> ≇ B^<3> by Theorem 3.2. Concretely, on a 3-set V, A^<3>[V] contains two multisets {a, b, c} of distinct letters, each fixed by all of S(V), while B^<3>[V] (two copies of pairs (letter, 2-multiset), and the circular words of length 3) has no structure fixed by all of S(V): the full symmetric group distinguishes them.

*Computational evidence.* The tables of marks of A^<3> and B^<3> on n-sets agree at every subgroup for n = 2, differ only at S₃ (2 against 0) for n = 3, and differ only at the four subgroups of order 6 isomorphic to S₃ (5 against 3) among the 30 subgroups of S₄ for n = 4 (witness, ex_marks).

So the word construction is faithful on degree-m parts, and every loss of information in Exercise 2.58 is a loss of passing from F^<m> to its series, not from F_m to F^<m>.

## 4. Pure m-complexes (Exercise 2.57)

*Source-stated.* A simplicial complex on U is a collection of subsets containing every singleton {u}, u ∈ U, and closed under nonempty subsets; a pure m-complex is one whose maximal simplices all have dimension m; the exercise asks to show (a) C^[m] = ℘ □ ℘^[m+1] and (b) fix C^[m][σ] = 2^{P_m(σ₁, σ₂, …)} with P_m ∈ ℤ[σ₁, σ₂, …] of total degree m + 1 (`bll-2013` Exercise 2.57, pp. 72–73, image-checked).

**Refutation of (a) as stated.** *Independently proved.* A pure m-complex is determined by its set 𝒮 of maximal simplices, a set of (m + 1)-subsets; the vertex condition says ∪𝒮 = U. A ℘ □ ℘^[m+1]-structure is an arbitrary set of (m + 1)-subsets. Smallest counterexample: m = 0, |U| = 1, where C^[0][U] has one element and (℘ □ ℘^[1])[U] has two. In general C^[0] = E, while ℘ □ ℘^[1] ≅ ℘.

**The correct statements.** *Independently proved.* (i) 𝒮 ↦ (∪𝒮; 𝒮; U ∖ ∪𝒮) is a natural isomorphism ℘ □ ℘^[m+1] ≅ C^[m]·E, exactly as for coverings in Exercise 2.56 a ([functorial-composition](functorial-composition.md) §2.6); its inverse forgets the E-part, and naturality is that σ commutes with unions. Taking cardinalities, Σ_j C(n, j)|C^[m][j]| = 2^{C(n, m+1)}. (ii) If a complex on U is allowed to have vertex set a subset of U (the vertex condition dropped), the same 𝒮 is a bijection and C^[m] = ℘ □ ℘^[m+1] holds as printed. *Computational evidence.* Enumeration for n ≤ 5, m ≤ 3 where C(n, m + 1) ≤ 10: for example C^[1] counts 1, 0, 1, 4, 41, 768 for n = 0, …, 5 (graphs without isolated vertices), against 2^{C(n,2)} (witness, ex257).

**Part (b).** *Independently proved.* fix (℘ □ G)[σ] = 2^{c}, c the number of cycles of the permutation G[σ] of G[U] (a σ-fixed set of G-structures is a union of cycles). For G = ℘^[k], k = m + 1, a k-subset T meets some distinct cycles c₁, …, c_r of σ in sizes a_j ≥ 1 with Σa_j = k, so r ≤ k. The number of σ-orbits of such T depends only on the pairs (|c_j|, a_j); the number of ways to choose the cycles is a product of binomials C(σ_i, ·). So the number of cycles is

  P_m(σ) = Σ over multisets {(i_j, a_j)} with Σa_j = m + 1 of [Π_i C(σ_i, r_i)·(r_i! / Π mult!)] · N(i, a),

with N(i, a) = (1/[i₁, …, i_r]) Σ_t Π_j |{a_j-subsets of ℤ/i_j invariant under +t}| a Burnside count. This is a polynomial of total degree m + 1 (the term r = m + 1, all i_j = 1, is C(σ₁, m + 1)). Its coefficients are rational: P_1(σ) restricted to σ = id_n equals C(n, 2), so the coefficient of σ₁² is 1/2, and since a polynomial is determined by its values on ℕ^∞, **P_m ∉ ℤ[σ₁, σ₂, …] for m ≥ 1**. It is integer-valued, and it lies in the ℤ-span of products of binomial coefficients C(σ_i, r). The printed "ℤ[σ₁, σ₂, …]" is therefore read as a slip for "integer-valued". At m = 0, P_0 = σ₁ + σ₂ + … ∈ ℤ[σ] does hold.

Under the literal reading, Möbius inversion of (i) over the Boolean lattice of σ-stable subsets W ⊆ U gives fix C^[m][σ] = Σ_W (−1)^{(cycles of σ off W)} 2^{P_m(σ|_W)}. *Computational evidence.* P_m against the cycle count of σ on (m + 1)-subsets for every σ ∈ S_n, n ≤ 6, m ≤ 3; the Möbius form against direct enumeration of pure complexes, n ≤ 4, m ≤ 2 (witness, ex257, ex257_literal).

## 5. Relations (Exercise 2.59)

*Source-stated.* Rel^[m] = ℘ □ L^<m>, Rel_F^[m] = ℘ □ F^<m>, and the two fixed-point formulas (a) fix Rel^[m][σ] = 2^{Σ_{i₁,…,i_m ≥ 1} i₁⋯i_m σ_{i₁}⋯σ_{i_m}/[i₁, …, i_m]} and (b) fix Rel_F^[m][σ] = 2^{(1/ω) Σ_{d|ω} φ(ω/d) Z_{F_m}(f_d, f_{2d}, …)}, ω the order of σ (`bll-2013` Exercise 2.59, p. 73, image-checked; "[i₁, …, i_m]" read as the least common multiple).

*Independently proved.* fix (℘ □ G)[σ] = 2^{c(G[σ])} as in §4. (a) L^<m>[U] = U^m; an m-tuple of σ-cycles of lengths i₁, …, i_m carries i₁⋯i_m tuples, permuted by σ in cycles of length [i₁, …, i_m]; summing over ordered tuples of cycles gives the exponent. (b) A permutation τ of a finite set whose order divides ω has (1/ω)Σ_{j=0}^{ω−1} fix τ^j cycles (Burnside for ⟨τ⟩ acting through ℤ/ω), and τ^j has the same fixed points as τ^{gcd(j, ω)}; grouping by d = gcd(j, ω) gives (1/ω)Σ_{d|ω} φ(ω/d) fix τ^d. With τ = F^<m>[σ], τ^d = F^<m>[σ^d] and Theorem 1.2 gives fix τ^d = Z_{F_m}(fix σ^d, fix σ^{2d}, …) = Z_{F_m}(f_d, f_{2d}, …). f_k = Σ_{d|k} dσ_d because a point is fixed by σ^k iff its cycle length divides k. Both formulas hold as printed; (a) is the case F = L of (b) by a different grouping.

*Computational evidence.* Both formulas against the cycle count of σ on the literal orbit set F^<m>[U] for the six species, 1 ≤ m ≤ 3, |U| ≤ 5 (≤ 4 for m = 3), every σ; f_k = Σ_{d|k} dσ_d for k ≤ 6; and "fixed subsets = 2^{cycles}" by enumerating stable subsets in small cases (witness, ex259).

## 6. Links and open items

- **Circular words and the derived Burrows–Wheeler lead.** C^<m> is the species of necklaces of length m over an alphabet, and S^<m> that of multisets of necklaces with total length m. |S^<2>[2]| = 6 ≠ 4 = |L^<2>[2]|, so the classical bijections between words and multisets of (primitive) necklaces are not instances of an isomorphism F^<m> ≅ G^<m>, which by Theorem 3.2 would need F_m ≅ G_m; they pass through primitivity, a property of the colouring, which F^<m> does not express. *Independently proved* (the count); whether a species-level form of those bijections exists in the admitted sources is *unknown*.
- Whether F ↦ F^<m> commutes with the other operations (for example (F·G)^<m> against Σ_{j+k=m} F^<j>·G^<k> twisted by shuffles) is not attempted here: *unknown*.
- `bll-1998` was not read; reference [74] was not read.

## 7. Complements from the concurrent derivations

Folded in from the logs of the two concurrent derivations named under **standing**. Each item carries its argument here, so the logs are provenance, not prerequisites.

**7.1 The cycle index of F^<m>.** *Independently proved.* Let θ_k = Σ_{d|k} d x_d ∂/∂x_d. On a monomial x^σ = Π_d x_d^{σ_d} it acts diagonally with eigenvalue Σ_{d|k} dσ_d = f_k(σ) = fix σ^k. So the θ_k commute and Z_{F_m}(θ₁, θ₂, …) is a well-defined operator on formal series. Since Z_E = Σ_n (1/n!) Σ_{σ ∈ S_n} x^σ, Theorem 1.2 gives

  Z_{F^<m>} = Σ_n (1/n!) Σ_σ Z_{F_m}(f₁(σ), f₂(σ), …) x^σ = Z_{F_m}(θ₁, θ₂, θ₃, …) Z_E.

At x₁ = x and x_k = 0 (k ≥ 2) every θ_k becomes x d/dx, and F^<m>(x) = Z_{F_m}(x d/dx, x d/dx, …) e^x; at x_k = x^k this gives the type series of §2.

**7.2 Both series as Hall inner products.** *Independently proved.* By Burnside's lemma the types of size m of a Cartesian product F × G number (1/m!) Σ_β fix F[β] fix G[β] = Σ_{λ ⊢ m} f_λ g_λ/z_λ = ⟨Z_{F_m}, Z_{G_m}⟩, the Hall inner product with ⟨p_λ, p_μ⟩ = z_λ δ_{λμ} (f_λ, g_λ the fixed-point counts at cycle type λ; [cartesian-product](cartesian-product.md) §3 reads × as the product of marks). An orbit [s, ϕ] with ϕ onto [k] is an S_m-orbit of pairs (s, (ϕ⁻¹(1), …, ϕ⁻¹(k))), an F-structure with an ordered partition into k nonempty blocks. So, with E₊^k the k-fold product,

  |F^<m>_surj[k]| = ⟨Z_{F_m}, Z_{(E₊^k)_m}⟩, F^<m>(x) = e^x Σ_{k ≤ m} ⟨Z_{F_m}, Z_{(E₊^k)_m}⟩ x^k/k!,

which is §2's Touchard form term by term (both count the S_m-orbits on F[m] × Surj([m], [k])), and t_k = ⟨Z_{F_m}, Z_{(E_k∘E₊)_m}⟩ in §2's type series. For F = L, |L^<m>_surj[k]| = k! S(m, k) and t_k = S(m, k); for F = E, t_k = p(m, k).

**7.3 P₁ in closed form, and the source's own formula.** *Independently proved.* A 2-subset lies in one cycle of σ of length i, where the rotations have ⌊i/2⌋ orbits on its 2-subsets (one per distance, the distance i/2 giving a single orbit of size i/2), or in two distinct cycles of lengths i, j, where Z/i × Z/j has gcd(i, j) orbits of size lcm(i, j). Choosing the cycles gives σ_i, C(σ_i, 2) or σ_iσ_j ways, so

  P₁ = Σ_i (⌊i/2⌋ σ_i + i C(σ_i, 2)) + Σ_{i<j} gcd(i, j) σ_i σ_j.

*Source-stated, and agreeing.* `bll-2013` eq. (2.31) (Example 2.47, p. 58) gives the number of k-cycles of ℘^[2][σ] as ½ Σ_{[i,j]=k} (i, j)σ_iσ_j + σ_{2k} − σ_k + ½(k mod 2)σ_k. Summed over k, both reduce to Σ_{i<j} gcd(i, j)σ_iσ_j + ½ Σ_i iσ_i² − ½ Σ_{i odd} σ_i. So P₁ is that formula condensed, and its coefficient ½ on σ₁² is the rationality noted in §4. *Computational evidence:* the closed form and the sum of (2.31) against orbit counts, for every cycle type with n ≤ 7 (structured-words-and-complexes witness).

**7.4 How far P_m is from a polynomial.** *Independently proved.* The single-cycle terms, the rotation orbits of a cycle of length i on its (m+1)-subsets times σ_i, are nonzero for every i ≥ m + 1. So P_m has infinitely many monomials for every m, including P₀ = Σ_i σ_i. It is a formal series of bounded total degree, finite at each σ, and lies in no polynomial ring in the σ_i in the strict sense; §4's "polynomial" and its m = 0 case are meant in that sense. Under the exercise's own vertex condition, §4's alternating formula gives fix C^[1][id₄] = 41, the graphs on four vertices without isolated vertices, which is not a power of 2.

**7.5 Words and multisets of length 2.** *Independently proved.* For F = L, [s, ϕ] ↦ ϕ ∘ s is well defined (β·(s, ϕ) gives (ϕ ∘ β⁻¹) ∘ (β ∘ s)), bijective (S_m acts freely and transitively on L[m], so each orbit has exactly one representative with s the identity order) and natural (σ ∘ ϕ ∘ s). So L^<m> ≅ (E^•)^{×m}, and Example 2.45's ℘ □ (E^•)^{×m} (p. 57) is Exercise 2.59's ℘ □ L^<m>. For F = E and m = 2, a 2-multiset on V is a 2-subset or a doubled letter, naturally, so E^<2> ≅ ℘^[2] + ℘^[1] and ℘ □ E^<2> ≅ ℘ □ (℘^[2] + ℘^[1]), the graphs with at most one loop at each vertex ([functorial-composition](functorial-composition.md) §2.1).

