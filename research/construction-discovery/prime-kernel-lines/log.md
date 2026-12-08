# prime-kernel-lines: investigation log

**Question (as claimed).** At D = {1, q}, q prime, when is the unconstrained prime kernel S_q(G) non-zero for a species G = X + G_k + ⋯ with ρ(G) ≠ 0 that is not decoupled at q? Characterise S_q, test the conjecture of [centraliser-cycle-index](../../../library/laws/centraliser-cycle-index.md) §5, and if S_q ≠ 0 occurs, say what that does to composite kernels.

**Draws on** (pins in the lease): library/laws/centraliser-cycle-index.md and research/construction-discovery/centraliser-cycle-index/ at 6f53c02 (ci.py is imported unchanged from there). Notation as in that record: z = x₁, y = x_q, ν = ν_ξ = f(z, y)∂_z + w(y)∂_y, f = Σ_j y^j f_j(z), f₀ = w, and S_q = {φ ∈ ℚ[[z, y]] : fφ_z + w(y)φ_y = φf_z}.

**Frozen before any computation.**
- *Certificate rule.* Give z weight 1 and y weight q. Every term of the operator φ ↦ fφ_z + w(y)φ_y − φf_z raises weight by at least min(k, q) − 1 ≥ 1, so the equations of weight ≤ E involve only the coefficients of φ of weight ≤ E − 1, and the truncated system is exact, not an approximation. If that finite system, together with φ(z, 0) ≡ w(z) through weight E − 1, has no rational solution, this is a proof that no element of S_q has λ = 1. With ρ ≠ 0, Lemma 6 a and centraliser-prime-order Theorem 3 c (λ = 0 ⇒ y | φ ⇒ φ = 0) then give S_q = 0. Consistency at every computed E is evidence only.
- *Budget.* About 70 minutes of a session, exact rational arithmetic, E ≤ 40, no single run longer than 10 minutes. Stop when the three §5 conjecture species are decided or the budget is spent.

## Attempt 1: a normal form instead of a pole count (hand analysis)

Rewrite S_q as vertical fields X = φ∂_z commuting with ν. With λ = 1, σ = ν − X commutes with X and vanishes on y = 0, and σ − β(y)X still commutes for any β ∈ yℚ[[y]]. Killing the low y-orders of σ that way, the order y^{n+k−1} of [X, σ] = 0 is exactly the solvability condition for straightening the y^n part of X by a fibred change. So X straightens to w(Z)∂_Z, and then ν = (1 + β(y))w(Z)∂_Z + w(y)∂_y (record Theorem 1). ρ is never used. Immediate consequence: f = A(y)w(z) already gives w(z) ∈ S_q for non-decoupled f, so the §5 conjecture can only hold through properties of species, not of formal fields.

## Attempt 2: exact certificates (rule frozen above)

cert.py builds the finite system. The three §5 species at q = 3 are infeasible at E = 9, 9, 12 (first pass with E stepped by 2 gave 10, 10, 12). X + E₂ at q = 3 (decoupled) stays consistent through E = 24. batch.py ran 11 species at q = 2, 3, 5 through E ≤ 26: every non-decoupled pair is infeasible by E = 15, ρ ≠ 0 throughout. Each run takes well under a second.

## Attempt 3: is there any non-decoupled S_q ≠ 0? (conj.py, control.py)

Conjugating the decoupled X + E₂ by K whose C_3 mark map is fibred gives one. A fibred Φ_K needs K's exponential series to be z, so K must be virtual: K = X + 3E₃ − X·E₂ has Z = x₁ + x₁x₂ + x₃, and G_v = K^⟨−1⟩∘(X+E₂)∘K restricts to x₁ + x₁²/2 + x₁x₃ at {1, 3}. The certificate stays consistent through E = 30 (positive control), and w(z + y) solves exactly. Conjugating by genuine K = X + C₃ or X + E₃ gives virtual G (negative fixed-point counts at size 4). G_v itself is virtual, and its restriction alone cannot be genuine. Searching for a genuine non-decoupled example was not attempted beyond this; it is the open conjecture of the record §4.

## Attempt 4: confirmatory witness

witness.py: W1–W2 the counterexample, W3 the exploration batch re-run (confirmatory, overlaps the exploration), W4 controls, W5 mutations, W6 four fresh pairs frozen before their first run, W7 the remaining primes of the W6 species (frozen after W6 ran, before its own run; it was added because the first draft of the record wrongly said Lemma 6 b covered X + E₂ + E₇ at q = 3 and 5, where no structure lives on q points). 42 checks, 0 failures.

Mutations: M1 (drop w(y)∂_y) makes X + E₂ + E₄ consistent at q = 3, because φ = f then solves: detected. M2 (omit the weight E − 1 unknowns) makes the positive control infeasible: detected. A third, M3 (replace ξ by the non-logarithmic Z_G − x₁), was *not* detected: both X + E₂ + E₄ (infeasible) and G_v (consistent) kept their verdicts at E = 10, 14, 18. It is dropped, and recorded here so that it is not read as a passed check.

## Gaps

- The conjecture for genuine species (record §4). A proof must use positivity or integrality of marks; nothing formal suffices (Proposition 5).
- ρ = 0: Corollary 2 fails, so certificates decide only the λ = 1 question.
- Budget: spent about 40 of 70 minutes; E ≤ 30, every run under a second.
