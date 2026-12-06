# Investigation Log: `enrichment-and-transport--noncommutative-newton-strahler`

- **Claim ID:** `enrichment-and-transport--noncommutative-newton-strahler`
- **Mechanism:** `nc-newton:two-sided-context-strahler`
- **Branch / Checkpoint:** `noncommutative-newton-strahler`
- **Base commit:** `7e5c9615ba426d2cc7b804ecf03cb0fe309b1114`
- **Target library record:** `library/laws/noncommutative-newton-strahler.md`

## 1. Frozen Question, Scope and Obligations (before substantive work)

### Bounded Question
Generalise the combinatorial Newton–Horton–Strahler correspondence to **noncommutatively $R$-weighted and valuation-graded multisort implicit species systems** $\vec{Y} = \vec{H}(\vec{X}, \vec{Y})$ with nilpotent (possibly nonzero) degree-$0$ Jacobian $\mathcal{J}_0$. Specifically:
1. Construct the **two-sided context matrix-spine isomorphism** in the enveloping algebra $M_d(R \otimes R^{\mathrm{op}})$ on jointly hereditary subspecies $\vec{B} \subseteq \vec{A}$, composing `one-hole-word-contexts` ($C(R) = R \times R^{\mathrm{op}}$, $\rho$) with `noncommutative-weights` (ordered substitution and two-sided chain rule).
2. Prove the **noncommutative Strahler correspondence** $(\vec{N}^{\mathrm{nc}})^k(\vec{0}) = \vec{S}_{\le k}$ and derive the **subtraction-free positive quadratic-remainder recurrence** for exact Strahler strata $\vec{T}_k = \vec{S}_{\le k} - \vec{S}_{\le k-1}$ and the Strahler-weighted generating system $\vec{A}_s = \sum_{k \ge 1} s^k \vec{T}_k$ (addressing `newton-iteration-strahler` §8).
3. Establish the **exact symmetry-vs-commutativity trichotomy** for recursive noncommutative Newton iteration: asymmetric recursive sorts ($H_i \to L$), cyclic semiregular sink sorts ($H_s \to 1 + C$, linearised via the cyclic derivative lift of `noncommutative-evaluation` §4), and commutative collapse ($R \otimes R^{\mathrm{op}} \to R$ for $H_i \to E$).
4. Establish the **exact valuation/weight-bounded contact & nilpotence criterion** (addressing `newton-iteration-virtual-species` §6): exact tropical Bellman–Ford quadratic weight-contact law, necessary and sufficient nilpotence of $\mathcal{J}_{v=0}(0)$, and failure of component-wise doubling.
5. Produce **sharp counterexamples** where scalar or commutative laws fail:
   - failure of one-sided (left/right) Newton on noncommutative weights with exact commutator error;
   - failure of non-joint (per-sort only) heredity yielding genuinely virtual noncommutative iterates;
   - obstruction to cyclic symmetry inside recursive cycles ($C \circ C \not\to 1 + C$) vs exact cyclic sink lift;
   - failure of valuation-contact when $\mathcal{J}_{v=0}(0)$ is non-nilpotent even with $J_0^{(X)} = 0$, contrasted with nonzero nilpotent $\mathcal{J}_{v=0}(0)$.

### Source Pins and Precedent Accounting
- **Admitted sources (pinned in `sources/registry.tsv`):**
  - `bll-2013` (SHA-256 `8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9`), via verified locators already pinned in the drawn-on library records: weighted species and multiplicativity (Def. 3.2, 3.3, 3.6, 3.8, 3.9, Table 3.1, Prop. 3.11, pp. 76–80; Ex. 3.7, pp. 96–97), multisort species and partial derivatives (§3.2, p. 89), derivative and chain rule (Def. 2.22, p. 43; Ex. 2.27, p. 45; Rem. 2.29, p. 46), contact (Def. 1.20–1.21, pp. 22–23).
  - `bll-1998` (CUP 1998, digital printing 2004): §1.4 (`C' = L`, `L' = L^2`, pp. 47–52 as checked in drawn-on records); Chapter 3 (§3.2 implicit species theorem p. 191, §3.3 quadratic iterative methods p. 222) is **not directly read** here and any claims about its exact wording remain `unknown`.
- **Drawn-on library records (pinned at `7e5c9615ba426d2cc7b804ecf03cb0fe309b1114`):**
  - `library/laws/newton-iteration-strahler.md`
  - `library/laws/newton-iteration-virtual-species.md`
  - `library/laws/noncommutative-weights.md`
  - `library/laws/noncommutative-evaluation.md`
  - `library/constructions/one-hole-word-contexts.md`
- **Non-admitted classical precedents (located bibliographically for novelty hygiene, not relied on as proofs):**
  - Décoste, Labelle, Leroux (1982), *Adv. Appl. Math.* 3, 407–416 (`bll-2013` [73]).
  - Labelle (1985), *J. Combin. Theory Ser. A* 40, 377–393.
  - Flajolet, Raoult, Vuillemin (1979), *Theor. Comput. Sci.* 9, 99–125; Viennot (1990; *Discrete Math.* 246, 2002, 317–329).
  - Esparza, Kiefer, Luttenberger (2010), *JACM* 57(6) (and *STACS* 2007); Esparza, Luttenberger, Schlund (*LATA* 2014).
  - Pivoteau, Salvy, Soria (2012), *J. Combin. Theory Ser. A* 119(8), 1711–1773 (arXiv:1109.2688).
  - Reps, Turetsky, Prabhu (2016, 2017), *POPL* 2016 / *ACM TOPLAS* 39(2) (*Newtonian Program Analysis via Tensor Product*).

