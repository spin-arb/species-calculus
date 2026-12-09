# Investigation log: survivor-ten-shifted-removable-factor

## Frozen setup (before formalising proofs and witnesses)

- **Claim ID:** `enrichment-and-transport--survivor-ten-shifted-removable-factor`
- **Session:** `0c5aa1269c2c`
- **Base commit:** `0e532e1c124dd9c5faca48e205b3d71e1487af0c`
- **Mechanism:** `shifted-removable-factor-binomial-lift`
- **Owned paths:** `research/enrichment-and-transport/survivor-ten-shifted-removable-factor/`, `library/laws/weighted-multiplicative-shifted-removable-factors.md`
- **Draws on:**
  - `library/laws/weighted-multiplicative-species.md@0e532e1c124dd9c5faca48e205b3d71e1487af0c` (WMS: Theorem 4, Theorem 6, Proposition 7, §7 census)
  - `library/laws/weighted-multiplicative-certificates.md@0e532e1c124dd9c5faca48e205b3d71e1487af0c` (WMC: Corollary 2 necklace obstruction)
  - `library/laws/weighted-multiplicative-survivors.md@0e532e1c124dd9c5faca48e205b3d71e1487af0c` (WMSv: Theorem 1 support closure, Theorem 3 removable cycles, §4.1 size-4 negative result)
  - `library/laws/weighted-multiplicative-survivor-ten.md@0e532e1c124dd9c5faca48e205b3d71e1487af0c` (WMS10: Theorem 1 multiple signed removable factors, Proposition 2 reduction)
