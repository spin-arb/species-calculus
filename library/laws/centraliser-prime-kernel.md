# The prime kernel is a normal-form question: exact certificates, and a virtual counterexample

- **id:** `centraliser-prime-kernel`
- **kind:** law and construction. The law characterises when the unconstrained prime kernel S_q(G) of [centraliser-cycle-index](centraliser-cycle-index.md) is non-zero: exactly when the C_q mark field of log G is, after a fibred change of the free-point variable, a y-dependent multiple of the one-variable field plus the free-orbit dynamics. The construction is a finite exact linear system whose infeasibility proves S_q = 0. Together they decide the three species left open by the conjecture in centraliser-cycle-index §5, show that conjecture false for virtual species, and extend cycle-index rigidity to a further list of genuine species.
- **notation:** as in [centraliser-cycle-index](centraliser-cycle-index.md): q prime, z = x₁, y = x_q, ν = ν_ξ = f(z, y)∂_z + w(y)∂_y on D = {1, q}, f = Z_ξ|_{{1,q}}, f(z, 0) = w(z) = c_k z^k + ⋯ (k ≥ 2), ρ = Res 1/w, and S_q(G) = {φ ∈ ℚ[[z, y]] : fφ_z + w(y)φ_y = φf_z}. Equivalently S_q is the set of φ with [ν, φ∂_z] = 0. L(u) = wu′ − w′u. A **fibred change** is Z = Z(z, y) ∈ ℚ[[z, y]] with Z(z, 0) = z, keeping y. Weight: z has weight 1, y has weight q.
- **standing:** Theorem 1, Corollary 2 and Proposition 3 independently proved. Proposition 4 is proved from Proposition 3 by exact rational linear algebra (finite computations, each a complete proof of its instance). Proposition 5 is proved, with a computational check of a closed form. §4 records a conjecture and evidence. The checks are in research/construction-discovery/prime-kernel-lines/witness.py: 42 checks, about 2 seconds. Two named mutations are each detected; a third was not and is recorded in the log. No second reader.
- **statement:** (1) **Normal form.** S_q(G) contains φ with φ(z, 0) = w(z) if and only if a fibred change Z and β ∈ yℚ[[y]] give ν(Z) = (1 + β(y))w(Z), that is, ν = (1 + β(y))w(Z)∂_Z + w(y)∂_y. Then φ = w(Z)/Z_z. ρ plays no part. (2) **A line at most.** If ρ ≠ 0, S_q(G) is 0 or the line through that φ. (3) **Exact certificate.** The equations of weight ≤ E involve only the coefficients of φ of weight ≤ E − 1. So if the finite system (equations of weight ≤ E, and φ(z, 0) = w(z) through weight E − 1) has no rational solution and ρ ≠ 0, then S_q(G) = 0. (4) **Decided species.** S_q = 0 at every prime where G is not decoupled, for X + E₂ + E₄, X + E₂ + X·C₃, X + E₂ + X²·C₃ (the §5 conjecture species), X + E₂ + E₅, X + E₂ + C₄, X + E₂ + E₂·E₃, X + E₂ + X·E₄, X + E₂ + E₆, X + C₃ + E₄, X + C₃ + X²·E₂ X + E₃ + C₄, X + E₂ + X·C₅, X + E₂ + E₇, X + E₂ + X·E₂·C₃ and X + C₃ + E₂·E₂. Each of these has cycle-index rigidity: a species H with H[∅] = ∅ commuting with it has Z_H = 0 or Z_H = Z_{G^⟨t⟩}. (5) **Virtual counterexample.** For K = X + 3E₃ − X·E₂ and G_v = K^⟨−1⟩ ∘ (X + E₂) ∘ K, Z_{G_v}|_{{1,3}} = x₁ + x₁²/2 + x₁x₃. G_v has ρ = 1, is not decoupled at 3, and w(z + y) ∈ S_3(G_v). So the §5 conjecture fails for virtual ℚ-species. No genuine species has that restriction.
- **hypotheses:** species in the sense of `bll-2013` Definition 1.3 (p. 9), with finite F[U]; G = X + G_k + ⋯, G_k ≠ 0, k ≥ 2. Statements 1–3 use only the field ν, so they hold for virtual ℚ-species. Statement 4 uses centraliser-cycle-index Theorem 10, which needs a genuine species (Lemma 9 there). As there, only cyclic subgroups are seen: the conclusion is equality of cycle indices, not of all marks.
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9) only through the definitions and the plethysm (Definition 1.3, p. 9; Theorem 2.15 c, p. 39) already located by the drawn-on record. Neither source is read here for centralisers; `bll-1998` was *not read*, so whether it states any of this is `unknown`. Fibred normal forms of vector fields and formal iteration are standard techniques; no priority is claimed.
- **dependencies:** [centraliser-cycle-index](centraliser-cycle-index.md) (the field ν on D, S_q, Lemma 6 a, Theorem 10, Corollary 11), [centraliser-prime-order](centraliser-prime-order.md) (Theorem 3 c: y | φ and ρ ≠ 0 give φ = 0), [substitution-lie-algebra](substitution-lie-algebra.md) (persistence for virtual ℚ-species), [iteration-times](iteration-times.md) (G^⟨t⟩).

