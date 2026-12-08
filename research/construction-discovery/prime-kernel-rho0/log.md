# prime-kernel-rho0: investigation log

**Question (as claimed).** Does some genuine species G with ρ(G) = 0 have a non-zero y-divisible (λ = 0) element of S_q(G)? That is the C_p case of the conjecture of [centraliser-prime-order](../../../library/laws/centraliser-prime-order.md) §4 for genuine species, left open in [centraliser-prime-kernel-genuine](../../../library/laws/centraliser-prime-kernel-genuine.md) §3–§4. If yes, construct G at every prime with a proof; if no, find the Burnside-ring obstruction.

**Draws on** (pins in the lease, 65b448f): library/laws/centraliser-prime-kernel-genuine.md (Proposition 4, Lemma 2, Proposition 5), research/construction-discovery/prime-kernel-genuine/. Notation as there: z = x₁, y = x_q, Φ_G = (F(z, y), g(y)) the C_q mark map on D = {1, q}, F = Z_G|_{x₁, x_q}, g = F(·, 0), c_{j,b} = [z^j y^b]F, weight(z) = 1, weight(y) = q.

**Frozen before any computation.**
- *Genuineness.* As in prime-kernel-genuine: G is genuine when Z_G is a non-negative integer combination of cycle indices of subgroups H ≤ S_n. A positive answer exhibits G for every size, with a proof; truncations are evidence only.
- *Membership.* A y-divisible element is exhibited as an explicit φ ∈ yℚ[[z, y]], φ ≠ 0, with φ(F(z, y), g(y)) = F_z(z, y)·φ(z, y) (Φ_G commutes with φ∂_z; for tangent-to-identity formal maps this is [ν, φ∂_z] = 0 with ν = log Φ_G). The identity must be proved in closed form; finite checks of it are confirmation.
- *ρ.* ρ(G) = 1 − g₃/g₂² (centraliser-prime-order, as used in prime-kernel-genuine Theorem 3 d). ρ = 0 iff g₃ = g₂².
- *Budget.* About 2 hours of a session, exact rational arithmetic, no single run over 10 minutes. Stop when decided for genuine species, or with the budget spent and the status recorded.

## Attempt 1: the u-coordinate of ν_r (hand)

In u = T(Z), the field ν_r of prime-kernel-genuine Proposition 4 is linear in u: u̇ = 1 + β(y) + r(w(y)/y)u, and y_t^r is an integrating factor. With h := −1/(c₂T) (so h(Z) = Z + ⋯ and g = h⁻¹∘M_a∘h, M_a(z) = z/(1 − az), a = g₂; this is where ρ = 0 is used), the time-one map is fibrewise Möbius in ẑ = h(Z): ẑ ↦ ẑ/(α(y) − K(y)ẑ), α = (g(y)/y)^r, K = a·(g(y)^r ∫_y^{g(y)} (1 + β)/(Y^r w)). Checked against Proposition 5 c (h = id, r = 1): it gives F* exactly.

## Attempt 2: product-form search (ser.py, search1.py; exploration)

With h = id, ẑ = γ(y)z + τ(y) and the choice Kγ = a(α − Kτ), the z^j coefficient of F is a^{j−1}E(y) for every j ≥ 1, so c_{j,b} grows only geometrically in j, which is what Lemma 2 of prime-kernel-genuine needs. search1.py scans κ = 1/K and γ among (1 + cy)^e. Many non-negative (E, P = F(0, y)) pairs appear through degree 15, but every one with κ having non-negative coefficients loses eventually: (ακ)∘g has a smaller radius than ακ², so P turns negative beyond the window. Not pursued.

## Attempt 3: the family F = s(y)·g_a(z) (hand proof)

Dropping the normal form and asking directly which maps (s(y)g_a(z), g_a(y)) commute with a vertical field: in u = −1/z every fibre map is affine, so every element of S_q is quadratic in z (the negative part of the Laurent expansion in u dies by a difference-equation argument), and φ = A + Bz + Cz² reduces to three one-variable difference equations in y. With σ = s′(0) and m = σ/a: S_q is 0 unless m ∈ ℤ \ {1}; a line with λ ≠ 0 for m ∈ {0, 2}; a line of y^{|m|}- or y^{m−2}-divisible elements for m < 0 or m ≥ 3. For s = 1 + may the element has the closed form φ_m = y^{m−2}((1 + ay)z + (m − 1)y)²/∏_{i ≤ m}(1 + iay), found by solving the three equations as series (A, B, C times ∏(1 + iay) are monomials and binomials) and then proved by direct substitution. The case m = 3, a = 1, ζ = (1 + y)z + 2y, is Proposition 5's translation Z = z + 2y rescaled by 1 + y.

Realisation: c_{j,1} = m a^j for j ≥ 1 and nothing else with y, so Lemma 2 applies with free remainder a^{n−q}(a^{q−1} − m/(q − 1)). Hence a genuine species for every prime q, every m ≥ 2, and every a ∈ ℕ with (q − 1) | ma and m ≤ (q − 1)a^{q−1}. At q = 2, m = a = 3 the free part vanishes beyond size 2: G = X + 3X² + 18X·E₂·L(3X). So the answer to the claimed question is **yes**, at every prime, with ρ = 0, and the C_p case of the conjecture of centraliser-prime-order §4 is false for genuine species.

## Attempt 4: witness (witness.py, committed before its first run)

Run 1 (witness-output-run1.txt): 34 of 59 failed. Every W1 and W2 failure has one cause: `inv_y` computed 1/(2 − A) instead of 1/A (u = 1 − A where A − 1 was meant). M1 and M2 "passed" vacuously in run 1. The fix is a separate commit, nothing else changed. Run 2 (witness-output.txt): 59 checks, 0 failures, about 3 s; M1 and M2 are now detected against a passing W1. The classification cases m ∉ {2, 3, …} are proved by hand and not witnessed; W7 (the λ = 1 certificate of prime-kernel-lines, infeasible at m = 3, feasible at m = 2) confirms the λ split at q = 2. Budget used: about 75 of 120 minutes.
