# Centralisers at the marks of prime-order subgroups: a residue obstruction

- **id:** `centraliser-prime-order`
- **kind:** construction and law. The construction is the C_p mark series of a species, which turns substitution into composition of two-variable formal maps (z, y) ↦ (f_G(z, y), g(y)) and the Lie algebra of substitution into triangular vector fields. The law is rigidity of the substitution Lie centraliser at every subgroup of prime order, in every degree, when one residue of the exponential series does not vanish, and for every free species.
- **notation:** as in [substitution-lie-algebra](substitution-lie-algebra.md): R is the ring of virtual ℚ-species without constant term, δ_W the infinitesimal substitution, {A, B} = δ_A B − δ_B A, W_G = log α_G (X) the logarithm of G = X + ⋯, and 𝔠(W) = {V : {W, V} = 0}. p is a prime; σ ∈ S_n has order p with a fixed points and q p-cycles (n = a + pq), and T_{a,q} denotes [n] with this action. For F ∈ R, the **C_p mark series** is f_F(z, y) = Σ_{a,q} |F[T_{a,q}]^σ| z^a y^q / (a! q! p^q), and F(x) = Σ |F[n]| x^n/n! is the exponential series (`bll-2013` Definition 1.3, p. 9; Theorem 2.15 a, p. 39). For G = X + G_k + ⋯ (G_k ≠ 0, k ≥ 2), w_G(x) is the exponential series of W_G, whose lowest term is |G_k[k]| x^k/k!. The **residue** of G is ρ(G) = Res_{x=0} 1/w_G(x), the coefficient of x^{−1} in the Laurent series 1/w_G.
- **standing:** §1–§3 independently proved. §4: the Res = 0 non-free case is computational evidence only (exact truncated linear algebra, never a proof), and the general-Γ statement is a conjecture. Finite checks are in research/construction-discovery/prime-order-rigidity/witness.py: 91 checks, 0 failures, about 5 s. Three named mutations are each detected. **Second reading** (research/construction-discovery/centraliser-prime-order-second-reading/): every proof re-derived and every number recomputed by an independent witness that enumerates structures (216 checks, 0 failures, about 41 s); agreed, with one hypothesis added to statement (2), a second proof of Lemma 1, and the new Lemma 1′ and its §4 evidence.
- **statement:** (1) **Composition at C_p.** f_{F∘G}(z, y) = f_F(f_G(z, y), g(y)) for virtual ℚ-species F and G with G[∅] = ∅, where g is the exponential series of G. (1′) **Composition at every cyclic group.** For every m ≥ 1, with the C_m mark series f^{(m)}_F in variables z_d (d | m), f^{(m)}_{F∘G} = f^{(m)}_F(H), H_k = f^{(m/k)}_G(z_{ke} : e | m/k): a triangular formal map in τ(m) variables. (2) **Lie map.** For W ∈ R with W₁ = 0, F ↦ (f_F, F(y)) intertwines δ_W with the vector field ν_W = f_W(z, y)∂_z + w(y)∂_y, and sends {A, B} to [ν_A, ν_B]. (3) **Vertical reduction.** Let G = X + G_k + ⋯ be a species and V ∈ 𝔠(W_G). Then the exponential series of V is t·w_G for a unique t ∈ ℚ; for every prime p, U = V − tW_G has f_U = φ with φ ∈ y·ℚ[[z, y]], and φ solves the linear PDE f_ξ φ_z + w_G(y) φ_y = φ ∂_z f_ξ, where ξ = W_G. (4) **Residue obstruction.** If ρ(G) ≠ 0, then φ = 0 for every p. For k = 2, ρ(G) = 1 − 2|G[3]| / (3|G[2]|²). (5) **Free species.** If G is free, then φ = 0 for every p, whatever ρ(G) is. (6) **Species consequence.** If G is as in (4) or (5) and a species H with H[∅] = ∅ commutes with G, then H = 0, or H agrees with the rational iterate G^⟨t⟩ (t = |H[k]|/|G[k]|) at the marks of every subgroup of S_n of order 1 or prime, for every n.
- **hypotheses:** species in the sense of `bll-2013` Definition 1.3 (p. 9), with finite F[U]. Substitution needs G[∅] = ∅. In statements 3–6, G is a genuine species with |G[1]| = 1, G ≠ X, and k is its lowest degree above 1. Statement 6 says nothing about marks at subgroups whose order is composite: there it is silent, and the cycle index is not reached (the cycle index needs every cyclic subgroup). Statement (1′) reaches every cyclic subgroup for the composition law; what is missing at composite order is the rigidity of the vertical equation (§4).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), extracted text, used only for definitions that the drawn-on records have already located: Definition 1.3 (p. 9), Definition 2.14 (p. 37), Theorem 2.15 a (p. 39), unit and associativity of substitution (p. 42); the second reading adds Definition 1.11 (cycle index series, p. 17) and Theorem 2.15 c (Z_{F∘G} = Z_F ∘ Z_G, p. 39), for the remark after Lemma 1 and for Lemma 1′. All locators were checked against the pinned text by the second reader. `bll-2013` does not discuss centralisers (see [commuting-species](commuting-species.md), sources). `bll-1998` was *not read* (no freely available copy), so whether it states any of this is `unknown`. The one-variable facts used are written out: the centraliser of a formal vector field, and residues of Laurent series. The residue of dx/w is the classical invariant of formal one-variable dynamics usually called the iterative residue, up to normalisation; no normalisation is asserted here. No priority is claimed.
- **dependencies:** [substitution-lie-algebra](substitution-lie-algebra.md) (Proposition 1, the mark formula and persistence of laws for virtual ℚ-species; Proposition 2 and Theorem 4, δ_W and the logarithm; Theorem 5 a, the commutation criterion; §4, which asked for this route), [commuting-species](commuting-species.md) (Theorem 1: H = 0 or H₁ = X, and H_j = 0 for 1 < j < k), [iteration-times](iteration-times.md) (the rational iterates G^⟨t⟩ and the time set T(G)).

