# Investigation log: structured words, pure complexes and structured relations (bll-2013 Ex. 2.57–2.59; §2.3.2 as a locator)

Investigation `structural-operations--functorial-words-and-complexes`. Append-only. Draws on library/laws/functorial-composition.md and library/laws/cartesian-product.md at master e4c4ecf (provenance only).

## 2026-12-07 — question, rule and budget (declared at acquisition, about 21:16Z)

**Question** (lease text). bll-2013 Ex. 2.57–2.59 and §2.3.2 as a locator: pure m-complexes as ℘ □ ℘^[m+1], F-structured words F<m> with fix F<m>[σ] = Z_{F_m}(fix σ, fix σ², …), F-structured m-ary relations ℘ □ F<m>; explicit natural maps, exhaustive finite checks, omitted hypotheses or false statements recorded.

**How chosen.** Preference for the 7 December campaign leads (docs/campaigns/2026-12-07.md). Lead 1 is done (#18 merged as e4e1bcb, recovery delta #36). Leads 2, 3 and the 1998 half of 5 need `bll-1998`, which has no freely downloadable copy (sources/registry.tsv pins edition only), so they are not open to this participant. Lead 4, the rest of 2013 ch. 2: the surface row at e4c4ecf lists §2.3.2 (as a locator) and Ex. 2.57–2.59 as the only uncited units of 66. No live holds at acquisition.

**Sources allowed.** `bll-2013`, fetched 2026-12-07 from the registered URL; SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 matched. Text by `pdftotext -layout`, outside the repository; printed pages from running heads (p. 72 head precedes Ex. 2.53, p. 73 head falls inside Ex. 2.57 before part a), not image-checked. `bll-1998` is not read; whether it states anything here is `unknown`.

**Accuracy and completeness rule (frozen).** Every assertion carries a standing. *Source-stated* needs a locator. *Independently proved* needs a complete written argument; for an isomorphism, forward and inverse maps, naturality and the boundary (empty set, m = 0, m ≥ n). A statement of the source that fails is recorded with a smallest counterexample and a corrected statement, never silently repaired. *Computational evidence* is only what witness.py checks, with its range stated.

**Witness design (frozen before running).** One self-contained script, standard library only. Species given by explicit structure sets on [m] and transport (L, E, C, ℘, graphs G, X·E₂). F<m>[V] built literally as S_m-orbits of F[m] × V^[m] under β·(s, φ) = (F[β]s, φβ⁻¹). Checks: (i) Ex. 2.57 complexes enumerated from the definition for n ≤ 4, all m, compared with ℘ □ ℘^[m+1] and with E·C^[m] under an explicit map, natural under all of S_n; (ii) Ex. 2.57 b c(℘^[k][σ]) against the polynomial formula for all σ ∈ S_n, n ≤ 7, k ≤ 4, plus the power-of-two test on fix C^[m][σ]; (iii) Ex. 2.58 a fixed points against Z_{F_m}(fix σ, fix σ², …) for every σ ∈ S_V, |V| ≤ 4, m ≤ 4 (≤ 3 for graphs); (iv) Ex. 2.58 b both series formulas, n ≤ 6; (v) Ex. 2.59 a, b cycle counts against both formulas, for the same ranges; (vi) L<m> ≅ (E^•)^{×m} naturally. A negative control per block (a perturbed formula must fail).

**Budget.** One working session within the 4-hour lease and one integrated PR. Anything not settled is recorded as `unknown`.

## 2026-12-07 — results

**Method.** Wrote witness.py as frozen above; it ran with 0 failures at its first complete run (a variable-shadowing crash in the Ex. 2.58/2.59 block was fixed before any comparison ran). One block was added after the first run, before writing the record: the alternating fixed-point formula for C^[m] (n ≤ 4), which the frozen design's power-of-two test had made necessary to state. Final count 47 450 checks, 0 failures, about 4 s.

**Readings.** Ex. 2.57 a is false as stated (the E factor of the uncovered vertices is missing, as Ex. 2.56 a has it for coverings); 2.57 b then holds for the species the source's (a) names and not for C^[m]; "P_m ∈ Z[σ₁, σ₂, …]" holds only as integer-valued with rational coefficients and infinitely many monomials. Ex. 2.58 a, b and 2.59 a, b hold.

**Outcome (as first written).** A record library/laws/structured-words.md and findings.tsv (9 rows); the library-only inventory rule then read 66 of 66 for ch. 2. Opened as PR #41 at c314756.

**Budget.** Within the frozen bound.

## 2026-12-07 — concurrent duplicate; disposition (about 21:45Z)

**Observed.** At the merge gate, origin/master had moved to 56e0507 (#42, `structural-operations--structured-words-and-relations`, acquired 21:16:24Z, 26 s after this investigation's 21:15:58Z acquisition), covering the same three exercises in library/laws/structured-words-and-relations.md. Holds `structural-operations--structured-words-and-complexes` (21:17:46Z) and `structural-operations--functorial-exercises` (21:16:13Z) also appeared within two minutes. The claim tool refused none of them because mechanism IDs are free text and the declared paths differ. Incident recorded.

**Comparison** (#42 read at 56e0507 against this investigation's draft, both independent: neither read the other before writing). They agree on every verdict: Ex. 2.57 a false as stated, smallest failure m = 0, |U| = 1, corrected to E·C^[m] ≅ ℘ □ ℘^[m+1]; Ex. 2.57 b with P_m of total degree m + 1, integer-valued, rational coefficients (1/2 on σ₁² in P₁), not in Z[σ]; the same alternating fixed-point formula for C^[m]; Ex. 2.58 a by the same counting lemma; the same type series (1 − x)⁻¹ Σ t_k x^k; Ex. 2.59 a, b as printed. The labelled series take two equivalent forms: #42 gives e^x (1/m!) Σ_β fix F[β] T_{c(β)}(x) and F<m> ≅ E·F<m>_surj; this draft gives e^x Σ_k v_k x^k/k!, with v_k the types of F × E₊^k in degree m, and v_k = |F<m>_surj[k]| (both are the S_m-orbits on F[m] × Surj([m], [k])), so the two forms coincide with #42's remark that its polynomial is Σ_k |F<m>_surj[k]| x^k/k!. #42 goes further (Theorem 3.2, F<m> ≅ G<m> iff F_m ≅ G_m; the cycle-index separation). This draft adds only small items: the closed form P₁ = Σ_ℓ ⌊ℓ/2⌋σ_ℓ + Σ_a a·C(σ_a, 2) + Σ_{a<b} gcd(a, b)σ_aσ_b; the remark that the infinitely many monomials (Σ_ℓ ⌊ℓ/2⌋σ_ℓ) also take P_m outside Z[σ₁, σ₂, …]; the explicit natural L<m> ≅ (E^•)^{×m}, which identifies Example 2.45's ℘ □ (E^•)^{×m} (p. 57) with Ex. 2.59's ℘ □ L<m>; E<2> ≅ ℘^[2] + ℘^[1], so ℘ □ E<2> is G_l; and a check range for P_k up to n ≤ 7, k ≤ 4 (against #42's n ≤ 6, m ≤ 3).

**Disposition.** A second library record of the same laws would be a duplicate against lead 6 (condensation). The library record is withdrawn from PR #41 before merge; its last text stays in this branch's history at c314756 and in PR #41. What is integrated is this investigation's evidence: log, findings.tsv and witness.py, as an independent concurrent derivation that agrees with #42 on every verdict (not a review receipt: neither participant reviewed the other's argument). Folding the small additions above into library/laws/structured-words-and-relations.md is left to whoever next holds that record's path.
