# Species as S_n-sets: functoriality, isomorphism types, cycle types of transport

- **id:** `species-axioms-and-cycle-types`
- **kind:** law (a package of elementary consequences of Definition 1.3, with the counting identities that the series of §1.2 rest on)
- **notation:** F[U] is the finite set of F-structures on a finite set U; F[σ] the transport along a bijection σ. For σ ∈ S_n, type(σ) = (σ₁, σ₂, …), σ_k the number of k-cycles; z_λ = ∏ k^{λ_k} λ_k!; fix F[σ] is the number of F-structures fixed by σ.
- **standing:** mixed, marked per assertion. Finite checks are in research/species-foundations/bll2013-ch1-denominator/witness.py (35 650 checks, 0 failures). Nothing here has had a second reader.
- **statement:** (1) F[σ] is a bijection with F[σ]⁻¹ = F[σ⁻¹]. (2) A species is the same as a family of finite S_n-sets F_n (action σ·s = F[σ](s)), up to isomorphism. (3) "s ∼ t" is the orbit relation, so isomorphism types of F-structures on an n-set are the S_n-orbits on F[n]. (4) The cycle type of the permutation F[σ] of F[U] depends only on type(σ). (5) The number of permutations of type λ is n!/z_λ. (6) Hence fix F[σ] depends only on type(σ), and Z_F = Σ_n Σ_{λ ⊢ n} (fix F[σ_λ]/z_λ) x^λ; F(x) = Z_F(x,0,0,…) and F̃(x) = Z_F(x,x²,x³,…) as Burnside's lemma. (7) L and S have the same generating series n!·xⁿ/n! and different type series, so are not isomorphic.
- **hypotheses:** Definition 1.3 (finite sets, bijections, F[U] finite).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, read in extracted text, not image-checked): Definition 1.3 and Definition 1.4 (p. 9), Def. 1.11 (p. 17), Theorem 1.13 (p. 18); exercises as listed in the coverage table: Ex. 1.2, 1.6, 1.8, 1.10, 1.14–1.16, 1.19 (pp. 23–25). Printed page = PDF leaf − 4. `bll-1998` unread here (no copy).
- **dependencies:** [differentiation-and-forgetting](differentiation-and-forgetting.md) (Def. 1.11 and Thm 1.13 are recorded there and used, not restated).

## 1. Transport is bijective (Ex. 1.2)

*Independently proved.* Functoriality: F[id_U] = id and F[τ∘σ] = F[τ]∘F[σ]. For σ : U → V, F[σ⁻¹]∘F[σ] = F[id_U] = id and F[σ]∘F[σ⁻¹] = id_V-side likewise, so F[σ] is a bijection with that inverse. In particular |F[U]| = |F[V]| whenever |U| = |V|, which is what lets F(x) be defined by F_n = |F[n]|.

## 2. Species = family of S_n-sets (Ex. 1.6)

*Independently proved.* (a) For σ, τ ∈ S_n, σ·(τ·s) = F[σ]F[τ]s = F[σ∘τ]s = (σ∘τ)·s and id·s = s, so each F[n] is an S_n-set. (b) Given S_n-sets (F_n), put F[U] = (Bij([n],U) × F_n)/∼ with (f,x) ∼ (f∘π⁻¹, π·x) for π ∈ S_n, and F[σ][f,x] = [σ∘f, x]. For |U| = n each class has a unique representative with f fixed, so F[U] ≅ F_n; the action of S_n on F[[n]] is recovered as π·[id,x] = [π,x] = [id,π·x] — isomorphic to the given action. Transport is functorial because σ∘(f∘…) composes. Boundary: n = 0 gives S_0 = 1 and F[∅] = F_0; the empty family gives the species 0.

*Consequence (a distinction worth keeping).* Equality of species F = G (same structures and transport) is much finer than isomorphism F ≃ G, which only asks for S_n-equivariant bijections F_n → G_n; and F ≃ G is finer than "same type series", which only compares orbit counts (Ex. 1.19).

