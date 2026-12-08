# Fibrewise Möbius mark maps: genuine species with ρ = 0 and a y-divisible prime kernel

- **id:** `centraliser-prime-kernel-rho0`
- **kind:** law, construction and counterexample. A complete description of the prime kernel S_q for C_q mark maps of the form (s(y)·z/(1 − az), y/(1 − ay)); a closed form for its generator when s is linear; and, at every prime q, explicit genuine species with ρ = 0 whose C_q mark map has this form with a y-divisible generator. This answers the ρ = 0 question left open in [centraliser-prime-kernel-genuine](centraliser-prime-kernel-genuine.md) §3–§4, and shows that the conjecture of [centraliser-prime-order](centraliser-prime-order.md) §4 fails at Γ = C_q for genuine species.
- **notation:** as in [centraliser-prime-kernel](centraliser-prime-kernel.md): q prime, z = x₁, y = x_q, Φ_G = (F(z, y), g(y)) the C_q mark map on D = {1, q}, with F = Z_G|_{x₁, x_q} and g the exponential generating series. ν = log Φ_G = f∂_z + w(y)∂_y, and S_q(G) = {φ ∈ ℚ[[z, y]] : fφ_z + w(y)φ_y = φf_z}. λ is defined by φ(z, 0) = λw(z), and c_{j,b} = [z^j y^b]F. Here a ∈ ℚ \ {0}, g_a(z) = z/(1 − az), s ∈ 1 + yℚ[[y]], σ = s′(0), m = σ/a, and D_m(t) = ∏_{i=1}^{m}(1 + it). X^j·C_q is the product of X^j with the species C_q of oriented cycles on q points, the molecular species X^{j+q}/⟨σ₁⟩ with σ₁ a single q-cycle.
- **standing:** Lemma 1, Theorem 2, Proposition 3, Theorem 4 and Corollary 5 independently proved. The checks are in research/construction-discovery/prime-kernel-rho0/witness.py: 59 checks, 0 failures in run 2, about 3 s. Run 1 failed through a witness bug (a series inverse computed 1/(2 − A)); the log explains it, and the fix is a separate commit. The cases m ∉ {2, 3, …} of Theorem 2 are proved and not witnessed. No second reader.
- **statement:** (1) **Membership as commutation.** For a tangent-to-identity formal map Φ = (F, g(y)), φ ∈ S_q iff φ(F(z, y), g(y)) = F_z(z, y)·φ(z, y). (2) **Classification.** Let Φ = (s(y)g_a(z), g_a(y)). Every element of S_q is a polynomial of degree at most 2 in z, and S_q is: 0 if m ∉ ℤ or m = 1; a line with λ ≠ 0 if m ∈ {0, 2}; a line of elements with λ = 0, exactly divisible by y^{−m}, if m ≤ −1; and a line of elements with λ = 0, exactly divisible by y^{m−2}, if m ≥ 3. (3) **Closed form.** For s = 1 + may with m ≥ 2, S_q is spanned by φ_m = y^{m−2}((1 + ay)z + (m − 1)y)²/D_m(ay). (4) **Genuine realisation.** Let q be prime, m ≥ 2 and a ∈ ℕ with (q − 1) | ma and m ≤ (q − 1)a^{q−1}. Put m₀(n) = a^{n−1} for n ≤ q and m₀(n) = a^{n−q}(a^{q−1} − m/(q − 1)) for n > q. Then G = Σ_{n≥1} m₀(n)X^n + Σ_{j≥1} (qma^j/(q − 1))X^j·C_q is a genuine species with Z_G|_{x₁, x_q} = (1 + may)·z/(1 − az). It has G₁ = X, ρ(G) = 0, and is not decoupled at q. For m ≥ 3, S_q(G) is the line through φ_m, and every non-zero element has λ = 0. Example: q = 2, m = a = 3 gives G = X + 3X² + 18X·E₂·L(3X), with S₂(G) spanned by y((1 + 3y)z + 2y)²/((1 + 3y)(1 + 6y)(1 + 9y)). (5) **Consequences.** (a) The vertical problem of centraliser-prime-order Theorem 3 (b) has a non-zero solution at C_q for the genuine species of (4) with m ≥ 3. So the conjecture of that record's §4 is false at Γ = C_q for every prime q. (b) In the fibred coordinate Ẑ = (1 + ay)((1 + ay)z + (m − 1)y)/D_m(ay), ν has the form ν_r of centraliser-prime-kernel-genuine Proposition 4 with r = m − 2 and w(Z) = aZ². So every r ≥ 1 is realised by a genuine species, at every prime, and Proposition 4's converse holds in this family.
- **hypotheses:** species in the sense of `bll-2013` Definition 1.3 (p. 9), with finite F[U]. Statements 1–3 concern formal maps and hold for virtual ℚ-species. Statement 4 builds genuine species. Statement 5 a is about the vertical PDE at one cyclic subgroup. It does not produce a species V commuting with G, and it says nothing about whether the centraliser of W_G is larger than ℚW_G.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), only through Definition 1.3 (p. 9) and the plethystic formula Theorem 2.15 c (p. 39), as located by the drawn-on records. The cycle index of a molecular species X^n/H is the cycle index of the permutation group H; this standard description is used as in centraliser-prime-kernel-genuine, and its locator is `unknown` here. `bll-1998` was *not read*, so whether it states any of this is `unknown`. Möbius maps, their affine form in u = −1/z, and first-order difference equations for formal series are standard tools. No priority is claimed.
- **dependencies:** [centraliser-prime-kernel-genuine](centraliser-prime-kernel-genuine.md) (Lemma 2, Proposition 4, Proposition 5), [centraliser-prime-kernel](centraliser-prime-kernel.md) (S_q, λ, the certificate of Proposition 3), [centraliser-prime-order](centraliser-prime-order.md) (Lemma 1, Theorem 3 b, the formula for ρ, and the §4 conjecture), [centraliser-cycle-index](centraliser-cycle-index.md) (the field ν on D).

