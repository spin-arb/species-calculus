# Exact minimum certificate sizes for survivor #10 via state amalgamation, and universal spectral-residue / nilpotent-index obstructions

- **id:** weighted-multiplicative-shift-splitting
- **kind:** law (elementary state amalgamation closing the 1-vertex minimality gaps for survivor #10 to exact equality n_min = 6 for P₁₀(x)(x² + t) and n_min = 8 for P₁₀(x)(x⁴ − t²) over ℕ[t]; separation of algebraic/pointwise non-negative real rank 5 from Puiseux non-negative rank 6; universal complex nilpotent-index obstruction at arbitrary size; general spectral-residue identities and sharp rank-2 γ-inequality forcing non-diagonalizable A₀ for survivor #10 across all sizes and all unshifted multipliers R(z, t) ∈ 1 + tℂ[z, t]; exact classification of one-way 3 × 3 romes)
- **notation:** as in [weighted-multiplicative-species](weighted-multiplicative-species.md) (WMS), [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) (WMC), [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) (WMSv), [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) (WM10), [weighted-multiplicative-survivor-ten-slope-rome](weighted-multiplicative-survivor-ten-slope-rome.md) (WM10-SR), and [weighted-multiplicative-realizability-obstructions](weighted-multiplicative-realizability-obstructions.md) (WMRO). For E(s) = 1 + c₁(t)s + c₂(t)s² ∈ ℤ[t][s], write P_E(x) = x² − c₁(t)x + c₂(t) and P_E(z, t) = 1 − c₁(t)z + c₂(t)z², with c_k[d] := [t^d]c_k(t). Survivor #10 is c₁ = 3 + t + t², c₂ = 2 + t + 3t², P₁₀(x) = x² − (3 + t + t²)x + (2 + t + 3t²), Q₄(z, t) = P₁₀(z, t)(1 + tz²) with traces π_k = p_k(E₁₀) + 2(−t)^{k/2}[2 | k], and Q₆(z, t) = P₁₀(z, t)(1 − t²z⁴) with traces N_k = p_k(E₁₀) + 4t^{k/2}[4 | k]. A **certificate** of a monic polynomial Q(x) over a semiring S is a square matrix A ∈ S^{n×n} with det(xI_n − A) = x^j Q(x) for some j ≥ 0. For A₀ ∈ ℂ^{n×n} with det(I − zA₀) = (1 − az)(1 − bz) (a > b > 0), write its spectral decomposition A₀ = aP_a + bP_b + N where P_a = r_a ℓ_a^T, P_b = r_b ℓ_b^T (ℓ_a^T r_a = ℓ_b^T r_b = 1, ℓ_a^T r_b = ℓ_b^T r_a = 0), P₀ = I − P_a − P_b, and N = P₀ A₀ P₀ is nilpotent; its **nilpotent index** is ν(A₀) := min{k ≥ 0 : A₀^k = a^k P_a + b^k P_b} (so ν(A₀) = 0 iff n = 2; ν(A₀) = 1 iff A₀ is singular and diagonalizable; ν(A₀) ≥ 2 iff N ≠ 0, i.e. A₀ is non-diagonalizable).
- **standing:** independently proved (every theorem, lemma, proposition and corollary has a complete, self-contained written proof here; all finite matrix/polynomial identities, rank-5 rational factorizations, spectral-residue checks and census evaluations are verified in exact integer / rational / ℚ(√5) arithmetic). Finite checks: `research/enrichment-and-transport/survivor-ten-shift-splitting/witness.py` (539 checks, 0 failures, 0.33 s; 6 named mutations M1–M6, each detected). No second reader.
- **statement:** (1) Both 7 × 7 certificates A₇* and A₇′ of WM10-SR Theorem 3 satisfy the exact ℕ-linear row relation Row₁ = 2·Row₅ + Row₆ and therefore factor over ℕ[t] as A₇* = RS and A₇′ = RS′. Elementary state amalgamation SR = S′R yields the **same** strongly connected 6 × 6 matrix A₆* ∈ ℕ[t]^{6×6} (16 nonzero entries, t-degree ≤ 2, coefficients ≤ 4) with det(xI₆ − A₆*) = x² P₁₀(x)(x² + t). Combined with the universal lower bounds n ≥ 6 and n ≥ 8 of WM10-SR Corollaries 2.1–2.2 and WMRO Corollaries 4.1–4.2, this settles both minimality gaps of WM10-SR §4 to **exact equality**: the minimum size of an ℕ[t]-certificate is **n_min = 6** for x^j P₁₀(x)(x² + t) (realised by the strongly connected A₆*) and **n_min = 8** for x^j P₁₀(x)(x⁴ − t²) (realised by A₈* = A₆* ⊕ [[0, 1], [t, 0]]). (2) Although rank_{ℚ(t)}(A₆*) = 5 and for every fixed real t ≥ 0 the matrix A₆*(t) has non-negative real rank 5 and amalgamates to an explicit 5 × 5 non-negative real matrix A₅(t) with characteristic polynomial x P₁₀(x)(x² + t) (with A₅(1) ∈ ℕ^{5×5}), over the Puiseux/Laurent semiring ℝ≥0[t^{±1/m}] (for every m ≥ 1) A₆* has **non-negative rank 6** and admits no elementary amalgamation to size 5. (3) For **every** complex matrix B(t) = B₀ + tB₁ + ⋯ ∈ ℂ[t]^{n×n} of **any** size n satisfying det(xI_n − B(t)) = x^{n−4} P₁₀(x)(x² + t), the constant term B₀ satisfies tr(NB₁) = −1 ≠ 0, hence cannot be diagonalizable (ν(B₀) ≥ 2, rank(B₀) ≥ 3). (4) For **every** r = 2 polynomial E(s) with P_E(z, 0) = (1 − az)(1 − bz) (a > b > 0), **every** unshifted multiplier R(z, t) ∈ 1 + tℂ[z, t], and **every** A(t) ∈ ℂ[t]^{n×n} of any size n with det(I − zA(t)) = P_E(z, t) R(z, t), exact R-independent spectral-residue identities link the [t²] simple poles C₁, D₁ to A₂, c_m = ℓ_a^T A₁ A₀^m A₁ r_a, and γ = (ℓ_a^T A₁ r_b)(ℓ_b^T A₁ r_a). Over ℝ≥0[t], a sharp elementary rank-2 inequality γ ≥ −(a s_a − b s_b)²/(4ab) implies that diagonalizable A₀ (ν(A₀) ≤ 1) forces a C₁ ≥ −2 s_a²/a − (a s_a − b s_b)²/(4a²(a − b)), and for arbitrary ν(A₀) ≥ 1 (s_a ≠ 0) gives ν(A₀) ≥ ⌈−a² C₁/s_a² − a/(a − b) − 1⌉ and n ≥ 2 + ν(A₀). Among the four census survivors with distinct positive t = 0 roots (#7, #8, #9, #10), **only** #10 violates the rank-2 bound (−3/2 < −5/4), whereas #7, #8, #9 all pass and all admit rank-2 (ν = 1) 3 × 3 certificates in WMC Proposition 3. Thus **no** A(t) ∈ ℝ≥0[t]^{n×n} of any size n realizing P₁₀(z, t) R(z, t) for **any** R ∈ 1 + tℂ[z, t] can have diagonalizable A₀ (ν(A₀) ≥ 2, rank(A₀) ≥ 3); and any ν(A₀) = 2 realization of P₁₀(z, t) R(z, t) obeys the zero-slack identity 4(ℓ₂^T A₂ r₂) + 2c₀ + c₁ + γ = 0. (5) For the coupled 3-vertex rome skeleton of WM10-SR §3, one-way coupling with F_{XZ} = 0 (or F_{ZX} = 0) is impossible over ℕ[z, t], while F_{YZ} = 0 (or F_{ZY} = 0) forces exactly two branches (p₅ ∈ {1, 2}, corresponding to A₇′ and A₇*), both amalgamating to A₆*.
- **hypotheses:** those of WMS, WMC, WMSv, WM10, WM10-SR, and WMRO: weighted species of finite sets over R = ℤ[t] with monomial weights, one sort. Standard linear-algebraic facts used: Sylvester's determinant identity det(I − zRS) = det(I − zSR) (elementary state splitting / amalgamation), spectral decomposition of a finite-dimensional matrix with simple nonzero eigenvalues, and existence of non-negative Perron left/right eigenvectors for the spectral radius of a non-negative real matrix.
- **sources:** no new BLL source reading. Definitions are inherited from WMS (`bll-2013`, SHA-256 `8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9`, pp. 76–79 and 88). `bll-1998` was not read; nothing is asserted about it.
- **dependencies:** [weighted-multiplicative-survivor-ten-slope-rome](weighted-multiplicative-survivor-ten-slope-rome.md) Corollaries 2.1–2.2, Theorem 3, Corollary 4, §4 (pinned at `a1377530`); [weighted-multiplicative-realizability-obstructions](weighted-multiplicative-realizability-obstructions.md) Corollaries 4.1–4.2, §5 (pinned at `a1377530`); [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) Theorem 1, Proposition 2 (pinned at `0e532e1c`); [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) Theorem 3 (pinned at `0e532e1c`); [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) Proposition 3; [weighted-multiplicative-species](weighted-multiplicative-species.md) Theorem 6.

## 1. Exact state amalgamation and minimum certificate sizes n_min = 6 and n_min = 8

WM10-SR Theorem 3 constructed two strongly connected 7 × 7 certificates over ℕ[t] for x³ P₁₀(x)(x² + t) (namely A₇* and its 17-entry variant A₇′) and a 9 × 9 certificate for x³ P₁₀(x)(x⁴ − t²), while WM10-SR Corollaries 2.1–2.2 and WMRO Corollaries 4.1–4.2 established the universal lower bounds n ≥ 6 and n ≥ 8, leaving a 1-vertex minimality gap in WM10-SR §4. Elementary state amalgamation (out-splitting reversal RS ↦ SR) closes both gaps to exact equality.

**Theorem 1 (state amalgamation of A₇* and A₇′ to a strongly connected 6 × 6 certificate).** *Independently proved (factorizations, characteristic polynomial by two independent exact algorithms, strong connectivity, and traces k ≤ 40 checked in W1).*
Let A₇*, A₇′ ∈ ℕ[t]^{7×7} be the certificates of WM10-SR Theorem 3(2) and its Remark, indexed by (0:X, 1:Y, 2:Z, 3:y₁, 4:y₂, 5:v₁, 6:w₁). Let R ∈ ℕ^{7×6} have rows e₀, 2e₄ + e₅, e₁, e₂, e₃, e₄, e₅ (encoding Row₁ = 2·Row₅ + Row₆), and let S, S′ ∈ ℕ[t]^{6×7} be obtained from A₇*, A₇′ by deleting row 1 (keeping rows 0, 2, 3, 4, 5, 6). Then:

1. A₇* = RS and A₇′ = RS′ identically over ℕ[t].
2. Both elementary amalgamations coincide, SR = S′R = A₆*, yielding the strongly connected 6 × 6 matrix over ℕ[t] on vertices (0:X, 1:Z, 2:y₁, 3:y₂, 4:v₁, 5:w₁):

$$A_6^* = \begin{pmatrix} 1 & t^2 & 2t & 0 & 4t & 2t \\ 0 & t + t^2 & 2t & 2t & 2t + 4t^2 & 2t + 2t^2 \\ 0 & 0 & 0 & 1 & 0 & 0 \\ 1 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 2 & 1 \\ 0 & 0 & 1 & 0 & t & 0 \end{pmatrix}.$$

Every entry of A₆* lies in ℕ[t] (16 nonzero entries, t-degree ≤ 2, coefficients ≤ 4), and its characteristic polynomial is

$$\det(x I_6 - A_6^*) = x^2 (x^2 - (3 + t + t^2)x + 2 + t + 3t^2)(x^2 + t) = x^2 P_{10}(x)(x^2 + t).$$

*Proof.* (1) In both A₇* and A₇′, row 5 is (0, 1, 0, 0, 0, 0, 0), row 6 is (0, 0, 0, 1, 0, t, 0), and row 1 is (0, 2, 0, 1, 0, t, 0) = 2·Row₅ + Row₆. Hence A₇* = RS and A₇′ = RS′.

(2) Multiplying a 6 × 7 matrix on the right by R drops column 1 while adding 2·(col 1) into column 4 (v₁) and 1·(col 1) into column 5 (w₁). In row 0 of S and S′, column 1 is 2t and columns (5, 6) are (0, 0), giving (4t, 2t) in columns (4, 5). In row 1 (formerly row 2 of A₇*, A₇′):
- for A₇*, (col 1, col 5, col 6) = (2t², 2t, 2t) maps to (2·2t² + 2t, 2t² + 2t) = (2t + 4t², 2t + 2t²);
- for A₇′, (col 1, col 5, col 6) = (t + 2t², 0, t) maps to (2(t + 2t²) + 0, (t + 2t²) + t) = (2t + 4t², 2t + 2t²).

Rows 2, 3, 4, 5 of S and S′ are identical and map directly to the remaining rows of A₆*. By Sylvester's determinant identity, det(I₆ − zA₆*) = det(I₆ − zSR) = det(I₇ − zRS) = det(I₇ − zA₇*) = P₁₀(z, t)(1 + tz²), hence det(xI₆ − A₆*) = x² P₁₀(x)(x² + t). Strong connectivity is immediate from the spanning cycle 0 → 1 → 5 → 2 → 3 → 0 together with 1 → 4 → 5 → 2 → 3 → 0 (checked by BFS in W1). *Independent exact checks (W1):* direct Leibniz permutation expansion of det(xI₆ − A₆*) over all 6! = 720 permutations in ℤ[t][x], Faddeev–LeVerrier recursion over ℤ[t], and exact trace verification tr((A₆*)^k) = π_k for 1 ≤ k ≤ 40 (including mark-reading subtraction of 2t^{k/2} on the unique weight-t 2-cycle 4 →¹ 5 →^t 4 for 4 | k). Perturbing A₆*[1, 4] (M1) or R[1, 4] (M2) is detected. ∎

**Corollary 1.1 (exact minimum size n_min = 6 for P₁₀(x)(x² + t) over ℕ[t]).** *Independently proved.* The minimum size n of a matrix B ∈ ℕ[t]^{n×n} with det(xI_n − B) = x^{n−4} P₁₀(x)(x² + t) is **exact n_min = 6**, attained by the strongly connected matrix A₆*.

*Proof.* n ≥ 6 by WM10-SR Corollary 2.1 (and independently WMRO Corollary 4.1); n = 6 is achieved by A₆* in Theorem 1. ∎

**Corollary 1.2 (exact minimum size n_min = 8 for P₁₀(x)(x⁴ − t²) over ℕ[t]).** *Independently proved (verified in W1).* The 8 × 8 block-diagonal matrix

$$A_8^* := A_6^* \oplus \begin{pmatrix} 0 & 1 \\ t & 0 \end{pmatrix} \in \mathbb{N}[t]^{8 \times 8}$$

has det(xI₈ − A₈*) = x² P₁₀(x)(x⁴ − t²). Consequently, the minimum size n of a matrix A ∈ ℕ[t]^{n×n} with det(xI_n − A) = x^{n−6} P₁₀(x)(x⁴ − t²) is **exact n_min = 8**.

*Proof.* det(xI₈ − A₈*) = det(xI₆ − A₆*)(x² − t) = x² P₁₀(x)(x² + t)(x² − t) = x² P₁₀(x)(x⁴ − t²) (checked independently by Faddeev–LeVerrier and block Leibniz expansion, plus traces k ≤ 30, in W1). Together with the universal lower bound n ≥ 8 of WM10-SR Corollary 2.2 (and WMRO Corollary 4.2), this gives n_min = 8. ∎

Because A₆* has characteristic polynomial divisible by x², it is natural to ask whether A₆* itself admits a further amalgamation to a 5 × 5 matrix over ℝ≥0[t] (or ℝ≥0[t^{±1/m}]). The next proposition settles this completely and exposes a sharp separation between pointwise real non-negative rank and polynomial/Puiseux non-negative rank.

**Proposition 1.3 (rank-5 vs Puiseux rank-6 barrier of A₆*).** *Independently proved (symbolic rational factorizations and exact checks in W2).* Let A₆*(t) be the 6 × 6 matrix of Theorem 1.

1. **Algebraic rank 5.** Over ℚ(t), rank_{ℚ(t)}(A₆*) = 5, with unique column relation 2c₅ + tc₂ = 2c₁ + c₄ (columns indexed 0, …, 5).
2. **Pointwise non-negative real rank 5 for every t ≥ 0.** For every real t ≥ 0, A₆*(t) admits an explicit non-negative real factorization A₆*(t) = U(t) V(t) (U ∈ ℝ≥0^{6×5}, V ∈ ℝ≥0^{5×6}) whose amalgamation A₅(t) = V(t) U(t) ∈ ℝ≥0^{5×5} satisfies det(xI₅ − A₅(t)) = x P₁₀(x)(x² + t), given by the two branches A₅^−(t) (for 0 ≤ t ≤ 1) and A₅^+(t) (for t ≥ 1):

$$A_5^-(t) = \begin{pmatrix} 1 & 0 & t & \frac{2t}{1+t} & 2t(1-t) \\ 1 & 0 & 0 & 0 & 0 \\ 0 & \frac{2t(1+t+t^2)}{1+t} & t(1+t) & 2t & \frac{2t(2t+1)}{1+t} \\ 0 & 1 & 0 & 0 & t \\ 0 & 0 & 0 & 1 & 2 \end{pmatrix} \quad (0 \le t \le 1),$$

$$A_5^+(t) = \begin{pmatrix} 1 & 0 & t & \frac{2t}{1+t} & 0 \\ 1 & 0 & 0 & 0 & 0 \\ 0 & \frac{2t(1+t+t^2)}{1+t} & t(1+t) & 2 & \frac{2(t^4 + t^3 - t^2 + 2)}{1+t} \\ 0 & 1 & 0 & 0 & t \\ 0 & 0 & 0 & 1 & 2 \end{pmatrix} \quad (t \ge 1).$$

The two branches glue continuously at t = 1 to the integer matrix A₅(1) ∈ ℕ^{5×5} with det(xI₅ − A₅(1)) = x(x − 3)(x − 2)(x² + 1).

3. **Non-negative Puiseux/polynomial rank 6.** For every integer m ≥ 1, A₆* admits **no** factorization A₆* = UV with U ∈ ℝ≥0[t^{±1/m}]^{6×5} and V ∈ ℝ≥0[t^{±1/m}]^{5×6}. Thus A₆* cannot be amalgamated to a 5 × 5 matrix over ℝ≥0[t^{±1/m}].

*Proof.* (1) Direct addition gives 2c₅ + tc₂ = (4t + 2t², 4t + 6t², 0, 0, 2, t)^T = 2c₁ + c₄, while columns c₀, c₁, c₂, c₃, c₅ are linearly independent over ℚ(t) (rows 2, 3, 4, 5 isolate c₃, c₀, c₅, c₂, and c₁ ≠ 0 vanishes on those four rows).

(2) Define U_−(t) ∈ ℚ(t)^{6×5} with columns c₀, c₃, w₁ = (t, 1 + t, 0, 0, 0, 0)^T, w₂ = (2t/(1 + t), 0, 0, 0, 0, 1)^T, w₃^− = (2t(1 − t), 0, 0, 0, 1, 0)^T, and V_−(t) ∈ ℚ(t)^{5×6} with rows e₀^T, e₃^T, (0, t, 2t/(1 + t), 0, 2t(2t + 1)/(1 + t), 2t), (0, 0, 1, 0, t, 0), (0, 0, 0, 0, 2, 1). For t ≥ 1, obtain U_+(t) by replacing w₃^− with w₃^+ = (0, 2(t² − 1), 0, 0, 1, 0)^T, and V_+(t) by replacing row 2 of V_− with (0, t, 2t/(1 + t), 0, 2(2 + t)/(1 + t), 2). Direct rational multiplication (checked symbolically over ℚ(t) in W2) verifies U_− V_− = U_+ V_+ = A₆*, V_− U_− = A₅^−, and V_+ U_+ = A₅^+. Every entry of U_−, V_− is non-negative on [0, 1] and every entry of U_+, V_+ is non-negative on [1, ∞) (note t⁴ + t³ − t² + 2 = t²(t² − 1) + t³ + 2 > 0 for t ≥ 1). By Sylvester's identity, det(xI₅ − A₅^±(t)) = x^{−1} det(xI₆ − A₆*(t)) = x P₁₀(x)(x² + t). At t = 1, w₃^−(1) = w₃^+(1) = (0, 0, 0, 0, 1, 0)^T and all entries of A₅^−(1) = A₅^+(1) are non-negative integers.

(3) Suppose for contradiction that A₆* = UV with U ∈ ℝ≥0[t^{±1/m}]^{6×5} (columns u₀, …, u₄) and V ∈ ℝ≥0[t^{±1/m}]^{5×6}. Because ℝ≥0[t^{±1/m}] has no additive cancellation:
- Let I₃ = {i : U_{3,i} ≠ 0 and V_{i,0} ≠ 0} and I₂ = {i : U_{2,i} ≠ 0 and V_{i,3} ≠ 0}. Since (UV)_{3,0} = 1 and (UV)_{2,3} = 1, both I₃ and I₂ are nonempty. Since (UV)_{3,j} = 0 for all j ≠ 0, every i ∈ I₃ satisfies V_{i,j} = 0 for all j ≠ 0; symmetrically every i ∈ I₂ satisfies V_{i,j} = 0 for all j ≠ 3. Hence I₂ ∩ I₃ = ∅, so J := {0, …, 4} \ (I₂ ∪ I₃) has |J| ≤ 3, and all four columns c₁, c₂, c₄, c₅ lie in the ℝ≥0[t^{±1/m}]-cone of {u_i : i ∈ J}.
- Since c₁, c₂, c₅ are linearly independent over ℚ(t^{1/m}), we must have |J| = 3, and {u_i : i ∈ J} is a basis of W := span(c₁, c₂, c₅). In particular, every u ∈ W has u[2] = u[3] = 0 and satisfies the unique defining hyperplane of W (checked on c₁, c₂, c₄, c₅ in W2):

$$(1 + t)\, u[0] - t\, u[1] - 2t(1 - t^2)\, u[4] - 2t\, u[5] = 0.$$

- Examining rows (4, 5) on c₁, c₂, c₅: since c₁ ≠ 0 has (0, 0), some i₁ ∈ J has u_{i₁}[4] = u_{i₁}[5] = 0; since c₂ has (0, 1), some i₂ ∈ J has u_{i₂}[4] = 0 and u_{i₂}[5] ≠ 0; since c₅ has (1, 0), some i₃ ∈ J has u_{i₃}[4] ≠ 0 and u_{i₃}[5] = 0. These three indices are distinct, so J = {i₁, i₂, i₃}; write w_k := u_{i_k}.
- In c₂ = V_{i₁, 2} w₁ + V_{i₂, 2} w₂ + V_{i₃, 2} w₃, row 4 gives V_{i₃, 2} = 0 and row 5 gives V_{i₂, 2} w₂[5] = 1. In ℝ≥0[t^{±1/m}], the product of two nonzero elements is a single monomial iff both are single positive monomials (their minimum and maximum exponents must add to 0). Rescaling w₂ by w₂[5]^{−1} and row i₂ of V by w₂[5] preserves membership in ℝ≥0[t^{±1/m}] and sets w₂[5] = 1, V_{i₂, 2} = 1. Row 0 now reads 2t = V_{i₁, 2} w₁[0] + w₂[0] in ℝ≥0[t^{±1/m}], forcing w₂[0] = αt for some real α ∈ [0, 2]. Substituting into the hyperplane equation of W gives w₂[1] = (α − 2) + αt ∈ ℝ≥0[t^{±1/m}], forcing α ≥ 2, hence α = 2 and w₂ = c₂.
- Symmetrically, in c₅ = V_{i₁, 5} w₁ + V_{i₂, 5} w₂ + V_{i₃, 5} w₃, row 5 gives V_{i₂, 5} = 0 and row 4 allows rescaling to w₃[4] = 1, V_{i₃, 5} = 1. Row 0 reads 2t = V_{i₁, 5} w₁[0] + w₃[0], forcing w₃[0] = βt with β ∈ [0, 2]. The hyperplane equation of W gives w₃[1] = (β − 2) + βt + 2t² ∈ ℝ≥0[t^{±1/m}], forcing β ≥ 2, hence β = 2 and w₃ = c₅.
- Finally, in c₄ = V_{i₁, 4} w₁ + V_{i₂, 4} c₂ + V_{i₃, 4} c₅, rows 5 and 4 force V_{i₂, 4} = t and V_{i₃, 4} = 2. Row 0 then gives 4t = V_{i₁, 4} w₁[0] + 2t² + 4t, i.e. V_{i₁, 4} w₁[0] = −2t², contradicting V_{i₁, 4}, w₁[0] ∈ ℝ≥0[t^{±1/m}]. ∎

## 2. Universal complex nilpotent-index obstruction for P₁₀(x)(x² + t)

Before invoking any positivity hypotheses, the [t¹] trace layer alone rules out diagonalizable t = 0 skeletons over all of ℂ[t] at every matrix size.

**Theorem 2 (universal complex non-diagonalizability for P₁₀(x)(x² + t)).** *Independently proved (trace coefficients and tr(NB₁) = −1 checked in W3).* Let B(t) = B₀ + tB₁ + ⋯ ∈ ℂ[t]^{n×n} be **any** square matrix of **any** size n satisfying det(xI_n − B(t)) = x^{n−4} P₁₀(x)(x² + t). Write B₀ = 2P₂ + P₁ + N for its spectral decomposition (P₂, P₁, N mutually orthogonal, N nilpotent). Then

$$\operatorname{tr}(P_2 B_1) = 1, \qquad \operatorname{tr}(P_1 B_1) = 0, \qquad \operatorname{tr}(N B_1) = -1, \qquad \operatorname{tr}(N^m B_1) = 0 \;\; (m \ge 2).$$

In particular, N ≠ 0, so B₀ **cannot be diagonalizable**: ν(B₀) ≥ 2 and rank(B₀) ≥ 3 (and n ≥ 4).

*Proof.* Write Q₄(z, t) = P₁₀(z, t)(1 + tz²) = (1 − 2z)(1 − z) + t(−z + 2z² − 3z³ + 2z⁴) + O(t²). Taking [t¹] (−log Q₄(z, t)) gives

$$\sum_{k \ge 1} \frac{[t^1]\pi_k}{k}\, z^k = \frac{z - 2z^2 + 3z^3 - 2z^4}{(1 - 2z)(1 - z)} = \frac{z}{1 - 2z} - z^2 = z + z^2 + \sum_{k \ge 3} 2^{k-1} z^k$$

(checked directly for k ≤ 14 in W3). On the other hand, [t¹] (tr(B(t)^k)/k) = tr(B₀^{k−1} B₁) for every k ≥ 1. Equating coefficients gives

$$\operatorname{tr}(B_1) = 1, \qquad \operatorname{tr}(B_0 B_1) = 1, \qquad \operatorname{tr}(B_0^m B_1) = 2^m \quad (m \ge 2).$$

Using B₀^m = 2^m P₂ + P₁ + N^m (m ≥ 1) and N^m = 0 for m ≥ ν(B₀), we obtain 2^m tr(P₂ B₁) + tr(P₁ B₁) = 2^m for all m ≥ max(2, ν(B₀)). Comparing two consecutive values of m forces tr(P₂ B₁) = 1 and tr(P₁ B₁) = 0. Substituting back into m ≥ 2 gives tr(N^m B₁) = 0 for all m ≥ 2, while m = 1 gives

$$\operatorname{tr}(N B_1) = \operatorname{tr}(B_0 B_1) - 2\operatorname{tr}(P_2 B_1) - \operatorname{tr}(P_1 B_1) = 1 - 2 - 0 = -1 \neq 0.$$

Hence N ≠ 0, forcing ν(B₀) ≥ 2 and rank(B₀) = 2 + rank(N) ≥ 3. (On A₆* and A₇*, ν(B₀) = 3 and tr(NB₁) = −1; asserting B₀³ = 3B₀² − 2B₀ is detected in M3.) ∎

## 3. Universal spectral-residue identities for all r = 2 polynomials and all unshifted multipliers

Theorem 2 used the polynomial part −z² of [t¹] (−log Q₄), which depends on the specific removable factor 1 + tz². By contrast, the **poles** of [t^m] (−log(P_E R)) at z = 1/a and z = 1/b are completely invariant under multiplying P_E by **any** unshifted factor R(z, t) ∈ 1 + tℂ[z, t].

**Theorem 3 (universal spectral-residue identities).** *Independently proved (verified on A₆*, A₇*, WMC #9, a general (a = 3, b = 2, ν = 2) matrix, and 5 multipliers R ∈ 1 + tℤ[z, t] in W3).*
Let E(s) = 1 + c₁(t)s + c₂(t)s² ∈ ℂ[t][s] have P_E(z, 0) = (1 − az)(1 − bz) with distinct nonzero roots a ≠ b. Define the [t¹] and [t²] residue invariants of E:

$$s_a := \frac{a c_1[1] - c_2[1]}{a - b}, \qquad s_b := \frac{b c_1[1] - c_2[1]}{b - a},$$

$$C_1 := \frac{a c_1[2] - c_2[2]}{a(a - b)} - \frac{s_a^2}{a^2} + \frac{s_a s_b}{a(a - b)}, \qquad D_1 := \frac{b c_1[2] - c_2[2]}{b(b - a)} - \frac{s_b^2}{b^2} + \frac{s_a s_b}{b(b - a)}.$$

Let R(z, t) ∈ 1 + tℂ[z, t] be **any** polynomial with R(z, 0) = 1, and let A(t) = A₀ + tA₁ + t²A₂ + ⋯ ∈ ℂ[t]^{n×n} be **any** square matrix of **any** size n satisfying det(I_n − zA(t)) = P_E(z, t) R(z, t). Write A₀ = a r_a ℓ_a^T + b r_b ℓ_b^T + N with ν := ν(A₀) ≥ 0, P₀ = I − r_a ℓ_a^T − r_b ℓ_b^T, c_m := ℓ_a^T A₁ A₀^m A₁ r_a (m ≥ 0), and γ := (ℓ_a^T A₁ r_b)(ℓ_b^T A₁ r_a). Then:

1. ℓ_a^T A₁ r_a = s_a and ℓ_b^T A₁ r_b = s_b.
2. At z = 1/a, the exact residue identity holds:

$$a C_1 = \ell_a^T A_2 r_a - \frac{s_a^2}{a} + \sum_{m=0}^{\nu - 1} \frac{c_m - a^m s_a^2}{a^{m+1}} + \frac{(b/a)^\nu}{a - b}\,\gamma.$$

3. At z = 1/b, whenever s_b = 0, the companion identity holds:

$$b D_1 = \ell_b^T A_2 r_b - \frac{\gamma}{a - b} + \frac{1}{b}\,\ell_b^T A_1 P_0 (I - b^{-1} N)^{-1} A_1 r_b.$$

*Proof.* Expand L(z, t) := −log(P_E(z, t) R(z, t)) = L₀(z) + tL₁(z) + t²L₂(z) + O(t³) as a formal power series in t with rational-function coefficients in z. Because R(z, t) = 1 + tR₁(z) + t²R₂(z) + O(t³) has R(z, 0) = 1, every coefficient [t^d] (−log R(z, t)) is a **polynomial** in z, contributing nothing to the poles of L₁(z) and L₂(z) at z = 1/a and z = 1/b.

Write P_E(z, t) = P₀(z) + tP₁(z) + t²P₂(z) + O(t³) with P₀(z) = (1 − az)(1 − bz) and P_d(z) = −c₁[d]z + c₂[d]z². Partial fractions give

$$-\frac{P_1(z)}{P_0(z)} = \frac{s_a/a}{1 - az} + \frac{s_b/b}{1 - bz} - \left(\frac{s_a}{a} + \frac{s_b}{b}\right)$$

(checking the residues at z = 1/a, 1/b and the value 0 at z = 0). Hence the (1 − az)^{−1} and (1 − bz)^{−1} coefficients of L₁(z) = −P₁/P₀ − R₁ are s_a/a and s_b/b. In L₂(z) = ½(P₁/P₀)² − P₂/P₀ + poly(z), the (1 − az)^{−1} coefficient from ½(−P₁/P₀)² comes solely from the cross term of (s_a/a)(1 − az)^{−1} with (s_b/b)(1 − bz)^{−1} − s_a/a − s_b/b evaluated at z = 1/a, yielding

$$\frac{s_a}{a}\left(\frac{s_b}{b}\cdot\frac{a}{a - b} - \frac{s_a}{a} - \frac{s_b}{b}\right) = \frac{s_a s_b}{a(a - b)} - \frac{s_a^2}{a^2}.$$

Adding the (1 − az)^{−1} coefficient (a c₁[2] − c₂[2])/(a(a − b)) of −P₂/P₀ gives C₁ (and symmetrically D₁ at z = 1/b).

On the matrix side, let G(z) := (I − zA₀)^{−1}. Factoring I − zA(t) = (I − zA₀)(I − zG(z)(tA₁ + t²A₂ + ⋯)) and taking −tr log yields

$$L_1(z) = z\operatorname{tr}(G(z) A_1), \qquad L_2(z) = z\operatorname{tr}(G(z) A_2) + \tfrac{1}{2} z^2 \operatorname{tr}(G(z) A_1 G(z) A_1).$$

From A₀ = aP_a + bP_b + N with N^ν = 0, the resolvent splits into exact partial fractions:

$$G(z) = (1 - az)^{-1} P_a + (1 - bz)^{-1} P_b + H(z), \qquad H(z) := P_0(I - zN)^{-1} = \sum_{m=0}^{\nu - 1} z^m H_m,$$

where H₀ = P₀ and H_m = N^m (m ≥ 1), so in **every** case 0 ≤ m ≤ ν − 1 we have the uniform identity H_m = A₀^m − a^m P_a − b^m P_b (for ν = 0, P₀ = 0 and the sum is empty).

Matching (1 − az)^{−1} and (1 − bz)^{−1} in L₁(z) (using z(1 − az)^{−1} = a^{−1}(1 − az)^{−1} − a^{−1}) proves (1): ℓ_a^T A₁ r_a = s_a and ℓ_b^T A₁ r_b = s_b.

For (2), write G(z) = (1 − az)^{−1} P_a + R_a(z) where R_a(z) = (1 − bz)^{−1} P_b + H(z) is regular at z = 1/a. Expanding L₂(z) around u := 1 − az = 0 (with z = (1 − u)/a):
- z tr(G(z) A₂) contributes a^{−1}(ℓ_a^T A₂ r_a) to u^{−1};
- ½ z² u^{−2} (ℓ_a^T A₁ r_a)² = (s_a²/(2a²))(u^{−2} − 2u^{−1} + 1) contributes −s_a²/a² to u^{−1};
- the cross term z² u^{−1} ℓ_a^T A₁ R_a(z) A₁ r_a contributes a^{−2} ℓ_a^T A₁ R_a(1/a) A₁ r_a to u^{−1}.

Now evaluate ℓ_a^T A₁ R_a(1/a) A₁ r_a:

$$\ell_a^T A_1 R_a(1/a) A_1 r_a = \frac{a}{a - b}\,\gamma + \sum_{m=0}^{\nu - 1} a^{-m} \bigl(c_m - a^m s_a^2 - b^m \gamma\bigr).$$

Using a/(a − b) − Σ_{m=0}^{ν−1} (b/a)^m = (a/(a − b))(b/a)^ν, dividing by a², adding a^{−1}(ℓ_a^T A₂ r_a) − s_a²/a², and multiplying through by a yields (2).

For (3), when s_b = 0, the double pole (1 − bz)^{−2} vanishes identically, leaving D₁ = b^{−1}(ℓ_b^T A₂ r_b) + b^{−2} ℓ_b^T A₁ R_b(1/b) A₁ r_b with R_b(1/b) = −(b/(a − b))P_a + P₀(I − b^{−1}N)^{−1}; multiplying by b yields (3). Dropping the γ-term on A₆* is detected in M4. ∎

## 4. Sharp rank-2 γ-inequality, universal non-diagonalizability over ℝ≥0[t], and general-ν lower bound

When A(t) has non-negative real coefficients, the coupling invariant γ in Theorem 3 satisfies an elementary universal lower bound whenever ν(A₀) ≤ 1, which cleanly separates survivor #10 from all other two-root census survivors and blocks diagonalizable A₀ for **every** unshifted multiplier R ∈ 1 + tℂ[z, t].

**Lemma 4.1 (sharp rank-2 γ-inequality).** *Independently proved (tested on 200 exact rational pairs and equality witness in W4).* Let A₀ ∈ ℝ≥0^{n×n} have rank(A₀) = 2 and spectral decomposition A₀ = a r_a ℓ_a^T + b r_b ℓ_b^T with a, b > 0 (ℓ_a^T r_a = ℓ_b^T r_b = 1, ℓ_a^T r_b = ℓ_b^T r_a = 0). Then for **every** non-negative matrix A₁ ∈ ℝ≥0^{n×n}, setting s_a = ℓ_a^T A₁ r_a, s_b = ℓ_b^T A₁ r_b, and γ = (ℓ_a^T A₁ r_b)(ℓ_b^T A₁ r_a),

$$\gamma \ge -\frac{(a s_a - b s_b)^2}{4 a b}.$$

Moreover, the bound is **sharp** with strictly negative γ: for a = 2, b = 1, the rank-2 non-negative pair

$$A_0 = \begin{pmatrix} 1 & 1/2 & 1/2 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{pmatrix}, \qquad A_1 = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 4 & 0 \end{pmatrix}$$

has s₂ = 1, s₁ = −2, and γ = −2 = −(2·1 − 1·(−2))²/(4·2·1).

*Proof.* Set M := A₀ A₁ ∈ ℝ≥0^{n×n}. Writing P = [r_a, r_b] ∈ ℝ^{n×2} and Q = [ℓ_a, ℓ_b]^T ∈ ℝ^{2×n}, we have A₀ = P diag(a, b) Q and QP = I₂. By Sylvester's determinant identity, det(xI_n − M) = x^{n−2} det(xI₂ − K) where

$$K := \operatorname{diag}(a, b)\, Q A_1 P = \begin{pmatrix} a s_a & a (\ell_a^T A_1 r_b) \\ b (\ell_b^T A_1 r_a) & b s_b \end{pmatrix}.$$

Let S := tr(K) = a s_a + b s_b and D := det(K) = ab(s_a s_b − γ). Its discriminant is

$$\Delta(K) := S^2 - 4D = (a s_a + b s_b)^2 - 4ab(s_a s_b - \gamma) = (a s_a - b s_b)^2 + 4ab\gamma.$$

We claim Δ(K) ≥ 0. Suppose for contradiction that Δ(K) < 0; then the two eigenvalues of K are a non-real conjugate pair r e^{±iθ} with r > 0 and θ ∈ (0, π). Let k := ⌊π/(2θ)⌋ + 1 ≥ 1. Then π/(2θ) < k ≤ π/(2θ) + 1, so π/2 < kθ ≤ π/2 + θ < 3π/2, whence cos(kθ) < 0. Consequently

$$\operatorname{tr}(M^k) = \operatorname{tr}(K^k) = 2 r^k \cos(k\theta) < 0,$$

contradicting M^k ∈ ℝ≥0^{n×n}. Thus Δ(K) ≥ 0, and dividing by 4ab > 0 gives γ ≥ −(a s_a − b s_b)²/(4ab). Equality on the displayed 3 × 3 pair is checked directly (W4): r₂ = (1, 1, 1)^T, ℓ₂ = (1/2, 1/4, 1/4)^T, r₁ = (0, 1, −1)^T, ℓ₁ = (0, 1/2, −1/2)^T, and A₀ A₁ is nilpotent (Δ(K) = 0). ∎

**Theorem 4 (rank-2 spectral obstruction and general-ν lower bound over ℝ≥0[t]).** *Independently proved.* Let E(s) = 1 + c₁(t)s + c₂(t)s² have P_E(z, 0) = (1 − az)(1 − bz) with a > b > 0, let R(z, t) ∈ 1 + tℂ[z, t] be **arbitrary**, and let A(t) = A₀ + tA₁ + t²A₂ + ⋯ ∈ ℝ≥0[t]^{n×n} be any non-negative polynomial matrix of any size n with det(I_n − zA(t)) = P_E(z, t) R(z, t). Then:

1. **Diagonalizable (A₀ rank-2) lower bound:** if ν(A₀) ≤ 1 (equivalently A₀ is diagonalizable, rank(A₀) = 2), then

$$a C_1 \ge -\frac{2 s_a^2}{a} - \frac{(a s_a - b s_b)^2}{4 a^2 (a - b)}.$$

2. **General nilpotent-index and dimension bound:** for any ν = ν(A₀) ≥ 1 with s_a ≠ 0,

$$\nu(A_0) \ge \left\lceil -\frac{a^2 C_1}{s_a^2} - \frac{a}{a - b} - 1 \right\rceil, \qquad n \ge 2 + \nu(A_0).$$

*Proof.* Because a = ρ(A₀) > b > 0 is a simple eigenvalue of the non-negative matrix A₀ ∈ ℝ≥0^{n×n} equal to its spectral radius, by Perron–Frobenius for general non-negative matrices there exist non-negative eigenvectors r_a, ℓ_a ∈ ℝ≥0^n \ {0} for a; simplicity of a forces ℓ_a^T r_a > 0, so normalizing gives r_a, ℓ_a ∈ ℝ≥0^n with ℓ_a^T r_a = 1. Since A₀, A₁, A₂ ∈ ℝ≥0^{n×n}, it follows that ℓ_a^T A₂ r_a ≥ 0 and c_m = ℓ_a^T A₁ A₀^m A₁ r_a ≥ 0 for every m ≥ 0.

(1) Suppose ν(A₀) ≤ 1, so A₀ = a r_a ℓ_a^T + b r_b ℓ_b^T has rank 2. Note that Theorem 3(2) with ν = 1,

$$a C_1 = \ell_a^T A_2 r_a - \frac{2 s_a^2}{a} + \frac{c_0}{a} + \frac{b}{a(a - b)}\,\gamma,$$

also holds when ν = 0 (since then P₀ = 0 gives c₀ = s_a² + γ, so (c₀ − s_a²)/a + (b/(a(a − b)))γ = γ/(a − b)). Dropping ℓ_a^T A₂ r_a ≥ 0 and c₀/a ≥ 0, and applying Lemma 4.1 to γ (with b/(a(a − b)) > 0), gives

$$a C_1 \ge -\frac{2 s_a^2}{a} - \frac{b}{a(a - b)} \cdot \frac{(a s_a - b s_b)^2}{4 a b} = -\frac{2 s_a^2}{a} - \frac{(a s_a - b s_b)^2}{4 a^2 (a - b)}.$$

(2) For general ν = ν(A₀) ≥ 1, A₀^ν = a^ν P_a + b^ν P_b implies 0 ≤ c_ν = ℓ_a^T A₁ A₀^ν A₁ r_a = a^ν s_a² + b^ν γ, hence (b/a)^ν γ ≥ −s_a². Substituting ℓ_a^T A₂ r_a ≥ 0, c_m ≥ 0 (0 ≤ m ≤ ν − 1), and (b/a)^ν γ ≥ −s_a² into Theorem 3(2) yields

$$a C_1 \ge -\frac{(\nu + 1) s_a^2}{a} - \frac{s_a^2}{a - b}.$$

Multiplying by −a/s_a² < 0 gives ν ≥ −a² C₁/s_a² − a/(a − b) − 1; since ν ∈ ℤ, the ceiling bound follows. Finally, ℂ^n = Im(P_a) ⊕ Im(P_b) ⊕ ker(A₀^ν) where N = A₀|_{ker(A₀^ν)} satisfies N^{ν−1} ≠ 0, so dim ker(A₀^ν) ≥ ν and n ≥ 2 + ν(A₀). ∎

**Corollary 4.2 (exact census separation and universal non-diagonalizability for survivor #10).** *Independently proved (exact ℚ and ℚ(√5) arithmetic in W4).*
Among the ten two-root census survivors of WMS §7, exactly four (#7, #8, #9, #10) have two distinct positive t = 0 roots a > b > 0. Evaluating Theorem 4(1) yields:

| survivor | (c₁, c₂) | a, b | a C₁ | rank-2 bound | margin | WMC Prop. 3 |
|---|---|---|---|---|---|---|
| #7 | (3+t+t², 1+3t²) | (3 ± √5)/2 | (5 − 11√5)/25 | (615 − 383√5)/200 | (−115 + 59√5)/40 > 0 | ν = 1 (size 3) |
| #8 | (3+t+t², 1+t+3t²) | (3 ± √5)/2 | (15 − 13√5)/50 | (20 − 14√5)/25 | (−5 + 3√5)/10 > 0 | ν = 1 (size 3) |
| #9 | (3+t+t², 2+3t²) | 2, 1 | −5 | −89/16 | +9/16 > 0 | ν = 1 (size 3) |
| **#10** | (3+t+t², 2+t+3t²) | 2, 1 | **−3/2** | **−5/4** | **−1/4 < 0** | **violated** |

Consequently, for **every** unshifted multiplier R(z, t) ∈ 1 + tℂ[z, t] (including 1 + tz², 1 − t²z⁴, and arbitrary unshifted multi-factor products), **no** matrix A(t) ∈ ℝ≥0[t]^{n×n} of **any** size n satisfying det(I_n − zA(t)) = P₁₀(z, t) R(z, t) can have diagonalizable A₀: necessarily ν(A₀) ≥ 2, rank(A₀) ≥ 3, and n ≥ 4.

*Proof.* For #10, a = 2, b = 1, c₁[1] = c₂[1] = c₁[2] = 1, c₂[2] = 3 give s₂ = 1, s₁ = 0, C₁ = (2 − 3)/2 − 1/4 + 0 = −3/4, so a C₁ = −3/2, whereas the rank-2 bound of Theorem 4(1) is −2(1)/2 − 2²/(4·4·1) = −5/4 > −3/2 (margin −1/4 < 0; M5). Hence Theorem 4(1) forces ν(A₀) ≥ 2, rank(A₀) ≥ 3, and n ≥ 2 + 2 = 4 for every R ∈ 1 + tℂ[z, t]. For #7, #8, #9 the exact margins are verified positive in W4 (5·59² = 17 405 > 13 225 = 115², 5·3² = 45 > 25 = 5², and 9/16 > 0), and WMC Proposition 3's 3 × 3 certificates all satisfy rank(A₀) = 2 and A₀³ − 3A₀² + c₂[0]A₀ = 0, hence ν(A₀) = 1 (W4). ∎

**Corollary 4.3 (zero-slack ν = 2 rigidity for survivor #10).** *Independently proved (checked in W4).* Under the hypotheses of Corollary 4.2 for survivor #10, whenever ν(A₀) = 2 (for any size n and any R ∈ 1 + tℂ[z, t]),

$$4(\ell_2^T A_2 r_2) + 2 c_0 + c_1 + \gamma = 0.$$

In particular, γ ≤ 0; and whenever γ ≥ 0 (for example, whenever the eigenvalue-1 and eigenvalue-2 strongly connected components of A₀ are incomparable in the condensation DAG of A₀, so that r₁, ℓ₁ ∈ ℝ≥0^n), necessarily ℓ₂^T A₂ r₂ = c₀ = c₁ = γ = 0.

*Proof.* Substituting a = 2, b = 1, s₂ = 1, a C₁ = −3/2, and ν = 2 into Theorem 3(2) gives

$$-\frac{3}{2} = \ell_2^T A_2 r_2 - \frac{1}{2} + \frac{c_0 - 1}{2} + \frac{c_1 - 2}{4} + \frac{1}{4}\gamma = -\frac{3}{2} + \ell_2^T A_2 r_2 + \frac{c_0}{2} + \frac{c_1}{4} + \frac{\gamma}{4}.$$

Cancelling −3/2 and multiplying by 4 gives 4(ℓ₂^T A₂ r₂) + 2c₀ + c₁ + γ = 0. Since ℓ₂^T A₂ r₂, c₀, c₁ ≥ 0, we obtain γ ≤ 0, with γ = 0 forcing all four terms to vanish. (If the eigenvalue-1 and eigenvalue-2 SCCs are incomparable in the condensation DAG of A₀, restricting A₀ to the downset/upset of the eigenvalue-1 SCC avoids the eigenvalue-2 SCC, so Perron–Frobenius yields r₁, ℓ₁ ∈ ℝ≥0^n and hence γ = (ℓ₂^T A₁ r₁)(ℓ₁^T A₁ r₂) ≥ 0.) ∎

## 5. Exact classification of one-way 3 × 3 romes

**Proposition 5 (one-way 3 × 3 rome classification for Q₄).** *Independently proved (polynomial identities and branch bounds checked in W5).* Consider a 3-vertex rome F(z, t) ∈ (zℕ[t][z])^{3×3} on (X, Y, Z) with the coupled Type-I diagonal/XY block of WM10-SR §3:

$$F_{XX} = z + 2t z^3, \qquad F_{YY} = 2z + t z^2, \qquad F_{ZZ} = (t + t^2)z, \qquad F_{XY} F_{YX} = 2t z^4,$$

and det(I₃ − F(z, t)) = Q₄(z, t) = P₁₀(z, t)(1 + tz²). Then:

1. **No F_{XZ} = 0 (or F_{ZX} = 0) solution exists** over ℕ[z, t] (at any path length or matrix size).
2. **If F_{YZ} = 0 (or symmetrically F_{ZY} = 0),** then F_{XZ} F_{ZX} has [t^d] (F_{XZ} F_{ZX}) = 0 for d ≤ 2 and

$$[t^3](F_{XZ} F_{ZX}) = 2z^3 + 2z^4 + p_5 z^5 + p_6 z^6 + \cdots \quad \text{with } p_5 \in \{1, 2\}.$$

The two minimal solutions with F_{XZ} F_{ZX} supported purely at t³ and degree ≤ 5 are precisely Branch A (p₅ = 1, p₆ = 0, realised by A₇′) and Branch B (p₅ = 2, p₆ = 0, realised by A₇*), and by Theorem 1 both amalgamate to the exact same 6 × 6 matrix A₆*.

*Proof.* Set Δ_{XY} := (1 − F_{XX})(1 − F_{YY}) − F_{XY} F_{YX} and E₀ := Δ_{XY}(1 − F_{ZZ}) − Q₄(z, t). Direct expansion (W5; also WM10-SR Theorem 3) gives

$$E_0 = t^3(2z^3 - 2z^4 - 2z^5 - 2z^6) - 2 t^4 z^6.$$

(1) If F_{XZ} = 0 (or F_{ZX} = 0), then det(I₃ − F) = Q₄ becomes

$$E_0 = (1 - F_{XX}) F_{YZ} F_{ZY} + F_{XY} F_{YZ} F_{ZX} + F_{XZ} F_{ZY} F_{YX},$$

where at least one of the two 3-cycle terms vanishes. Let P(z, t) := F_{YZ} F_{ZY} ∈ ℕ[z, t] and Q(z, t) := F_{XY} F_{YZ} F_{ZX} + F_{XZ} F_{ZY} F_{YX} ∈ ℕ[z, t]. Because E₀ = O(t³) and (1 − F_{XX})|_{t=0} = 1 − z, checking orders t⁰, t¹, t² inductively forces P = O(t³) and Q = O(t³): if d ∈ {0, 1, 2} were the minimal t-order of P or Q, then [t^d] ((1 − F_{XX})P + Q) = (1 − z)P_d(z) + Q_d(z) = 0; evaluating at z = 1 gives Q_d(1) = 0 ⇒ Q_d = 0, and then (1 − z)P_d = 0 ⇒ P_d = 0. At order t³,

$$(1 - z) P_3(z) + Q_3(z) = [t^3] E_0 = 2z^3 - 2z^4 - 2z^5 - 2z^6.$$

Evaluating at z = 1 gives Q₃(1) = 2 − 2 − 2 − 2 = −4 < 0, impossible for Q₃ ∈ ℕ[z] (M6).

(2) If F_{YZ} = 0 (symmetrically F_{ZY} = 0), then E₀ = (1 − F_{YY})P + Q with P = F_{XZ} F_{ZX} ∈ ℕ[z, t] and Q = F_{XZ} F_{ZY} F_{YX} ∈ ℕ[z, t]. For d ∈ {0, 1, 2}, (1 − 2z)P_d(z) + Q_d(z) = 0: if P_d ≠ 0, its lowest-degree term c z^m (c > 0) would require [z^m]Q_d = −c < 0, impossible; hence P_d = Q_d = 0 for d ≤ 2. At order t³, (1 − 2z)P₃(z) + Q₃(z) = 2z³ − 2z⁴ − 2z⁵ − 2z⁶. Writing P₃(z) = Σ_{k≥0} p_k z^k ∈ ℕ[z] and Q₃(z) = Σ_{k≥0} q_k z^k ∈ ℕ[z]:
- for k ≤ 2, p_k − 2p_{k−1} + q_k = 0 inductively forces p₀ = p₁ = p₂ = q₀ = q₁ = q₂ = 0;
- k = 3: p₃ + q₃ = 2, and k = 4 gives p₄ + q₄ = 2p₃ − 2; if p₃ = 0 then p₄ + q₄ = −2 < 0, and if p₃ = 1 then p₄ = q₄ = 0 so k = 5 gives p₅ + q₅ = −2 < 0; hence p₃ = 2 and q₃ = 0;
- k = 4: p₄ + q₄ = 2, and k = 5 gives p₅ + q₅ = 2p₄ − 2; if p₄ ≤ 1 then p₅ = q₅ = 0 and k = 6 gives p₆ + q₆ = −2 < 0; hence p₄ = 2 and q₄ = 0;
- k = 5: p₅ + q₅ = 2p₄ − 2 = 2 ⇒ p₅ ≤ 2;
- k = 6: p₆ + q₆ = 2p₅ − 2 ⇒ p₅ ≥ 1.

Thus p₅ ∈ {1, 2}. Setting P = t³ P₃ with p₆ = p₇ = ⋯ = 0 leaves the unique non-negative remainder Q = E₀ − (1 − 2z − tz²) t³ (2z³ + 2z⁴ + p₅ z⁵):
- Branch A (p₅ = 1): Q = t³ z⁵ (1 + 2t + tz²), realised by A₇′;
- Branch B (p₅ = 2): Q = t³ z⁵ (2t + 2z + 2tz²), realised by A₇*.

Both identities are verified in W5, and by Theorem 1 both amalgamate to A₆*. ∎

## 6. Open

- **Strongly connected 8 × 8 certificate of x² P₁₀(x)(x⁴ − t²) (unknown).** Corollary 1.2 settles n_min = 8 over ℕ[t] using the reducible block-diagonal certificate A₈* = A₆* ⊕ [[0, 1], [t, 0]]. Whether a **strongly connected** 8 × 8 matrix over ℕ[t] realizes x² P₁₀(x)(x⁴ − t²) remains *unknown*.
- **5 × 5 certificate of x P₁₀(x)(x² + t) over ℝ≥0[t] (unknown).** WMRO Theorem 3 rules out 4 × 4 certificates over ℝ≥0[t^{±1/m}], Corollary 1.1 settles n_min = 6 over ℕ[t], and Proposition 1.3 proves that A₆* amalgamates to a 5 × 5 non-negative real matrix pointwise for every t ≥ 0 but admits no 5 × 5 amalgamation over ℝ≥0[t^{±1/m}]. Whether **any** 5 × 5 matrix over ℝ≥0[t] (not amalgamated from A₆*) realizes x P₁₀(x)(x² + t) remains *unknown*.
- **Sharpness of Theorem 4(2) for higher nilpotent index (unknown).** Theorem 4(2) forces arbitrarily large nilpotent index ν(A₀) and matrix size n ≥ 2 + ν(A₀) whenever −a² C₁/s_a² is large. Whether there exists an infinite family of weight-multiplicative r = 2 polynomials over ℕ[t] realizing arbitrarily large forced ν(A₀) (for every unshifted multiplier R ∈ 1 + tℂ[z, t]) remains *unknown*.
