# The two-sort cut law G(X+Y) ≅ G(X)·G(Y·L(X)): what it forces, and what pins down permutations and cycles

- **id:** `two-sort-cut-law`
- **kind:** law (a functional equation for species: a cycle-index classification, a determination theorem, a characterisation of C and of S among exponential species, and an exhaustive census of solutions through degree 5)
- **notation:** G_n = G[[n]] as an S_n-set; φ_K(M) = |Fix_K(M)| the mark of an S_n-set M at a subgroup K ≤ S_n ([mark-calculus](mark-calculus.md)). A two-sort species on (U, V), |U| = n, |V| = m, is an S_n × S_m-set; Y·L(X) is the two-sort species of one point of sort Y followed by a list of points of sort X. The **multiplicative cut law** for G with G(0) = 1 is G(X+Y) ≅ G(X)·G(Y·L(X)); the **additive cut law** for F with F(0) = 0 is F(X+Y) ≅ F(X) + F(Y·L(X)). c = |G[1]| (or |F[1]|). In a cycle index, p_j stands for x_j and a_j(G) = [p_j] Z_G = φ_{⟨j-cycle⟩}(G_j)/j. C, S = E(C), L, E as in [two-sort-species](two-sort-species.md).
- **standing:** mixed and marked per assertion. Theorems 2.1, 3.1, 4.2, 4.4 and Propositions 1.1, 4.5 are *independently proved* here. The census of §5 is *computational evidence* (exhaustive within its degree bounds). No second reader. Witness: [witness.py](../../research/structural-identities/two-sort-cut-law/witness.py), 536 checks, 0 failures, 4 of 4 named mutations detected, about 80 s ([witness-output.txt](../../research/structural-identities/two-sort-cut-law/witness-output.txt)).
- **statement:** (1) Every solution of the multiplicative cut law has cycle index Z_G = Π_{j≥1} (1 − x_j)^{−a_j}, and every solution of the additive law has Z_F = Σ_j a_j log 1/(1 − x_j), with a_j = [x_j] Z. (2) In total degree N the law prescribes, from G in degrees below N, the marks of G_N at every intransitive subgroup of S_N, and says nothing about the marks at transitive subgroups. (3) **The multiplicative law does not characterise S and L.** With |G[1]| = 1 its genuine solutions number 1, 2, 5, 7, 10 through degrees 1–5 (against 1, 2, 5, 101 through degree 4 for the one-hole law G′ ≅ L·G), and two of the seven partial solutions through degree 4 do not extend to degree 5. The simplest other solution agrees with L through degree 2 and has G_3 = 3·C_3. (4) **The additive law with one structure on a singleton characterises cycles:** F(X+Y) ≅ F(X) + F(Y·L(X)) and |F[1]| = 1 imply F ≅ C. Hence among exponential species G = E(F) with F(0) = 0 and |G[1]| = 1, the multiplicative cut law holds only for S. With |F[1]| = 2 the analogue fails: besides 2C there is a solution with F_4 = S_4/⟨(1 2)(3 4)⟩. (5) Among solutions with |G[1]| = 1, G ≅ L if and only if a_j = 0 for every j ≥ 2.
- **hypotheses:** finite species (bll-2013 Def. 1.3), identified with families of finite S_n-sets; two-sort species and their substitution as in [two-sort-species](two-sort-species.md) and [multisort-species](multisort-species.md); isomorphism of two-sort species is equality of marks on every subgroup of every S_n × S_m.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), not re-read for this record: the two-sort cycle index and plethystic substitution in each sort (Definition 3.27, (3.13)–(3.14), p. 90) and C(X+Y) = C(X) + C(Y·L(X)) (p. 92) are used with the locators recorded in [two-sort-species](two-sort-species.md) (§1 and Prop. 6.1). The question is the second open item of [cut-and-glue](https://github.com/spin-arb/species-calculus/blob/7f38f555ed222d1de0e6581a98ef0979d2a1183f/library/laws/cut-and-glue.md) §6 (open PR #71 at 7f38f555ed22, not yet on master), which also proves that L and S satisfy the multiplicative law (its Props. 4.1, 4.2). None of the theorems here is located in `bll-2013`; `bll-1998` has no freely available copy, so whether it states them is *unknown*. Application context (not a mathematical source): lmmx/mibz2@eae686b, docs/journal/2026-11-05-partitioned-walk.md, as read for cut-and-glue.
- **dependencies:** [two-sort-species](two-sort-species.md) (two-sort cycle index, plethysm, Prop. 6.1 C(X+Y) ≅ C(X) + C(Y·L(X)), Prop. 8.1 for S), cut-and-glue at 7f38f555ed22 (L(X+Y) ≅ L(X)·L(Y·L(X)); the one-hole law G′ ≅ L·G and its census), [mark-calculus](mark-calculus.md) (marks are a complete invariant), [multiplicative-species](multiplicative-species.md) §1 (the same determination argument for F(X+Y) ≅ F(X)·F(Y)), [derivative-as-restriction](derivative-as-restriction.md) (F′ as restriction to S_{n−1}). Attempts and the frozen rule: [log.md](../../research/structural-identities/two-sort-cut-law/log.md); findings: [findings.tsv](../../research/structural-identities/two-sort-cut-law/findings.tsv).

## 1. The law and its linear part

The multiplicative cut law says that cutting a G-structure on U + V immediately before every point of V, and recording the uncut part and the marked segments, can be done naturally for G. For S it is the cut of Lemma 1 in cut-and-glue (the uncut cycles, then a permutation of the markers with the segment after each); for L it is the cut of a word before each Y-letter. The additive law says the same for a species of connected pieces, whose structures either avoid V altogether or are cut entirely into marked segments.

**Proposition 1.1 (independently proved).** If G satisfies the multiplicative law then G′ ≅ c·L·G with c = |G[1]|; if F satisfies the additive law then F(0) = 0 is forced and F′ ≅ c·L.

*Proof.* Take |V| = 1. On the left, G(X+Y)[U, {v}] = G[U + {v}] with S_U acting, which is G′[U] ([derivative-as-restriction](derivative-as-restriction.md)). On the right a G(Y·L(X))-structure on (U₂, {v}) is the single block v followed by a list of all of U₂, together with one of the c structures of G on {v}; so the right side is Σ_{U₁+U₂=U} G[U₁] × L[U₂] × c = (c·L·G)[U]. In the additive case F(X)[U, {v}] = ∅, so F′ ≅ c·L; in total degree 0 the law reads F(0) = F(0) + F(0). ∎

So the multiplicative law with c = 1 contains the one-hole cut law, and cut-and-glue §5 shows that law alone has 1, 2, 5, 101 solutions through degree 4. The rest of the law (|V| ≥ 2) is the new content.

## 2. The cycle index of a solution

**Theorem 2.1 (independently proved).** If G(0) = 1 and G satisfies the multiplicative law then Z_G = Π_{j≥1} (1 − p_j)^{−a_j} with a_j = [p_j] Z_G. If F satisfies the additive law then Z_F = Σ_j a_j log 1/(1 − p_j). Conversely each of these series satisfies the corresponding cycle-index identity.

*Proof.* By Definition 3.27 and plethysm in each sort (as recorded in [two-sort-species](two-sort-species.md) §1), Z_{G(X+Y)} = Z_G(x_j + y_j) and Z_{G(Y·L(X))} = Z_G(y_j/(1 − x_j)), since Y·L(X) has cycle index y₁/(1 − x₁). Write f = log Z_G, a formal power series in the p_j with f(0) = 0 (Z_G(0) = |G[∅]| = 1). The law gives f(x + y) = f(x) + f(y/(1 − x)) coordinatewise. Apply ∂/∂y_j and set y = 0: (∂_j f)(x) = (∂_j f)(0)/(1 − x_j). So each partial derivative of f is a_j/(1 − x_j) with a_j = (∂_j f)(0) = [p_j] Z_G, and f = Σ_j a_j log 1/(1 − x_j), the constant being f(0) = 0. The additive case is the same argument applied to Z_F itself, with Z_F(0) = 0 by Proposition 1.1. Conversely log 1/(1 − x_j − y_j) = log 1/(1 − x_j) + log 1/(1 − y_j/(1 − x_j)). ∎

*Consequences.* (i) Fixed points: for σ of cycle type with m_j cycles of length j, φ_⟨σ⟩(G_n) = Π_j j^{m_j}·a_j(a_j + 1)⋯(a_j + m_j − 1); in the additive case φ_⟨σ⟩(F_n) = j^m (m − 1)!·a_j when σ has m cycles all of length j, and 0 when σ has cycles of two different lengths. (ii) The cycle index of a solution is determined by its fixed points on the single cycles of each length. For S every a_j = 1; for L, a₁ = 1 and a_j = 0 for j ≥ 2; for C, a_j = φ(j)/j. (iii) The cycle index does not determine the solution: two non-isomorphic solutions through degree 4 share a = (1, 1, 2, 1) (§5).

## 3. What the law determines degree by degree

**Theorem 3.1 (independently proved).** Let N ≥ 2. The multiplicative law in total degree N (all (n, m) with n + m = N) is equivalent to: for every intransitive K ≤ S_N, φ_K(G_N) equals a number computed from G_0, …, G_{N−1} alone. The same holds for the additive law. No condition is placed on φ_K(G_N) for transitive K.

*Proof.* For n, m ≥ 1 the right side on (U, V) involves G on U₁ ⊆ U and G on the set of blocks, which is in bijection with V, so only G_k with k ≤ max(n, m) < N. (For n = 0 or m = 0 the law is a tautology, since L(0) = 1.) Its marks at subgroups of S_n × S_m are therefore functions of the lower degrees. Every subgroup of S_n × S_m with n, m ≥ 1 is intransitive on [N], and every intransitive K ≤ S_N is conjugate into some S_n × S_m by sending a union A of K-orbits onto [n]. Marks are conjugation invariant, and two embeddings that send the same orbit union A onto [n] differ by an element of S_n × S_m, under which the right side's marks are invariant. So the law in degree N is the set of equations "φ_K(G_N) = value from (K, A)" for every intransitive K and every proper nonempty K-invariant A, and these determine φ_K(G_N) whenever they are consistent across A. ∎

**Corollary 3.2.** Given a solution through degree N − 1, its extensions to degree N are the genuine S_N-sets with the prescribed intransitive marks. Writing G_N = Σ_H c_H·S_N/H, the transitive coefficients are free nonnegative integers (marks at transitive K only see transitive H), and the intransitive coefficients are then determined by the prescribed marks; an extension exists exactly when they come out nonnegative integers. A partial solution may have no extension: either the prescribed values disagree between two choices of A, or no choice of transitive coefficients makes the rest genuine. *(Independently proved; the same mechanism as [multiplicative-species](multiplicative-species.md) §1 for F(X+Y) ≅ F(X)·F(Y).)* In the cycle index this is the statement that a_N first appears in degree N (the N-cycle generates a transitive subgroup).

## 4. Cycles, and permutations as exponential solutions

**Theorem 4.2 (independently proved).** If F(X+Y) ≅ F(X) + F(Y·L(X)) and |F[1]| = 1, then F ≅ C.

*Proof.* (a) By Proposition 1.1, F′ ≅ L, so for n ≥ 1, Res^{S_n}_{S_{n−1}} F_n is the regular S_{n−1}-set. Then F_n is transitive (its restriction already is), so F_n ≅ S_n/H_n with |H_n| = n!/(n − 1)! = n, and no element of S_{n−1} other than the identity fixes a point of S_n/H_n, so no non-identity element of any conjugate of H_n fixes the point n, and by conjugating, no non-identity element of H_n fixes any point. So H_n is a regular subgroup of S_n. Every element of a regular group of order n, of order j, is a product of n/j disjoint j-cycles. (b) For σ ∈ S_n, φ_⟨σ⟩(S_n/H) = |{g : g⁻¹σg ∈ H}|/|H| = |C_{S_n}(σ)|·|cl(σ) ∩ H|/|H|. For σ of type j^{n/j}, |C(σ)| = j^{n/j}(n/j)!, and Theorem 2.1 (i) gives φ_⟨σ⟩(F_n) = j^{n/j}(n/j − 1)!·a_j. Equating, |cl(σ) ∩ H_n| = j·a_j: **H_n has exactly j·a_j elements of order j, for every j dividing n, and this number does not depend on n.** (c) Induction on n: H₁ is trivial. If H_k is cyclic for every k < n, then for each proper divisor j of n, H_n has j·a_j = (number of elements of order j in H_j) = φ(j) elements of order j, so it has n − Σ_{j|n, j<n} φ(j) = φ(n) ≥ 1 elements of order n and is cyclic. (d) Two regular actions of isomorphic groups are isomorphic permutation groups (each is the group acting on itself by translation), so H_n is conjugate to ⟨(1 2 … n)⟩ and F_n ≅ S_n/C_n ≅ C_n. ∎

The converse is C(X+Y) ≅ C(X) + C(Y·L(X)) (source-stated, `bll-2013` p. 92; proved by cutting in [two-sort-species](two-sort-species.md) Prop. 6.1).

**Lemma 4.3 (independently proved).** For two-sort species A, B with no structures on (∅, ∅), E(A) ≅ E(B) implies A ≅ B.

*Proof.* By induction on total degree N. An E(A)-structure on (U, V) is a set of A-structures on the blocks of a partition of U + V. In total degree N it is either one block, which is A_N, or at least two blocks, each of total degree below N; the second part is a functor of A restricted to total degrees below N, so an isomorphism A_{<N} ≅ B_{<N} (induction hypothesis) induces an isomorphism of the many-block parts of E(A) and E(B) in degree N. Cancelling that common part (marks are additive and form a complete invariant), A_N ≅ B_N. ∎

**Theorem 4.4 (independently proved).** Let F be a species with F(0) = 0 and |F[1]| = 1. Then E(F) satisfies the multiplicative cut law if and only if F ≅ C, that is, if and only if E(F) ≅ S.

*Proof.* E(F)(X+Y) = E(F(X+Y)), and E(F)(X)·E(F)(Y·L(X)) = E(F(X))·E(F(Y·L(X))) = E(F(X) + F(Y·L(X))), by associativity of substitution and E(A + B) ≅ E(A)·E(B). Both inner species are genuine and empty on (∅, ∅), so Lemma 4.3 turns the multiplicative law for E(F) into the additive law for F, and Theorem 4.2 applies. Conversely S = E(C). ∎

**Proposition 4.5 (independently proved).** If G satisfies the multiplicative law with |G[1]| = 1, then G ≅ L if and only if a_j = 0 for every j ≥ 2.

*Proof.* If a_j = 0 for j ≥ 2, Theorem 2.1 gives Z_G = 1/(1 − x₁), so every non-identity permutation has no fixed point on any G_n. Every non-trivial subgroup contains a non-identity element, so its mark is 0, and G_n is a free S_n-set with n! elements (a₁ = 1), that is L_n. The converse is the cycle index of L. ∎

So within the multiplicative cut law, L is singled out by having no symmetric structures and S by being a set of connected pieces. Neither condition is a consequence of the law (§5).

## 5. Census (computational evidence)

Method: Corollary 3.2, run degree by degree with every subgroup of S_k (k ≤ 5) enumerated, tables of marks, and the right-hand sides computed by enumerating the invariant data (an invariant U₁ ⊆ U and an invariant assignment of the points of U ∖ U₁ to lists indexed by V). Every solution found is re-verified against the law at every (n, m) and against the cycle-index form of Theorem 2.1.

| law | c | solutions through degree 1, 2, 3, 4, 5 | partial solutions with no extension |
|---|---|---|---|
| multiplicative | 1 | 1, 2, 5, 7, 10 | 2 at degree 5 |
| multiplicative | 2 | 1, 4, 52, 486 (to degree 4) | 9 at degree 4 |
| additive | 1 | 1, 1, 1, 1, 1 (C only, as Theorem 4.2 says) | none |
| additive | 2 | 1, 2, 2, 2, 2 | 1 at degree 4 |
| additive | 3 | 1, 2, 4, 4 (to degree 4) | 2 at degree 4 |

**Multiplicative, c = 1, through degree 5.** The values (a₁, …, a₅) are (1,0,0,0,0) = L; (1,0,0,0,4); (1,0,2,0,0); (1,1,0,0,0); (1,1,0,0,2); (1,1,0,1,0); (1,1,0,1,1); (1,1,0,1,2); (1,1,1,1,1) = S; (1,1,1,1,2). All a_j are integers. The two partial solutions through degree 4 with no extension both have a = (1, 1, 2, 1); they are not isomorphic to each other (both have G_3 = 2·S_3/S_3 + 2·S_3/C_3; their degree-4 parts are 2·S_4/S_4 + 2·S_4/D_4 + 2·S_4/C_3 and 2·S_4/S_4 + S_4/A_4 + S_4/⟨(1 2), (3 4)⟩ + S_4/C_4 + S_4/C_3, where D_4 is the transitive dihedral group of order 8 and C_3 fixes a point; witness-output.txt labels the classes by order, with t for transitive), so the cycle index does not determine a solution even through degree 4. The solution (1,0,2,0,0) has G_k = L_k for k ≤ 2, G_3 = 3·C_3 (three copies of the two cyclic orders), G_4 = 3·S_4/C_3 and G_5 = 3·S_5/C_3, with C_3 the 3-cycle subgroup fixing the remaining points; through degree 5 this is L·(1 + 3·C₃ − X³) as a virtual species. Every solution above is a genuine species satisfying the law through total degree 5; whether each extends to all degrees is *unknown*.

**Additive, c = 2.** Besides 2C there is F with F_k = 2C_k for k ≤ 3 and k = 5, and F_4 = S_4/⟨(1 2)(3 4)⟩ (twelve structures, a₄ = 0, against 2·C_4 with a₄ = 1). Its restriction to S_3 is two regular orbits, as Proposition 1.1 requires. So Theorem 4.2 does not extend to c = 2 with c·C: step (a) of its proof fails, since F_n need no longer be transitive.

*Mutations* (each detected): E in place of L in Y·L(X); nonempty lists L₊ in place of L; S tested against the additive law; the factor G(X) dropped from the right side.

## 6. Reading for in-block parallel decoding (interpretation, not source-stated)

In mibz2's partitioned inverse-BWT walk the decoder relies on two things at once: that the LF permutation can be cut before every start row and reassembled from the segments (the cut law), and that the permutation is a set of cycles. Theorem 4.4 says these two together determine the structure: among species made of connected pieces with one structure on a point, only permutations can always be cut before an arbitrary set of markers and glued back. The cut law by itself, read as an equation between counts or even between species, admits other solutions (§5), and they differ from S already in which structures have symmetries. Nothing here measures the decoder.

## 7. Open

- Whether every a_j of a multiplicative solution is an integer (true in every solution found).
- Which partial solutions extend to all degrees, and closed descriptions of the solutions other than L and S (for instance whether (1,0,2,0,0) continues as a product of L with a species built from 3-cycles).
- The additive law for c ≥ 2: whether every solution is, degree by degree, a sum of c transitive or free pieces of the kind found above.
- Weighted forms (a weight per cut cycle, as in cut-and-glue Cor. 3.2) and the unlabelled-marker form.
