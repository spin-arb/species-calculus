# Preorders as orders of blocks: Preo ≅ Ord(E₊)

- **id:** `preorder-quotients`
- **kind:** law (a natural isomorphism with its inverse, its three series, the inverse series through the plethystic inverse of E₊, the subspecies it transports, a three-level composite and the derivative)
- **notation:** Preo[U] is the set of preorders on U (reflexive, transitive relations ≤), Ord[U] the set of orders (antisymmetric preorders), E₊ the species of non-empty sets, L₊ of non-empty linear orders, Red the reduced orders of [substitution-exercises](substitution-exercises.md) §10 (orders with no series cover). For a preorder R, x ~ y means x ≤ y and y ≤ x. Z_F, F(x), F̃(x) are the cycle index, labelled and type series (bll-2013 §1.2). Λ denotes the power-sum series Σ_{k≥1} μ(k)/k · log(1 + x_k), μ the Möbius function.
- **standing:** mixed, marked on each assertion. No second reader.
- **statement:** (1) **Isomorphism.** The map Φ sending a preorder to its partition into ~-classes with the induced order on the classes is a natural isomorphism Preo ≅ Ord(E₊), inverse Ψ(π, ⪯) = {(x, y) : [x] ⪯ [y]}; it commutes with order reversal. (2) **Series.** The source's a)–c) hold (Theorem 2.15), and the naive type rule Õrd(x/(1 − x)) is wrong (10 against 9 types at n = 3). (3) **Inverse.** Λ is the two-sided plethystic inverse of Z_{E₊}, so Z_Ord = Z_Preo(Λ, Λ∘x₂, …), Ord(x) = Preo(log(1 + x)), |Ord[n]| = Σ_k s(n, k)|Preo[k]| with s the signed Stirling numbers of the first kind, and Õrd(x) = Z_Preo evaluated at x_j ↦ Σ_k μ(k)/k · log(1 + x^{jk}). (4) **Subspecies.** For every subspecies S ⊆ Ord, Φ restricts to an isomorphism between the preorders whose quotient lies in S and S(E₊): equivalence relations are E(E₊) = Par (2.17), total preorders are L(E₊) = Bal (2.16), connected preorders are Ord^c(E₊). (5) **Composite.** Preo ≅ Red(L₊(E₊)), and L₊(E₊) is the species of non-empty total preorders: a preorder is a reduced order of blocks each carrying a non-empty total preorder. (6) **Derivative.** Preo′ ≅ Ord′(E₊)·E, by an explicit natural map (the class of the extra point).
- **hypotheses:** species of structures (finite sets, bijections). E₊[∅] = ∅, so Ord(E₊) is defined (Def. 2.14) with no hypothesis on Ord. The series identities of (3) are identities of formal power series; no virtual-species isomorphism Ord ≅ Preo(E₊^{⟨−1⟩}) is claimed (virtual species are not treated here).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, re-fetched and verified 2026-12-08), read in extracted text (`pdftotext -layout`; printed page = PDF leaf − 4); p. 42 image-read at 90 dpi. Example 2.21 and Figure 2.13 (p. 42); Theorem 2.15 (p. 39); Example 2.18 and (2.16) Bal = L∘E₊, (2.17) Par = E(E₊) (p. 40); (2.15)-type connected-component identities (pp. 41–42); Proposition 2.25 (p. 44); the combinatorial chain rule (F∘G)′ = (F′∘G)·G′ for G(0) = 0 (p. 46, Figure 2.21 p. 47); Exercise 2.28 (p. 66). `bll-1998`: not accessible to this participant; whether and where it states Example 2.21 is *unknown*.
- **dependencies:** [substitution-exercises](substitution-exercises.md) §10 (Ord ≅ Red(L₊), series covers); [derivative-calculus](derivative-calculus.md) (chain rule); [sum-and-product](sum-and-product.md) (Bal, Par). Evidence: [research/structural-operations/preorder-quotients/](../../research/structural-operations/preorder-quotients/) (log.md, findings.tsv, witness.py, witness-output.txt: 37 745 checks, 0 failures).

## 0. What the source states

