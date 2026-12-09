# enrichment-and-transport--strided-power-certificates: investigation log (append-only)

## 2026-12-09 02:27Z — question, scope, frozen rules

**Question.** Run `20261209T021728Z-5f8543`, preference for deciding weighted multiplicative survivor #10 ($E_{10}(s) = 1 + (3 + t + t^2)s + (2 + t + 3t^2)s^2$). Can we decide survivor #10 and develop a general theory of **strided (step-$m$) positive-recurrence and $2 \times 2$ matrix certificates** for $r = 2$ weighted multiplicative species? Specifically:
1. Establish the general strided recurrence certificate (over an arbitrary commutative monoid $M$) and asymmetric strided $2 \times 2$ matrix certificate + parity-rounding criterion + direct combinatorial walk model (with no walk subtraction).
2. Decide survivor #10 unconditionally (both via the symmetric strided recurrence and via an explicit integral $2 \times 2$ walk model over $\mathbb{N}[t]$) and test uniform coverage across all ten WMS §7 census survivors.
3. Characterize the scope, obstructions, and sharpness of strided certificates:
   - root-crossing obstruction for symmetric strided certificates ($D_m = p_m^2 - 4c_2^m \in \mathbb{N}[t]$) vs asymmetric $2 \times 2$ splittings;
   - strided support-closure obstruction (ruling out strides $m = 1, 2$ for $P_{10}^{(m)}$ over $\mathbb{R}_{\ge 0}[t^{\pm 1/r}]$ of any size);
   - circle-dominance necessary condition $|\alpha(re^{i\theta})| \le \alpha(r)$ for weight-multiplicativity and analytic/asymptotic reach of strided certificates;
   - comparison with ordinary matrix certificates, real-matrix certificates, and removable-cycle certificates (and whether any $r=2$ weight-multiplicative species escapes even asymmetric strided certificates, or what happens for $P_{10}^{(m)}$ at $m = 3, 4$ and for the census of $r=2$ polynomials).

**Sources.** No new source reading. Definitions and theorems are inherited from `weighted-multiplicative-species` (WMS, pinned at `0e532e1c`, which fixes definitions against `bll-2013` SHA-256 `8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9` pp. 76–79 and 88), `weighted-multiplicative-certificates` (WMC, `0e532e1c`), `weighted-multiplicative-survivors` (WMSv, `0e532e1c`), and `weighted-multiplicative-survivor-ten` (WMS10, `0e532e1c`). `bll-1998` is not freely available and is not read; nothing is asserted about it.

**Write surface.** `library/laws/weighted-multiplicative-strided-certificates.md` and `research/enrichment-and-transport/strided-power-certificates/` only. Existing records (`weighted-multiplicative-species.md`, `weighted-multiplicative-survivors.md`, `weighted-multiplicative-survivor-ten.md`) are not owned by this hold and are left untouched to avoid colliding with concurrent peer investigations.