## 1. The C_p mark series

**Lemma 1 (composition at C_p).** For virtual ℚ-species F and G with G[∅] = ∅, f_{F∘G}(z, y) = f_F(f_G(z, y), g(y)).

*Proof.* First take genuine species. Realise T_{a,q} as A ⊔ (B × ℤ/p), with |A| = a and |B| = q. σ fixes A and sends (b, i) to (b, i + 1). Put F^σ[A, B] = F[A ⊔ B × ℤ/p]^σ. Bijections of A and of B commute with σ, so this is a two-sort species, with exponential series F̂(z, u) = Σ |F^σ[a, q]| z^a u^q/(a! q!). Then f_F(z, y) = F̂(z, y/p).

By [substitution-lie-algebra](substitution-lie-algebra.md) Proposition 1, a σ-fixed (F∘G)-structure consists of three things. The first is a σ-invariant partition π. The second is an F-structure on π fixed by the induced permutation σ̄. The third is, for each σ-orbit of blocks, a G-structure on one block fixed by that block's stabiliser.

A block β is of one of two kinds.
- **Stable** (σβ = β). Then β = A′ ⊔ B′ × ℤ/p, and it carries a σ-fixed G-structure: |G^σ[A′, B′]| choices.
- **Free** (σβ ≠ β). Then its p translates are distinct, since p is prime. β contains no point of A. It meets each cycle {b} × ℤ/p at most once: two points (b, i) and (b, j) with i ≠ j would give σ^{j−i}β ∩ β ≠ ∅, hence σ^{j−i}β = β, hence σβ = β, because j − i is invertible mod p. So β = {(b, c(b)) : b ∈ B″}. For a given B″ ⊆ B, the orbits of such blocks are the maps c: B″ → ℤ/p modulo constants, p^{|B″|−1} of them. The G-structure on one block is arbitrary and determines the others: |G[B″]| choices.

σ̄ fixes the stable blocks and cycles each free orbit. Choosing a base block in each free orbit identifies π, equivariantly, with (stable parts) ⊔ (free parts) × ℤ/p. The number |F[π]^{σ̄}| = |F^σ[stable parts, free parts]| does not depend on that choice: two choices differ by a permutation commuting with σ̄, and conjugation by it preserves fixed-point counts.

So (F∘G)^σ[A, B] is a sum over partitions of A ⊔ B into stable parts (A′ ⊔ B′ ≠ ∅) and free parts (∅ ≠ B″ ⊆ B). Each term is an outer F^σ-structure on the parts, with weight |G^σ[A′, B′]| on each stable part and p^{|B″|−1}|G[B″]| on each free part. By the exponential formula for substitution into a two-sort species (proved like the one-sort case, `bll-2013` Theorem 2.15 a, p. 39), F̂_{F∘G}(z, u) = F̂_F(Ĝ(z, u), g(pu)/p). Here Σ_m p^{m−1}|G[m]| u^m/m! = g(pu)/p. Put u = y/p: f_{F∘G}(z, y) = F̂_F(f_G(z, y), g(y)/p) = f_F(f_G(z, y), g(y)).

