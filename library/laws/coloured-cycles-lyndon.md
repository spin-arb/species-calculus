# Coloured cycles and Lyndon words: types, automorphisms, factorisation and the cyclotomic identities

- **id:** `coloured-cycles-lyndon`
- **kind:** law (weight-preserving bijections between isomorphism types and words, an automorphism-group formula for assemblies with its asymmetric part, series identities, two hypothesis findings and a non-isomorphism)
- **notation:** A = ℕ⁺ (or a finite alphabet [m] = {1, …, m}), letters ordered as integers, w(i) = t_i; A^n the words of length n, A* all words, ordered lexicographically (u < v if u is a proper prefix of v or at the first difference u's letter is smaller); w(a₁…a_n) = t_{a₁}⋯t_{a_n}; p_k = Σ_i t_i^k. The *rotation* by j of a word a₀…a_{n−1} is a_j…a_{n−1}a₀…a_{j−1}; the rotations are its *conjugates*; a *circular word* is a rotation class; C(n) the circular words of length n; a word is *primitive* if it is not u^r with r ≥ 2; a *Lyndon word* is a primitive word strictly smaller than its other conjugates (bll-2013's definition); L(n) the Lyndon words of length n. X_τ = X_{t₁} + X_{t₂} + ⋯ (singletons of colour i and weight t_i); C the cycles, S = E(C) the permutations; a *coloured cycle* is a C(X_τ)-structure, a *coloured permutation* an S(X_τ)-structure. F̄ denotes the asymmetric part of F (structures whose only automorphism is the identity), F̃ the type series, F(x) the labelled series. ψ_k raises each weight to the k-th power and multiplies indices (series variables) by k (bll-2013 Definition 3.9). μ Möbius, φ Euler, λ_k(α) = (1/k)Σ_{d|k} μ(k/d)α^d.
- **standing:** mixed, marked on each assertion. Exercise statements are source-stated; every proof below is written out here and independent of the works the source points to ([227], [280], [266], [250], [17], not admitted and not read). Every finite claim is also checked by exhaustive enumeration in which isomorphism types are computed as S_n-orbits from generators, independently of the circular-word reading (witness, 6 904 checks, 0 failures; each of its 24 check families was mutated once and detected the mutation). Nothing here has had a second reader.
- **statement:** Reading colours around a cycle is a weight-preserving bijection from isomorphism types of coloured cycles to circular words, under which the automorphism group of a type is the rotation stabiliser of its word; asymmetric types correspond to Lyndon words, k-symmetric types to words u^k with u Lyndon. Every word factors uniquely as a non-increasing product of Lyndon words; uniqueness has a three-line proof from the suffix characterisation of Lyndon words, and existence then follows by counting. For any species G with G(0) = 0, the automorphism group of an assembly of G-structures is Π (Aut b ≀ S_r) over its isomorphism classes of blocks, so the asymmetric assemblies are the injective assemblies of asymmetric blocks, with type series exp(Σ_k ((−1)^{k+1}/k) ψ_k F̃) where F = Ḡ. All formulas of bll-2013 Exercise 3.7 b–g hold, and p₂x²/(1 − p₁x) is realised by an explicit bijection. Two hypotheses are located: the type series of C(X_τ) determines Z_C only because there are infinitely many colours (with m colours, only through degree m); and E(C̄(X_τ)) and L(X_τ) have the same type series but are not isomorphic, so the Lyndon factorisation is a bijection of types, not of species. The cyclotomic identities of Exercise 3.11 b follow, (i) bijectively at α = m; the factors of (ii) are not cycle indices of species. In Exercise 3.12 d, E(X_y)^(−1) = E(X_{−y}), whose cycle index exp(Σ_k (−y)^k x_k/k) is the one Definition 3.9 gives and differs from 1/Z_{E(X_y)} from degree 2.
- **hypotheses:** finitely or summably weighted species (bll-2013 Definitions 3.2, 3.6); the alphabet ℕ⁺ in Exercise 3.7 b's deduction of Z_C (a finite alphabet of m letters suffices through degree m); G(0) = 0 for assemblies (bll-2013 Definition 3.9, Proposition 3.11 e, e′); weights raised to powers as in Definition 3.9, not by a ring endomorphism of the weight ring (§7).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9): (2.19), (2.20) (p. 40); Definition 3.8 (p. 78); Definition 3.9 and Remark 3.10 (p. 79); Proposition 3.11 (p. 80); Exercise 3.7 (pp. 96–97; p. 97 also read as a page image, PDF leaf 101); Exercises 3.10, 3.11 (pp. 100–101), 3.12 (p. 102). Read in text extracted from the pinned PDF; printed page = the running header. `bll-1998` was not read (no free copy).
- **dependencies:** [species-powers](species-powers.md) (Theorem 3: the series of F^(α); §6: weighted substitution needs the Adams tower; Exercise 3.7 a is used there only through λ_n(m)); [weighted-species-exercises](weighted-species-exercises.md) (inventories, Definition 3.9 conventions). Evidence: [witness](../../research/enrichment-and-transport/coloured-cycles-lyndon/witness.py), [output](../../research/enrichment-and-transport/coloured-cycles-lyndon/witness-output.txt), [mutations](../../research/enrichment-and-transport/coloured-cycles-lyndon/mutation-output.txt), [log](../../research/enrichment-and-transport/coloured-cycles-lyndon/log.md), [findings](../../research/enrichment-and-transport/coloured-cycles-lyndon/findings.tsv).

