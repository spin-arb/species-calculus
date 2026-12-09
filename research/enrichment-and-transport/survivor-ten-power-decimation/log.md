# Investigation log: survivor-ten-power-decimation

**Claim:** `enrichment-and-transport--survivor-ten-power-decimation`
**Session:** `a3ddb42ddc8a`
**Mechanism:** `survivor-ten-power-decimation-cones`
**Base:** `0e532e1c124dd9c5faca48e205b3d71e1487af0c`

**Bounded question.** Decide whether weighted multiplicative survivor #10 ($E_{10}(s) = 1 + (3 + t + t^2)s + (2 + t + 3t^2)s^2$, $P_{10}(x) = x^2 - c_1 x + c_2$) is weight-multiplicative ($p_k(E_{10}) \in \mathbb{N}[t]$ for all $k \ge 1$) via power-decimated invariant cones and positive linear representations ($p_{mk+r}(t) = u_r^T M^k w_r$ with $M \in \mathbb{Q}_{\ge 0}[t]^{n \times n}$, $u_r, w_r \in \mathbb{Q}_{\ge 0}[t]^n$), bypassing trace support-closure and integrality. If a decimated positive realization exists, prove #10 weight-multiplicative completely and give the minimal $m$ and cone dimension; if obstructions block low-dimensional cones (e.g. $2 \times 2$ decimated matrices or general positive linear representations), prove them cleanly and identify the exact obstruction or reduced target.

**Hypotheses & sources.** No new source reading; inherits definitions and WMS Theorem 6 from `library/laws/weighted-multiplicative-species.md`, support-closure obstruction from `library/laws/weighted-multiplicative-survivors.md` (`0e532e1c`), and removable-factor reduction from `library/laws/weighted-multiplicative-survivor-ten.md` (`0e532e1c`). For $r = 2$, $F_E$ is weight-multiplicative iff $c_2 \in \mathbb{N}[t]$ and $p_k(E) \in \mathbb{N}[t]$ for all $k \ge 1$.

**Plan.**
1. Test 2D power-decimation: for $m = 2, 3, 4, \dots$, test whether the $m$-th power polynomial $P_{10}^{(m)}(x) = x^2 - p_m(t)x + c_2(t)^m$ admits a $2 \times 2$ non-negative matrix certificate over $\mathbb{Q}_{\ge 0}[t]$ (equivalently $\lambda(t) \in \mathbb{Q}_{\ge 0}[t]$ with $p_m - \lambda \ge 0$ and $\lambda(p_m - \lambda) - c_2^m \ge 0$), and whether initial cone vectors $v_{k_0, r} = (p_{mk_0+r} - \lambda p_{m(k_0-1)+r}, p_{m(k_0-1)+r})$ lie in $\mathbb{Q}_{\ge 0}[t]^2$ for all residues $r = 0, \dots, m-1$.
2. If $2 \times 2$ decimation succeeds for some $m$, optimize for the simplest exact integer/rational certificate (smallest $m$, simplest $\lambda(t)$), prove a general Power-Decimation Positivity Theorem (for arbitrary $r = 2$, and compare against trace support-closure and WMSv Theorem 3), and check whether it also settles survivor #1 and general degree-2 species!
3. If $2 \times 2$ decimation fails, analyze the obstruction (support-closure of $p_{mk}$, or coefficientwise polynomial positivity of $\lambda(p_m - \lambda) - c_2^m$), and test higher-dimensional finitely generated invariant cones $T(t)^m g_i = \sum_j M_{ji}(t) g_j$ ($n \ge 3$) and positive rational generating functions $\sum p_k z^k = F(z, t) + u^T (I - z M)^{-1} w$.

**Accuracy rule (frozen).** "Proved" only for a complete argument written in the record, backed by exact integer/rational arithmetic (no floating-point inequalities accepted as proofs). Finite checks of $p_k$ never constitute a proof of weight-multiplicativity. Exploratory searches that fail are never evidence of non-existence unless backed by an exact mathematical obstruction proof.

**Witness rule (frozen).** `witness.py`: pure Python standard library (`fractions`, exact integer polynomial arithmetic), self-contained, deterministic, with named mutations that break each theorem/certificate check and are verified to be detected.

**Budget.** Up to ~1.5 hours (lease expires 2026-12-09T04:25:07Z), leaving ample time for verification, PR integration, and clean departure.

## 02:26Z: attempt 1, canonical symmetric half-trace decimation (m = 5 settles #10!)

