# Square-root singularities of enriched trees: the stationarity of dissymmetry and its asymptotic constants

- **id:** `tree-asymptotics`
- **kind:** realisation (an executable, high-precision computation of the dominant singularity, square-root constant and coefficient asymptotics of planted, vertex-rooted and free R-enriched trees, labelled and unlabelled), with the law that explains why free trees have n^{−5/2}: the dissymmetry expression is stationary in its first power-sum argument along the solution.
- **notation:** R a species (one sort), R′ its derivative. B = X·R′(B) the planted R-enriched trees, A_R^• ≅ X·R(B), A_R^- ≅ E₂(B), A_R^→ ≅ B², and A_R = X·R(B) + E₂(B) − B² the free R-enriched trees, all from [dissymmetry-trees](../laws/dissymmetry-trees.md) §5. Power sums p_k; Z_F(p₁, p₂, …) the cycle index; for a series w, the type series of F∘W is Z_F(w(x), w(x²), …) ([polya-sampling](polya-sampling.md) §1). Labelled series are exponential and are Z_F(x, 0, 0, …). G(x, w) = x·Z_{R′}(w, B̃(x²), B̃(x³), …) (unlabelled) or x·R′(w) (labelled), so that B = G(x, B). The *characteristic point* (ρ, β): G(ρ, β) = β, G_w(ρ, β) = 1. Z = 1 − x/ρ. γ = √(2ρG_x/G_ww), κ = ρ·G_x, all at (ρ, β).
- **standing:** mixed, marked on each assertion. Theorem 1 and Propositions 3–4 independently proved here. Theorem 2: the singular-expansion algebra is proved here; the existence of the square-root expansion and the transfer to coefficients are source-stated in supplementary literature (Flajolet–Sedgewick, below), cited, not re-proved. All constants are computational evidence. No second reader.
- **statement:** (1) For every R, ∂Ψ_R/∂b₁ = x·Z_{R′} − b₁ where Ψ_R(x; b) = x·Z_R(b) + (b₁² + b₂)/2 − b₁² is the dissymmetry expression, so the free series ã_R = Ψ_R(x; B̃(x), B̃(x²), …) is *stationary* in b₁ along the solution (§1). (2) Hence wherever B has a square-root singularity β − γZ^{1/2} + …, the Z^{1/2} term cancels in A_R, which is analytic + (2/3)κγ Z^{3/2} + O(Z²); in the aperiodic smooth implicit-function schema B̃_n ~ γ/(2√π)·ρ^{−n}n^{−3/2}, (A_R^•)~_n ~ βγ/(2√π)·ρ^{−n}n^{−3/2} and ã_n ~ κγ/(2√π)·ρ^{−n}n^{−5/2} (§2). (3) A free type of order n has on average about (β/κ)·n distinct vertex-rooted types; labelled, κ = β exactly; rooted trees κ = 1.21600456…, so about 0.8224·n (§3). (4) When Z_{R′} involves p₁ only (R′ = L, L²) the labelled and unlabelled constants coincide (§4). (5) An executable computation of ρ, β, γ, κ at 60 digits from exact coefficients, with rigorous truncation bounds, reproduces Otter's constants to 25 digits and agrees with exact counts to n = 2000 for seven enrichments, labelled and unlabelled (§§5–6), and delimits the periodic and linear boundaries (§7).
- **hypotheses:** species of finite structures; R[∅] may be non-empty; B = X·R′(B) has B[∅] = ∅. Theorem 1: none beyond the formula of dissymmetry-trees §5. Theorem 2: G in the smooth implicit-function schema (FS Def. VII.4: G analytic in |x| < r₀, |w| < s₀ with nonnegative coefficients, nonlinear in w, and the characteristic point inside that polydisc) and B̃ aperiodic; for the unlabelled series G is analytic in x for |x| < ρ^{1/2} because B̃(x^k), k ≥ 2, are, and ρ < 1.
- **sources:** `bll-1998` §3.4 (Elements of Asymptotic Analysis, pp. 247–276) by title and the preface's description (p. xvi: dominant singularities, Hayman, Meir–Moon for y = x·R(y), Bender for y = H(x, y)) through [bll1998-contents-map](bll1998-contents-map.md); the body is not freely available, so what §3.4 states, proves or tabulates is *unknown*, and nothing here is compared with it. `bll-2013` Prop. 2.25 (p. 44: Z_{F′} = ∂Z_F/∂x₁) through [derivative-calculus](../laws/derivative-calculus.md). Supplementary literature, not yet in sources/registry.tsv (see the investigation log for the pin): P. Flajolet and R. Sedgewick, *Analytic Combinatorics*, Cambridge University Press 2009, author-hosted e-version dated 26 June 2009, SHA-256 f7bc98dfbfbc99716e19a0a0aa6f1750fb62acbf50b58d65731aabf161dccace, cited as **FS**: Def. VII.4 and Thm VII.3 (p. 468: square-root singularity and n^{−3/2} for the smooth implicit-function schema, aperiodic), Lemma VII.3 (p. 469: the solution near (ρ, β) is algebraic in Z^{1/2}), Thm VI.4 (p. 393) and Thm VI.5 (p. 398: transfer from one or several singularities), Notes VII.21–22 (p. 477: Otter's and binary trees' constants to 25 digits), (56)–(59) (p. 481: Otter's formula and the unrooted estimate). FS records the cancellation for R = E (p. 481); the general statement, its stationarity proof and the constants for other R are not attributed to it, and their priority is *unknown*.
- **dependencies:** [dissymmetry-trees](../laws/dissymmetry-trees.md) §§3, 5 (the formula for A_R, the recorded counts used as oracle); [polya-sampling](polya-sampling.md) §§1–2 (Pólya operators; polya.py counts as an independent oracle); [derivative-calculus](../laws/derivative-calculus.md) (Z_{F′} = ∂Z_F/∂x₁); [type-generation](type-generation.md) (labelled counts as an oracle). Code: [trees.py](../../research/computational-realisation/tree-asymptotics/trees.py); checks: [witness.py](../../research/computational-realisation/tree-asymptotics/witness.py), transcript [witness-output.txt](../../research/computational-realisation/tree-asymptotics/witness-output.txt); frozen rule and attempt in [log.md](../../research/computational-realisation/tree-asymptotics/log.md); [findings.tsv](../../research/computational-realisation/tree-asymptotics/findings.tsv).

