# Cardinality restriction: multisection, interaction laws and residue-graded recursion

- **id:** `cardinality-restriction`
- **kind:** operator and law (the operation F ↦ F_A of restriction to a set A of cardinalities; its presentation as a Cartesian product; the root-of-unity multisection of its associated series; its natural isomorphisms with +, ·, ∘, ′, •, × and □; the residue-graded system satisfied by the restrictions of a recursively defined species)
- **notation:** For A ⊆ ℕ and a species F, F_A[U] = F[U] if |U| ∈ A and ∅ otherwise, with the transport of F. F_n = F_{{n}} (`bll-2013` Definition 2.6, p. 31), F_{≤n} (Definition 1.20, p. 22), F_even and F_odd (Exercise 2.3, pp. 60–61). For m ≥ 1 and r ∈ ℤ, F_{≡r (m)} = F_{{n : n ≡ r mod m}}. E_A is the species of sets with cardinality in A, so E_A[U] = {U} or ∅. A − 1 = {a − 1 : a ∈ A, a ≥ 1}; A^c = ℕ ∖ A. For a species G, g_n = |G[n]|. F[∅] is read as the constant species concentrated on cardinality 0 with structure set F[∅]. τ_t is the substitution x_k ↦ t^k x_k in a series in x₁, x₂, …; for a series h, h_(k) = h(x_k, x_{2k}, …) with every scalar t also raised to t^k. ω_m = e^{2πi/m}. A is the species of rooted trees, A = X·E(A).
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** (1) F ↦ F_A is a functor on species, F_A ≅ F × E_A naturally in F, and (F_A)_B = F_{A∩B}, F ≅ F_A + F_{A^c} (§1). (2) Z_{F_A} is the part of Z_F of degree in A (degree of x₁^{n₁}x₂^{n₂}… is Σ k n_k), and Z_{F_{≡r (m)}} = (1/m) Σ_{j<m} ω_m^{−jr} Z_F(ω_m^j x₁, ω_m^{2j} x₂, ω_m^{3j} x₃, …); with x_k := 0 (k ≥ 2) or x_k := x^k this multisects F(x) and F̃(x); m = 2 is Exercise 2.3 (§2). (3) Interaction laws, each an explicit natural isomorphism (§3): (F + G)_A = F_A + G_A; (F·G)_A ≅ Σ_{i+j∈A} F_i·G_j, so (F·G)_{≡r (m)} ≅ Σ_{s mod m} F_{≡s}·G_{≡r−s}; (F_A)′ = (F′)_{A−1}; (F•)_A = (F_A)•; (F × G)_A = F_A × G = F × G_A = F_A × G_A. (4) Substitution (§4): τ_t does **not** commute with plethysm; instead Z_{F∘G}(t x₁, t² x₂, …) = Z_F(τ_t Z_G, (τ_t Z_G)_(2), (τ_t Z_G)_(3), …), the scalar t being raised to t^k in the k-th argument; hence the multisection of F∘G; and (F∘G_d)_n ≅ F_{n/d}∘G_d when G = G_d is concentrated on d (0 if d ∤ n). (5) Functorial composition (§5): F_B □ G = (F □ G)_{{n : g_n ∈ B}}; F □ G_A ≅ (F □ G)_A + F[∅]·E_{A^c}, so restricting the inner species is **not** restriction of the composite when F[∅] ≠ ∅ (℘ □ E₂ ≅ E + E₂); (F □ G)_n = (F_{g_n} □ G)_n. (6) Residue-graded recursion (§6): the restrictions A_r = A_{≡r (m)} of rooted trees satisfy the guarded m-sort system A_r ≅ X·E(A)_{≡r−1}, E(A)_{≡t} ≅ Σ_{c} Π_{s<m} E_{≡c_s (m_s)}(A_s), summed over c ∈ Π_s ℤ/m_s with Σ s c_s ≡ t (m), where m_s = m/gcd(s, m); for m = 2, A_odd ≅ X·E(A_even)·E_even(A_odd) and A_even ≅ X·E(A_even)·E_odd(A_odd). The system determines its solution up to natural isomorphism.
- **hypotheses:** unweighted finite species; in F∘G, G[∅] = ∅. A ⊆ ℕ arbitrary (empty, containing 0, infinite). m ≥ 1.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text, not image-checked: Definition 1.20 (F_{≤n}, contact of order n, p. 22); Definition 2.6 (restriction to cardinality n, the canonical decomposition F = F₀ + F₁ + …, "concentrated on the cardinality k") and Example 2.7 (E_n, E₀ = 1, E₁ = X), p. 31; ℘^[k] = E_k·E (p. 34); Definition 2.40 and (2.26), p. 55; (2.27) G = (E·E) □ (E₂·E), "the restriction to the cardinality 2", p. 56; Exercise 2.3 (even and odd parts and their cycle indices), pp. 60–61. `bll-1998` was not consulted (no freely available copy); any correspondence with it is `unknown`.
- **dependencies:** [sum-and-product](sum-and-product.md) §2 (Exercise 2.3, the case m = 2 proved there); [cartesian-product](cartesian-product.md) (× and its series); [functorial-composition](functorial-composition.md) (□, ρ_n); [weighted-plethysm](weighted-plethysm.md) (the general weighted plethysm, of which §4's twist is a special case); [associated-series](associated-series.md) (Theorem 1.13 specialisations). Finite checks: [witness.py](../../research/structural-operations/cardinality-restriction/witness.py), output in [witness-output.txt](../../research/structural-operations/cardinality-restriction/witness-output.txt); range in §7.

## 1. The operation

**Definition** (*source-stated* for A = {n} and A = {0, …, n}, pp. 22, 31; general A as defined above). F_A[U] = F[U] when |U| ∈ A, else ∅; F_A[σ] = F[σ] on nonempty components. Transport is well defined because a bijection σ : U → V preserves cardinality. A natural transformation α : F → G restricts to α_A : F_A → G_A, so F ↦ F_A is a functor.

**Proposition 1.1** (*independently proved*). (a) F_A ≅ F × E_A, naturally in F and U. (b) (F_A)_B = F_{A∩B}; F_∅ = 0; F_ℕ = F. (c) F ≅ F_A + F_{A^c}. (d) E_A × E_B = E_{A∩B}.

*Argument.* (a) Forward s ↦ (s, U) for |U| ∈ A; inverse (s, U) ↦ s. Both commute with transport since E[σ]U = V = σ(U). When |U| ∉ A both sides are empty. (b), (d) are identities of the defining sets. (c) s ↦ (1, s) if |U| ∈ A, (2, s) otherwise, inverse by forgetting the tag; σ preserves which case applies. *Computational evidence:* (a) both directions, (b) with B = odd, (c) for F ∈ {E, L, C, Par, ℘, S} and A ∈ {even, 1 mod 3, ≥ 2, ∅, {0, 3}}, bijection on [n] and naturality against every permutation, n ≤ 4, 40 sampled at n = 5 (s1, 137 269 checks).

## 2. Series and multisection

**Proposition 2.1** (*independently proved*). F_A(x) = Σ_{n∈A} f_n x^n/n!, F̃_A(x) = Σ_{n∈A} f̃_n x^n, and Z_{F_A} = Σ_{n∈A} Z_{F_n}, the terms of Z_F of degree in A.

*Argument.* Z_{F_n} collects the fixed points of permutations of n-sets, whose monomials x₁^{σ₁}x₂^{σ₂}… have Σ kσ_k = n. Theorem 1.13's specialisations (associated-series) send degree n to x^n.

**Theorem 2.2** (multisection; *independently proved*; m = 2 is Exercise 2.3, *source-stated* p. 61 and proved in sum-and-product §2).

Z_{F_{≡r (m)}} = (1/m) Σ_{j=0}^{m−1} ω_m^{−jr} τ_{ω_m^j} Z_F.

*Argument.* τ_t multiplies a monomial of degree n by Π_k t^{kσ_k} = t^n. Hence τ_t Z_F = Σ_n t^n Z_{F_n}, and (1/m) Σ_j ω^{−jr} ω^{jn} = 1 if n ≡ r (m), 0 otherwise (orthogonality of characters of ℤ/m). With ω = −1, τ_{−1} is x_k ↦ (−1)^k x_k, Exercise 2.3's Z_F(−x₁, x₂, −x₃, …). The specialisation x_k := x^k turns τ_t into x ↦ tx, so F̃_{≡r} is the ordinary m-section of F̃; x_k := 0 (k ≥ 2) gives the same for F(x). *Example* (*independently proved*): Ẽ_{≡r (m)}(x) = x^r/(1 − x^m) for 0 ≤ r < m. *Computational evidence:* the witness treats t as a formal variable (an exact identity in t implies it at t = ω), computes Z from fixed points of the constructed structures, and compares the residue-class filter with the cycle index of the constructed F_{≡r} for F ∈ {E, L, C, Par, ℘, S} (degree ≤ 6) and rooted trees A (≤ 5), m ≤ 4, every r, with Exercise 2.3's form at m = 2 (s2, 564 checks; the mutation applying the twist to x₁ only is detected, 54 failures).

## 3. Sum, product, derivative, pointing, Cartesian product

Each item: *independently proved*; *computational evidence* for (F, G) ∈ {(L, C), (E, Par), (℘, X), (C, E)} and A ∈ {even, odd, 0 mod 3, ≥ 2, {0, 2, 3}}, bijection and naturality, n ≤ 4 (s3, 62 474 checks).

**3.1** (F + G)_A = F_A + G_A: both are F[U] ⊔ G[U] or ∅ according as |U| ∈ A; the identity map.

**3.2** (F·G)_A ≅ Σ_{(i,j): i+j∈A} F_i·G_j. Forward: ((U₁, U₂), (f, g)) ↦ the same structure in the summand (|U₁|, |U₂|); inverse forgets the index. Natural because σ(U₁) has the size of U₁. Summable since for fixed n only finitely many (i, j) have i + j = n. In particular (F·G)_n ≅ Σ_{i+j=n} F_i·G_j and, grouping by residues, **(F·G)_{≡r (m)} ≅ Σ_{s mod m} F_{≡s}·G_{≡r−s}**: the decomposition F = Σ_s F_{≡s} is a ℤ/m-grading that · respects. (The residue form checked separately at m = 3, every r.)

**3.3** (F_A)′ = (F′)_{A−1}. F′[U] = F[U + {∗}], and |U + {∗}| = |U| + 1 ∈ A iff |U| ∈ A − 1; transport fixes ∗ on both sides. Boundary: 0 ∈ A contributes nothing (F₀′ = 0). Residue form: (F_{≡r})′ = (F′)_{≡r−1}. Iterating, (F_A)^{(k)} = (F^{(k)})_{A−k}. The mutation using A instead of A − 1 is detected (68 failures).

**3.4** (F•)_A = (F_A)•: both are {(s, u) : s ∈ F[U], u ∈ U} or ∅ according as |U| ∈ A.

**3.5** (F × G)_A = F_A × G = F × G_A = F_A × G_A, since all four are F[U] × G[U] or ∅ by the same test. With §1 (a), every restriction is a Cartesian product with E_A, and these identities are associativity of × together with E_A × E_A = E_A.

## 4. Substitution

**Theorem 4.1** (twisted plethysm; *independently proved*). For G[∅] = ∅,

τ_t Z_{F∘G} = Z_F(g⁽¹⁾, g⁽²⁾, g⁽³⁾, …), g⁽ᵏ⁾ = (τ_t Z_G)_(k) = Z_G(t^k x_k, t^{2k} x_{2k}, …).

*Argument.* τ_t Z_H is the cycle index of H weighted by t^{|U|}. Weighting a G-structure on V by t^{|V|} is multiplicative over the blocks of an (F∘G)-assembly, because |U| is the sum of the block sizes, so τ_t Z_{F∘G} = Z_{F∘G_t} with G_t = G weighted by t^{|V|}. In the fixed-point count behind the plethysm (Theorem 2.15 c of the source; the weighted form in weighted-plethysm Theorem 1), a k-cycle of blocks permuted by σ, each of size j, is one σ^k-fixed G-structure of size j standing for kj points; its weight is t^{kj} = (t^k)^j, which is why the k-th argument carries t^k rather than t. *Obstruction to the naive rule* (*independently proved*): τ_t Z_{F∘G} ≠ Z_F(τ_t Z_G, (Z_G)_(2)|_{t}, …) in general. For F = E, G = X (or G = C), the σ exchanging two singleton blocks gives the monomial x₂/2, of weight t² in τ_t Z_{E∘X} = τ_t Z_E, while the naive rule assigns it t. The witness's naive-twist mutation fails on all five pairs tested (24 failures).

**Corollary 4.2** (*independently proved*). Z_{(F∘G)_{≡r (m)}} = (1/m) Σ_j ω_m^{−jr} Z_F(g_j⁽¹⁾, g_j⁽²⁾, …), g_j⁽ᵏ⁾ = Z_G(ω_m^{jk} x_k, ω_m^{2jk} x_{2k}, …). At species level, F∘G ≅ F(Σ_s G_{≡s}) and the residue of an assembly is the sum of its blocks' residues; §6 makes this explicit for E. *Computational evidence:* the twisted identity with formal t, and its residue filters at m = 2, 3, against cycle indices computed from constructed composites, for (F, G) ∈ {(E, C), (L, ℘₊), (C, L₊), (E, A), (Par, X + E₂)}, degree ≤ 6 (≤ 5 for A) (s4, 35 series checks).

**Proposition 4.3** (*independently proved*). If G = G_d is concentrated on d ≥ 1, (F∘G_d)_n ≅ F_{n/d}∘G_d when d | n and (F∘G_d)_n = 0 otherwise. An assembly on an n-set has n/d blocks; the identity map. *Computational evidence:* (E, C, 2), (L, ℘, 2), (C, E, 3), n ≤ 6 (s4d, 233 941 checks). Without concentration there is no expression of (F∘G)_A through F_B and G_C alone; the exact statement is Corollary 4.2.

## 5. Functorial composition

**Proposition 5.1** (*independently proved*). With (F □ G)[U] = F[G[U]] (Definition 2.40, p. 55):

(a) F_B □ G = (F □ G)_{{n : g_n ∈ B}}: F_B[G[U]] = F[G[U]] exactly when |G[U]| = g_{|U|} ∈ B. The identity map.

(b) **F □ G_A ≅ (F □ G)_A + F[∅]·E_{A^c}.** When |U| ∈ A, G_A[U] = G[U] and the summand is F[G[U]]. When |U| ∉ A, G_A[U] = ∅, so (F □ G_A)[U] = F[∅], and the transport is F[G_A[σ]] = F[id_∅] = id: each s ∈ F[∅] spans a copy of E on such U. Forward: s ↦ (1, s) if |U| ∈ A, s ↦ (2, (s, U)) otherwise; inverse forgets. So restricting the inner species commutes with □ exactly when F[∅] = ∅ or A = ℕ. *Example* (*independently proved*): ℘ □ E₂ ≅ E + E₂ (two subsets of the one 2-subset of a 2-set; one subset of ∅ elsewhere), while (℘ □ E)₂ = 2E₂.

(c) (F □ G)_n = (F_{g_n} □ G)_n: on an n-set the outer species is only ever evaluated on a g_n-set.

*Computational evidence:* (F, G) ∈ {(℘, E₂), (℘, ℘), (E, L), (L, E₂), (℘, C), (℘_even, ℘)}, B and A ∈ {even, ≥ 3, {1}, ∅}, bijection and naturality, n ≤ 4 (n ≤ 3 for ℘ □ ℘) (s5, 7 885 879 checks); the mutation dropping F[∅]·E_{A^c} is detected (82 failures). The graph count 2^{n(n−1)/2} of (2.27) is reproduced through ℘ □ ℘^[2] for n ≤ 4.

## 6. Restricting a recursive species: residue-graded systems

**Theorem 6.1** (*independently proved*). For m ≥ 1 write A_r = A_{≡r (m)} for rooted trees and m_s = m/gcd(s, m). Then, naturally,

(i) A_r ≅ X·E(A)_{≡r−1};
(ii) E(A)_{≡t} ≅ Σ_{c ∈ Π_s ℤ/m_s, Σ_s s c_s ≡ t (m)} Π_{s=0}^{m−1} E_{≡c_s (m_s)}(A_s).

*Argument.* (i) A = X·E(A) (the tree ↦ (root, set of subtrees) isomorphism) restricted with 3.2: the X factor has size 1. (ii) E(H₀ + ⋯ + H_{m−1}) ≅ Π_s E(H_s) by sorting the blocks of an assembly by which H_s carries them (forward: split the set of blocks; inverse: union; natural since transport preserves block sizes and hence residues). With H_s = A_s, a set of k blocks from A_s covers a set of size ≡ s k (m), and s k mod m depends only on k mod m_s, so E(A_s) ≅ Σ_{c mod m_s} E_{≡c (m_s)}(A_s) is graded by residue s c. Collect the product's terms by total residue.

*Uniqueness* (*independently proved*). Every right-hand side is guarded: on a set of size n it uses A_s only on sets of size < n (X removes the root). If (B_r) is another family with natural isomorphisms B_r ≅ X·Φ_r(B), isomorphisms A_r[U] ≅ B_r[U] natural in bijections between sets of size ≤ n extend to size n + 1 by applying the functorial Φ_r to them, starting from A_r[∅] = B_r[∅] = ∅. So the system characterises the restrictions; the same holds for the restriction of any guarded equation Y = X·Φ(Y) with Φ built from +, ·, ∘ (by 3.1, 3.2 and Corollary 4.2's grading).

*m = 2*: A_odd ≅ X·E(A_even)·E_even(A_odd), A_even ≅ X·E(A_even)·E_odd(A_odd). *m = 3*: A_r ≅ X·E(A₀)·Σ_{c₁+2c₂ ≡ r−1 (3)} E_{≡c₁ (3)}(A₁)·E_{≡c₂ (3)}(A₂).

*Computational evidence:* (ii) as an explicit map from constructed E(A)-structures to the constructed right-hand side, bijection and naturality, n ≤ 5 (10 sampled permutations at n = 5), m = 2, 3, every t; (i) likewise; the graded system solved by iteration on cycle indices to degree 7 equals the residue filter of Z_A computed independently from A = X·E(A) (s6, 47 883 checks; Z_A by iteration agrees with Z_A from enumerated trees to degree 5, s7). Consequence (*computational evidence*): unlabelled rooted trees with an odd number of vertices, n = 1, 3, 5, 7: 1, 2, 9, 48; even, n = 2, 4, 6: 1, 4, 20 (the residue filter of 1, 1, 2, 4, 9, 20, 48, 115, 286, 719 for n = 1 … 10).

## 7. Range of the evidence and what remains open

- **Witness:** [witness.py](../../research/structural-operations/cardinality-restriction/witness.py), `python3 witness.py`, about 90 s: 8 368 046 checks, 0 failures (s1 137 269; s2 564; s3 62 474; s4 233 976; s5 7 885 879; s6 47 883; s7 1). Every species and operation is built from explicit structures with transport; cycle indices are computed from fixed points, never from the formulas under test. Four mutations (`--mutate deriv-shift`, `naive-twist`, `fcomp-no-boundary`, `twist-x1-only`) each produce failures (68, 24, 82, 54).
- **unknown:** whether bll-1998 treats restriction or multisection beyond what the 2013 text states (not accessible). The analogue of Theorem 2.2 for the virtual substitution F(−X) (whose cycle index is Z_F(−x₁, −x₂, …), differing from τ_{−1} by the sign of the permutation) is not treated here. Restriction of weighted and multisort species (restriction to a set of multi-cardinalities) is expected to follow the same pattern but is not proved here.
- **Second reader:** none.