## 1. The normal form

**Theorem 1.** The following are equivalent: (i) some φ ∈ S_q(G) has φ(z, 0) = w(z); (ii) there are a fibred change Z and β ∈ yℚ[[y]] with ν(Z) = (1 + β(y))w(Z).

*Proof.* (ii) ⇒ (i). In coordinates (Z, y) put X = w(Z)∂_Z. It is vertical, and [w(Z)∂_Z, (1 + β(y))w(Z)∂_Z + w(y)∂_y] = 0, because β depends on y only and w(y)∂_y kills every function of Z. In the original coordinates, ∂_Z at fixed y is (1/Z_z)∂_z, so X = φ∂_z with φ = w(Z)/Z_z ∈ ℚ[[z, y]] (Z_z = 1 + O(y) is invertible) and φ(z, 0) = w(z). Commutation does not depend on coordinates, so φ ∈ S_q.

(i) ⇒ (ii). Let X = φ∂_z and σ = ν − X = s∂_z + w(y)∂_y, so s(z, 0) = 0 and [X, σ] = 0. A fibred change preserves all of this, because it maps vertical fields to vertical fields and leaves the y-component w(y) alone. For β ∈ yℚ[[y]], σ − βX still commutes with X, because X(β) = φ∂_zβ = 0.

*Step 1: straighten X.* Suppose, after a fibred change, φ = w(z) + yⁿh(z) + O(y^{n+1}) with n ≥ 1. The ∂_z-component of [X, σ] = 0 reads φs_z − sφ_z = w(y)φ_y. The right side is c_k n y^{n+k−1}h + O(y^{n+k}). Let a be the y-order of s. If a < n + k − 1, the y^a coefficient gives L(s_a) = 0, because the cross terms with yⁿh have order ≥ a + n. So s_a = βw for a constant β, since L(u) = w²(u/w)′. Replace σ by σ − βy^aX, which raises a. This converges y-adically, so we may take a ≥ n + k − 1. At order n + k − 1 the equation is L(s_{n+k−1}) = c_k n h, with s_{n+k−1} ∈ ℚ[[z]] (zero if a is larger). Put u = −s_{n+k−1}/(c_k n) and Z = z + yⁿu(z). Then X(Z) − w(Z) = yⁿ(h + L(u)) + O(y^{n+1}) = O(y^{n+1}), so in the coordinate Z, φ = w(Z) + O(y^{n+1}). Composing these changes converges y-adically to a fibred Z with X = w(Z)∂_Z.

*Step 2: read off ν.* In (Z, y), write ν = r∂_Z + w(y)∂_y with r = ν(Z). Then [w(Z)∂_Z, ν] = 0 gives L(r) = 0 in Z, because w(y)∂_y kills w(Z). So r = A(y)w(Z). At y = 0, Z = z and r = f(z, 0) = w(z), so A(0) = 1. Take β = A − 1. ∎

The proof never uses ρ. Theorem 1 replaces the order-by-order pole count of centraliser-cycle-index Lemma 6 b, which is the first obstruction of Step 1 at n = 1: L(u) = −f₁ + βw is solvable with u ∈ ℚ[[z]] exactly when f₁/w² − β/w has pole order at most k + 1 and no residue. With ρ ≠ 0, β removes the residue, and the pole condition is ord_z f₁ ≥ k − 1.

