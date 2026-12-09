# Exact minimum certificate sizes for survivor #10 via state amalgamation, and universal spectral-residue / nilpotent-index obstructions

- **id:** weighted-multiplicative-shift-splitting
- **kind:** law (elementary state amalgamation closing the 1-vertex minimality gaps for survivor #10 to exact equality $n_{\min} = 6$ for $P_{10}(x)(x^2 + t)$ and $n_{\min} = 8$ for $P_{10}(x)(x^4 - t^2)$ over $\mathbb{N}[t]$; separation of algebraic/pointwise non-negative real rank $5$ from Puiseux non-negative rank $6$; universal complex nilpotent-index obstruction at arbitrary size; general spectral-residue identities and sharp rank-2 $\gamma$-inequality forcing non-diagonalizable $A_0$ for survivor #10 across all sizes and all unshifted multipliers $R(z, t) \in 1 + t\mathbb{C}[z, t]$; exact classification of one-way $3 \times 3$ romes)
- **notation:** as in [weighted-multiplicative-species](weighted-multiplicative-species.md) (WMS), [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) (WMC), [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) (WMSv), [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) (WM10), [weighted-multiplicative-survivor-ten-slope-rome](weighted-multiplicative-survivor-ten-slope-rome.md) (WM10-SR), and [weighted-multiplicative-realizability-obstructions](weighted-multiplicative-realizability-obstructions.md) (WMRO). For $E(s) = 1 + c_1(t)s + c_2(t)s^2 \in \mathbb{Z}[t][s]$, write $P_E(x) = x^2 - c_1(t)x + c_2(t)$ and $P_E(z, t) = 1 - c_1(t)z + c_2(t)z^2$, with $c_k[d] := [t^d]c_k(t)$. Survivor #10 is $c_1 = 3 + t + t^2$, $c_2 = 2 + t + 3t^2$, $P_{10}(x) = x^2 - (3 + t + t^2)x + (2 + t + 3t^2)$, $Q_4(z, t) = P_{10}(z, t)(1 + tz^2)$ with traces $\pi_k = p_k(E_{10}) + 2(-t)^{k/2}[2 \mid k]$, and $Q_6(z, t) = P_{10}(z, t)(1 - t^2 z^4)$ with traces $N_k = p_k(E_{10}) + 4t^{k/2}[4 \mid k]$. A **certificate** of a monic polynomial $Q(x)$ over a semiring $S$ is a square matrix $A \in S^{n \times n}$ with $\det(xI_n - A) = x^j Q(x)$ for some $j \ge 0$. For $A_0 \in \mathbb{C}^{n \times n}$ with $\det(I - z A_0) = (1 - az)(1 - bz)$ ($a > b > 0$), write its spectral decomposition $A_0 = a P_a + b P_b + N$ where $P_a = r_a \ell_a^T$, $P_b = r_b \ell_b^T$ ($\ell_a^T r_a = \ell_b^T r_b = 1$, $\ell_a^T r_b = \ell_b^T r_a = 0$), $P_0 = I - P_a - P_b$, and $N = P_0 A_0 P_0$ is nilpotent; its **nilpotent index** is $\nu(A_0) := \min\{k \ge 0 : A_0^k = a^k P_a + b^k P_b\}$ (so $\nu(A_0) = 0$ iff $n = 2$; $\nu(A_0) = 1$ iff $A_0$ is singular and diagonalizable; $\nu(A_0) \ge 2$ iff $N \neq 0$, i.e. $A_0$ is non-diagonalizable).
- **standing:** independently proved (every theorem, lemma, proposition and corollary has a complete, self-contained written proof here; all finite matrix/polynomial identities, rank-5 rational factorizations, spectral-residue checks and census evaluations are verified in exact integer / rational / $\mathbb{Q}(\sqrt{5})$ arithmetic). Finite checks: `research/enrichment-and-transport/survivor-ten-shift-splitting/witness.py` (539 checks, 0 failures, 0.33 s; 6 named mutations M1–M6, each detected). No second reader.
- **statement:** (1) Both $7 \times 7$ certificates $A_7^*$ and $A_7'$ of WM10-SR Theorem 3 satisfy the exact $\mathbb{N}$-linear row relation $\mathrm{Row}_1 = 2\,\mathrm{Row}_5 + \mathrm{Row}_6$ and therefore factor over $\mathbb{N}[t]$ as $A_7^* = R S$ and $A_7' = R S'$. Elementary state amalgamation $S R = S' R$ yields the **same** strongly connected $6 \times 6$ matrix $A_6^* \in \mathbb{N}[t]^{6 \times 6}$ (16 nonzero entries, $t$-degree $\le 2$, coefficients $\le 4$) with $\det(xI_6 - A_6^*) = x^2 P_{10}(x)(x^2 + t)$. Combined with the universal lower bounds $n \ge 6$ and $n \ge 8$ of WM10-SR Corollaries 2.1–2.2 and WMRO Corollaries 4.1–4.2, this settles both minimality gaps of WM10-SR §4 to **exact equality**: the minimum size of an $\mathbb{N}[t]$-certificate is **$n_{\min} = 6$** for $x^j P_{10}(x)(x^2 + t)$ (realised by the strongly connected $A_6^*$) and **$n_{\min} = 8$** for $x^j P_{10}(x)(x^4 - t^2)$ (realised by $A_8^* = A_6^* \oplus \begin{pmatrix} 0 & 1 \\ t & 0 \end{pmatrix}$). (2) Although $\operatorname{rank}_{\mathbb{Q}(t)}(A_6^*) = 5$ and for every fixed real $t \ge 0$ the matrix $A_6^*(t)$ has non-negative real rank $5$ and amalgamates to an explicit $5 \times 5$ non-negative real matrix $A_5(t)$ with characteristic polynomial $x P_{10}(x)(x^2 + t)$ (with $A_5(1) \in \mathbb{N}^{5 \times 5}$), over the Puiseux/Laurent semiring $\mathbb{R}_{\ge 0}[t^{\pm 1/m}]$ (for every $m \ge 1$) $A_6^*$ has **non-negative rank $6$** and admits no elementary amalgamation to size $5$. (3) For **every** complex matrix $B(t) = B_0 + t B_1 + \cdots \in \mathbb{C}[t]^{n \times n}$ of **any** size $n$ satisfying $\det(xI_n - B(t)) = x^{n-4} P_{10}(x)(x^2 + t)$, the constant term $B_0$ satisfies $\operatorname{tr}(N B_1) = -1 \neq 0$, hence cannot be diagonalizable ($\nu(B_0) \ge 2$, $\operatorname{rank}(B_0) \ge 3$). (4) For **every** $r = 2$ polynomial $E(s)$ with $P_E(z, 0) = (1 - az)(1 - bz)$ ($a > b > 0$), **every** unshifted multiplier $R(z, t) \in 1 + t\mathbb{C}[z, t]$, and **every** $A(t) \in \mathbb{C}[t]^{n \times n}$ of any size $n$ with $\det(I - z A(t)) = P_E(z, t) R(z, t)$, exact $R$-independent spectral-residue identities link the $[t^2]$ simple poles $C_1, D_1$ to $A_2$, $c_m = \ell_a^T A_1 A_0^m A_1 r_a$, and $\gamma = (\ell_a^T A_1 r_b)(\ell_b^T A_1 r_a)$. Over $\mathbb{R}_{\ge 0}[t]$, a sharp elementary rank-2 inequality $\gamma \ge -(a s_a - b s_b)^2 / (4 a b)$ implies that diagonalizable $A_0$ ($\nu(A_0) \le 1$) forces $a C_1 \ge -2 s_a^2/a - (a s_a - b s_b)^2 / (4 a^2 (a - b))$, and for arbitrary $\nu(A_0) \ge 1$ ($s_a \neq 0$) gives $\nu(A_0) \ge \lceil -a^2 C_1 / s_a^2 - a/(a - b) - 1 \rceil$ and $n \ge 2 + \nu(A_0)$. Among the four census survivors with distinct positive $t = 0$ roots (#7, #8, #9, #10), **only** #10 violates the rank-2 bound ($-3/2 < -5/4$), whereas #7, #8, #9 all pass and all admit rank-2 ($\nu = 1$) $3 \times 3$ certificates in WMC Proposition 3. Thus **no** $A(t) \in \mathbb{R}_{\ge 0}[t]^{n \times n}$ of any size $n$ realizing $P_{10}(z, t) R(z, t)$ for **any** $R \in 1 + t\mathbb{C}[z, t]$ can have diagonalizable $A_0$ ($\nu(A_0) \ge 2$, $\operatorname{rank}(A_0) \ge 3$); and any $\nu(A_0) = 2$ realization of $P_{10}(z, t) R(z, t)$ obeys the zero-slack identity $4(\ell_2^T A_2 r_2) + 2 c_0 + c_1 + \gamma = 0$. (5) For the coupled 3-vertex rome skeleton of WM10-SR §3, one-way coupling with $F_{XZ} = 0$ (or $F_{ZX} = 0$) is impossible over $\mathbb{N}[z, t]$, while $F_{YZ} = 0$ (or $F_{ZY} = 0$) forces exactly two branches ($p_5 \in \{1, 2\}$, corresponding to $A_7'$ and $A_7^*$), both amalgamating to $A_6^*$.
- **hypotheses:** those of WMS, WMC, WMSv, WM10, WM10-SR, and WMRO: weighted species of finite sets over $R = \mathbb{Z}[t]$ with monomial weights, one sort. Standard linear-algebraic facts used: Sylvester's determinant identity $\det(I - z RS) = \det(I - z SR)$ (elementary state splitting / amalgamation), spectral decomposition of a finite-dimensional matrix with simple nonzero eigenvalues, and existence of non-negative Perron left/right eigenvectors for the spectral radius of a non-negative real matrix.
- **sources:** no new BLL source reading. Definitions are inherited from WMS (`bll-2013`, SHA-256 `8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9`, pp. 76–79 and 88). `bll-1998` was not read; nothing is asserted about it.
- **dependencies:** [weighted-multiplicative-survivor-ten-slope-rome](weighted-multiplicative-survivor-ten-slope-rome.md) Corollaries 2.1–2.2, Theorem 3, Corollary 4, §4 (pinned at `a1377530`); [weighted-multiplicative-realizability-obstructions](weighted-multiplicative-realizability-obstructions.md) Corollaries 4.1–4.2, §5 (pinned at `a1377530`); [weighted-multiplicative-survivor-ten](weighted-multiplicative-survivor-ten.md) Theorem 1, Proposition 2 (pinned at `0e532e1c`); [weighted-multiplicative-survivors](weighted-multiplicative-survivors.md) Theorem 3 (pinned at `0e532e1c`); [weighted-multiplicative-certificates](weighted-multiplicative-certificates.md) Proposition 3; [weighted-multiplicative-species](weighted-multiplicative-species.md) Theorem 6.

## 1. Exact state amalgamation and minimum certificate sizes $n_{\min} = 6$ and $n_{\min} = 8$

WM10-SR Theorem 3 constructed two strongly connected $7 \times 7$ certificates over $\mathbb{N}[t]$ for $x^3 P_{10}(x)(x^2 + t)$ (namely $A_7^*$ and its 17-entry variant $A_7'$) and a $9 \times 9$ certificate for $x^3 P_{10}(x)(x^4 - t^2)$, while WM10-SR Corollaries 2.1–2.2 and WMRO Corollaries 4.1–4.2 established the universal lower bounds $n \ge 6$ and $n \ge 8$, leaving a 1-vertex minimality gap in WM10-SR §4. Elementary state amalgamation (out-splitting reversal $RS \mapsto SR$) closes both gaps to exact equality.

**Theorem 1 (state amalgamation of $A_7^*$ and $A_7'$ to a strongly connected $6 \times 6$ certificate).** *Independently proved (factorizations, characteristic polynomial by two independent exact algorithms, strong connectivity, and traces $k \le 40$ checked in W1).*
Let $A_7^*, A_7' \in \mathbb{N}[t]^{7 \times 7}$ be the certificates of WM10-SR Theorem 3(2) and its Remark, indexed by $(0\colon X,\, 1\colon Y,\, 2\colon Z,\, 3\colon y_1,\, 4\colon y_2,\, 5\colon v_1,\, 6\colon w_1)$. Let $R \in \mathbb{N}^{7 \times 6}$ have rows $e_0,\, 2e_4 + e_5,\, e_1,\, e_2,\, e_3,\, e_4,\, e_5$ (encoding $\mathrm{Row}_1 = 2\,\mathrm{Row}_5 + \mathrm{Row}_6$), and let $S, S' \in \mathbb{N}[t]^{6 \times 7}$ be obtained from $A_7^*, A_7'$ by deleting row $1$ (keeping rows $0, 2, 3, 4, 5, 6$). Then:

1. $A_7^* = R S$ and $A_7' = R S'$ identically over $\mathbb{N}[t]$.
2. Both elementary amalgamations coincide, $S R = S' R = A_6^*$, yielding the strongly connected $6 \times 6$ matrix over $\mathbb{N}[t]$ on vertices $(0\colon X,\, 1\colon Z,\, 2\colon y_1,\, 3\colon y_2,\, 4\colon v_1,\, 5\colon w_1)$:
   $$A_6^* = \begin{pmatrix}
     1 & t^2 & 2t & 0 & 4t & 2t \\
     0 & t + t^2 & 2t & 2t & 2t + 4t^2 & 2t + 2t^2 \\
     0 & 0 & 0 & 1 & 0 & 0 \\
     1 & 0 & 0 & 0 & 0 & 0 \\
     0 & 0 & 0 & 0 & 2 & 1 \\
     0 & 0 & 1 & 0 & t & 0
   \end{pmatrix}.$$
   Every entry of $A_6^*$ lies in $\mathbb{N}[t]$ (16 nonzero entries, $t$-degree $\le 2$, coefficients $\le 4$), and
   $$\det(x I_6 - A_6^*) = x^2 (x^2 - (3 + t + t^2)x + 2 + t + 3t^2)(x^2 + t) = x^2 P_{10}(x)(x^2 + t).$$

*Proof.* (1) In both $A_7^*$ and $A_7'$, row $5$ is $(0, 1, 0, 0, 0, 0, 0)$, row $6$ is $(0, 0, 0, 1, 0, t, 0)$, and row $1$ is $(0, 2, 0, 1, 0, t, 0) = 2\,\mathrm{Row}_5 + \mathrm{Row}_6$. Hence $A_7^* = R S$ and $A_7' = R S'$.

(2) Multiplying a $6 \times 7$ matrix on the right by $R$ drops column $1$ while adding $2\cdot(\text{col }1)$ into column $4$ ($v_1$) and $1\cdot(\text{col }1)$ into column $5$ ($w_1$). In row $0$ of $S$ and $S'$, column $1$ is $2t$ and columns $(5, 6)$ are $(0, 0)$, giving $(4t, 2t)$ in columns $(4, 5)$. In row $1$ (formerly row $2$ of $A_7^*, A_7'$):
- for $A_7^*$, $(\text{col }1, \text{col }5, \text{col }6) = (2t^2, 2t, 2t)$ maps to $(2\cdot 2t^2 + 2t,\, 2t^2 + 2t) = (2t + 4t^2,\, 2t + 2t^2)$;
- for $A_7'$, $(\text{col }1, \text{col }5, \text{col }6) = (t + 2t^2, 0, t)$ maps to $(2(t + 2t^2) + 0,\, (t + 2t^2) + t) = (2t + 4t^2,\, 2t + 2t^2)$.

Rows $2, 3, 4, 5$ of $S$ and $S'$ are identical and map directly to the remaining rows of $A_6^*$. By Sylvester's determinant identity, $\det(I_6 - z A_6^*) = \det(I_6 - z S R) = \det(I_7 - z R S) = \det(I_7 - z A_7^*) = P_{10}(z, t)(1 + tz^2)$, hence $\det(x I_6 - A_6^*) = x^2 P_{10}(x)(x^2 + t)$. Strong connectivity is immediate from the spanning cycle $0 \to 1 \to 5 \to 2 \to 3 \to 0$ together with the cycle $1 \to 4 \to 5 \to 2 \to 3 \to 0$ (checked by BFS in W1). *Independent exact checks (W1):* direct Leibniz permutation expansion of $\det(xI_6 - A_6^*)$ over all $6! = 720$ permutations in $\mathbb{Z}[t][x]$, Faddeev–LeVerrier recursion over $\mathbb{Z}[t]$, and exact trace verification $\operatorname{tr}((A_6^*)^k) = \pi_k$ for $1 \le k \le 40$ (including mark-reading subtraction of $2t^{k/2}$ on the unique weight-$t$ 2-cycle $4 \xrightarrow{1} 5 \xrightarrow{t} 4$ for $4 \mid k$). Perturbing $A_6^*[1, 4]$ (M1) or $R[1, 4]$ (M2) is detected. $\square$

**Corollary 1.1 (exact minimum size $n_{\min} = 6$ for $P_{10}(x)(x^2 + t)$ over $\mathbb{N}[t]$).** *Independently proved.* The minimum size $n$ of a matrix $B \in \mathbb{N}[t]^{n \times n}$ with $\det(x I_n - B) = x^{n-4} P_{10}(x)(x^2 + t)$ is **exact $n_{\min} = 6$**, attained by the strongly connected matrix $A_6^*$.

*Proof.* $n \ge 6$ by WM10-SR Corollary 2.1 (and independently WMRO Corollary 4.1); $n = 6$ is achieved by $A_6^*$ in Theorem 1. $\square$

**Corollary 1.2 (exact minimum size $n_{\min} = 8$ for $P_{10}(x)(x^4 - t^2)$ over $\mathbb{N}[t]$).** *Independently proved (verified in W1).* The $8 \times 8$ block-diagonal matrix
$$A_8^* := A_6^* \oplus \begin{pmatrix} 0 & 1 \\ t & 0 \end{pmatrix} \in \mathbb{N}[t]^{8 \times 8}$$
has $\det(x I_8 - A_8^*) = x^2 P_{10}(x)(x^4 - t^2)$. Consequently, the minimum size $n$ of a matrix $A \in \mathbb{N}[t]^{n \times n}$ with $\det(x I_n - A) = x^{n-6} P_{10}(x)(x^4 - t^2)$ is **exact $n_{\min} = 8$**.

*Proof.* $\det(x I_8 - A_8^*) = \det(x I_6 - A_6^*)(x^2 - t) = x^2 P_{10}(x)(x^2 + t)(x^2 - t) = x^2 P_{10}(x)(x^4 - t^2)$ (checked independently by Faddeev–LeVerrier and block Leibniz expansion, plus traces $k \le 30$, in W1). Together with the universal lower bound $n \ge 8$ of WM10-SR Corollary 2.2 (and WMRO Corollary 4.2), this gives $n_{\min} = 8$. $\square$

Because $A_6^*$ has characteristic polynomial divisible by $x^2$, it is natural to ask whether $A_6^*$ itself admits a further amalgamation to a $5 \times 5$ matrix over $\mathbb{R}_{\ge 0}[t]$ (or $\mathbb{R}_{\ge 0}[t^{\pm 1/m}]$). The next proposition settles this completely and exposes a sharp separation between pointwise real non-negative rank and polynomial/Puiseux non-negative rank.

**Proposition 1.3 (rank-5 vs Puiseux rank-6 barrier of $A_6^*$).** *Independently proved (symbolic rational factorizations and exact checks in W2).* Let $A_6^*(t)$ be the $6 \times 6$ matrix of Theorem 1.

1. **Algebraic rank 5.** Over $\mathbb{Q}(t)$, $\operatorname{rank}_{\mathbb{Q}(t)}(A_6^*) = 5$, with unique column relation $2 c_5 + t c_2 = 2 c_1 + c_4$ (columns indexed $0, \dots, 5$).
2. **Pointwise non-negative real rank 5 for every $t \ge 0$.** For every real $t \ge 0$, $A_6^*(t)$ admits an explicit non-negative real factorization $A_6^*(t) = U(t) V(t)$ ($U \in \mathbb{R}_{\ge 0}^{6 \times 5}$, $V \in \mathbb{R}_{\ge 0}^{5 \times 6}$) whose amalgamation $A_5(t) = V(t) U(t) \in \mathbb{R}_{\ge 0}^{5 \times 5}$ satisfies $\det(x I_5 - A_5(t)) = x P_{10}(x)(x^2 + t)$:
   $$A_5^-(t) = \begin{pmatrix}
     1 & 0 & t & \frac{2t}{1+t} & 2t(1-t) \\
     1 & 0 & 0 & 0 & 0 \\
     0 & \frac{2t(1+t+t^2)}{1+t} & t(1+t) & 2t & \frac{2t(2t+1)}{1+t} \\
     0 & 1 & 0 & 0 & t \\
     0 & 0 & 0 & 1 & 2
   \end{pmatrix} \quad (0 \le t \le 1),$$
   $$A_5^+(t) = \begin{pmatrix}
     1 & 0 & t & \frac{2t}{1+t} & 0 \\
     1 & 0 & 0 & 0 & 0 \\
     0 & \frac{2t(1+t+t^2)}{1+t} & t(1+t) & 2 & \frac{2(t^4 + t^3 - t^2 + 2)}{1+t} \\
     0 & 1 & 0 & 0 & t \\
     0 & 0 & 0 & 1 & 2
   \end{pmatrix} \quad (t \ge 1).$$
   The two branches glue continuously at $t = 1$ to the integer matrix $A_5(1) \in \mathbb{N}^{5 \times 5}$ with $\det(x I_5 - A_5(1)) = x(x - 3)(x - 2)(x^2 + 1)$.
3. **Non-negative Puiseux/polynomial rank 6.** For every integer $m \ge 1$, $A_6^*$ admits **no** factorization $A_6^* = U V$ with $U \in \mathbb{R}_{\ge 0}[t^{\pm 1/m}]^{6 \times 5}$ and $V \in \mathbb{R}_{\ge 0}[t^{\pm 1/m}]^{5 \times 6}$. Thus $A_6^*$ cannot be amalgamated to a $5 \times 5$ matrix over $\mathbb{R}_{\ge 0}[t^{\pm 1/m}]$.

*Proof.* (1) Direct addition gives $2 c_5 + t c_2 = (4t + 2t^2,\, 4t + 6t^2,\, 0,\, 0,\, 2,\, t)^T = 2 c_1 + c_4$, while columns $c_0, c_1, c_2, c_3, c_5$ are linearly independent over $\mathbb{Q}(t)$ (rows $2, 3, 4, 5$ isolate $c_3, c_0, c_5, c_2$, and $c_1 \neq 0$ vanishes on those four rows).

(2) Define $U_-(t) \in \mathbb{Q}(t)^{6 \times 5}$ with columns $c_0$, $c_3$, $w_1 = (t, 1+t, 0, 0, 0, 0)^T$, $w_2 = (\frac{2t}{1+t}, 0, 0, 0, 0, 1)^T$, $w_3^- = (2t(1-t), 0, 0, 0, 1, 0)^T$, and $V_-(t) \in \mathbb{Q}(t)^{5 \times 6}$ with rows $e_0^T$, $e_3^T$, $(0, t, \frac{2t}{1+t}, 0, \frac{2t(2t+1)}{1+t}, 2t)$, $(0, 0, 1, 0, t, 0)$, $(0, 0, 0, 0, 2, 1)$. For $t \ge 1$, obtain $U_+(t)$ by replacing $w_3^-$ with $w_3^+ = (0, 2(t^2-1), 0, 0, 1, 0)^T$, and $V_+(t)$ by replacing row $2$ of $V_-$ with $(0, t, \frac{2t}{1+t}, 0, \frac{2(2+t)}{1+t}, 2)$. Direct rational multiplication (checked symbolically over $\mathbb{Q}(t)$ in W2) verifies $U_- V_- = U_+ V_+ = A_6^*$, $V_- U_- = A_5^-$, and $V_+ U_+ = A_5^+$. Every entry of $U_-, V_-$ is non-negative on $[0, 1]$ and every entry of $U_+, V_+$ is non-negative on $[1, \infty)$ (note $t^4 + t^3 - t^2 + 2 = t^2(t^2 - 1) + t^3 + 2 > 0$ for $t \ge 1$). By Sylvester's identity, $\det(x I_5 - A_5^\pm(t)) = x^{-1} \det(x I_6 - A_6^*(t)) = x P_{10}(x)(x^2 + t)$. At $t = 1$, $w_3^-(1) = w_3^+(1) = (0, 0, 0, 0, 1, 0)^T$ and all entries of $A_5^-(1) = A_5^+(1)$ are non-negative integers.

(3) Suppose for contradiction that $A_6^* = U V$ with $U \in \mathbb{R}_{\ge 0}[t^{\pm 1/m}]^{6 \times 5}$ (columns $u_0, \dots, u_4$) and $V \in \mathbb{R}_{\ge 0}[t^{\pm 1/m}]^{5 \times 6}$. Because $\mathbb{R}_{\ge 0}[t^{\pm 1/m}]$ has no additive cancellation:
- Let $I_3 = \{i : U_{3,i} \neq 0 \text{ and } V_{i,0} \neq 0\}$ and $I_2 = \{i : U_{2,i} \neq 0 \text{ and } V_{i,3} \neq 0\}$. Since $(UV)_{3,0} = 1$ and $(UV)_{2,3} = 1$, both $I_3$ and $I_2$ are nonempty. Since $(UV)_{3,j} = 0$ for all $j \neq 0$, every $i \in I_3$ satisfies $V_{i,j} = 0$ for all $j \neq 0$; symmetrically every $i \in I_2$ satisfies $V_{i,j} = 0$ for all $j \neq 3$. Hence $I_2 \cap I_3 = \emptyset$, so $J := \{0, \dots, 4\} \setminus (I_2 \cup I_3)$ has $|J| \le 3$, and all four columns $c_1, c_2, c_4, c_5$ lie in the $\mathbb{R}_{\ge 0}[t^{\pm 1/m}]$-cone of $\{u_i : i \in J\}$.
- Since $c_1, c_2, c_5$ are linearly independent over $\mathbb{Q}(t^{1/m})$, we must have $|J| = 3$, and $\{u_i : i \in J\}$ is a basis of $W := \operatorname{span}(c_1, c_2, c_5)$. In particular, every $u \in W$ has $u[2] = u[3] = 0$ and satisfies the unique defining hyperplane of $W$ (checked on $c_1, c_2, c_4, c_5$ in W2):
  $$(1 + t)\, u[0] - t\, u[1] - 2t(1 - t^2)\, u[4] - 2t\, u[5] = 0.$$
- Examining rows $(4, 5)$ on $c_1, c_2, c_5$: since $c_1 \neq 0$ has $(0, 0)$, some $i_1 \in J$ has $u_{i_1}[4] = u_{i_1}[5] = 0$; since $c_2$ has $(0, 1)$, some $i_2 \in J$ has $u_{i_2}[4] = 0$ and $u_{i_2}[5] \neq 0$; since $c_5$ has $(1, 0)$, some $i_3 \in J$ has $u_{i_3}[4] \neq 0$ and $u_{i_3}[5] = 0$. These three indices are distinct, so $J = \{i_1, i_2, i_3\}$; write $w_k := u_{i_k}$.
- In $c_2 = V_{i_1, 2} w_1 + V_{i_2, 2} w_2 + V_{i_3, 2} w_3$, row $4$ gives $V_{i_3, 2} = 0$ and row $5$ gives $V_{i_2, 2}\, w_2[5] = 1$. In $\mathbb{R}_{\ge 0}[t^{\pm 1/m}]$, the product of two nonzero elements is a single monomial iff both are single positive monomials (their minimum and maximum exponents must add to $0$). Rescaling $w_2$ by $w_2[5]^{-1}$ and row $i_2$ of $V$ by $w_2[5]$ preserves membership in $\mathbb{R}_{\ge 0}[t^{\pm 1/m}]$ and sets $w_2[5] = 1$, $V_{i_2, 2} = 1$. Row $0$ now reads $2t = V_{i_1, 2} w_1[0] + w_2[0]$ in $\mathbb{R}_{\ge 0}[t^{\pm 1/m}]$, forcing $w_2[0] = \alpha t$ for some real $\alpha \in [0, 2]$. Substituting into the hyperplane equation of $W$ gives $w_2[1] = (\alpha - 2) + \alpha t \in \mathbb{R}_{\ge 0}[t^{\pm 1/m}]$, forcing $\alpha \ge 2$, hence $\alpha = 2$ and $w_2 = c_2$.
- Symmetrically, in $c_5 = V_{i_1, 5} w_1 + V_{i_2, 5} w_2 + V_{i_3, 5} w_3$, row $5$ gives $V_{i_2, 5} = 0$ and row $4$ allows rescaling to $w_3[4] = 1$, $V_{i_3, 5} = 1$. Row $0$ reads $2t = V_{i_1, 5} w_1[0] + w_3[0]$, forcing $w_3[0] = \beta t$ with $\beta \in [0, 2]$. The hyperplane equation of $W$ gives $w_3[1] = (\beta - 2) + \beta t + 2t^2 \in \mathbb{R}_{\ge 0}[t^{\pm 1/m}]$, forcing $\beta \ge 2$, hence $\beta = 2$ and $w_3 = c_5$.
- Finally, in $c_4 = V_{i_1, 4} w_1 + V_{i_2, 4} c_2 + V_{i_3, 4} c_5$, rows $5$ and $4$ force $V_{i_2, 4} = t$ and $V_{i_3, 4} = 2$. Row $0$ then gives $4t = V_{i_1, 4} w_1[0] + 2t^2 + 4t$, i.e. $V_{i_1, 4} w_1[0] = -2t^2$, contradicting $V_{i_1, 4}, w_1[0] \in \mathbb{R}_{\ge 0}[t^{\pm 1/m}]$. $\square$

## 2. Universal complex nilpotent-index obstruction for $P_{10}(x)(x^2 + t)$

Before invoking any positivity hypotheses, the $[t^1]$ trace layer alone rules out diagonalizable $t = 0$ skeletons over all of $\mathbb{C}[t]$ at every matrix size.

**Theorem 2 (universal complex non-diagonalizability for $P_{10}(x)(x^2 + t)$).** *Independently proved (trace coefficients and $\operatorname{tr}(N B_1) = -1$ checked in W3).* Let $B(t) = B_0 + t B_1 + \cdots \in \mathbb{C}[t]^{n \times n}$ be **any** square matrix of **any** size $n$ satisfying $\det(x I_n - B(t)) = x^{n-4} P_{10}(x)(x^2 + t)$. Write $B_0 = 2 P_2 + P_1 + N$ for its spectral decomposition ($P_2, P_1, N$ mutually orthogonal, $N$ nilpotent). Then
$$\operatorname{tr}(P_2 B_1) = 1, \qquad \operatorname{tr}(P_1 B_1) = 0, \qquad \operatorname{tr}(N B_1) = -1, \qquad \operatorname{tr}(N^m B_1) = 0 \;\; (m \ge 2).$$
In particular, $N \neq 0$, so $B_0$ **cannot be diagonalizable**: $\nu(B_0) \ge 2$ and $\operatorname{rank}(B_0) \ge 3$ (and $n \ge 4$).

*Proof.* Write $Q_4(z, t) = P_{10}(z, t)(1 + t z^2) = (1 - 2z)(1 - z) + t(-z + 2z^2 - 3z^3 + 2z^4) + O(t^2)$. Taking $[t^1](-\log Q_4(z, t))$ gives
$$\sum_{k \ge 1} \frac{[t^1]\pi_k}{k}\, z^k = \frac{z - 2z^2 + 3z^3 - 2z^4}{(1 - 2z)(1 - z)} = \frac{z}{1 - 2z} - z^2 = z + z^2 + \sum_{k \ge 3} 2^{k-1} z^k$$
(checked directly for $k \le 14$ in W3). On the other hand, $[t^1](\operatorname{tr}(B(t)^k)/k) = \operatorname{tr}(B_0^{k-1} B_1)$ for every $k \ge 1$. Equating coefficients gives
$$\operatorname{tr}(B_1) = 1, \qquad \operatorname{tr}(B_0 B_1) = 1, \qquad \operatorname{tr}(B_0^m B_1) = 2^m \quad (m \ge 2).$$
Using $B_0^m = 2^m P_2 + P_1 + N^m$ ($m \ge 1$) and $N^m = 0$ for $m \ge \nu(B_0)$, we obtain $2^m \operatorname{tr}(P_2 B_1) + \operatorname{tr}(P_1 B_1) = 2^m$ for all $m \ge \max(2, \nu(B_0))$. Comparing two consecutive values of $m$ forces $\operatorname{tr}(P_2 B_1) = 1$ and $\operatorname{tr}(P_1 B_1) = 0$. Substituting back into $m \ge 2$ gives $\operatorname{tr}(N^m B_1) = 0$ for all $m \ge 2$, while $m = 1$ gives
$$\operatorname{tr}(N B_1) = \operatorname{tr}(B_0 B_1) - 2\operatorname{tr}(P_2 B_1) - \operatorname{tr}(P_1 B_1) = 1 - 2 - 0 = -1 \neq 0.$$
Hence $N \neq 0$, forcing $\nu(B_0) \ge 2$ and $\operatorname{rank}(B_0) = 2 + \operatorname{rank}(N) \ge 3$. (On $A_6^*$ and $A_7^*$, $\nu(B_0) = 3$ and $\operatorname{tr}(N B_1) = -1$; asserting $B_0^3 = 3 B_0^2 - 2 B_0$ is detected in M3.) $\square$

## 3. Universal spectral-residue identities for all $r = 2$ polynomials and all unshifted multipliers

Theorem 2 used the polynomial part $-z^2$ of $[t^1](-\log Q_4)$, which depends on the specific removable factor $1 + t z^2$. By contrast, the **poles** of $[t^m](-\log(P_E R))$ at $z = 1/a$ and $z = 1/b$ are completely invariant under multiplying $P_E$ by **any** unshifted factor $R(z, t) \in 1 + t \mathbb{C}[z, t]$.

**Theorem 3 (universal spectral-residue identities).** *Independently proved (verified on $A_6^*$, $A_7^*$, WMC #9, a general $(a=3, b=2, \nu=2)$ matrix, and 5 multipliers $R \in 1 + t\mathbb{Z}[z, t]$ in W3).*
Let $E(s) = 1 + c_1(t)s + c_2(t)s^2 \in \mathbb{C}[t][s]$ have $P_E(z, 0) = (1 - az)(1 - bz)$ with distinct nonzero roots $a \neq b$. Define the $[t^1]$ and $[t^2]$ residue invariants of $E$:
$$s_a := \frac{a c_1[1] - c_2[1]}{a - b}, \qquad s_b := \frac{b c_1[1] - c_2[1]}{b - a},$$
$$C_1 := \frac{a c_1[2] - c_2[2]}{a(a - b)} - \frac{s_a^2}{a^2} + \frac{s_a s_b}{a(a - b)}, \qquad D_1 := \frac{b c_1[2] - c_2[2]}{b(b - a)} - \frac{s_b^2}{b^2} + \frac{s_a s_b}{b(b - a)}.$$
Let $R(z, t) \in 1 + t\mathbb{C}[z, t]$ be **any** polynomial with $R(z, 0) = 1$, and let $A(t) = A_0 + t A_1 + t^2 A_2 + \cdots \in \mathbb{C}[t]^{n \times n}$ be **any** square matrix of **any** size $n$ satisfying
$$\det(I_n - z A(t)) = P_E(z, t)\, R(z, t).$$
Write $A_0 = a r_a \ell_a^T + b r_b \ell_b^T + N$ with $\nu := \nu(A_0) \ge 0$, $P_0 = I - r_a \ell_a^T - r_b \ell_b^T$, $c_m := \ell_a^T A_1 A_0^m A_1 r_a$ ($m \ge 0$), and $\gamma := (\ell_a^T A_1 r_b)(\ell_b^T A_1 r_a)$. Then:

1. $\ell_a^T A_1 r_a = s_a$ and $\ell_b^T A_1 r_b = s_b$;
2. (residue identity at $z = 1/a$)
   $$a C_1 = \ell_a^T A_2 r_a - \frac{s_a^2}{a} + \sum_{m=0}^{\nu - 1} \frac{c_m - a^m s_a^2}{a^{m+1}} + \frac{(b/a)^\nu}{a - b}\,\gamma;$$
3. (companion identity at $z = 1/b$ when $s_b = 0$)
   $$b D_1 = \ell_b^T A_2 r_b - \frac{\gamma}{a - b} + \frac{1}{b}\,\ell_b^T A_1 P_0 (I - b^{-1} N)^{-1} A_1 r_b.$$

*Proof.* Expand $L(z, t) := -\log(P_E(z, t) R(z, t)) = L_0(z) + t L_1(z) + t^2 L_2(z) + O(t^3)$ as a formal power series in $t$ with rational-function coefficients in $z$. Because $R(z, t) = 1 + t R_1(z) + t^2 R_2(z) + O(t^3)$ has $R(z, 0) = 1$, every coefficient $[t^d](-\log R(z, t))$ is a **polynomial** in $z$, contributing nothing to the poles of $L_1(z)$ and $L_2(z)$ at $z = 1/a$ and $z = 1/b$.

Write $P_E(z, t) = P_0(z) + t P_1(z) + t^2 P_2(z) + O(t^3)$ with $P_0(z) = (1 - az)(1 - bz)$ and $P_d(z) = -c_1[d]z + c_2[d]z^2$. Partial fractions give
$$-\frac{P_1(z)}{P_0(z)} = \frac{s_a/a}{1 - az} + \frac{s_b/b}{1 - bz} - \left(\frac{s_a}{a} + \frac{s_b}{b}\right)$$
(checking the residues at $z = 1/a, 1/b$ and the value $0$ at $z = 0$). Hence the $(1 - az)^{-1}$ and $(1 - bz)^{-1}$ coefficients of $L_1(z) = -P_1/P_0 - R_1$ are $s_a/a$ and $s_b/b$. In $L_2(z) = \tfrac{1}{2}(P_1/P_0)^2 - P_2/P_0 + \text{poly}(z)$, the $(1 - az)^{-1}$ coefficient from $\tfrac{1}{2}(-P_1/P_0)^2$ comes solely from the cross term of $(s_a/a)(1 - az)^{-1}$ with $(s_b/b)(1 - bz)^{-1} - s_a/a - s_b/b$ evaluated at $z = 1/a$, yielding $(s_a/a)((s_b/b)\frac{a}{a - b} - \frac{s_a}{a} - \frac{s_b}{b}) = \frac{s_a s_b}{a(a - b)} - \frac{s_a^2}{a^2}$; adding the $(1 - az)^{-1}$ coefficient $\frac{a c_1[2] - c_2[2]}{a(a - b)}$ of $-P_2/P_0$ gives $C_1$ (and symmetrically $D_1$ at $z = 1/b$).

On the matrix side, let $G(z) := (I - z A_0)^{-1}$. Factoring $I - z A(t) = (I - z A_0)(I - z G(z)(t A_1 + t^2 A_2 + \cdots))$ and taking $-\operatorname{tr}\log$ yields
$$L_1(z) = z\operatorname{tr}(G(z) A_1), \qquad L_2(z) = z\operatorname{tr}(G(z) A_2) + \tfrac{1}{2} z^2 \operatorname{tr}(G(z) A_1 G(z) A_1).$$
From $A_0 = a P_a + b P_b + N$ with $N^\nu = 0$, the resolvent splits into exact partial fractions:
$$G(z) = (1 - az)^{-1} P_a + (1 - bz)^{-1} P_b + H(z), \qquad H(z) := P_0(I - zN)^{-1} = \sum_{m=0}^{\nu - 1} z^m H_m,$$
where $H_0 = P_0$ and $H_m = N^m$ ($m \ge 1$), so in **every** case $0 \le m \le \nu - 1$ we have the uniform identity $H_m = A_0^m - a^m P_a - b^m P_b$ (for $\nu = 0$, $P_0 = 0$ and the sum is empty).

Matching $(1 - az)^{-1}$ and $(1 - bz)^{-1}$ in $L_1(z)$ (using $z(1 - az)^{-1} = a^{-1}(1 - az)^{-1} - a^{-1}$) proves (1): $\ell_a^T A_1 r_a = s_a$ and $\ell_b^T A_1 r_b = s_b$.

For (2), write $G(z) = (1 - az)^{-1} P_a + R_a(z)$ where $R_a(z) = (1 - bz)^{-1} P_b + H(z)$ is regular at $z = 1/a$. Expanding $L_2(z)$ around $u := 1 - az = 0$ ($z = (1 - u)/a$):
- $z\operatorname{tr}(G(z) A_2)$ contributes $a^{-1}(\ell_a^T A_2 r_a)$ to $u^{-1}$;
- $\tfrac{1}{2} z^2 u^{-2} (\ell_a^T A_1 r_a)^2 = \tfrac{s_a^2}{2a^2}(u^{-2} - 2 u^{-1} + 1)$ contributes $-s_a^2 / a^2$ to $u^{-1}$;
- the cross term $z^2 u^{-1} \ell_a^T A_1 R_a(z) A_1 r_a$ contributes $a^{-2}\,\ell_a^T A_1 R_a(1/a) A_1 r_a$ to $u^{-1}$.

Now evaluate $\ell_a^T A_1 R_a(1/a) A_1 r_a$:
$$\ell_a^T A_1 R_a(1/a) A_1 r_a = \frac{a}{a - b}\,\gamma + \sum_{m=0}^{\nu - 1} a^{-m} \bigl(c_m - a^m s_a^2 - b^m \gamma\bigr).$$
Using $\frac{a}{a - b} - \sum_{m=0}^{\nu - 1} (b/a)^m = \frac{a}{a - b}(b/a)^\nu$, dividing by $a^2$, adding $a^{-1}(\ell_a^T A_2 r_a) - s_a^2 / a^2$, and multiplying through by $a$ yields (2).

For (3), when $s_b = 0$, the double pole $(1 - bz)^{-2}$ vanishes identically, leaving $D_1 = b^{-1}(\ell_b^T A_2 r_b) + b^{-2}\,\ell_b^T A_1 R_b(1/b) A_1 r_b$ with $R_b(1/b) = (1 - a/b)^{-1} P_a + H(1/b) = -\frac{b}{a - b} P_a + P_0(I - b^{-1} N)^{-1}$; multiplying by $b$ yields (3). Dropping the $\gamma$-term on $A_6^*$ is detected in M4. $\square$

## 4. Sharp rank-2 $\gamma$-inequality, universal non-diagonalizability over $\mathbb{R}_{\ge 0}[t]$, and general-$\nu$ lower bound

When $A(t)$ has non-negative real coefficients, the coupling invariant $\gamma$ in Theorem 3 satisfies an elementary universal lower bound whenever $\nu(A_0) \le 1$, which cleanly separates survivor #10 from all other two-root census survivors and blocks diagonalizable $A_0$ for **every** unshifted multiplier $R \in 1 + t\mathbb{C}[z, t]$.

**Lemma 4.1 (sharp rank-2 $\gamma$-inequality).** *Independently proved (tested on 200 exact rational pairs and equality witness in W4).* Let $A_0 \in \mathbb{R}_{\ge 0}^{n \times n}$ have $\operatorname{rank}(A_0) = 2$ and spectral decomposition $A_0 = a r_a \ell_a^T + b r_b \ell_b^T$ with $a, b > 0$ ($\ell_a^T r_a = \ell_b^T r_b = 1$, $\ell_a^T r_b = \ell_b^T r_a = 0$). Then for **every** non-negative matrix $A_1 \in \mathbb{R}_{\ge 0}^{n \times n}$, setting $s_a = \ell_a^T A_1 r_a$, $s_b = \ell_b^T A_1 r_b$, and $\gamma = (\ell_a^T A_1 r_b)(\ell_b^T A_1 r_a)$,
$$\gamma \ge -\frac{(a s_a - b s_b)^2}{4 a b}.$$
Moreover, the bound is **sharp** with strictly negative $\gamma$: for $a = 2, b = 1$, the rank-2 non-negative pair
$$A_0 = \begin{pmatrix} 1 & 1/2 & 1/2 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{pmatrix}, \qquad A_1 = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 4 & 0 \end{pmatrix}$$
has $s_2 = 1$, $s_1 = -2$, and $\gamma = -2 = -(2\cdot 1 - 1\cdot(-2))^2 / (4\cdot 2\cdot 1)$.

*Proof.* Set $M := A_0 A_1 \in \mathbb{R}_{\ge 0}^{n \times n}$. Writing $P = [r_a,\, r_b] \in \mathbb{R}^{n \times 2}$ and $Q = [\ell_a,\, \ell_b]^T \in \mathbb{R}^{2 \times n}$, we have $A_0 = P \operatorname{diag}(a, b) Q$ and $Q P = I_2$. By Sylvester's determinant identity, $\det(x I_n - M) = x^{n-2} \det(x I_2 - K)$ where
$$K := \operatorname{diag}(a, b)\, Q A_1 P = \begin{pmatrix} a s_a & a (\ell_a^T A_1 r_b) \\ b (\ell_b^T A_1 r_a) & b s_b \end{pmatrix}.$$
Let $S := \operatorname{tr}(K) = a s_a + b s_b$ and $D := \det(K) = ab(s_a s_b - \gamma)$. Its discriminant is
$$\Delta(K) := S^2 - 4D = (a s_a + b s_b)^2 - 4ab(s_a s_b - \gamma) = (a s_a - b s_b)^2 + 4ab\gamma.$$
We claim $\Delta(K) \ge 0$. Suppose for contradiction that $\Delta(K) < 0$; then the two eigenvalues of $K$ are a non-real conjugate pair $r e^{\pm i\theta}$ with $r > 0$ and $\theta \in (0, \pi)$. Let $k := \lfloor \pi / (2\theta) \rfloor + 1 \ge 1$. Then $\pi/(2\theta) < k \le \pi/(2\theta) + 1$, so $\pi/2 < k\theta \le \pi/2 + \theta < 3\pi/2$, whence $\cos(k\theta) < 0$. Consequently
$$\operatorname{tr}(M^k) = \operatorname{tr}(K^k) = 2 r^k \cos(k\theta) < 0,$$
contradicting $M^k \in \mathbb{R}_{\ge 0}^{n \times n}$. Thus $\Delta(K) \ge 0$, and dividing by $4ab > 0$ gives $\gamma \ge -(a s_a - b s_b)^2/(4ab)$. Equality on the displayed $3 \times 3$ pair is checked directly (W4): $r_2 = (1, 1, 1)^T$, $\ell_2 = (\tfrac{1}{2}, \tfrac{1}{4}, \tfrac{1}{4})^T$, $r_1 = (0, 1, -1)^T$, $\ell_1 = (0, \tfrac{1}{2}, -\tfrac{1}{2})^T$, and $A_0 A_1$ is nilpotent ($\Delta(K) = 0$). $\square$

**Theorem 4 (rank-2 spectral obstruction and general-$\nu$ lower bound over $\mathbb{R}_{\ge 0}[t]$).** *Independently proved.* Let $E(s) = 1 + c_1(t)s + c_2(t)s^2$ have $P_E(z, 0) = (1 - az)(1 - bz)$ with $a > b > 0$, let $R(z, t) \in 1 + t\mathbb{C}[z, t]$ be **arbitrary**, and let $A(t) = A_0 + t A_1 + t^2 A_2 + \cdots \in \mathbb{R}_{\ge 0}[t]^{n \times n}$ be any non-negative polynomial matrix of any size $n$ with $\det(I_n - z A(t)) = P_E(z, t) R(z, t)$. Then:

1. **Diagonalizable ($A_0$ rank-2) lower bound:** if $\nu(A_0) \le 1$ (equivalently $A_0$ is diagonalizable, $\operatorname{rank}(A_0) = 2$), then
   $$a C_1 \ge -\frac{2 s_a^2}{a} - \frac{(a s_a - b s_b)^2}{4 a^2 (a - b)}.$$
2. **General nilpotent-index and dimension bound:** for any $\nu = \nu(A_0) \ge 1$ with $s_a \neq 0$,
   $$\nu(A_0) \ge \left\lceil -\frac{a^2 C_1}{s_a^2} - \frac{a}{a - b} - 1 \right\rceil, \qquad n \ge 2 + \nu(A_0).$$

*Proof.* Because $a = \rho(A_0) > b > 0$ is a simple eigenvalue of the non-negative matrix $A_0 \in \mathbb{R}_{\ge 0}^{n \times n}$ equal to its spectral radius, by Perron–Frobenius for general non-negative matrices there exist non-negative eigenvectors $r_a, \ell_a \in \mathbb{R}_{\ge 0}^n \setminus \{0\}$ for $a$; simplicity of $a$ forces $\ell_a^T r_a > 0$, so normalizing gives $r_a, \ell_a \in \mathbb{R}_{\ge 0}^n$ with $\ell_a^T r_a = 1$. Since $A_0, A_1, A_2 \in \mathbb{R}_{\ge 0}^{n \times n}$, it follows that $\ell_a^T A_2 r_a \ge 0$ and $c_m = \ell_a^T A_1 A_0^m A_1 r_a \ge 0$ for every $m \ge 0$.

(1) Suppose $\nu(A_0) \le 1$, so $A_0 = a r_a \ell_a^T + b r_b \ell_b^T$ has rank $2$. Note that Theorem 3(2) with $\nu = 1$,
$$a C_1 = \ell_a^T A_2 r_a - \frac{2 s_a^2}{a} + \frac{c_0}{a} + \frac{b}{a(a - b)}\,\gamma,$$
also holds when $\nu = 0$ (since then $P_0 = 0$ gives $c_0 = s_a^2 + \gamma$, so $(c_0 - s_a^2)/a + \frac{b}{a(a-b)}\gamma = \frac{\gamma}{a - b}$). Dropping $\ell_a^T A_2 r_a \ge 0$ and $c_0 / a \ge 0$, and applying Lemma 4.1 to $\gamma$ (with $\frac{b}{a(a - b)} > 0$), gives
$$a C_1 \ge -\frac{2 s_a^2}{a} - \frac{b}{a(a - b)} \cdot \frac{(a s_a - b s_b)^2}{4 a b} = -\frac{2 s_a^2}{a} - \frac{(a s_a - b s_b)^2}{4 a^2 (a - b)}.$$

(2) For general $\nu = \nu(A_0) \ge 1$, $A_0^\nu = a^\nu P_a + b^\nu P_b$ implies $0 \le c_\nu = \ell_a^T A_1 A_0^\nu A_1 r_a = a^\nu s_a^2 + b^\nu \gamma$, hence $(b/a)^\nu \gamma \ge -s_a^2$. Substituting $\ell_a^T A_2 r_a \ge 0$, $c_m \ge 0$ ($0 \le m \le \nu - 1$), and $(b/a)^\nu \gamma \ge -s_a^2$ into Theorem 3(2) yields
$$a C_1 \ge -\frac{(\nu + 1) s_a^2}{a} - \frac{s_a^2}{a - b}.$$
Multiplying by $-a / s_a^2 < 0$ gives $\nu \ge -a^2 C_1 / s_a^2 - a/(a - b) - 1$; since $\nu \in \mathbb{Z}$, the ceiling bound follows. Finally, $\mathbb{C}^n = \operatorname{Im}(P_a) \oplus \operatorname{Im}(P_b) \oplus \ker(A_0^\nu)$ where $N = A_0|_{\ker(A_0^\nu)}$ satisfies $N^{\nu - 1} \neq 0$, so $\dim \ker(A_0^\nu) \ge \nu$ and $n \ge 2 + \nu(A_0)$. $\square$

**Corollary 4.2 (exact census separation and universal non-diagonalizability for survivor #10).** *Independently proved (exact $\mathbb{Q}$ and $\mathbb{Q}(\sqrt{5})$ arithmetic in W4).*
Among the ten two-root census survivors of WMS §7, exactly four (#7, #8, #9, #10) have two distinct positive $t = 0$ roots $a > b > 0$. Evaluating Theorem 4(1) yields:

| survivor | $(c_1, c_2)$ | $a, b$ | $a C_1$ | rank-2 bound | margin ($a C_1 - \text{bound}$) | WMC Prop. 3 $\nu(A_0)$ |
|---|---|---|---|---|---|---|
| #7 | $(3+t+t^2,\, 1+3t^2)$ | $\frac{3 \pm \sqrt{5}}{2}$ | $\frac{5 - 11\sqrt{5}}{25}$ | $\frac{615 - 383\sqrt{5}}{200}$ | $\frac{-115 + 59\sqrt{5}}{40} > 0$ | $\nu = 1$ (size 3) |
| #8 | $(3+t+t^2,\, 1+t+3t^2)$ | $\frac{3 \pm \sqrt{5}}{2}$ | $\frac{15 - 13\sqrt{5}}{50}$ | $\frac{20 - 14\sqrt{5}}{25}$ | $\frac{-5 + 3\sqrt{5}}{10} > 0$ | $\nu = 1$ (size 3) |
| #9 | $(3+t+t^2,\, 2+3t^2)$ | $2, 1$ | $-5$ | $-\frac{89}{16}$ | $+\frac{9}{16} > 0$ | $\nu = 1$ (size 3) |
| **#10** | $(3+t+t^2,\, 2+t+3t^2)$ | $2, 1$ | **$-\frac{3}{2}$** | **$-\frac{5}{4}$** | **$-\frac{1}{4} < 0$** | **violated** |

Consequently, for **every** unshifted multiplier $R(z, t) \in 1 + t\mathbb{C}[z, t]$ (including $1 + t z^2$, $1 - t^2 z^4$, and arbitrary unshifted multi-factor products), **no** matrix $A(t) \in \mathbb{R}_{\ge 0}[t]^{n \times n}$ of **any** size $n$ satisfying $\det(I_n - z A(t)) = P_{10}(z, t) R(z, t)$ can have diagonalizable $A_0$: necessarily $\nu(A_0) \ge 2$, $\operatorname{rank}(A_0) \ge 3$, and $n \ge 4$.

*Proof.* For #10, $a = 2, b = 1, c_1[1] = c_2[1] = c_1[2] = 1, c_2[2] = 3$ give $s_2 = 1$, $s_1 = 0$, $C_1 = (2 - 3)/2 - 1/4 + 0 = -3/4$, so $a C_1 = -3/2$, whereas the rank-2 bound of Theorem 4(1) is $-2(1)/2 - 2^2/(4\cdot 4\cdot 1) = -5/4 > -3/2$ (margin $-1/4 < 0$; M5). Hence Theorem 4(1) forces $\nu(A_0) \ge 2$, $\operatorname{rank}(A_0) \ge 3$, and $n \ge 2 + 2 = 4$ for every $R \in 1 + t\mathbb{C}[z, t]$. For #7, #8, #9 the exact margins are verified positive in W4 ($5\cdot 59^2 = 17\,405 > 13\,225 = 115^2$, $5\cdot 3^2 = 45 > 25 = 5^2$, and $9/16 > 0$), and WMC Proposition 3's $3 \times 3$ certificates all satisfy $\operatorname{rank}(A_0) = 2$ and $A_0^3 - 3 A_0^2 + c_2[0] A_0 = 0$, hence $\nu(A_0) = 1$ (W4). $\square$

**Corollary 4.3 (zero-slack $\nu = 2$ rigidity for survivor #10).** *Independently proved (checked in W4).* Under the hypotheses of Corollary 4.2 for survivor #10, whenever $\nu(A_0) = 2$ (for any size $n$ and any $R \in 1 + t\mathbb{C}[z, t]$),
$$4(\ell_2^T A_2 r_2) + 2 c_0 + c_1 + \gamma = 0.$$
In particular, $\gamma \le 0$; and whenever $\gamma \ge 0$ (for example, whenever the eigenvalue-$1$ and eigenvalue-$2$ strongly connected components of $A_0$ are incomparable in the condensation DAG of $A_0$, so that $r_1, \ell_1 \in \mathbb{R}_{\ge 0}^n$), necessarily $\ell_2^T A_2 r_2 = c_0 = c_1 = \gamma = 0$.

*Proof.* Substituting $a = 2, b = 1, s_2 = 1, a C_1 = -3/2$, and $\nu = 2$ into Theorem 3(2) gives
$$-\frac{3}{2} = \ell_2^T A_2 r_2 - \frac{1}{2} + \frac{c_0 - 1}{2} + \frac{c_1 - 2}{4} + \frac{1}{4}\gamma = -\frac{3}{2} + \ell_2^T A_2 r_2 + \frac{c_0}{2} + \frac{c_1}{4} + \frac{\gamma}{4}.$$
Cancelling $-3/2$ and multiplying by $4$ gives $4(\ell_2^T A_2 r_2) + 2 c_0 + c_1 + \gamma = 0$. Since $\ell_2^T A_2 r_2, c_0, c_1 \ge 0$, we obtain $\gamma \le 0$, with $\gamma = 0$ forcing all four terms to vanish. (If the eigenvalue-$1$ and eigenvalue-$2$ SCCs are incomparable in the condensation DAG of $A_0$, restricting $A_0$ to the downset/upset of the eigenvalue-$1$ SCC avoids the eigenvalue-$2$ SCC, so Perron–Frobenius yields $r_1, \ell_1 \in \mathbb{R}_{\ge 0}^n$ and hence $\gamma = (\ell_2^T A_1 r_1)(\ell_1^T A_1 r_2) \ge 0$.) $\square$

## 5. Exact classification of one-way $3 \times 3$ romes

**Proposition 5 (one-way $3 \times 3$ rome classification for $Q_4$).** *Independently proved (polynomial identities and branch bounds checked in W5).* Consider a 3-vertex rome $F(z, t) \in (z\mathbb{N}[t][z])^{3 \times 3}$ on $(X, Y, Z)$ with the coupled Type-I diagonal/XY block of WM10-SR §3:
$$F_{XX} = z + 2t z^3, \qquad F_{YY} = 2z + t z^2, \qquad F_{ZZ} = (t + t^2)z, \qquad F_{XY} F_{YX} = 2t z^4,$$
and $\det(I_3 - F(z, t)) = Q_4(z, t) = P_{10}(z, t)(1 + t z^2)$. Then:

1. **No $F_{XZ} = 0$ (or $F_{ZX} = 0$) solution exists** over $\mathbb{N}[z, t]$ (at any path length or matrix size).
2. **If $F_{YZ} = 0$ (or symmetrically $F_{ZY} = 0$),** then $F_{XZ} F_{ZX}$ has $[t^d](F_{XZ} F_{ZX}) = 0$ for $d \le 2$ and
   $$[t^3](F_{XZ} F_{ZX}) = 2z^3 + 2z^4 + p_5 z^5 + p_6 z^6 + \cdots \quad \text{with } p_5 \in \{1, 2\}.$$
   The two minimal solutions with $F_{XZ} F_{ZX}$ supported purely at $t^3$ and degree $\le 5$ are precisely Branch A ($p_5 = 1$, $p_6 = 0$, realised by $A_7'$) and Branch B ($p_5 = 2$, $p_6 = 0$, realised by $A_7^*$), and by Theorem 1 both amalgamate to the exact same $6 \times 6$ matrix $A_6^*$.

*Proof.* Set $\Delta_{XY} := (1 - F_{XX})(1 - F_{YY}) - F_{XY} F_{YX}$ and $E_0 := \Delta_{XY}(1 - F_{ZZ}) - Q_4(z, t)$. Direct expansion (W5; also WM10-SR Theorem 3) gives
$$E_0 = t^3(2z^3 - 2z^4 - 2z^5 - 2z^6) - 2 t^4 z^6.$$

(1) If $F_{XZ} = 0$ (or $F_{ZX} = 0$), then $\det(I_3 - F) = Q_4$ becomes
$$E_0 = (1 - F_{XX}) F_{YZ} F_{ZY} + F_{XY} F_{YZ} F_{ZX} + F_{XZ} F_{ZY} F_{YX},$$
where at least one of the two 3-cycle terms vanishes. Let $P(z, t) := F_{YZ} F_{ZY} \in \mathbb{N}[z, t]$ and $Q(z, t) := F_{XY} F_{YZ} F_{ZX} + F_{XZ} F_{ZY} F_{YX} \in \mathbb{N}[z, t]$. Because $E_0 = O(t^3)$ and $(1 - F_{XX})|_{t=0} = 1 - z$, checking orders $t^0, t^1, t^2$ inductively forces $P = O(t^3)$ and $Q = O(t^3)$: if $d \in \{0, 1, 2\}$ were the minimal $t$-order of $P$ or $Q$, then $[t^d]((1 - F_{XX})P + Q) = (1 - z) P_d(z) + Q_d(z) = 0$; evaluating at $z = 1$ gives $Q_d(1) = 0 \implies Q_d = 0$, and then $(1 - z) P_d = 0 \implies P_d = 0$. At order $t^3$,
$$(1 - z) P_3(z) + Q_3(z) = [t^3] E_0 = 2z^3 - 2z^4 - 2z^5 - 2z^6.$$
Evaluating at $z = 1$ gives $Q_3(1) = 2 - 2 - 2 - 2 = -4 < 0$, impossible for $Q_3 \in \mathbb{N}[z]$ (M6).

(2) If $F_{YZ} = 0$ (symmetrically $F_{ZY} = 0$), then $E_0 = (1 - F_{YY}) P + Q$ with $P = F_{XZ} F_{ZX} \in \mathbb{N}[z, t]$ and $Q = F_{XZ} F_{ZY} F_{YX} \in \mathbb{N}[z, t]$. For $d \in \{0, 1, 2\}$, $(1 - 2z) P_d(z) + Q_d(z) = 0$: if $P_d \neq 0$, its lowest-degree term $c z^m$ ($c > 0$) would require $[z^m]Q_d = -c < 0$, impossible; hence $P_d = Q_d = 0$ for $d \le 2$. At order $t^3$, $(1 - 2z) P_3(z) + Q_3(z) = 2z^3 - 2z^4 - 2z^5 - 2z^6$. Writing $P_3(z) = \sum_{k \ge 0} p_k z^k \in \mathbb{N}[z]$ and $Q_3(z) = \sum_{k \ge 0} q_k z^k \in \mathbb{N}[z]$:
- for $k \le 2$, $p_k - 2p_{k-1} + q_k = 0$ inductively forces $p_0 = p_1 = p_2 = q_0 = q_1 = q_2 = 0$;
- $k = 3$: $p_3 + q_3 = 2$. Note $Q = F_{XZ} F_{ZY} F_{YX}$ is divisible by $F_{YX}$ (which has $z$-valuation $\ge 1$, and for the WM10-SR factorization $F_{YX} = z^3$, $z$-valuation $\ge 5$); even without fixing $F_{YX}$, $k = 4$ gives $p_4 - 2p_3 + q_4 = -2 \implies 2 p_3 = 2 + p_4 + q_4 \ge 2$, and if $p_3 = 1$ then $p_4 = q_4 = 0$, which at $k = 5$ gives $p_5 + q_5 = -2 < 0$, impossible. Hence $p_3 = 2$ and $q_3 = 0$.
- $k = 4$: $p_4 + q_4 = 2$. If $p_4 \le 1$, then $k = 5$ gives $p_5 + q_5 = 2 p_4 - 2 \le 0 \implies p_5 = q_5 = 0$, and $k = 6$ gives $p_6 + q_6 = -2 < 0$, impossible. Hence $p_4 = 2$ and $q_4 = 0$.
- $k = 5$: $p_5 + q_5 = 2 p_4 - 2 = 2 \implies p_5 \le 2$.
- $k = 6$: $p_6 + q_6 = 2 p_5 - 2 \implies p_5 \ge 1$.

Thus $p_5 \in \{1, 2\}$. Setting $P = t^3 P_3$ with $p_6 = p_7 = \cdots = 0$ leaves the unique non-negative remainder $Q = E_0 - (1 - 2z - tz^2) t^3 (2z^3 + 2z^4 + p_5 z^5)$:
- Branch A ($p_5 = 1$): $Q = t^3 z^5 (1 + 2t + t z^2)$, realised by $A_7'$;
- Branch B ($p_5 = 2$): $Q = t^3 z^5 (2t + 2z + 2t z^2)$, realised by $A_7^*$.

Both identities are verified in W5, and by Theorem 1 both amalgamate to $A_6^*$. $\square$

## 6. Open

- **Strongly connected $8 \times 8$ certificate of $x^2 P_{10}(x)(x^4 - t^2)$ (unknown).** Corollary 1.2 settles $n_{\min} = 8$ over $\mathbb{N}[t]$ using the reducible block-diagonal certificate $A_8^* = A_6^* \oplus \begin{pmatrix} 0 & 1 \\ t & 0 \end{pmatrix}$. Whether a **strongly connected** $8 \times 8$ matrix over $\mathbb{N}[t]$ realizes $x^2 P_{10}(x)(x^4 - t^2)$ remains *unknown*.
- **$5 \times 5$ certificate of $x P_{10}(x)(x^2 + t)$ over $\mathbb{R}_{\ge 0}[t]$ (unknown).** WMRO Theorem 3 rules out $4 \times 4$ certificates over $\mathbb{R}_{\ge 0}[t^{\pm 1/m}]$, Corollary 1.1 settles $n_{\min} = 6$ over $\mathbb{N}[t]$, and Proposition 1.3 proves that $A_6^*$ amalgamates to a $5 \times 5$ non-negative real matrix pointwise for every $t \ge 0$ but admits no $5 \times 5$ amalgamation over $\mathbb{R}_{\ge 0}[t^{\pm 1/m}]$. Whether **any** $5 \times 5$ matrix over $\mathbb{R}_{\ge 0}[t]$ (not amalgamated from $A_6^*$) realizes $x P_{10}(x)(x^2 + t)$ remains *unknown*.
- **Sharpness of Theorem 4(2) for higher nilpotent index (unknown).** Theorem 4(2) forces arbitrarily large nilpotent index $\nu(A_0)$ and matrix size $n \ge 2 + \nu(A_0)$ whenever $-a^2 C_1 / s_a^2$ is large. Whether there exists an infinite family of weight-multiplicative $r = 2$ polynomials over $\mathbb{N}[t]$ realizing arbitrarily large forced $\nu(A_0)$ (for every unshifted multiplier $R \in 1 + t\mathbb{C}[z, t]$) remains *unknown*.