## 1. Words: rotation stabilisers, primitive roots, Lyndon words

**Lemma 1.1 (independently proved).** Let w ∈ A^n, n ≥ 1, and let R_w ⊆ ℤ/n be the rotations fixing w. R_w is a subgroup, so R_w = gℤ/n for a divisor g of n, and w = u^{n/g} with u = w's prefix of length g primitive. This u (the *primitive root*) is the only primitive word with w = u^r. Consequently w is primitive iff R_w = 0 iff its n conjugates are pairwise distinct, and each primitive circular word contains exactly one Lyndon word (its least element).

*Proof.* Rotations compose by adding indices, so the fixing ones form a subgroup, generated by its least positive element g, which divides n. Fixed by rotation by g, w has period g, so w = u^{n/g}. If u = v^s with s ≥ 2, rotation by |v| < g would fix w. If also w = v^r with v primitive, rotation by |v| fixes w, so g divides |v| and v = u^{|v|/g}, whence |v| = g by primitivity of v. The number of distinct conjugates is n/|R_w|, so it is n exactly when R_w is trivial; then the least of n distinct words is strictly smaller than the others. ∎

**Proposition 1.2 (Exercise 3.7 a; independently proved).** For n ≥ 1:
(i) |C(n)|_w = Σ_{d|n} |L(n/d)|_{w^d}; (ii) p₁^n = Σ_{d|n} (n/d)|L(n/d)|_{w^d}; (iii) |L(n)|_w = (1/n)Σ_{d|n} μ(d)p_d^{n/d}; (iv) |C(n)|_w = (1/n)Σ_{d|n} φ(d)p_d^{n/d}. Equivalently, with L(x) = Σ_n |L(n)|_w xⁿ,

Σ_{j≥1} (1/j)·ψ_j L(x) = log 1/(1 − p₁x),  L(x) = Σ_{m≥1} (μ(m)/m) log 1/(1 − p_m x^m).  (1.1)

*Proof.* By Lemma 1.1 a word of length n is u^d with u primitive of length n/d, determined by w; u has n/d conjugates, one of them Lyndon, and w(u^d) = w(u)^d. A circular word of length n is the class of ℓ^d for exactly one Lyndon ℓ: this is (i), and counting all n/d conjugates of u gives (ii). In generating-function form (ii) is the first identity of (1.1), because ψ_j L(x) = Σ_ℓ w(ℓ)^j x^{j|ℓ|} (L has coefficients that are sums of monomials with coefficient 1). Apply Σ_m (μ(m)/m)ψ_m and use ψ_mψ_j = ψ_{mj}, ψ_m p₁ = p_m and Σ_{m|N} μ(m) = [N = 1]: this gives the second identity of (1.1), whose coefficient of xⁿ is (iii). Then (i) and (iii) give |C(n)|_w = Σ_{d|n} (d/n)Σ_{e|n/d} μ(e)p_{de}^{n/(de)} = (1/n)Σ_{k|n} p_k^{n/k}Σ_{de=k} dμ(e), and Σ_{de=k} dμ(e) = φ(k): this is (iv). ∎ *(Computational evidence: (i)–(iv) as polynomials in t₁, …, t_m, for m ≤ 3 and n ≤ 6, m = 3 to n ≤ 5; witness §1.)*