## 1. Membership and the quadratic reduction

Statement (1): Φ is tangent to the identity, so Φ = exp ν with ν = log Φ, and Ad_Φ = exp(ad ν) on formal vector fields. So Φ_*(φ∂_z) = φ∂_z iff [ν, φ∂_z] = 0. Φ preserves y and moves fibres by g, so Φ_*(φ∂_z) = φ∂_z reads φ(F, g(y)) = F_z·φ. The ∂_z-component of [ν, φ∂_z] = 0 is the defining equation of S_q.

**Lemma 1.** For Φ = (s(y)g_a(z), g_a(y)), every φ ∈ S_q has the form A(y) + B(y)z + C(y)z², with
- (i) A(g(y)) = s(y)A(y),
- (ii) B(g(y)) − B(y) = 2aA(y),
- (iii) s(y)C(g(y)) − C(y) = aB(g(y)) − a²A(y),

where g = g_a. Conversely, every such triple gives an element of S_q.

*Proof.* Put u = −1/z. The fibre map z ↦ s z/(1 − az) becomes the affine map u ↦ (u + a)/s. A vertical field φ∂_z equals V∂_u with V = u²φ(−1/u). For φ ∈ ℚ[[z, y]], V is a polynomial of degree ≤ 2 in u plus a series V₋ in u⁻¹ without constant term, with coefficients in ℚ[[y]]. The commutation of (1) becomes V(g(y), (u + a)/s) = V(y, u)/s. Substituting u ↦ (u + a)/s keeps both parts separate, so V₋ satisfies the same equation. If V₋ ≠ 0, let y^e be its lowest power of y, with coefficient v(u) ≠ 0. Since g(y) = y + O(y²) and s = 1 + O(y), the y^e coefficient of the equation is v(u + a) = v(u). If cu^{−k} is the leading term of v, then v(u + a) − v(u) has leading term −kacu^{−k−1} ≠ 0. That is a contradiction, so V₋ = 0, and φ has degree ≤ 2 in z. For the equations, multiply φ(m(z)) = m′(z)φ(z), where m(z) = s z/(1 − az) and m′ = s/(1 − az)², by (1 − az)², and compare the coefficients of z⁰, z¹ and z². ∎

