# Polarization operators: X_i ∂/∂X_j recolours one point, and the k² recolourings satisfy the gl_k relations up to natural isomorphism

- **id:** `polarization-operators`
- **kind:** law (a family of operators on weighted k-sort species, their combinatorial interpretation, their commutation relations as natural isomorphisms, their series, and their integrated action)
- **notation:** A k-set U = (U₁, …, U_k) with total size |U| and multidegree n = (|U₁|, …, |U_k|); e_i the i-th unit vector; S_n = S_{n₁} × … × S_{n_k}, the group of multibijections of U. ∂_j F[U] = F[U₁, …, U_j + {∗_j}, …, U_k] (`bll-2013` p. 89). **E_ij F := X_i · ∂_j F**, the *polarization operator*, for 1 ≤ i, j ≤ k; E_ii F = F^{•i} is pointing in sort i (p. 89). For v ∈ U_i, U^{v: i→j} is U with v removed from U_i and added to U_j; for A ⊆ U_i, U^{A: i→j} likewise. F∘Δ = F(X, …, X) is the diagonal unisort species. Z_F, F(x), F̃(x) are the cycle index, generating and type series (Definition 3.27, p. 90, with one family x_{i,1}, x_{i,2}, … of variables per sort). δ is the Kronecker delta.
- **standing:** mixed, marked on each assertion. No second reader.
- **statement:** (1) E_ij F is naturally isomorphic to the species of *recoloured* F-structures: a point v of sort i and an F-structure on U^{v: i→j}, in which v occupies sort j (§1). This interprets `bll-2013` Ex. 3.22: (a) Σ_i E_ii F is total pointing; (b) X₂ ∂F/∂X₁ lets one point of sort 2 act as a point of sort 1; (c) Σ_{i≠j} E_ij F is F with one point placed in a sort other than its own. On the diagonal, (Σ_{i≠j} E_ij F)∘Δ ≅ (k − 1)·(F∘Δ)^•. (2) The E_ij satisfy the gl_k relations as natural isomorphisms in subtraction-free form,
  **E_ij E_kl F + δ_il E_kj F ≅ E_kl E_ij F + δ_jk E_il F,**
  by one explicit map that swaps the order in which two distinct points are recoloured and merges two recolourings of the same point (§2). Total pointing commutes with every E_kl. With Leibniz, the E_ij act on k-sort species by derivations satisfying [E_ij, E_kl] = δ_jk E_il − δ_il E_kj. (3) Z_{E_ij F} = x_{i,1} ∂Z_F/∂x_{j,1} and E_ij F(x) = x_i ∂F(x)/∂x_j, but the type series of E_ij F is not determined by that of F (§3). (4) On the component F_n of multidegree n, E_ii F_n ≅ n_i·F_n holds for labelled series always, and on species exactly when every multibijection that fixes an F_n-structure fixes U_i pointwise; the cycle-index and type-series versions of the identity hold under exactly the same condition (§4). (5) For i ≠ j, F(…, X_j + X_i, …) ≅ Σ_m D^{(m)}_{ij} F, where the *divided power* D^{(m)}_{ij} F recolours an unordered m-set of points of sort i into sort j. Then (E_ij)^m F ≅ L_m ×_A D^{(m)}_{ij} F (a linear order on the recoloured set A), and (E_ij)^m F ≅ m!·D^{(m)}_{ij} F holds exactly when every multibijection that fixes a D^{(m)}-structure fixes its recoloured set pointwise. So the species form of exp(E_ij) is Σ_m D^{(m)}_{ij}, not Σ_m (E_ij)^m/m! (§5).