## 1. Stationarity of the dissymmetry expression

**Theorem 1.** *Independently proved.* Let Ψ_R(x; b₁, b₂, …) = x·Z_R(b₁, b₂, …) + (b₁² + b₂)/2 − b₁². Then
- ã_R(x) = Ψ_R(x; B̃(x), B̃(x²), …) and ∂Ψ_R/∂b₁ = x·Z_{R′}(b) − b₁, which is 0 at b_k = B̃(x^k);
- labelled: a_R(x) = ψ(x, B(x)) with ψ(x, b) = x·R(b) − b²/2, ∂ψ/∂b = x·R′(b) − b = 0 at b = B(x); hence a_R′(x) = ∂ψ/∂x = R(B(x)).

*Proof.* The type series of X·R(B), E₂(B), B·B are x·Z_R(B̃(x), …), (B̃(x)² + B̃(x²))/2 and B̃(x)² (Pólya operators, polya-sampling §1, with Z_{E₂} = (p₁² + p₂)/2), which gives the first formula from dissymmetry-trees §5. Since Z_{R′} = ∂Z_R/∂p₁ (`bll-2013` Prop. 2.25, p. 44), ∂Ψ_R/∂b₁ = x·Z_{R′}(b) + b₁ − 2b₁, and x·Z_{R′}(B̃(x), B̃(x²), …) = B̃ is the type-series form of B = X·R′(B). Labelled series set every p_k, k ≥ 2, to 0. The last claim is the chain rule with the stationary partial dropped. ∎

*Reading.* The b₁-direction is the one in which the planted trees B are free to vary at fixed x: a variation of B changes the vertex-rooted, edge-rooted and arc-rooted counts in exactly compensating amounts at first order. Labelled, a′ = R(B) is the series form of A_R^• = X·R(B) with pointing = x d/dx, so the theorem is no news there; for types, where pointing is not x d/dx ([introduction-survey](../laws/introduction-survey.md)), x·ã′ = x·∂_xΨ_R is all that survives, and that partial involves only the analytic power sums B̃(x^k), k ≥ 2, and the explicit x. Nothing in the proof uses the centre of a tree; the stationarity is a property of the dissymmetry *formula*, so any species whose series is Ψ_R(x; B, …) with B solving ∂Ψ/∂b₁ = 0 inherits §2.

## 2. The cancellation and the coefficient asymptotics

