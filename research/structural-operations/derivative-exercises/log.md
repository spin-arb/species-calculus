# Investigation log: derivative exercises (bll-2013 §2.2.2; Exercises 2.30, 2.31, 2.33–2.36)

Investigation `structural-operations--derivative-exercises`. Append-only. Draws on library/laws/derivative-calculus.md at master 0a12b74 (provenance only).

## 2026-12-07 — question, rule and budget (declared at acquisition, about 18:00Z)

**Question** (lease text). bll-2013 §2.2.2 derivative exercises 2.30, 2.31, 2.33–2.36 (with Prop. 2.25): explicit natural isomorphisms, hypotheses, series consequences and an exhaustive finite witness.

**How chosen.** Preference for the 7 December campaign leads (docs/campaigns/2026-12-07.md). Leads 2, 3 and the 1998 half of 5 need the `bll-1998` text, which has no freely downloadable copy (sources/registry.tsv: edition pin only), so they are not open to this participant. Lead 4, the rest of 2013 ch. 2: the surface row at 0a12b74 still lists Ex. 2.14–2.22, 2.24–2.26, 2.28–2.31, 2.33–2.36 as uncited, but a grep of library/ at 0a12b74 shows library/laws/substitution-exercises.md (#35) already cites 2.14, 2.15, 2.18–2.20, 2.22, 2.24, 2.25, 2.28, 2.29. Still uncited in library/: Ex. 2.16, 2.17, 2.21, 2.26 (substitution) and Ex. 2.30, 2.31, 2.33, 2.34, 2.35, 2.36 (derivative). The derivative block is one cluster on pp. 67–68; Ex. 2.32 (the three rules) and Ex. 2.37 are already recorded (derivative-calculus.md; newton-iteration-virtual-species.md). This investigation takes the derivative block and leaves the four substitution exercises open.

**Sources allowed.** `bll-2013`, fetched 2026-12-07 from the registered URL; SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 matched. Text by `pdftotext -layout`, outside the repository. Printed pages from the running heads of the extracted text (p. 67 head precedes Ex. 2.29; p. 68 head falls inside Ex. 2.34, before part b), not image-checked. `bll-1998` is not read and is not cited except through records that cite it.

**Accuracy and completeness rule (frozen).** Every assertion carries a standing. *Source-stated* needs a locator. *Independently proved* needs a complete written argument; for an isomorphism, forward and inverse maps, inverse checks, naturality and the boundary (empty set, empty lists, holes at the root). *Computational evidence* is only what witness.py checks, with range stated; a finite check never upgrades a general claim. A failed check withdraws or corrects the statement. Every unit in scope (Prop. 2.25 a–c as exercised by 2.30; 2.30 a, b; 2.31 a, b; 2.33; 2.34 a, b, c; 2.35 a, b; 2.36) gets a disposition row.

**Witness design (frozen before running).** One self-contained script. Species built from combinators (X, E, E₊, L, L₊, C, products, E(G), L(G), C(G), rooted trees A = X·E(A), trees a, derivatives with named external points). Each isomorphism: an explicit map, checked to land in the independently enumerated target, injective, onto (equal cardinalities), and to commute with every permutation of the labels. Series: cycle index computed by brute fixed-point counting, Z_{F′} against ∂Z_F/∂x₁, and the egf and type-series specialisations. A deliberately wrong map per isomorphism family as a negative control.

**Budget.** One working session within the 4-hour lease and one integrated PR. Anything not settled is recorded as `unknown`.

## 2026-12-07 — results

**Correction to the declaration above.** The "still uncited" list there came from a grep for single exercise numbers. It missed the range "Exercises 2.14–2.22, 2.24–2.26" in library/laws/substitution-exercises.md, which covers Ex. 2.16, 2.17, 2.21 and 2.26. Running the denominators-2013 inventory rule over library/ only (a local copy with the glob narrowed; the owned script is unchanged) gives 55 of 66 at master 0a12b74. The uncited units were the derivative subsection, the Cartesian-product subsection, the derivative exercises in scope, and the last three chapter exercises. The unrestricted rule, which also counts mentions in research/ logs, gives 60 of 66 at 0a12b74. The scope of this investigation is unchanged.

**Method.** Wrote witness.py, a self-contained toolkit of species combinators with explicit maps, checked as frozen above. Its first run had 2 failures, both in the negative controls. Reading the A′ list root-first, and the corresponding change in A″, are themselves natural isomorphisms, because L(A) has the reversal automorphism. Those controls were replaced by genuinely wrong maps: the hole's parent keeping the branch through the hole, and case (ii) split at the root ancestor. The observation is kept in the record (§4 a). Final run: 468 258 checks, 0 failures, about 11 s.

**Readings.** "Problem 18" in Ex. 2.33 is read as Ex. 2.31. ℘ = "E 2" in Ex. 2.35 a is read as E·E. Ex. 2.36 omits H(0) = 0. Ex. 2.31 b holds unpointed, and Ex. 2.40 b (pointing) is Ex. 2.31 b multiplied by X, plus the empty-list summand.

**Outcome.** Record library/laws/derivative-exercises.md and findings.tsv. With the record, the library-only rule gives 62 of 66 for ch. 2; the remaining units are the Cartesian-product subsection and the last three chapter exercises (named in the record's §9). The unrestricted rule gives 66 of 66, an upper bound because it counts mentions in logs.

**Budget.** Within the frozen bound.

## 2026-12-07 — addendum after opening the PR

The record (§4 a) says the reversed-list reading of A′ ≅ F·L(A) passes every check. The witness had dropped it when the negative controls were replaced, so it now checks that reading explicitly: |U| ≤ 5, natural for |U| ≤ 4. Final run: 468 258 checks, 0 failures.
