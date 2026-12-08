# Species powers F^(α): weighting components, Adams operations and their limits

- **id:** `species-powers`
- **kind:** law (a natural isomorphism, series identities with independent proofs, a corrected source statement, sharp defects and an obstruction to cancellation)
- **notation:** F = F_w an R-weighted species with F ≅ E(F^c) (F^c its connected part, F^c[∅] = ∅), c(s) the number of connected components of s; F^(α) the same species with weights w^(α)(s) = w(s)·α^{c(s)}; G_α the species G with every weight multiplied by α; X_α the singleton species of weight α; λ_n(α) = (1/n)Σ_{d|n} μ(n/d)α^d; ψ_k the Adams operation of bll-2013 Definition 3.9, ψ_k Z_{G_v} := Z_{G_{v^k}}(x_k, x_{2k}, x_{3k}, …) (each structure's weight raised to the k-th power, each index multiplied by k); Fix F[σ] the F-structures fixed by σ and |·|_w their inventory; z_σ = Π_k k^{σ_k}σ_k!.
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** The power F^(α) of bll-2013 Exercise 3.10 is the weighted species E(X_α)∘F^c = E((F^c)_α), by the identity on structures; through ψ_k and the necklace identity Σ_{k|n} kλ_k(α) = α^n this proves every series formula of Exercises 3.10 a–c, e and 3.12 b. Exercise 3.12 a is misprinted: λ_2(−1) = 1, not 0, and 3.12 b ii needs that value. The exponent α is a *line element* (ψ_k α = α^k), not a multiplicity: F^(α)·F^(β) and F^(α+β), and likewise F^(m) and F^m, have equal labelled series but different types and cycle indices for every unweighted F ≠ 1, the first difference being −αβ·t_d (respectively +C(m,2)·t_d) in degree 2d, where d is the least degree of a connected structure and t_d the number of its types. F^(−1)·F has cycle index ψ₂Z_F and labelled series 1: the labelled structures cancel completely, moving the least component type of odd multiplicity between the factors cancels naturally everything except the pairs whose components come in even multiplicities (so odd degrees cancel completely), and no natural bijection cancels that residue. The cycle index of the inner species does not determine a weighted substitution (X_{α+β} against X_α + X_β; X₂ against 2X). Lyndon words over A × B decompose bijectively into the pairs counted by λ_n(αβ) = Σ_{dk=n} λ_d(α^k)λ_k(β).
- **hypotheses:** species of structures with finite or summable weighted sets (bll-2013 Definitions 3.2, 3.6); weights in a ring R on whose weight variables ψ_k acts by raising to the k-th power (bll-2013 Definition 3.9, Remark 3.10); F[∅] a single structure of weight 1 (true for F = E(F^c)); "unweighted" means all weights 1. α, β are formal variables; a numerical value (α = −1, α = m) is substituted only after ψ_k has acted, which is what raising the structure weight α^{c(s)} to the k-th power does.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9): Definitions 3.2–3.6 (pp. 76–77), Definition 3.8 (p. 78), Table 3.1, Definition 3.9 and Remark 3.10 (p. 79), Proposition 3.11 and Example 3.12 (p. 80), Exercise 3.7 (pp. 96–97), Exercises 3.10 (pp. 100–101), 3.11 (p. 101), 3.12 (p. 102), read in extracted text; p. 102 also read as a page image (PDF leaf 106). `bll-1998` was not read.
- **dependencies:** none among the library records; the operations used (sum, product, substitution, weighted cycle index) are those of bll-2013 §3.1. Evidence: [witness](../../research/enrichment-and-transport/species-powers/witness.py) (99 finite checks), [log](../../research/enrichment-and-transport/species-powers/log.md).

## 1. The power is a substitution into weighted sets

*Source-stated (bll-2013 Exercise 3.10 c, p. 100):* for F_w = E(F^c_w) and a formal variable α, F_{w^(α)} gives each structure s the weight w(s)·α^{c(s)}; the exercise asks for F_{w^(α)}(x) = F_w(x)^α, F̃_{w^(α)}(x) = Π_{k≥1} F̃_{w^k}(x^k)^{λ_k(α)} and Z_{F_{w^(α)}} = Π_{k≥1} Z_{F_{w^k}}(x_k, x_{2k}, …)^{λ_k(α)}.