- **hypotheses:** weighted k-sort species of finite structures (Definition 3.24, p. 87), weights in a commutative ring; the weight of an E_ij F-structure is that of the F-structure it carries (p. 89). The equivalences of §4 and the criterion of §5 (c) additionally need weights for which a non-empty set of structures has a non-zero total weight (unweighted species, or weights in a commutative monoid with series in its monoid ring); every species-level statement is weight-wise. Series identities are identities of formal power series.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text, not image-checked; printed page = PDF leaf − 4. Definition 3.24 (p. 87, weighted multisort species); §3.2.2 p. 89 (partial derivatives ∂/∂X_i by an added point ∗_i, with the weight of the F-structure; the pointings F^{•i} = X_i ∂F/∂X_i); Definition 3.27 (p. 90); Exercise 3.22 (p. 106); Exercise 3.31 (pp. 108–109, the two-sort Taylor formula, for comparison in §5). `bll-1998` is not accessible to this participant; its locators are unknown.
- **dependencies:** [multisort-species](multisort-species.md) §1 (multisort species as S_n-sets, types as orbits) and §2 (the earlier interpretation of Ex. 3.22, which §1 here completes and checks); [derivative-calculus](derivative-calculus.md) §1 (sum and Leibniz rules) and Theorem 8.1 (a) (Z_{∂_i F} = ∂Z_F/∂x_{i,1} for weighted k-sort species); [species-differential-operators](species-differential-operators.md) (unisort F(D), the Weyl relation and the Taylor formula of Ex. 3.31, which §5 parallels in the sort-shift form). Finite checks: [witness.py](../../research/enrichment-and-transport/polarization-operators/witness.py) with output [witness-output.txt](../../research/enrichment-and-transport/polarization-operators/witness-output.txt); range in §6.

Exercise statements are source-stated; their solutions and everything else here are this record's.

## 0. Source statements

*Source-stated.* `bll-2013` p. 89: for a k-sort species F = F_w(X₁, …, X_k), (∂F/∂X_i)[U₁, …, U_k] = F[U₁, …, U_i + {∗_i}, …, U_k], with the weight of the F-structure; "the usual rules of differential calculus remain valid"; there are k pointings F^{•i} = X_i ∂F/∂X_i. Exercise 3.22 (p. 106): for F = F(X₁, …, X_k), interpret combinatorially (a) Σ_{i=1}^k X_i ∂F/∂X_i, (b) X₂ ∂F/∂X₁, (c) Σ_{i≠j} X_i ∂F/∂X_j. In the pages read, the source does not name the operators X_i ∂/∂X_j, does not compose them and states no commutation relation.

## 1. The recolouring model and Ex. 3.22

**Proposition 1.1** *(independently proved).* For all i, j (i = j included), E_ij F is naturally isomorphic to the species Rec_ij F with
Rec_ij F[U] = {(v, s) : v ∈ U_i, s ∈ F[U^{v: i→j}]},
weight w(v, s) = w(s), and transport (v, s) ↦ (σ_i(v), F[σ^{v}](s)), where σ^{v} is the multibijection U^{v: i→j} → V^{σ(v): i→j} that agrees with σ on every element (v now counted in sort j).

*Proof.* X_i·∂_j F[U] = Σ over splits of U into a singleton {v} of sort i and the rest, of ∂_j F[U − v] = F[(U − v) + ∗_j]. Let φ(v, s) = (v, F[β_v](s)), where β_v : (U − v) + ∗_j → U^{v: i→j} is the multibijection that is the identity on U − v and sends ∗_j to v; it is sort-preserving because both ∗_j and v (in U^{v: i→j}) are in sort j. φ is a bijection with inverse (v, t) ↦ (v, F[β_v⁻¹](t)). Weights agree because transports preserve weight. For a multibijection σ : U → V, σ^{v} ∘ β_v = β_{σ(v)} ∘ (σ|_{U−v} + id_{∗_j}), so functoriality of F gives φ ∘ (E_ij F)[σ] = (Rec_ij F)[σ] ∘ φ. ∎

For i = j, U^{v: i→i} = U and Rec_ii F is pointing at a point of sort i, recovering F^{•i} (p. 89).

