# Genuine species can have a non-zero prime kernel: a fibred translation, realised exactly

- **id:** `centraliser-prime-kernel-genuine`
- **kind:** law, construction and counterexample. A one-scalar-per-order description of the λ = 1 obstruction in the prime kernel S_q of [centraliser-prime-kernel](centraliser-prime-kernel.md); an explicit genuine species, at every prime q, that has ρ ≠ 0, is not decoupled at q and has S_q ≠ 0, which refutes the genuine-species conjecture of that record's §4; and, for ρ = 0, a normal form that produces y-divisible elements of S_q, with an explicit field whose time-one map has non-negative coefficients.
- **notation:** as in [centraliser-prime-kernel](centraliser-prime-kernel.md). q is prime, z = x₁, y = x_q, F(z, y) = Z_G|_{x₁, x_q} = Σ c_{j,b} z^j y^b, g(z) = F(z, 0) the exponential generating series, Φ_G = (F(z, y), g(y)) the C_q mark map, ν = log Φ_G = f(z, y)∂_z + w(y)∂_y, w = f(·, 0) = c_k z^k + ⋯, ρ = Res 1/w, S_q(G) = {φ : [ν, φ∂_z] = 0}, λ given by φ(z, 0) = λw(z). For n ≥ 1, σ_b denotes a product of b disjoint q-cycles in S_n (n ≥ qb), and Q_{j,b} the molecular species X^{j+qb}/⟨σ_b⟩, where σ_b moves the last qb points. A species is **genuine** when its cycle index is a non-negative integer combination of cycle indices Z(H) of subgroups H ≤ S_n, that is, when it is a sum of molecular species X^n/H.
- **standing:** Proposition 1 independently proved (it re-reads the proof of centraliser-prime-kernel Theorem 1). Lemma 2, Theorem 3 and Proposition 5 independently proved. Proposition 4 independently proved, with an exact computation. The checks are in research/construction-discovery/prime-kernel-genuine/witness.py: 20 checks at q = 2, 3, 5 through size 24 or 25, about 10 seconds. One frozen mutation was not detected and is reported in the log. No second reader.
- **statement:** (1) **One scalar per order.** For k = 2 and ρ ≠ 0, S_q(G) has a λ = 1 element iff, for every n ≥ 1, c_{0,n} = −Ψ_n, where Ψ_n is a polynomial in the coefficients of F of weight < qn. All other coefficients are unconstrained. (For general k there are k − 1 scalars per order.) (2) **Diagonal realisation.** Every non-identity element of ⟨σ_b⟩ has cycle type 1^j q^b, so Z_{Q_{j,b}}|_{x₁, x_q} = (z^{j+qb} + (q − 1)z^j y^b)/q. Hence F is the restriction of a genuine species if every c_{j,b} (b ≥ 1) lies in ((q − 1)/q)ℕ and, for every n, g_n − (1/(q − 1))Σ_{b ≥ 1} c_{n−qb,b} lies in ℕ. (3) **The counterexample.** Let g₁ = 1 and g_m = (q − 1)2^m m! for m ≥ 2, and put F(z, y) = g(z + y) − g(y). Then F is the C_q mark series of the genuine species G = Σ_n m₀(n)X^n + Σ_{j ≥ 1, b ≥ 1} m_{j,b} Q_{j,b}, with m_{j,b} = q·binom(j + b, b)g_{j+b}/(q − 1) and m₀(n) = g_n − Σ_b binom(n − (q − 1)b, b)g_{n−(q−1)b}/(q − 1), all non-negative integers. G = X + G₂ + ⋯ with G₂ ≠ 0, ρ(G) ≠ 0, G is not decoupled at q, and S_q(G) is the line through w(z + y). So the conjecture of centraliser-prime-kernel §4 is false at every prime. (4) **ρ = 0: y-divisible elements.** If ρ = 0, T is a Laurent antiderivative of 1/w, r ≥ 1, and ν is fibred-conjugate to ν_r = w(Z)[1 + β(y) + r(w(y)/y)T(Z)]∂_Z + w(y)∂_y, then y^r w(Z)/Z_z ∈ S_q. For w = z², r = 1 and Z = z + 2y this gives ν* = (z² + 3yz)∂_z + y²∂_y with y(z + 2y)² ∈ S_q. The time-one map of ν* has non-negative coefficients, but it is not the C_2 mark series of a genuine species (it fails at n = 4).
- **hypotheses:** species in the sense of `bll-2013` Definition 1.3 (p. 9), with finite F[U]. G need not be a polynomial species: G[U] is finite for each U, but G may have structures of every size. Statements 1–3 concern the restriction to D = {1, q} only. Statement 3 says nothing about marks at other subgroups, and G's cycle index away from {x₁, x_q} is the one its molecular decomposition gives.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), only through Definition 1.3 (p. 9) and the plethystic formula Theorem 2.15 c (p. 39), as located by the drawn-on records. That the cycle index of the molecular species X^n/H is the cycle index of the permutation group H is used as the standard description of molecular species. It is not re-located here in either source, so its locator is `unknown`. `bll-1998` was *not read*, so whether it states any of this is `unknown`. No priority is claimed.
- **dependencies:** [centraliser-prime-kernel](centraliser-prime-kernel.md) (Theorem 1, Corollary 2, Proposition 3, Proposition 5), [centraliser-cycle-index](centraliser-cycle-index.md) (the field ν on D, the descent Theorem 5, Theorem 10), [centraliser-prime-order](centraliser-prime-order.md) (Theorem 3 c, Theorem 4 and the §4 conjecture on the vertical problem).