**Theorem 2.** Suppose B near ρ has the form B = β + c₁Z^{1/2} + c₂Z + c₃Z^{3/2} + O(Z²) with c₁ = −γ (*source-stated*: FS Thm VII.3, Lemma VII.3, pp. 468–469, in the smooth implicit-function schema). Then (*independently proved*):
- (a) c₁² = 2ρG_x/G_ww, i.e. γ as in the notation;
- (b) X·R(B) = analytic + β·c₁Z^{1/2} + O(Z);
- (c) A_R = analytic + d₃Z^{3/2} + O(Z²) with d₃ = (2/3)·ρG_x·γ = (2/3)κγ: the Z^{1/2} term cancels and c₂ is not needed.

If moreover B̃ is aperiodic, singularity analysis (*source-stated*: FS Thm VI.4, p. 393, with Γ(−1/2) = −2√π, Γ(−3/2) = 4√π/3) gives
B̃_n ~ γ/(2√π)·ρ^{−n}n^{−3/2},  (A_R^•)~_n ~ βγ/(2√π)·ρ^{−n}n^{−3/2},  ã_n ~ κγ/(2√π)·ρ^{−n}n^{−5/2},
each with relative error O(1/n); labelled, the same with b_n/n!, a_n/n! and κ = β.

*Proof.* (a) Put F = G − w, so F_w = 0 and F = 0 at (ρ, β), x − ρ = −ρZ. Substituting B − β = c₁s + c₂s² + …, s = Z^{1/2}, into F(x, B) = 0, the order s² gives −ρF_x + ½F_ww c₁² = 0. (b) X·R(B) is Θ(x, B, B̃(x²), …) with ∂Θ/∂b₁ = x·Z_{R′} = G, equal to β at the characteristic point, so its s-coefficient is βc₁. (c) Expand Ψ in b₁ about β with x and b_k (k ≥ 2) fixed: Ψ(x, B) = Ψ(x, β) + Σ_j ∂^jΨ/∂b₁^j (x, β)·(B − β)^j/j!. By Theorem 1, ∂Ψ/∂b₁ = F(x, b₁), so ∂Ψ/∂b₁(x, β) = F(x, β) = −ρG_x Z + O(Z²); ∂²Ψ/∂b₁²(x, β) = G_w(x, β) − 1 = O(Z); ∂³Ψ/∂b₁³ = G_ww. Ψ(x, β) is analytic in x. The terms of order Z^{3/2} are therefore −ρG_x·c₁ (from j = 1) and G_ww·c₁³/6 (from j = 3); the j = 2 term is O(Z)·O(Z) = O(Z²). With c₁² = 2ρG_x/G_ww the sum is −ρG_xc₁ + ρG_xc₁/3 = −(2/3)ρG_xc₁ = (2/3)κγ. No term of order Z^{1/2} occurs because ∂Ψ/∂b₁ vanishes at x = ρ. The transfer: [xⁿ]Z^{α} ~ ρ^{−n}n^{−α−1}/Γ(−α), applied to α = 1/2 and 3/2. ∎

For R = E this is Otter's cancellation, which FS p. 481 states for H − H²/2; the point here is that it is forced for every enrichment by Theorem 1, and that its constant needs only ρ, G_x and γ.

## 3. The number of rootings

**Proposition 3.** *Independently proved from Theorem 2 (so conditional on its source-stated part).* Under Theorem 2's hypotheses, (A_R^•)~_n/ã_n ~ (β/κ)·n and B̃_n/ã_n ~ n/κ. Labelled, κ = β and a_n^• = n·a_n exactly (G = xR′(w) gives ρG_x = ρR′(β) = β). For types, differentiating G = x·Z_{R′}(w, B̃(x²), …) and using x·Z_{R′} = β at the characteristic point, κ − β = Σ_{k≥2} k·ρ^{k+1}·(∂Z_{R′}/∂p_k)·B̃′(ρ^k) ≥ 0, the contribution of the power sums p_k, k ≥ 2, i.e. of symmetric trees: the average number of distinct vertex-rootings of a free type is n·β/κ, a fraction β/κ < 1 of the vertices whenever Z_{R′} involves some p_k with k ≥ 2.

For trees (R = E): β = 1, κ = 1.216004561824048922…, so an unlabelled free tree of order n has about 0.822365·n distinct rooted versions; FS p. 481 says "about 0.8n". FS's table (56) of H_n/I_n (n = 10, …, 60) agrees with the exact counts here when read as truncated to two decimals (witness C3).

## 4. When labelled and unlabelled constants coincide