**Ex. 3.22, solved** *(independently proved, as consequences of Proposition 1.1).*

- (a) Σ_i E_ii F ≅ F^•, the *total pointing*: an F-structure with one distinguished point of any sort, (v, s) with v ∈ U₁ + … + U_k. Hence the labelled count is multiplied by |U|: |Σ_i E_ii F[U]|_w = |U|·|F[U]|_w.
- (b) X₂ ∂F/∂X₁ = E₂₁ F: a point v of sort 2 together with an F-structure in which v plays the role of a point of sort 1. For example, with F the species of graphs on points of two sorts, a structure is a graph on U₁ + U₂ in which one vertex of sort 2 is marked and counted, for F's purposes, as of sort 1; with F = Sur(X, Y) (surjections from sort X onto sort Y) and the sorts read X = X₁, Y = X₂, a structure is a surjection from U₁ + {v} onto U₂ − {v}, v of sort Y.
- (c) Σ_{i≠j} E_ij F: an F-structure in which exactly one point v sits in a sort j different from its own sort i. Equivalently, an F-structure on a k-set obtained from U by moving one point to another sort, together with the memory of which point moved and where from.

**Proposition 1.2** *(independently proved).* On the diagonal, (Σ_{i≠j} E_ij F)∘Δ ≅ (k − 1)·(F∘Δ)^•, and Σ_{i,j} (E_ij F)∘Δ ≅ k·(F∘Δ)^•.

*Proof.* A structure of (Σ_{i≠j} E_ij F)∘Δ on a set V is a colouring c : V → [k], a point v, a colour j ≠ c(v), and an F-structure s on the fibres of c after v is moved to colour j. Let c′ be c with c′(v) = j. Send the structure to (r, v, (c′, s)), where r ∈ {0, …, k − 2} is the rank of c(v) in [k] ∖ {j}. The inverse restores c(v) as the r-th element of [k] ∖ {c′(v)}. Transport along a bijection of V acts on points and not on colours, so the map is natural; weights are those of s. The second statement adds Σ_i (E_ii F)∘Δ ≅ (F∘Δ)^•, which is (a) on the diagonal. ∎

The rank r is a choice, but it uses only the colours, which transport does not move, so the isomorphism is natural. On generating series, Proposition 1.2 is the chain-rule identity Σ_j ∂_j F(x, …, x) = d/dx F(x, …, x), multiplied by (k − 1)x.

## 2. The gl_k relations

**Theorem 2.1** *(independently proved).* For all i, j, k, l ∈ [k] and every weighted k-sort species F there is a natural, weight-preserving isomorphism
E_ij E_kl F + δ_il E_kj F ≅ E_kl E_ij F + δ_jk E_il F.

*Proof.* Work in the recolouring model. A structure of E_ij E_kl F on U is (w, (v, s)): first w ∈ U_i moved from sort i to sort j, giving U′ = U^{w: i→j}; then v ∈ U′_k moved from k to l; s an F-structure on the result. Two cases.

- *v ≠ w.* Then v ∈ U_k and the two moves commute: s lives on U with w moved i→j and v moved k→l. Send (w, (v, s)) ↦ (v, (w, s)), a structure of E_kl E_ij F (first v moved k→l, then w ∈ U_i ∖ {v} moved i→j).
- *v = w.* This needs w ∈ U′_k, so j = k; w has moved i → j → l, and (w, s) is a structure of E_il F. This is the term δ_jk E_il F on the right.

So E_ij E_kl F ≅ δ_jk E_il F + D, where D is the species of structures with two distinct points recoloured (w: i→j, v: k→l). By the same analysis with the roles exchanged, E_kl E_ij F ≅ δ_il E_kj F + D. Adding δ_il E_kj F to the first and δ_jk E_il F to the second gives the theorem. The map is explicit: (w, (v, s)) ↦ (v, (w, s)) when v ≠ w, (w, (w, s)) ↦ (w, s) ∈ δ_jk E_il F, and (v, s) ∈ δ_il E_kj F ↦ (v, (v, s)) ∈ E_kl E_ij F (v moved k → l = i → j). Every case only renames which recolouring is applied first, so it commutes with transport and keeps s, hence its weight. ∎

