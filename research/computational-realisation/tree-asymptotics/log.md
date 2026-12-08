# tree-asymptotics: square-root singularities of enriched trees and the dissymmetry cancellation

Investigation `computational-realisation--tree-asymptotics`, mechanism `square-root-singularity-tree-species`. Append-only.

## Frozen before substantive work (2026-12-08, 14:00Z)

**Question.** `bll-1998` §3.4 (Elements of Asymptotic Analysis, pp. 247–276) has no record ([bll1998-contents-map](../../../library/realisations/bll1998-contents-map.md), row §3.4 and the preface row "asymptotics: … Meir–Moon for y = x·R(y) …"); the body is not freely available, so the 1998 text cannot be read. Within that topic and from the library's own constructions: for R-enriched trees ([dissymmetry-trees](../../../library/laws/dissymmetry-trees.md) §5: planted B = X·R′(B), free A_R = X·R(B) + E₂(B) − B²), what is the dominant singularity, the square-root constant and the coefficient asymptotics of B, A_R^• and A_R, labelled and unlabelled; why do free trees have n^{−5/2} where rooted ones have n^{−3/2}; and what fails at the boundaries (periodic R′, linear R′)?

**Hypotheses to test (each needs a written proof in the record or an external located theorem).**
- H1 (stationarity). Writing Ψ_R(x; b₁, b₂, …) = x·Z_R(b₁, b₂, …) + (b₁² + b₂)/2 − b₁², one has ∂Ψ_R/∂b₁ = x·Z_{R′}(b) − b₁, which vanishes identically when b_k = B̃(x^k). Labelled: ∂_b[x R(b) − b²/2] = x R′(b) − b = 0 on b = B(x).
- H2 (asymptotics). If G(x, w) = x·Z_{R′}(w, B̃(x²), B̃(x³), …) is in the smooth implicit-function schema with characteristic point (ρ, β) and B̃ aperiodic, then B̃_n ~ γ/(2√π)·ρ^{−n} n^{−3/2} with γ = √(2ρG_x/G_ww), ã^•_n ~ β·(same) and ã_n ~ κγ/(2√π)·ρ^{−n} n^{−5/2} with κ = ρ·G_x(ρ, β); labelled κ = β. The coefficient transfer is external: Flajolet–Sedgewick, *Analytic Combinatorics* (see Sources), Thm VII.3 and Thm VI.4; the singular-expansion algebra is to be proved here.
- H3 (boundaries). Periodic B̃ (R = X + E₃, only odd orders): asymptotics on the lattice with a factor 2; linear R′ (R = X + E₂, paths): no characteristic point, polar singularity, no n^{−3/2}.

**Sources.** `bll-2013` and `bll-1998` only through the records drawn on (dissymmetry-trees §5; polya-sampling §§1–2; the contents map for the §3.4 gap and the preface p. xvi description). Supplementary: P. Flajolet and R. Sedgewick, *Analytic Combinatorics*, Cambridge University Press 2009, author-hosted e-version dated 26 June 2009 ("essentially identical to the print version"), https://algo.inria.fr/flajolet/Publications/book.pdf, 12 141 468 bytes, SHA-256 f7bc98dfbfbc99716e19a0a0aa6f1750fb62acbf50b58d65731aabf161dccace, fetched 2026-12-08; read in extracted text (pdftotext); printed pages from running heads. Used for: Def. VII.4 and Thm VII.3 (p. 468), Lemma VII.3 (p. 469), Thm VI.4 (p. 393), Otter's formula (57) and the unrooted-tree estimate (58) with printed constants (p. 481). This investigation's claim could not take `sources/registry.tsv` (outside the programme's roots); a registry row is a handoff. No exposition transcribed.

