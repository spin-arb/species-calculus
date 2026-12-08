# centraliser-cycle-index: investigation log

**Question (as claimed).** At the cycle index (marks at every cyclic subgroup), does the vertical part of a substitution-Lie centraliser element of G = X + G_k + ⋯ vanish at composite orders? Reduce composite cyclic orders to a prime-order kernel by induction over divisor-closed cycle-length sets, and decide that kernel for which G and p.

**Draws on** (pins in the lease): library/laws/centraliser-prime-order.md and library/laws/substitution-lie-algebra.md at cfc1a23. A concurrent second reading of centraliser-prime-order holds that record; it is not edited here.

**Hypotheses and obligations.** Species as in `bll-2013` Definition 1.3 (p. 9); the cycle-index plethysm `bll-2013` Theorem 2.15 c (p. 39), as already located in library/laws/cardinality-restriction.md. Proof obligations: the restriction to a divisor-closed set D is a consistent quotient; the vertical reduction; the descent lemma at a maximal element; the pole argument of Lemma A; the multi-variable pole argument for decoupled systems. Truncated linear algebra is evidence only.

**Budget.** About 90 minutes of a session, exact rational arithmetic, truncation weights ≤ 38, no runs longer than 10 minutes.

## Attempt 1: unconstrained prime kernels (exploratory)

ci.py and solve.py compute Z_ξ = log Φ_G restricted to D and the truncated kernel of φ ↦ ν_ξ(φ) − φ∂₁ξ₁ (unknowns of size ≤ Dw, equations of size ≤ Dw + k − 1). Unconstrained kernel S_q at D = {1, q}, q = 2, 3, 5, Dw = 12, 16 (some to 30): a solution starting at the weight k of w(z) persists exactly in the pairs where G is decoupled at q (X+E₂ at 3, 5; X+C₃ at 2, 5; X+X·E₂ at 3, 5; X+3E₃ at 5; free species at every q). Elsewhere the lowest weight rises with Dw. Spurious solutions occupy a band below Dw whose width grows with q.

Reading: at C_{p²} the lowest coefficient in the top variable solves the *unconstrained* C_p problem, whose y⁰ part is λw(z). This is the "powers of the free-orbit variable" left open in centraliser-prime-order §4. Hand analysis of the y^k order (Ψ = φ/f) shows that λ ≠ 0 forces a pole of order 2k − 1 − ord f₁ in Ψ_k, which is too large when ord_z f₁ < k − 1 (Lemma A of the record).

## Attempt 2: constrained composite kernels (exploratory)

K_m at m = 4, 6, 9, Dw = 16, 22, for X+E₂, X+X², X+C₃, X+X·E₂, L₊, X+X²+6E₃, X+2E₂+6E₃. Most lowest weights sit at the truncation edge. Three looked persistent (L₊ at 6 with weight 8; L₊ at 9 with weight 11; X+X·E₂ at 9 with weight 12). Larger truncations: L₊ m=6 lowest 8, 8, 14, 20 at Dw 16, 22, 28, 34; L₊ m=9 lowest 11, 11, 11, 20 at Dw 16, 22, 30, 38; X+X·E₂ m=9 lowest 12, 12, 21, 21 at Dw 16, 22, 30, 38. All die; the free-case obstruction sits about three steps of m(k − 1) above the start (compare centraliser-prime-order Theorem 4, m = 3 for k = 2), which matches the depth at which weight 11 dies at m = 9. These are truncation artefacts, consistent with the theorems below, which cover all three (L₊ decoupled; X+X·E₂ rigid at 2 and decoupled at 3).

## Attempt 3: proofs

1. Restriction and Lie map at a divisor-closed D (record §1).
2. Vertical reduction by induction over divisors (record Theorem 3).
3. Descent at a maximal element M: the x_M-lowest coefficient of an element of S_D lies in S_{D∖M}; since ξ^{(M)} restricted is w(x_M), the top dynamics only enters at order r₀ + k − 1. Removing maximal elements in decreasing order keeps {1, q}: one rigid prime factor kills S_D (Theorem 5).
4. Lemma A (record Lemma 6) by the pole count at y^k.
5. Linear part by the Dirichlet logarithm: [x_q]Z_ξ = [x_q]Z_G at primes, not at composites (X+E₂: [x₄]Z_ξ = −1/8).
6. Decoupled systems: a multi-variable version of the free-case pole count, with leading coefficients following a positive recursion; lexicographic maximality isolates one path (Theorem 8). It needs no residue condition, so free species (ρ = 0 included, e.g. L₊) are settled at every cyclic subgroup.
7. For genuine species, decoupling at each prime factor of m implies decoupling on Div(m) (power of a fixing permutation).

A tempting mutation, dropping the top dynamics w(u)∂_u at m = 4 for X+E₂, was *not* detected in the first witness run (42 checks, 1 failure): the descent proof does not use that term when the prime kernel is already zero. The mutation was replaced by one the proofs do depend on (dropping the constraint φ(z, 0) = 0 in Theorem 8). Recorded here so the replaced check is not mistaken for a passed one.

## Attempt 4: confirmatory table (rule frozen in witness.py before its first run)

Rule: for each (G, m) in W5, compute K_m at Dw and Dw + 6 (Dw = 14 for m = 8, 12; else 16); "consistent with zero" if the kernel is empty at Dw + 6 or its lowest weight rose. All 13 pairs are consistent with zero. The table overlaps the species of attempt 2, so it is not independent of the exploration; m = 8 and 12 and X+3E₃, X+E₂+E₃ at 6 are new.

## Gaps

- Conjecture: ρ ≠ 0 and G not decoupled at q implies S_q = 0, without the order condition. Evidence: X+E₂+E₄, X+E₂+X·C₃, X+E₂+X²·C₃ at q = 3, where ord f₁ ≥ k − 1, have S₃ truncated kernels at the edge for Dw = 14, 20, 26.
- ρ = 0 non-free: composite orders reduce to the prime-order constrained kernel when the order condition holds (X+X²+3C₃ reduces to the single question at C₃), but that prime-order question stays open.
- Non-cyclic subgroups: the cycle index does not see them, and nothing is claimed there.