**Proposition 4.** *Independently proved.* If Z_{R′} is a function of p₁ alone (R′ = L or L², i.e. R = 1 + C plane trees and R = L), then G is the same function x·Z_{R′}(w) in the labelled and unlabelled cases, so ρ, β, γ, κ coincide, and B̃ equals the labelled exponential series. The free series differ (Z_R involves p_k for R = 1 + C), but only through terms analytic in |x| < ρ^{1/2}, so the leading asymptotics coincide. Plane trees: ρ = 1/4, β = 1/2, γ = 1/2, κ = 1/2; L-enriched trees: ρ = 4/27, β = 1/3, κ = 1/3.

## 5. The realisation

**Contract.** Input: an enrichment R from the zoo {E, E_{≤3}, E_{≤4}, 1 + C, L, X + E₃, X + E₂} (extending the zoo needs Z_R, Z_{R′} as jet functions and a recurrence row). Output: exact integer type series (and Decimal or exact rational exponential series) of B, X·R(B), E₂(B), B·B and A_R to any order N; ρ, β, G_x, G_ww, γ, κ and the three asymptotic constants at 60 significant digits; the two Newton residuals; and two truncation bounds.

**Method.** (i) b_{n+1} = [xⁿ]Z_{R′}(B̃(x), B̃(x²), …) needs b₁, …, b_n only; running arrays for p₁², p₁³, p₁p₂, 1/(1 − p₁) and Otter's recurrence n·e_n = Σ_m (Σ_{d|m} d b_d) e_{n−m} for E give O(N²) big-integer operations. (ii) The characteristic system is solved by Newton's method in (x, w) on order-3 bivariate jets (truncated Taylor arithmetic closed under +, ×, exp, 1/(1 − u), log 1/(1 − u)), so G and all its partials up to order 3 come from one evaluation; B̃(x^k) for k ≥ 2 is summed from the exact coefficients. (iii) Constants by §2.

**Rigorous truncations.** Since B̃ has nonnegative coefficients and B̃(ρ) = β, b_nρⁿ ≤ β for every n, so Σ_{n>N} n³ b_n y^n ≤ β Σ_{n>N} n³ρ^n for y ≤ ρ² (bounds the jets of B̃(x^k), k ≥ 2), and for R′ = E the omitted power sums k > K contribute at most β ρ^{K−1}/(1 − ρ). At N = 400, K = 260 both are below 10⁻⁶⁰ for every R (witness C3). Newton converges in at most 6 steps to residuals below 10⁻⁵⁰; rooted-tree constants are stable to 38 digits between (60 digits, N = 400, K = 260) and (90, 700, 320).

**Cost (observation, one machine).** Exact type series to order 2000: about 1–11 s per enrichment; one characteristic solve, unlabelled: about 10 s; the whole witness 168 s.

## 6. Constants and agreement

Computed values (truncated; full digits in the transcript). FS columns: printed values on p. 477 (25 digits) or p. 481 (10 digits).

| R | case | ρ | β | γ | κ | constant of b_n | constant of a_n |
|---|---|---|---|---|---|---|---|
| E (trees) | types | 0.3383218568992076951961126 | 1 | 1.5594900203746408855422074 | 1.2160045618240489 | 0.4399240125710253 | 0.5349496061423070 |
| E | labelled | e^{−1} | 1 | √2 | 1 | (2π)^{−1/2} | (2π)^{−1/2} |
| E_{≤3} (degree ≤ 3) | types | 0.4026975036714412909690 | 1.4832535361726369 | 2.8061602222420539 | 1.5855278323755767 | 0.7916031835775118 | 1.2551088797592580 |
| E_{≤3} | labelled | √2 − 1 | √2 | 2.6131259297527531 | √2 | 0.7371492150325245 | 1.0424864173916772 |
| E_{≤4} (degree ≤ 4) | types | 0.3551817423143773929 | 1.1174207009536310 | 1.8358222893885013 | 1.2673281140448849 | 0.5178759064588935 | 0.6563186958418347 |
| E_{≤4} | labelled | 0.3758940520780635252 | 1.0786168885087586 | 1.6616083010483537 | 1.0786168885087586 | 0.4687310476939827 | 0.5055812242111342 |
| 1 + C (plane) | both | 1/4 | 1/2 | 1/2 | 1/2 | 0.1410473958869390 | 0.0705236979434695 |
| L | both | 4/27 | 1/3 | 0.3849001794597505 | 1/3 | 0.1085783359784266 | 0.0361927786594755 |
| X + E₃ (degrees 1, 3; period 2) | types | 0.6345845126312501577 | 1.5758342349919413 | 2.5183548855358545 | 2.0123028135426757 | 2 × 0.7104147970479655 | 2 × 1.4295696948819700 |
| X + E₃ | labelled | 1/√2 | √2 | 2 | √2 | 2 × 0.5641895835477562 | 2 × 0.7978845608028653 |