For any commutative ring $R$ and $p_0 = 2, p_1 = c_1, p_k = c_1 p_{k-1} - c_2 p_{k-2}$, induction on $m$ gives $p_{n+m} + c_2^m p_{n-m} = p_m p_n$ ($n \ge m \ge 0$). Putting $q_n = 2 p_{n+m} - p_m p_n$ yields the pure-integer $2 \times 2$ recurrence:
$$2 p_{n+m} = p_m p_n + q_n, \qquad 2 q_{n+m} = (p_m^2 - 4 c_2^m) p_n + p_m q_n.$$
Scanning $m = 1, \dots, 19$ on survivor #10:
- $m = 1, 2, 3, 4$: $p_m^2 - 4 c_2^m$ has negative coefficients (`-5` at $t^2$; `-26, -9` at $t^2, t^4$; `-24, -22, -30` at $t^2, t^3, t^4$; `-64` at $t^3$).
- $m = 5$: $p_5^2 - 4 c_2^5 \in \mathbb{N}[t]$ (all 21 coefficients $\ge 1$, from $961$ to $1$)!
- Checking initial $q_n = 2 p_{n+5} - p_5 p_n$: $q_0 = 0$, $q_1, q_2, q_3$ have negative terms, and $q_4, q_5, q_6, q_7, q_8 \in \mathbb{N}[t]$!
Thus $m = 5, N = 4$ gives a completely canonical, parameter-free proof that $p_k(E_{10}) \in \mathbb{N}[t]$ for all $k \ge 1$, so **survivor #10 is weight-multiplicative**!