When i = j = k = l the relation reads E_ii E_ii F + E_ii F ≅ E_ii E_ii F + E_ii F (pointing twice: the same point or two distinct points), which is trivially true; the content is in the mixed cases, e.g. E₁₂E₂₁F + E₁₁F ≅ E₂₁E₁₂F + E₂₂F (k = 2): moving a point 2 → 1 and then a point 1 → 2, or the reverse, differ only by the cases where the same point travels and returns.

**Corollary 2.2** *(independently proved).* (a) Total pointing commutes with every polarization operator: (E_kl F)^• ≅ E_kl(F^•), by (p, (v, s)) ↦ (v, (p, s)), since recolouring does not change the underlying set of points. (b) Each E_ij is a derivation of the product: E_ij(F·G) ≅ (E_ij F)·G + F·(E_ij G), by the Leibniz rule for ∂_j ([derivative-calculus](derivative-calculus.md) §1) followed by X_i·(−). (c) Since each E_ij preserves isomorphism and sums, it extends additively to virtual k-sort species, and on them [E_ij, E_kl] = δ_jk E_il − δ_il E_kj exactly. So the E_ij give an action of the Lie algebra gl_k(ℤ) on the ring of virtual k-sort species by derivations, and Theorem 2.1 is its subtraction-free, natural-isomorphism form on actual species. The Euler operator Σ_i E_ii is central, by (a).

(c) is a formal consequence of Theorem 2.1 and (b). It is not separately witnessed.

## 3. Series

**Proposition 3.1** *(independently proved).* Z_{E_ij F} = x_{i,1} ∂Z_F/∂x_{j,1}, and E_ij F(x) = x_i ∂F(x)/∂x_j for the generating series. The type series is E_ij F̃(x) = x_i · (∂Z_F/∂x_{j,1})(x_{l,m} := x_l^m), which is not a function of F̃ alone.

*Proof.* Z_{∂_j F} = ∂Z_F/∂x_{j,1} for weighted k-sort species is [derivative-calculus](derivative-calculus.md) Theorem 8.1 (a); Z_{X_i·G} = x_{i,1} Z_G is the product rule for cycle indices; generating and type series are the specialisations x_{l,1} := x_l, x_{l,m} := 0 for m ≥ 2, and x_{l,m} := x_l^m. For the last claim: E₂(X₁) and X₁² (two-element sets and linear orders of sort 1) both have type series x₁². But E₂₁E₂(X₁) = X₂·X₁ has one type on a 1 + 1-set, while E₂₁X₁² ≅ 2X₂·X₁ has two. ∎

The finite check computes cycle indices independently, as fixed-point averages over all multibijections, and compares orbit counts with the coefficient sums of the operator image (§6).

## 4. When the Euler operator multiplies by the degree

On generating series, x_i ∂/∂x_i multiplies the coefficient of x^n by n_i, so E_ii F_n and n_i·F_n always have the same labelled series (by §1 (a), |E_ii F[U]|_w = n_i·|F[U]|_w). The species are rarely isomorphic.

**Theorem 4.1** *(independently proved).* Let F_n be the component of F of multidegree n, with n_i ≥ 1, under the hypothesis on weights. The following are equivalent:
1. *sort-i freeness:* every multibijection σ ∈ S_n that fixes an F_n-structure fixes U_i pointwise;
2. E_ii F_n ≅ n_i·F_n as weighted species;
3. Z_{E_ii F_n} = n_i Z_{F_n};
4. E_ii F_n and n_i·F_n have the same type series.