## 3. Isomorphism types are orbits (Ex. 1.8)

*Independently proved.* s ∼ t iff ∃σ with F[σ]s = t. Reflexive (σ = id), symmetric (§1: σ⁻¹), transitive (functoriality). Across different sets U ≠ V of the same cardinality the same holds: fix bijections to [n].

## 4. Cycle type of F[σ] is determined by type(σ) (Ex. 1.15)

*Independently proved.* If σ, σ′ ∈ S(U) have the same type, σ′ = τστ⁻¹ for some τ ∈ S(U). Then F[σ′] = F[τ]F[σ]F[τ]⁻¹ (functoriality, §1), conjugate permutations of F[U], hence of equal cycle type. Corollary: fix F[σ] depends only on type(σ), so Z_F is well defined.

## 5. Class sizes (Ex. 1.16)

*Independently proved.* The conjugacy class of σ is the orbit of σ under conjugation of S_n, of size n!/|C(σ)|. A centraliser element permutes the k-cycles of each length k among themselves and rotates each, so C(σ) ≅ ∏_k (Z_k ≀ S_{σ_k}), of order ∏ k^{σ_k} σ_k! = z_λ. *Finite check:* class sizes counted by brute force for n ≤ 6.

## 6. Burnside form of the series (Ex. 1.17–1.18, Thm 1.13)

*Independently proved (standard).* (1/n!)Σ_σ fix F[σ] = number of orbits (Burnside) = coefficient of xⁿ in F̃; with σ = id the only term of Z_F whose monomial involves only x₁ is fix(id)/n! = |F[n]|/n!, giving F(x). *Finite check:* both identities for all twelve species below, n ≤ 6 (≤ 5 for G, End).

Fixed-point counts, derived by hand from the definitions and then compared with brute force (all agree): E: 1; L: n! if σ = id else 0; S: z_λ (σ commutes with s); ∈: σ₁; ℘: 2^{#cycles}; X: 1 iff n = 1; 1: 1 iff n = 0; 0: 0; C: φ(k)k^{m−1}(m−1)! when type = (k^m), else 0 (φ the totient); End: ∏_k (Σ_{d | k} d·σ_d)^{σ_k}. *First-draft error, kept for the record:* the prediction for L was written as 1 for σ = id instead of n! (the coefficient of x₁ⁿ in 1/(1−x₁) is 1, and fix = coefficient × z = n!); the check caught it.

## 7. L versus S (Ex. 1.10, 1.14, 1.19)

*Independently proved.* |L[n]| = |S[n]| = n!. (a) L has one isomorphism type for each n: given linear orders s ∈ L[U], t ∈ L[V] there is exactly one bijection carrying s to t (Ex. 1.14a), the order-preserving one. (b) Permutations α ∈ S[U], β ∈ S[V] are isomorphic iff conjugate iff of equal cycle type (Ex. 1.14b), so S has p(n) types, strictly more than 1 for n ≥ 2. Hence F ≃ G ⇒ equal series (all three), and L ≄ S (Ex. 1.19d). The same count shows Par and S have equal type series (p(n) each; Ex. 1.12, witnessed n ≤ 6: a set partition's type is its block-size multiset, a permutation's its cycle type), yet Par ≄ S, because their generating series differ (Bell numbers against n!: |Par[3]| = 5, |S[3]| = 6). Equal type series is therefore strictly weaker than isomorphism, and unlike L/S it is not detected by the generating series alone.

## 8. Not done

*Unknown / open.* Exercises 1.1 (proof, beyond the finite check), 1.3–1.5, 1.7, 1.9, 1.20–1.22 and Examples 1.1–1.19 beyond their appearance here are not covered; see research/species-foundations/bll2013-ch1-denominator/coverage.tsv. D (digraphs) from Ex. 1.11 is not enumerated.
