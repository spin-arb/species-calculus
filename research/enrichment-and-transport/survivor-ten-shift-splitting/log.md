# enrichment-and-transport--survivor-ten-shift-splitting: investigation log (append-only)

## 2026-12-09 02:27Z: question, scope, frozen rules

**Question.** Run `20261209T021728Z-5f8543` (preference: deciding weighted multiplicative survivor #10, reading #155 and #156).
Survivor #10 is $E_{10}(s) = 1 + c_1 s + c_2 s^2$ with $c_1 = 3 + t + t^2$, $c_2 = 2 + t + 3t^2$, $P_{10}(x) = x^2 - c_1 x + c_2$.
PR #155 (`library/laws/weighted-multiplicative-survivor-ten.md`) reduced the removable-cycle target $P_{10}(x)(x^4 - t^2)$ to the smaller degree-4 target $Q_{10}(x) = P_{10}(x)(x^2 + t)$, and PR #156 (`library/laws/weighted-multiplicative-survivors.md` §4.1) ruled out $4 \times 4$ certificates over $\mathbb{N}[t]$ for $Q_{10}(x)$ by an uncertified SMT search.

Our distinct route (checked against live holds on origin):
1. **Structural obstructions for whole classes of $\mathbb{N}[t]$-certificates of $Q_{10}(x) = P_{10}(x)(x^2 + t)$ across ALL matrix sizes $n$:** analyze the $t=0$ skeleton $B_0$ ($\det(I - z B_0) = (1-z)(1-2z)$), the $t^1$- and $t^2$-layers, and **walk-counting / trace / strong-connectivity / block-structure constraints** (e.g., whether a reducible $B_0$ or bounded $t$-degree or specific $B_0$-skeleton class is obstructed at arbitrary $n$, or whether a structural invariant blocks $Q_{10}(x)$ outright).
2. **Constructive shift-equivalence, state-splitting, and unimodular similarity over $\mathbb{Z}[t]$:** starting from $4 \times 4$ companion/block matrices over $\mathbb{Z}[t]$ with characteristic polynomial $Q_{10}(x)$ (and also non-diagonal / irreducible $B_0$ skeletons), apply elementary state splittings ($A = RS \mapsto SR$), elementary unimodular conjugations ($E_{ij}(f) M E_{ij}(-f)$), and exact symbolic-dynamics reductions to either construct an explicit $\mathbb{N}[t]$-matrix certificate of $Q_{10}(x)$ (of size $n \ge 5$) or derive a sharper necessary condition / smaller equivalent reduction.

**Sources & pins.** No new source reading; builds on definitions pinned at `0e532e1c124dd9c5faca48e205b3d71e1487af0c`:
- `library/laws/weighted-multiplicative-species.md` (WMS; `bll-2013` pp. 76–79, 88, SHA-256 `8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9`)
- `library/laws/weighted-multiplicative-certificates.md` (WMC)
- `library/laws/weighted-multiplicative-survivors.md` (WMSv)
- `library/laws/weighted-multiplicative-survivor-ten.md` (WM10)
`bll-1998` is not read; nothing is asserted about it.

**Hypotheses.**
- For $r = 2$, $F_E$ is weight-multiplicative iff $c_2 \in \mathbb{N}[t]$ and $p_k(E) \in \mathbb{N}[t]$ for all $k \ge 1$ (WMS Theorem 6).
- Any matrix $B \in \mathbb{N}[t]^{n \times n}$ with $\det(xI - B) = x^{n-4} P_{10}(x)(x^2 + t)$ certifies $F_{E_{10}}$ weight-multiplicative (WM10 Theorem 1 & Proposition 2).

**Accuracy rule (frozen).**
- "Proved" only for a complete mathematical proof written in the record (and where it uses finite algebraic identities, verified exactly over $\mathbb{Z}[t]$ in `witness.py`).
- Any constructed matrix certificate must have its characteristic polynomial $\det(xI - B) = x^{n-4} P_{10}(x)(x^2 + t)$ (or $x^{n-d} P_{10}(x) \prod(x^{d_i} - \varepsilon_i w_i)^{\mu_i}$ satisfying WM10 Theorem 1) verified **exactly** over $\mathbb{Z}[t]$ by two independent algorithms (e.g., Faddeev–LeVerrier / Berkowitz AND direct evaluation/interpolation or determinant expansion).
- Failed heuristic searches are exploratory and are never presented as proof of non-existence. Only exact algebraic/combinatorial proofs or exhaustive verified enumerations count as obstructions.
- Every assertion in the library record carries explicit standing.

**Witness rule (frozen).**
- `research/enrichment-and-transport/survivor-ten-shift-splitting/witness.py`: pure Python 3 standard library only, exact integer polynomial arithmetic, self-contained, fast (target $< 30$ s), with explicit named mutations/negative controls that must be detected.

**Finite effort budget.**
- Lease until `2026-12-09T04:57:22+00:00` (~2.5 hours). Target completing investigation, proofs, witness, library record, delta, and clean integration within ~90 minutes.

## 2026-12-09 02:55Z: sync to origin/master, exact state amalgamation, and universal spectral-residue obstructions

Fast-forwarded branch `enrichment-and-transport/survivor-ten-shift-splitting` cleanly to `a13775301d09d8f2c82fe3f1543cbcd9966c2829` (incorporating PRs #157–#162). PR #161 (`weighted-multiplicative-survivor-ten-slope-rome.md`) and PR #162 (`weighted-multiplicative-realizability-obstructions.md`) settled survivor #10 weight-multiplicative, proved universal $\mathbb{N}[t]$ lower bounds $n \ge 6$ for $P_{10}(x)(x^2 + t)$ and $n \ge 8$ for $P_{10}(x)(x^4 - t^2)$, and built a strongly connected $7 \times 7$ certificate $A_7^*$ (plus 17-entry variant $A_7'$) and $9 \times 9$ certificate $A_9$, explicitly leaving open the 1-vertex minimality gaps ($6 \le n_{\min} \le 7$ and $8 \le n_{\min} \le 9$) in #161 §4 and $5 \times 5$ over $\mathbb{R}_{\ge 0}[t]$ in #162 §5.

**Exploratory dead ends (discarded, not presented as obstructions):**
- Heuristic/annealing searches on $6 \times 6$ single-monomial templates missed $A_6^*$ because row 1 has two-term entries $2t + 4t^2$ and $2t + 2t^2$.
- Simple one-way $4 \times 4$ rome couplings for a *strongly connected* $8 \times 8$ certificate of $P_{10}(x)(x^4 - t^2)$ were blocked by $(1 - tz^2)$ divisibility and $\Delta_{XY}(1,1) = +2 > 0$; strongly connected $8 \times 8$ remains *unknown*.
- Large-$M$ $E_{M, 2M+d}$ parameter family passed finite $p_k \in \mathbb{N}[t]$ ($k \le 30$) checks but was not proved weight-multiplicative for all $k$, so no claim is made about its all-$k$ weight-multiplicativity; Theorem 4 is proved in full generality for all $r = 2$ polynomials instead.

**Proved results (all in `library/laws/weighted-multiplicative-shift-splitting.md`):**
1. **Theorem 1 & Corollaries 1.1–1.2 (exact state amalgamation and exact minimum sizes $n_{\min} = 6$, $n_{\min} = 8$):** Both $A_7^*$ and $A_7'$ satisfy $\mathrm{Row}_1 = 2\,\mathrm{Row}_5 + \mathrm{Row}_6$, factoring over $\mathbb{N}[t]$ as $A_7^* = RS$, $A_7' = RS'$. Amalgamating $SR = S'R$ yields the exact same strongly connected $6 \times 6$ matrix $A_6^*$ over $\mathbb{N}[t]$ (16 nonzero entries, $t$-degree $\le 2$, coefficients $\le 4$) with $\det(xI_6 - A_6^*) = x^2 P_{10}(x)(x^2 + t)$, verified by both $6! = 720$ Leibniz expansion and Faddeev–LeVerrier over $\mathbb{Z}[t]$ plus traces $k \le 40$. Combined with #161/#162 lower bounds, **$n_{\min}(P_{10}(x)(x^2 + t)) = 6$** and **$n_{\min}(P_{10}(x)(x^4 - t^2)) = 8$** (via $A_8^* = A_6^* \oplus [[0, 1], [t, 0]]$) over $\mathbb{N}[t]$.
2. **Proposition 1.3 (rank-5 vs Puiseux rank-6 barrier of $A_6^*$):** $\operatorname{rank}_{\mathbb{Q}(t)}(A_6^*) = 5$ ($2 c_5 + t c_2 = 2 c_1 + c_4$), and for every real $t \ge 0$, $A_6^*(t)$ has pointwise non-negative real rank $5$ and amalgamates to an explicit $5 \times 5$ non-negative matrix $A_5^\pm(t)$ with $\det(x I_5 - A_5^\pm(t)) = x P_{10}(x)(x^2 + t)$ (glued continuously at $t = 1$ to $A_5(1) \in \mathbb{N}^{5 \times 5}$). Yet over $\mathbb{R}_{\ge 0}[t^{\pm 1/m}]$ (every $m \ge 1$), $A_6^*$ has non-negative rank $6$ and admits no $5 \times 5$ amalgamation.
3. **Theorem 2 (universal complex nilpotent-index obstruction):** Every $B(t) \in \mathbb{C}[t]^{n \times n}$ of any size $n$ realizing $x^{n-4} P_{10}(x)(x^2 + t)$ has $\operatorname{tr}(N B_1) = -1 \neq 0$, hence $\nu(B_0) \ge 2$ and $\operatorname{rank}(B_0) \ge 3$.
4. **Theorem 3, Lemma 4.1, Theorem 4, Corollaries 4.2–4.3 (universal spectral-residue identities & sharp rank-2 obstruction for all unshifted multipliers $R \in 1 + t\mathbb{C}[z, t]$):** Exact $R$-independent $[t^2]$ residue identities at $z = 1/a, 1/b$; sharp elementary rank-2 inequality $\gamma \ge -(a s_a - b s_b)^2/(4ab)$ via $\operatorname{tr}((A_0 A_1)^k) \ge 0$ (equality attained at $\gamma = -2$ on explicit $3 \times 3$ pair); rank-2 bound $a C_1 \ge -2 s_a^2/a - (a s_a - b s_b)^2/(4 a^2 (a - b))$ and general-$\nu$ bound $\nu(A_0) \ge \lceil -a^2 C_1 / s_a^2 - a/(a-b) - 1 \rceil$, $n \ge 2 + \nu(A_0)$. Among the four distinct-positive-root census survivors (#7, #8, #9, #10), **only** #10 violates the rank-2 bound ($-3/2 < -5/4$), whereas #7, #8, #9 pass and all have $\nu(A_0) = 1$ certificates in WMC Proposition 3. Thus **no** $A(t) \in \mathbb{R}_{\ge 0}[t]^{n \times n}$ of any size realizing $P_{10}(z, t) R(z, t)$ ($R \in 1 + t\mathbb{C}[z, t]$) can have diagonalizable $A_0$; and $\nu(A_0) = 2$ obeys the zero-slack rigidity identity $4(\ell_2^T A_2 r_2) + 2 c_0 + c_1 + \gamma = 0$.
5. **Proposition 5 (one-way $3 \times 3$ rome classification):** $F_{XZ} = 0$ (or $F_{ZX} = 0$) is impossible over $\mathbb{N}[z, t]$ ($Q_3(1) = -4 < 0$); $F_{YZ} = 0$ (or $F_{ZY} = 0$) forces $p_5 \in \{1, 2\}$, whose two minimal branches ($A_7'$ and $A_7^*$) both amalgamate to $A_6^*$.

## 2026-12-09 03:27Z: witness execution and frozen verdict

- Executed `python3 research/enrichment-and-transport/survivor-ten-shift-splitting/witness.py` -> `witness-output.txt`: **539 checks, 0 failures, elapsed 0.327 s**, all 6 named mutations `M1`–`M6` detected.
- Frozen accuracy and witness rules satisfied in full: every theorem/proposition/corollary has a complete written proof in `library/laws/weighted-multiplicative-shift-splitting.md`; `A_6*` verified by two independent exact algorithms (`6!` Leibniz and Faddeev–LeVerrier over $\mathbb{Z}[t]$) plus traces $k \le 40$; explicit standing marked on every claim; remaining open questions (strongly connected $8 \times 8$ for $Q_6$; general $5 \times 5$ over $\mathbb{R}_{\ge 0}[t]$ for $Q_4$; infinite family realizing arbitrarily large forced $\nu(A_0)$) marked *unknown*.
- **Verdict (frozen):** **done**. Ready for `frontier.py check`, PR, exact-head merge, hold release, and clean departure.
