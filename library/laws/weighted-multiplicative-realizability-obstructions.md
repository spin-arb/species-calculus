# Realizability obstructions for weighted removable-factor certificates: boundary Perron–Frobenius counterexamples, sign reduction, and size bounds for survivor #10

- **id:** weighted-multiplicative-realizability-obstructions
- **kind:** law (two-boundary Perron–Frobenius obstruction disproving the naive weighted Kim–Ormes–Roush conjecture; sign-reduction theorem settling signed vs unsigned removable-factor scope plus a 3 × 3 certificate for survivor #1; solver-free algebraic 4 × 4 obstruction for P₁₀(x)(x² + t) over ℝ≥0[t^{±1/m}]; universal disjoint 3-cycle theorem forcing n ≥ 6 for P₁₀(x)(x² + t) and n ≥ 8 for P₁₀(x)(x⁴ − t²) over ℕ[t])
- **notation:** as in [weighted-multiplicative-species](weighted-multiplicative-species.md) (WMS), [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) (WMC), [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) (WMSv), and [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) (WM10). E(s) = 1 + c₁s + ⋯ + c_r s^r, P_E(x) = x^r E(−1/x), p_k(E) its power sums. Survivor #1 is (c₁, c₂) = ((1 + t)², 3t²); survivor #10 is (3 + t + t², 2 + t + 3t²), with P₁₀(x) = x² − (3 + t + t²)x + (2 + t + 3t²). For a square matrix A over a semiring S ⊆ ℝ≥0[t^{±1/m}], N_k = tr A^k and det(xI − A) = x^n + Σ_{k=1}^n (−1)^k e_k(A) x^{n−k}. A **certificate** of a monic polynomial Q(x) over S is a square matrix A over S with det(xI − A) = x^j Q(x) for some j ≥ 0. Necklace components a_c(Q) are defined recursively from the power sums N_n(Q) by N_n(Q) = Σ_{d|n} d·ψ^{n/d}(a_d(Q)), where ψ^k(f)(t) = f(t^k). [t^e]f denotes the coefficient of t^e in f.
- **standing:** mixed, marked per assertion. Theorems 1, 2, 3, 4 and Corollaries 1.1, 2.1, 4.1, 4.2 have complete, self-contained written proofs here; Corollary 2.1's 3 × 3 identity is checked directly by hand and in the witness. (Concurrent records merged at `2f4294d`, `bc3c076`, `275d02d` independently prove survivor #10 weight-multiplicative; `bc3c076` Theorem 5 also gives an algebraic 4 × 4 obstruction over ℕ[t], whereas Theorem 3 here rules out 4 × 4 over all ℝ≥0[t^{±1/m}] and Theorem 4 raises the ℕ[t] lower bounds to n ≥ 6 and n ≥ 8.) Whether P₁₀(x)(x² + t) admits an ℕ[t]-certificate of size ≥ 6 remains *unknown*. Finite checks: `research/enrichment-and-transport/survivor-ten-realizability-obstructions/witness.py` (473 checks, 0 failures, under 1 s; 5 named mutations M1–M5, each detected). No second reader.
- **statement:** (1) Every matrix A over ℝ≥0[t^{±1/m}] realizing Q(x) induces standalone non-negative real matrices realizing both extremal-slope boundary polynomials Q_{min}(y) (at t → 0) and Q_{max}(y) (at t → ∞), via tropical potential shifting. Consequently, the naive weighted Kim–Ormes–Roush conjecture of WM10 §4 is **false** (even over ℝ≥0[t^{±1/m}]): Q₀(x) = (x − 3 − t)(x − 3)²(x² + 9) and Q_∞(x) = (x − 3t − 1)(x − 3t)²(x² + 9t²) both have a_c ∈ ℕ[t] for every c ≥ 1 and a unique strictly dominant positive Perron root for every t > 0 (and Q_∞ is also strictly Perron and realizable at t = 0), yet neither admits a certificate of any size over ℝ≥0[t^{±1/m}]. (2) Every signed multi-factor certificate of WM10 Theorem 1 (with ε_i = −1) lifts via block direct sum with cyclic matrices to an unsigned (ε'_i = +1) certificate of the same theorem with identical pairwise distinct rates. Hence ε = −1 settles no polynomial that ε = +1 does not (settling WM10 §4 open item 3), though it strictly reduces minimum matrix size: survivor #1 has a 3 × 3 tridiagonal certificate for P₁(x)(x + t). (3) No 4 × 4 matrix over ℝ≥0[t^{±1/m}] (for any m ≥ 1) has characteristic polynomial P₁₀(x)(x² + t), upgrading WMSv Proposition 4.3 from an uncertified z3 SMT check over ℕ[t] to a solver-free algebraic proof over all real non-negative Puiseux/Laurent polynomials. (4) Every ℕ[t]-certificate of P₁₀(x)(x² + t) of arbitrary size n contains at least two directed simple weight-t 3-cycles completely vertex-disjoint from {v_T, u, v} (the unique t-loop vertex and the unique weight-t 2-cycle), forcing **n ≥ 6** and resolving all six 5 × 5 diagonals of WMSv Evidence 4.4 unconditionally. The same 5-walk counting argument proves that every ℕ[t]-certificate of P₁₀(x)(x⁴ − t²) contains at least two directed simple weight-t 3-cycles disjoint from the 5-vertex set {v_T} ∪ p₁ ∪ p₂, forcing **n ≥ 8** (upgrading WM10 Proposition 3's n ≥ 5 and ruling out sizes 6 and 7).
- **hypotheses:** those of WMS, WMC, WMSv, and WM10: weighted species of finite sets over R = ℤ[t] with monomial weights, one sort. Standard linear-algebraic tool used in Theorem 1: the Perron–Frobenius peripheral-spectrum theorem for irreducible non-negative real matrices (every eigenvalue of modulus ρ(M) belongs to a complete cyclic group {ρ(M) e^{2πir/p} : 0 ≤ r < p}).
- **sources:** no new BLL source reading. Definitions and prior theorems are drawn from WM10 and WMSv at commit `0e532e1c124dd9c5faca48e205b3d71e1487af0c`, which fix weighted-species definitions against `bll-2013` (SHA-256 `8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9`), pp. 76–79 and 88. `bll-1998` was not read; nothing is asserted about it.
- **dependencies:** [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) Theorem 1, Proposition 2, Proposition 3, §4 (pinned at `0e532e1c`); [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) Theorem 3, §4.1 Proposition 4.3, Evidence 4.4 (pinned at `0e532e1c`); [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) Theorem 1, Corollary 2.

## 1. Two-boundary Perron–Frobenius obstruction and disproof of naive weighted Kim–Ormes–Roush

WM10 §4 asked whether non-negativity of every necklace component a_c(Q) ∈ ℕ[t] together with a Perron condition for each t > 0 implies that Q is realized by a matrix A over ℕ[t]. The answer is **no**, even over ℝ≥0[t^{±1/m}], because a matrix realization forces standalone non-negative real realizations at **both** extremal t-slopes (t → 0 and t → ∞).

**Theorem 1 (two-boundary realization necessity).** *Independently proved.* Let Q(x) = x^d + Σ_{k=1}^d (−1)^k e_k(t) x^{d−k} ∈ ℝ[t^{±1/m}][x] have Q(x) ≠ x^d, and define the extremal Newton slopes
$$\mu_{\max} := \max\Bigl\{\frac{\deg_t e_k(t)}{k} : 1 \le k \le d,\; e_k \neq 0\Bigr\}, \qquad \mu_{\min} := \min\Bigl\{\frac{\mathrm{val}_t e_k(t)}{k} : 1 \le k \le d,\; e_k \neq 0\Bigr\}.$$
Define the extremal-slope boundary polynomials
$$Q_{\max}(y) := y^d + \sum_{k=1}^d (-1)^k \bigl([t^{k\mu_{\max}}] e_k(t)\bigr) y^{d-k}, \qquad Q_{\min}(y) := y^d + \sum_{k=1}^d (-1)^k \bigl([t^{k\mu_{\min}}] e_k(t)\bigr) y^{d-k}.$$
If there exists an n × n matrix A over ℝ≥0[t^{±1/m}] with det(xI − A) = x^j Q(x), then there exist n × n non-negative real matrices Â_{max}, Â_{min} ∈ ℝ≥0^{n×n} with
$$\det(yI - \widehat{A}_{\max}) = y^j Q_{\max}(y), \qquad \det(yI - \widehat{A}_{\min}) = y^j Q_{\min}(y).$$
In particular, every maximal-modulus eigenvalue of Q_{max} (respectively Q_{min}) must belong to a full cyclic rotation group {ρ e^{2πir/p} : 0 ≤ r < p} of roots of Q_{max} (respectively Q_{min}).

*Proof.* We prove the claim for μ_{max}; replacing t by t^{−1} negates every exponent and yields μ_{min}. Delete from A every term whose directed edge lies on no directed cycle of the support graph of A; this leaves det(xI − A) unchanged. View the remaining positive terms c·t^e in A_{uv} as directed edges u → v of rational weight e ∈ (1/m)ℤ. Let μ^* = max_C (w(C)/|C|) be the maximum cycle mean over all simple directed cycles C of this multigraph (cycles exist since Q(x) ≠ x^d).

We first show μ^* = μ_{max}. Every nonzero term in e_k(t) = [x^{n−k}](−1)^k det(xI − A) is a product of vertex-disjoint simple cycles C₁, …, C_r with Σ |C_s| = k, so its t-degree is Σ w(C_s) ≤ Σ μ^* |C_s| = μ^* k; thus μ_{max} ≤ μ^*. Conversely, let C^* be a simple cycle of length L and total weight E = L μ^*. Because all entries of A are in ℝ≥0[t^{±1/m}], no cancellation occurs in tr A^{rL}, so [t^{rE}] tr A^{rL} > 0 for every r ≥ 1. On the other hand, for every real t ≥ 1, the monic polynomial t^{−d μ_{max}} Q(t^{μ_{max}} y) has coefficients (−1)^k e_k(t) t^{−k μ_{max}} that are uniformly bounded as t → ∞, so by Cauchy's root bound every root λ_i(t) of Q satisfies |λ_i(t)| = O(t^{μ_{max}}). Hence tr A(t)^{rL} = Σ λ_i(t)^{rL} = O(t^{rL μ_{max}}) as t → ∞, forcing rL μ^* = rE ≤ rL μ_{max} and therefore μ^* ≤ μ_{max}. Thus μ^* = μ_{max}.

Now subtract μ_{max} from every edge weight, giving reduced weights e' = e − μ_{max}. Every directed cycle has reduced weight ≤ 0. For each vertex v, let d_v ∈ ℚ be the maximum reduced weight of a directed walk ending at v (starting at any vertex; the 0-length walk has weight 0, and since no cycle has positive reduced weight, the maximum is attained on simple paths and is finite). Then for every remaining edge u → v of weight e, d_u + (e − μ_{max}) ≤ d_v, i.e. e + d_u − d_v ≤ μ_{max}. Choose a positive integer M clearing all denominators of μ_{max}, d₁, …, d_n and 1/m, set s = t^{−1/M}, and conjugate:
$$\widehat{A}(s) := s^{M \mu_{\max}} \, D(s)^{-1} A(s^{-M}) D(s), \qquad D(s) = \mathrm{diag}(s^{M d_1}, \dots, s^{M d_n}).$$
A term c·t^e = c·s^{−Me} in A_{uv} becomes c·s^{M(\mu_{\max} - (e + d_u - d_v))} in Â(s)_{uv}, which has non-negative integer exponent and coefficient c > 0. Thus Â(s) ∈ ℝ≥0[s]^{n×n}, and similarity preserves the characteristic polynomial:
$$\det(yI - \widehat{A}(s)) = s^{nM\mu_{\max}} \det(s^{-M\mu_{\max}} y I - A(s^{-M})) = y^j \cdot s^{dM\mu_{\max}} Q(s^{-M\mu_{\max}} y).$$
Setting s = 0 gives Â_{max} := Â(0) ∈ ℝ≥0^{n×n} with det(yI − Â_{max}) = y^j Q_{max}(y). Finally, if λ is a root of Q_{max} of maximal modulus ρ = ρ(Â_{max}), then λ is a peripheral eigenvalue of some strongly connected component S of Â_{max} with spectral radius ρ(Â_{max}|_S) = ρ; by the Perron–Frobenius theorem on irreducible non-negative real matrices, the peripheral spectrum of Â_{max}|_S is a full cyclic rotation group {ρ e^{2πir/p} : 0 ≤ r < p}, all of whose elements are roots of Q_{max}. ∎

*Check (W1):* verified on 15 random sparse 4 × 4 matrices over ℚ≥0[t^{±1/2}] (including an unbalanced entry t³ balanced by t⁰): Bellman–Ford potentials satisfy e + d_u − d_v ≤ μ_{max} and det(yI − Â(0)) equals y^j Q_{max}(y) identically. Dropping the potential shift (M3) is detected.

**Corollary 1.1 (disproof of naive weighted Kim–Ormes–Roush).** *Independently proved.* Consider the two monic degree-5 polynomials in ℤ[t][x]:
$$Q_0(x) = (x - 3 - t)(x - 3)^2(x^2 + 9), \qquad Q_\infty(x) = (x - 3t - 1)(x - 3t)^2(x^2 + 9t^2).$$
Both Q₀ and Q_∞ satisfy:
1. every necklace component a_c(Q₀), a_c(Q_∞) lies in ℕ[t] for **all** c ≥ 1;
2. for every real t > 0, each has a unique strictly dominant simple positive real root (3 + t > 3 for Q₀, and 3t + 1 > 3t for Q_∞);
3. additionally, Q_∞|_{t=0} = x⁴(x − 1) is strictly Perron and realized by the 1 × 1 matrix [1].

Yet **neither** Q₀ nor Q_∞ admits a certificate of any size over ℝ≥0[t^{±1/m}] (in particular, not over ℕ[t] or ℝ≥0[t]).

*Proof.* For Q₀, the power sums are N_n(Q₀) = ((3 + t)^n − 3^n) + N_n^{(0)}, where N_n^{(0)} = 3^n(3 + i^n + (−i)^n). By linearity of Möbius inversion and ψ^k, a_c(Q₀) = a_c^{(1)}(t) + a_c^{(0)}, where:
- a_c^{(1)}(t) = a_c([3 + t]) − a_c([3]) ∈ tℕ[t] for all c ≥ 1, since a_c([3 + t]) counts primitive cyclic words of length c over three weight-1 loops and one weight-t loop (WMC Theorem 1) while a_c([3]) counts the subset using no weight-t loop;
- a_c^{(0)} = (1/c) Σ_{d|c} μ(c/d) N_d^{(0)} ∈ ℤ: integrality holds because 1/Q₀(z)|_{t=0} ∈ 1 + zℤ[[z]] has a unique Euler-product expansion ∏_{c≥1} (1 − z^c)^{−b_c} with b_c ∈ ℤ (by greedy induction on c), and taking z(d/dz)log gives b_c = a_c^{(0)}. Direct evaluation gives a₁^{(0)} = 9, a₂^{(0)} = (9 − 9)/2 = 0, a₃^{(0)} = (81 − 9)/3 = 24. For every c ≥ 4, N_c^{(0)} ≥ 3^c while every proper divisor d | c has d ≤ ⌊c/2⌋ and N_d^{(0)} ≤ 5·3^d, so
$$c\, a_c^{(0)} \ge 3^c - 5 \sum_{d=1}^{\lfloor c/2 \rfloor} 3^d = 3^c - \frac{5}{2}\bigl(3^{\lfloor c/2 \rfloor + 1} - 3\bigr) > 3^c - \frac{15}{2} 3^{c/2} > 0,$$
using 3^{c/2} ≥ 9 > 15/2. Hence a_c(Q₀) ∈ ℕ[t] for every c ≥ 1.

For Q_∞, N_n(Q_∞) = ((1 + 3t)^n − (3t)^n) + t^n N_n^{(0)}. Since ψ^{c/d}(t^d) = t^c, Möbius inversion yields a_c(Q_∞) = (a_c([1 + 3t]) − a_c([3t])) + t^c a_c^{(0)} ∈ ℕ[t] for every c ≥ 1.

For Q₀, μ_{min} = 0 and Q_{0,min}(y) = Q₀(y)|_{t=0} = (y − 3)³(y² + 9). For Q_∞, μ_{max} = 1 and Q_{∞,max}(y) = (y − 3)³(y² + 9). In both cases the maximal-modulus root 3i has order 4 as a rotation of 3, so by Theorem 1 any certificate over ℝ≥0[t^{±1/m}] would require −3 to be a root of (y − 3)³(y² + 9), which is false since (−6)³·18 ≠ 0. ∎

*Check (W1):* a_c(Q₀), a_c(Q_∞) ∈ ℕ[t] verified exactly for c ≤ 24, asymptotic inequality verified for c ≤ 40. Replacing 3 by 2 (M2) makes a₂^{(0)} = −1 and is detected.

## 2. Signed removable factors have no wider scope than unsigned ones

WM10 §4 asked whether WM10 Theorem 1's sign ε = −1 settles any polynomial E that ε = +1 does not.

**Theorem 2 (sign reduction).** *Independently proved.* Suppose E(s) with c_r ∈ ℕ[t] admits a multi-factor certificate A ∈ ℕ[t]^{n×n} satisfying the hypotheses of WM10 Theorem 1 with factors (x^{d_i} − ε_i w_i)^{μ_i} (w_i = t^{e_i}, pairwise distinct rates e_i/d_i, ε_i ∈ {+1, −1}). Let S_− = {i : ε_i = −1}. For each i ∈ S_−, let C_i ∈ ℕ[t]^{d_i × d_i} be the cyclic shift matrix with characteristic polynomial x^{d_i} − w_i (for d_i = 1, C_i = [w_i]; for d_i ≥ 2, entries 1 on the superdiagonal and w_i in the bottom-left corner). Then the block direct sum
$$\widetilde{A} := A \oplus \bigoplus_{i \in S_-} C_i^{\oplus \mu_i} \in \mathbb{N}[t]^{(n + \sum_{i \in S_-} \mu_i d_i) \times (n + \sum_{i \in S_-} \mu_i d_i)}$$
satisfies the hypotheses of WM10 Theorem 1 using **only** the unsigned sign ε'_i = +1, with factors (x^{d_i} − w_i)^{μ_i} for i ∉ S_− and (x^{2d_i} − w_i²)^{μ_i} for i ∈ S_−. Hence ε = −1 settles no polynomial E that ε = +1 does not.

*Proof.* By block-diagonality, det(xI − Ã) = det(xI − A) ∏_{i ∈ S_−} (x^{d_i} − w_i)^{μ_i} = x^j P_E(x) ∏_{i ∉ S_−} (x^{d_i} − w_i)^{μ_i} ∏_{i ∈ S_−} (x^{2d_i} − w_i²)^{μ_i}. The new rates for i ∈ S_− are (2e_i)/(2d_i) = e_i/d_i, so all rates remain pairwise distinct. Every factor now has sign +1. For i ∉ S_− the hypothesis [w_i]p_{d_i}(E) ≥ 0 is unchanged. For i ∈ S_−, the hypothesis of WM10 Theorem 1 for A gives [w_i]p_{d_i}(E) ≥ 2μ_i d_i, so Σ_v n_v = [w_i]tr A^{d_i} = [w_i]p_{d_i}(E) − μ_i d_i ≥ μ_i d_i (where n_v = [w_i](A^{d_i})_{vv} ∈ ℕ). Squaring gives [w_i²]tr A^{2d_i} ≥ Σ_v n_v² ≥ Σ_v n_v ≥ μ_i d_i, and since no other factor hits (2d_i, w_i²) (rates are distinct), [w_i²]p_{2d_i}(E) = [w_i²]tr A^{2d_i} − μ_i d_i ≥ 0, which is precisely the hypothesis required by WM10 Theorem 1 for (x^{2d_i} − w_i²)^{μ_i} with ε'_i = +1. ∎

Although ε = −1 does not enlarge scope, it **does** strictly decrease the minimum certificate dimension (saving Σ_{i ∈ S_−} μ_i d_i vertices).

**Corollary 2.1 (a 3 × 3 certificate for survivor #1).** *Independently proved (exact finite identity, checked in W2).* For survivor #1, P₁(x) = x² − (1 + t)²x + 3t² has [t]p₁(E₁) = 2 = 2·1·1, so x + t qualifies under WM10 Theorem 1 (d = 1, w = t, ε = −1, μ = 1). The 3 × 3 tridiagonal matrix over ℕ[t]
$$A_1 = \begin{pmatrix} 1 & 2 & 0 \\ t & t & 2t^2 \\ 0 & t & t^2 \end{pmatrix}$$
has det(xI − A₁) = (x − 1)(x − t)(x − t²) − 2t(x − t²) − 2t³(x − 1) = x³ − (1 + t + t²)x² + (−t + t² − t³)x + 3t³ = P₁(x)(x + t). Its Theorem 2 lift A₁ ⊕ [t] is a 4 × 4 certificate of P₁(x)(x² − t²) (distinct from WMSv Corollary 4's irreducible 4 × 4 matrix). Size 3 is minimal for any removable-factor certificate of P₁, since deg P₁(x)(x^d − εw) ≥ 3.

*Check (W2):* exact determinant over ℤ[t][x], lift A₁ ⊕ [t], tr A₁^k − (−t)^k = p_k(E₁) ∈ ℕ[t] for k ≤ 40, and cyclic shift lifts for d ≤ 5, e ≤ 3. Perturbing A₁[1, 2] to t² (M1) is detected.

## 3. Solver-free 4 × 4 obstruction for P₁₀(x)(x² + t) over ℝ≥0[t^{±1/m}]

WMSv Proposition 4.3 used an uncertified z3 SMT search to rule out 4 × 4 certificates of P₁₀(x)(x² + t) over ℕ[t]. The following elementary proof eliminates the solver entirely and extends the obstruction to all real non-negative Puiseux/Laurent polynomials.

**Theorem 3 (no 4 × 4 real Puiseux/Laurent certificate of P₁₀(x)(x² + t)).** *Independently proved.* For every integer m ≥ 1, no 4 × 4 matrix B over ℝ≥0[t^{±1/m}] has characteristic polynomial P₁₀(x)(x² + t).

*Proof.* Assume B ∈ ℝ≥0[t^{±1/m}]^{4×4} satisfies det(xI − B) = P₁₀(x)(x² + t) = x⁴ − e₁x³ + e₂x² − e₃x + e₄, where (exact expansion, W3):
$$e_1 = 3 + t + t^2, \quad e_2 = 2 + 2t + 3t^2, \quad e_3 = 3t + t^2 + t^3, \quad e_4 = 2t + t^2 + 3t^3,$$
and the power sums N_k = tr B^k include [t²]N₂ = 1 and [t²]N₃ = 0.

Write d_i = B_{ii}, c_{ij} = B_{ij}B_{ji} (0 ≤ i < j ≤ 3), and C₃(m) = B_{ij}B_{jk}B_{ki} + B_{ik}B_{kj}B_{ji} where {i, j, k} = {0, 1, 2, 3} \ {m}. Because Σ d_i = e₁ = 3 + t + t² has no cancellation, every d_i lies in ℝ≥0 + ℝ≥0 t + ℝ≥0 t², say d_i = a_i + b_i t + c_i t² with a_i, b_i, c_i ≥ 0 and Σ a_i = 3, Σ b_i = 1, Σ c_i = 1. Next, Σ_{i<j} c_{ij} = e₂(d) − e₂(B) has support in {0, 1, 2, 3, 4}, so without cancellation each c_{ij} = Σ_{r=0}^4 c_{ij}^{(r)} t^r with c_{ij}^{(r)} ≥ 0. Likewise Σ_m C₃(m) = e₃(B) − e₃(d) + Σ_{i<j}(Σ_{k ∉ {i,j}} d_k) c_{ij} has support in ℕ, so each C₃(m) ∈ ℝ≥0[t]; write W₀(m) = [t⁰]C₃(m), W_t(m) = [t¹]C₃(m), W₀ = Σ W₀(m), W_t = Σ W_t(m).

Since N₃ = tr B³ is a cancellation-free sum over closed 3-walks and [t²]N₃ = 0:
1. [t²]d_i³ = 3a_i b_i² + 3a_i² c_i = 0 for all i, so V₀ := {i : a_i > 0} and V_+ := {i : b_i > 0 or c_i > 0} are **disjoint**;
2. (c_i + c_j)c_{ij}^{(0)} = 0, (b_i + b_j)c_{ij}^{(1)} = 0, and (a_i + a_j)c_{ij}^{(2)} = 0 for every pair {i, j};
3. [t²]C₃(m) = 0 for every m.

From e₂(a) = Σ_{i<j} a_i a_j ≥ [t⁰]e₂(B) = 2 and Σ a_i = 3, we must have |V₀| ≥ 2. Also |V_+| ≥ 1. Since V₀ ∩ V_+ = ∅ and |V₀| + |V_+| ≤ 4, there are only two cases.

**Case I: |V_+| = 1.** Relabel so V_+ = {3}, hence d₃ = t + t² and d_i = a_i ≥ 0 for i ∈ {0, 1, 2} with a₀ + a₁ + a₂ = 3. From [t²]N₂ = b₃² + 2 Σ c_{ij}^{(2)} = 1 and b₃ = 1, we get c_{ij}^{(2)} = 0 for all i < j. By (2), every nonzero c_{ij}^{(0)} and c_{ij}^{(1)} avoids vertex 3 and thus lies in {0, 1, 2}; hence no pair of 2-cycles of weights (1, t) or (t, t) can be vertex-disjoint. Writing k for the third vertex of {0, 1, 2} \ {i, j}:
- [t⁰]e₃(B) = 0 gives a₀a₁a₂ − Σ_{i<j≤2} a_k c_{ij}^{(0)} = −W₀.
- [t¹]e₃(B) = 3 gives (e₂(a) − Σ c_{ij}^{(0)}) − σ + W_t = 3, where σ := Σ_{i<j≤2} a_k c_{ij}^{(1)} ≥ 0. Since e₂(a) − Σ c_{ij}^{(0)} = [t⁰]e₂(B) = 2, this yields W_t = 1 + σ.
- Expanding [t²]det(B) = 1 (using [t²]C₃(m) = 0, no disjoint 2-cycles of weight t², and [t²]Σ C₄ ≥ 0):
  $$1 = \Bigl(a_0 a_1 a_2 - \sum_{i<j\le 2} a_k c_{ij}^{(0)}\Bigr) - \sigma + W_0(3) + W_t(3) - [t^2]\sum C_4 = -(W_0 - W_0(3)) - \sigma + W_t(3) - [t^2]\sum C_4 \le -\sigma + W_t(3).$$
  Thus W_t(3) ≥ 1 + σ = W_t = Σ_{m=0}^3 W_t(m), forcing W_t(0) = W_t(1) = W_t(2) = 0.
- Substituting W_t(0) = W_t(1) = W_t(2) = 0 into [t¹]det(B) = 2 gives
  $$2 = \Bigl(a_0 a_1 a_2 - \sum_{i<j\le 2} a_k c_{ij}^{(0)}\Bigr) + \sum_{m=0}^2 a_m W_t(m) + W_0(3) - [t^1]\sum C_4 = -(W_0 - W_0(3)) - [t^1]\sum C_4 \le 0,$$
  a contradiction.

**Case II: |V_+| = 2 (hence |V₀| = 2).** Relabel so V₀ = {0, 1} and V_+ = {2, 3}, with d₀ = a₀, d₁ = a₁, d₂ = b₂t + c₂t², d₃ = b₃t + c₃t². Here a₀ + a₁ = 3 and a₀a₁ = 2 + δ ≥ 2, so a₀, a₁ ∈ [1, 2] and δ := Σ c_{ij}^{(0)} ∈ [0, 1/4]. From [t¹]e₂(B) = 2 we get Σ c_{ij}^{(1)} = 3 − 2 = 1. From [t²]N₂ = b₂² + b₃² + 2 Σ c_{ij}^{(2)} = 1 and b₂ + b₃ = 1 we get Σ c_{ij}^{(2)} = b₂b₃; since no c_{ij}^{(2)} can touch V₀ = {0, 1} by (2), c₂₃^{(2)} = b₂b₃ and all other c_{ij}^{(2)} = 0. Since b₂ + b₃ = 1 and c₂ + c₃ = 1, by (2) we have c₂₃^{(1)} = 0 and c₂₃^{(0)} = 0, and no two nonzero c_{ij}^{(1)} can be disjoint.

Write {k, l} = {0, 1, 2, 3} \ {i, j}. Then [t⁰]e₃(B) = 0 gives W₀ = Σ (a_k + a_l) c_{ij}^{(0)}, and [t¹]e₃(B) = 3 gives W_t = 1 − δ + Σ (b_k + b_l) c_{ij}^{(0)} + Σ (a_k + a_l) c_{ij}^{(1)}. Now form the linear combination
$$2 = \frac{1}{2}[t^1]\det(B) + [t^2]\det(B).$$
Every m ∈ {0, 1, 2, 3} satisfies a_m/2 + b_m ≤ max(a₀/2, a₁/2, b₂, b₃) ≤ 1 (since a₀, a₁ ≤ 2 and b₂, b₃ ≤ 1), so Σ_m (a_m/2 + b_m) W_t(m) ≤ W_t. We compare the remaining terms in (1/2)[t¹]det(B) + [t²]det(B):
1. *4-loops and c₂₃^{(2)}:* [t²](d₀d₁d₂d₃) = a₀a₁b₂b₃ cancels −(d₀d₁)c₂₃^{(2)} = −a₀a₁b₂b₃.
2. *Linear c_{ij}^{(1)} terms:* whenever c_{ij}^{(1)} > 0, (2) forces b_i = b_j = 0, so either {i, j} = {0, 1} (where a_k + a_l = 0 and a_k b_l + a_l b_k = 0) or {i, j} contains one vertex of {0, 1} and one of {2, 3} with b = 0, forcing the other vertex of {2, 3} to have b = 1 (so a_k + a_l = a_k b_l + a_l b_k). In every case, +(a_k + a_l)c_{ij}^{(1)} from W_t cancels −(a_k b_l + a_l b_k)c_{ij}^{(1)} from [t²]det(B) identically.
3. *W₀(m) and linear (a_k b_l/2 + a_k c_l) c_{ij}^{(0)} terms:* if c₂ > 0 and c₃ > 0, then by (2) only c₀₁^{(0)} = δ can be nonzero, so W₀ = 0. Otherwise assume WLOG c₂ = 0, c₃ = 1; then only c₀₁^{(0)}, c₀₂^{(0)}, c₁₂^{(0)} can be nonzero, giving W₀ = a₁ c₀₂^{(0)} + a₀ c₁₂^{(0)}. The coefficient of W₀(m) in (1/2)[t¹]det + [t²]det is b_m/2 + c_m ≤ max(0, 0, b₂/2, b₃/2 + 1) = b₃/2 + 1 (since b₂/2 ≤ 1/2 < 1). Thus Σ (b_m/2 + c_m) W₀(m) ≤ (b₃/2 + 1)(a₁ c₀₂^{(0)} + a₀ c₁₂^{(0)}), which cancels −(b₃/2 + 1)a₁ c₀₂^{(0)} − (b₃/2 + 1)a₀ c₁₂^{(0)} from −(1/2)(a_k b_l + a_l b_k)c_{ij}^{(0)} − (a_k c_l + a_l c_k)c_{ij}^{(0)} identically.
4. *Remaining c_{ij}^{(0)} and disjoint-2-cycle terms:* for c₀₁^{(0)}, −δ + (b₂ + b₃)c₀₁^{(0)} = 0 and −b₂b₃ c₀₁^{(0)} + c₀₁^{(0)} c₂₃^{(2)} = 0 (while c₂₃^{(1)} = 0). For c₀₂^{(0)} (only possible when c₂ = 0), −δ + (b₁ + b₃)c₀₂^{(0)} contributes −b₂ c₀₂^{(0)}, and the disjoint product +(1/2) c₀₂^{(0)} c₁₃^{(1)} is nonzero only when b₃ = 0 (hence b₂ = 1), so +(1/2) c₁₃^{(1)} ≤ (1/2) b₂ ALWAYS, giving at most −(b₂/2) c₀₂^{(0)} ≤ 0. The same holds symmetrically for c₁₂^{(0)} (and for c₀₃^{(0)}, c₁₃^{(0)} if c₃ = 0).
5. *4-cycles:* −(1/2)[t¹]Σ C₄ − [t²]Σ C₄ ≤ 0.

Summing (1)–(5) yields 2 = (1/2)[t¹]det(B) + [t²]det(B) ≤ 1, a contradiction. ∎

*Check (W3):* exact Case II rational verification across 200 rational configurations in all 9 support regimes of (b₂, c₂), always ≤ 1.

## 4. Universal disjoint 3-cycle theorem: n ≥ 6 for P₁₀(x)(x² + t) and n ≥ 8 for P₁₀(x)(x⁴ − t²)

Over ℕ[t], counting closed walks of length 5 and weight t² gives a universal structural obstruction at arbitrary matrix size n, simultaneously resolving all 5 × 5 cases left open by WMSv Evidence 4.4 and upgrading WM10 Proposition 3's lower bound for P₁₀(x)(x⁴ − t²).

**Theorem 4 (universal disjoint 3-cycle theorem over ℕ[t]).** *Independently proved.* Let B ∈ ℕ[t]^{n×n} be any certificate of x^{n−4} P₁₀(x)(x² + t) (respectively x^{n−6} P₁₀(x)(x⁴ − t²)). Let v_T be the unique vertex with a weight-t loop, and let P ⊆ V(B) be the vertex set of the unique weight-t 2-cycle p₁ = {u, v} (respectively the union p₁ ∪ p₂ of the two vertex-disjoint weight-t 2-cycles of WM10 Proposition 3). Then:
1. B contains **at least two** directed simple weight-t 3-cycles (counted with edge multiplicity) whose vertex sets are completely disjoint from {v_T} ∪ P;
2. for P₁₀(x)(x² + t), the exact zero-slack conservation law holds at every matrix size n:
   $$W_t^{\mathrm{hit}} + (a_u + a_v) + C_4^{(0)}(v_U) + C_3^{(0)}(v_T) + C_4^{(1)}(v_T) + C_5^{(2)} = 2, \qquad W_t^{\mathrm{disj}} = 2 + C_4^{(0)}(v_U) + C_3^{(0)}(v_T) + C_4^{(1)}(v_T) + C_5^{(2)},$$
   where a_v = [t⁰]B_{vv}, W_t^{hit} and W_t^{disj} count directed simple weight-t 3-cycles intersecting or disjoint from p₁, C_4^{(0)}(v_U) counts weight-1 4-cycles through v_U, C_3^{(0)}(v_T) and C_4^{(1)}(v_T) count weight-1 3-cycles and weight-t 4-cycles through v_T, and C_5^{(2)} counts weight-t² 5-cycles.

*Proof.* View B as a directed multigraph with monomial edge weights (as in WMC Theorem 1). Both targets share N₁ = 3 + t + t², [t¹]N₃ = 12, [t²]N₂ = 1, [t²]N₃ = 0, and [t²]N₅ = 10; the smaller target has [t¹]N₂ = 2 and [t²]N₄ = 2, while the larger has [t¹]N₂ = 4 and [t²]N₄ = 4 (exact values, W3).

By WM10 Proposition 3 (and its exact adaptation to [t¹]N₂ = 2, [t²]N₄ = 2 for the smaller target): there is a unique weight-t loop T at v_T and a unique weight-t² loop U at v_U, neither carrying a weight-1 loop; the weight-t 2-cycles form r ∈ {1, 2} vertex-disjoint pairs p₁, …, p_r avoiding v_T, each of multiplicity 1 (so |P| = 2r); their squares p_1², …, p_r² already account for all 2r closed walks in [t²]N₄ = 2r. Consequently, no other closed walk of length 4 and weight t² exists: in particular, no weight-1 2-cycle passes through v_T (nor v_U, by [t²]N₃ = 0), no weight-t 3-cycle passes through v_T (else T·C would be a length-4 weight-t² closed walk), no weight-1 3-cycle passes through v_U (else U·C would be one), and no weight-t² 2-, 3-, or 4-cycle exists.

Now count closed walks of length 3 and weight t in [t¹]N₃ = 12. Because a_{v_T} = 0 and no weight-1 2-cycle touches v_T, every closed walk of length 3 and weight t is either (i) a weight-1 loop at some x ∈ P combined with the unique p_s containing x (3 rotations per loop, contributing 3 Σ_{x ∈ P} a_x), or (ii) a directed simple weight-t 3-cycle (3 starting positions, contributing 3 W_t). Hence
$$W_t = 4 - \sum_{x \in P} a_x.$$

Next we construct two disjoint families of distinct term-decorated closed walks of length 5 and weight t² in [t²]N₅ = 10:
- **Family 1:** for each x ∈ P (lying on p_s = {x, y}, with unique edges e_x : x → y, e_y : y → x of product weight t) and each of the a_x weight-1 loops ℓ at x, take the 5 cyclic shifts of (ℓ, e_x, e_y, e_x, e_y). Since ℓ is the unique loop edge in the walk, all 5 shifts are distinct, and different (x, ℓ) yield disjoint walks because p₁, …, p_r are vertex-disjoint. Family 1 has size 5 Σ_{x ∈ P} a_x.
- **Family 2:** for each directed simple weight-t 3-cycle C = (f₁, f₂, f₃) with V(C) ∩ P ≠ ∅, fix one pair p_s = {x, y} meeting V(C) and one vertex x ∈ V(C) ∩ p_s, and take the 5 cyclic shifts of w(C) := (e_x, e_y, f₁, f₂, f₃) (starting at x). Because 5 is prime and w(C) contains no loops, all 5 shifts of w(C) are distinct, and Family 2 is disjoint from Family 1 (which consists of walks containing a loop). We verify that C ≠ C' never produce the same cyclic walk:
  - If |V(C) ∩ p_s| = 1, the vertex multiset of w(C) has 4 distinct vertices with x repeated twice at distance 2 and y, z₁, z₂ once each; hence p_s and x are uniquely recovered (the unique repeated vertex is x, and the unique vertex at distance 1 on both sides of the two occurrences of x is y), and deleting the 2-cycle (e_x, e_y) recovers the directed 3-cycle C uniquely.
  - If |V(C) ∩ p_s| = 2, say V(C) = {x, y, z}, the vertex multiset has 3 distinct vertices with z appearing once and x, y twice each. Thus p_s = {x, y} is uniquely recovered as the pair of repeated vertices, and the cyclic order around z recovers the two edges of C incident to z (say y → z and z → x). Between x (after z → x) and y (before y → z) lie three edges (g₁ : x → y, g₂ : y → x, g₃ : x → y) where g₂ = e_y and {g₁, g₃} = {e_x, f₁} as an unordered multiset; since e_x is fixed (the unique x → y edge of p_s), f₁ is uniquely recovered, hence C is uniquely recovered. (Note: choosing a single canonical x ∈ V(C) ∩ p_s is essential, because when f₁ = e_x, the two choices x and y produce the same cyclic walk; see mutation M4.)

Thus Family 1 and Family 2 contribute 5 Σ_{x ∈ P} a_x + 5 W_t^{hit} distinct closed walks to [t²]N₅ = 10, giving
$$\sum_{x \in P} a_x + W_t^{\mathrm{hit}} \le 2.$$
Subtracting from W_t = W_t^{disj} + W_t^{hit} = 4 − Σ_{x ∈ P} a_x yields W_t^{disj} ≥ 2. Because every weight-t 3-cycle also avoids v_T, all W_t^{disj} ≥ 2 such 3-cycles are completely disjoint from {v_T} ∪ P, proving (1).

For (2) (target P₁₀(x)(x² + t)), expand [t²]e₅(B) = 0 over all partitions of 5 vertices into vertex-disjoint simple cycles of total weight t², using the exclusions established above (no weight-t² 2-, 3-, or 4-cycles; unique weight-t 2-cycle p₁; no weight-1 2-cycle through v_T or v_U; no weight-1 3-cycle through v_U; no weight-t 3-cycle through v_T):
- covers using loop U (t² at v_U): U times weight-1 4-covers avoiding v_U, which equals [t⁰]e₄(B) − (−1)C_4^{(0)}(v_U) = +C_4^{(0)}(v_U);
- covers using loop T (t at v_T): T times weight-t 4-covers avoiding v_T, which equals [t¹]e₄(B) − (terms of [t¹]e₄(B) hitting v_T) = 2 − (−C_3^{(0)}(v_T)) − (−C_4^{(1)}(v_T)) = 2 + C_3^{(0)}(v_T) + C_4^{(1)}(v_T) (using [t⁰]e₃(B) = 0 for the weight-1 3-covers avoiding v_T);
- covers using neither T nor U: either p₁ disjoint from a weight-t 3-cycle (sign (−1)^{5−2} = −1, contributing −W_t^{disj}) or a weight-t² 5-cycle (sign (−1)^{5−1} = +1, contributing +C_5^{(2)}).

Setting the sum to [t²]e₅(B) = 0 gives W_t^{disj} = 2 + C_4^{(0)}(v_U) + C_3^{(0)}(v_T) + C_4^{(1)}(v_T) + C_5^{(2)}, and substituting W_t^{disj} = 4 − (a_u + a_v) − W_t^{hit} yields the conservation law. ∎

*Check (W4):* verified injectivity of 5 Σ_{x ∈ P} a_x + 5 W_t^{hit} ≤ [t²]tr B⁵ on 30 random matrices (sizes 6 and 7, both r = 1 and r = 2, including explicit edge-sharing 3-cycles on p₁), plus Newton's identity at k = 5. Replacing 1[V(C) ∩ p₁ ≠ ∅] by |V(C) ∩ p₁| (M4) exceeds [t²]tr B⁵ and is detected; changing [t²]N₅ from 10 to 20 (M5) is detected.

**Corollary 4.1 (no 5 × 5 certificate of P₁₀(x)(x² + t) over ℕ[t]).** *Independently proved.* Every ℕ[t]-certificate of x^j P₁₀(x)(x² + t) has size **n ≥ 6**. In particular, none of the six 5 × 5 diagonals of WMSv Evidence 4.4—including the two diagonals (1, 1, 1, t + t², 0) and (1, 1, 1, t, t²) where z3 timed out—admits a certificate over ℕ[t] of any entry degree or coefficient bound.

*Proof.* By Theorem 4(1), {v_T, u, v} has 3 distinct vertices and the disjoint weight-t 3-cycle requires 3 additional distinct vertices, so n ≥ 3 + 3 = 6. ∎

**Corollary 4.2 (no 6 × 6 or 7 × 7 certificate of P₁₀(x)(x⁴ − t²) over ℕ[t]).** *Independently proved.* Every ℕ[t]-certificate of x^j P₁₀(x)(x⁴ − t²) has size **n ≥ 8**.

*Proof.* By Theorem 4(1), {v_T} ∪ p₁ ∪ p₂ has 5 distinct vertices and the disjoint weight-t 3-cycle requires 3 additional distinct vertices, so n ≥ 5 + 3 = 8. ∎

## 5. Open

- *Unknown (strengthened weighted Kim–Ormes–Roush).* Corollary 1.1 disproves the naive weighted Kim–Ormes–Roush conjecture of WM10 §4 using boundary Perron–Frobenius obstructions at t = 0 and t = ∞. Whether the strengthened conjecture—requiring non-negative necklace polynomials a_c(Q) ∈ ℕ[t], strict Perron domination for all t > 0, **and** standalone non-negative matrix realizability (or strict Perron domination) of both boundary polynomials Q_{min} and Q_{max}—implies an ℕ[t]-realization remains *unknown*.
- *Unknown (6 × 6 and larger certificates of P₁₀(x)(x² + t)).* Theorem 3 rules out size 4 over ℝ≥0[t^{±1/m}], and Corollary 4.1 rules out size 5 over ℕ[t]. Whether a 5 × 5 certificate exists over ℝ≥0[t], or whether a certificate of size ≥ 6 exists over ℕ[t] (matching the forced partition {v_T} ⊔ {u, v} ⊔ S and the conservation law of Theorem 4(2)), remains *unknown*.
- *Note on survivor #10.* Concurrent records (`2f4294d`, `bc3c076`, `275d02d`) prove survivor #10 weight-multiplicative without constructing a removable-cycle certificate of P₁₀(x)(x² + t). The matrix-realizability question for P₁₀(x)(x² + t) at size ≥ 6 over ℕ[t] (and size ≥ 5 over ℝ≥0[t]) remains *unknown* and independent of the weight-multiplicativity verdict.