*Source-stated (p. 42).* Example 2.21 asserts Preo = Ord(E₊), "since every preorder induces, in a natural manner, an order on an appropriate quotient set" (Figure 2.13, an uncaptioned picture of a preorder and its order of classes), says that computing Preo(x), Ord(x), their type series and cycle indices "is an open problem", and states a) Preo(x) = Ord(eˣ − 1), b) P̃reo(x) = Z_Ord(x/(1 − x), x²/(1 − x²), …), c) Z_Preo = Z_Ord(e^{x₁ + x₂/2 + ⋯} − 1, e^{x₂ + x₄/2 + ⋯} − 1, …). *Located observation (image-checked).* The text says these follow from "Theorem 2"; the manuscript has no Theorem 2, and the theorem meant is Theorem 2.15 (p. 39), the series of a substitution. No proof of the isomorphism is given beyond the sentence and figure.

## 1. The natural isomorphism

*Independently proved.* Let R be a preorder on U. The relation ~ is an equivalence (reflexive by reflexivity of R, symmetric by definition, transitive by transitivity of R). Its classes are non-empty and partition U, so they form a Par-structure π = U/~. On π put [x] ⪯ [y] iff x ≤ y. This is well defined: if x ~ x′ and y ~ y′ then x′ ≤ x ≤ y ≤ y′. It is reflexive and transitive because R is, and antisymmetric because [x] ⪯ [y] ⪯ [x] means x ~ y. So Φ(R) = (π, ⪯) is an Ord(E₊)-structure on U: a partition of U, a non-empty-set structure on each block (there is only one) and an order on the set of blocks (Def. 2.14).

Inverse: given a partition π of U and an order ⪯ on π, Ψ(π, ⪯) = {(x, y) : [x]_π ⪯ [y]_π}. It is reflexive and transitive because ⪯ is. Its ~-classes are the blocks of π: x ~ y iff [x] ⪯ [y] ⪯ [x] iff [x] = [y] by antisymmetry of ⪯. Hence Φ(Ψ(π, ⪯)) = (π, ⪯), the induced order being ⪯ by construction. Conversely Ψ(Φ(R)) relates x to y iff [x] ⪯ [y] iff x ≤ y, so Ψ∘Φ = id.

Naturality: for a bijection σ : U → V, both maps are defined from ≤ and set membership only, so Φ(σ·R) = σ·Φ(R), where σ acts on the right by transporting the partition blockwise and the order on blocks along the induced bijection U/~ → V/σ~.

Boundaries: U = ∅ gives the empty preorder ↔ the empty partition with the empty order (one structure each, Ord[∅] = {∅}). |U| = 1: one preorder ↔ one block with the one-point order. Orders are exactly the preorders all of whose classes are singletons, so Ord ↪ Preo is Φ⁻¹ of Ord(X) ⊆ Ord(E₊).

Duality: the reversed preorder R^op (x ≤′ y iff y ≤ x) has the same classes and the reversed order of classes, so Φ(R^op) = (π, ⪯^op); Φ intertwines the reversal involutions of Preo and Ord.

*Computational evidence.* Preorders and orders were enumerated by one-point extension (adding a point with a down-closed set D below it and an up-closed set U above it, D × U ⊆ R; an order iff D ∩ U = ∅), agreeing with brute force over all relations for n ≤ 4. Ord(E₊)-structures were built independently as (set partition, order on the blocks). Φ is a bijection onto them with Ψ its inverse for n ≤ 5, natural on all of S_n for n ≤ 4 and on the generators (12) and (12⋯n) for n = 5; reversal commutes for n ≤ 4.

## 2. The three series

*Independently proved.* E₊(0) = 0, so Theorem 2.15 applies: Z_{Ord(E₊)} = Z_Ord∘Z_{E₊} with Z_{E₊} = exp(Σ_k x_k/k) − 1, which with x_k ↦ x_k, x_{2k}, … in the k-th argument is c). Setting x₁ = x and x_k = 0 (k ≥ 2) gives a), since Z_{E₊}(x, 0, …) = eˣ − 1; setting x_k = x^k gives b), since exp(Σ_j x^{kj}/j) − 1 = 1/(1 − x^k) − 1 = x^k/(1 − x^k). The isomorphism of §1 transfers these to Preo.