## 2. Classification

Three one-variable facts, with g = g_a. Write (g/y)^e = (1 − ay)^{−e} = 1 + eay + O(y²).
- (a) b(g) = b with b ∈ ℚ[[y]] forces b to be constant. The map b ↦ b(g) − b has image y²ℚ[[y]]: b = cy^k (k ≥ 1) goes to kacy^{k+1} + ⋯, which is triangular.
- (b) A(g) = sA has a non-zero solution iff m ∈ ℕ, and the solutions are then a line of series y^m·U with U(0) ≠ 0. Indeed, A = y^eU with U(0) ≠ 0 gives (g/y)^e U(g) = sU. Its y¹ coefficient gives ea = σ, so e = m. Then log U(g) − log U = log s + m log(1 − ay) has no y¹ term, so (a) solves it uniquely up to an additive constant.
- (c) The map C ↦ sC(g) − C sends cy^k to (σ + ka)cy^{k+1} + ⋯. Its image lies in yℚ[[y]]. It is injective unless m ∈ {0, −1, −2, …}, and then its kernel is the line of series y^{−m}·U with U(0) ≠ 0, by the argument of (b).

**Theorem 2.** Statement (2) holds.

*Proof.* Take φ = A + Bz + Cz² as in Lemma 1.

*If A = 0.* By (ii) and (a), B = b is constant. The right side of (iii) is then ab, and the left side has no constant term, so b = 0. Then sC(g) = C, and by (c) C = 0 unless m ∈ {0, −1, …}, when C spans a line with exact y-order −m.

*If A ≠ 0.* By (b), m ∈ ℕ and A spans a line with exact order m. (ii) needs 2aA ∈ y²ℚ[[y]], so m ≥ 2. Then B = B₀ + b, with B₀ ∈ yℚ[[y]] unique, and B₀ = (2/(m − 1))y^{m−1} + ⋯, since (y^{m−1})(g) − y^{m−1} = (m − 1)ay^m + ⋯. In (iii) the constant term of the right side is ab, so b = 0. By (c), with m ≥ 2, the C ↦ sC(g) − C map is injective with image yℚ[[y]], so C is unique. Its leading term c·y^{m−2} satisfies (σ + (m − 2)a)c = a·2/(m − 1), so c = 1/(m − 1)² ≠ 0.

Collecting cases: m ∉ ℤ or m = 1 gives 0. For m = 0 the solution has A = 0 and C(0) ≠ 0 (λ ≠ 0). For m ≤ −1 it has A = B = 0 and C exactly divisible by y^{−m}. For m = 2, C(0) = 1 ≠ 0. For m ≥ 3, A, B and C have exact orders m, m − 1 and m − 2, so φ is exactly divisible by y^{m−2} and φ(z, 0) = 0. In each case the solution space has dimension 1, because each step was forced up to a scalar. ∎

For s = 1 (m = 0), Φ is decoupled and the line is spanned by z², which is w up to a scalar. That is the expected λ ≠ 0 element. For m ≤ −1, s has a negative coefficient σ < 0 when a > 0, so c_{1,1} = σ < 0, and no genuine species has such a map.

## 3. The closed form

**Proposition 3.** Let m ≥ 2, s = 1 + may and ζ = (1 + ay)z + (m − 1)y. Then φ_m = y^{m−2}ζ²/D_m(ay) satisfies φ_m(F, g(y)) = F_z·φ_m, where F = s·g_a(z) and g = g_a.

*Proof.* Since 1 + ag(y) = 1/(1 − ay),

  ζ(F, g(y)) = [(1 + may)z/(1 − az) + (m − 1)y]/(1 − ay) = [(1 + ay)z + (m − 1)y]/((1 − ay)(1 − az)) = ζ/((1 − ay)(1 − az)).

