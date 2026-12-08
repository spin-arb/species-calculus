# Investigation log: centraliser rigidity at the marks of prime-order subgroups

Investigation `construction-discovery--prime-order-rigidity`. Append-only. Draws on library/laws/substitution-lie-algebra.md at dbfc92c (provenance only). That record (§4) leaves open the conjecture that the Burnside-level Lie centraliser 𝔠(W_G) of every G = X + G_k + ⋯ is ℚ·W_G. It proves it only by exact computation in degrees ≤ 5 (X + E₂) or ≤ 4 (three other species), and suggests marks at a fixed finite group Γ as a route.

## 2026-12-08 — frozen rule

Written after a short exploration (attempts 1–2 below) and before any record text or witness.

**Question.** Take Γ = C_p, a cyclic group of prime order. Do the marks at C_p turn species substitution into composition of two-variable formal maps? If so, is the Lie centraliser rigid at those marks in *every* degree: does V ∈ 𝔠(W_G) force V − tW_G to have zero marks at every subgroup of prime order? Which invariant of G decides this?

**Hypotheses to test.** (i) With f_F(z, y) = Σ |F[T_{a,q}]^σ| z^a y^q/(a! q! pᵠ), where T_{a,q} has a fixed points and q p-cycles, we get f_{F∘G}(z, y) = f_F(f_G(z, y), g(y)), with g the exponential series of G. The Lie algebra then maps to vector fields f_W∂_z + w(y)∂_y. (ii) The C_p image of V − tW_G is vertical, of the form φ∂_z with y | φ, and it satisfies one linear PDE. (iii) The PDE has only φ = 0 when the residue Res₀ 1/w_G of the generator of the exponential series is non-zero. (iv) It also has only φ = 0 for free G, where the residue can vanish (L₊).

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9) only for definitions already located in the drawn-on records: Definition 1.3 (p. 9), Definition 2.14 (p. 37), Theorem 2.15 a (p. 39), p. 42. `bll-1998` is not accessible, so anything it states is `unknown`. Standard formal-series facts (residues of Laurent series, the one-variable centraliser of a vector field) are written out where used.

**Accuracy rule.** "Independently proved" only with the complete argument in the record. "Computational evidence" only for what witness.py checks, with its range printed. Truncated linear algebra never upgrades a general claim. Every mutation named in the witness must be detected. A conjecture is never written as a result.

**Budget.** One working session (about two hours), witness under two minutes, one integrated PR.

## Exploration and attempts

1. Checked hypothesis (i) numerically before trying to prove it: F, G random virtual ℚ-species in degrees ≤ 6, p = 2, 3, 5, using the mark engine of centraliser-lie-algebra. The composition law and the derivation law (f_{δ_W F} = ν_W f_F) held in all 9 trials. A proof by a two-sort decomposition followed: fixed points form one sort and based p-cycles the other, and each orbit of p blocks is counted p times when a base block is chosen.
2. Vertical PDE, residue. On the series Ψ = φ/f_ξ the equation becomes Ψ_z = −w(y)∂_y(Ψf)/f². The lowest y-power of Ψ is constant (λ). At y-power r₀ + k − 1 we get Ψ′ = −c_k r₀ λ/w(z), so λ·Res(1/w) = 0. Res(1/w) is 1 for X + E₂ and X + X², 3/2 for X + C₃, X + X·E₂ and X + 3E₃, and 0 for L₊.
3. Truncated linear algebra for the vertical PDE, with weights z = 1 and y = p and unknowns of weight ≤ D. Surviving solutions all have lowest weight > D − p(k − 1), and they move up with D, so they are truncation artefacts. The bound comes from where the proof's obstruction sits. Res = 0 cases (L₊, X + X² + 6E₃, X + 2E₂ + 6E₃, X + X² + 3C₃, X + 2E₂ + 2X·E₂, X + X² + X³) also have survivors that move up with D (D up to 29, p = 2, 3). This is only evidence that the residue condition is not necessary.
4. Free G. Here f_G(z, y) = g(z), and Ψ = φ/w(z) is a first integral of w(z)∂_z + w(y)∂_y. Along the chain y^{r₀ + j(k−1)} the pole order of Ψ is exactly j(k − 1), by an explicit recursion on leading coefficients. A power series φ needs pole order ≤ k, so λ = 0. This proves (iv).
5. Non-free G with Res = 0: the same pole count fails. The terms a_i(z)yⁱ of f_ξ can raise the pole order by up to k per y-step, and in genuine solutions they cancel (the leading kernel φ = λy^{r₀}f). A triangular formal change (z, y) ↦ (z + Σ yʳζ_r(z), y) that decouples ν_ξ would reduce this case to the free one. It does not exist: ζ₁ = −w∫a₁/w² has a pole of order k − 1 when a₁(0) ≠ 0 (for X + E₂, a₁ = 1/2). Left open, with the evidence of attempt 3.

## Results against the frozen rule

**Outcome.** Record library/laws/centraliser-prime-order.md. Hypotheses (i)–(iv) are all confirmed with complete proofs (Lemma 1, Proposition 2, Theorems 3 and 4), and Corollary 5 states the species consequence. The non-free ρ = 0 case and composite-order groups are left open, with evidence and a route recorded as conjecture.

**Witness.** witness.py: 91 checks, 0 failures, about 5 s (witness-output.txt), W1–W7. Mutations M1, M2 and M3 are each detected. The exploration scripts were scratch work and are not kept: their computations are reproduced by W5 or listed in attempt 3 with their ranges.

**Budget.** Within the frozen bound.
