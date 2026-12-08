# prime-kernel-rho0: investigation log

**Question (as claimed).** Does some genuine species G with ρ(G) = 0 have a non-zero y-divisible (λ = 0) element of S_q(G)? That is the C_p case of the conjecture of [centraliser-prime-order](../../../library/laws/centraliser-prime-order.md) §4 for genuine species, left open in [centraliser-prime-kernel-genuine](../../../library/laws/centraliser-prime-kernel-genuine.md) §3–§4. If yes, construct G at every prime with a proof; if no, find the Burnside-ring obstruction.

**Draws on** (pins in the lease, 65b448f): library/laws/centraliser-prime-kernel-genuine.md (Proposition 4, Lemma 2, Proposition 5), research/construction-discovery/prime-kernel-genuine/. Notation as there: z = x₁, y = x_q, Φ_G = (F(z, y), g(y)) the C_q mark map on D = {1, q}, F = Z_G|_{x₁, x_q}, g = F(·, 0), c_{j,b} = [z^j y^b]F, weight(z) = 1, weight(y) = q.

**Frozen before any computation.**
- *Genuineness.* As in prime-kernel-genuine: G is genuine when Z_G is a non-negative integer combination of cycle indices of subgroups H ≤ S_n. A positive answer exhibits G for every size, with a proof; truncations are evidence only.
- *Membership.* A y-divisible element is exhibited as an explicit φ ∈ yℚ[[z, y]], φ ≠ 0, with φ(F(z, y), g(y)) = F_z(z, y)·φ(z, y) (Φ_G commutes with φ∂_z; for tangent-to-identity formal maps this is [ν, φ∂_z] = 0 with ν = log Φ_G). The identity must be proved in closed form; finite checks of it are confirmation.
- *ρ.* ρ(G) = 1 − g₃/g₂² (centraliser-prime-order, as used in prime-kernel-genuine Theorem 3 d). ρ = 0 iff g₃ = g₂².
- *Budget.* About 2 hours of a session, exact rational arithmetic, no single run over 10 minutes. Stop when decided for genuine species, or with the budget spent and the status recorded.
