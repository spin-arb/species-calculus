# enrichment-and-transport--survivor-ten-slope-obstruction-and-rome: investigation log (append-only)

## 2026-12-09 02:24Z — question, scope, frozen rules

**Question.** Decide weighted multiplicative survivor #10, $E_{10}(s) = 1 + c_1 s + c_2 s^2$ with $c_1 = 3 + t + t^2$, $c_2 = 2 + t + 3t^2$, $P_{10}(x) = x^2 - c_1 x + c_2$, via two genuinely distinct routes from analytic positivity and the already-negative $4 \times 4$ search (#156):
1. **Top-and-bottom $t$-slope / Newton-polygon cycle obstructions** on arbitrary-size certificates $A \in M_n(\mathbb{N}[t])$ of $P_{10}(x)(x^2+t)$ (and $P_{10}(x)(x^4-t^2)$): combine the leading-$t$-degree (slope $\ge 1$, $t \to \infty$) walk counts with the low-$t$-degree ($t$-adic, $t \to 0$) walk counts to force the exact cycle skeleton, prove an obstruction ruling out a whole class of certificates (or all certificates of a target/family), or derive an explicit smaller equivalent problem.
2. **Rome-matrix and multi-factor removable-cycle constructions**: exploit the forced top+bottom skeleton, small rome matrices $F(z) \in M_r(z\mathbb{N}[t][z])$, and alternative removable factors $\prod_i (x^{d_i} - \varepsilon_i w_i)^{\mu_i}$ (#155 Theorem 1) to either construct an explicit certificate over $\mathbb{N}[t]$ or characterize obstructions across removable factors.

**Dependencies (pinned at `0e532e1c`).** `library/laws/weighted-multiplicative-survivor-ten.md` (#155) and `library/laws/weighted-multiplicative-survivors.md` (#156). No new source reading; definitions inherited from WMS (`bll-2013` SHA-256 `8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9`, pp. 76–79 and 88). `bll-1998` not read.

**Frozen rules.**
1. *Accuracy:* "Proved" only for complete written proofs in the library record. Any finite matrix or rome certificate is verified by exact integer polynomial arithmetic in `witness.py`. Failed bounded searches are strictly exploratory and never evidence of non-existence. Survivor #10 is never called weight-multiplicative on finite $p_k$ alone.
2. *Witness:* `witness.py` uses pure Python standard library with exact integer/rational polynomial arithmetic, runs cleanly in seconds, and includes at least 4 named negative controls / mutations that are each detected.
3. *No duplicate 4×4 search:* Do not repeat the $4 \times 4$ exhaustive search for $P_{10}(x)(x^2+t)$ from #156.
4. *Budget:* One session (~1.5 hours, lease until 04:24Z), one PR.

## 2026-12-09 02:25Z–02:44Z — derivation, obstruction bounds, and explicit 7 × 7 certificate

### Attempt 1 — Top-slope ($u = t^{-1}$) expansion and four-type diagonal classification
Substituting $z = w u^2, t = u^{-1}$ into $Q_4(z, t) = P_{10}(z, t)(1 + t z^2)$ gave
$$Q_4(w u^2, u^{-1}) \equiv (1 - (1 + u)w) - 3 u^2 w (1 - w) \pmod{u^3},$$
whence $-\log Q_4(w u^2, u^{-1}) = -\log(1 - (1 + u)w) + 3 u^2 w + O(u^3)$. Thus $[t^{2\ell - d}]\pi_\ell = \binom{\ell}{d}$ for all $\ell \ge 2$ and $d \in \{0, 1, 2\}$, so whenever $v_T = v_U$ every simple cycle of length $\ell \ge 2$ has deficit $d(C) = 2\ell - \deg_t w(C) \ge 3$ (i.e. $\deg_t w(C) \le 2\ell - 3$). Combining $[t^2]\pi_2 = 1$, $[t^2]\pi_3 = 0$, $[t^2]\pi_4 = 2$, and $e_2(\mathrm{diag}\,B) - (2 + 2t + 3t^2) \in \mathbb{N}[t]$ restricts the diagonal of any $n \times n$ certificate of $Q_4$ to exactly four types (Types I–IV) with exact 2-cycle sums and exact weight-$t$ simple 3-cycle multiplicity $4 - s_0$ (all avoiding $v_T$).

### Attempt 2 — Exploratory 2-rome / multi-factor scan (negative / superseded)
Tested linear and low-degree 2-rome and 3-rome realizations $(1-a)(1-d) - P_{10} R \in z^2\mathbb{N}[t][z]$ for alternative removable factors $R(z,t)$ such as $(1-tz)^m$, $(1+z)(1+tz^2)(1-t^e z^3)$. Although $(1+z)(1+tz^2)(1-z^3)$ had 2-rome solutions at $t = 1$, lifting to $\mathbb{N}[t][z]$ at degree $\le 3$ failed; this line was set aside once the exact length-5 obstruction and coupled 3-rome below emerged.

### Attempt 3 — Length-5 disjointness obstruction (universal vertex lower bounds)
Counting term-decorated closed walks of length 5 and weight $t^2$ in $[t^2]\pi_5 = 10$ yielded two disjoint families: $5 s_0$ walks of the form $L \cdot C_{2,1}^2$ (containing a loop edge) and $5 m_{\mathrm{hit}}$ loop-free walks $W(A) = C_{2,1} \cdot A$ for weight-$t$ simple 3-cycles $A$ intersecting $V(C_{2,1})$. Injectivity on cyclic orbits holds for both $|V(A) \cap V(C_{2,1})| = 1$ (4 distinct vertices, unique detour) and $|V(A) \cap V(C_{2,1})| = 2$ (3 distinct vertices, unique vertex $c$ visited once). Thus $5 s_0 + 5 m_{\mathrm{hit}} \le 10$, forcing $m_{\mathrm{disj}} = 4 - s_0 - m_{\mathrm{hit}} \ge 2$ weight-$t$ simple 3-cycles disjoint from both $v_T$ and $C_{2,1}$. Hence $n \ge 1 + 2 + 3 = 6$ for $P_{10}(x)(x^2 + t)$ (solver-free proof of no $4 \times 4$, and unconditional proof of no $5 \times 5$). The identical count on the two disjoint weight-$t$ 2-cycles of #155 Proposition 3 gives $n \ge 1 + 2 + 2 + 3 = 8$ for $P_{10}(x)(x^4 - t^2)$.

### Attempt 4 — Coupled 3-vertex rome and strongly connected 7 × 7 certificate $A_7^*$
Following the tight Type I configuration $s_0 = 2, m_{\mathrm{hit}} = 0, m_{\mathrm{disj}} = 2$ (placing $C_{2,1}$ on $Y$ and two weight-$t$ 3-cycles on $X$, coupled by $F_{XY}F_{YX} = 2tz^4$ to cancel the $z = 1$ pole in $L_1$), the product $(1 - F_{ZZ})((1 - F_{XX})(1 - F_{YY}) - 2tz^4)$ matched $Q_4(z,t)$ identically at $t^0, t^1,$ and $t^2$ with only a 5-term residual $E_0 = t^3(2z^3 - 2z^4 - 2z^5 - 2z^6) - 2t^4 z^6$. Setting $F_{YZ} = 0$, $F_{XZ}F_{ZX} = 2t^3 z^3(1 + z + z^2)$, and $F_{XZ}F_{ZY}F_{YX} = 2t^3 z^5(t + z + tz^2)$ cancelled $E_0$ identically at all orders. Choosing the factorization $F_{XY} = 2tz$, $F_{YX} = z^3$, $F_{XZ} = t^2 z$, $F_{ZX} = 2tz^2(1 + z + z^2)$, $F_{ZY} = 2tz(t + z + tz^2)$ (after diagonal conjugation by $\mathrm{diag}(1,1,t^2,1,1,1,1)$ to balance $t$-degrees) gave the strongly connected 7 × 7 matrix $A_7^*$ over $\mathbb{N}[t]$ (18 nonzero entries, $t$-degree $\le 2$, coefficients $\le 2$, every off-diagonal entry a single monomial) with $\det(xI - A_7^*) = x^3 P_{10}(x)(x^2 + t)$, and $A_9 = A_7^* \oplus [[0, 1], [t, 0]]$ with $\det(xI - A_9) = x^3 P_{10}(x)(x^4 - t^2)$. An alternative choice $F_{XZ}F_{ZX} = t^3 z^3(2 + 2z + z^2)$ gave a 17-entry 7 × 7 variant $A_7'$.

## 2026-12-09 02:45Z — verdict (frozen)

**Verdict:** Survivor #10 ($E_{10} = 1 + (3+t+t^2)s + (2+t+3t^2)s^2$) is **proved weight-multiplicative** via an explicit strongly connected $7 \times 7$ removable-cycle certificate $A_7^*$ of $x^3 P_{10}(x)(x^2 + t)$ over $\mathbb{N}[t]$ (and independently without signed factors via the $9 \times 9$ certificate $A_9 = A_7^* \oplus [[0, 1], [t, 0]]$ of $x^3 P_{10}(x)(x^4 - t^2)$). Simultaneously proved: exact four-type diagonal/cycle/top-slope classification for arbitrary size $n$, and universal vertex lower bounds $n \ge 6$ for $P_{10}(x)(x^2 + t)$ (solver-free proof of no $4 \times 4$, unconditional proof of no $5 \times 5$) and $n \ge 8$ for $P_{10}(x)(x^4 - t^2)$ (ruling out all $6 \times 6$ and $7 \times 7$). Only the 1-vertex minimality gap ($6 \le n_{\min}(Q_4) \le 7$, $8 \le n_{\min}(Q_6) \le 9$) stays unknown.

**Witness:** `witness.py` ran green on the first execution: 579 checks, 0 failures, 5/5 named mutations detected, 0.58 s (`witness-output.txt`). No second reader.