Both sides are polynomials in the marks of G and linear in those of F. By the density argument of [substitution-lie-algebra](substitution-lie-algebra.md) §1 (persistence of laws), the identity extends to virtual ℚ-species. ∎

So Φ_G = (f_G, g) is a formal map of (z, y), and α_G corresponds to pulling back along it: f_{α_G F} = f_F∘Φ_G. Its linear part is unipotent. Its y-component depends only on y, and f_G(z, 0) = g(z). (*Mutation M1*, dropping the factor p^q, breaks the law. It is detected by W1.)

*Remark (second proof, second reading).* The last step of the proof above uses an exponential formula for substitution into a two-sort species that is not written out or located. It can be bypassed. The permutations of [n] of type 1^a p^q number n!/(a! q! p^q), so f_F is the specialisation of the cycle index Z_F (`bll-2013` Definition 1.11, p. 17) at x₁ = z, x_p = y and x_j = 0 for j ∉ {1, p}. By `bll-2013` Theorem 2.15 c (p. 39), Z_{F∘G} = Z_F(Z_G(x₁, x₂, …), Z_G(x₂, x₄, …), …). Under the specialisation, the j-th argument Z_G(x_j, x_{2j}, …) becomes f_G(z, y) for j = 1 and Z_G(y, 0, 0, …) = g(y) for j = p; for any other j it becomes Z_G(0, 0, …) = 0, because ij ∈ {1, p} forces j ∈ {1, p} when p is prime, and G[∅] = ∅. This gives Lemma 1 for genuine species, and the extension to virtual ℚ-species is as above.

**Lemma 1′ (composition at every cyclic group; second reading).** For m ≥ 1 let f^{(m)}_F be the specialisation of Z_F at x_d = z_d for d | m and x_j = 0 otherwise, so that the coefficient of Π z_d^{a_d} is |F[n]^σ| / Π_d (a_d! d^{a_d}) for σ of cycle type Π d^{a_d}. Then, for virtual ℚ-species F and G with G[∅] = ∅,

  f^{(m)}_{F∘G} = f^{(m)}_F(H_k : k | m),  H_k = f^{(m/k)}_G(z_{ke} : e | m/k).

*Proof.* Specialise Theorem 2.15 c. The j-th argument Z_G(x_j, x_{2j}, …) keeps x_{ij} exactly when ij | m. That is empty unless j | m, and for j | m it keeps i | m/j, which is the specialisation defining f^{(m/j)}_G, with x_{ij} = z_{ij}. Extend to virtual species by linearity in F and polynomiality in G. ∎

So substitution at C_m is composition of triangular maps in the τ(m) variables z_d: the z_d-component of Φ_G depends only on the z_{d′} with d | d′. For m = p this is Lemma 1 (H_1 = f_G, H_p = g). For composite m the two-variable law fails: the divisors strictly between 1 and m contribute (second-reading witness S2 checks Lemma 1′ at m = 4, 6 by enumeration and its control refutes the two-variable reading at m = 4). Differentiating at X + tW as in Proposition 2 gives the vector field ν^{(m)}_W = Σ_{k | m} f^{(m/k)}_W(z_{k·}) ∂_{z_k}.

**Proposition 2 (Lie map).** For W ∈ R with W₁ = 0, put ν_W = f_W(z, y)∂_z + w(y)∂_y. Then f_{δ_W F} = ν_W(f_F), the exponential series of δ_W F is w(y)F′(y), and the images (f, series) of {A, B} are the two components of the vector-field bracket [ν_A, ν_B].

*Proof.* X has structures only on one point, and a free orbit has p ≥ 2 points, so f_X = z. Hence f_{X+tW} = z + t f_W, and the exponential series of X + tW is y + t w(y). By Lemma 1, f_{F∘(X+tW)} = f_F(z + t f_W, y + t w(y)). Its t-linear coefficient is ν_W(f_F), and by [substitution-lie-algebra](substitution-lie-algebra.md) Proposition 2 that coefficient is f_{δ_W F}. The exponential series is the case of the trivial group. For the bracket, {A, B} = δ_A B − δ_B A has components ν_A(f_B) − ν_B(f_A) and ν_A(b) − ν_B(a), which are the components of [ν_A, ν_B]. ∎

