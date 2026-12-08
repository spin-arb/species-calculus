# lri-t0-repair: lyndon-row-inversion's T₀ route below deeper contexts

Investigation `computational-realisation--lri-t0-repair`, mechanism `lri-t0-route`. Append-only. Draws on [lyndon-row-inversion](../lyndon-row-inversion/) and [bivariate-seq-cyc](../bivariate-seq-cyc/) at c5d992a9.

## Question, plan and rule (2026-12-08, 10:58Z; rule frozen 11:02Z, after one probe of the repaired route, before any witness run)

**Question.** [bivariate-seq-cyc](../../../library/realisations/bivariate-seq-cyc.md) §3 found that lri.py's short-complement route (T_c S = T₀ S − E_c S, its Lemma 1.3) adds T₀'s rows only under the rows E_c has, so below a deeper context, where letters have several pieces, G is wrong; biv.py repairs this at run time by switching the route off there. Is the route itself correct once the shared sum runs over every row of T₀, and is it then worth keeping below deeper contexts against the direct route biv.py falls back to? lyndon-row-inversion's record must also carry the hypothesis (bivariate-seq-cyc §3 asks for that).

**Plan.** t0.py: lri.py's `_G_rows` verbatim except the loop of a routed group, which places S_c under every row of T₀ and subtracts E_c S_c only on E_c's rows. Prove it (the identity is lri's Lemma 1.3 read by rows). Compare against lb.py's cone G, compose with biv.py, measure. Record a correction beside lyndon-row-inversion's Lemma 1.3 and Theorem 1.4, not a rewrite.

**Probe before freezing (10:59Z).** With t0.py and no tables, every graded G call during the exhaustive unranks to n = 9 of (C∘(X·L))_even∘A (87 906 calls), (L∘C)_odd∘A (64 641) and C_odd∘A (7 756) equals lb.py's cone G, with routed groups present (25 528 routed of 131 058 groups at n = 9 for the first).

**Frozen accuracy and completeness rule.** Oracle: lb.py's cone counter (`lri._cone_G`, i.e. lri.ON = False), checked upstream; biv.py as integrated (with its direct-route switch) for unranks; lri.py's `_G_rows` for the species where the defect cannot occur.
- (Q1) with t0.py, G equals lb.py's G on every graded call made during the exhaustive unranks (rank ∘ unrank = id) to n = 9 where t_n ≤ 20 000 for (C∘(X·L))_even∘A and (L∘C)_odd∘A, and on each the repaired terms (S_c placed under a T₀ row that E_c lacks) occur at least 100 times.
- (Q1b) the same with every group forced through T₀ (EFRAC raised so the shortness test always passes), on the same two species and C_odd∘A to n = 8: zero differences.
- (Q2) the defect reproduced: lri.py's rule ("e-rows-only") on (C∘(X·L))_even∘A, same calls, differs from lb.py's G or raises.
- (Q3) directly at an inflation nothing changes: on lyndon-row-inversion's five cyclic species, exhaustive unranks to n = 8 (t_n ≤ 20 000), t0's G equals lri.py's on every call, the repaired terms occur 0 times and the product counts are equal.
- (Q4) composition: t0 imported before biv, with biv's run-time switch off (`biv.OFF = {"lri-fix"}`), unranks of the two species equal biv as integrated (types, with M erased) at every rank to n = 9 (t_n ≤ 20 000) and at 50 random ranks at n = 12, 16, 20; rank ∘ unrank = id.
- (Q5) cost (observation, one machine): for the two species, one unrank at the same random ranks at n = 20, 30, 40 (as far as 120 s per arm allows), with biv's switch (direct route) against the repaired T₀ route; row products counted.
Finite checks are evidence; the proof establishes. A failure is recorded, not retried unchanged.

**Sources.** No new source reading; everything is lri.py's own algebra (proved in lyndon-row-inversion's record and here).

**Budget.** About two hours (hold to 15:00Z); witness under 20 minutes.

## Attempts

### Attempt 1 (10:59–11:15Z): the repaired route, the witness

- *t0.py*: lri.py's `_G_rows` verbatim (module names qualified), except the loop of a routed group, which now places S_c under every row of T₀ and subtracts E_c·S_c only on E_c's rows. `t0.ON = False` calls lri.py's original. Importing t0 before biv makes biv's run-time switch wrap the repaired counter; `biv.OFF = {"lri-fix"}` lets the repaired route run below deeper contexts.
- *Quick run* (`--quick`, 13 checks, 2 failures, 20 s). Both failures are conditions of the frozen rule that were set wrongly, not differences in G:
  - Q1 asked for at least 100 repaired terms on (L∘C)_odd∘A, and there are 0. In that species the cyclic code C is applied directly to the inflated A (L sits above it), so letters of C's words have one piece and the defect cannot occur. I took the species from bivariate-seq-cyc's pair of "deeper" species without checking which code is deeper. Its G still equals lb.py's on every call, and the forced-route run Q1b passes.
  - Q3 asked for at least one graded call on each of lyndon-row-inversion's five species, and (C∘A)_even makes none: its restriction is outside the composition, so no Lyndon code is below an inflation. That species was in lyndon-row-inversion's witness for its counts; I copied it without checking.
  - Recorded as failures. The full run is not changed to pass them. **Q1c** was added after the quick run, as a separately labelled check outside the frozen rule. It runs two more species whose C really sits below a deeper context, (C∘C)_odd∘A (letters are cycles of A-structures) and (C∘(X + X·X))_even∘A (letters of one or two pieces). Each asks for ≥ 100 repaired terms and G equal to lb.py's, and asks that lri.py's rule fail.
- *Full run* (`witness-output.txt`, 17 checks, 2 failures, 264 s). The two failures are the same mis-set conditions. Otherwise:
  - Q1: (C∘(X·L))_even∘A to n = 9, 87 906 graded calls, 0 differ, 274 804 repaired terms.
  - Q1b (every group forced through T₀): 0 differences on 22 839 + 17 586 + 2 564 calls.
  - Q1c: (C∘C)_odd∘A 62 393 calls, 0 differ, 87 545 repaired terms, and lri.py's rule fails on 12 377 of them (12 372 raise). (C∘(X + X·X))_even∘A 37 966 calls, 0 differ, 46 679 repaired terms, and lri.py's rule fails on 11 922.
  - Q2: lri.py's rule fails 981 of 5 803 calls at n ≤ 7, all by raising.
  - Q3: on the four of the five species that make graded calls, G equals lri.py's, with identical product counts and no repaired term.
  - Q4: composed with biv.py, the unranks are the same as biv as integrated for both species.
- *Cost* (Q5, observation): the repaired route is not faster than biv's switch to the direct route. One unrank of (C∘(X·L))_even∘A at n = 40 takes 3.17 s against 3.42 s, with 149 200 products against 171 144. (C∘C)_odd∘A at n = 40 takes 1.92 s against 1.86 s. (C∘(X + X·X))_even∘A at n = 40 takes 0.77 s against 0.61 s, with more products. lri's routing test (E_c short against Bq) ignores the rows of T₀ that a routed group now multiplies through, so routing can add products. biv.py's switch remains the better default below deeper contexts. The repair's value is correctness: lri.py's route, used without biv.py, is wrong on every species whose cyclic code is below a deeper context.
- *Not pursued* (budget against a largest observed gain of about 7 %): a routing test that counts T₀'s extra rows.