Also 1 + ia·g(y) = (1 + (i − 1)ay)/(1 − ay), so D_m(a·g(y)) = D_{m−1}(ay)/(1 − ay)^m, and g(y)^{m−2} = y^{m−2}/(1 − ay)^{m−2}. Multiplying,

  φ_m(F, g(y)) = y^{m−2}ζ²/((1 − az)²D_{m−1}(ay)).

On the other side, F_z = (1 + may)/(1 − az)² and D_m(ay) = (1 + may)D_{m−1}(ay), which gives the same expression. ∎

The series solution of Lemma 1 for s = 1 + may, multiplied by D_m(ay), gives A·D_m = y^m, B·D_m = (2/(m − 1))y^{m−1}(1 + ay) and C·D_m = y^{m−2}(1 + ay)²/(m − 1)². That is φ_m/(m − 1)², and it is how the closed form was found. For m = 3, a = 1, ζ = (1 + y)z + 2y is the translation Z = z + 2y of centraliser-prime-kernel-genuine Proposition 5, rescaled by 1 + y.

Witness: W1 checks Proposition 3 exactly through weight 22 for m = 2, …, 6, a = 1, 2, 3 at q = 2, 3. W2 checks fφ_z + w(y)φ_y = φf_z for ν = log Φ computed independently. W3 checks the exact y-order of φ. W7 runs the λ = 1 certificate of centraliser-prime-kernel Proposition 3 at q = 2, a = 1, E = 12: it is infeasible for m = 3 (no λ = 1 element) and feasible for m = 2.

## 4. Genuine realisation

**Theorem 4.** Statement (4) holds.

*Proof.* Apply Lemma 2 of centraliser-prime-kernel-genuine (diagonal realisation) to F = (1 + may)g_a(z). Its coefficients are g_n = a^{n−1}, c_{j,1} = ma^j for j ≥ 1, and c_{j,b} = 0 for b ≥ 2 and for j = 0. The molecular species used for c_{j,1} is X^j·(X^q/⟨σ₁⟩) = X^j·C_q, whose restriction is (z^{j+q} + (q − 1)z^j y)/q. Lemma 2 asks for c_{j,1} ∈ ((q − 1)/q)ℕ. Since (q − 1) | ma, c_{j,1}/(q − 1) = ma^j/(q − 1) ∈ ℕ, so the multiplicity qc_{j,1}/(q − 1) is a non-negative integer. It also asks that the free remainder at size n be a non-negative integer. For n ≤ q there is no fixed-point term and the remainder is a^{n−1}. For n > q, with j = n − q ≥ 1, it is a^{n−1} − ma^{n−q}/(q − 1) = a^{n−q}(a^{q−1} − m/(q − 1)). This is an integer, and it is ≥ 0 iff m ≤ (q − 1)a^{q−1}.

m₀(1) = 1 gives G₁ = X. With g₂ = a ≥ 1 and g₃ = a², the formula of centraliser-prime-order gives ρ = 1 − g₃/g₂² = 0. c_{1,1} = ma ≠ 0, so G is not decoupled. The C_q mark map of G is (F, g_a(y)) by Lemma 1 of centraliser-prime-order. So Theorem 2 with σ/a = m and Proposition 3 give S_q(G). For q = 2 and m = a = 3, m₀(n) = 3^{n−2}(3 − 3) = 0 for n ≥ 3, and the multiplicity of X^j·E₂ (C₂ = E₂) is 2·3^{j+1}. So G = X + 3X² + Σ_{j≥1} 2·3^{j+1}X^jE₂ = X + 3X² + 18X·E₂·L(3X). ∎