**Lemma 1.3 (suffix characterisation; independently proved).** A nonempty word w is Lyndon iff w < v for every proper nonempty suffix v of w.

*Proof.* (⇒) Let w = uv with u, v nonempty and suppose v < w. If v is not a prefix of w, v and w differ at some position ≤ |v| with v smaller, so the conjugate vu < uv = w, contradicting the Lyndon property. If v is a prefix of w, write w = vz with |z| = |u|. The conjugates vu (rotation by |u|) and zv (rotation by |v|) differ from w (Lemma 1.1, w primitive), so w < vu and w < zv. From vz < vu with |z| = |u|: z < u. From uv < zv with |u| = |z|: u < z. Contradiction. (⇐) If w < v for every proper suffix v and w = uv, then w < v ≤ vu, since v is a prefix of vu; so w is strictly smaller than each other conjugate, and if w = u^r, r ≥ 2, the suffix u^{r−1} would be a proper prefix of w, smaller than w. ∎ *(Computational evidence: both characterisations agree on every word, m ≤ 2 and n ≤ 8, m = 3 and n ≤ 6; witness §3.)*

**Theorem 1.4 (Lyndon factorisation, Exercise 3.7 d; independently proved).** Every word μ ∈ A* is ℓ₁ℓ₂⋯ℓ_k for exactly one non-increasing sequence ℓ₁ ≥ ℓ₂ ≥ ⋯ ≥ ℓ_k of Lyndon words (k = 0 for the empty word). The first factor ℓ₁ is the longest Lyndon prefix of μ.

*Proof.* *Uniqueness.* Let ℓ₁⋯ℓ_k = ℓ′₁⋯ℓ′_r be two such factorisations. If |ℓ₁| = |ℓ′₁| the first factors agree and we induct. Otherwise say |ℓ₁| < |ℓ′₁|; then ℓ′₁ = ℓ₁⋯ℓ_{j−1}s with j ≥ 2 and s a nonempty prefix of ℓ_j. As a proper suffix of ℓ′₁, s > ℓ′₁ (Lemma 1.3). As a prefix of ℓ_j, s ≤ ℓ_j ≤ ℓ₁ ≤ ℓ′₁ (ℓ₁ is a prefix of ℓ′₁). So ℓ′₁ < s ≤ ℓ′₁, a contradiction. The same argument shows that no Lyndon prefix of μ is longer than ℓ₁. *Existence.* Over a finite alphabet, fix a length n and a weight monomial. Non-increasing sequences of Lyndon words are multisets of Lyndon words, with generating function Π_ℓ (1 − w(ℓ)x^{|ℓ|})^{−1} = exp(Σ_j (1/j)ψ_j L(x)), which is 1/(1 − p₁x) by (1.1). So, for each n and each weight, there are as many multisets of Lyndon words as there are words, and concatenation in non-increasing order maps the former injectively (uniqueness) into the latter. A finite injection between sets of equal size is onto. A word over ℕ⁺ uses finitely many letters and its factors use only those. ∎

*Computational evidence:* concatenation of non-increasing Lyndon sequences is a bijection onto A^n and "repeatedly take the longest Lyndon prefix" inverts it (m ≤ 2 and n ≤ 8, m = 3 and n ≤ 6; witness §3). The merging lemma usually used for existence (u < v Lyndon ⟹ uv Lyndon) is not used above; it is only checked (witness §3, family `merge`).

## 2. Coloured cycles (Exercise 3.7 b, c, e)

**Theorem 2.1 (independently proved).** Let (c, f) be a coloured cycle on U, |U| = n ≥ 1 (c a cyclic permutation, f : U → A). Reading f along c from any point, ω(c, f) = [f(u) f(cu) ⋯ f(c^{n−1}u)], is a weight-preserving bijection