Checking all ten census survivors (#1–#10) from WMC under the same canonical symmetric criterion: ALL TEN pass with $m_{\text{sym}} \le 7$ (#1 at $m=3$, #2,#3,#5,#6,#7 at $m=2$, #4 at $m=7$, #8,#9 at $m=3$, #10 at $m=5$), and integer floor splitting $\lambda = \lfloor p_{m_{\text{sym}}}/2 \rfloor$ also gives $\nu = \lambda(p_m - \lambda) - c_2^m \in \mathbb{N}[t]$ for all ten.

## 02:28Z: attempt 2, minimal asymmetric integer 2x2 decimation and open-walk model (m = 4 for #10, m = 2 for #1, m = 3 for #4)

Replacing $\lambda = \mu = p_m/2$ by any splitting $\lambda + \mu = p_m$ with $\lambda, \mu \in \mathbb{N}[t]$ and $\nu = \lambda\mu - c_2^m \in \mathbb{N}[t]$ gives the integer $2 \times 2$ matrix $M_m = \begin{pmatrix} \lambda & 1 \\ \nu & \mu \end{pmatrix} \in \mathbb{N}[t]^{2 \times 2}$ and open-walk recurrence $(p_{n+km}, a_{n+km})^T = M_m^k (p_n, a_n)^T$ with $a_n = p_{n+m} - \lambda p_n$.
- For survivor #10 at $m = 4$: exhaustive check over $\deg(\lambda) \le 3$ finds no integer solution; coordinate ascent + rounding finds degree-4 (`[6,18,0,13,1]`, $N = 6$) and degree-5 (`[10,15,0,2,1,9]`, $N = 3$!). The degree-5 $\lambda = 10 + 15t + 2t^3 + t^4 + 9t^5$ gives $\nu \in \mathbb{N}[t]$ (all 14 coeffs $\ge 2$) and $a_3, a_4, a_5, a_6 \in \mathbb{N}[t]$ (all coeffs $\ge 1$).
- For survivor #1 at $m = 2$: $\lambda = 1 + 4t$, $\mu = 4t^3 + t^4$, $\nu = 4t^3(1 + t)^2$, $N = 3$ gives a tiny 2-vertex open-walk model over $\mathbb{N}[t]$.
- For survivor #4 at $m = 3$: $\lambda = t + 4t^3 + 8t^4 + 5t^5$, $N = 10$ works over $\mathbb{N}[t]$.
- Exact rational GF identity and direct open-walk species enumeration $F^{M_m}[n]$ ($n \le 6$) verified for #10 ($m=4, N=3$) and #1 ($m=2, N=3$).

## 02:32Z: attempt 3, minimality obstructions, symmetric/asymmetric separation, and all-size/all-power Perron–Frobenius obstruction

- Exact minimality proved:
  - #10: $m = 1, 2$ obstructed at all sizes over $\mathbb{R}_{\ge 0}[t^{\pm 1/d}]$ by support closure ($[t]p_2 = 4, [t^2]p_4 = 0$); $m = 3$ obstructed for $2 \times 2$ over $\mathbb{R}_{\ge 0}[t]$ since $[t^2]p_3 = 0 \implies [t^2](\lambda\mu) \le 36 < 42 = [t^2]c_2^3$; $m = 4$ symmetric fails ($[t^3] = -64$). So $m = 4$ is exact minimal for $2 \times 2$ decimation and $m = 5$ for symmetric half-trace.
  - #1: $m = 1$ obstructed at all sizes by support closure; $m = 2$ symmetric fails ($[t^4] = -2$). So $m = 2$ is exact minimal for $2 \times 2$ and $m = 3$ for symmetric.
  - #4: $m = 2$ obstructed for $2 \times 2$ over $\mathbb{R}_{\ge 0}[t]$ by corner/chain bound ($[t^2] \le 9$ forces $\lambda_1 = 1, \{\lambda_0, \lambda_2\} = \{4, 0\}$, then $[t^3] \le 18$ forces $\mu_3 = 4$, then $[t^4] \le 8 < 9$). So $m = 3$ is exact minimal for $2 \times 2$.
- Infinite separation of symmetric vs. asymmetric: $E_{\text{sep}}(s) = (1 + (2+t^2)s)(1 + (1+t)s)$ has $\Delta = (1 - t + t^2)^2 > 0$ on $\mathbb{R}$ and $M_1 = \operatorname{diag}(2+t^2, 1+t)$ at $m = 1$, yet $[t](p_m^2 - 4c_2^m) = -2m(2^m - 1) < 0$ for all $m \ge 1$. Moreover, `witness.py` caught that $a_n = p_{n+1} - (1+t)p_n$ has $[t]a_n = -2^n < 0$ for all $n \ge 0$, demonstrating that at $m = 1$ the trace identity $\operatorname{tr}(M_1^k) = p_k$ strictly outperforms the companion-cone initial condition. Also at $m = 4$ for #10, $\lambda(0) = 16 = \alpha(0)^4$ satisfies $\lambda\mu \ge c_2^4$ while $a_n(0) = -15 < 0$ for all $n \ge 0$, repaired by swapping $\lambda \leftrightarrow \mu$.
- All-size, all-power Perron–Frobenius repeated-root obstruction (Theorem 8): if $c_1 \in \mathbb{N}[t] \setminus \{0\}$, $c_2 \in \mathbb{N}[t]$, $\Delta$ is not a square in $\mathbb{R}[t]$, and $\Delta(t_0) = 0$ for some $t_0 > 0$, then $P_E^{(m)}$ is irreducible in $\mathbb{R}[t][x]$ for all $m \ge 1$ ($U_{m-1}(t_0) = m r^{m-1} > 0$), and any non-negative matrix $A(t)$ over $\mathbb{R}_{\ge 0}[t]$ with charpoly $x^{n-2} P_E^{(m)}$ has an irreducible component $A_S(t_0)$ whose positive spectral radius $r^m$ has algebraic multiplicity 2, contradicting Perron–Frobenius. Witnessed by $E_* = 1 + (4+4t+4t^2)s + (3+10t+10t^2+10t^3+3t^4)s^2$ ($\Delta = 4(1-t)^2(1+t^2)$, $p_k \in \mathbb{N}[t]$ for $k \le 200$, necklaces $a_d \in \mathbb{N}[t]$ for $d \le 20$).

## 02:38Z: verdict (frozen)

**Verdict: survivor #10 is proved weight-multiplicative** (Corollary 4 of `library/laws/weighted-multiplicative-power-decimation.md`), completing the WMS §7 two-root census (all ten survivors #1–#10 proved weight-multiplicative, and uniformly settled by Theorem 2). Proved and written in the record: Lemma 1, Theorem 2 (asymmetric and canonical symmetric power-decimation over any commutative monoid $M$), Proposition 3 (positive rational GF and 2-vertex open-walk combinatorial model $F^{M_m} \cong F_E$), Corollary 4 (#10 proved at $m = 5, N = 4$ symmetrically and $m = 4, N = 3$ over $\mathbb{N}[t]$), Proposition 5 (all 10 survivors and 2-vertex $m = 2$ model for #1), Proposition 6 (exact minimality for #10, #1, #4), Proposition 7 (symmetric vs. asymmetric infinite separation), and Theorem 8 (all-size, all-power Perron–Frobenius repeated-root obstruction).

**Witness.** `research/enrichment-and-transport/survivor-ten-power-decimation/witness.py`: 949 checks, 0 failures, 5/5 named mutations detected, under 2 s (`witness-output.txt`). No second reader yet.