**Proposition 1 (independently proved).** The identity on structures is a natural isomorphism of weighted species

F^(α) ≅ E((F^c)_α) ≅ E(X_α)∘F^c.

*Proof.* Let θ_U : F[U] → Σ_{π partition of U} Π_{B∈π} F^c[B] be the natural bijection expressing F ≅ E(F^c) (each structure is the assembly of its components); it is weight-preserving for the multiplicative weights of Table 3.1 (p. 79), w(s) = Π_B w(s_B). In E((F^c)_α) the same assembly weighs Π_B α·w(s_B) = α^{|π|}w(s) = α^{c(s)}w(s), and in E(X_α)∘F^c the E(X_α)-structure on the set of blocks contributes α^{|π|}, the rest as before. So θ_U preserves weights in both cases. Transport is the transport of F in all three, so naturality is that of θ, and θ_U is bijective with inverse "assemble the components". Empty set: one structure (the empty assembly), weight α⁰ = 1 on all sides. ∎

**Corollary 2 (independently proved from Proposition 3.11 e′, which is source-stated with its proof deferred by the source to [22], Ch. 4, not read here).** Z_{E(X_α)} = Σ_n α^n Z_{E_n} = exp(Σ_k α^k x_k / k), so

Z_{F^(α)} = exp(Σ_{k≥1} (α^k / k) ψ_k Z_{F^c}),  in particular  Z_F = exp(Σ_k (1/k) ψ_k Z_{F^c})  (α = 1; Exercise 3.10 a iii).

The formula is the definition of plethysm (Definition 3.9) applied to E(X_α)∘F^c: the coefficients α^k of Z_{E(X_α)} are coefficients of the outer series and are not raised further.

**Theorem 3 (independently proved).** The three formulas of Exercise 3.10 c hold, and so do Exercise 3.10 b ii–iii and 3.10 e.

*Proof.* ψ_k is a continuous ring endomorphism of the series ring (it raises structure weights, which are multiplied in products, and multiplies indices), it fixes rational constants, and ψ_jψ_k = ψ_{jk}. Hence ψ_k commutes with exp and log. (a) *Exercise 3.10 b iii.* Apply Σ_m (μ(m)/m)ψ_m to log Z_F = Σ_k (1/k)ψ_k Z_{F^c}: the right side becomes Σ_n (1/n)ψ_n Z_{F^c}·Σ_{m|n} μ(m) = Z_{F^c}. (b) *Exercise 3.10 c iii.* With λ_k(α) an ordinary coefficient,

Π_k (ψ_k Z_F)^{λ_k(α)} = exp(Σ_k λ_k(α) ψ_k log Z_F) = exp(Σ_k λ_k(α) Σ_j (1/j) ψ_{kj} Z_{F^c}) = exp(Σ_n (ψ_n Z_{F^c}/n)·Σ_{k|n} kλ_k(α)),

and Σ_{k|n} kλ_k(α) = α^n is Möbius inversion of nλ_n(α) = Σ_{d|n} μ(n/d)α^d. By Corollary 2 this is Z_{F^(α)}. (c) *c ii and c i.* Specialise x_i ↦ x^i (Definition 3.8 b) and x₁ ↦ x, x_i ↦ 0 for i ≥ 2: ψ_k Z_F then becomes F̃_{w^k}(x^k), respectively the constant 1 for k ≥ 2, leaving F(x)^{λ₁(α)} = F(x)^α. (d) *Exercise 3.10 e.* (F_{w^(α)})^(β) weighs s by w(s)α^{c(s)}β^{c(s)}, so it is F_{w^(αβ)}, by the identity map. Applying (b) to F_{w^(α)}, whose k-th Adams twist has weights w^k α^{kc}, gives e iii and, by specialisation, e i–ii. (e) *b ii*: specialise (a). ∎

*Computational evidence.* Direct fixed-point inventories against both sides of Corollary 2, Theorem 3 (b) and (a), and the labelled series, for E, S, Par, simple graphs, involutions (degrees ≤ 5) and endofunctions (≤ 4) (witness §1).