**Remark (time-one form).** In (ii), ν = A + B with A = w(Z)∂_Z and B = β(y)w(Z)∂_Z + w(y)∂_y, and [A, B] = 0. So, in the coordinates (Z, y), the C_q mark map Φ_G^{{1,q}} = exp ν is (Z, y) ↦ (g^⟨1+γ(y)⟩(Z), g(y)), where g is the exponential generating series of G, g^⟨t⟩ is its iterate at time t ([iteration-times](iteration-times.md)), and γ(y) = ∫₀¹ β(Y_s(y)) ds along the flow Y_s of w(y)∂_y. Read this way, S_q(G) ≠ 0 says that the free-point coordinate of a C_q-fixed structure evolves, after a fibred change, by a y-dependent fractional iterate of G's own one-variable map. It is a fibrewise form of decoupling.

**Corollary 2 (a line at most).** If ρ(G) ≠ 0, then φ ↦ λ (φ(z, 0) = λw(z), centraliser-cycle-index Lemma 6 a) is injective on S_q(G). So S_q(G) is 0, or the line through w(Z)/Z_z of Theorem 1.

*Proof.* If λ = 0, then y | φ, and centraliser-prime-order Theorem 3 c gives φ = 0 when ρ ≠ 0. ∎

## 2. A finite exact certificate

**Proposition 3.** Every term of φ ↦ fφ_z + w(y)φ_y − φf_z raises weight by at least min(k, q) − 1 ≥ 1. So the equations of weight ≤ E involve only the coefficients of φ of weight ≤ E − 1. If the finite rational system consisting of those equations and of φ(z, 0) = w(z) through weight E − 1 is infeasible and ρ(G) ≠ 0, then S_q(G) = 0.

*Proof.* f has no term of weight < min(k, q): f(z, 0) = w(z) = O(z^k), and any term containing y has weight ≥ q. So f∂_z raises weight by ≥ min(k, q) − 1, f_z has weight ≥ min(k, q) − 1, and w(y)∂_y raises weight by (k − 1)q. The truncation of an element of S_q with λ = 1 to weight ≤ E − 1 would therefore solve the finite system. Infeasibility leaves only λ = 0, and Corollary 2 gives φ = 0. ∎

The rule matters. The truncated kernels of centraliser-cycle-index §5 kept unknowns up to a weight Dw and equations up to Dw + k − 1, so the top unknowns were under-determined and only the trend of the lowest weight was evidence. Here no unknown is left out of the equations that see it, and the affine normalisation λ = 1 makes infeasibility a proof. *Mutation M2* (leaving out the unknowns of weight E − 1) makes the positive control of Proposition 5 infeasible, wrongly, and is detected.

**Proposition 4 (decided species).** For each species G in the table, and each prime q at which G is not decoupled, ρ(G) ≠ 0 and the system of Proposition 3 is infeasible at the stated E. So S_q(G) = 0. Every other prime is decoupled, since a structure fixed by a q-cycle needs at least q points and these species have degree ≤ 7. By centraliser-cycle-index Theorem 10, each G has cycle-index rigidity.

| G | k | ρ | E at q = 2 | E at q = 3 | E at q = 5, 7 |
|---|---|---|---|---|---|
| X + E₂ + E₄ | 2 | 1 | 4 | 9 | — |
| X + E₂ + X·C₃ | 2 | 1 | 4 | 9 | — |
| X + E₂ + X²·C₃ | 2 | 1 | 4 | 12 | — |
| X + E₂ + E₅ | 2 | 1 | 4 | 12 | 10 (q = 5) |
| X + E₂ + C₄ | 2 | 1 | 4 | decoupled | — |
| X + E₂ + E₂·E₃ | 2 | 1 | 4 | 12 | — |
| X + E₂ + X·E₄ | 2 | 1 | 4 | 12 | — |
| X + E₂ + E₆ | 2 | 1 | 4 | 9 | 15 (q = 5) |
| X + C₃ + E₄ | 3 | 99/64 | 8 | 9 | — |
| X + C₃ + X²·E₂ | 3 | 33/4 | 9 | 9 | — |
| X + E₃ + C₄ | 3 | 15 | 7 | 9 | — |
| X + E₂ + X·C₅ | 2 | 1 | 4 | decoupled | 15 (q = 5) |
| X + E₂ + E₇ | 2 | 1 | 4 | 12 | 20 (q = 5), 14 (q = 7) |
| X + E₂ + X·E₂·C₃ | 2 | 1 | 4 | 12 | — |
| X + C₃ + E₂·E₂ | 3 | 51/16 | 8 | 9 | — |