## 1. The obstruction is one scalar per order

**Proposition 1.** Run the proof of centraliser-prime-kernel Theorem 1 forwards. At y-order n, with Z = z + Σ_{j<n} y^j u_j and β = Σ_{j<n} β_j y^j already chosen, let R_n(z) be the y^n coefficient of ν(Z) − (1 + β(y))w(Z). Adding y^n u_n to Z and β_n y^n to β changes it by y^n(L(u_n) − β_n w) + O(y^{n+1}), where L(u) = wu′ − w′u. The image of (u, β) ↦ L(u) − βw is z^{k−1}ℚ[[z]] when ρ ≠ 0. So order n is solvable iff the coefficients of z^0, …, z^{k−2} of R_n vanish. For k = 2 this is one scalar, [z^0 y^n] of ν(Z) − (1 + β)w(Z). It equals c_{0,n} plus a polynomial in coefficients of weight < qn.

*Proof.* L(z^m) = (m − k)c_k z^{m+k−1} + ⋯, so L reaches every degree ≥ k − 1 except 2k − 1 (from m = k, where u = w is the kernel). βw = βc_k z^k + ⋯. The degree 2k − 1 is reached by the combination that clears the residue of (R_n + βw)/w², which is possible iff ρ ≠ 0 (the residue of β/w is βρ). Degrees below k − 1 are reached by nothing. For k = 2, the z^0 y^n coefficient of ν(Z) is f's z^0 y^n coefficient. The logarithm f = log Φ_G differs from F − z by terms built from coefficients of lower weight, which gives the last sentence. ∎

The algorithm is research/…/lib.py `obstruction`. On the 24 non-decoupled pairs of the prime-kernel-lines batch and G_v, it finds an obstructed order exactly when the exact certificate of centraliser-prime-kernel Proposition 3 is infeasible (crosscheck.py, 24 of 24). The order is n where the certificate fails at E ≈ qn + k.

So a genuine counterexample needs c_{0,n} = −Ψ_n ≥ 0 at each order, with the right denominators. For k = 2, q = 3, g₂ = 1 and g₃ = 0, the order-2 condition is c_{0,2} = c(c − 2)/4 in c = c_{1,1} (slopes.py). Its non-negative integral solution c = 2, c_{0,2} = 0 is the fibred translation Z = z + y, which suggested §2.

## 2. A genuine species with S_q ≠ 0

**Lemma 2 (diagonal realisation).** Fix n. Let c_{n−qb,b} ∈ ((q − 1)/q)ℕ for 1 ≤ b ≤ ⌊(n − 1)/q⌋, c_{0,n/q} = 0 if q | n, and g_n − (1/(q − 1))Σ_b c_{n−qb,b} = m₀ ∈ ℕ. Then m₀X^n + Σ_b (q c_{n−qb,b}/(q − 1)) Q_{n−qb,b} is a genuine species of size n whose restriction to {x₁, x_q} is g_n z^n + Σ_b c_{n−qb,b} z^{n−qb} y^b.

*Proof.* The cycle index of X^n/H is (1/|H|)Σ_{h∈H} Π_d x_d^{e_d(h)}. For H = ⟨σ_b⟩ of order q, the q − 1 non-identity elements are powers σ_b^i with q ∤ i, each a product of b disjoint q-cycles fixing the other n − qb points. So Z_{Q_{j,b}} restricted to x₁, x_q is (z^n + (q − 1)z^j y^b)/q, and Z_{X^n} = x₁^n. Adding up gives the claim. ∎

**Theorem 3.** Let q be prime. Put g₁ = 1, g_m = (q − 1)2^m m! for m ≥ 2, g = Σ g_m z^m, and F(z, y) = g(z + y) − g(y). Then:
- (a) c_{j,b} = binom(j + b, b)g_{j+b} for j ≥ 1, b ≥ 0, and c_{0,b} = 0.
- (b) F is the restriction to {x₁, x_q} of the genuine species G of statement (3). The multiplicities m_{j,b} and m₀(n) are non-negative integers.
- (c) Φ_G = (F(z, y), g(y)) = T⁻¹ ∘ (g, g) ∘ T with T(z, y) = (z + y, y). So ν = T*(w(Z)∂_Z + w(y)∂_y), where w is the iterative logarithm of g, and condition (ii) of centraliser-prime-kernel Theorem 1 holds with Z = z + y and β = 0.
- (d) G₁ = X, G₂ ≠ 0 (k = 2), ρ(G) ≠ 0, and G is not decoupled at q. S_q(G) is the line through w(z + y).