The weighted permutations S_w of Example 3.12 (p. 80) are S^(α) = E(C_α); there the source writes the type series with ν_k(α) = (1/k)Σ_{d|k} φ(d)α^{k/d}. Theorem 3 with Z_S = Π_k (1 − x_k)^{−1} gives Π_k Π_j (1 − x_{jk})^{−λ_k(α)} = Π_n (1 − x_n)^{−Σ_{k|n} λ_k(α)}, which is (3.5 c) exactly when ν_n = Σ_{d|n} λ_d, the identity asked in Exercise 3.11 a (*independently proved* in this direction: both sides are (1/n)Σ_{d|n} φ(d)α^{n/d} after Σ_{k|n} Σ_{e|k} μ(k/e)α^e/k is regrouped by e, using Σ_{m | n/e} μ(m)/m = φ(n/e)/(n/e)).

## 2. Exercise 3.12 a is misprinted

*Source-stated (bll-2013 Exercise 3.12 a, p. 102; read as a page image):* λ_n(−1) = −1 for n = 1 and 0 otherwise, with the hint that −λ_n(−1) is multiplicative.

**Proposition 4 (independently proved).** λ₁(−1) = −1, λ₂(−1) = 1 and λ_n(−1) = 0 for every n ≥ 3. The printed statement fails exactly at n = 2; the hint remains true.

*Proof.* Write n = 2^e m with m odd and use (−1)^d = 1 − 2[d odd]. Σ_{d|n} μ(n/d) = [n = 1], and the odd divisors d of n are the divisors of m, for which μ(n/d) = μ(2^e)μ(m/d) (coprime factors), so Σ_{d|n, d odd} μ(n/d) = μ(2^e)[m = 1]. Hence nλ_n(−1) = [n = 1] − 2μ(2^e)[m = 1]: −1 for n = 1, 2 for n = 2, 0 for n = 2^e with e ≥ 2 and 0 for every n with an odd factor m > 1. The function n ↦ −λ_n(−1), with values 1, −1, 0, 0, …, is multiplicative: it vanishes off {1, 2}, and f(2)f(m) = 0 = f(2m) for odd m > 1. ∎

Exercise 3.12 b ii–iii as printed, F̃_{w^(−1)}(x) = F̃_{w²}(x²)/F̃_w(x) and Z_{F^(−1)} = Z_{F_{w²}}(x₂, x₄, …)/Z_{F_w}, are Theorem 3 with these corrected values (the factor k = 2 is the numerator); with the printed values the numerator would be 1. *Computational evidence:* the values for n ≤ 40, multiplicativity on coprime pairs with product ≤ 40, and 3.12 b iii for the six species of §1 (witness §2).

## 3. Line elements are not multiplicities

**Proposition 5 (independently proved).** For unweighted F with F^c ≠ 0, let d be the least degree with F^c[d] ≠ ∅ and t_d the number of isomorphism types of F^c-structures on d points.