**Frozen accuracy rule.**
- Every assertion in the library record carries explicit standing (`independently proved`, `exact finite identity`, `computational evidence`, `conjecture`, `unknown`).
- A proof claim requires a complete self-contained mathematical proof written in the record.
- Every finite polynomial/matrix identity relied upon by a corollary (survivor #10, all ten census survivors, separation witnesses) is verified in exact integer arithmetic by `witness.py`.
- Exploratory computations (e.g. testing wider censuses or asymptotic behavior) are labelled exploratory and never presented as proofs of general statements.

**Frozen witness rule.**
- `research/enrichment-and-transport/strided-power-certificates/witness.py`: pure Python standard library, exact integer/rational polynomial arithmetic, self-contained, fast (< 30 s).
- Must verify all finite identities relied upon by the theorems/corollaries, cross-check `p_k` against the strided recurrence and `tr(W_s A^q)` through high $k$, verify the combinatorial walk model enumeration on small sets, and include at least 4 named negative controls / mutations that are each detected before reporting pass.

**Budget.** Single session, within the 2.5 h lease (until 2026-12-09T04:55Z), one PR.

## 2026-12-09 02:35Z — derivations, computations, and frozen verdict

### 1. Strided positive-recurrence certificate (Theorem 1) and survivor #10

Testing $D_m = p_m^2 - 4c_2^m$ for survivor #10 ($c_1 = 3 + t + t^2$, $c_2 = 2 + t + 3t^2$):
- $m = 1$: $[t^2]D_1 = -5$ (negative).
- $m = 2$: $[t^2]D_2 = -26$, $[t^4]D_2 = -9$ (negative).
- $m = 3$: $[t^2]D_3 = -24$, $[t^3]D_3 = -22$, $[t^4]D_3 = -30$ (negative).
- $m = 4$: $[t^3]D_4 = -64$ (negative).
- $m = 5$: $D_5 \in \mathbb{N}[t]$ (all 21 coefficients strictly positive, minimum $1$ at $t^{20}$), and $D_m \in \mathbb{N}[t]$ for every $m = 5, \dots, 19$.
Checking $b_{5,s} = 2p_{s+5} - p_5 p_s$: negative for $s = 1, 2, 3$, and in $\mathbb{N}[t]$ for $s = 4, 5, 6, 7, 8$ (minimum coefficient $1$ in each). Together with $p_1, \dots, p_8 \in \mathbb{N}[t]$ and $c_2 \in \mathbb{N}[t]$, Theorem 1 proves $p_k(E_{10}) \in \mathbb{N}[t]$ for all $k \ge 1$, so **$F_{E_{10}}$ is weight-multiplicative**.

### 2. Asymmetric strided $2 \times 2$ certificates, parity rounding, walk model, and #10's exact stride profile

Parity rounding ($a = \lfloor p_m/2 \rfloor$, $d = \lceil p_m/2 \rceil$, $\epsilon_k = p_k \bmod 2$) gives the exact identities $4(ad - c_2^m) = D_m - \epsilon_m^2$ and $2(W_s)_{21} = b_{m,s} - \epsilon_m \epsilon_s$ (Theorem 2(b)). All ten WMS §7 census survivors pass both Theorem 1 and integral Theorem 2(b) at the exact same minimal symmetric stride $(m^*, k_0^*)$: #1 $(3,2)$, #2 $(2,2)$, #3 $(2,2)$, #4 $(7,4)$, #5 $(2,0)$, #6 $(2,0)$, #7 $(2,2)$, #8 $(3,2)$, #9 $(3,0)$, #10 $(5,4)$.

For survivor #10, exact stride obstructions and minimal $2 \times 2$ stride:
- $m = 1, 2$: no matrix certificate of any size over $\mathbb{R}_{\ge 0}[t^{\pm 1/r}]$ (WMSv Theorem 1 applied to $P_{10}^{(1)}$ and $P_{10}^{(2)}$: $[t]p_2 = 4 > 0$ while $[t^2]p_4 = 0$).
- $m = 3$: no $2 \times 2$ matrix certificate over $\mathbb{R}_{\ge 0}[t]$ ($[t^2]p_3 = 0 \implies [t^2](ad) = a_1 d_1 \le (12/2)^2 = 36 < 42 = [t^2]c_2^3$). Necklaces of $P_{10}^{(3)}$ are non-negative for $d \le 10$; whether a $\ge 3 \times 3$ certificate exists for $P_{10}^{(3)}$ is left unknown.
- $m = 4$: asymmetric integral $2 \times 2$ certificate $A_4, W_3, W_4 = A_4, W_5, W_6 \in M_2(\mathbb{N}[t])$ found by local coordinate search and verified exactly in `witness.py` (W2). Its direct 2-vertex walk model (Theorem 2(c)) enumerates $F_{E_{10}}[n]$ for $n \le 8$ with zero walk subtraction, matching $c_1^n$ and every $\binom{n}{a}\varphi_{E_{10}}(m_{(a,b)})$ (W3).

Parity slack $D_m - \epsilon_m^2 \in \mathbb{N}[t]$ is not redundant with $D_m \in \mathbb{N}[t]$: $E = 1 + (1+t+t^2+t^3)s + t^3s^2$ passes Theorem 1 at $m=1, k_0=0$, yet parity rounding gives $ad - c_2 = -t^3$ (M4).

### 3. Full WMS §7 census, local obstructions, three-way separation, and Perron–Frobenius obstruction

Running exact checks across all 3,969 pairs of WMS §7 ($c_1, c_2 \neq 0$, $\deg \le 2$, coeffs $\le 3$): 895 pass $p_1, \dots, p_{40} \in \mathbb{N}[t]$; 860 pass symmetric Theorem 1 with $m \le 7$; all 35 remaining pairs have $m = 1$ integral $2 \times 2$ certificates AND are provably obstructed from symmetric Theorem 1 for every $m \ge 1$ by Proposition 5 (23 positive-root crossing only, 10 $t=0$ boundary-slope only, 2 both, 0 unexplained).

Three-way separation witness: $E_{\mathrm{sep}} = 1 + (3 + t + 2t^2 + t^3)s + (2 + 2t + 3t^4)s^2$ fails support closure ($[t^2]p_1 = 2, [t^4]p_2 = 0$, $[t^4]a_2 = -1$, so no real matrix of any size), fails Theorem 1 for every $m \ge 1$ ($[t]D_m = -2m(2^m - 1) < 0$), and has an asymmetric integral $2 \times 2$ certificate at $m = 2, k_0 = 0$ ($W_0 = I$, explicit $A$ and $W_1$ verified in W5).

Perron–Frobenius root-crossing obstruction (Theorem 6 & Proposition 7): $E_{\mathrm{irr}} = 1 + (4+4t)s + (2+12t+2t^2)s^2$ has $\Delta(t) = 8(t-1)^2$, real weighted alphabet $\alpha, \beta = (2 \mp \sqrt{2}) + (2 \pm \sqrt{2})t \in \mathbb{R}_{>0}[t]$, and **every** necklace component $a_n(E_{\mathrm{irr}}) \in \mathbb{N}[t]$ for all $n \ge 1$ (proved unconditionally by word-counting and Möbius inversion), yet has **no** matrix certificate of any size over $\mathbb{Q}_{\ge 0}[t]$ at any stride $m \ge 1$ and **no** monomial removable-cycle certificate of WMSv Theorem 3 or WMS10 Theorem 1's kind (refuting WMSv §5 Open item #2 and showing the simple Perron hypothesis at every $t > 0$ is essential in any weighted Kim–Ormes–Roush converse).

### Frozen verdict

All assertions in `library/laws/weighted-multiplicative-strided-certificates.md` are independently proved (Theorems 1, 2, 6; Propositions 4, 5, 7) or proved modulo exact finite polynomial/matrix identities (Corollary 3). Survivor #10 is **proved weight-multiplicative**, closing the WMS §7 census completely.

**Witness.** `python3 witness.py`: 4,981 checks, 0 failures, 5 named mutations (M1–M5) detected, ~3.6 s (`witness-output.txt`). No second reader yet.

## 2026-12-09 02:50Z — concurrent same-swarm merges reconciled (#157, #159, #160)

While PR #158 (head `1d8dc3c`, opened 02:37Z) awaited CI (`build` passed in 4m14s; `suites (swarm, 0, 2)` completed all steps with `conclusion: success` at 02:38Z while GitHub left its UI status `in_progress`), three concurrent same-swarm PRs merged on `origin/master`:
- `#157` (`2f4294d`, `weighted-multiplicative-shifted-removable-factors.md`),
- `#159` (`bc3c076`, `weighted-multiplicative-survivor-ten-positivity.md`),
- `#160` (`275d02d`, `weighted-multiplicative-power-decimation.md`).

All three independently settled survivor #10; in particular `#160` independently proved the symmetric/asymmetric strided recurrence (its Theorem 2), survivor #10 at `m = 5` and `m = 4` (its Corollary 4), and the Perron–Frobenius repeated-root obstruction over `ℝ_{≥0}[t]` when `Δ` is non-square in `ℝ[t]` (its Theorem 8).

Reconciled by citation in the record header and delta, recording the independent agreement and distinguishing what is unique here: (i) the trace-boundary `tr(W_s A^q)` and parity-rounding formulation (`4(ad - c_2^m) = D_m - ε_m^2`, `2(W_s)_{21} = b_{m,s} - ε_m ε_s`, boundary witness M4); (ii) the complete exact classification of all 895 weight-multiplicative pairs of the WMS §7 census (860 symmetric `m ≤ 7`, 35 asymmetric `m = 1`: 23 root-crossing only, 10 `t = 0` slope-0 only, 2 both, 0 unexplained); (iii) necessary spectral conditions including circle dominance (Proposition 4); (iv) the strictly stronger three-way separation witness `E_sep` (no real matrix of any size, no symmetric strided certificate, integral `2 × 2` at `m = 2, k_0 = 0`); and (v) the extended `ℚ_{≥0}[t]` and monomial removable-cycle Perron–Frobenius obstruction (Theorem 6(b)) together with the unconditional witness `E_irr` (proved weight-multiplicative, proved `a_n ∈ ℕ[t]` for all `n ≥ 1`, unconditionally refuting WMSv §5 Open #2).