A dash means G is decoupled at that prime. Every non-decoupled pair was certified, including those that centraliser-cycle-index Lemma 6 b–c already covers (for example every k = 2 species at q = 2, through [x₂] = ½). The first three rows are the species of the conjecture in centraliser-cycle-index §5, where ord_z f₁ ≥ k − 1 at q = 3 left Lemma 6 b silent. For the last four rows, the pair named in W6 was frozen in the witness before its first run, and the remaining primes (W7) were frozen after W6 ran and before their own run. The others were first computed in exploration, so their witness rows are confirmatory, not independent. For X + E₂ the conclusion is again t ∈ ℕ and Z_H = Z_{G^{∘t}}, as in Corollary 11 there.

## 3. The conjecture is false for virtual species

**Proposition 5.** Let K = X + 3E₃ − X·E₂ and G_v = K^⟨−1⟩ ∘ (X + E₂) ∘ K. Then Z_{G_v}|_{{1,3}} = x₁ + x₁²/2 + x₁x₃, ρ(G_v) = 1, G_v is not decoupled at 3, and S_3(G_v) is the line through w(z + y), where w is the iterative logarithm of z + z²/2.

*Proof.* Z_{3E₃ − X·E₂} = x₁x₂ + x₃, so Z_K|_{{1,3}} = z + y and K's exponential generating series is z. Its C_3 mark map is the fibred change Φ_K = (z + y, y). Since Φ_{F∘H} = Φ_F ∘ Φ_H by the plethysm, Φ_{G_v} = Φ_K^{−1} ∘ (g(z), g(y)) ∘ Φ_K with g(z) = z + z²/2. Its z-component is g(z + y) − y = z + z²/2 + zy. Then ν_{G_v} is the pull-back of the decoupled field w(Z)∂_Z + w(y)∂_y by Z = z + y, which is condition (ii) of Theorem 1 with β = 0. That gives φ = w(z + y)/1, and Corollary 2 gives the line. ρ is that of X + E₂. ∎ (W1a checks the restriction through size 20; W2 checks w(z + y) ∈ S_3 through weight 30. W4c runs the certificate to E = 30 and it stays feasible, a positive control showing the certificate is not infeasible merely because G is not decoupled.)

G_v is not genuine: at size 8 it has negative fixed-point counts (W1b). More directly, no genuine species has the restriction x₁ + x₁²/2 + x₁x₃. The x₁x₃ term counts 3 structures on 4 points fixed by a 3-cycle, but [x₁⁴] = 0 says there are no structures on 4 points at all.

So the conjecture of centraliser-cycle-index §5 (ρ ≠ 0 and not decoupled at q imply S_q = 0) fails for virtual ℚ-species. The failure does not threaten cycle-index rigidity. Conjugation by the plethystic map Φ_K on all variables carries the vector fields ν_V that commute with ν_{X+E₂} to those commuting with ν_{G_v}, so the line through ξ for X + E₂ (Corollary 11 there) transports to G_v. The hypothesis S_q = 0 of the descent (Theorem 5 there) is sufficient for rigidity, not necessary.

## 4. What remains

- **Conjecture (genuine species; refuted).** *Later result:* false at every prime, by [centraliser-prime-kernel-genuine](centraliser-prime-kernel-genuine.md) Theorem 3. If G is a genuine species with ρ(G) ≠ 0 that is not decoupled at q, then S_q(G) = 0. Equivalently, by Theorem 1, the C_q mark field of a genuine species is fibred-conjugate to (1 + β(y))w(Z)∂_Z + w(y)∂_y only when it is decoupled. Evidence: all 33 non-decoupled pairs in Proposition 4 (W3, W6, W7) are infeasible by E ≤ 20, while the virtual positive control stays feasible through E = 30. The obstruction that Proposition 5 exhibits is a positivity one (structures fixed by a q-cycle without structures), which a proof would have to use. Positivity is not used anywhere in §1–§2.
- ρ = 0 (non-free). Theorem 1 holds, but Corollary 2 does not, and Proposition 3 then decides only whether a λ = 1 element exists, not whether S_q = 0.
- Non-cyclic marks, multisort and weighted versions: not considered. No second reader.