The image of W_G is the generator of Φ_G: exp(ν_{W_G}) applied to the coordinates is (f_G, g), by Theorem 4 of the drawn-on record (checked directly by W3). The image of R is not faithful. Marks at C_p see only the subgroups of order p, together with the trivial group through f(z, 0).

## 2. Vertical reduction and the residue obstruction

**Theorem 3.** Let G = X + G_k + ⋯ be a species (G_k ≠ 0, k ≥ 2), ξ = W_G, and V ∈ 𝔠(ξ).
- (a) The exponential series v of V is t·w_G for a unique t ∈ ℚ.
- (b) For every prime p, U = V − tξ has ν_U = φ∂_z, with φ = f_U ∈ y·ℚ[[z, y]] and f_ξ φ_z + w_G(y)φ_y = φ∂_z f_ξ.
- (c) If ρ(G) ≠ 0, then φ = 0. So U has zero marks at every subgroup of S_n of prime order and at the trivial subgroup, in every degree n.

*Proof.* (a) The y-component of [ν_ξ, ν_V] = 0 (Proposition 2 and Theorem 5 a of the drawn-on record) is w_G v′ − w_G′ v = w_G²(v/w_G)′ = 0 in ℚ((x)). Here w_G ≠ 0: W_G agrees with G − X below degree 2k − 1, so its lowest term is |G_k[k]|x^k/k!, and |G_k[k]| > 0 for a non-zero species. So v/w_G is a constant t.

(b) ν_U = ν_V − tν_ξ has y-component v − t w_G = 0. Its z-component φ = f_U satisfies φ(z, 0) = u(z) = 0 (u is the exponential series of U), so y | φ. The z-component of [ν_ξ, φ∂_z] = 0 is ν_ξ(φ) − φ∂_z f_ξ = 0.

(c) Write w = w_G and f = f_ξ, so f(z, 0) = w(z), and expand in powers of y with coefficients in ℚ((z)). f is invertible there. Put Ψ = φ/f. Substituting φ = Ψf in the PDE gives f²Ψ_z + w(y)(Ψf)_y = 0, that is

  Ψ_z = −w(y)·φ_y / f².

Suppose φ ≠ 0, and let r₀ ≥ 1 be its lowest y-power. Then Ψ = Σ_{r≥r₀} y^r Ψ_r(z), with Ψ_{r₀} = φ_{r₀}/w. The right side is O(y^{r₀+k−1}), because w(y) = c_k y^k + ⋯ with c_k = |G_k[k]|/k! ≠ 0. Since k ≥ 2, Ψ′_{r₀} = 0, so φ_{r₀} = λw(z) with λ ≠ 0. At y^{r₀+k−1} the right side has coefficient −c_k r₀ φ_{r₀}/w² = −c_k r₀ λ/w(z), so

  Ψ′_{r₀+k−1} = −c_k r₀ λ · 1/w(z).

The left side is the derivative of a Laurent series and has no x^{−1} term. Taking residues gives c_k r₀ λ ρ(G) = 0, so λ = 0, a contradiction. Hence φ = 0.

The marks of U at T_{a,q} are a! q! p^q times the coefficients of φ, so they vanish. Every subgroup of order p is generated by some σ of type T_{a,q}, and the trivial subgroup is covered by u = 0. ∎

*The residue for k = 2.* Write g = x + a x² + b x³ + ⋯ (a = |G[2]|/2, b = |G[3]|/6) and w = a x² + c x³ + ⋯. Then exp(w∂)x = x + w + ½ww′ + ⋯ = x + a x² + (c + a²)x³ + ⋯, so c = b − a². Hence ρ = −c/a² = (a² − b)/a² = 1 − 2|G[3]|/(3|G[2]|²). In general ρ depends only on g up to degree 2k − 1. Being the residue of the meromorphic 1-form dx/w, it is invariant under formal changes of the coordinate x.

| G | k | ρ(G) |
|---|---|---|
| X + E₂ | 2 | 1 |
| X + X² | 2 | 1 |
| X + E₂ + E₃ | 2 | 1/3 |
| X + C₃, X + X·E₂, X + 3E₃ | 3 | 3/2 |
| L₊, X + X² + X³, X + X² + 6E₃, X + 2E₂ + 6E₃ | 2 | 0 |

(W4: each value is computed from w_G obtained by the two-variable logarithm; the k = 2 closed form is checked against the exponential series itself.)

**Theorem 4 (free G).** If G is free, then φ = 0 in Theorem 3 (b) for every p, whatever ρ(G) is.

