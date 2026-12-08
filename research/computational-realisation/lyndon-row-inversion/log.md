# lyndon-row-inversion: the cone counter's row products, and the counts past n ≈ 150

Investigation `computational-realisation--lyndon-row-inversion`, mechanisms `lyndon-cone-row-inversion`, `inflated-count-recurrence`. Append-only. Draws on [lyndon-bisection](../lyndon-bisection/) and [graded-restriction](../graded-restriction/) at b64dc295.

## Question, plan and rule (2026-12-08, 07:15Z; rule for the witness frozen 07:33Z, after the profile and a first prototype, before any witness run)

**Question.** [lyndon-bisection](../../../library/realisations/lyndon-bisection.md) §4 left two items open: (a) the cone counter's inversion of 1 − R costs about A²/2 big-integer row products (A = k + 1); would a relaxed or Newton inversion over the rows make that near-linear in A? (b) Past n ≈ 150 the counts of C_odd∘A, not the unrank, dominate. Can either be made faster with every value unchanged?

**Plan.** Profile both before choosing a remedy (lyndon-bisection's lesson: its planned bisection turned out to be the wrong target). For (a), weigh Newton/relaxed inversion against the arithmetic actually available (CPython int) and against structure in R itself. For (b), find the dominant term of the count recurrences below the inflation.

**Frozen accuracy and completeness rule.** Oracle: lyndon-bisection's lb.py as integrated (`lri.ON = False`), checked there against graded-restriction, operation-types and typegen; polya-recursive-sampling's Cyc._d_terms for divisor lists.
- (Q1) same Lyndon bijection: for lyndon-bisection's five graded cyclic species, the new unrank equals the old at every rank to n = 9 where t_n ≤ 20 000 and at 200 random ranks at n = 12, 16, 20; for C_odd∘A also 20 random ranks at n = 40 and 10 at n = 60 (larger rectangles, many groups); rank ∘ unrank = id on all of them.
- (Q2) the new G equals lb.py's cone G on every call made during Q1 (at least 1000 calls). (Q2b) Each route of the row step (direct tails; T₀ minus short E_c) alone gives the same types at five random ranks at n = 50, and each is actually exercised.
- (Q3) the divisor loop: Cyc._d_terms returns the identical list (same entries, same order) on every call during the counts of C, C∘(X + X), E∘C, C∘A to n = 30 and the five graded cyclic species to n = 40 (at least 1000 calls), and all counts equal.
- (Q4) deliberately wrong rules are each detected by count or unrank differences or a raised assertion: merging groups that differ only in rank, dropping a prefix's y-shift, cutting each product one degree short, a slot width below the bound, the sign of the E route, dropping a divisor, a wrong totient.
- (Q5) cost (observation, one machine): C_odd∘A counts and one unrank at the same random rank as the earlier cost lines, lb.py against this module at n = 80, 120, 160, and this module up to n = 240.
Finite checks are evidence; the proofs establish. A failure is recorded, not retried unchanged.

**Sources.** No new source reading. Standard computer algebra (Kronecker substitution, triangular series inversion) as in lyndon-bisection; proofs in the record.

**Budget.** About two hours of session time (hold to 10:15Z); witness under 5 minutes.

## Attempts

### Attempt 1 (07:15–07:33Z): profiles, and the remedy for (a)

- *Unrank profile* (lb.py, one unrank of C_odd∘A at n = 120, the cost.py rank): 21.6 s of 26.3 s under cProfile is G's own time; instrumented, 20.9 s of it is the row loop of Q = 1/(1 − R) (34 rows × 88 columns, slot width L = 320 bits; 191 calls). Building R, the slot bound and W together take about 1 s.
- *Newton/relaxed weighed and not taken.* `mulbench.py`: CPython multiplies ints by Karatsuba; one product of h·N bits costs 1.5× (h = 2) to 9× (h = 32) the h separate products of N = 30 000 bits, and decimal's number-theoretic transform overtakes int only near 10⁶ bits, while the rows met here are below 10⁵ bits. Newton and relaxed inversion win by batching rows into fewer, larger products, so in this arithmetic they would cost more, not less. Recorded as the reason, not tried.
- *Structure in R instead.* R is read off one walk of type-ranking's automaton: at step i (prefix order o_i, state maximal letter M_i) it accepts every letter greater than M_i. So R = Σ_i z^{o_i} T_{M_i} with T_c the tail of the letter series above c, and Q = 1 + Σ_c T_c·(P_c Q), P_c = Σ_{i: M_i = c} z^{o_i}. P_c Q is shifts and additions of rows; each row of Q costs one product per distinct maximal letter (about 10 at n = 120) instead of one per row of R (up to 34). Products are cut to the degrees that reach the rectangle (valuations), and the slot width is the proved A·max ℓ_t bound. First prototype: unrank n = 120 20 s → 4.7 s; checked against lb.py's G on every call at n = 40 and 80.
- *Short complements.* T_c = T₀ − E_c with E_c the letters ≤ c; when E_c is short, Σ_c T_c S_c = T₀(Σ S_c) − Σ E_c S_c turns several long products into one long and several short ones. n = 120 4.7 → 2.7 s. The routing threshold (E_c at most Bq/4 coefficients) was chosen from a sweep of 1, 2, 4, 8, ∞ at n = 120 and 200, which was flat between 2 and 8 (2.5–3.0 s, 11.4–12.2 s) and worse at ∞ (4.6, 16.8 s).

### Attempt 1, (b): the counts

- *Counts profile* (n = 160, under cProfile 113 s): 69 s in polya's `phi(d)` (a d-term gcd sum: 160 million gcds) and most of the rest in Cyc._d_terms' scan of every d ≤ N for divisors, N up to 160·256. Remedy: the same list from a cached divisor list and a factorisation totient. n = 160 counts 26 → 3.7 s. What dominates afterwards (n = 200 profile) is graded.py's memoised node overhead (coef, infl_of, reachable over about n³ candidate terms), not arithmetic: left open.

### Attempt 1, witness

- *Quick run (07:36Z, before the full run):* three of seven wrong rules went undetected. (i) The divisor and totient caches were not cleared by `reset()`, so mutations installed after the first counts never took effect: a bug in the harness of this module, fixed (`reset()` now clears them). (ii) "phi-off" (+1 at multiples of 4) was swallowed by the floor division in c_n at n ≤ 12: replaced by a stronger wrong totient (n − 1 for n > 2). (iii) Cutting each product one degree short was invisible because Q's top degrees are never read: R has y-valuation ν > 0 whenever every letter of order 1 is below every M_i. This is a further fact, proved as Lemma 1.1(b) of the record: Q is needed only below degree Bq = B − ν; the code now computes only that much (no measurable gain at C_odd∘A), and the one-short cut then is detected. A further wrong rule (ν one too large) added.
- *Full runs* (`witness-output.txt`): the first full run passed (224 checks, 0 failures, 172 s); route counters were then added to Q2b so that each route is shown to be exercised, and the second full run, kept as the transcript, has 227 checks, 0 failures, 167 s.
- *Cost* (`cost-output.txt`; the first full witness ran on another core at the same time; 4 cores): C_odd∘A one unrank n = 120 22.9 s (lb.py, this run) → 2.9 s; n = 160 counts 29.3 → 3.8 s; n = 240 reached, counts 11.1 s, one unrank 20.2 s.
