# Investigation log: second reading of the sum-and-product record

Investigation `structural-operations--sum-and-product-second-reading`. Append-only.

## 2026-12-07 — frozen rule, before reading

**Question.** Does library/laws/sum-and-product.md (merged 7 December 2026, master e14c616) hold, assertion by assertion, against `bll-2013` §2.1 (pp. 27–36), Theorem 1.13 (p. 18) and Exercises 2.1–2.13 (pp. 60–63)? Then its one open item (§6): is the cycle index of an infinite multiplicable product the infinite product of the cycle indices, and in what sense does that product converge?

**How chosen.** Launch preference of this run: second readings of the records merged on 7 December, then the open questions they leave. The record's standing line says it has had no second reader; it refutes part of a source exercise (Ex. 2.9 b, c) and claims a located erratum (p. 35), both of which downstream records may treat as fact. This reader did not write the record or its witness.

**Sources allowed.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, fetched and verified 2026-12-07 22:10 UTC), extracted text for pp. 27–36 and 60–63, page images at 110 dpi for pp. 30, 35 and 62 (leaves 34, 39, 66; leaf = page + 4). `bll-1998` is not freely available and is not consulted.

**Reading rule (frozen).** Full re-read, not a sample: every locator in the record's sources line is checked against the page; every *source-stated* assertion is compared with the printed statement; every *independently proved* argument is read step by step for gaps (forward and inverse maps, naturality, empty-set boundary, both directions of each characterisation); every counterexample is re-derived without the record's witness; every *computational evidence* claim is re-run. Agreement and every disagreement are recorded below; a disagreement is fixed in the record, never silently.

**Rule for the open item.** A result enters the record only with a complete hand proof (finite checks illustrate, they do not prove); otherwise it stays *open* or *conjecture*.

**Budget.** One working session (about three hours), one PR.

## 2026-12-07 — second reading, against the frozen rule

**Method.** Source hash re-verified. Read pp. 27–36 and 60–63 in extracted text and pp. 30, 35, 62 as images; then the record section by section, re-deriving each argument before reading the record's version. Re-ran research/structural-operations/sum-and-product/witness.py at master e14c616: 2688 checks, 0 failures.

**Locators.** Every page and identifier in the record's sources line matches the page: Def. 2.1 and Remark 2.2 (p. 29); Prop. 2.3, Example 2.4 with (2.2), Def. 2.5 with (2.3)–(2.5) (p. 30); Def. 2.6, Examples 2.7, 2.8, the species n (p. 31); (2.6), Def. 2.9 (p. 32); Prop. 2.10 (p. 33); Example 2.11 and (2.8) (pp. 33–34); n F = n·F, ℘ = E·E, ℘^[k] = E_k·E (p. 34) with series on p. 35; finite products and Example 2.12 with (2.9) (p. 35); (2.10) and Example 2.13 (p. 36); Table 2.1 (p. 28); exercises on pp. 60–63 as listed. Agree.

**Section by section.**

| record | reading | verdict |
|---|---|---|
| §1 sum, Ex. 2.1, Prop. 2.3, Def. 2.5/2.6, Ex. 2.8, n | maps, inverses, naturality, ∅ boundary complete; summability arguments correct | agree |
| §2 even/odd, (2.2) | (−1)^{Σ k n_k} = (−1)^n argument correct; (2.2) a–c as printed on p. 30 (image) | agree |
| §3 product, Ex. 2.4 a–d | storing (U₁, U₂) explicitly is needed for 1·F and is a faithful reading of Def. 2.9; fixed-point convolution C(n_k, j_k)/aut factorisation re-derived; n!·E_n vs X^n: all n!·E_n-structures are S_n-fixed, X^n-structures only identity-fixed, so non-isomorphic for n ≥ 2 | agree |
| §3 (2.6), (2.8), Ex. 2.6 | re-derived coefficient Π_k n_k! Σ (−1)^i k^{n_k−i}/i!; hand check (2), (0,1) give 1, 1 | agree |
| §3 Ex. 2.5, 2.7, p. 35 erratum | p. 35 image shows the type series of ℘^[k] printed with argument k; Ẽ_k·Ẽ = x^k/(1 − x) | agree, erratum confirmed |
| §4 Ex. 2.9 counterexamples 1–3 | re-derived: X for all i has no structure on any finite U (infinitely many disjoint non-empty blocks), J = ∅; F₁ = 0, F_i = 2 has (F_i)₀ = 2 ≠ 1; odd X / even 1 + X: J = evens, infinitely many structures of Π_J on a singleton | agree |
| §4 Theorem 4.1 | sufficiency (the finite set A), necessity outside (Z) via U₀ and U₀ + V, (c) i, ii all complete; the "standing of the source's claims" paragraph is exact | agree |
| §4 Ex. 2.10, 2.11, 2.13 | Ex. 2.11 counts recomputed independently from Π 1/(1 − x^n/n!): 1, 1, 3, 10, 47, 246, 1602, 11481 against ordered Bell 1, 1, 3, 13, 75, 541, 4683, 47293 | agree |
| §5 ballots | geometric series in the formal topology, zero constant terms | agree |
| §6 remarks | "(see Exercise 2)" and "example … given in Example 2.11" confirmed on the p. 30 and p. 35 images | agree |

**Disagreements.** None. No correction to §§1–6 was needed; only the standing line, statement item (6), the dependencies line and §6's open bullet changed.

**Open item.** Theorem 7.1 (record §7): for a non-empty family, multiplicable ⟺ the partial products of the exponential series converge in the formal topology over the net of finite index sets; then all three associated series of the product are the limits. Hand proof in the record; witness.py (66 checks, 0 failures; mutation check: altering a stabilisation start and a partition number produced 2 failures) illustrates it. Remark: Example 2.11's Π 1/(1 − x_k) is a different factorisation of Z_S from Π Z_{S^⟨k⟩}.

**Budget.** Within the frozen bound: one session, one PR.