*Proof.* A free species has no structure fixed by a non-trivial permutation, so f_G(z, y) = g(z). Its logarithm is decoupled too: f_ξ = w(z), where w = w_G. With Ψ = φ/w(z), the PDE reads

  w(z)Ψ′_s + Σ_{j≥k} c_j (s − j + 1) Ψ_{s−j+1} = 0  (each power y^s),

where w(y) = Σ_j c_j y^j. Every Ψ_s is Laurent with pole order ≤ k, because φ_s = wΨ_s is a power series.

Let r₀ be the lowest power and Ψ_{r₀} = λ ≠ 0 (as in Theorem 3, Ψ′_{r₀} = 0). By induction, the pole order of Ψ_s is at most s − r₀. The j-term contributes a pole of order ≤ (s − j + 1 − r₀) + k to Ψ′_s, hence ≤ s − r₀ − (j − k) to Ψ_s, and that bound is reached only for j = k.

Write Ψ_{r₀+m(k−1)} = β_m x^{−m(k−1)} + (smaller poles). Comparing the leading terms of the j = k contribution gives m(k − 1)β_m = (r₀ + (m − 1)(k − 1))β_{m−1}, with β₀ = λ. If a residue appears on the way, Ψ_s is not Laurent, which is already a contradiction. So β_m ≠ 0 for every m. Take m with m(k − 1) > k (m = 3 if k = 2, m = 2 if k ≥ 3): the pole order of Ψ_{r₀+m(k−1)} exceeds k, a contradiction. Hence λ = 0, and so φ = 0. ∎

(W6 follows this recursion by Laurent arithmetic for L₊ and X + X² + X³, both with ρ = 0, at r₀ = 1, 2, 3, and finds pole orders exactly 1, 2, 3.) For free G, [commuting-species](commuting-species.md) already proves more for genuine species (commutants are free and are the iterates when c_k = 1). Theorem 4 is the Lie-algebra form, which holds for virtual V. It is included because it shows that ρ ≠ 0 is not necessary.

## 3. Consequence for species

**Corollary 5.** Let G be a species as in Theorem 3, with ρ(G) ≠ 0 or G free. Let H be a species with H[∅] = ∅ and G∘H = H∘G. Then H = 0, or there is t ∈ ℚ with t = |H[k]|/|G[k]| such that, for every n and every subgroup K ≤ S_n of order 1 or prime, |H[n]^K| = |G^⟨t⟩[n]^K|.

*Proof.* By [commuting-species](commuting-species.md) Theorem 1, H = 0 or H₁ = X. In the second case H ∈ 𝒢, and by Theorem 5 a of the drawn-on record, V = W_H ∈ 𝔠(W_G). By Theorems 3 and 4, ν_{W_H} = tν_{W_G} at every C_p and at the trivial group.

By Proposition 2 and f_X = z, f_H = exp(ν_{W_H})(z) = exp(tν_{W_G})(z) = f_{G^⟨t⟩}, where G^⟨t⟩ = exp(tδ_{W_G})(X) as in [iteration-times](iteration-times.md). The same holds for the exponential series. Coefficients of f are marks at T_{a,q}. Since H_j = 0 for 1 < j < k (Theorem 1 c of commuting-species), the coefficient of x^k in h = g^⟨t⟩ gives t·|G[k]| = |H[k]|. ∎

For G = X + E₂ (ρ = 1), t = |H[2]| ∈ ℕ, and G^⟨t⟩ = G^{∘t} is a genuine species. So a species commuting with X + E₂ *is* an iterate at every mark of order 1 or prime, in every degree. [substitution-lie-algebra](substitution-lie-algebra.md) Corollary 7 gets all marks, but only in degrees ≤ 5. The degree-4 leading-kernel element U₄ = E₂·(X² − 2E₂), which that record kills by a degree-6 computation, has zero exponential series and non-zero C₂ series −½z²y − ½y² (W7). Theorem 3 removes everything of this kind at C₂ in every degree.

## 4. Evidence, conjecture and what remains