### Frozen Proof & Accuracy Obligations and Effort Budget
- **Proof obligations:** Every natural isomorphism must supply explicit forward and inverse maps, mutual-inverse verification, weight preservation in arbitrary associative unital $R$, transport naturality, empty/boundary cases, and exact hypotheses. Every obstruction or counterexample must be explicitly constructed and verified without approximation.
- **Computational accuracy rule:** Exact rational / integer arithmetic in the free associative algebra $\mathbb{Q}\langle a, b, c, \dots \rangle$ and its enveloping algebra $R \otimes R^{\mathrm{op}}$, exact enumeration of labelled multisort weighted trees with explicit bijectivity and equivariance checks under $S_n$ generators, and exact comparison of:
  1. two-sided enveloping-algebra Newton iterates vs direct Strahler-filtered labelled tree inventories;
  2. subtraction-free positive quadratic-remainder strata $\vec{T}_k$ vs direct Strahler-$k$ tree inventories;
  3. cyclic-sink lift Newton vs direct trace-valued cyclic-root tree inventories in $R/[R, R]$;
  4. valuation-graded contact orders vs exact tropical Bellman–Ford recurrence;
  5. all counterexamples (one-sided commutator error, non-joint-heredity virtual negative coefficient, non-nilpotent valuation-0 loop, component-wise non-doubling).
- **Zero-tolerance rule:** All finite witness assertions must pass with 0 failures; any discrepancy triggers investigation and correction rather than suppression.
- **Finite effort budget:** Single coherent bounded investigation: build exact Python witness suite (`witness.py`), derive and verify all theorems and counterexamples, record reusable `findings.tsv`, write `library/laws/noncommutative-newton-strahler.md`, run `frontier.py check`, integrate cleanly via PR and exact-head merge, and depart cleanly.

## 2. Work Log

- **2026-12-06 (Entry & Freeze):** Verified zero overlap with live holds (`construction-discovery--multisort-newton-strahler` covers commutative multisort Newton–Strahler; `structural-identities--block-newton-substitution` covers block Newton and substitution). Acquired `enrichment-and-transport--noncommutative-newton-strahler`. Next: build exact noncommutative enveloping-algebra & labelled-tree witness script to stress-test all theorems and counterexamples before drafting the library record.
- **2026-12-06 (First witness run & discovery in §4b):** Ran `witness.py` (§1–§6). All checks in §1, §2, §3 and §4a passed immediately. In §4b, our first two per-sort-hereditary test candidates in $Y_0 = X_a + X_p Y_1 Y_0, Y_1 = X_b + X_q Y_0 Y_1$ (`B_0 = X_a + pba, B_1 = 0` and `B_0 = X_a + pqaba, B_1 = X_b`) had their negative $\Delta_0$ term cancel completely in $N^{\mathrm{nc}}(\vec{B})$ through degree 9 because the extra tree in $B_0$ had only *one* child outside $\vec{B}$, which was rescued by the linearisation $\mathcal{J}_{01}[\Delta_1]$. Analysis of the quadratic remainder predicted that a tree in $B_0$ with *two* missing cross-sort children must fail with a negative coefficient: switching to $Y_0 = X_a + X_p Y_1^2, Y_1 = X_b + X_q Y_0^2$ with $B_0 = X_a + X_p X_b^2, B_1 = 0$ immediately produced the exact hand-verifiable negative coefficient $-1$ on $q p b^2 p b^2 x^7$ ($+1$ from $H_1(\vec{B})$ minus $2$ from $\mathcal{J}_{10}[\Delta_0]$).
- **2026-12-06 (Full witness run including §7):** Added §7 (boundary cases $\vec{B} = \vec{A}$, $\vec{H}(\vec{X}, \vec{0}) = \vec{0}$, $1$-step solution of a linear $2$-sort noncommutative system with nonzero nilpotent $\mathcal{J}_0$, monotonicity on all comparable labelled $S_1$ hereditary classes, and exact verification of the noncommutative $2 \times 2$ Schur-complement Kleene star in $M_2(R \otimes R^{\mathrm{op}})$). Re-ran `witness.py`: **16,258 checks, 0 failures** (~17 s).
- **2026-12-06 (Record & findings):** Drafted `library/laws/noncommutative-newton-strahler.md` with complete proofs, explicit standing on every assertion, bibliographic positioning against classical precedents (Décoste–Labelle–Leroux 1982, Labelle 1985, Flajolet–Raoult–Vuillemin 1979, Viennot 2002, Esparza–Kiefer–Luttenberger 2010, Pivoteau–Salvy–Soria 2012, Reps–Turetsky–Prabhu 2016/2017), and open items. Recorded 9 rows in `findings.tsv` and delta `frontier/deltas/2026-12-06-enrichment-and-transport--noncommutative-newton-strahler.md`. Next: run `frontier.py check`, push branch, open PR, verify exact-head CI gates, merge, release lease, and depart cleanly.