**Frozen accuracy and completeness rule.** Zoo: R ∈ {E, E_{≤3}, E_{≤4}, 1 + C, L} (aperiodic, square-root), R = X + E₃ (periodic) and R = X + E₂ (linear).
- (C1) exact series: this investigation's direct recurrences for B̃, the type series of X·R(B), E₂(B), B·B and hence ã equal polya-sampling's polya.py counts (loaded unchanged, the species built in type-generation's typegen) to n = 30 for every R, and the dissymmetry-trees §5 recorded values n ≤ 12 where recorded; labelled series equal the polya-free direct EGF recurrences of the record's formula.
- (C2) stationarity: ∂_{b₁}Ψ_R along the solution vanishes as an exact power series to order 300 (unlabelled, integers) and 120 (labelled, rationals) for all seven R.
- (C3) characteristic system: solved at 60 significant digits (Decimal), residuals < 10^{−50}, tails of B̃(x^k), k ≥ 2, bounded rigorously by b_n ρ^n ≤ β; for R = E the printed constants of FS p. 481 agree to every printed digit.
- (C4) agreement: for each aperiodic square-root R, labelled and unlabelled, q_n = exact/predicted for B, A^•, A at n ∈ {250, 500, 1000, 2000}: |q_n − 1| decreasing in n, and n|q_n − 1| changes by less than 5% from n = 1000 to 2000 (consistent with 1 + O(1/n)); Richardson extrapolation of q_n reaches |q − 1| < 10^{−6}.
- (C5) boundaries as stated in H3, checked on exact coefficients to n = 2000.
- (C6) at least five deliberately wrong rules, each caught by C2–C5.
Finite checks are evidence; the proofs establish (except the external transfer theorem, which is cited, not re-proved). A failure is recorded, not retried unchanged.

**Budget.** About 3 hours of session time; witness under 5 minutes.

## Attempts

### Attempt 1 (2026-12-08): direct recurrences, jets at the characteristic point, Neville extrapolation

`trees.py`: exact type series of B̃ = x·Z_{R′}(B̃(x), B̃(x²), …) by order-by-order recurrences (b_{n+1} = [xⁿ]Z_{R′}, running arrays for the power-sum monomials; Otter's recurrence for R′ = E), and the labelled exponential series by the same code with every p_k, k ≥ 2, set to 0 (F(x) = Z_F(x, 0, 0, …)), as Decimals or, for C2, Fractions. The free series by the dissymmetry formula of dissymmetry-trees §5. The characteristic system G = w, G_w = 1 by Newton on order-3 bivariate jets (truncated Taylor arithmetic with exp, 1/(1−u) and log 1/(1−u)), B̃(x^k) for k ≥ 2 summed from the exact coefficients.

- First runs: every R of the zoo, labelled and unlabelled, gave ρ, β with residuals below 10⁻⁷⁹ in at most 6 Newton steps. Rooted trees: ρ = 0.338321856899207695196112625717…, γ = 1.559490020374640885542207395894885414…, stable to 38 digits between (60 digits, N = 400, K = 260) and (90, 700, 320).
- Reading FS for oracles found 25-digit values for Otter's ρ, 1/ρ, γ_H and for binary trees in Notes VII.21–22 (p. 477), better than the 10-digit (58) on p. 481 named in the freeze; both used. FS p. 477's γ_H = …542206 differs from the value here (…5422073959) by 1.4 units in its 24th decimal (FS states an accuracy "a little better than 10^{−m/2}"; no claim beyond the observation). FS p. 481 (58) prints the base as 2.9955765856…, image-checked on the rendered page; FS p. 477 and the value here give 2.9557652856…: a transposition misprint in (58). FS p. 481 (59) prints I^• + I^{•–•} ≅ I + (I × I) where its own I^• ≅ H requires H × H (the arc-pointed trees, dissymmetry-trees §3): a second misprint, read on the same rendered page. The table (56) H_n/I_n agrees with the exact counts here when its values are read as truncated (not rounded) to two decimals (23.8979 printed 23.89, 40.3952 printed 40.39, 48.6298 printed 48.62).
- The binary-tree constants of FS Note VII.22 are for W = X + E₂(W) counted by leaves; here W = X·(1 + B_{E≤3}) as series to order 120 (observed against polya.py), so ρ_W = ρ_{E≤3} and γ_W = ρ·γ_{E≤3}; both agree with FS to the printed precision.
- Witness defects found and repaired before the verdict (no frozen rule changed): the K-truncation tail bound was applied to every R, though only R′ = E uses infinitely many power sums (X + E₃'s bound 10⁻⁵² was spurious); the (56) comparison first rounded; failures inside mutation runs were printed as FAIL.

Full run (`witness-output.txt`): 615 checks executed (258 in the unmutated C1–C5 run, 7 C6 verdicts, the rest inside the seven mutation runs), 0 failures, 168 s.

Verdict under the frozen rule:
- C1 met: polya.py counts to n = 30 for B, X·R(B), E₂(B), B·B and all seven R; the recorded n ≤ 12 values of dissymmetry-trees §§3, 5; typegen labelled counts n ≤ 7; Cayley n ≤ 60.
- C2 met: ∂_{b₁}Ψ_R along the solution is the zero series (300 unlabelled, 120 labelled, exact); ∂Z_R/∂p₁ = Z_{R′} at 70 random points per R by jets; labelled a′ = R(B) exactly to order 119. (C2a is the defining equation of B once ∂Z_R/∂p₁ = Z_{R′} is known; C2b checks that derivative independently.)
- C3 met, with the FS observations above (the γ_H check is to 23 decimals; the 24th is recorded as differing).
- C4: |q_n − 1| decreasing for all 30 series; Neville extrapolation over n = 250, 500, 1000, 2000 within 10⁻⁹ of 1 everywhere (≤ 10⁻⁶ required). **The clause "n|q_n − 1| changes by less than 5% from 1000 to 2000" is missed for one series, E_{≤4} unlabelled free trees (7.4%)**: its 1/n coefficient is small (≈ 0.030) against the 1/n² term (≈ 4.8), so n(q_n − 1) = 0.0349 at 1000 and 0.0325 at 2000, exactly as c₁ + c₂/n predicts. The clause was a poor proxy; the miss is recorded, not re-run with another rule.
- C5 met: X + E₃ vanishes off the lattices (B odd, A even orders) and its ratios with the factor 2 extrapolate to 1 within 3·10⁻⁸; X + E₂ gives b_n = 1, a_n = 1 (types) and n!, n!/2 (labelled) to 2000, and no characteristic point (G_w = x).
- C6 met: seven mutations caught (half-square, planted-R, dZ-wrong, kappa-one, labelled-G, gamma-half, no-period-factor). planted-R is inert for R = E (E′ = E) and caught directly on E_{≤3}; on E_{≤4} it raises (R′ = E_{≤4} is not in the recurrence table), counted as caught.