*Proof.* (a) g(z + y) − g(y) = Σ_m g_m((z + y)^m − y^m) = Σ_m g_m Σ_{j≥1} binom(m, j)z^j y^{m−j}.

(b) Apply Lemma 2 at each n. Since j + b ≥ 2 whenever j ≥ 1 and b ≥ 1, every c_{j,b} with b ≥ 1 is binom(j + b, b) times some g_m with m ≥ 2. That is a multiple of q − 1, so it lies in ((q − 1)/q)ℕ, and c_{j,b}/(q − 1) ∈ ℕ. So m₀(n) is an integer. It remains to show m₀(n) ≥ 0. For n = 1 there is no b. For n ≥ 2, with m = n − (q − 1)b ≥ 2 and j = n − qb ≥ 1,

  binom(m, b)g_m / ((q − 1)g_n) = (1/(q − 1)) · 2^{−(q−1)b} · [m!/(b!(n − qb)!)] · [m!/n!].

Now m!/(n − qb)! is a product of b factors, each at most m. And n!/m! is a product of (q − 1)b ≥ b factors, each at least m + 1. So the bracketed product is less than 1/b!, and the whole ratio is less than 2^{−(q−1)b}/b!. Summing over b ≥ 1, Σ_b c_{n−qb,b}/(q − 1) ≤ g_n(e^{2^{−(q−1)}} − 1) ≤ g_n(e^{1/2} − 1) < g_n. So m₀(n) > 0.

(c) T(z, y) = (z + y, y); (g, g)∘T = (g(z + y), g(y)); T⁻¹(u, v) = (u − v, v). The composite is (g(z + y) − g(y), g(y)), which is Φ_G by (a) and (b). The y-component is right because Φ_G's y-component is g(y) for every species at D = {1, q} (x_{q²} = 0 on D). Logarithms commute with conjugation: ν = T*(log(g, g)) = T*(w(Z)∂_Z + w(y)∂_y). In the coordinates (Z, y) = (z + y, y), ν(Z) = w(Z).

(d) m₀(1) = g₁ = 1 gives G₁ = X, and g₂ = 8(q − 1) ≠ 0 gives k = 2. By centraliser-prime-order, ρ = 1 − 2|G[3]|/(3|G[2]|²) = 1 − g₃/g₂². Here g₃/g₂² = 48(q − 1)/(64(q − 1)²) = 3/(4(q − 1)) ≠ 1, so ρ ≠ 0. c_{1,1} = 2g₂ ≠ 0, so G is not decoupled at q. By (c) and centraliser-prime-kernel Theorem 1, w(Z)/Z_z = w(z + y) ∈ S_q. By Corollary 2 there, S_q is that line. ∎

Values: ρ = 1/4, 5/8, 13/16 at q = 2, 3, 5. The free part dominates by a wide margin. At q = 2 the bound e^{1/C} − 1 < 1 needs C > 1/ln 2, and C = 1 does fail there: m₀(6) < 0 (W8). At q = 3, 5 and 7, even C = 1 keeps every m₀(n) ≥ 0 through n = 60 (log; not proved for all n). Any g with g_m ∈ (q − 1)ℕ for m ≥ 2, g₃ ≠ g₂² and the domination inequality works equally well. Theorem 3 uses the simplest translation, Z = z + y. Translations Z = z + ay with a ∈ ℕ, and the time-one forms (1 + β(y))w(Z)∂_Z, satisfy (ii) as well and are not pursued.

**What this changes.** The positivity obstruction that ruled out the virtual species G_v of centraliser-prime-kernel Proposition 5 is a shortage of free mass. The term x₁x₃ needs structures on 4 points, and G_v has none. With g growing like 2^m m!, the free orbits pay for every fixed-point term, and the marks are integral. The conjecture of centraliser-prime-kernel §4 is therefore false for genuine species at every prime. S_q(G) = 0 is not implied by ρ ≠ 0 and non-decoupling, even with positivity and integrality of marks. For G, the descent theorem of centraliser-cycle-index (Theorem 5 there) does not apply. Whether G has cycle-index rigidity is not decided here. The conjugation T acts only at D = {1, q}, and G was built only there.

## 3. ρ = 0: y-divisible elements of S_q