{isomorphism types of C_n(X_τ)-structures} → C(n),

and Aut(c, f) ≅ R_{ω} (the rotation stabiliser of any representative word), cyclic of order n/(number of distinct conjugates).

*Proof.* Changing the starting point u to c^j u rotates the word by j, so ω is a circular word; a relabelling σ : U → V transports (c, f) to (σcσ⁻¹, fσ⁻¹), and reading from σu gives the same word, so ω is constant on isomorphism classes. *Injective:* if ω(c, f) = ω(c′, f′), choose u, u′ at which the two readings coincide as words; σ(c^j u) = c′^j u′ is a bijection with σcσ⁻¹ = c′ and f′σ = f, an isomorphism. *Surjective:* the word a₀…a_{n−1} is read from (i ↦ i + 1 mod n, i ↦ a_i) on ℤ/n. *Weight:* both weights are Π_{u∈U} t_{f(u)}. *Automorphisms:* σ with σcσ⁻¹ = c lies in the centraliser of the n-cycle c, which is ⟨c⟩; and c^j preserves f iff rotation by j fixes the word. ∎

**Corollary 2.2 (Exercise 3.7 b, c, e; independently proved from Theorem 2.1 and Proposition 1.2).**
(b) C̃(X_τ)(x) = Σ_{n≥1} (xⁿ/n)Σ_{d|n} φ(d)p_d^{n/d} = Σ_{m≥1} (φ(m)/m) log 1/(1 − p_m x^m).
(c) A coloured cycle is asymmetric iff its word is primitive (Theorem 2.1, Lemma 1.1), so types of C̄(X_τ) correspond to Lyndon words (the least representative), and C̄(X_τ)(x) = L(x) = Σ_{m≥1} (μ(m)/m) log 1/(1 − p_m x^m). The source writes this series without a tilde; for an asymmetric species the two series coincide, since each type of size n has n!/|Aut| = n! labellings.
(e) A coloured cycle has automorphism group of order exactly k iff its word is u^k with u primitive (Lemma 1.1), so the k-symmetric types of size nk correspond to L(n) with weight w^k, inventory |L(n)|_{w^k} = ψ_k|L(n)|_w. Their unlabelled assemblies have inventory Π_ℓ (1 − w(ℓ)^k x^{k|ℓ|})^{−1} = ψ_k(1/(1 − p₁x)) = 1/(1 − p_k x^k), by Theorem 1.4 and ψ_k p₁ = p_k.

The series identity in (b) is the coefficient computation Σ_m (φ(m)/m) Σ_j p_m^j x^{mj}/j = Σ_n (xⁿ/n) Σ_{m|n} φ(m) p_m^{n/m}, and likewise with μ in (c). *Computational evidence:* the bijection, weights, |Aut| = |R_ω| and asymmetry ⟺ primitivity on all coloured cycles with m ≤ 2, n ≤ 6 and m = 3, n ≤ 5, types computed as orbits; (e) for nk ≤ 8 (m ≤ 2) and ≤ 6 (m = 3), the assembly inventory for k ≤ 3 (witness §1, §4).

**Proposition 2.3 (deducing (2.20); independently proved, with a located hypothesis).** By Proposition 3.11 e′ (p. 80; source-stated, proof deferred by the source to [22]) specialised by Definition 3.8 b (p. 78), C̃(X_τ)(x) = Z_C(p₁x, p₂x², p₃x³, …). Over A = ℕ⁺ the power sums p₁, p₂, … are algebraically independent, so x_k ↦ p_k x^k is injective on ℚ[[x₁, x₂, …]], and comparing with Corollary 2.2 (b) gives Z_C = Σ_{m≥1} (φ(m)/m) log 1/(1 − x_m), formula (2.20) (p. 40).

*The hypothesis is needed.* Over m letters the substitution is injective in degrees n ≤ m and not beyond: for m = 1, x₁² and x₂ both go to t₁²x²; for m = 2, 2p₃ = 3p₁p₂ − p₁³. So the type series of C(X_τ) over m colours determines Z_C only through degree m. The two facts used (independence of the p_λ, λ ⊢ n, in at least n variables; dependence in fewer) are standard symmetric-function facts, not taken from the admitted sources and not proved here; the witness checks the three instances quoted and the agreement of Z_C (computed by direct fixed-point counting, n ≤ 6) with (2.20) and with the circular-word inventory (witness §2).

