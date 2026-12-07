# Investigation log: structured words, relations and pure complexes

Investigation `structural-operations--structured-words-and-complexes`. Append-only. Draws on library/laws/functorial-composition.md at e4c4ecf (its Exercise 2.50a cycle-count recursion and Exercise 2.56a covering argument are consumed, by citation; nothing there is changed).

## 2026-12-07 — frozen rule, before the record was written

**Question.** Settle the last three uncited exercises of `bll-2013` ch. 2, Exercises 2.57 (pure m-complexes as a functorial composite and their fixed-point counts), 2.58 (F-structured words F^<m>: fixed points and series) and 2.59 (F-structured m-ary relations Rel_F^[m] = ℘ □ F^<m>: fixed points), each part proved with a complete argument or refuted by a smallest counterexample and then corrected; give the series of F^<m> in closed form in terms of species already in the library; and record §2.3.2 (Cartesian product, pp. 51–55) by locator against the record that covers it. Campaign lead 4 (docs/campaigns/2026-12-07.md): the rest of 2013 ch. 2.

**Hypotheses.** Species of structures (finite sets and bijections, F[U] finite). m ≥ 0 throughout. No hypothesis on F[∅].

**Sources allowed.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, re-fetched and verified 2026-12-07): §2.3.2 (pp. 51–55), §2.4 (pp. 55–59) as needed, Exercises 2.50, 2.56–2.59 (pp. 71–73). Exercises 2.57–2.59 (printed pp. 72–73, PDF leaves 76–77) are read in the page image, not only extracted text, because a refutation is expected to depend on the exact glyphs. `bll-1998` is not freely available and is not consulted: whether it states or corrects any of these is `unknown`. Reference [74] of `bll-2013`, cited by Exercise 2.58, is not admitted and is not read.

**Accuracy and completeness rule.** Every assertion carries a standing; *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record, including empty and boundary cases, inverse and naturality for each isomorphism; *computational evidence* only for what `witness.py` checks, with its range printed; a finite check never upgrades a general claim. A claim refuted as stated is refuted by an explicit smallest instance and the corrected statement is then proved. Exercise statements are source-stated; their solutions are this investigation's.

**Budget.** One working session (about two hours) and one integrated PR. Open questions are recorded as `unknown` or `conjecture`.

## 2026-12-07 — results against the frozen rule

**Method.** Read Exercises 2.57–2.59 in the page image of printed pp. 72–73 (PDF leaves 76–77): the statement of 2.57 a has no factor E, and 2.57 b asserts P_m ∈ ℤ[σ₁, σ₂, …]. Proved 2.58 a through a fixed-orbit lemma for commuting actions, derived the series of F^<m> by splitting off the unused letters and by passing to fibre partitions, and 2.59 from 2.58 a with the Exercise 2.50 a recursion already proved in functorial-composition §5. For 2.57 the facet map gives coverings by (m+1)-subsets, and the expected discrepancy with ℘ □ ℘^[m+1] appeared at once. `witness.py` checks every part by brute force: species on [m] with explicit transport, S_m-orbits on F[m] × Φ[m, [n]] canonicalised by minimum, all simplicial complexes on [n] ≤ 4 enumerated from the definition.

**Slip caught by the witness.** The first version keyed frozenset structures by `repr`, whose element order is not guaranteed for equal sets; the key was replaced by a sorted canonical key and a partial replacement that left one call site on the old key produced 131 failures until fixed. Final run: 2131 checks, 0 failures, about 1 s. No record statement changed.

**Outcome.** Record library/laws/structured-words-and-complexes.md: Theorem 1 (2.58 a) with the cycle index Z_{F^<m>} = Z_{F_m}(θ₁, θ₂, …) Z_E and closed labelled and type series (2.58 b); Theorem 2 (2.59 b) and the lcm form (2.59 a); 2.57 a refuted with the smallest counterexample (degree 1, every m) and corrected to E · C^[m] ≅ ℘ □ ℘^[m+1]; 2.57 b refuted for C^[m] (41 at the identity of a 4-set, m = 1), the alternating formula given, and P_m characterised (degree m + 1, integral in the binomial basis only, infinitely many monomials). §2.3.2 recorded by locator against cartesian-product. Recount: the inventory rule restricted to library/ now reads 66 of 66 units for bll-2013 ch. 2.

**Budget.** Within the frozen bound: one session, one PR.

## 2026-12-07 — a concurrent duplicate, and the recast

**What happened.** On merging origin/master into the PR branch (#43, head b7d13d3, all checks green), master had moved to 56e0507: #42, investigation `structural-operations--structured-words-and-relations`, had integrated a complete treatment of the same three exercises about an hour earlier. Both holds were live at once because they declared different mechanism names (`functorial-composition-exercises-2.57-2.59` here) and different paths, so the claim machinery saw no conflict. Neither investigation saw the other; the brief consulted at the start showed no live holds.

**Decision (delegated; made here).** Two library records stating the same theorems would be exactly the duplication campaign lead 6 asks to condense. The other record is the more complete (it has Theorem 3.2 and Corollary 3.3, which this derivation lacked), so it stays the condensed statement. This record is recast as (1) an agreement table and a second reading of that record, the one thing a concurrent independent derivation can contribute that neither alone can, and (2) four complements absent there: the operator form of Z_{F^<m>}, the Hall-inner-product form of both series' coefficients, P₁ in closed form (agreeing with eq. (2.31), p. 58, image-checked), and the infinitely-many-monomials qualification with fix C^[1][id₄] = 41. The first version's proofs remain in the branch history at b7d13d3. The surface row's verified column is amended to record the agreement; its coverage count (66 of 66) was already the other investigation's.

**Second reading.** structured-words-and-relations §§1–5 read step by step against the page images of pp. 72–73 and this derivation: no error. Its witness re-run at 56e0507: 20 572 checks, 0 failures. This record's witness gained the (2.31) cross-check: 2176 checks, 0 failures.

**Coordination observation.** Mechanism names are free text, so two agents choosing the same exercise range under different names acquire non-conflicting holds. A brief taken shortly before claiming would have shown the other hold only if it had already been acquired; here both were acquired within minutes of a swarm launch with a shared launch preference. Recorded in the delta as an incident note; no process change proposed from one occurrence.