When ρ = 0, centraliser-prime-kernel Corollary 2 fails: λ no longer determines φ, and elements with y | φ (λ = 0) are the *vertical problem* of centraliser-prime-order. That record's §4 conjectures that the vertical problem has only the zero solution for every G. Theorem 4 there proves it for free G, and Theorem 3 c proves it at C_p when ρ ≠ 0.

**Proposition 4.** Let ρ = 0, so 1/w has a Laurent antiderivative T with a pole of order k − 1, and wT ∈ ℚ[[Z]]. For r ≥ 1 and β ∈ yℚ[[y]], put A = w(Z)[1 + β(y) + r(w(y)/y)T(Z)] ∈ ℚ[[Z, y]] and ν_r = A∂_Z + w(y)∂_y. Then [ν_r, y^r w(Z)∂_Z] = 0. So if ν is fibred-conjugate to some ν_r, then y^r w(Z)/Z_z is a non-zero element of S_q with λ = 0.

*Proof.* A(Z, 0) = w(Z), and w(y)/y ∈ y^{k−1}ℚ[[y]]. With X₀ = w(Z)∂_Z, [A∂_Z, X₀] = −L(A)∂_Z, and L(A) = w²(A/w)′ = w²·r(w(y)/y)/w = r(w(y)/y)w(Z). So [ν_r, y^r X₀] = r y^{r−1}w(y)X₀ − y^r r(w(y)/y)X₀ = 0. Vertical fields and the y-component are preserved by fibred changes, which gives the last sentence, as in Theorem 1 there. ∎

When ρ ≠ 0, T contains ρ log Z and A is not a power series. That is the residue argument of centraliser-prime-order Theorem 3 c read as a normal form. Only sufficiency is proved: whether every λ = 0 element arises from some ν_r is not shown.

**Proposition 5 (an explicit field).** With w = z², T = −1/Z, r = 1, β = 0 and Z = z + 2y, ν_r becomes ν* = (z² + 3yz)∂_z + y²∂_y. Then:
- (a) φ = y(z + 2y)² ∈ S_q. Directly: fφ_z + y²φ_y − φf_z = y(z + 2y)[2z(z + 3y) + y(z + 6y) − (z + 2y)(2z + 3y)] = 0.
- (b) ρ = 0, and ν* is not decoupled.
- (c) F* = exp(ν*)(z) = (1 − y)(z + 2y)/(1 − (z + 2y)(1 − y/2)) − 2y/(1 − y), with non-negative coefficients and F*(0, y) = 0.
- (d) F* is not the C₂ mark series of a genuine species: at n = 4 it needs an S₄-set of 24 points on which a transposition fixes 18 and a double transposition fixes none.

*Proof.* (b) w = z² has no residue; f has the yz term. (c) The y-flow is y/(1 − ty). With u = 1/Z, u̇ = −1 + ryu, which integrates to the formula; then substitute Z = z + 2y and subtract 2·y/(1 − y). ν* has non-negative coefficients, so every ν*^m z/m! does too. At z = 0, (1 − y)·2y/(1 − y)² − 2y/(1 − y) = 0. (d) Any S₄-set whose double transpositions fix nothing is a union of orbits S₄/H with H containing no double transposition, so H is 1, ⟨(12)⟩, C₃ or S₃. These orbits have (size, points fixed by a transposition) = (24, 0), (12, 2), (8, 0) and (4, 2), so a transposition fixes at most half the points. But 18/24 = 3/4. The marks are F*'s: 4!·[z⁴]F* = 24, 2!·1!·2·[z²y]F* = 18, 2!·2²·[y²]F* = 0 (rho0_example.py). ∎

So positivity and integrality of the C_q series are not enough for genuineness. Lemma 2 cannot help with F* or its dilations F*(cz, cy)/c: g_n = c^{n−1}, while c_{n−q,1} grows linearly in n. At c = 2, size 4 passes (36 copies of X⁴/S₃ and 2 free orbits). Whether some genuine species has the C_q mark field ν*, or any ν_r, is **open**. Larger subgroups give more fixed points per unit of mass, but they also mark several cycle types at once. The C_p case of the conjecture of centraliser-prime-order §4 is therefore still open for genuine species with ρ = 0. It is false for formal fields and for virtual ℚ-species: Lemma 2 with arbitrary rational multiplicities realises F*.

## 4. What remains

- ρ = 0 for genuine species: realise some ν_r (Proposition 4) by a genuine species, or show that integrality of marks at all cyclic and dihedral subgroups excludes it. Proposition 5 (d) shows that the obstruction has to come from the Burnside ring, not from coefficient signs.
- Cycle-index rigidity for the G of Theorem 3. The descent no longer applies. The question is whether a species commuting with G has the cycle index of an iterate.
- Whether every λ = 0 element comes from a ν_r (a converse to Proposition 4).
- Non-cyclic marks, multisort and weighted versions: not considered. No second reader.
