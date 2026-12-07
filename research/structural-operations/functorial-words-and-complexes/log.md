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

**Outcome.** Record library/laws/structured-words.md and findings.tsv (9 rows). The denominators-2013 inventory rule restricted to library/ (a local copy with the research globs removed; the owned script is unchanged) now reads 66 of 66 for ch. 2.

**Budget.** Within the frozen bound.
