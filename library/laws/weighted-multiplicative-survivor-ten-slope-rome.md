# Survivor #10 settled via a 7 × 7 removable-cycle certificate, with exact diagonal classification and universal vertex lower bounds

- **id:** weighted-multiplicative-survivor-ten-slope-rome
- **kind:** law (exact four-type diagonal, 2-cycle, 3-cycle and top-slope classification for arbitrary matrix size; elementary length-5 disjointness lower bounds ruling out all 4 × 4 and 5 × 5 certificates of P₁₀(x)(x² + t) and all 6 × 6 and 7 × 7 certificates of P₁₀(x)(x⁴ − t²); an explicit 3-vertex rome and strongly connected 7 × 7 certificate of x³P₁₀(x)(x² + t) over ℕ[t] proving survivor #10 weight-multiplicative)
- **notation:** as in [weighted-multiplicative-species](weighted-multiplicative-species.md) (WMS), [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) (WMC), [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) (WMSv) and [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) (WM10). Survivor #10 is E₁₀(s) = 1 + c₁s + c₂s² with c₁ = 3 + t + t², c₂ = 2 + t + 3t², P₁₀(x) = x² − c₁x + c₂, P₁₀(z) = 1 − c₁z + c₂z², and power sums p_k = p_k(E₁₀). Write Q₄(z, t) = P₁₀(z)(1 + tz²) = 1 − (3 + t + t²)z + (2 + 2t + 3t²)z² − (3t + t² + t³)z³ + (2t + t² + 3t³)z⁴, with trace sequence π_k = p_k + 2(−t)^{k/2}[2 | k], and Q₆(z, t) = P₁₀(z)(1 − t²z⁴), with trace sequence N_k = p_k + 4t^{k/2}[4 | k]. A **certificate** of a polynomial R(x) is a square matrix over ℕ[t] whose characteristic polynomial is x^j R(x) for some j ≥ 0. Expand each entry of a matrix over ℕ[t] into monomial terms t^e (with multiplicity given by its integer coefficient) to speak of **term-decorated** edges, loops, cycles and closed walks.
- **standing:** independently proved (every theorem and corollary has a complete written proof here; the finite polynomial identities are checked by hand and by three independent exact routines). Finite checks: `research/enrichment-and-transport/survivor-ten-slope-obstruction-and-rome/witness.py` (579 checks, 0 failures, under 1 s; 5 named negative controls/mutations M1–M5, each detected). No second reader.
- **statement:** (1) Every certificate B ∈ M_n(ℕ[t]) of x^{n−4}P₁₀(x)(x² + t), of arbitrary size n, has diagonal of one of four types (up to permutation and zero padding): Type I (2, 1, t + t²), Type II (2, 1, t, t²), Type III (1, 1, 1, t + t²), or Type IV (1, 1, 1, t, t²), with exact 2-cycle sum t, t + t³, 1 + t, or 1 + t + t³ respectively, exact total multiplicity 4 − s₀ of term-decorated weight-t simple 3-cycles (all avoiding v_T, where s₀ is the sum of weight-1 loops on the unique weight-t 2-cycle C_{2,1}), no weight-t² simple 3-cycles, and top-slope deficit d(W) = 2·len(W) − deg_t(W) ≥ 0 with every simple cycle of length ℓ ≥ 2 satisfying deg_t w(C) ≤ 2ℓ − 3 whenever v_T = v_U. (2) Counting closed walks of length 5 and weight t² gives 5s₀ + 5m_hit ≤ [t²]π₅ = 10, forcing at least m_disj = 4 − s₀ − m_hit ≥ 2 term-decorated weight-t simple 3-cycles vertex-disjoint from both v_T and C_{2,1}. Consequently every certificate of x^j P₁₀(x)(x² + t) has at least 6 vertices — giving a solver-free proof of WMSv Proposition 4.3 (no 4 × 4 certificate) and settling WMSv Evidence 4.4 unconditionally (no 5 × 5 certificate of any t-degree or coefficient size). By the same length-5 count on the two disjoint weight-t 2-cycles of WM10 Proposition 3, every certificate of x^j P₁₀(x)(x⁴ − t²) has at least 8 vertices — improving WM10 Proposition 3's bound of 5 and ruling out all 6 × 6 and 7 × 7 certificates, strongly connected or not. (3) An explicit 3 × 3 rome F(z, t) ∈ M₃(zℕ[t][z]) with F_{YZ} = 0 satisfies det(I − F(z, t)) = Q₄(z, t) identically, and reduces to an explicit strongly connected 7 × 7 matrix A₇* over ℕ[t] (18 nonzero entries, every entry of t-degree ≤ 2 and coefficient ≤ 2, every off-diagonal entry a single monomial) with det(xI − A₇*) = x³P₁₀(x)(x² + t). (4) Therefore survivor #10 is **weight-multiplicative** (both via WM10 Proposition 2(a) / Theorem 1 with ε = −1, and via WMSv Theorem 3 without signs using the 9 × 9 certificate A₉ = A₇* ⊕ [[0, 1], [t, 0]] of x³P₁₀(x)(x⁴ − t²)). Every case of the two-root census of WMS §7 is now settled.
- **hypotheses:** those of WMS, WMC, WMSv and WM10: weighted species of finite sets, weight-preserving isomorphisms, R = ℤ[t] with monomial weights, one sort. For r = 2, F_E is weight-multiplicative iff c₂ ∈ ℕ[t] and every p_k(E) ∈ ℕ[t] (WMS Theorem 6).
- **sources:** no new source reading. Definitions are inherited from WMS (`bll-2013`, SHA-256 `8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9`, pp. 76–79 and 88). `bll-1998` was not read; whether it treats any of this is *unknown*.
- **dependencies:** [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) Theorem 1, Proposition 2, Proposition 3 (pinned at `0e532e1c`); [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) Theorem 3, §4.1 (pinned at `0e532e1c`); [weighted-multiplicative-species](weighted-multiplicative-species.md) Theorem 6.

## 1. Exact diagonal, cycle and top-slope classification for arbitrary size

**Theorem 1 (structural classification for P₁₀(x)(x² + t)).** *Independently proved (trace values and exhaustive diagonal filter checked in W1–W2).* Let B ∈ M_n(ℕ[t]) be any square matrix with det(I − zB) = Q₄(z, t) = P₁₀(z)(1 + tz²), so its traces are π_k = tr B^k = p_k(E₁₀) + 2(−t)^{k/2}[2 | k]. Then:

1. **Four diagonal types and exact 2-cycle sums.** The loops of B sum to c₁ = 3 + t + t². There is a unique t-loop T at a vertex v_T and a unique t²-loop U at a vertex v_U; neither v_T nor v_U carries a weight-1 loop. Up to permutation and zero padding, the diagonal of B is one of four types, with exact off-diagonal 2-cycle sum Σ_{i<j} B_{ij}B_{ji} = e₂(diag B) − (2 + 2t + 3t²):
   - **Type I:** (2, 1, t + t², 0, …, 0), with Σ_{i<j} B_{ij}B_{ji} = t;
   - **Type II:** (2, 1, t, t², 0, …, 0), with Σ_{i<j} B_{ij}B_{ji} = t + t³;
   - **Type III:** (1, 1, 1, t + t², 0, …, 0), with Σ_{i<j} B_{ij}B_{ji} = 1 + t;
   - **Type IV:** (1, 1, 1, t, t², 0, …, 0), with Σ_{i<j} B_{ij}B_{ji} = 1 + t + t³.

2. **Weight-t 2- and 3-cycles.** There is a unique term-decorated simple 2-cycle C_{2,1} of weight t, on two distinct vertices {a, b} ⊆ V \ {v_T}. Let s₀ = [t⁰](B_{aa} + B_{bb}) ∈ {0, 1, 2, 3} be the number of weight-1 loops on {a, b}. Every term-decorated simple 3-cycle of weight t avoids v_T, there is no weight-t² simple 3-cycle, and the total multiplicity of term-decorated weight-t simple 3-cycles is exactly 4 − s₀. In Types III and IV the unique weight-1 simple 2-cycle C_{2,0} avoids both v_T and v_U.

3. **Top-slope deficit bound.** Every closed walk W of length ℓ ≥ 1 and monomial weight t^e has deficit d(W) = 2ℓ − e ≥ 0, with d(W) = 0 iff W = U^ℓ. For every ℓ ≥ 2 and d ∈ {0, 1, 2}, [t^{2ℓ − d}]π_ℓ = C(ℓ, d). Whenever v_T = v_U (Types I and III), these counts are already saturated by words in {U, T}^ℓ, so every simple cycle C of length ℓ ≥ 2 satisfies d(C) ≥ 3, i.e. deg_t w(C) ≤ 2ℓ − 3.

*Proof.* The exact trace coefficients used are π₁ = 3 + t + t², π₂ = 5 + 2t + t² + 2t³ + t⁴, [t]π₃ = 12, [t²]π₃ = 0 and [t²]π₄ = 2 (W1).

(1) From π₁ there is a unique t-loop T at v_T, a unique t²-loop U at v_U, and three weight-1 loops. A weight-1 loop L at v_T would produce the closed walk T·T·L of length 3 and weight t², contradicting [t²]π₃ = 0. A weight-1 loop L at v_U would produce U·L and L·U of length 2 and weight t², contradicting [t²]π₂ = 1 (which is already saturated by T²). Thus the three weight-1 loops lie on V_L ⊆ V \ {v_T, v_U}. Since e₂(B) = Σ_{i<j}(B_{ii}B_{jj} − B_{ij}B_{ji}) = 2 + 2t + 3t² and every B_{ij}B_{ji} ∈ ℕ[t], we need e₂(diag B) − (2 + 2t + 3t²) ∈ ℕ[t]. Putting all three weight-1 loops at one vertex gives [t⁰]e₂(diag B) = 0 < 2, impossible. The remaining partitions of 3 are (2, 1) and (1, 1, 1); combined with the two choices v_T = v_U or v_T ≠ v_U, this yields exactly Types I–IV and the four stated 2-cycle sums (checked exhaustively over all partitions of 3 + t + t² in W2).

(2) Since neither v_T nor v_U has a weight-1 loop, no pair of loops at one vertex has weight t, so [t]π₂ = 2 forces a unique term-decorated weight-t simple 2-cycle C_{2,1} on some pair {a, b}. If v_T ∈ {a, b}, then T·C_{2,1} has length 3 and weight t², contradicting [t²]π₃ = 0; hence v_T ∉ {a, b}. The two rotations of C_{2,1}² are closed walks of length 4 and weight t² avoiding v_T, exhausting [t²]π₄ = 2. Therefore: (i) no weight-t simple 3-cycle can visit v_T (else T·A would add a closed walk of length 4 and weight t² through v_T); and (ii) no weight-1 simple 2-cycle C_{2,0} can visit v_T (else T²·C_{2,0} would do the same). In Types III and IV, C_{2,0} also avoids v_U (else U·C_{2,0} has length 3 and weight t², contradicting [t²]π₃ = 0). Any weight-t² simple 3-cycle would contribute 3 to [t²]π₃ = 0, so none exists. Finally, a term-decorated closed walk of length 3 and weight t visits 1, 2 or 3 distinct vertices: 1 vertex requires (t, 1, 1) loops, impossible; 2 vertices requires either C_{2,1} with a weight-1 loop on {a, b} (contributing 3s₀ walks) or C_{2,0} with T (impossible since C_{2,0} avoids v_T); 3 vertices is a term-decorated weight-t simple 3-cycle (3 rotations each). Hence 3s₀ + 3M₃ = [t]π₃ = 12, giving M₃ = 4 − s₀.

(3) Substitute z = w u² and t = u^{−1} into Q₄(z, t):
  P₁₀(w u², u^{−1}) = 1 − (1 + u + 3u²)w + (3u² + u³ + 2u⁴)w² = (1 − (1 + u)w) − 3u²w(1 − w) + u³w² + 2u⁴w²,
and 1 + tz² = 1 + u³w². Hence Q₄(w u², u^{−1}) ≡ (1 − (1 + u)w) − 3u²w(1 − w) (mod u³), with constant term 1 in w and u⁰-part 1 − w. Dividing by 1 − (1 + u)w and taking −log gives
  Σ_{ℓ≥1} (π_ℓ(u^{−1}) u^{2ℓ} / ℓ) w^ℓ = −log Q₄(w u², u^{−1}) = −log(1 − (1 + u)w) + 3u²w + O(u³)
  = Σ_{ℓ≥1} ((1 + u)^ℓ / ℓ) w^ℓ + 3u²w + O(u³),
with no negative powers of u. Thus [t^e]π_ℓ = 0 for e > 2ℓ (so d(W) ≥ 0), [t^{2ℓ}]π_ℓ = 1 (saturated by U^ℓ), and [t^{2ℓ − d}]π_ℓ = C(ℓ, d) for all ℓ ≥ 2 and d ∈ {0, 1, 2}. When v_T = v_U, the words in {U, T}^ℓ at v_T already supply C(ℓ, d) closed walks of length ℓ and deficit d, leaving zero room for any simple cycle of length ℓ ≥ 2 with d(C) ≤ 2. ∎

## 2. Length-5 disjointness and universal vertex lower bounds

**Theorem 2 (length-5 disjointness).** *Independently proved.* Let B ∈ M_n(ℕ[t]) be any certificate of x^{n−4}P₁₀(x)(x² + t), with unique term-decorated weight-t 2-cycle C_{2,1} on {a, b} and weight-1 loop sum s₀ = [t⁰](B_{aa} + B_{bb}). Let m_hit be the total multiplicity of term-decorated weight-t simple 3-cycles whose vertex set intersects {a, b}, and m_disj = (4 − s₀) − m_hit the multiplicity of those vertex-disjoint from {a, b}. Then

  5s₀ + 5m_hit ≤ [t²]π₅ = 10,

so s₀ + m_hit ≤ 2 and m_disj ≥ 2.

*Proof.* Count term-decorated closed walks of length 5 and weight t² in B (counted without cancellation in [t²]π₅ = 10, W1). We exhibit two disjoint families of such walks:

- **Family (I): loop + C_{2,1}².** For each of the s₀ term-decorated weight-1 loops L at a or b, traverse L followed by C_{2,1} twice (starting at the loop's vertex). Each walk has length 5, weight t², and contains exactly one loop edge L, so its 5 cyclic rotations place L at steps 1, 2, 3, 4, 5 and are pairwise distinct. Distinct choices of L give distinct walks, yielding 5s₀ walks.
- **Family (II): C_{2,1} concatenated with a hitting 3-cycle A.** Fix the unique term-decorated 2-cycle C_{2,1} = (a →^{e₁} b →^{e₂} a). For each term-decorated weight-t simple 3-cycle A whose vertex set meets {a, b}, define a closed walk W(A) of length 5 and weight t² containing no loop edge:
  - If |V(A) ∩ {a, b}| = 1, say V(A) ∩ {a, b} = {a} with A = (a → c → d → a), put W(A) = (a →^{e₁} b →^{e₂} a → c → d → a) (and symmetrically if the intersection is {b}). Here W(A) visits 4 distinct vertices {a, b, c, d}, with b visited once between two occurrences of a; deleting this unique 2-step detour a → b → a from the cyclic walk recovers the exact term-decorated directed 3-cycle A.
  - If |V(A) ∩ {a, b}| = 2, say V(A) = {a, b, c} with c ∉ {a, b}, then c is visited once in A. If A = (c →^{f₁} a →^{f₂} b →^{f₃} c), insert C_{2,1} at a to form W(A) = (c →^{f₁} a →^{e₁} b →^{e₂} a →^{f₂} b →^{f₃} c); if A = (c →^{f₁} b →^{f₂} a →^{f₃} c), insert C_{2,1} at b to form W(A) = (c →^{f₁} b →^{e₂} a →^{e₁} b →^{f₂} a →^{f₃} c). Here W(A) visits 3 distinct vertices {a, b, c} (so it cannot collide with the 4-vertex walks above), c is the unique vertex visited once, and reading the 5-step walk starting at c uniquely identifies the orientation (c → a vs c → b) and the exact triple of term-decorated edges (f₁, f₂, f₃) of A, because (e₁, e₂) is fixed.

Every walk W(A) has prime length 5 and visits at least 3 distinct vertices, so it is aperiodic and has 5 distinct cyclic rotations. By the recovery arguments above, distinct term-decorated A yield disjoint cyclic orbits of size 5, giving 5m_hit walks in Family (II). Every walk in Family (I) uses a loop edge while no walk in Family (II) does, so the two families are disjoint. Hence 5s₀ + 5m_hit ≤ [t²]π₅ = 10, so s₀ + m_hit ≤ 2 and m_disj = (4 − s₀) − m_hit ≥ 2. ∎

**Corollary 2.1 (n ≥ 6 for P₁₀(x)(x² + t)).** *Independently proved.* Every certificate of x^j P₁₀(x)(x² + t) over ℕ[t] has at least 6 vertices. In particular, no 4 × 4 certificate exists (an elementary, solver-free proof of WMSv Proposition 4.3) and no 5 × 5 certificate exists for any t-degree or coefficient size (settling WMSv Evidence 4.4 unconditionally).

*Proof.* By Theorem 2, m_disj ≥ 2 ≥ 1, so there is a weight-t simple 3-cycle A vertex-disjoint from C_{2,1} = {a, b}. By Theorem 1(2), v_T avoids both {a, b} and V(A). Thus {v_T}, {a, b} and V(A) are pairwise disjoint subsets of V(B) of sizes 1, 2 and 3, forcing n ≥ 1 + 2 + 3 = 6. ∎

**Corollary 2.2 (n ≥ 8 for P₁₀(x)(x⁴ − t²)).** *Independently proved.* Every certificate of x^j P₁₀(x)(x⁴ − t²) over ℕ[t] has at least 8 vertices. In particular, no 6 × 6 or 7 × 7 certificate exists (strongly connected or reducible), improving WM10 Proposition 3's bound of 5 to 8.

*Proof.* Let A ∈ M_n(ℕ[t]) have det(I − zA) = Q₆(z, t) = P₁₀(z)(1 − t²z⁴), with traces N_k = p_k + 4t^{k/2}[4 | k]. By WM10 Proposition 3, A has a unique t-loop T at v_T (with no weight-1 loop and no weight-1 2-cycle through v_T) and two vertex-disjoint term-decorated weight-t simple 2-cycles C_{2,1}^{(1)}, C_{2,1}^{(2)} on V₁, V₂ ⊆ V \ {v_T}. Their squares already exhaust [t²]N₄ = 4 without touching v_T, so every weight-t simple 3-cycle avoids v_T. Let s_i be the number of weight-1 loops on V_i (i = 1, 2). From [t]N₃ = 12 (W1), the total multiplicity of term-decorated weight-t simple 3-cycles is M₃ = 4 − (s₁ + s₂). Count closed walks of length 5 and weight t² in [t²]N₅ = 10 (W1):
- Family (I): weight-1 loops on V₁ with (C_{2,1}^{(1)})² and on V₂ with (C_{2,1}^{(2)})² give 5(s₁ + s₂) walks (disjoint because V₁ ∩ V₂ = ∅, and all contain a loop edge).
- Family (II_1) and (II_2): for i ∈ {1, 2}, let m_hit^{(i)} count term-decorated weight-t simple 3-cycles whose vertex set meets V_i. The construction of Theorem 2 gives 5m_hit^{(i)} loop-free walks of the form W_i(A) = C_{2,1}^{(i)} · A. Every walk in Family (II_1) visits some vertex of V₁ at least twice, whereas in any walk W₂(A') of Family (II_2) the only vertices visited twice lie in V₂ (since A' is a simple 3-cycle and C_{2,1}^{(2)} adds one visit to each vertex of V₂). Because V₁ ∩ V₂ = ∅, Families (II_1) and (II_2) are disjoint.

Hence 5(s₁ + s₂) + 5(m_hit^{(1)} + m_hit^{(2)}) ≤ [t²]N₅ = 10, so s₁ + s₂ + m_hit^{(1)} + m_hit^{(2)} ≤ 2. The multiplicity of weight-t simple 3-cycles vertex-disjoint from V₁ ∪ V₂ is at least M₃ − m_hit^{(1)} − m_hit^{(2)} = 4 − (s₁ + s₂ + m_hit^{(1)} + m_hit^{(2)}) ≥ 2 ≥ 1. Choosing one such 3-cycle A yields pairwise disjoint vertex sets {v_T}, V₁, V₂ and V(A) of sizes 1, 2, 2 and 3, forcing n ≥ 8. ∎

## 3. Explicit 3-vertex rome and strongly connected 7 × 7 certificate

Theorem 2 points directly to a tight rome structure of Type I (v_T = v_U = Z, loop t + t²; X with loop 1; Y with loop 2) saturating s₀ = 2, m_hit = 0 and m_disj = 2: place the unique weight-t 2-cycle C_{2,1} on Y (F_{YY} = 2z + tz²), place the two disjoint weight-t 3-cycles on X (F_{XX} = z + 2tz³), and couple X and Y by two weight-t 4-cycles (F_{XY}F_{YX} = 2tz⁴) so that the weight-t series through X and Y cancel the pole at z = 1:

  z²/(1 − 2z) + 2z³/(1 − z) + 2z⁴/((1 − z)(1 − 2z)) = (z² + 2z³)/(1 − 2z).

Unlike WM10 Proposition 5's uncoupled design (which isolated C_{2,1} from Y and needed 80 vertices to reach mod t⁴ without terminating), this coupled (X, Y) block with (1 − F_{ZZ}) cancels the t⁰, t¹ and t² layers simultaneously with zero off-diagonal t² entries, leaving a 5-term residual that closes identically at all orders with one-way coupling F_{YZ} = 0.

**Theorem 3 (3 × 3 rome and 7 × 7 certificate of P₁₀(x)(x² + t)).** *Independently proved (finite identity checked by hand below and by three independent exact routines in W3–W4).*

1. Let F(z, t) ∈ M₃(zℕ[t][z]) be the 3-vertex rome matrix on (X, Y, Z) given by

       [ z + 2tz³                 2tz                      t²z         ]
   F = [ z³                       2z + tz²                 0           ].
       [ 2tz²(1 + z + z²)         2tz(t + z + tz²)         (t + t²)z   ]

   Then det(I − F(z, t)) = Q₄(z, t) = P₁₀(z, t)(1 + tz²).

2. Subdividing the paths of F(z, t) with four auxiliary vertices (y₁, y₂ for the shared suffix of F_{YX}, F_{XX} and F_{ZX}; v₁ for F_{YY} and F_{ZY}; w₁ for the length-4 branch of F_{ZX} and length-3 branch of F_{ZY}) yields the strongly connected 7 × 7 matrix over ℕ[t] on vertices (0:X, 1:Y, 2:Z, 3:y₁, 4:y₂, 5:v₁, 6:w₁):

          [ 1    2t    t²      2t   0    0   0  ]
          [ 0    2     0       1    0    t   0  ]
          [ 0    2t²   t + t²  2t   2t   2t  2t ]
   A₇* =  [ 0    0     0       0    1    0   0  ].
          [ 1    0     0       0    0    0   0  ]
          [ 0    1     0       0    0    0   0  ]
          [ 0    0     0       1    0    t   0  ]

   Every entry of A₇* lies in ℕ[t] with t-degree ≤ 2 and coefficients ≤ 2 (18 nonzero entries; every off-diagonal entry is a single monomial). Its characteristic polynomial is

     det(xI − A₇*) = x³ (x² − (3 + t + t²)x + 2 + t + 3t²)(x² + t) = x³ P₁₀(x)(x² + t).

*Proof.* (1) Since F_{YZ} = 0, the determinant expands into four terms:
  det(I − F) = Δ_{XY}(1 − F_{ZZ}) − (1 − F_{YY})F_{XZ}F_{ZX} − F_{XZ}F_{ZY}F_{YX},
where Δ_{XY} = (1 − F_{XX})(1 − F_{YY}) − F_{XY}F_{YX}. Compute each step directly:
- Δ_{XY} = (1 − z − 2tz³)(1 − 2z − tz²) − 2tz⁴ = 1 − 3z + (2 − t)z² − tz³ + 2tz⁴ + 2t²z⁵.
- Multiply by 1 − (t + t²)z:
  Δ_{XY}(1 − (t + t²)z) = 1 − (3 + t + t²)z + (2 + 2t + 3t²)z² − (3t + t² − t³)z³ + (2t + t² + t³)z⁴ − 2t³z⁵ − (2t³ + 2t⁴)z⁶.
  Subtracting Q₄(z, t) leaves the 5-term residual
  E₀ = Δ_{XY}(1 − F_{ZZ}) − Q₄ = t³(2z³ − 2z⁴ − 2z⁵ − 2z⁶) − 2t⁴z⁶.
- Subtract (1 − F_{YY})F_{XZ}F_{ZX} = (1 − 2z − tz²) · 2t³z³(1 + z + z²) = t³(2z³ − 2z⁴ − 2z⁵ − 4z⁶) − t⁴(2z⁵ + 2z⁶ + 2z⁷):
  E₀ − (1 − F_{YY})F_{XZ}F_{ZX} = 2t⁴z⁵ + 2t³z⁶ + 2t⁴z⁷.
- Finally, F_{XZ}F_{ZY}F_{YX} = (t²z)(2tz(t + z + tz²))(z³) = 2t⁴z⁵ + 2t³z⁶ + 2t⁴z⁷, cancelling the remainder to 0 identically.

(2) The vertices {3, 4, 5, 6} induce an acyclic subgraph (edges 6 → 3 → 4 and 6 → 5 only), so {0, 1, 2} is a rome of A₇*. Listing all first-return paths between {0, 1, 2} through {3, 4, 5, 6} gives:
- from 0 (X): 0 → 0 (z), 0 → 3 → 4 → 0 (2tz³), 0 → 1 (2tz), 0 → 2 (t²z);
- from 1 (Y): 1 → 3 → 4 → 0 (z³), 1 → 1 (2z), 1 → 5 → 1 (tz²), none to 2;
- from 2 (Z): 2 → 4 → 0 (2tz²), 2 → 3 → 4 → 0 (2tz³), 2 → 6 → 3 → 4 → 0 (2tz⁴); 2 → 1 (2t²z), 2 → 5 → 1 (2tz²), 2 → 6 → 5 → 1 (2t²z³); 2 → 2 ((t + t²)z).
This matches F(z, t) entry by entry (checked automatically in W3). By path elimination (Schur complement on the nilpotent block {3, 4, 5, 6}), det(I − zA₇*) = det(I − F(z, t)) = Q₄(z, t), so det(xI − A₇*) = x³P₁₀(x)(x² + t). Strong connectivity is immediate from the spanning cycle 0 → 2 → 6 → 5 → 1 → 3 → 4 → 0 (verified in W4). *Independent checks (W4):* direct Leibniz permutation expansion of det(xI − A₇*) over ℤ[t][x] (only 14 nonzero permutations out of 7! = 5 040), Faddeev–LeVerrier recursion over ℤ[t], and trace agreement tr((A₇*)^k) = π_k for k ≤ 40. ∎

*Remark (a 17-entry variant).* Replacing F_{XZ}F_{ZX} = 2t³z³(1 + z + z²) by t³z³(2 + 2z + z²) and F_{XZ}F_{ZY}F_{YX} by t³z⁵(1 + 2t + tz²) also cancels E₀ identically, giving a 17-entry 7 × 7 certificate A₇′ obtained from A₇* by setting A₇′[2, 1] = t + 2t², A₇′[2, 5] = 0, A₇′[2, 6] = t (verified in W5). We keep A₇* as primary because every off-diagonal entry is a single monomial.

**Corollary 4 (survivor #10 is weight-multiplicative; 9 × 9 unsigned certificate; mark reading).** *Independently proved.* For survivor #10, E₁₀(s) = 1 + (3 + t + t²)s + (2 + t + 3t²)s²:

1. Every power sum p_k(E₁₀) lies in ℕ[t] for all k ≥ 1, and the associated species F_{E₁₀} is **weight-multiplicative**.
2. The 9 × 9 block-diagonal matrix A₉ = A₇* ⊕ [[0, 1], [t, 0]] over ℕ[t] has characteristic polynomial x³P₁₀(x)(x⁴ − t²), giving an unsigned removable-cycle certificate under WMSv Theorem 3 alone.
3. **Mark reading.** In A₇*, the unique weight-t 2-cycle is C_{2,1} = (1 →^{t} 5 →^{1} 1). The weighted number of structures of F_{E₁₀} fixed by a k-cycle is:
   - tr((A₇*)^k) when k is odd;
   - tr((A₇*)^k) + 2t^{k/2} when k ≡ 2 (mod 4);
   - tr((A₇*)^k) − 2t^{k/2} when 4 | k, namely the weighted count of closed walks of length k in A₇* with a marked start, omitting the two rotations of C_{2,1}^{k/2}.

*Proof.* (1) By Theorem 3(2), A₇* over ℕ[t] has characteristic polynomial x³P₁₀(x)(x² + t). Since [t]p₂(E₁₀) = 4 = 2·1·2, WM10 Proposition 2(a) (and WM10 Theorem 1 with d = 2, w = t, ε = −1, μ = 1) gives p_k(E₁₀) ∈ ℕ[t] for all k ≥ 1. (2) det(xI − A₉) = det(xI − A₇*)·(x² − t) = x³P₁₀(x)(x⁴ − t²), checked independently in W4; since [t²]p₄(E₁₀) = 0 ≥ 0, WMSv Theorem 3 with d = 4, w = t² gives p_k(E₁₀) ∈ ℕ[t] for all k ≥ 1 without using signed factors. In either route, c₂ = 2 + t + 3t² ∈ ℕ[t], so WMS Theorem 6 makes F_{E₁₀} weight-multiplicative. (3) By Newton's identities, tr((A₇*)^k) = p_k(E₁₀) + 2(−t)^{k/2}[2 | k]. For 4 | k, the two rotations of C_{2,1}^{k/2} contribute 2t^{k/2} to (A₇*)^k_{1,1} + (A₇*)^k_{5,5} (checked for k ≤ 40 in W4), so subtracting them leaves a non-negative sum of closed walks. ∎

With survivor #1 proved in WMSv Corollary 4 and survivor #10 proved here, every polynomial in the two-root census of WMS §7 is now settled. Both survivors are weight-multiplicative and both have explicit removable-cycle certificates over ℕ[t] (4 × 4 for #1; 7 × 7 for #10 on the signed target and 9 × 9 on the unsigned target).

## 4. Open

- **Minimality gap of 1 vertex (unknown).** By Corollaries 2.1–2.2 and Theorem 3 / Corollary 4, the minimum matrix size n over ℕ[t] satisfies 6 ≤ n_min(P₁₀(x)(x² + t)) ≤ 7 and 8 ≤ n_min(P₁₀(x)(x⁴ − t²)) ≤ 9. Whether a 6 × 6 certificate of x²P₁₀(x)(x² + t) or a strongly connected 8 × 8 certificate of x²P₁₀(x)(x⁴ − t²) exists remains *unknown*.
- **Weighted Kim–Ormes–Roush realisation (unknown).** As noted in WM10 §4, whether non-negativity of all necklace components of 1/Q together with a Perron condition for all t > 0 implies Q(z, t) = det(I − zA) for some A over ℕ[t] remains *unknown*.
- **Signed vs unsigned removable factors (unknown).** Survivor #10 did not separate ε = −1 from ε = +1, since x² + t divides x⁴ − t² and A₉ = A₇* ⊕ C realizes the unsigned factor. Whether WM10 Theorem 1's sign ε = −1 settles any polynomial that ε = +1 does not remains *unknown*.