(a) F^(α)·F^(β) ≅ E((F^c)_α + (F^c)_β): structures are F-structures u with a colouring κ of their components by {α, β}, weighted w(u)α^{#κ⁻¹(α)}β^{#κ⁻¹(β)}. Forgetting κ is a natural surjection onto F^(α+β) whose fibres have inventory (α + β)^{c(u)}·w(u) = w^(α+β)(u). Hence the labelled series agree (Exercise 3.10 d, first part).

(b) For σ ∈ S_U, |Fix (F^(α)F^(β))[σ]| = Σ_{u ∈ Fix F[σ]} w(u)·Π_{O} (α^{|O|} + β^{|O|}), the product over the σ-orbits O on the components of u, while |Fix F^(α+β)[σ]| = Σ_u w(u)·Π_O (α + β)^{|O|}. They agree for σ = id, and differ whenever some fixed u has a component orbit of size ≥ 2.

(c) The type series satisfy log(F̃^(α)F̃^(β)/F̃^(α+β)) = Σ_{k≥2} ((α^k + β^k − (α + β)^k)/k)·F̃^c(x^k), whose lowest term is −αβ·t_d·x^{2d}. So F̃^(α)F̃^(β) − F̃^(α+β) = −αβ·t_d·x^{2d} + (higher terms): the two weighted species are never isomorphic when F ≠ 1, and the defect first appears in degree 2d.

(d) For an integer m ≥ 1, F^m ≅ E(m·F^c) (components coloured by m colours, each of weight 1), while F^(m) = E((F^c)_m). Their labelled series are both F(x)^m; their type series differ first in degree 2d, by +C(m, 2)·t_d (log-ratio Σ_{k≥2} ((m^k − m)/k)F̃^c(x^k)).

*Proof.* (a) As in Proposition 1, a pair (s, t) of F-structures on complementary sets is an assembly of components each labelled by the factor it came from; this is natural and bijective. The fibre over u is the 2^{c(u)} colourings, of total weight w(u)(α + β)^{c(u)}. (b) σ fixes (u, κ) iff it fixes u and κ is constant on σ-orbits of components; a constant orbit O contributes α^{|O|} or β^{|O|} times the weights of its components. (c) By Corollary 2 both type series are exp of Σ_k (coefficient_k/k)F̃^c(x^k) with coefficients α^k + β^k, respectively (α + β)^k, because ψ_k specialises to F̃^c(x^k) for unweighted F^c. The k = 1 terms cancel; the k = 2 term is −αβ F̃^c(x²), of lowest degree 2d with coefficient −αβt_d; terms with k ≥ 3 start in degree 3d > 2d. Exponentiating, the ratio is 1 − αβt_d x^{2d} + …, and F̃^(α+β) has constant term 1. (d) Identical, with E(m·F^c) having coefficients m in place of α^k + β^k. ∎

The cycle-index content of Exercise 3.10 d (Z_{F^(α+β)} ≠ Z_{F^(α)}Z_{F^(β)}) is (b) with an explicit defect; it is *source-stated* that λ_n(α + β) ≠ λ_n(α) + λ_n(β) for n ≥ 2 is the reason (hint, p. 101), and (c) makes the first failure exact. Smallest witness: F = E in degree 2, types α² + αβ + β² against (α + β)². For perfect matchings E(E₂), d = 2 and the first defect is in degree 4. *Computational evidence:* (a)–(c) for the six species of §1 and for E(E₂), the latter through degree 5; (b) also by enumerating pairs (S, s, t) directly for E (degrees ≤ 5), S and Par (≤ 4); (d) for m = 2 (witness §3, §8).

## 4. F^(−1)·F: complete labelled cancellation without natural cancellation

**Theorem 6 (independently proved).** Let F = E(F^c) be unweighted with F^c ≠ 0, and d, t_d as in §3. Write F^(−1)·F = P − N, where P and N are the genuine species of pairs (s, t) of F-structures on complementary sets with c(s) even, respectively odd (transport preserves c(s), so both are species).

(a) |Fix (P − N)[σ]| = Σ 2^{#orbits(u)} over the u ∈ Fix F[σ] all of whose σ-orbits of components have even size; in particular Z_{F^(−1)·F} = ψ₂Z_F = Z_F(x₂, x₄, x₆, …), which re-proves Exercise 3.12 b iii without the values of λ_n(−1).

(b) (F^(−1)·F)(x) = 1: |P[n]| = |N[n]| for all n ≥ 1 (Exercise 3.12 b i).

(c) *Natural cancellation.* Fix once and for all a total order on the isomorphism types of F^c-structures. For a pair (s, t) with union u, if some type occurs an odd number of times among the components of u, move every component of the least such type to the other factor. This flip ι is a natural involution and reverses the sign. Its fixed points form the residue R = R⁺ − R⁻: the pairs whose union has every component type with even multiplicity. Hence P − N and R⁺ − R⁻ differ by naturally isomorphic species, Z_{R⁺} − Z_{R⁻} = ψ₂Z_F, and R is empty in odd degrees, so P_n ≅ N_n naturally for every odd n.

(d) *No further natural cancellation.* For every n with F[n] ≠ ∅ there is no natural (S_{2n}-equivariant) bijection R⁺[2n] → R⁻[2n], nor P[2n] → N[2n]. In particular no natural sign-reversing involution accounts for (b) in degree 2d, although the labelled counts cancel completely there.

*Proof.* (a) By Proposition 5 (a)–(b) with β = 1 and α = −1 substituted after ψ_k has acted, a σ-fixed u contributes Π_O ((−1)^{|O|} + 1), which is 2^{#orbits} if every orbit is even and 0 otherwise. For the cycle index: E(X_{−1} + X) has Z = exp(Σ_k ((−1)^k + 1)x_k/k) = exp(Σ_j x_{2j}/j) = ψ₂Z_E, and F^(−1)·F ≅ E(X_{−1} + X)∘F^c by Proposition 5 (a); since ψ₂ fixes the rational coefficients of Z_E and ψ₂(ψ_k Z_{F^c}) = ψ_{2k}Z_{F^c}, (ψ₂Z_E)∘Z_{F^c} = ψ₂(Z_E∘Z_{F^c}) = ψ₂Z_F. (b) Set x₁ = x, x_i = 0 (i ≥ 2): ψ₂Z_F becomes its constant term 1. (c) Transport along σ maps components to components of the same type and does not change u's type multiplicities, so the least odd type class is carried to the least odd type class of the transported pair: ι commutes with transport. ι does not change u, hence chooses the same class again, so ι∘ι = id. It moves an odd number of components, changing (−1)^{c(s)}. Its fixed points are by definition R. A natural involution exchanging the signed parts outside R is a natural isomorphism between them, so their cycle indices cancel and Z_{R⁺} − Z_{R⁻} = Z_P − Z_N = ψ₂Z_F by (a). If n = Σ_τ m_τ|τ| (m_τ the multiplicity, |τ| the size of type τ) is odd, some m_τ is odd, so R[n] = ∅. (d) A natural bijection in degree 2n would give equal cycle indices, i.e. a zero degree-2n part of ψ₂Z_F; that part is ψ₂Z_{F_n}, nonzero when F[n] ≠ ∅ (its identity coefficient is |F[n]|/n!), and ψ₂ is injective. ∎

For F = E in degree 2, P = {(∅, [2]), ([2], ∅)} is fixed pointwise by the transposition and N = {({1}, {2}), ({2}, {1})} is swapped by it, so no S₂-equivariant bijection exists (witness §4b); here R is everything, both components being singletons. The simpler exchange (s, t) ↦ (t, s) is also natural, and reverses the sign exactly when u has an odd number of components; ι refines it. No genuine species has cycle index ψ₂Z_F either: its labelled counts would all vanish in degrees ≥ 1, which forces the empty species. On types: isomorphic components of an assembly are exchanged by its automorphisms, so the types of pairs with a given doubled union u are fixed by the number i_τ ∈ {0, …, m_τ} of s-components of each type τ, with signed count Π_τ Σ_{i=0}^{m_τ} (−1)^i = 1. The signed type series of R is therefore F̃(x²): the unlabelled residue is F-types on half the points (*independently proved*, consistent with specialising (c)).

*Computational evidence.* (a), (b) and the degree-2 term for the six species of §1 (witness §4); ι natural on generators of S_n, involutive, sign-reversing, residue exactly the even-multiplicity pairs, empty in odd degrees (degrees ≤ 5, graphs and endofunctions ≤ 4), and Z_{R⁺} − Z_{R⁻} = ψ₂Z_F (degrees ≤ 4) (witness §9).

*Exercise 3.12 c (source-stated: Z_{S_(−1)} = (1 − x₁)(1 − x₃)(1 − x₅)⋯; independently derived from 3.12 b iii with Z_S = Π_k (1 − x_k)^{−1}).* Since S-structures fixed by σ are the permutations commuting with σ, comparing coefficients gives, for every σ ∈ S_n,

Σ_{π ∈ C(σ)} (−1)^{cyc(π)} = (−1)^{cyc(σ)}·Π(cycle lengths of σ) if the cycle lengths of σ are odd and pairwise distinct, and 0 otherwise.

*Computational evidence:* for every σ ∈ S_n, n ≤ 7 (witness §5). Specialising, S̃_(−1)(x) = Π_{k odd}(1 − x^k): the signed count of partitions of n by number of parts is (−1)^n times the number of partitions of n into distinct odd parts.

## 5. Lyndon words over a product alphabet

*Source-stated (bll-2013 Exercise 3.10 e, f, p. 101):* (3.16) λ_n(αβ) = Σ_{dk=n} λ_d(α^k)λ_k(β); for α = |A|, λ_n(α) is the number of Lyndon words of length n over A, and (3.16) is to be interpreted on Lyndon words.

**Proposition 7 (independently proved).** For finite alphabets A, B there is a bijection between Lyndon words of length n over A × B and pairs (r, b), where r is a Lyndon word over B of length k | n and b is a Lyndon word of length n/k over the alphabet A^k (ordered lexicographically).

*Construction.* Lyndon words of length n are the representatives of primitive necklaces (aperiodic rotation classes). Given a primitive necklace of pairs, its B-projection is a necklace of length n with primitive root of length k; let r be the Lyndon representative of that root. Rotate the word so that its B-projection is r^{n/k}: the rotations doing so differ by multiples of k. Cut the A-projection into n/k blocks of length k, read as letters of A^k; the block word is defined up to rotation, and b is the Lyndon representative of its class. *Inverse.* From (r, b) form the word whose position (i − 1)k + j carries (b_i[j], r[j]) and take the Lyndon representative of its necklace. *Verification.* The built word is primitive: a rotation fixing it fixes the B-part r^{n/k}, so it is a multiple of k because r is primitive, and then it rotates the block word, so it is trivial because b is primitive. Forward after inverse recovers r as the Lyndon root of the B-projection and b as the class of the blocks; inverse after forward rebuilds a rotation of the original word. The block word is primitive because a block rotation fixing it would fix the whole word. ∎ Counting both sides gives (3.16) for α = |A|, β = |B|, hence as a polynomial identity. *Computational evidence:* the map is injective onto pairs with the right count for (|A|, |B|) ∈ {(2, 2), (2, 3), (3, 2)} and n ≤ 6 (≤ 5 for six letters); (3.16) as polynomials for n ≤ 12; the necklace identity for n ≤ 24 (witness §6).

## 6. Weighted substitution needs the Adams tower

*Source-stated (Definition 3.9, p. 79):* in Z_{F_w}∘Z_{G_v} the k-th argument is Z_{G_{v^k}}(x_k, x_{2k}, …), the weight of each structure raised to the k-th power. *Remark 3.10 (p. 79):* when the weights are monomials, this is g(α^k, β^k, …; x_k, x_{2k}, …).

**Proposition 8 (independently proved).** The series Z_{G_v} does not determine Z_{F∘G_v}, nor even its type series; Proposition 3.11 e′ is a statement about the family (Z_{G_{v^k}})_{k≥1}. Remark 3.10's rule is valid for monomial weights with coefficient 1, and can fail otherwise.

*Witnesses.* (i) X_{α+β} (one structure of weight α + β) and X_α + X_β both have cycle index (α + β)x₁. Then E(X_{α+β}) has one type in degree 2, of weight (α + β)², while E(X_α + X_β) has three, of total weight α² + αβ + β². (ii) X₂ (one structure of weight 2) and 2X both have cycle index 2x₁; E(X₂) has type inventory 2^n in degree n and E(2X) has n + 1. In both pairs the labelled series agree. Applying Remark 3.10's rule to the series 2x₁ would give ψ_k = 2x_k, correct for 2X and wrong for X₂ (where Definition 3.9 gives 2^k x_k). *Computational evidence:* witness §7 (degrees ≤ 5).

The same distinction underlies §3: F^(α) = E(X_α)∘F^c substitutes a *line* (ψ_k α = α^k), F^α = E(α·F^c) for an integer α a *multiplicity* (ψ_k α = α); and the substitution α = −1 in Theorem 3 is legitimate because it is made after ψ_k, as Definition 3.9 prescribes for the weight (−1)^{c(s)}.

## 7. Open from here

- *Unknown.* A molecular (Burnside-ring) description of R⁺ − R⁻ in each even degree, and whether it depends on the chosen order of types (its cycle index does not); whether a different natural partial cancellation can leave a smaller residue than ι.
- *Examined elsewhere.* Exercise 3.7 b–g (coloured cycles, asymmetric coloured permutations, the inventory (1 − p₂x²)/(1 − p₁x)), Exercise 3.11 b (cyclotomic identities) and Exercise 3.12 d are treated in [coloured-cycles-lyndon](coloured-cycles-lyndon.md) (2026-12-08).
- *Not examined.* Weighted F with weights whose squared type inventory can vanish, where §3 (c)'s first defect may move to a higher degree.
