# Involutive Yang–Baxter solutions: the head-letter morphism, and a local reduction of the integer-root conjecture

- **id:** `yang-baxter-integer-roots`
- **kind:** law (a species morphism F_β → E(aX) for every involutive braided β, its fibre symmetry, two arc-transport lemmas, a fixed-pair criterion, a reduction theorem, an exhaustive census and a sharpened conjecture)
- **notation:** As in [associative-multiplicative-species](associative-multiplicative-species.md) (§0 there): A a finite set, a = |A|; β : A × A → A × A involutive and braided; ρ_n(s_i) = 1^{i−1} × β × 1^{n−i−1} the word action of S_n on Aⁿ; F_β the species with F_β[U] = (Bij([n], U) × Aⁿ)/S_n and its associative isomorphism θ. Write **β(x, y) = (σ_x(y), τ_y(x))**, so σ_x : A → A and τ_y : A → A (no bijectivity assumed). The **fixed-pair digraph** D_β has an arc x → y when β(x, y) = (x, y); d⁺(x), d⁻(x) are its out- and in-degrees, N⁺(x), N⁻(x) the out- and in-neighbourhoods, N_c = #{x : d⁺(x) = c}. p_n = **1**ᵀM_β^{n−1}**1** is the number of words of length n all of whose adjacent pairs are arcs (walks with n vertices); by the dependency's Theorem 2, F_β ≅ F_P with p_n = p_n(α) for the roots α of P. E(aX) is the species of functions U → A, transported by precomposition. A word w ∈ Aⁿ is **fixed** if it is fixed by every ρ_n(s_i), i.e. a walk.
- **standing:** independently proved: Theorem 1, Corollary 2, Lemmas 3 and 4, Theorem 5. Computational evidence, exhaustive within its bound: Theorem 6 (every involutive braided β with |A| ≤ 5). Conjecture 7 open; [associative-multiplicative-species](associative-multiplicative-species.md) Conjecture 6 remains open and is reduced to it. No second reader. Witnesses: [census.c](../../research/structural-identities/yang-baxter-integer-roots/census.c) (independent of the dependency's census; every labelled solution for |A| ≤ 5, 1 + 3 + 19 + 529 + 16 201; 14 statements checked per solution, 0 failures; two mutations detected; [output](../../research/structural-identities/yang-baxter-integer-roots/census-output.txt)) and [witness.py](../../research/structural-identities/yang-baxter-integer-roots/witness.py) (Theorem 1 from the definition for |A| ≤ 3, n ≤ 4, and Corollary 2, Lemmas 3–4, Theorem 5 for |A| ≤ 4; 1 679 checks, 0 failures, 3 of 3 controls detected; [output](../../research/structural-identities/yang-baxter-integer-roots/witness-output.txt)).
- **statement:** (1) **Head letters.** For every involutive braided β, possibly degenerate, the map J_n : Aⁿ → Aⁿ, J(w)_k = σ_{w₁}σ_{w₂}⋯σ_{w_{k−1}}(w_k), is S_n-equivariant from the word action to the place-permutation action. Equivalently, h_e(i) = the first coordinate of θ_{{i}, U∖{i}}(e) defines a natural transformation h : F_β → E(aX). (2) **Symmetric fibres.** |J_n^{−1}(f)| depends only on the multiset of values of f; in particular |σ_x^{−1}(y)| = |σ_y^{−1}(x)| and, for the reversed solution, |τ_x^{−1}(y)| = |τ_y^{−1}(x)| for all x, y. Every fixed word has constant J, equal to its first letter. (3) **Arc transport.** If y → z is an arc then, for every x, with (u, v) = β(x, y), u → σ_v(z) is an arc; if x → y is an arc then, for every z, with (u, v) = β(y, z), τ_u(x) → v is an arc. (4) **Fixed-pair criterion.** If x ∈ τ_x(A) then σ_x(z) = x holds exactly for z ∈ N⁺(x); if x ∈ σ_x(A) then τ_x(z) = x holds exactly for z ∈ N⁻(x). In general d⁺(x) ≡ |σ_x^{−1}(x)| (mod 2). (5) **Reduction.** If d⁺ is constant along every arc of D_β, then N₀ = 0, c divides N_c for every c, and P = Π_c (x − c)^{N_c/c}: β realises an integer-root P. (6) **Census.** For |A| ≤ 5 every solution has d⁺ constant along arcs, d⁺ = d⁻ ≥ 1 at every vertex, σ_x(z) = x ⇔ x → z ⇔ τ_z(x) = z, and a word of length n ≤ 5 is fixed iff its J is constant. (7) **Conjecture.** For every finite involutive braided β, d⁺ is constant along the arcs of D_β; by (5) this implies the integer-root conjecture.
- **hypotheses:** finite A; β involutive and braided (braid form (β × 1)(1 × β)(β × 1) = (1 × β)(β × 1)(1 × β)); no non-degeneracy. Theorem 5 uses the dependency's Theorem 2 and the classification of multiplicative species ([multiplicative-species](multiplicative-species.md)): P is monic in ℤ[x] with positive real roots and p_n = Σ α_iⁿ.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9) states none of this; it enters only through the operations used by the dependencies (sum, product, E(X + Y) = E(X)E(Y)), with the locators recorded there; not re-read. `bll-1998`: no freely available copy; whether it treats any of this is *unknown*. External leads, cited and not admitted: for left non-degenerate solutions the map J is the "guitar map" of Etingof, Schedler and Soloviev (*Duke Math. J.* 100 (1999)), there a bijection; that identification is *recalled, not checked*. A web search (8 December 2026) found no degree or Hilbert-series result for degenerate involutive solutions; absence of a result is not evidence of novelty.
- **dependencies:** [associative-multiplicative-species](associative-multiplicative-species.md) (§1 coordinates, concatenation rule and exchange formula; Theorem 1, reduction to β; Theorem 2, walk formula; Conjecture 6, the question); [multiplicative-species](multiplicative-species.md) (F ≅ F_P, P monic integer with positive real roots). Attempts and frozen rules: [log.md](../../research/structural-identities/yang-baxter-integer-roots/log.md); findings: [findings.tsv](../../research/structural-identities/yang-baxter-integer-roots/findings.tsv).

## 1. Theorem 1 (the head-letter morphism)

*Independently proved.* Let (F, θ) = (F_β, θ). For a structure e ∈ F[U] and a point i ∈ U, let h_e(i) ∈ A be the first coordinate of θ_{{i}, U∖{i}}(e) ∈ F[{i}] × F[U∖{i}], read in A through the canonical identification of every F[{u}] with A (dependency §1).

**(a) Naturality.** For a bijection g : U → U′, naturality of θ in both arguments gives θ_{{g i}, U′∖{g i}}(F[g]e) = (F[g|_{{i}}] × F[g|_{U∖i}])(θ_{{i}, U∖{i}}(e)), and the singleton identifications commute with every transport between singletons. So h_{F[g]e}(g i) = h_e(i): the assignment e ↦ h_e is a natural transformation h : F → E(aX), E(aX)[U] = A^U.

**(b) Coordinates.** Take U = [n] and the standard coordinates w = Θ_std(e). The order (i, 1, …, i − 1, i + 1, …, n) is reached from the standard order by exchanging adjacent entries at positions (i − 1, i), then (i − 2, i − 1), …, then (1, 2). By the concatenation rule and the definition of β (dependency §1), exchanging the entries at positions (j, j + 1) of an order changes its coordinate word by ρ(s_j): the prefix and suffix are untouched and the middle pair (p, q) becomes β(p, q). Follow the letter that starts at position i: at the exchange (j, j + 1) it sits at position j + 1 next to the original letter w_j, and the pair (w_j, c) becomes (σ_{w_j}(c), τ_c(w_j)). So it arrives at position 1 as σ_{w₁}(σ_{w₂}(⋯σ_{w_{i−1}}(w_i)⋯)). By the concatenation rule the first coordinate of Θ_{(i, …)}(e) is the first coordinate of θ_{{i}, U∖{i}}(e), so h_e(i) = J(w)_i.

**(c) Equivariance in coordinates.** From the dependency, Θ_std(F[s_j]e) = ρ(s_j)Θ_std(e). With (a) at g = s_j: J(ρ(s_j)w)_{s_j(i)} = J(w)_i, i.e. J(ρ(s_j)w) is J(w) with entries j and j + 1 exchanged. ∎

*Witness W1* recomputes h from the definition (a bubble-sort word for the relabelling to an order beginning with i, applied to the coordinates) and compares it with the closed formula and with the equivariance, for every solution on |A| ≤ 3 and every word of length n ≤ 4; census.c checks the equivariance on |A| ≤ 5, n ≤ 4. A control in which σ is composed in the opposite order is detected; so is a non-braided involution.

*Remark.* Equivariance of the closed formula is not by itself a test of braiding: several non-braided involutions of A × A, |A| = 2, also make it equivariant on the generators (exploratory; logged). For left non-degenerate β (every σ_x bijective), J is the guitar map of the Yang–Baxter literature and is a bijection (recalled). Here σ_x may collapse points, and J need be neither injective nor surjective: for β = id on A, σ_x is constant at x and J(w) is constant at w₁.

## 2. Corollary 2 (fibres)

*Independently proved.* J_n is a map of S_n-sets, so it carries the fibre over f bijectively onto the fibre over f∘g^{−1} for every g ∈ S_n. Hence |J_n^{−1}(f)| depends only on the multiset of values of f.

- **n = 2.** J(w₁, w₂) = (w₁, σ_{w₁}(w₂)), so |J^{−1}(x, y)| = |σ_x^{−1}(y)|, and **|σ_x^{−1}(y)| = |σ_y^{−1}(x)|** for all x, y ∈ A. The matrix Φ(x, y) = |σ_x^{−1}(y)| is symmetric with every row sum a.
- **Reversal.** β^{op} = swap ∘ β ∘ swap is involutive and braided (reversing words conjugates ρ_n(s_i) to ρ_n^{op}(s_{n−i})), and its σ is our τ: β^{op}(p, q) = (τ_p(q), σ_q(p)). So **|τ_x^{−1}(y)| = |τ_y^{−1}(x)|** too, and its head letters are our tail letters.
- **Fixed words.** If w is fixed, σ_{w_j}(w_{j+1}) = w_j for every j, so J(w)_k = σ_{w₁}⋯σ_{w_{k−2}}(w_{k−1}) = ⋯ = w₁: fixed words lie over constant functions. (Also direct from equivariance: a fixed point maps to a fixed point of A^U, a constant.)
- **Parity.** If σ_x(z) = x, put w = τ_z(x). Then β(x, z) = (x, w) and, by β² = 1, β(x, w) = (x, z). So z ↦ τ_z(x) is an involution of σ_x^{−1}(x) whose fixed points are the z with β(x, z) = (x, z), i.e. N⁺(x). Hence d⁺(x) ≡ |σ_x^{−1}(x)| (mod 2), and N⁺(x) ⊆ σ_x^{−1}(x) always.

## 3. Lemma 3 (arc transport)

*Independently proved.* Expanding the braid relation on a word (x, y, z) (apply β × 1 first on the left side, 1 × β first on the right side):

LHS = (σ_{σ_x y}σ_{τ_y x}(z), τ_{σ_{τ_y x}(z)}(σ_x y), τ_zτ_y(x)), RHS = (σ_xσ_y(z), σ_{τ_{σ_y z}(x)}(τ_z y), τ_{τ_z y}τ_{σ_y z}(x)).

**(A)** Let y → z be an arc and x arbitrary, (u, v) = β(x, y). The right side's first step fixes (y, z), so the right side is (1 × β)(u, v, z) = (u, σ_v z, τ_z v). The left side's first two steps give (u, σ_v z, τ_z v) as well, and its last step applies β to the first two letters. Equality forces β(u, σ_v z) = (u, σ_v z): **u → σ_v(z) is an arc.**

**(B)** Let x → y be an arc and z arbitrary, (u, v) = β(y, z). The left side's first step fixes (x, y), so the left side is (β × 1)(x, u, v) = (σ_x u, τ_u x, v). On the right side, after (x, u, v) and β × 1 one has (σ_x u, τ_u x, v), and the last step applies β to the last two letters. Equality forces β(τ_u x, v) = (τ_u x, v): **τ_u(x) → v is an arc.** ∎

(Each is the mirror of the other under reversal.) *Witnesses:* W3; census LA, LB.

## 4. Lemma 4 (when σ_x(z) = x means an arc)

*Independently proved.* Suppose σ_x(z) = x and put w = τ_z(x), so β(x, z) = (x, w) and β(x, w) = (x, z) (§2, parity). Apply the braid relation to (t, x, z) for any t, with (r, q) = β(t, x). Left side: (r, q, z) ↦ (r, σ_q z, τ_z q) ↦ …, last letter τ_z(q). Right side: (1 × β) gives (t, x, w), then β × 1 gives (r, q, w), then 1 × β gives last letter τ_w(q). Hence

τ_z(q) = τ_w(q) for every q ∈ τ_x(A).

If x ∈ τ_x(A), take q = x: w = τ_z(x) = τ_w(x) = z (the last from β(x, w) = (x, z)). So β(x, z) = (x, z). Hence **if x ∈ τ_x(A), then σ_x^{−1}(x) = N⁺(x)**, and d⁺(x) = |σ_x^{−1}(x)|. By reversal, **if x ∈ σ_x(A), then τ_x^{−1}(x) = N⁻(x)**. An in-arc z → x gives τ_x(z) = x, and an out-arc x → z gives σ_x(z) = x; so if every vertex of D_β has an in-arc and an out-arc, the arcs are exactly the pairs with σ_x(z) = x, and exactly those with τ_z(x) = z. ∎

*Witnesses:* W3; census LF. The hypothesis x ∈ τ_x(A) holds in every solution with |A| ≤ 5 (census D1, F); it is not proved in general.

## 5. Theorem 5 (reduction)

*Independently proved.* Suppose d⁺(x) = d⁺(y) for every arc x → y of D_β.

(i) Every walk starting at x stays among vertices of out-degree d⁺(x), so by induction on n there are d⁺(x)^{n−1} walks with n vertices starting at x, and p_n = Σ_x d⁺(x)^{n−1} = N₀·[n = 1] + Σ_{c ≥ 1} N_c c^{n−1}.

(ii) By the dependency's Theorem 2 and the classification of multiplicative species, p_n = Σ_i α_iⁿ for the roots α_i > 0 of a monic P ∈ ℤ[x], listed with multiplicity. So for n ≥ 2, Σ_μ m_μ μⁿ = Σ_{c ≥ 1} (N_c / c) cⁿ, where m_μ is the multiplicity of μ as a root. Two finite sums Σ a_μ μⁿ with distinct positive bases that agree for all n ≥ 2 have the same coefficients (their generating functions Σ_μ a_μ μ²t²/(1 − μt) are equal rational functions, which have simple poles at 1/μ with residues determined by a_μ). So the roots of P are exactly the c ≥ 1 with N_c > 0, with multiplicity N_c / c. Multiplicities are positive integers, so c | N_c.

(iii) At n = 1, a = p₁ = Σ_i α_i = Σ_c N_c, while a = N₀ + Σ_{c ≥ 1} N_c. So N₀ = 0. Hence P = Π_c (x − c)^{N_c/c} has integer roots, and F_β ≅ Π_c T_c^{N_c/c}. ∎

So [associative-multiplicative-species](associative-multiplicative-species.md) Conjecture 6 follows from Conjecture 7 below. The theorem also gives the divisibility c | N_c and the absence of sinks for free, from integrality of P; neither needs to be proved separately. *Witnesses:* W4 (with a non-constant control digraph detected); census RED.

**Examples.** For β = id on b letters, D_β is complete with loops, d⁺ ≡ b, N_b = b: P = x − b. For the flip, D_β is the loops, d⁺ ≡ 1: P = (x − 1)^a. For β(x, y) = (τy, τx), τ an involution, D_β is the graph of τ, d⁺ ≡ 1: P = (x − 1)^a. For the union (dependency Theorem 3) of solutions on A and B, D_β is the disjoint union, mixed pairs being moved by the flip unless they coincide, which they cannot; out-degrees are inherited. In the census, D_β need not be a union of complete digraphs: for |A| = 4 there are solutions with D_β the 2-regular digraph 0 → {0, 1}, 1 → {0, 3}, 2 → {2, 3}, 3 → {1, 2}, P = (x − 2)², whose out-neighbourhoods overlap without coinciding (exploratory listing; logged).

## 6. Theorem 6 (census, |A| ≤ 5)

*Computational evidence, exhaustive.* census.c enumerates every involutive braided β on A × A for |A| ≤ 5 by backtracking with partial braid checks (labelled totals 1, 3, 19, 529, 16 201, agreeing with the dependency's independently written census), and checks for every solution: Theorem 1 (J equivariant, n ≤ 4), Corollary 2 (both fibre symmetries; fixed words have constant J, n ≤ 5), Lemma 3 (A and B), Lemma 4 and its mirror, Theorem 5 where its hypothesis holds; and records:

| observation | statement | failures, \|A\| ≤ 5 |
|---|---|---|
| D1 | every vertex has d⁺ ≥ 1 and d⁻ ≥ 1 | 0 |
| D2 | d⁺(x) = d⁻(x) at every vertex | 0 |
| C1 | d⁺ constant along every arc | 0 |
| D3 | c divides N_c | 0 |
| F | σ_x(z) = x ⇔ x → z ⇔ τ_z(x) = z | 0 |
| H | a word of length n ≤ 5 is fixed iff J of it is constant | 0 |
| INT | p₁, …, p₈ are Σ cⁿ over a multiset of positive integers | 0 |

Labelled solutions on five letters by realised P (roots): {5} 1, {4, 1} 120, {3, 2} 7 200, {3, 1, 1} 1 200, {2, 2, 1} 2 760, {2, 1, 1, 1} 2 280, {1⁵} 2 640. Controls: replacing one pair of fixed pairs of each solution by a 2-cycle that breaks braiding (|A| = 3) makes J equivariance and most observations fail; perturbing p₃ makes the integer-root test and the reduction check fail for every solution.

**Why |A| = 6 is not here.** Plain backtracking used 2, 12, 274, 38 594 and 104 008 997 search nodes for |A| = 1, …, 5 (about 2½ minutes at |A| = 5); the growth factor suggests at least 10¹¹ nodes at |A| = 6. Requiring the first row of β to be least under relabellings fixing one letter (which keeps a representative of every isomorphism class) reduced |A| = 5 only to 15 573 345 nodes. A constraint-propagation or SAT search over the local statement C1 alone is the natural next instrument; no solver was available in this environment. *Unknown:* whether C1 or integer roots hold for |A| = 6.

## 7. Open

- **Conjecture 7.** For every finite involutive braided β, the out-degree of D_β is constant along its arcs. By Theorem 5 it implies [associative-multiplicative-species](associative-multiplicative-species.md) Conjecture 6, and with it the statement that the species carrying an associative (not necessarily symmetric) multiplicative isomorphism are exactly the products of the T_b. Evidence: Theorem 6; extended to |A| = 6 by a validated SAT encoding in [yang-baxter-sat-census](yang-baxter-sat-census.md) (solver UNSAT without checked certificate), which with Theorem 5 gives integer roots through six letters.
- Equivalent forms worth attacking, given observation H (fixed ⇔ J constant): the fixed words starting with x are then exactly J^{−1}(xⁿ), so Conjecture 7 says |J_n^{−1}(xⁿ)| = |σ_x^{−1}(x)|^{n−1}: the fibres of the head-letter morphism over constant colourings grow geometrically. For n = 3 this is |(σ_xσ_y)^{−1}(x)| = |σ_x^{−1}(x)| for every arc x → y (true for |A| ≤ 4, exploratory).
- What failed, so that a rescue changes the method: (1) transitivity of D_β (false: the graph of τ); (2) a letterwise bijection N⁺(x) → N⁺(y) for arcs x → y given by a σ/τ expression of small depth in x, y, z (none of the expressions searched works for all solutions on four letters; exploratory, logged); (3) injectivity of the maps of Lemma 3 (they collapse N⁺(y) to y when (u, v) is itself an arc). The proof will need a counting argument, presumably through the fibres of J over the multisets {x, zⁿ} (§2) or a structure theorem for degenerate solutions.
- *Unknown, not proved here:* D1, D2, F and H in general (each holds for |A| ≤ 5); whether every non-degenerate β gives E(aX) beyond |A| = 5 (recalled from the literature, as in the dependency).
