# The cone counter's short-complement route, repaired for letters of several pieces

- **id:** `lri-t0-repair`
- **kind:** realisation (a correction to [lyndon-row-inversion](lyndon-row-inversion.md)'s implementation of its Lemma 1.3, with proof, evidence and a cost comparison against [bivariate-seq-cyc](bivariate-seq-cyc.md)'s run-time switch).
- **notation:** As in [lyndon-row-inversion](lyndon-row-inversion.md). Below an inflation, Q = 1/(1 − R) on the cone rectangle has rows Q_a, a = 0..A − 1, packed in L-bit slots with Bq columns. For a group c (a maximal letter of the automaton's walk), S_{c, j} = (P_c Q)_j is the shifted sum of rows of Q from the steps of c. T_c (letters > c), E_c (letters ≤ c) and T₀ = T_c + E_c are letter series by rows: row a_T holds the letters with a_T pieces. *Directly at an inflation* means the Lyndon code's argument is the inflation itself. Then every letter has one piece (graded-restriction Lemma 1.2 a).
- **standing:** independently proved (Lemma 1.1, Proposition 1.2); the finite checks are computational evidence; the cost lines are observations on one machine. No second reader.
- **statement:** (1) A routed group's S_c must be placed under **every** row of T₀, not only under the rows of E_c. With that change, lyndon-row-inversion's short-complement route gives lyndon-bisection's G for letters with any number of pieces (Lemma 1.1). Packing stays exact (Proposition 1.2). (2) As integrated (#122), `lri.py` places S_c only under E_c's rows. Its G is wrong for every species checked whose cyclic code is below a deeper context: (C∘(X·L))_even∘A, (C∘C)_odd∘A and (C∘(X + X·X))_even∘A raise "necklace count not integral" by n = 7. It is right directly at an inflation, where T₀ and E_c both have the single row 1. (3) *Observation:* below deeper contexts the repaired route is no faster than switching the route off, as `biv.py` does (§3). So the repair matters for correctness, and the switch remains the default.
- **hypotheses:** those of [lyndon-row-inversion](lyndon-row-inversion.md) (and through it graded-restriction and lyndon-bisection): polya-sampling's expression language with ⊡ only at the argument x, guarded recursion, W[∅] = ∅, target orders below M².
- **sources:** no new source reading. Everything used is lyndon-row-inversion's own algebra (Lemmas 1.1–1.3 there), whose sources are recorded there; no priority is claimed.
- **dependencies:** [lyndon-row-inversion](lyndon-row-inversion.md) (lri.py, loaded unchanged; its §5 records the correction), [lyndon-bisection](lyndon-bisection.md) (lb.py, the oracle for G), [bivariate-seq-cyc](bivariate-seq-cyc.md) (biv.py, which found the defect and switches the route off; the oracle for unranks), [graded-restriction](graded-restriction.md). Evidence in [research/computational-realisation/lri-t0-repair/](../../research/computational-realisation/lri-t0-repair/) (`log.md`, `findings.tsv`, `t0.py`, `witness.py`, `witness-output.txt`: 17 checks, 2 failures of mis-set conditions, 264 s).

## 1. The route and its repair

lyndon-row-inversion computes Q_a = Σ_c Σ_{a_T} T_{c, a_T} S_{c, a − a_T} (its Lemma 1.1). For a group c whose E_c is short it uses T_c = T₀ − E_c, so that the long products with T₀ are shared by every routed group:

Q_a = Σ_{c direct} T_c S_c + Σ_{a_T ∈ rows(T₀)} T_{0, a_T} · (Σ_{c routed} S_{c, a − a_T}) − Σ_{c routed} Σ_{a_T ∈ rows(E_c)} E_{c, a_T} S_{c, a − a_T}.

**Lemma 1.1 (the route by rows).** *Independently proved.* The identity above holds for any letter series. `lri.py` computes the middle sum with a_T only over rows(E_c), and so omits exactly Σ_{c routed} Σ_{a_T ∈ rows(T₀) ∖ rows(E_c)} T_{c, a_T} S_{c, a − a_T}. *Proof.* T₀ = T_c + E_c letter by letter: a letter m ≠ c counts in exactly one of them, and the letter c with multiplicity a_m splits as (a_m − q_c − 1) + (q_c + 1), which is lri.py's `tail_rows`. So T₀ = T_c + E_c row by row, and rows(E_c) ⊆ rows(T₀). For one routed c, Σ_{a_T} T_{c, a_T} S = Σ_{a_T ∈ rows(T₀)} T_{0, a_T} S − Σ_{a_T ∈ rows(E_c)} E_{c, a_T} S. Summing over routed groups and exchanging the sums gives the identity. When the middle sum runs only over rows(E_c), a row a_T ∉ rows(E_c) loses T_{0, a_T} S_{c, a − a_T}, and there T_{0, a_T} = T_{c, a_T}. ∎

Directly at an inflation every letter has one piece, so rows(T₀) = {1}. E_c contains c, so rows(E_c) = {1} and the omitted sum is empty. That is why lyndon-row-inversion's witness, whose cyclic codes are all directly at an inflation, could not detect the defect. Below a deeper context (C at X·L, at C or at X + X·X below the inflation) letters have several pieces. Rows of T₀ above E_c's then carry letters greater than c, and the omitted terms are non-zero.

**Proposition 1.2 (exactness).** *Independently proved.* With the middle sum over every row of T₀, the packed computation returns the slots of Q_a. *Proof.* Every quantity is an integer polynomial in the slot base 2^L with non-negative coefficients before the subtraction. S_{c, j} is the same shifted sum as on the direct route. Each product is formed from operands reduced mod 2^{wL}, which determine the product mod 2^{wL}, and the result is shifted by the operands' valuations (whose low slots are true zeros). So acc − neg ≡ Σ_{b < Bq} Q_{a, b} 2^{bL} (mod 2^{Bq L}). Carries out of an overflowing intermediate slot move only upwards. Every true Q_{a, b} is non-negative and below 2^L by lyndon-row-inversion's Lemma 1.2. So the reduction mod 2^{Bq L} has exactly those slots. ∎ The routing test (E_c short against Bq) affects only cost, not values.

`t0.py` is `lri.py`'s `_G_rows` verbatim apart from this loop. Its header states the one change. `lri.py` itself and its evidence stay as integrated (correction recorded in lyndon-row-inversion §5).

## 2. Evidence

*Computational evidence* (`witness-output.txt`, 17 checks, 2 failures, 264 s; frozen rule in `log.md`). Oracles: lb.py's cone G; biv.py as integrated for unranks; lri.py's `_G_rows` where the defect cannot occur.
- **Q1:** on (C∘(X·L))_even∘A, during exhaustive unranks to n = 9, the repaired G equals lb.py's on all 87 906 graded calls, with 274 804 repaired terms. The rule also asked for at least 100 repaired terms on (L∘C)_odd∘A, and there are 0. **Failed as a condition, not as a difference.** That species' cyclic code is directly at an inflation (L sits above C), so the defect cannot occur there. Its 64 641 calls all agree.
- **Q1b:** with every group forced through T₀, there are 0 differences on 42 989 calls over three species.
- **Q1c** (added after the quick run, outside the frozen rule): (C∘C)_odd∘A, 62 393 calls with 0 differences and 87 545 repaired terms; (C∘(X + X·X))_even∘A, 37 966 calls with 0 differences and 46 679 repaired terms. lri.py's rule fails on 12 377 and 11 922 of the same calls.
- **Q2:** lri.py's rule on (C∘(X·L))_even∘A fails 981 of 5 803 calls to n = 7, all by raising.
- **Q3:** on lyndon-row-inversion's cyclic species with graded calls, the repaired G equals lri.py's with identical product counts and 0 repaired terms. The rule asked for graded calls on all five, and (C∘A)_even makes none (its restriction is outside the composition). **Failed as a condition.**
- **Q4:** composed with biv.py (its switch off, so the repaired route runs), the unranks of (C∘(X·L))_even∘A and (L∘C)_odd∘A equal biv as integrated at every rank to n = 9 and at 50 random ranks at n = 12, 16 and 20, and rank ∘ unrank = id.

## 3. Cost

*Observation (Q5, one machine with 4 cores, one run each; three random ranks per line, the same for both arms).* One unrank with biv's tables:

| species | n | direct route (biv's switch) | repaired T₀ route |
|---|---|---|---|
| (C∘(X·L))_even∘A | 30 | 1.08 s, 70 921 products | 1.15 s, 74 946 |
| (C∘(X·L))_even∘A | 40 | 3.42 s, 171 144 | 3.17 s, 149 200 |
| (C∘C)_odd∘A | 40 | 1.86 s, 54 523 | 1.92 s, 48 489 |
| (C∘(X + X·X))_even∘A | 40 | 0.61 s, 17 745 | 0.77 s, 19 966 |

Neither route wins consistently. lri.py's routing test counts only E_c's coefficients against Bq. A routed group now also pays a shift-and-add S_c for each extra row of T₀, and can add products where its own T_c rows are few.

## 4. Open and unknown

- *Open:* a routing test that weighs T₀'s extra rows against T_c's (the largest gain in the table above is about 7 %). Whether biv.py should load t0.py in place of its switch is a matter of cost only; both give the same G.
- *Reach of the defect* (observation, a search of `research/**/*.py` on master at c5d992a9): only lyndon-row-inversion's own witness and cost scripts and bivariate-seq-cyc's `biv.py`, witness and cost script load `lri.py`. The former use only species whose cyclic code is directly at an inflation. The latter carry the switch. No integrated count or rank was wrong.
- *Unknown:* whether the computational literature (not admitted) uses this complement trick, and in what form.
