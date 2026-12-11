# Dominated signed-minorant certificates: survivor #10 at size 4 × 4, a four-parameter monoid family, and scaling obstructions

- **id:** weighted-multiplicative-dominated-minorants
- **kind:** law (dominated signed-minorant certificate theorem over any commutative monoid without integrality; exact 4 × 4 certificate settling survivor #10 with an entrywise-positive walk-parity model; exact four-parameter monoid family; support-closure obstructions for unsigned minorants and real signed minorants of every size; impossibility of any 1 × 1 signed minorant for survivor #10)
- **notation:** as in [weighted-multiplicative-species](weighted-multiplicative-species.md) (WMS), [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) (WMC), [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) (WMSv) and [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) (WMST). Let M be a commutative monoid written multiplicatively (for univariate weights, M = {t^e : e ∈ ℕ}, so ℝ[M] = ℝ[t] and ℕ[M] = ℕ[t]). For f ∈ ℝ[M], [m]f denotes the coefficient of m ∈ M, and f ≥ 0 means [m]f ≥ 0 for all m ∈ M. For A ∈ M_n(ℝ≥0[M]) and B ∈ M_n(ℝ[M]), write |B|_coeff ≤ A when |[m]B_{ij}| ≤ [m]A_{ij} for all 1 ≤ i, j ≤ n and all m ∈ M. For E(s) = 1 + c₁s + ⋯ + c_r s^r with c_i ∈ ℝ[M], let P_E(x) = x^r E(−1/x) and E(−z) = 1 − c₁z + ⋯ + (−1)^r c_r z^r, with power sums p_k(E) given by Σ_{k≥1} p_k(E) z^k = −z (d/dz) log E(−z). Survivor #10 is E₁₀(s) = 1 + (3 + t + t²)s + (2 + t + 3t²)s², with P₁₀(x) = x² − (3 + t + t²)x + (2 + t + 3t²) and P₁₀(z) = E₁₀(−z).
- **standing:** mixed, marked per assertion. Theorems 1, 2, 3 and 4 and Corollaries 2.1 and 2.2 have complete written proofs here. All finite identities and checks are verified in research/enrichment-and-transport/survivor-ten-dominated-minorant/witness.py (1 180 checks, 0 failures, 5/5 named mutations detected, exact arithmetic in pure Python). One reader. Note: while this investigation ran in parallel, three distinct proofs that survivor #10 is weight-multiplicative merged on master via shifted removable factors (#157, 2f4294d), doubling minorants (#159, bc3c076) and power decimation (#160, 275d02d); Corollary 2.1 provides a fourth, independent, unshifted 4 × 4 proof with an entrywise-positive signed-minorant walk-parity model.
- **statement:** (1) **Dominated signed-minorant certificate (Theorem 1).** If A ∈ M_n(ℝ≥0[M]) and B ∈ M_n(ℝ[M]) satisfy |B|_coeff ≤ A and det(I − zA) = E(−z) det(I − zB), then writing B = B^+ − B^− and C = A − B^+ − B^− (all over ℝ≥0[M]), every matrix power difference satisfies the entrywise-positive walk-parity identity A^k − B^k = Σ_{#_C(w)≥1} w + 2 Σ_{w∈{B^+,B^−}^k, #_−(w) odd} w ∈ M_n(ℝ≥0[M]). Hence p_k(E) = tr(A^k) − tr(B^k) ∈ ℝ≥0[M] for every k ≥ 1 (and in ℕ[M] whenever c_1, …, c_r ∈ ℤ[M]), with no integrality hypothesis, no shift and no finite exceptional set. A complex/phase version holds over ℂ[M] whenever det(I − zB) ∈ ℝ[M][z]. This subsumes survivor #1's 4 × 4 certificate (WMSv Corollary 4) via B = diag(t, 0, −t, 0) without needing integrality. (2) **Four-parameter monoid family and 4 × 4 certificate for survivor #10 (Theorem 2, Corollaries 2.1–2.2).** For explicit 4 × 4 matrices A_{a,b,v,s} and B_{a,b,v}, det(xI − A_{a,b,v,s}) = P_{a,b,v,s}(x)(x² − bx + av) − a(x − b)((a + b)s − 2v²) identically in ℤ[a, b, v, s, x]. Whenever a, b, v, s ∈ ℝ≥0[M] satisfy a − b ∈ ℝ≥0[M] and (a + b)s = 2v², the pair (A, B) certifies p_k(E_{a,b,v,s}) ∈ ℝ≥0[M] for all k ≥ 1 (and weight-multiplicativity when c₁, c₂ ∈ ℕ[M]). Specialising a = b = 1, v = t, s = t² yields a 4 × 4 matrix A ∈ M₄(ℕ[t]) and rank-2 signed minorant B with det(I − zB) = 1 − z + tz² certifying that **survivor #10 is weight-multiplicative**, in contrast to the non-existence of any 4 × 4 certificate for P₁₀(x)(x² + t) over ℕ[t] (WMSv Proposition 4.3). (3) **Support-closure obstructions (Theorem 3).** Over ℝ[t^{±1/m}] at every size n, any unsigned dominated minorant (0 ≤ B ≤ A) forces full scaling closure (k, e) ↦ (dk, de) on supp(p_k(E)) (ruling out all unsigned minorants of every size for both #1 and #10), while any real signed dominated minorant (|B|_coeff ≤ A) forces odd-scaling closure (k, e) ↦ ((2m + 1)k, (2m + 1)e). (4) **Rank-2 sharpness for survivor #10 (Theorem 4).** No 1 × 1 signed dominated minorant B = [r(t)] (any polynomial r ∈ ℝ[t], any matrix size n) can certify survivor #10 over ℝ[t]: scaling closure and k = 1, 2, 3, 4 force r(t) = 2 − (1/2)t + O(t²), which fails at k = 7 via [t³]S₇ ≤ 98 − 140 = −42 < 0.
- **hypotheses:** those of WMS, WMC and WMSv: weighted species of finite sets, weight-preserving isomorphisms, one sort. For r = 2 over a commutative monoid M, F_E is weight-multiplicative iff c₂ ∈ ℕ[M] and p_k(E) ∈ ℕ[M] for all k ≥ 1 (WMS Theorem 6).
- **sources:** no new source reading. Definitions are those fixed in WMS against `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), pp. 76–79 and 88. `bll-1998` was not read; whether it treats any of these certificates is *unknown*. All proofs here are self-contained linear algebra and formal power series.
- **dependencies:** [weighted-multiplicative-species](weighted-multiplicative-species.md) Theorem 6 and §7 census; [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) Corollary 2; [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) Theorem 1, Theorem 3, Corollary 4 and Proposition 4.3 (pinned at 0e532e1); [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) Theorem 1 and Proposition 2 (pinned at 0e532e1).

## 1. Dominated signed-minorant certificates

The removable-cycle theorems of WMSv Theorem 3 and WMST Theorem 1 require both a monomial factor x^d ∓ t^e and integrality of A (using n_v^m ≥ n_v for n_v ∈ ℕ). Replacing the monomial factor by the characteristic polynomial of an arbitrary signed matrix dominated coefficientwise by A removes both restrictions and upgrades trace positivity to entrywise matrix positivity.

**Theorem 1 (dominated signed-minorant certificate).** *Independently proved.* Let M be a commutative monoid and E(s) = 1 + c₁s + ⋯ + c_r s^r with c_i ∈ ℝ[M]. Suppose A ∈ M_n(ℝ≥0[M]) and B ∈ M_n(ℝ[M]) satisfy:
1. |B|_coeff ≤ A, meaning |[m]B_{ij}| ≤ [m]A_{ij} for all 1 ≤ i, j ≤ n and all m ∈ M;
2. det(I − zA) = E(−z) det(I − zB) in ℝ[M][z].

Decompose B = B^+ − B^− with B^+_{ij} = Σ_m max([m]B_{ij}, 0)·m and B^−_{ij} = Σ_m max(−[m]B_{ij}, 0)·m, and put C = A − B^+ − B^−. Then B^+, B^−, C ∈ M_n(ℝ≥0[M]), and for every k ≥ 1,

  A^k − B^k = Σ_{w ∈ {B^+, B^−, C}^k, #_C(w) ≥ 1} w  +  2 Σ_{w ∈ {B^+, B^−}^k, #_−(w) odd} w  ∈ M_n(ℝ≥0[M]),

where each word w = (w₁, …, w_k) denotes the matrix product w₁ ⋯ w_k and #_C(w), #_−(w) count its letters equal to C and B^− respectively. Consequently,

  p_k(E) = tr(A^k) − tr(B^k) = Σ_{#_C(w) ≥ 1} tr(w) + 2 Σ_{w ∈ {B^+, B^−}^k, #_−(w) odd} tr(w) ∈ ℝ≥0[M]

for every k ≥ 1. If c₁, …, c_r ∈ ℤ[M], then p_k(E) ∈ ℕ[M] for every k ≥ 1.

*Proof.* By hypothesis (1), [m]B^+_{ij} + [m]B^−_{ij} = |[m]B_{ij}| ≤ [m]A_{ij}, so C ∈ M_n(ℝ≥0[M]) and A = B^+ + B^− + C while B = B^+ − B^−. Expanding both k-th powers over words of length k gives

  A^k = Σ_{w ∈ {B^+, B^−, C}^k} w,    B^k = Σ_{w ∈ {B^+, B^−}^k} (−1)^{#_−(w)} w.

In the difference A^k − B^k, every word containing C keeps coefficient 1, every word in {B^+, B^−}^k with #_−(w) even cancels (1 − 1 = 0), and every word in {B^+, B^−}^k with #_−(w) odd acquires coefficient 1 − (−1) = 2. Since products and non-negative sums of matrices over ℝ≥0[M] lie in M_n(ℝ≥0[M]), A^k − B^k ∈ M_n(ℝ≥0[M]) entrywise.

Next, taking −z (d/dz) log of det(I − zA) = E(−z) det(I − zB) in ℝ[M][[z]] yields the formal power-series identity Σ_{k≥1} tr(A^k) z^k = Σ_{k≥1} p_k(E) z^k + Σ_{k≥1} tr(B^k) z^k, using the Jacobi identity −z (d/dz) log det(I − zX) = Σ_{k≥1} tr(X^k) z^k. Matching coefficients of z^k gives p_k(E) = tr(A^k) − tr(B^k) = tr(A^k − B^k) ∈ ℝ≥0[M]. When every c_i ∈ ℤ[M], Newton's identities keep p_k(E) ∈ ℤ[M], so p_k(E) ∈ ℤ[M] ∩ ℝ≥0[M] = ℕ[M]. ∎

**Remark 1.1 (complex/phase dominated minorants).** *Independently proved.* If B ∈ M_n(ℂ[M]) satisfies |[m]B_{ij}| ≤ [m]A_{ij} (usual complex modulus) and det(I − zB) ∈ ℝ[M][z] with det(I − zA) = E(−z) det(I − zB), then tr(B^k) ∈ ℝ[M] by Newton's identities. Expanding tr(B^k) into closed walks decorated by monomials m_1 ⋯ m_k = m and applying the triangle inequality gives

  [m] tr(B^k) = Re([m] tr(B^k)) ≤ |[m] tr(B^k)| ≤ [m] tr(|B|_coeff^k) ≤ [m] tr(A^k),

so p_k(E) = tr(A^k) − tr(B^k) ∈ ℝ≥0[M] still holds for every k ≥ 1 without integrality.

**Remark 1.2 (subsumption of survivor #1 without integrality).** *Independently proved (checked in W1).* For survivor #1's 4 × 4 matrix A of WMSv Corollary 4, set B = diag(t, 0, −t, 0). Then |B|_coeff = diag(t, 0, t, 0) ≤ A (since A₀₀ = 1 + t and A₂₂ = t), det(I − zB) = 1 − t²z², and det(I − zA) = P₁(z)(1 − t²z²). Theorem 1 therefore certifies survivor #1 directly, without invoking integrality of A. *Check (W1):* verified on 20 random dominated pairs over ℚ[t] (exact entrywise word-parity identity for k ≤ 4, entrywise non-negativity and Newton identity for k ≤ 8), on survivor #1 for k ≤ 30, and on 10 Eisenstein-dominated pairs B = diag(t, ωt, ω²t) for k ≤ 12.

## 2. A four-parameter monoid family and a 4 × 4 certificate for survivor #10

**Theorem 2 (four-parameter 4 × 4 dominated signed-minorant family).** *Independently proved (symbolic identity checked in W3).* In the polynomial ring ℤ[a, b, v, s, x], define

  A_{a,b,v,s} = [[a, 1, 1, 0], [av, a + b, 0, 0], [0, 0, v + s, v], [2as + a(a − b), 0, 0, b]],
  B_{a,b,v}   = [[0, 1, 0, 0], [−av, b, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],

and P_{a,b,v,s}(x) = x² − c₁x + c₂ with

  c₁ = 2a + b + v + s,    c₂ = a(a + b) + bv + (2a + b)s.

Then:
1. det(xI − B_{a,b,v}) = x²(x² − bx + av), equivalently det(I − zB_{a,b,v}) = 1 − bz + avz²;
2. identically in ℤ[a, b, v, s, x],

  det(xI − A_{a,b,v,s}) = P_{a,b,v,s}(x)(x² − bx + av) − a(x − b)((a + b)s − 2v²);

3. for any commutative monoid M and any a, b, v, s ∈ ℝ≥0[M] satisfying a − b ∈ ℝ≥0[M] and (a + b)s = 2v², we have |B_{a,b,v}|_coeff ≤ A_{a,b,v,s} and det(I − zA_{a,b,v,s}) = E_{a,b,v,s}(−z) det(I − zB_{a,b,v}), so p_k(E_{a,b,v,s}) ∈ ℝ≥0[M] for every k ≥ 1. Whenever c₁, c₂ ∈ ℕ[M], F_{E_{a,b,v,s}} is weight-multiplicative.

*Proof.* (1) B_{a,b,v} is supported on rows and columns {0, 1}, where det([[x, −1], [av, x − b]]) = x² − bx + av. (2) The directed graph of A_{a,b,v,s} has loops a, a + b, v + s, b, a single 2-cycle 0 → 1 → 0 of weight av, a single 3-cycle 0 → 2 → 3 → 0 of weight q = v(2as + a(a − b)), and no 4-cycle (vertex 1 exits only to vertex 0). Expanding by cycle covers gives

  det(xI − A_{a,b,v,s}) = ((x − a)(x − a − b) − av)(x − v − s)(x − b) − q(x − a − b).

Expanding both sides in x and subtracting P_{a,b,v,s}(x)(x² − bx + av) cancels x⁴, x³, x² identically and leaves

  x¹: a(2v² − (a + b)s),    x⁰: ab((a + b)s − 2v²),

which equals −a(x − b)((a + b)s − 2v²) (independently checked in W3 by full 4!-permutation expansion over ℤ[a, b, v, s, x]). (3) Since a, b, v, s, a − b ∈ ℝ≥0[M], every entry of A_{a,b,v,s} and of A_{a,b,v,s} − |B_{a,b,v}|_coeff lies in ℝ≥0[M] (on (1, 1) the difference is (a + b) − b = a ≥ 0; on (3, 0) it is 2as + a(a − b) ≥ 0). When (a + b)s = 2v², (2) yields det(xI − A_{a,b,v,s}) = P_{a,b,v,s}(x)(x² − bx + av), hence det(I − zA_{a,b,v,s}) = E_{a,b,v,s}(−z) det(I − zB_{a,b,v}) by reversing powers of x. Theorem 1 then gives p_k(E_{a,b,v,s}) ∈ ℝ≥0[M] for all k ≥ 1, and WMS Theorem 6 yields weight-multiplicativity whenever c₁, c₂ ∈ ℕ[M]. ∎

**Corollary 2.1 (survivor #10 is weight-multiplicative, at size 4 × 4).** *Independently proved (checked in W2).* Set M = {t^e : e ∈ ℕ} and a = b = 1, v = t, s = t² in Theorem 2. Then (a + b)s = 2t² = 2v², a − b = 0, c₁ = 3 + t + t², c₂ = 2 + t + 3t², and

  A = [[1, 1, 1, 0], [t, 2, 0, 0], [0, 0, t + t², t], [2t², 0, 0, 1]] ∈ M₄(ℕ[t]),
  B = [[0, 1, 0, 0], [−t, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]] ∈ M₄(ℤ[t])

satisfy |B|_coeff ≤ A, det(I − zB) = 1 − z + tz², and det(I − zA) = P₁₀(z)(1 − z + tz²). By Theorem 1, p_k(E₁₀) ∈ ℕ[t] for every k ≥ 1. Since c₂ = 2 + t + 3t² ∈ ℕ[t], WMS Theorem 6 proves that F_{E₁₀} is **weight-multiplicative**.

*Hand check of det(I − zA).* The directed cycles of A are loops 1, 2, t + t², 1, one 2-cycle 0 → 1 → 0 of weight t, one 3-cycle 0 → 2 → 3 → 0 of weight 2t³, and no 4-cycle. Thus

  det(I − zA) = ((1 − z)(1 − 2z) − tz²)(1 − z)(1 − (t + t²)z) − 2t³z³(1 − 2z)
              = 1 − (4 + t + t²)z + (5 + 3t + 4t²)z² − (2 + 4t + 4t² + t³)z³ + (2t + t² + 3t³)z⁴
              = (1 − (3 + t + t²)z + (2 + t + 3t²)z²)(1 − z + tz²).

*Combinatorial mark reading.* Write C = A − |B| = [[1, 0, 1, 0], [0, 1, 0, 0], [0, 0, t + t², t], [2t², 0, 0, 1]]. By Theorem 1, the weighted mark p_n(E₁₀) of an n-cycle on F_{E₁₀} is the sum of weights of all closed walks of length n in A using at least one edge of C, plus twice the sum of weights of all closed walks of length n in the 2-vertex subgraph |B| = [[0, 1], [t, 1]] that traverse the edge 1 → 0 (of weight t) an odd number of times. At n = 2, the 2-cycle 0 → 1 → 0 and its rotation lie inside |B| with one traversal of 1 → 0, contributing 2 · 2t = 4t = [t]p₂; at n = 4, repeating that walk twice traverses 1 → 0 an even number of times (twice), so it drops out of the odd-parity sum while no C-walk of length 4 has weight t², yielding [t²]p₄ = 0. *Check (W2):* det(I − zA) verified independently by 4!-permutation expansion and by Coates cycle-cover expansion; entrywise A^k − B^k ∈ M₄(ℕ[t]) and tr(A^k − B^k) = p_k(E₁₀) verified for k ≤ 40; walk-parity split verified for k ≤ 12; perturbed entry (M1) and violated domination (M2) detected.

**Corollary 2.2 (contrast with x² + t and the trace-zero specialisation b = 0).** *Independently proved (checked in W3).*
1. While P₁₀(x)(x² + t) has no 4 × 4 certificate over ℕ[t] (WMSv Proposition 4.3; independent algebraic proof in #159 Theorem 5), replacing the monomial minorant x² + t by the non-monomial signed minorant x² − x + t lowers the minimum certificate size for survivor #10 to 4 × 4 over ℕ[t].
2. Setting b = 0 in Theorem 2 (with a, v, s ∈ ℝ≥0[M] and as = 2v²) gives a distinct family c₁ = 2a + v + s, c₂ = a² + 2as certified by the trace-zero signed minorant B = [[0, 1], [−av, 0]] (det(I − zB) = 1 + avz²). Over ℕ[t], a = 1, v = t, s = 2t² gives E(s) = 1 + (2 + t + 2t²)s + (1 + 4t²)s², and a = 2, v = t, s = t² gives E(s) = 1 + (4 + t + t²)s + (4 + 4t²)s². For univariate v = t and s = 2t²/(a + b) with a ≥ b ≥ 0 (a > 0), direct calculation gives [t²]p₃ = 0 identically and [t²]p₄ = 4a(a − b), so support closure fails at (2, 1) ↦ (4, 2) exactly on the diagonal slice a = b (which recovers the monoid family E_{a,v,s} with as = v², also proved via a shifted 3 × 3 certificate in #157 Theorem 4).

## 3. Support-closure obstructions for dominated minorants of every size

Theorem 1's exact walk-parity expansion yields immediate, dimension-free obstructions explaining why both negative entries in B and non-1 × 1 minorants are forced.

**Theorem 3 (scaling obstructions for unsigned and real signed minorants).** *Independently proved (checked in W4).* Let E(s) = 1 + c₁s + ⋯ + c_r s^r over ℝ[t^{±1/q}] for some q ≥ 1.
1. *(No unsigned dominated minorant when support closure fails.)* Suppose there exist n ≥ 1 and matrices A, B ∈ M_n(ℝ≥0[t^{±1/q}]) with 0 ≤ B ≤ A coefficientwise and det(I − zA) = E(−z) det(I − zB). Then the support {(k, e) : [t^e]p_k(E) > 0} is closed under all positive integer scaling (k, e) ↦ (dk, de) for every d ≥ 1. In particular, neither survivor #1 ([t]p₁ = 2, [t²]p₂ = 0) nor survivor #10 ([t]p₂ = 4, [t²]p₄ = 0) has an unsigned dominated-minorant certificate of any size n with any factor det(I − zB) (such as 1 − (1 + t)z or 1 − (1 + t²)z).
2. *(Odd-scaling closure for every real signed dominated minorant.)* Suppose there exist n ≥ 1, A ∈ M_n(ℝ≥0[t^{±1/q}]), and B ∈ M_n(ℝ[t^{±1/q}]) with |B|_coeff ≤ A and det(I − zA) = E(−z) det(I − zB). Then {(k, e) : [t^e]p_k(E) > 0} is closed under all odd positive integer scaling (k, e) ↦ ((2m + 1)k, (2m + 1)e) for every m ≥ 0.

*Proof.* Write A = B^+ + B^− + C and B = B^+ − B^− as in Theorem 1 (with exponents in (1/q)ℤ). By Theorem 1, [t^e]p_k(E) is a sum of strictly positive products over term-decorated closed walks of length k and total exponent e whose letter sequence w ∈ {B^+, B^−, C}^k either satisfies #_C(w) ≥ 1 (Type I) or lies in {B^+, B^−}^k with #_−(w) odd (Type II, weighted by 2). Nothing cancels.
(1) When B ≥ 0 we have B^− = 0, so Type II is empty. If [t^e]p_k(E) > 0, some term-decorated closed walk of length k and exponent e has word w with #_C(w) ≥ 1. Repeating it d times yields a term-decorated closed walk of length dk and exponent de with word w^d, which has #_C(w^d) = d · #_C(w) ≥ d ≥ 1, hence contributes positively to [t^{de}]p_{dk}(E).
(2) For general real B, if [t^e]p_k(E) > 0, some term-decorated closed walk of length k and exponent e is either Type I or Type II. Repeating it d = 2m + 1 times yields a walk of length dk and exponent de: if Type I, #_C(w^d) = d · #_C(w) ≥ 1; if Type II, w^d ∈ {B^+, B^−}^{dk} and #_−(w^d) = (2m + 1) · #_−(w) is still odd. In either case it contributes positively to [t^{de}]p_{dk}(E). ∎

Theorem 3(1) strictly extends WMSv Theorem 1 (which is the case B = 0) to arbitrary nonnegative submatrices B ≤ A. Theorem 3(2) shows that real signed minorants can break even-power support closure (such as 2-scaling for #1 and #10) only by parity cancellation of (−1)^2 = +1, and can never break odd-power support closure. Complex/phase minorants (Remark 1.1) are not constrained by odd-scaling closure because primitive d-th roots of unity cancel at odd d as well. *Check (W4):* verified on 15 random unsigned and 15 random signed pairs over ℚ[t] for k ≤ 12; mutations M4 (unsigned claim on #10) and M5 (real signed claim on (1 + 3t + t², 5t²)) are both detected.

## 4. No 1 × 1 signed minorant exists for survivor #10 (rank 2 is sharp)

Corollary 2.1 certifies survivor #10 with a 2 × 2 signed minorant B. We prove that no 1 × 1 signed minorant (of any polynomial degree in t and inside a matrix A of any size n) can succeed over ℝ[t], so minorant rank 2 is sharp.

**Theorem 4 (impossibility of any 1 × 1 signed minorant for survivor #10).** *Independently proved (exact coefficients checked in W5).* Let n ≥ 1, A ∈ M_n(ℝ≥0[t]), and let B ∈ M_n(ℝ[t]) have at most one nonzero entry, B₀₀ = r(t) ∈ ℝ[t], with |B|_coeff ≤ A. Then det(I − zA) = P₁₀(z)(1 − r(t)z) is impossible.

*Proof.* Assume such (A, B) exists. Decompose r(t) = r^+(t) − r^−(t) with r^+(t) = Σ_{d≥0} u_d t^d and r^−(t) = Σ_{d≥0} v_d t^d in ℝ≥0[t] having disjoint supports (u_d v_d = 0 for every d ≥ 0). By Theorem 1, writing C = A − |B|_coeff ∈ M_n(ℝ≥0[t]), the residual

  S_k := p_k(E₁₀) − ((r^+ + r^−)^k − (r^+ − r^−)^k) = Σ_{w ∈ {B^+, B^−, C}^k, #_C(w) ≥ 1} tr(w)

satisfies two properties: (i) S_k ∈ ℝ≥0[t] for every k ≥ 1, and (ii) by the same repetition argument as in Theorem 3(1), supp(S_k) is closed under all scaling (k, e) ↦ (dk, de). Notice also that D_k := (r^+ + r^−)^k − (r^+ − r^−)^k = 2 Σ_{j odd} C(k, j) (r^+)^{k−j} (r^−)^j ∈ ℝ≥0[t].

Since [t²]p₄(E₁₀) = 0 and S₄, D₄ ≥ 0, we have [t²]S₄ = 0. By scaling closure of supp(S_k) with d = 2, [t]S₂ = 0. Hence [t]D₂ = [t]p₂(E₁₀) = 4. Since D₂ = 4 r^+ r^−, this gives u₀ v₁ + v₀ u₁ = 1. Because u₀ v₀ = 0 and u₁ v₁ = 0, exactly one of the two products is 1 and the other is 0.

- *Case 1: v₀ > 0, u₁ > 0, v₀ u₁ = 1 (so u₀ = v₁ = 0).* In D₃ = 6 (r^+)² r^− + 2 (r^−)³, the t²-coefficient satisfies [t²]D₃ ≥ 6 u₁² v₀ = 6 u₁ > 0. Since S₃ ≥ 0, this gives [t²]p₃(E₁₀) ≥ 6 u₁ > 0, contradicting [t²]p₃(E₁₀) = 0.
- *Case 2: u₀ > 0, v₁ > 0, u₀ v₁ = 1 (so v₀ = u₁ = 0).* At k = 1, D₁ = 2 r^− ≤ p₁(E₁₀) = 3 + t + t², so 2 v₁ ≤ 1, giving v₁ ≤ 1/2 and hence u₀ = 1/v₁ ≥ 2. At k = 3, [t]D₃ = 6 u₀² v₁ = 6 u₀ ≤ [t]p₃(E₁₀) = 12 (equivalently, [t]p_k(E₁₀) = k · 2^{k−1} for every k ≥ 1), giving u₀ ≤ 2. Thus u₀ = 2 and v₁ = 1/2 are uniquely forced. Finally, at k = 7,

  [t³]D₇ = [t³](2 Σ_{j odd} C(7, j) (r^+)^{7−j} (r^−)^j) ≥ 2 C(7, 3) u₀⁴ v₁³ = 2 · 35 · 16 · (1/8) = 140,

whereas [t³]p₇(E₁₀) = 98 (W5). Thus [t³]S₇ ≤ 98 − 140 = −42 < 0, contradicting S₇ ∈ ℝ≥0[t]. ∎

**Remark 4.1 (diagonal multi-copy minorants).** *Computational evidence (W5).* For an m × m diagonal signed minorant B = diag(r₁(t), …, r_m(t)), the same proof shows that any positive-t^0 / negative-t^1 terms must satisfy u_{i,0} = 2 and Σ_i v_{i,1} = 1/2, which scales down the k = 7 cubic term by 1/m² (e.g. for m = 2, B = (2 − t/4)I₂ has [t]S_k = 0 and S_k ∈ ℚ≥0[t] for all k ≤ 60, W5). Thus m = 1 is sharp among diagonal minorants as well.

## 5. Open

- *Unknown.* **Strict separation of real and complex dominated minorants for weight-multiplicative species (r = 2).** Two explicit degree-2 candidates violating 3-scaling ([t]p₁ = 3, [t³]p₃ = 0) are E(s) = 1 + (1 + 3t + t²)s + 5t²s² and E(s) = 1 + (5 + 3t + 5t²)s + (12t + 13t² + 12t³)s². Both keep p_k ∈ ℕ[t] for k ≤ 100 (W4), and by Theorem 3(2) neither admits a real dominated signed-minorant certificate of any size over ℝ[t^{±1/q}]. Whether either is weight-multiplicative (for instance via a complex/phase minorant of Remark 1.1 or a removable 3-cycle x³ − t³) is *unknown*; proving weight-multiplicativity for either would strictly separate real from complex dominated minorants.
- *Unknown.* **Completeness of dominated minorants.** Does every r = 2 polynomial with c₂ ∈ ℕ[t] and p_k(E) ∈ ℕ[t] (and passing odd-scaling closure) admit a real dominated signed-minorant certificate over ℝ[t], or even a complex dominated minorant over ℂ[t] without the odd-scaling hypothesis?
- *Unknown.* **Higher degree (r ≥ 3).** Theorem 1 certifies p_k(E) ∈ ℕ[M] for arbitrary degree r, which suffices for weight-multiplicativity at r = 2 (WMS Theorem 6) but does not by itself control all monomial symmetric functions m_λ at r ≥ 3.