## 3. Assemblies: automorphisms and the asymmetric part of E∘G

**Proposition 3.1 (independently proved).** Let G be a weighted species with G(0) = 0 and s an E(G)-structure (an assembly) on U whose blocks fall into isomorphism classes with representatives b₁, …, b_q occurring r₁, …, r_q times. Then

Aut(s) ≅ Π_{i=1}^{q} Aut(b_i) ≀ S_{r_i},  |Aut(s)| = Π_i r_i!·|Aut(b_i)|^{r_i}.

In particular s is asymmetric iff its blocks are pairwise non-isomorphic and each is asymmetric.

*Proof.* An automorphism σ of s permutes the blocks (it maps the partition to itself) and restricts to an isomorphism from each block to its image, so it permutes blocks within each isomorphism class. Fix for each block β of class i an isomorphism θ_β : b_i → β. Then σ determines the permutation π_i of the r_i blocks of class i and the automorphisms θ_{π(β)}⁻¹ ∘ σ|_β ∘ θ_β of b_i, one per block; conversely any such data define an automorphism of s by gluing, and composition matches the wreath product law. ∎

**Corollary 3.2 (independently proved).** With F = Ḡ, the type series of the asymmetric part of E∘G is

(E∘G)‾~(x) = Π_{τ asymmetric G-type} (1 + w(τ)x^{|τ|}) = exp(Σ_{k≥1} ((−1)^{k+1}/k)·ψ_k F̃(x)) = Π_τ (1 − w(τ)²x^{2|τ|}) / Π_τ (1 − w(τ)x^{|τ|}),

that is, ψ₂P/P for P = Π_τ (1 − w(τ)x^{|τ|}). It is also the labelled series of (E∘G)‾, as every asymmetric type of size n has n! labellings.

*Proof.* A type of an assembly is the multiset of the types of its blocks (an isomorphism of assemblies is a bijection of blocks with isomorphisms between them). By Proposition 3.1 the asymmetric types are therefore the finite sets of distinct asymmetric G-types, and log(1 + y) = Σ_k (−1)^{k+1}y^k/k with ψ_k F̃ = Σ_τ w(τ)^k x^{k|τ|}. ∎

**Theorem 3.3 (Exercise 3.7 f, g; independently proved).**
(f) S̃(X_τ)(x) = Π_{k≥1} 1/(1 − p_k x^k): group the cycles of a coloured permutation by the order k of their automorphism groups (Corollary 2.2 e), so that a type of S(X_τ) = E(C(X_τ)) is, for each k, an unlabelled assembly of k-symmetric coloured cycles.
(g) S̄(X_τ)(x) = (1 − p₂x²)/(1 − p₁x): by Corollary 3.2 with G = C(X_τ), numerator and denominator are ψ₂ and the identity applied to Π_ℓ (1 − w(ℓ)x^{|ℓ|}) = 1 − p₁x (Theorem 1.4). Since |A*|_w = 1/(1 − p₁x) counts all unlabelled assemblies of asymmetric coloured cycles (Theorem 1.4 with Corollary 2.2 c), the non-injective ones have inventory 1/(1 − p₁x) − (1 − p₂x²)/(1 − p₁x) = p₂x²/(1 − p₁x). The source writes p₂/(1 − p₁); as p_k is homogeneous of degree k, x only records the size.

**Proposition 3.4 (an explicit bijection for p₂x²/(1 − p₁x); independently proved).** Write a multiset M of Lyndon words as M = S + 2D, S the words of odd multiplicity (a set) and D half the rest. If M is non-injective, D ≠ ∅. Let v be the concatenation of D in non-increasing order, write v = i·v′ with i ∈ A, let D′ be the Lyndon factorisation of v′ and output (i, μ′), μ′ the concatenation of S + 2D′ in non-increasing order. This is a bijection