- **Sources:** no new primary-source reading. All definitions of weighted species, weight-preserving isomorphisms, marks and weight rings are those pinned in WMS against `bll-2013` (SHA-256 `8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9`), pp. 76–79 and 88. `bll-1998` is not read (no freely available copy); whether it discusses any of this is *unknown*.
- **Bounded question:** Decide whether two-root census survivor #10, $E_{10}(s) = 1 + (3 + t + t^2)s + (2 + t + 3t^2)s^2$, is weight-multiplicative by shifting the characteristic variable $x = a + y$ ($a \in \mathbb{N}[t]$) to obtain a non-monomial (shifted) removable factor $((x - a)^d - \varepsilon w)$ certified by a small matrix over $\mathbb{N}[t]$ using walk-semigroup domination and binomial absorption of finitely many negative shifted power sums. Generalise the mechanism to (i) a walk-semigroup removable-cycle criterion over $\mathbb{N}[M]$, (ii) shift closure for arbitrary degree $r$ and binomial lift for $r = 2$, and (iii) a sharp two-parameter family $E_{k, m}$ demonstrating unbounded size separation from unshifted monomial removable-cycle certificates.
- **Proof and accuracy obligations (frozen):**
  1. Every general theorem (walk-semigroup removable cycles, shift closure, binomial lift, survivor #10 verdict, two-parameter family threshold and obstructions) must have a complete, self-contained algebraic proof with no uncertified solver steps and no gaps at small $k$ or boundary cases.
  2. Characteristic polynomials of every constructed matrix must be verified by exact permutation expansion (independent of Faddeev–LeVerrier) in `witness.py` over $\mathbb{Z}[t]$ (and bivariate $\mathbb{Z}[u, v]$ for the monoid family), with explicit walk decompositions and exact trace comparisons.
  3. The species-level consequence for $F_{E_{10}}$ must be verified explicitly on weighted $S_n$-sets for $n \le 4$ (all $m_\lambda$, weighted cardinalities, and exact Burnside mark factorisation on every subgroup $L \le S_a \times S_b$).
  4. At least five named mutations must be tested and each must fail its corresponding check.
  5. Finite effort budget: 1 session, pure standard-library Python witness executing in under 10 seconds, zero external solvers or package installs.

## Attempt 1: Variable shift $x = 1 + y$ and $3 \times 3$ certificate for survivor #10

- Observation: For $P_{10}(x) = x^2 - (3 + t + t^2)x + (2 + t + 3t^2)$, its discriminant is
  $$\Delta(t) = (3 + t + t^2)^2 - 4(2 + t + 3t^2) = 1 + 2t - 5t^2 + 2t^3 + t^4 = (1 + t + t^2)^2 - 8t^2.$$
  Writing $u = 1 + t + t^2$ gives $c_1 = 2 + u$ and $c_2 = 1 + u + 2t^2$, so substituting $x = 1 + y$ yields
  $$P_{10}(1 + y) = y^2 - (1 + t + t^2)y + 2t^2 =: Y(y).$$
- Direct computation of the shifted power sums $q_m(Y)$ for $m \le 29$ showed $q_m(Y) \in \mathbb{N}[t]$ for every $m \ne 2$, with a single negative term $q_2(Y) = 1 + 2t - t^2 + 2t^3 + t^4$.
- Multiplying by the linear signed factor $(y + t)$ gives
  $$Y(y)(y + t) = y^3 - (1 + t^2)y^2 + (t^2 - t - t^3)y + 2t^3,$$
  which is realised directly by the $3 \times 3$ matrix over $\mathbb{N}[t]$:
  $$B = \begin{pmatrix} 1 & 0 & 1 \\ 0 & t^2 & t \\ t & t^2 & 0 \end{pmatrix}.$$
  Shifting back, $A = I + B = \begin{pmatrix} 2 & 0 & 1 \\ 0 & 1 + t^2 & t \\ t & t^2 & 1 \end{pmatrix} \in \mathbb{N}[t]^{3 \times 3}$ has $\det(xI - A) = P_{10}(x)(x - 1 + t)$.
- WMS10 Theorem 1 does not apply directly to $Y(y)(y + t)$ because $[t]q_1(Y) = 1 < 2$: indeed $B$ has no $t$-loop, so $m = 1$ does not generate the closed walks of weight $t^m$. Instead, vertex $2$ carries two closed walks $W_4$ (length 4, weight $t^4$) and $W_6$ (length 6, weight $t^6$), whose lengths generate $4\mathbb{N} + 6\mathbb{N} = 2\mathbb{N}_{\ge 2} \cup \{0\}$. This proves $q_m(Y) \in \mathbb{N}[t]$ for all $m \ne 2$.
- In $p_k(E_{10}) = 2 + \sum_{m=1}^k \binom{k}{m} q_m(Y)$, the sole negative term $-\binom{k}{2} t^2$ is absorbed by $\binom{k}{1}[t^2]q_1 = k$ and $\binom{k}{4}[t^2]q_4 = 2\binom{k}{4}$ (from the two weight-$t^2$ closed 4-walks $2 \to 0 \to 2 \to 0 \to 2$ and $0 \to 2 \to 0 \to 2 \to 0$), since $k - \binom{k}{2} + 2\binom{k}{4} = \frac{k(k+1)(k-3)(k-4)}{12} \ge 0$ for all $k \ge 4$ (and $1, 1, 0$ for $k = 1, 2, 3$).
- Result: $p_k(E_{10}) \in \mathbb{N}[t]$ for all $k \ge 1$, so by WMS Theorem 6 **$F_{E_{10}}$ is weight-multiplicative**. This completes the two-root census of WMS §7.

## Attempt 2: Generalisation to walk-semigroup criterion, shift closure, and the two-parameter family $E_{k, m}$

- Generalising the $3 \times 3$ matrix $B$ by allowing a 3-cycle $(m - k^2)t$ in entry $(0, 1)$, with $a_0 = 1$, $a_1 = mt^2$, $w = kt$, gives
  $$B_{k, m} = \begin{pmatrix} 1 & (m - k^2)t & 1 \\ 0 & mt^2 & t \\ kt & kmt^2 & 0 \end{pmatrix}, \qquad A_{k, m} = I + B_{k, m},$$
  with $\det(yI - B_{k, m}) = (y^2 - (1 + kt + mt^2)y + (m + k^2)t^2)(y + kt)$ and shifted polynomial
  $$E_{k, m}(s) = 1 + (3 + kt + mt^2)s + (2 + kt + (2m + k^2)t^2)s^2.$$
- This yields a sharp threshold: $F_{E_{k, m}}$ is weight-multiplicative **if and only if** $m \ge k^2$. For $m < k^2$, $[t^2]p_3(E_{k, m}) = 3(m - k^2) < 0$.
- Exact obstructions on $E_{k, m}$ ($k \ge 1, m \ge k^2$):
  - No $2 \times 2$ certificate over $\mathbb{R}_{\ge 0}[t]$ (or $\mathbb{N}[t]$) for any $k \ge 1, m \ge k^2$.
  - $P_{k, m}(x)$ is irreducible over $\mathbb{Z}[t]$ (so never a weighted alphabet), while $\Delta_{k, m}(t) \ge k^2 t^2 > 0$ for all real $t > 0$.
  - $[t^2] a_4(E_{k, m}) = m - k^2 - k$. Thus:
    - On the boundary $m = k^2$ (note $E_{k, k^2}(t) = E_{10}(kt)$), $[t]p_2 = 4k > 0$ while $[t^2]p_4 = 0$ (no real matrix certificate of any size by WMSv Theorem 1), and $[t^2] a_4 = -k$, so repairing $a_4$ with unshifted monomial factors $(x^2 + t)^\mu$ or $(x^4 - t^2)^\mu$ forces $\mu \ge k$ (matrix size $\ge 2 + 2k$), whereas $A_{k, k^2}$ has fixed size $3 \times 3$.
    - In the intermediate regime $k^2 < m < k^2 + k$ ($k \ge 2$, first example $E_{2, 5}$: $c_1 = 3 + 2t + 5t^2$, $c_2 = 2 + 2t + 14t^2$, not a rescaling of $E_{10}$), $[t^2]p_4 = 4(m - k^2) > 0$ (and $E_{2, 5}$ shows no support-closure failure for $n \le 20, nm \le 40$), yet $[t^2]a_4 = m - k^2 - k < 0$, so WMC Corollary 2 forbids any $\mathbb{N}[t]$ matrix certificate of any size, while $A_{k, m}$ certifies weight-multiplicativity at size $3 \times 3$.
- Also verified that $E(s) = 1 + (3a_0 + w + a_1)s + (2a_0^2 + a_0 w + 3w^2)s^2$ is weight-multiplicative over ANY commutative monoid semiring $\mathbb{N}[M]$ for arbitrary $a_0, a_1, w \in \mathbb{N}[M]$ with $a_0 a_1 = w^2$ (not requiring $a_0, a_1, w$ to be monomials), via $B = \begin{pmatrix} a_0 & 0 & a_0 \\ 0 & a_1 & a_1 \\ w & w & 0 \end{pmatrix}$ and $A = a_0 I + B$.
- Also proved general shift closure ($P_{\tilde E}(x) = P_E(x - a)$ for $a \in \mathbb{N}[M]$) for arbitrary degree $r \ge 1$ via positivity of $m_\lambda(x_1 + a, \dots, x_r + a)$ in the monomial basis.
- Note on census survivors #1–#9 under shift $x = 1 + y$: checked all 10 census survivors; #10 is the unique one whose $x = 1 + y$ shift keeps both $u_1, u_2 \in \mathbb{N}[t]$.

## Witness execution and verification

- Executed `python3 research/enrichment-and-transport/survivor-ten-shifted-removable-factor/witness.py`:
  - `checks=3227, failures=0, mutations_detected=5/5, elapsed=0.359s`
  - W1: supermultiplicativity and semigroup closure on 20 random $3 \times 3$ $\mathbb{N}[t]$ matrices (both monomial $w = t$ and non-monomial $w = 1 + t$, $d \in \{1, 2\}$), and distinct-rate separation across 5 factors for $k \le 48$.
  - W2: shift closure for $r = 2$ (WMS Example 8 shifted by $a \in \{1, t, 1+t, 2+t\}$, $k \le 20$) and $r = 3$ (non-alphabet cubic shifted by $a \in \{1, t, 1+t\}$, all $m_\lambda$ for $|\lambda| \le 9$); binomial identity for $k \le 200$.
  - W3: Leibniz permutation-expansion verification of $\det(yI - B) = Y(y)(y + t)$ and $\det(xI - A) = P_{10}(x)(x - 1 + t)$; explicit walk weights for $W_4$, $W_6$ and the two length-4 $t^2$-walks; exact trace checks for $B^m$ ($m \le 60$) and $A^k$ ($k \le 100$); explicit weighted $S_n$-sets $F_{E_{10}}[n]$ ($n \le 4$) confirming weighted cardinalities $(3 + t + t^2)^n$ and exact Burnside mark factorisation on every subgroup $L \le S_a \times S_b$ across all splits $a + b = n \le 4$.
  - W4: exact Leibniz characteristic polynomials, $[t]p_2$, $[t^2]p_3$, $[t^2]p_4$, $[t^2]a_4$, non-negativity of $p_n$ ($n \le 25$), and exhaustive non-existence of $2 \times 2$ $\mathbb{N}[t]$ certificates for $1 \le k \le 4$, $\max(0, k^2 - 2) \le m \le k^2 + 3$; bivariate $\mathbb{Z}[u, v]$ verification of Corollary 4.1 for both monomial $(u^2, uv, v^2)$ and non-monomial $(1 + u, (1 + u)v, (1 + u)v^2)$ through $n = 12$.
  - Mutations detected (5/5): M1 perturbed entry in $B$, M2 bipartite-semigroup mutant missing $W_6$, M3 omitted $-(1-t)^k$ correction, M4 sub-threshold $(k=2, m=3)$ negative $p_3$, M5 perturbed orbit multiplicity in $F_{E_{10}}[3]$.