- **Truncated computation (computational evidence).** W5 solves the PDE of Theorem 3 (b) exactly over ℚ, with weights z = 1 and y = p, unknowns of weight ≤ D, and equations of weight ≤ D + k − 1. For X + E₂, X + X², X + C₃, X + X·E₂, X + 3E₃ and X + E₂ + E₃ at p = 2, 3, 5 (D = 20 or 21), every solution starts above weight D − p(k − 1). That is where the proof's obstruction leaves the truncation: it sits p(k − 1) + k − 1 above the lowest weight of φ. Applying the same bound to L₊ (ρ = 0) fails at p = 5 (*mutation M3*, detected), so the bound genuinely uses ρ ≠ 0. Dropping the y-dynamics leaves the leading kernel c(y)·f_ξ at weight 4 (*mutation M2*, detected).
- **ρ = 0, non-free (not proved).** For X + X² + 6E₃, X + 2E₂ + 6E₃, X + X² + 3C₃ and X + 2E₂ + 2X·E₂ (all ρ = 0), the surviving solutions of the truncated system rise with the truncation (p = 2, 3; D up to 29). This is consistent with φ = 0, but it is evidence, not proof (research log, attempt 3). The pole count of Theorem 4 fails here. The terms y^i a_i(z) of f_ξ can raise the pole order by up to k per power of y, and they cancel in genuine solutions. A triangular formal change of coordinates reducing to the free case does not exist when a₁(0) ≠ 0 (log, attempt 5).
- **Conjecture (supported, not proved; false at Γ = C_q, see below).** For every finite group Γ, and every G = X + G_k + ⋯, the vertical problem at Γ has only the zero solution. *Later result:* [centraliser-prime-kernel-rho0](centraliser-prime-kernel-rho0.md) Theorem 4 gives, at every prime q, genuine species with ρ = 0 (not free) whose vertical problem at C_q has a non-zero solution, so the conjecture is false as stated already for Γ = C_q. What remains open is whether such solutions come from species, that is, rigidity itself. A possible route: induct on |Γ|. The marks of U at proper subgroups and proper quotients of Γ then vanish, so U's Γ-image is vertical along the fixed-point variable and lies in the span of faithful Γ-sets. When ρ ≠ 0, a first-order look along the lines of Theorem 3 (c) suggests that the lowest part of φ/f_ξ must be a first integral of the lowest-weight part of the field on the other variables. For Γ = C_{p²}, this appears to leave powers of the free-orbit variable, which higher orders would have to remove. Neither step is written out or checked. Marks at all finite groups determine a virtual species, so this conjecture, applied group by group, would imply the conjecture of [substitution-lie-algebra](substitution-lie-algebra.md) §4 for species G. The converse is not claimed.
- **Composite cyclic groups (second reading; computational evidence only).** By Lemma 1′, if U = V − tW_G has zero marks at every proper divisor m′ of m (for m′ prime this is Theorem 3 or 4), then ν^{(m)}_U = φ∂_{z₁}, where φ = f^{(m)}_U vanishes on every restriction to a proper divisor and solves ν^{(m)}_ξ(φ) = φ ∂_{z₁}f^{(m)}_ξ. Rigidity at C_m is the statement that this linear system has only φ = 0; by induction on m it would reach every cyclic subgroup, and so the cycle index of U. Truncated exact solutions (second-reading witness S11): for X + E₂ and X + C₃ at m = 4, 6, 8, 9 and D = 16, 20, every survivor has lowest weight > D − m(k − 1), and for X + E₂ at m = 4, 6, 8 the survivors sit at the top weight and rise with D. For X + C₃ at m = 8, 9 the window is too narrow to say much. For L₊ (ρ = 0) at C₆ a survivor at weight 8 persists to D = 20, consistent with an obstruction beyond the window, as for Theorem 4. The C_p proof does not carry over directly: A_d = f^{(m/d)}_ξ(z_{d·}) has terms linear in the z_{d′} (for X + E₂ at m = 4, A₂ ∋ ½z₄), so there is no gap of k − 1 in degree between φ and the right-hand side. Grading by total degree in the z_d with d > 1, the lowest part Ψ_{r₀} of Ψ = φ/f^{(m)}_ξ solves w(z₁)∂_{z₁}Ψ_{r₀} = −NΨ_{r₀}, N being that linear part, so Ψ_{r₀} = exp(−T N)C with T′ = 1/w and C free of z₁. T contains ρ log z₁ and N is nilpotent, so when ρ ≠ 0 a Laurent solution needs NC = 0 and Ψ_{r₀} = C. The higher orders, where the obstruction would have to appear, are not worked out. Not proved.
- Not done: a proof at any composite m, so the cycle index is not reached; G₁ = aX with a ≥ 2; multisort and weighted versions. Lemma 1 and Lemma 1′ are sort-blind in their proofs, but the multisort versions are not written out.
- Second reader: one (2026-12-08, research/construction-discovery/centraliser-prime-order-second-reading/); everything above §4 agreed. `bll-2013` is used only for located definitions and Theorem 2.15; `bll-1998` was not read.