{non-injective assemblies of asymmetric coloured cycles of size n} → A × A^{n−2},  weight w(M) = t_i²·w(μ′).

*Proof.* M ↦ (S, D) is a bijection onto pairs (set, nonempty multiset) by parity of multiplicities; D ↦ v is a bijection onto nonempty words (Theorem 1.4); v ↦ (i, v′) is a bijection onto A × A*; v′ ↦ D′ and (S, D′) ↦ S + 2D′ ↦ μ′ are bijections by Theorem 1.4 and parity again, onto all words since S + 2D′ ranges over all multisets. Weights: w(M) = w(S)w(D)² = w(S)t_i²w(D′)² = t_i²w(μ′); sizes: |S| + 2|D| = 2 + |S| + 2|D′|. ∎

*Computational evidence:* the type inventory of S(X_τ), the order formula of Proposition 3.1, asymmetry ⟺ (primitive and pairwise distinct cycle words), and (g), on all coloured permutations with m ≤ 2 and n ≤ 6, m = 3 and n ≤ 5, types computed as orbits; Proposition 3.4 bijective and weight-preserving for m ≤ 2, n ≤ 8 and m = 3, n ≤ 6 (witness §4, §5).

## 4. The Lyndon factorisation is not a species isomorphism

**Proposition 4.1 (independently proved).** E(C̄(X_τ)) and L(X_τ) have the same type series 1/(1 − p₁x), with an explicit bijection of types (Theorem 1.4 with Corollary 2.2 c: a type of E(C̄(X_τ)) is a multiset of Lyndon words, a type of L(X_τ) is a word), but they are not isomorphic weighted species: their labelled series differ from degree 2, where E(C̄(X_τ)) has inventory 2p₁² − p₂ on a 2-set and L(X_τ) has 2p₁².

*Proof.* Each asymmetric coloured cycle type of size k has k! labellings, so C̄(X_τ)(x) = L(x) and E(C̄(X_τ))(x) = exp L(x), whose coefficient of x² is |L(2)|_w + p₁²/2 = (p₁² − p₂)/2 + p₁²/2; L(X_τ)(x) = 1/(1 − p₁x). Over one colour: L(X_t) has the two orders of a 2-set, E(C̄(X_t)) only the pair of singletons, as a monochrome 2-cycle has an automorphism. ∎

The types agree because L(X_τ) is asymmetric (a linear order has no non-trivial automorphism) and E(C̄(X_τ)) is not: a monochrome repeated factor, e.g. two fixed points of the same colour, gives an assembly with an automorphism. *Computational evidence:* the type inventory p₁ⁿ of coloured permutations all of whose cycles are primitive, and the inequality of labelled inventories for 2 ≤ n ≤ 6 (m ≤ 2) and ≤ 5 (m = 3), equality for n ≤ 1 (witness §5, family `d-types-vs-labelled`).

## 5. The cyclotomic identities (Exercise 3.11 b)

*Source-stated (Exercise 3.11 b, p. 101):* (i) 1/(1 − αx) = Π_{k≥1} (1/(1 − x^k))^{λ_k(α)}; (ii) exp(αx₁ + α²x₂/2 + ⋯) = Π_{k≥1} exp(λ_k(α)(x_k + x_{2k}/2 + ⋯)); hint: E(X_α).

**Proposition 5.1 (independently proved).** Both hold in ℚ[α][[x]], respectively ℚ[α][[x₁, x₂, …]].

*Proof.* E = E(E^c) with E^c = X (connected sets are singletons), so E^(α) = E(X_α) with every set U weighted α^{|U|} (species-powers Proposition 1). Its type series is 1/(1 − αx) and its cycle index exp(Σ_k α^k x_k/k) (every set is fixed by every permutation; Definition 3.9 raises the weight α^n of the n-set to the k-th power on k-cycles). species-powers Theorem 3 (Exercise 3.10 c ii, iii) with F̃_E(x) = 1/(1 − x) and Z_E = exp(Σ_j x_j/j) gives the right sides. ∎