*Proof.* Decompose F_n into S_n-orbits, each of constant weight; an orbit with stabiliser H is S_n/H. By §1, E_ii F_n[U] = U_i × F_n[U] with the diagonal action. For one orbit, U_i × S_n/H ≅ Σ over the H-orbits O on U_i of S_n/H_v (v ∈ O, H_v its stabiliser in H). So the number of types of E_ii F_n in that weight class is Σ_orbits (number of H-orbits on U_i) ≤ n_i·(number of orbits), with equality iff every H acts trivially on U_i. That is (4) ⇔ (1). If (1) holds, each H_v = H and there are n_i H-orbits on U_i, so U_i × S_n/H ≅ n_i·S_n/H, giving (2); (2) ⇒ (3) ⇒ (4) always (the cycle index of an isomorphic species is the same, and the type series is its specialisation). ∎

A direct proof of (3) ⇔ (1): by Proposition 3.1, x_{i,1} ∂Z/∂x_{i,1} multiplies the term of σ by c₁(σ_i), so (3) says (c₁(σ_i) − n_i)·|Fix F_n[σ]|_w = 0 for all σ, i.e. no σ with σ_i ≠ id fixes a structure.

**Consequences** *(independently proved).* (a) Unisort: F_n^• ≅ n·F_n iff S_n acts freely on F[n], iff F_n ≅ m·X^n for some m. So the species-level form of the Euler identity x F′(x) = Σ n f_n xⁿ/n! fails for E₂, C₃, graphs, and every species with a symmetric structure. (b) L(X₁)·E(X₂) satisfies the criterion in sort 1 and fails it in sort 2 for n₂ ≥ 2. (c) The total Euler operator Σ_i E_ii F_n ≅ |n|·F_n iff F_n is free (no non-identity multibijection fixes a structure), by applying the theorem in each sort.

## 5. The integrated action: divided powers

For i ≠ j, substituting X_j + X_i for X_j lets points of sort i enter F in sort j.

**Proposition 5.1** *(independently proved).* Let i ≠ j and define D^{(m)}_{ij} F[U] = {(A, s) : A ⊆ U_i, |A| = m, s ∈ F[U^{A: i→j}]}, weight w(s), with the obvious transport. Then:
(a) F(X₁, …, X_j + X_i, …, X_k) ≅ Σ_{m≥0} D^{(m)}_{ij} F, with D^{(0)} F = F and D^{(1)}_{ij} F ≅ E_ij F;
(b) (E_ij)^m F ≅ L_m ×_A D^{(m)}_{ij} F, the species of D^{(m)}-structures (A, s) with a linear order of A;
(c) the labelled series satisfy |(E_ij)^m F[U]|_w = m!·|D^{(m)}_{ij} F[U]|_w, and (E_ij)^m F ≅ m!·D^{(m)}_{ij} F holds iff every multibijection that fixes a D^{(m)}-structure (A, s) fixes A pointwise.

*Proof.* (a) A structure of F(G₁, …, G_k) with G_j = X_j + X_i and G_l = X_l otherwise is an F-structure whose sort-j points are singletons each carrying a G_j-structure, i.e. either a point of sort j or a point of sort i coming through the summand X_i. Let A be the set of points of the second kind and relabel each such singleton by its point: this gives (A, s) with s ∈ F[U^{A: i→j}], naturally and with the same weight. Grading by |A| gives the sum. (b) Since i ≠ j, after a point has been moved out of sort i it can no longer be chosen, so a structure of (E_ij)^m F is a sequence (w₁, …, w_m) of distinct points of U_i and an F-structure on U^{A: i→j}, A = {w₁, …, w_m}; the sequence is a linear order on A. (c) The labelled count follows from (b). For the species statement, take an orbit of D^{(m)}-structures with stabiliser H; H preserves A, and its image H_A in S_A acts freely on the m! orders of A. So L_m(A) × S_n/H splits into m!/|H_A| orbits, each S_n/ker(H → S_A). This equals m!·S_n/H iff H_A is trivial; counting types as in §4 shows that the type series already distinguish the two sides otherwise. ∎

