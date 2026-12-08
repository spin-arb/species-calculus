# Least mark gaps: the size of a cancellation obstruction

- **id:** `mark-gaps`
- **kind:** law (a characterisation of the mark vectors of virtual species of one degree, an exact formula for the least gap at each subgroup class, the proof of the gap-2 conjecture of [cartesian-product](cartesian-product.md) §4, §7, and its reading for Cartesian cancellation)
- **notation:** As in [cartesian-product](cartesian-product.md). In degree n a species is a finite S_n-set; G = S_n throughout, though §1–§3 hold for any finite group G. For K ≤ G, the **mark** φ_K(A) = |A^K|; [K] the conjugacy class of K; N(K) its normaliser and W(K) = N(K)/K its **Weyl group**; K′ the commutator subgroup and K^ab = K/K′; K is **perfect** if K = K′. B(G) is the Burnside ring (virtual G-sets = differences of species of degree n); φ : B(G) → ℤ^{classes} the mark homomorphism, injective by Burnside's theorem (cartesian-product §3). δ_[K] is the vector with 1 at [K] and 0 at every other class. For L ≤ G and g ∈ N(L), ⟨g, L⟩ = L⟨g⟩. Euler's function is written ϕ(k).
- **standing:** independently proved throughout, except where marked *computational evidence*. No second reader.
- **statement:** (1) **Congruences.** An integer class function x on the subgroups of G is the mark vector of a virtual G-set iff, for every L ≤ G, Σ_{gL ∈ W(L)} x(⟨g, L⟩) ≡ 0 (mod |W(L)|). (2) **Least gap.** For K ≤ G let m_K be the least m > 0 such that m·δ_[K] is a mark vector; equivalently, the least positive difference φ_K(A) − φ_K(B) over pairs of genuine species A, B of degree n whose marks agree at every class but [K]. Then m_K = |W(K)|·t_K with t_K = lcm over normal subgroups L ⊴ K with K/L cyclic, of order k, of k / gcd(k, ϕ(k)·s_K(L)), where s_K(L) is the number of G-conjugates of L that are normal in K with cyclic quotient. So |W(K)| divides m_K, m_K divides |W(K)|·exp(K^ab), the primes dividing t_K are exactly those dividing |K^ab|, and **m_K = |W(K)| iff K is perfect**. (3) **The gap-2 conjecture holds:** m_{S_n} = 2 for every n ≥ 2 (m = 1 for n ≤ 1). The parity lemma of cartesian-product §4 is the single congruence at L = A_n, and it is the only obstruction at S_n. (4) **Cancellation.** If no F-structure of degree n is fixed by a conjugate of K, then F × A ≅ F × B for every pair A ≇ B with φ(A) − φ(B) = m_K·δ_[K]; in particular, every F that does not cancel in degree n ≥ 2 has F × A ≅ F × B for a pair differing by exactly two S_n-invariant structures and nothing else.
- **hypotheses:** species of structures (finite sets and bijections); virtual species of one degree as formal differences of S_n-sets.
- **sources:** the question is posed by [cartesian-product](cartesian-product.md) §4 ("The gap is at least 2", conjecture) and §7, from `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9) Def. 2.35 (p. 51) and the failure of simplification L × L = S × L (p. 54), both as located there; the manuscript does not treat marks, Burnside rings or least gaps (not re-read here; the locators are inherited). Congruences of the shape of (1) are attributed in the literature to A. Dress; no such work is admitted in sources/registry.tsv, so no statement here rests on it, and both directions are proved below. `bll-1998` was not consulted; whether it treats marks is *unknown*.
- **dependencies:** [cartesian-product](cartesian-product.md) (§3 marks determine a species; §4 Theorem 4.1, the cancellation criterion, and the parity lemma); [derivative-as-restriction](derivative-as-restriction.md) §2 (the pair X³ + 2E₃, 2X·E₂ + C₃); finite checks in [witness.py](../../research/structural-operations/mark-gaps/witness.py) (8 181 checks, 0 failures; output in witness-output.txt; ranges in §5).

## 1. The congruences

**Theorem 1.1.** *Independently proved.* Let x be an integer function on the subgroups of a finite group G, constant on conjugacy classes. Then x = φ(A) − φ(B) for G-sets A, B iff for every L ≤ G

  Σ_{gL ∈ N(L)/L} x(⟨g, L⟩) ≡ 0 (mod |W(L)|).  (C_L)

*Necessity.* Both sides are additive in x, so take x = φ(Ω) for a G-set Ω. Then Σ_{gL} φ_{⟨g,L⟩}(Ω) counts pairs (gL, ω) with ω ∈ Ω^L and gω = ω, which is well defined on the coset because L fixes ω. W(L) acts on Ω^L (g ∈ N(L) preserves the L-fixed points), and the count is Σ_{ω ∈ Ω^L} |Stab_{W(L)}(ω)| = |W(L)| · (number of W(L)-orbits on Ω^L), by the orbit–stabiliser theorem orbit by orbit.

*Sufficiency.* Induction on the number of classes where x ≠ 0; x = 0 is φ(∅). Otherwise choose L of largest order with x(L) ≠ 0. In (C_L), ⟨g, L⟩ ⊋ L for g ∉ L, so it has larger order and x vanishes there; the only surviving coset is gL = L, and (C_L) reads x(L) ≡ 0 (mod |W(L)|). The transitive set G/L has φ_L(G/L) = |W(L)| (the cosets gL with L ≤ gLg⁻¹, that is g ∈ N(L)), and φ_U(G/L) ≠ 0 only if U is subconjugate to L, so only at L among the classes of order ≥ |L|. Then x′ = x − (x(L)/|W(L)|)·φ(G/L) is an integer function, satisfies every (C_·) (as a difference of two functions that do, by necessity), agrees with x at all classes of order > |L| and of order |L| other than [L], and vanishes at [L]: it has fewer nonzero classes of order ≥ |L| and no new nonzero classes of larger order. Induction expresses x′, hence x, as an integral combination of the φ(G/U); separating positive and negative coefficients gives A and B.

*Boundary.* G = 1 (n = 0, 1): the only condition is |W(1)| = 1 | x(1), and every integer is φ of a set or its negative.

**Remark.** For G = S_n, (C_{A_n}) is the parity lemma of cartesian-product §4: W(A_n) = S_n/A_n has order 2, the coset A_n gives ⟨1, A_n⟩ = A_n, the odd coset gives ⟨g, A_n⟩ = S_n, so φ_{A_n}(x) + φ_{S_n}(x) ≡ 0 (mod 2).

## 2. The least gap at one class

**Theorem 2.1.** *Independently proved.* For K ≤ G, m_K = |W(K)|·t_K with

  t_K = lcm_{L ⊴ K, K/L cyclic of order k} k / gcd(k, ϕ(k)·s_K(L)),  s_K(L) = #{L′ conjugate to L in G : L′ ⊴ K, K/L′ cyclic}.

*Proof.* By Theorem 1.1, m·δ_[K] is a mark vector iff (C_L) holds for every L. Put c(L) = #{gL ∈ W(L) : ⟨g, L⟩ ∈ [K]}; (C_L) reads |W(L)| ∣ m·c(L). If c(L) ≠ 0, some ⟨g, L⟩ = K″ ∈ [K] has L ⊴ K″ with K″/L cyclic (generated by gL); conjugating, L is G-conjugate to a normal subgroup of K with cyclic quotient, and (C_L) depends only on the class of L. So it suffices to take L ⊴ K, K/L cyclic of order k (when c(L) = 0 the condition is empty). The cosets gL counted by c(L) are the generators of the cyclic groups K′/L over the subgroups K′ ∈ [K] with L ⊴ K′ and K′/L cyclic; each has ϕ(k) generators and different K′ give different cosets (gL determines K′ = L⟨g⟩). So c(L) = ϕ(k)·r with r = #{K′ ∈ [K] : L ⊴ K′, K′/L cyclic}.

Count T = {h ∈ G : L ⊴ hKh⁻¹ and hKh⁻¹/L cyclic} twice. T is stable under right multiplication by N(K), and h ↦ hKh⁻¹ maps T onto the r subgroups K′, so |T| = r·|N(K)|. T is stable under left multiplication by N(L) (conjugation by n ∈ N(L) fixes L and preserves cyclicity of the quotient). Conjugating by h⁻¹, h ∈ T iff h⁻¹Lh ⊴ K with K/h⁻¹Lh cyclic; and N(L)h ↦ h⁻¹Lh is a bijection from right cosets of N(L) to conjugates of L. So |T| = s_K(L)·|N(L)|. Hence r = s_K(L)|N(L)|/|N(K)|, and

  m·c(L)/|W(L)| = m·ϕ(k)·s_K(L)·|N(L)|·|L| / (|N(K)|·|N(L)|) = m·ϕ(k)·s_K(L) / (|W(K)|·k),

using |K| = k|L|. So (C_L) holds iff |W(K)|·k divides m·ϕ(k)·s_K(L). At L = K (k = 1, s = 1) this is |W(K)| ∣ m. Writing m = |W(K)|·t, the remaining conditions are k ∣ t·ϕ(k)·s_K(L), that is k/gcd(k, ϕ(k)s_K(L)) ∣ t, and the least such t is t_K. ∎

**Corollary 2.2.** *Independently proved.*

- **Bounds.** |W(K)| ∣ m_K ∣ |W(K)|·exp(K^ab). Every cyclic quotient K/L factors through K^ab, so each k divides exp(K^ab), and so does the lcm. In particular m_K ∣ |N(K)|.
- **Perfect subgroups.** m_K = |W(K)| iff K is perfect. If K = K′ the only cyclic quotient is K/K, so t_K = 1. If K ≠ K′ take a prime p ∣ |K^ab|. The normal subgroups of index p of K are the preimages of the hyperplanes of the 𝔽_p-space V = K/K′K^p, of dimension d ≥ 1; there are (p^d − 1)/(p − 1) ≡ 1 (mod p) of them. Each is normal with cyclic quotient, and every G-conjugate of one that is normal in K with cyclic quotient has index p, so is another; thus G-conjugacy partitions this set into parts of sizes s_K(L), whose sum is ≡ 1 (mod p). Some part has p ∤ s_K(L), and its L contributes p / gcd(p, (p − 1)s_K(L)) = p to t_K. So p ∣ t_K. Together with the bound, the primes dividing t_K are exactly those dividing |K^ab|.
- **The trivial subgroup.** m_1 = |G| (the free orbit is the least: for S_n, n!·δ_1 = φ(X^n)).
- **Cyclic K of order k.** K has one subgroup of each order, so s_K(L) = 1 and t_K = lcm_{d ∣ k} d/gcd(d, ϕ(d)). For k = 2, 3, 4, 5, 6 this is 2, 3, 2, 5, 6.

## 3. The gap-2 conjecture

**Theorem 3.1.** *Independently proved.* For n ≥ 2, m_{S_n} = 2: there are species A, B of degree n with φ_K(A) = φ_K(B) for every proper K < S_n and φ_{S_n}(A) − φ_{S_n}(B) = 2, and no pair differs by 1. For n ≤ 1, m_{S_n} = 1.

*Proof.* W(S_n) = 1. The normal subgroups of S_n with cyclic quotient are S_n (k = 1) and A_n (k = 2): S_n^ab has order 2 for n ≥ 2 (every transposition is conjugate to every other, and their images in an abelian quotient coincide and square to 1, while the sign is onto ℤ/2), so the cyclic quotients have order 1 or 2 and the index-2 normal subgroup is the kernel A_n of the sign, unique. s(A_n) = 1. So t_{S_n} = lcm(1, 2/gcd(2, 1·1)) = 2 and m_{S_n} = 2. For n ≤ 1, S_n = 1 is perfect and W = 1. ∎

This settles the conjecture of [cartesian-product](cartesian-product.md) §4, §7 for every n ≥ 2. The Remark to Theorem 1.1 shows the parity lemma is the congruence at A_n; Theorem 2.1 shows it is the only one that bites at S_n. The proof is not constructive beyond the reduction of Theorem 1.1, which is an explicit algorithm (peel transitive sets from the largest subgroup down).

*Computational evidence (witness), the pairs it produces from 2·δ_{S_n} by that algorithm, marks then re-checked by acting on the coset sets themselves:* n = 2: 2E₂ vs X². n = 3: X³ + 2E₃ vs 2X·E₂ + C₃, the equal-cycle-index pair of [derivative-as-restriction](derivative-as-restriction.md) §2. n = 4: 2X²·E₂ + X·C₃ + X⁴/V₄ + 2E₄ vs X⁴ + 2X·E₃ + 2E₂(E₂) + X⁴/A₄ (V₄ the regular Klein group; 40 structures on each side). n = 5, 6: pairs with 8 + 7 and more transitive summands, listed in witness-output.txt with orders and orbit sizes of their stabilisers.

**Other classes of S_n.** *Independently proved from Theorem 2.1:* m_{A_n} = |W(A_n)| = 2 for n = 2 and n ≥ 5 (A_n perfect or trivial); the bound m_K ≤ |W(K)|·exp(K^ab) is attained at S_n and at cyclic subgroups of prime order p, where m = |W(K)|·p. *Computational evidence:* the number of classes with m_K = |W(K)| is 1, 1, 1, 1, 1, 2, 4 for n = 0, …, 6, matching the perfect classes (trivial group; A₅ and, at n = 6, the two classes of A₅ and A₆).

## 4. Reading for Cartesian cancellation

*Independently proved, from cartesian-product Theorem 4.1 and §2.* Let F be concentrated in degree n and let 𝒵(F) be the set of classes [K] with φ_K(F) = 0 (no F-structure fixed by a conjugate of K); 𝒵(F) is closed upwards under subconjugacy. Then F × A ≅ F × B iff φ(A) − φ(B) is supported on 𝒵(F) (Theorem 4.1 restated through marks: the marks of A, B must agree on every subgroup of every stabiliser, which are exactly the classes outside 𝒵(F)). So the module of invisible differences of F is D(F) = φ(B(S_n)) ∩ ℤ^{𝒵(F)}, and Theorem 2.1 gives, for each [K] ∈ 𝒵(F), the least multiple of δ_[K] in it. Since [S_n] ∈ 𝒵(F) exactly when F does not cancel in degree n (cartesian-product §4, "Cancellable factors"), Theorem 3.1 says: the least failure is always by exactly two S_n-invariant structures. *Not determined here:* a basis of D(F) in general; it contains ⊕_{[K] ∈ 𝒵(F)} ℤ·m_K δ_[K] and can be strictly larger. *Independently proved:* for n ≥ 5, δ_[A_n] + δ_[S_n] is a mark vector, although m_{A_n} = m_{S_n} = 2. By Theorem 1.1 only the L with some ⟨g, L⟩ ∈ [A_n] ∪ [S_n] constrain it, that is L normal in A_n or in S_n with cyclic quotient; A_n is simple and S_n has normal subgroups 1, A_n, S_n only, so L ∈ {A_n, S_n}, and (C_{A_n}) reads 1 + 1 ≡ 0 (mod 2), (C_{S_n}) is empty. So for any F of degree n ≥ 5 whose stabilisers meet every class except [A_n], [S_n] (for instance Σ X^n/K over the other classes), F × A ≅ F × B for a pair differing by one A_n-fixed and one S_n-fixed structure. *Computational evidence:* δ_[A_n] + δ_[S_n] is a mark vector for n = 2, 5, 6 and not for n = 3, 4 (witness), where (C_1) (W(1) = S₃, two cosets ⟨g⟩ = A₃) and (C_{V₄}) (W(V₄) ≅ S₃, two cosets ⟨g, V₄⟩ = A₄) fail.

**Free species, revisited.** For F = L in degree n, 𝒵 consists of every nontrivial class, and D(L) = {x : x(1) = 0} ∩ φ(B(S_n)), the virtual species of size 0, as cartesian-product §4 found (L × A sees only |A[n]|).

## 5. Evidence and boundaries

*Computational evidence.* [witness.py](../../research/structural-operations/mark-gaps/witness.py): all subgroups of S_n for n ≤ 6 by joining class representatives with every element (1, 1, 2, 6, 30, 156, 1455 subgroups in 1, 1, 2, 4, 11, 19, 56 classes; closure under conjugation checked, subgroup axioms checked exhaustively for n ≤ 5; counts not compared with external tables). For every class K: m_K by exact rational inversion of the full table of marks (least common denominator, minimality checked at each prime) agrees with Theorem 2.1 computed two independent ways (from c(L) over normaliser cosets, and from s_K(L) over normal subgroups with cyclic quotient); |W(K)| ∣ m_K ∣ |W(K)|·exp(K^ab); primes of t_K = primes of |K^ab|; perfect ⇒ m_K = |W(K)| and conversely. The congruences (C_L) hold for every transitive S_n-set and every L. The pairs of §3 have mark differences exactly 2·δ_{S_n} by direct fixed-point counts on the coset sets, with equal sizes. Controls detected: replacing m_K by |W(K)| alone; replacing the formula by an lcm of |W(L)| over all L ⊴ K; and δ_{S_n} itself (n ≥ 3) reported as not a mark vector. Run: 8 181 checks, 0 failures (witness-output.txt).

*Boundaries.* n = 0, 1: S_n = 1, one class, m = 1. K = 1: m = n!. The formula needs only finite G, so it applies verbatim to the multisort case with G = S_{n₁} × ⋯ × S_{n_k} (two-sort species of degree (n₁, n₂) are S_{n₁} × S_{n₂}-sets); the resulting values are not computed here.

## 6. Open from here

- *Unknown.* A basis (or the index over its diagonal part ⊕ ℤ·m_K δ_[K]) of the module D(F) of invisible differences for a given F; §4 shows the index can exceed 1.
- *Unknown.* An explicit species-level construction, uniform in n, of a pair A, B of degree n realising 2·δ_{S_n} (the existence proof peels transitive sets; the pairs for n ≤ 6 have no evident pattern beyond n ≤ 4).
- *Unknown.* The least gaps for multisort species (G a Young subgroup), and for the cycle-index level: the least nonzero values of virtual cycle indices supported on one cycle type (cyclic marks only), which is a different question because non-cyclic marks are then free.
