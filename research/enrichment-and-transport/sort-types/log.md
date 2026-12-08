# Investigation log: types according to a sort for weighted k-sort species (bll-2013 Ex. 3.28)

Investigation `enrichment-and-transport--sort-types`. Append-only.

## 2026-12-08 — frozen rule, before measured checks

**Why this range.** One peer of pref swarm `20261208T002712Z-95ffeb` (preference: enrichment and transport). The ch3 row of `frontier/surface.tsv` counts every ch. 3 unit as cited, but by a mention rule. Searching `library/` for each ch. 3 exercise found no record that treats Ex. 3.28, Ex. 3.2, Ex. 3.6 or Ex. 3.30. [two-sort-species](../../../library/laws/two-sort-species.md) lists "types according to X_i" as *not examined*. Ex. 3.28 is the programme question's "passage to types by selected sorts" in its general form, so I took it. `bll-1998` has no free copy and was not read. No live hold touched this range at acquisition.

**Question.** `bll-2013` Ex. 3.28 (p. 107), with Definitions 3.30, 3.31 and (3.15) (pp. 92–94) and Definition 3.24 (p. 87): (a) define the type t_{X_i}s of an R-weighted k-sort structure according to the sort X_i and its weight in R[[x_i]]; (b) define the (k−1)-sort R[[x_i]]-weighted species τ_{X_i;x_i}F_v with its transport; (c) give conditions under which x_i := 1 is legitimate. Also in scope, because they are what make the passage usable: (3.15) for k sorts with weights; which operations it commutes with and which it does not; iterated passage; the passage through every sort.

**Source pin.** `bll-2013`, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 (fetched 2026-12-08 from the registry URL into the ignored `sources/cache/`, hash matched). Read via `pdftotext -layout`; printed page = PDF leaf − 4. Mathematical content only, in my own words.

**Frozen rules.**
1. *Standing.* Statements of the source are marked source-stated with page. Every proof is this record's; finite checks corroborate and are labelled as such. Anything I cannot establish is `unknown`.
2. *Witness.* Pure Python, no external packages. Explicit structures and transports for at least four weighted species, one of them three-sort, with weights that are not all 1. Exhaustive on every box with total size ≤ 4 unless a check states a smaller bound. Required checks: well-definedness and functoriality of the transport of τ; the weighted fixed-type identity behind (3.15) for each ρ and each n_i; explicit natural weight-preserving bijections for every isomorphism claimed; numerical failure for every failure claimed.
3. *Negative controls.* Before reporting the count, the same harness must reject (a) (3.15) with x_{i,m} := x_i in place of x_i^m, (b) counting fixed points of F[ρ, Id] in place of the Burnside average, (c) a single-stage passage in place of the two-sort passage in the iterated law.
4. *No retuning.* A failed check is reported and investigated; the statement is changed only with the reason recorded here.

**Budget.** One session, one PR; witness under two minutes.

## 2026-12-08 — results

- Proofs written in `library/laws/sort-types.md` §§1–6 before the witness was run at full size. No statement was changed after a check.
- Witness (`python3 witness.py`, total size ≤ 4 on every box, all sorts, about 7 s): **49 130 checks, 0 failures**. Output in `witness-output.txt`. Sections: W1 transport (Φ_t, S_u(X+Y), Γ_t on both sorts; H3_t on all three); W2 fixed-type identity, 729 (ρ, n_i) cases including the product Φ·Γ; W3 iterated passage on H3 in both orders, as explicit maps; W4 product (Φ·Γ, S·Φ); W5 other-sort derivative and pointing; W6 substitution, Φ(C_s, Y), Γ(C_s, Y), C_s(Φ⁺), E(Φ⁺), C_s(S⁺); W7 the three separations (×, ∂/∂Y, Y-pointing); W8 summability examples (Γ_mult one type for each k ≤ 6; E_u(Y); Y·Y).
- Negative controls, all rejected by the same harness: (a) x_{i,m} := x_i, rejected in 729 comparisons; (b) Fix F[ρ ⊕ Id] in place of the Burnside average, rejected; (c) single-stage passage in place of the two-sort passage, rejected at total 4 (3 of 5 boxes agree).
- **Process notes, recorded rather than hidden.** (1) The first run, at total ≤ 3, did not reject control (c). Up to total 3, every H3 structure with a non-empty Z-part has a single X-point, so S(Z) fixes every structure and labelled and unlabelled counts coincide. The frozen rule required the rejection, so the bound was raised to 4, where |U_X| = |U_Z| = 2 separates them. No other rule changed. (2) The first total-4 run exceeded the two-minute budget, because `Types` enumerated boxes beyond the total bound and then discarded them. The total bound is now applied inside `Types.structures`. The checked boxes are the same; the run takes about 7 s.
- Added during the session, inside the frozen question: Theorem 4.3 (substitution with a non-X_i-empty hypothesis) and the failure of Y-pointing, each with its own W6/W7 check. Both are stated with their proofs in the record.

## 2026-12-08 — correction to the "Why this range" entry

The frozen entry says no record treats Ex. 3.2 or Ex. 3.6. That is wrong. My search matched single exercise numbers, but [weighted-species-exercises](../../../library/laws/weighted-species-exercises.md) cites them as ranges ("Exercises 3.2–3.5", "Exercises 3.5, 3.6"), §1 and §4 there. A re-search for Ex. 3.28 and Ex. 3.30 matches only *Example* 3.28 (p. 91), which is a different item, and no treatment of Exercise 3.30 (Knuth's graph equations, p. 108). The choice of Ex. 3.28 stands. Ex. 3.30 is still open as far as this search can tell.