So the substitution X_j ↦ X_j + X_i, the species form of the elementary transvection, is exp(E_ij) only in the divided-power form Σ_m D^{(m)}_{ij}. The ordered powers (E_ij)^m carry a linear order on the recoloured set, which cannot in general be divided by m! at the level of species. For example, with F = E₂(X_j), (E_ij)² F ≅ X_i² has one type on a 2-set of sort i, while 2·D^{(2)}_{ij} F ≅ 2·E₂(X_i) has two. This is the sort-shift counterpart of the Taylor formula of `bll-2013` Ex. 3.31 (pp. 108–109), whose terms E_m(T∂/∂X)G likewise carry the unordered set of shifted points ([species-differential-operators](species-differential-operators.md)). That record treats a unisort G with an auxiliary sort T; Proposition 5.1 is stated and proved directly for k-sort F and is not derived from it.

## 6. Finite checks

*Computational evidence* ([witness.py](../../research/enrichment-and-transport/polarization-operators/witness.py), standard-library Python written without reusing earlier multisort witnesses; 35 324 checks, 0 failures, about 17 s). Species: graphs on two and on three sorts; surjections Sur(X₁, X₂); cyclic orders on two and three sorts weighted by t^{number of adjacent points of different sorts}; L(X₁)·E(X₂); E₂(X₁)·X₂ + C₃(X₁); E(X₁ + X₂); arbitrary functions from sort 1 to sorts 2 + 3 with a linear order of sort 3. Every k-set of total size ≤ 4 (two sorts) or ≤ 3 (three sorts). Each claimed isomorphism is an explicit map checked for bijectivity, weight preservation and commutation with the transport of every multibijection.

- W1: Proposition 1.1 against the literal X_i·∂_j F with an added point, all (i, j) (2 040 checks); Ex. 3.22 a, as an isomorphism and as a count (750); Proposition 1.2 on sets of size ≤ 4 (≤ 3 for three sorts) (168).
- W2: Theorem 2.1 for all k⁴ quadruples (i, j, k, l) (23 844); Corollary 2.2 (a) (2 040).
- W3: Proposition 3.1, cycle index, labelled and type counts (1 530); the type-series separation of E₂(X₁) and X₁² (2).
- W4: Theorem 4.1, all four conditions compared on every component; species isomorphism decided by tables of marks over all subgroups of S_n (178 cases: 111 sort-i free, 67 not).
- W5: Proposition 5.1 (a) against the literal substitution (2 160), (b) for m ≤ 3 (1 992), the labelled m! (498), and (c) for m = 2 by tables of marks (122 cases: 41 free, 81 not).
- Negative controls, all rejected by the same harness: (a) the relation with both δ terms dropped; (b) the cycle-index rule with Σ_m x_{i,m} ∂/∂x_{j,m}; (c) E₁₁E₂(X₁) ≅ 2E₂(X₁); (d) a map for Theorem 2.1 that keeps the first-recoloured point first instead of swapping.

Finite checks corroborate the proofs above; they do not replace them.

## 7. Unknown and open

- Whether `bll-1998` treats these operators or the gl_k relations is unknown (not read).
- Corollary 2.2 (c) is formal and not separately checked. Whether the gl_k-action on virtual k-sort species integrates to a natural GL_k(ℤ)-action by linear substitution X ↦ AX beyond the transvections of §5 (for example, compatibility with the sort permutations, which act by relabelling sorts) is not examined here.
- The composition law of divided powers, D^{(a)}_{ij} D^{(b)}_{ij} F versus binomial multiples of D^{(a+b)}_{ij} F, is not examined; by the argument of §5 it holds labelled and needs a freeness condition on species.