*Bijective form of (i).* The coefficient of xⁿ on the right is a polynomial in α (binomial coefficients of (1 − y)^{−λ} are polynomials in λ, and λ_k(α) ∈ ℚ[α]). At α = m ∈ ℕ⁺, λ_k(m) = |L(k)| over [m] (Proposition 1.2 iii at t_i = 1), so the right side counts multisets of Lyndon words by total length and the left side words: equality for every m is Theorem 1.4. A polynomial vanishing at all positive integers is zero, so this is a second, bijective proof of (i) in ℚ[α][[x]]. The weighted refinement 1/(1 − p₁x) = Π_ℓ (1 − w(ℓ)x^{|ℓ|})^{−1} is the same theorem.

*Obstruction for (ii).* For k ≥ 2 the factor ψ_k Z_E = Z_E(x_k, x_{2k}, …) is not the cycle index of any species: its labelled part (the x₁ⁿ coefficients) vanishes in every degree n ≥ 1, so a species with this cycle index would have no structures in positive degree; but its coefficient of x_k^j is 1/j! (from x₁^j/j! in Z_E), which as |Fix|/z_{(k^j)} with z_{(k^j)} = k^j j! demands k^j > 0 fixed points. So (ii) has no term-by-term reading as a sum or product of genuine species; its left side is the cycle index of the genuine weighted species E(X_α). *Computational evidence:* (i) coefficientwise in ℚ[α] through x^{10}; (ii) through total degree 8; λ_k(m) = |L(k)| for m ≤ 3, k ≤ 6; the fixed-point values k^j for k ≤ 4, j ≤ 3. Replacing λ_k by ν_k = (1/k)Σφ(d)α^{k/d} breaks (i), and dropping the x₂ terms breaks (ii) (witness §6).

## 6. Exercise 3.12 d: F_w = E(X_y)

*Source-stated (Exercise 3.12 b, d, p. 102):* b i–iii give F_{w^(−1)}(x) = 1/F_w(x), F̃_{w^(−1)}(x) = F̃_{w²}(x²)/F̃_w(x), Z_{F^(−1)} = Z_{F_{w²}}(x₂, x₄, …)/Z_{F_w}; d asks for the case F_w = E(X_y).

**Proposition 6.1 (independently proved).** E(X_y)^(−1) = E(X_{−y}) by the identity on structures: the components of a set are its points, so w^(−1)(U) = y^{|U|}(−1)^{|U|}. Its series are e^{−yx}, 1/(1 + yx) and exp(Σ_k (−y)^k x_k/k), and they agree with b i–iii: e^{−yx} = 1/e^{yx}; (1/(1 − y²x²))/(1/(1 − yx)) = 1/(1 + yx); exp(Σ_k y^{2k}x_{2k}/k − Σ_k y^k x_k/k) = exp(Σ_j (−1)^j y^j x_j/j), the even j collecting 2/(2k) − 1/(2k) = 1/(2k).

**Line, not coefficient.** The weight −y is a monomial with coefficient −1. Definition 3.9 raises it to (−y)^k; the ring endomorphism y ↦ y^k (Remark 3.10's rule read literally) would give −y^k and the series exp(−Σ_k y^k x_k/k) = 1/Z_{E(X_y)}, the cycle index of the virtual species E(X_y)^{−1}. The two differ first at x₂ (coefficients +y²/2 and −y²/2); their type series are 1/(1 + yx) and 1 − yx, their labelled series both e^{−yx}. This is the line/multiplicity distinction of species-powers §3, §6 at its smallest instance, and Exercise 3.12 b iii holds for E(X_y) only with Definition 3.9's convention. *Computational evidence:* Z through degree 7 against the fixed-point definition, the type and labelled specialisations, and the x₂ coefficients (witness §7).

## 7. Open from here

- *Unknown.* Whether Proposition 3.4's bijection can be chosen compatible with the S_n-actions on labelled structures in some form (types only are treated here); a natural description of the residue P(X_τ) = E(C̄(X_τ)) − L(X_τ) as a virtual species with zero type series.
- *Not examined.* Exercise 3.7 for noncommutative weights (the circular-word reading uses commutativity of w); the k-symmetric analysis for S(X_τ)-structures with a prescribed automorphism group other than trivial (only the group order is used in f); [266], [227], [280], [250], [17] (not admitted).
