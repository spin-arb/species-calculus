# enrichment-and-transport--survivor-ten-positivity: investigation log (append-only)

## 2026-12-09 02:22Z — question, scope, frozen rules

**Question.** Decide weighted multiplicative survivor #10: $E_{10}(s) = 1 + c_1 s + c_2 s^2$ with $c_1 = 3 + t + t^2$, $c_2 = 2 + t + 3t^2$. By [weighted-multiplicative-species](../../../library/laws/weighted-multiplicative-species.md) Theorem 6, $F_{E_{10}}$ is weight-multiplicative iff $p_k(E_{10}) \in \mathbb{N}[t]$ for all $k \ge 1$.

**Context and pins.** Draws on `0e532e1c124dd9c5faca48e205b3d71e1487af0c:library/laws/weighted-multiplicative-survivor-ten.md` (#155) and `0e532e1c124dd9c5faca48e205b3d71e1487af0c:library/laws/weighted-multiplicative-survivors.md` (#156). #155 reduced the removable-cycle target to $P_{10}(x)(x^2 + t)$ (or a strongly connected certificate of $P_{10}(x)(x^4 - t^2)$); #156 ruled out $4 \times 4$ certificates of $P_{10}(x)(x^2 + t)$ via SMT over the complete finite box. Do not repeat the $4 \times 4$ search.

**Sources.** No new source reading; definitions are inherited from WMS (`bll-2013`, SHA-256 `8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9`, pp. 76–79 and 88) and WMC/WMSv/survivor-ten. `bll-1998` is not read; nothing is asserted about it.

**Routes to explore (distinct from #155 and #156).**
1. **Direct proof of $p_k(E_{10}) \in \mathbb{N}[t]$ for all $k \ge 1$ (without needing a matrix certificate)** — e.g. via exact algebraic/combinatorial decomposition, positive-recurrence or bivariate rational positivity, or a rigorous effective analytic/Cauchy-integral positivity theorem (exact rational/interval bounds for the interior rays + exact algebraic bounds for boundary $t$-degrees and $(2k - e)$-degrees + exact finite verification for $k \le K_0$). Also check for a counterexample if any $p_k$ has a negative coefficient.
2. **Removable-factor certificate construction or structural obstruction** — exploit $x^2 + t$ (or other removable factors under #155 Theorem 1) to either construct an explicit $\mathbb{N}[t]$-matrix certificate (e.g. size $\ge 5$, companion/block/rome construction) OR prove an obstruction ruling out a whole class of certificates (e.g. high-$t$ / reverse-$t$ layer structure, size-5 structural constraints, or rome-skeleton obstructions).

**Accuracy rule (frozen).**
- "Proved" only for a complete, gap-free mathematical proof written in the record, with every finite numerical or algebraic check certified by exact integer/rational arithmetic (no uncertified floating-point claims; if real inequalities are used, they must be proved algebraically or by rigorous exact rational interval arithmetic verified in `witness.py`).
- A matrix certificate counts as proved only once its characteristic polynomial identity is verified exactly over $\mathbb{Z}[t][x]$ in `witness.py`.
- Finite checks of $p_k \in \mathbb{N}[t]$ alone never prove weight-multiplicativity. Exploratory searches are labelled exploratory and are never evidence of non-existence.

**Witness rule (frozen).**
- `research/enrichment-and-transport/survivor-ten-positivity/witness.py`: pure Python standard library, exact integer/rational (`fractions.Fraction`) arithmetic, self-contained, fast (under 60 s).
- Must include at least 3 named negative controls / mutations that fail when perturbed.

**Budget.** One session (up to ~90 min; lease until 04:22Z), one coherent PR.

## 2026-12-09 02:23Z — attempt 1: direct positivity via doubling identities (SUCCESS)

Checked $p_k(E_{10})$ for $k \le 80$ and necklace components $a_c$ of $P_{10}(x)(x^2 + t)$ for $c \le 80$ (all non-negative; $p_k(E_{10})$ has strictly positive coefficients for every $5 \le k \le 80$).

Observed that for any degree-2 polynomial $E(s) = 1 + c_1 s + c_2 s^2$ over any commutative monoid ring $\mathbb{Z}[M]$, the power sums obey the exact doubling identities
$$p_{2k} = p_k^2 - 2 c_2^k, \qquad p_{2k+1} = p_k p_{k+1} - c_1 c_2^k.$$
Because coefficientwise non-negativity in $\mathbb{Q}[M]$ is closed under addition and multiplication, any polynomial minorant $B \in \mathbb{Q}_{\ge 0}[M]$ with $B^2 \ge c_2$, $\gamma \ge 2$, and $(\gamma^2 - \gamma) B \ge c_1$ propagates the bound $p_k \ge \gamma B^k$ from the finite window $K_0 \le k \le 2 K_0 - 1$ to all $k \ge K_0$ by strong induction (record Theorem 1).

Testing rational quadratic minorants on survivor #10 immediately succeeded:
- $B(t) = (32 + 7t + 18t^2)/20$, $\gamma = 5/2$, $K_0 = 28$ ($k \le 55$);
- refined over smaller denominators to $B(t) = (19 + 4t + 11t^2)/12$, $\gamma = 5/2$, $K_0 = 25$ ($k \le 49$, record Corollary 3).

Tested the same theorem on all ten census survivors #1–#10 of WMS §7: all ten admit explicit doubling-minorant certificates with $K_0 \le 31$ (record Proposition 4), including #1 ($K_0 = 8$) and #10 ($K_0 = 25$).

Derived the sharp necessary condition over $\mathbb{N}[t]$ (record Proposition 2): for non-square $E$ with $c_2 \neq 0$, a doubling minorant forces $\Delta(t) = c_1(t)^2 - 4c_2(t) > 0$ for all real $t > 0$ (via $p_k p_{k+2} - p_{k+1}^2 = c_2^k \Delta$), and forces $\gamma = 2$ whenever $\Delta(0) = 0$ with $c_2(0) > 0$. Explicit limitation witness: $E(s) = (1 + s)(1 + ts)$ has $p_k = 1 + t^k \in \mathbb{N}[t]$ but $\Delta(1) = 0$, so no doubling minorant exists.

## 2026-12-09 02:27Z — attempt 2: algebraic obstructions and forced structure for $P_{10}(x)(x^2 + t)$

Although survivor #10 is now decided, investigated the removable-factor target $P_{10}(x)(x^2 + t)$ (and $P_{10}(x)(x^4 - t^2)$) algebraically without any SMT solver (`z3` is not installed here, and algebraic proofs are unconditional):

1. **Deleted-$v_T$ minor identity (record Theorem 5):** Exploiting $[t^1] e_4(P_{10}(x)(x^2 + t)) = 2$ together with $[t] N_1 = 1$, $[t] N_2 = 2$, $[t^2] N_3 = 0$, $[t^2] N_4 = 2$ and $e_3(B_0) = 0$ gives the exact identity
   $$[t^1] e_4(B^{(-v_T)}) = 2 + m_{3,0}^{(v_T)} + m_{4,t}^{(v_T)} \ge 2$$
   for every $n \times n$ certificate $B$ of $x^{n-4} P_{10}(x)(x^2 + t)$. For $n = 4$, $B^{(-v_T)}$ is $3 \times 3$, so $e_4(B^{(-v_T)}) = 0 < 2$: this gives a six-line, solver-free proof of #156 Proposition 4.3 (Corollary 5.1) and a general cycle-cover lower bound for all $n \ge 5$ (Corollary 5.2).
2. **High-$t$ deficit generating function (record Proposition 6):** Setting $t = 1/u$, $z = u^2 w$ gives $-\log P_{10}(u^2 w, 1/u) \equiv -\log(1 - w - uw) + 3 u^2 w + 2 u^3 w^2 / (1 - w) \pmod{u^4}$, proving $[t^{2k}] N_k = 1$, $[t^{2k-1}] N_k = k$, $[t^{2k-2}] N_k = \binom{k}{2}$ ($k \ge 2$), and $[t^{2k-3}] N_k = \binom{k}{3} + 2k$ ($k \ge 3$) for both targets. When $v_U = v_T$, $\{U, T\}^k$ exhausts deficit $\le 2$, forcing $v_U = v_T$ to lie on **no 2-cycle of any weight** and forcing every 3-cycle through $v_U = v_T$ to have weight **exactly $t^3$** (at most 2 in the graph). When $v_U \neq v_T$, there is a unique weight-$t^3$ 2-cycle.
3. **Exploratory check on $5 \times 5$ layer-1 vs layer-2 (outside the record):** Enumerating abstract $(A, B, C, D)$ decompositions of $L_1(z) - z = z^2(1 + 2z)/(1 - 2z)$ on the diagonal $(2, 1, 0, 0, 0)$ skeleton against the $t^2$-layer lower bound still leaves many surviving abstract channel profiles, so layer-1 + layer-2 alone does not obstruct $n = 5$; existence of a certificate at $n \ge 5$ remains *unknown*.

## 2026-12-09 02:35Z — verdict (frozen)

**Decided:** Survivor #10 ($E_{10} = 1 + (3 + t + t^2)s + (2 + t + 3t^2)s^2$) is **weight-multiplicative**, unconditionally proved by Theorem 1 + Corollary 3 with $B(t) = (19 + 4t + 11t^2)/12$, $\gamma = 5/2$, $K_0 = 25$. All ten census survivors of WMS §7 are now proved weight-multiplicative (and uniformly settled by Theorem 1 in Proposition 4).

**Also proved:** Proposition 2 (necessary condition $\Delta(t) > 0$ on $t > 0$ and limitation witness $(1 + s)(1 + ts)$); Theorem 5 and Corollaries 5.1–5.2 (deleted-$v_T$ minor identity and six-line solver-free proof that no $4 \times 4$ certificate of $P_{10}(x)(x^2 + t)$ exists); Proposition 6 (high-$t$ deficit formulas for all $k$ and forced structure at $v_U$).

**Witness:** `python3 research/enrichment-and-transport/survivor-ten-positivity/witness.py` — 711 checks, 0 failures, 5/5 named mutations detected, 0.39 s (`witness-output.txt`). Pure Python stdlib, exact integer and rational arithmetic.

**Handoff:** Update pointers in `weighted-multiplicative-species.md`, `weighted-multiplicative-survivors.md`, and `weighted-multiplicative-survivor-ten.md` (untouched here to avoid conflicts with concurrent holds). Remaining open questions: whether $P_{10}(x)(x^2 + t)$ or $P_{10}(x)(x^4 - t^2)$ has an $\mathbb{N}[t]$-matrix certificate at some size $n \ge 5$ (weighted Kim–Ormes–Roush), and whether a converse to Proposition 2 holds for irreducible degree-2 polynomials with $\Delta(t) > 0$ on $t > 0$. No second reader.