*Independently proved (the naive type rule fails).* Õrd(Ẽ₊(x)) = Õrd(x/(1 − x)) counts pairs (type of order, a block size at each point of a representative), without identifying size assignments exchanged by automorphisms of the order. At n = 3 it gives 10 against 9 preorder types: the two-point antichain with block sizes (1, 2) and (2, 1) is counted twice. b) needs Z_Ord, not Õrd.

*Computational evidence.* For n ≤ 6 the enumeration gives |Preo[n]| = 1, 1, 4, 29, 355, 6942, 209527, |Ord[n]| = 1, 1, 3, 19, 219, 4231, 130023, preorder types 1, 1, 3, 9, 33, 139, 718 and order types 1, 1, 2, 5, 16, 63, 318 (types also counted by canonical forms, independent of Burnside, for n ≤ 5). a)–c) hold exactly to degree 6 with Z_Preo, Z_Ord computed as fixed-point counts by cycle type. The naive rule gives 1, 1, 3, 10, 38, 166, 854. A mutated c), with x_k/(1 − x_k) (the series of L₊) in place of Z_{E₊}, is detected. These counts are computed here and not compared with any external table; as the source says, no closed form is known to this record.

## 3. Recovering Ord from Preo

*Independently proved.* Λ = Σ_{k≥1} μ(k)/k · log(1 + x_k) is a two-sided plethystic inverse of Z_{E₊}. One side: Z_{E₊}∘Λ = exp(Σ_j (1/j) Λ(x_j, x_{2j}, …)) − 1 = exp(Σ_j Σ_k μ(k)/(jk) log(1 + x_{jk})) − 1 = exp(Σ_m (1/m) log(1 + x_m) Σ_{k|m} μ(k)) − 1 = exp(log(1 + x₁)) − 1 = x₁, since Σ_{k|m} μ(k) = [m = 1]. Both series have zero constant term and linear part x₁ (Λ's x₁-part is log(1 + x₁)), so plethysm by Z_{E₊} is invertible on series without constant term and the one-sided inverse is two-sided. By associativity of plethysm and §2 c), Z_Ord = Z_Ord∘(Z_{E₊}∘Λ) = (Z_Ord∘Z_{E₊})∘Λ = Z_Preo∘Λ. Specialising: x₁ = x, x_k = 0 turns Λ into log(1 + x), so Ord(x) = Preo(log(1 + x)), and since log(1 + x)^k/k! = Σ_n s(n, k) xⁿ/n!, |Ord[n]| = Σ_k s(n, k) |Preo[k]|; x_j = x^j gives Õrd(x) = Z_Preo(Λ₁(x), Λ₂(x), …) with Λ_j(x) = Σ_k μ(k)/k · log(1 + x^{jk}). So each of the three series of Preo determines the corresponding series of Ord and conversely (the type series through the cycle index only).

*Computational evidence.* Z_{E₊}∘Λ = x₁ = Λ∘Z_{E₊}, Z_Ord = Z_Preo∘Λ, Ord(x) = Preo(log(1 + x)), the Stirling form and the type identity, all exactly to degree 6.

*Not claimed.* Λ has negative coefficients; reading it as the cycle index of a virtual species E₊^{⟨−1⟩} with Ord ≅ Preo(E₊^{⟨−1⟩}) would need substitution into virtual species, which this record does not treat (*unknown* here).

## 4. Subspecies travel through Φ

*Independently proved.* Let S ⊆ Ord be a subspecies (S[U] ⊆ Ord[U], closed under transport). Then S(E₊) ⊆ Ord(E₊) is a subspecies, and Φ restricts to a natural isomorphism Preo_S ≅ S(E₊), where Preo_S[U] is the set of preorders on U whose order of classes lies in S[U/~]: Φ(R) lies in S(E₊) exactly when its order on blocks lies in S, and S being closed under transport makes the condition independent of how the blocks are named. Instances:

- S = antichains (the subspecies E of Ord): R/~ is discrete iff R is symmetric, i.e. an equivalence relation, so equivalence relations ≅ E(E₊) = Par, which is (2.17) (p. 40).
- S = chains (total orders, the subspecies L of Ord): total preorders ≅ L(E₊) = Bal, the ballots of Example 2.18 and (2.16) (p. 40): a total preorder is an ordered partition into classes.
- S = connected orders (comparability graph connected): connected preorders Preo^c ≅ Ord^c(E₊). With Preo ≅ E(Preo^c) and Ord ≅ E(Ord^c) (decomposition into connected components), this is the image of E(Ord^c)(E₊) ≅ E(Ord^c(E₊)) under associativity of substitution: Φ respects components because a class lies in one component.

*Computational evidence.* For each of the three, Z_{S(E₊)} = Z_S∘Z_{E₊} against fixed-point counts of the preorders with quotient in S, to degree 6; labelled counts 1, 1, 2, 5, 15, 52, 203 (Bell), 1, 1, 3, 13, 75, 541, 4683 (ordered partitions), 0, 1, 3, 19, 233, 4851, 158175 (connected); equivalence relations and total preorders counted directly; Preo = E(Preo^c), Ord = E(Ord^c), Preo^c = Ord^c(E₊) as cycle indices to degree 6.

## 5. Three levels: Preo ≅ Red(L₊(E₊))

*Independently proved.* By [substitution-exercises](substitution-exercises.md) §10 a), Ord ≅ Red(L₊) (collapse of series covers). Substituting E₊ (Def. 2.14 is functorial in the outer species, so an isomorphism F ≅ G gives F(E₊) ≅ G(E₊)) and using associativity of substitution: Preo ≅ Ord(E₊) ≅ Red(L₊)(E₊) ≅ Red(L₊(E₊)). By §4, L₊(E₊) is the species of non-empty total preorders. Reading the composite: from a preorder take the order of classes, collapse its maximal series-cover chains into blocks; the result is a reduced order on blocks, and each block of U (the union of the classes in a collapsed chain) carries the total preorder given by that chain of classes. The composite cannot be shortened to Red applied to E₊ alone: collapse needs a total order inside each block, which classes alone do not supply.