(The "constant of b_n" is γ/(2√π); of a_n, κγ/(2√π), each multiplying ρ^{−n}n^{−3/2}, resp. ρ^{−n}n^{−5/2}.) The rooted-tree row agrees with FS p. 477 in ρ (25 decimals) and 1/ρ (24), and in γ to 23 decimals; FS's 24th decimal of γ_H (…542206) is 1.4 units below the value here (…5422073959), which is stable to 38 digits. The free-tree constant agrees with FS (58) to its 10 printed digits. The E_{≤3} row reproduces FS's binary-tree constants of Note VII.22 through W = X·(1 + B_{E≤3}) for W = X + E₂(W) (equal as series to order 120, observed, not proved): ρ_W = ρ, γ_W = ργ.

**Agreement with exact counts (witness C4, C5).** For all 30 aperiodic series (five R, labelled and unlabelled, B, A^•, A) the ratio q_n of the exact coefficient to the prediction satisfies |q_n − 1| ≤ 1.3·10⁻³ at n = 2000, decreasing in n, with n(q_n − 1) settling (e.g. trees, types: 0.1007 for B, 0.9096 for A; labelled trees −1/12, as Stirling's formula predicts); polynomial (Neville) extrapolation in 1/n over n = 250, 500, 1000, 2000 lands within 10⁻⁹ of 1 everywhere (within 10⁻¹⁵ for labelled trees). The periodic X + E₃ rows, with the factor 2, extrapolate within 3·10⁻⁸.

## 7. Boundaries

- **Periodic.** R = X + E₃ (every vertex of degree 1 or 3): B̃ has only odd orders, A_R only even ones (a tree with i internal vertices has 2i + 2 vertices). *Independently proved:* B̃(−x) = −B̃(x) and ã_R(−x) = ã_R(x) (each monomial of x·Z_R and of (b₁² − b₂)/2 at b_k = B̃(x^k) is even), so the singular expansion at −ρ is the reflection of that at ρ; by FS Thm VI.5 (p. 398, *source-stated*) the two contributions add on the lattice and cancel off it: factor 2 (witness C5).
- **Linear R′.** R = X + E₂ (paths): G = x(1 + w), G_w = x, so G_w = 1 forces x = 1, where G − w = 1: no characteristic point (*independently proved*). B = x/(1 − x) has a pole, b_n = 1 (types) and n! (labelled), a_n = 1 and n!/2 (n ≥ 2): no n^{−3/2}, no n^{−5/2}. Theorem 1 still holds (it is algebraic); only §2's hypothesis fails.
- **Finite radius.** R′ = L, L² have radius 1 in w, and the characteristic point lies inside (β = 1/2, 1/3). Enrichments whose characteristic system has no solution inside the polydisc of analyticity of G (the case Canfield showed Bender's 1974 statement missed, FS p. 468 footnote) are outside Theorem 2; no example from the zoo is one, and none was constructed.

## 8. Observations on the supplementary source

From the rendered e-version (FS, SHA-256 above; the print version was not compared): (58) on p. 481 prints the base of I_n as 2.9955765856…, a transposition of 2.9557652856… (FS p. 477's 1/ρ and the value here; 1/ρ = 2.9955… would contradict the constant 0.5349496061 printed in the same formula, which the computation here reproduces with 2.9557…); (59) on p. 481 prints I^• + I^{•–•} ≅ I + (I × I), where its own I^• ≅ H makes the arc-pointed term H × H (dissymmetry-trees §3); table (56) is truncated to two decimals, not rounded. These are reading observations with page locators, not claims about the print edition.

## 9. Open and unknown

- What `bll-1998` §3.4 states or tabulates: *unknown* (not freely available); whether it states Theorem 1 or Proposition 3: *unknown*.
- Second-order terms: the 1/n coefficients of q_n (observed, e.g. −1/12 for labelled trees, as Stirling's formula gives; 0.1007 for rooted tree types) are not derived; they need c₂, c₃.
- Multisort and weighted versions: Theorem 1 is algebraic and should extend to the weighted dissymmetry of dissymmetry-trees §5 and to k-sort trees; the asymptotic side then needs the multivariate schema (FS ch. IX), not examined.
- A characteristic-system-free certificate (interval arithmetic) for the constants; the bounds here make truncation rigorous but Newton's limit is not enclosed.
- Registry: FS is cited with a pin in the investigation log but has no row in sources/registry.tsv (outside this investigation's paths).