Witness: W4 builds the decomposition for (q, m, a) = (2, 3, 3), (3, 3, 2), (5, 3, 4), (2, 4, 4) and (3, 5, 4) through size 30 or 31. It checks that the multiplicities are non-negative integers, and it recomputes the restriction from the cycle types of the powers of a q-cycle (permutations, not formulas). W5 checks ρ = 0 and c_{1,1} ≠ 0. W6 checks the q = 2 example. Mutation M3 (a = 2 at q = 2, m = 3, so m > (q − 1)a^{q−1}) gives negative free multiplicities and is detected.

**Why the earlier example failed and this one does not.** F* of centraliser-prime-kernel-genuine Proposition 5 has c_{n−q,1} growing linearly in n against g_n = 1. Here c_{j,1}/g_{j+q} = m/a^{q−1} is constant in j. That is because F = s(y)g_a(z) is a product. In the fibre coordinate u = −1/z each fibre map is affine, and s only rescales it. The search of the log (attempt 2) shows how the normal form, read through h and K, tends to produce a composition term (ακ)∘g that dominates.

## 5. Consequences

*(a) The C_q vertical problem.* centraliser-prime-order Theorem 3 (b) reduces the centraliser of W_G at C_p to φ ∈ yℚ[[z, y]] solving fφ_z + w(y)φ_y = φf_z. Its §4 conjectures that this has only φ = 0 for every G. For the species of Theorem 4 with m ≥ 3, φ_m is a non-zero solution at p = q. So the conjecture is false at Γ = C_q for genuine species, at every prime. Theorem 4 there (free G) and Theorem 3 c (ρ ≠ 0) are sharp in this sense: the species here are neither free nor of non-zero residue. A non-zero PDE solution is not a species. Whether some virtual V ∉ ℚW_G commutes with W_G for these G, and whether cycle-index rigidity holds for them, is not decided here.

*(b) Proposition 4 of centraliser-prime-kernel-genuine, realised.* Write ∂_z = (1 + ay)∂_ζ and ζ = κ(y)Ẑ with κ = D_m(ay)/(1 + ay). Then κ(0) = 1 and φ_m∂_z = y^{m−2}Ẑ²∂_Ẑ = a⁻¹y^{m−2}w(Ẑ)∂_Ẑ, where w(Z) = aZ² is the iterative logarithm of g_a. Write ν = A∂_Ẑ + w(y)∂_y in the coordinates (Ẑ, y). Then [ν, y^r w(Ẑ)∂_Ẑ] = 0 with r = m − 2 gives L(A) = r(w(y)/y)w(Ẑ), as in the proof of Proposition 4 there. So A = w(Ẑ)[1 + β(y) + r(w(y)/y)T(Ẑ)] with T = −1/(aẐ), and A(Ẑ, 0) = w(Ẑ) gives β(0) = 0. So ν is fibred-conjugate to ν_r. Every r ≥ 1 occurs for a genuine species at every prime. That record's open question ("whether some genuine species has the C_q mark field ν*, or any ν_r") is answered for "any ν_r". Whether ν* itself is realised is not decided.

*(c) m = 2.* The species of Theorem 4 with m = 2 (for example q = 2, a = 2) have ρ = 0, are not decoupled, and have S_q equal to a line with λ ≠ 0. By centraliser-prime-kernel Theorem 1, their fields are fibred-conjugate to (1 + β(y))w(Z)∂_Z + w(y)∂_y.

## 6. What remains

- Cycle-index rigidity for the species of Theorem 4, and for the G of centraliser-prime-kernel-genuine Theorem 3. The vertical problem at C_q now has a non-zero solution, so the descent of centraliser-cycle-index cannot be used. The question is whether φ_m extends to a compatible solution at every cyclic subgroup (statement 1′ of centraliser-prime-order), which would be needed for it to come from a species.
- Whether every λ = 0 element, for every ρ = 0 field, comes from some ν_r (the converse of Proposition 4 in general). §5 b proves it only for this family.
- Whether ν* of Proposition 5 there (not a product) is the field of a genuine species.
- Non-cyclic marks, multisort and weighted versions: not considered. No second reader.