*Computational evidence.* Reduced orders enumerated directly (no series cover): 1, 1, 1, 7, 75, 1531, 50673 labelled, 1, 1, 1, 3, 8, 30, 150 types, agreeing with the earlier record's counts; Z_Ord = Z_Red∘Z_{L₊}, Z_{L₊(E₊)} = Z of non-empty total preorders and Z_Preo = Z_Red∘Z_{L₊(E₊)}, to degree 6.

## 6. The derivative

*Independently proved.* By the chain rule for G(0) = 0 (p. 46) with E₊′ = E, Preo′ ≅ Ord′(E₊)·E. Explicit natural map: a Preo′-structure on U is a preorder on U + {∗}. Let S = {x ∈ U : x ~ ∗} (an E-structure) and W = U ∖ S. The classes of the preorder other than [∗] partition W, and the order of classes is an order on (W/~) + {[∗]}, i.e. an Ord′-structure on the set of blocks of W with [∗] as the extra point; together with the partition this is an Ord′(E₊)-structure on W. The pair (S, that structure) is a (Ord′(E₊)·E)-structure on U. Inverse: rebuild the class of ∗ as S + {∗} and read the order. Both steps use only ≤ and the distinguished point, so the map is natural.

*Computational evidence.* ∂Z_Preo/∂x₁ = (∂Z_Ord/∂x₁ ∘ Z_{E₊})·Z_E below degree 6, and |Preo[n + 1]| = Σ_k C(n, k) |Ord′(E₊)[n − k]| for n ≤ 5, with |Ord′(E₊)[m]| = Σ over partitions of [m] into j blocks of |Ord[j + 1]|.

## 7. What remains open

*Unknown here.* The source calls the computation of the six series open; this record computes them only to n = 6 by enumeration and adds no closed form or recurrence. Whether `bll-1998` treats preorders, and whether it states §§3–6, is unknown. No second reader.
