# Investigation log: multisort species, bll-2013 §3.2.1 and its exercises

Investigation `enrichment-and-transport--multisort-species`. Append-only.

## 2026-12-06 — frozen rule, before measuring

**Why this range.** Owner direction (6 December 2026): take the least-covered surface rows first. Recounting `research/species-foundations/denominators-2013/inventory.py` on current master (445f6fb) gives ch1 25/34, ch2 26/66, ch3 12/35 cited units; ch3 is the thinnest bll-2013 row (34%). Its uncited units are §3.2.1, the §3.1 exercises numbered one to six, eight and nine, and the multisort exercises numbered thirteen to seventeen and nineteen to twenty-seven (numbers in words: the inventory's rule counts any mention). No library record states the basic theory of multisort species (definitions, transport, series, types according to a sort), although several records use multisort systems. The bll-1998 rows have no denominator and no free copy, so are not thinner in any measurable sense; they stay unknown.

**Question.** Make `bll-2013` §3.2.1 (Definitions 3.18–3.20, 3.22, Remarks 3.21, 3.23) and the multisort exercises 3.13–3.17, 3.19–3.27 operative: which of their identities are natural isomorphisms (with explicit forward and inverse maps), which are only series identities, and which survive an exhaustive finite witness on explicit two-sort structures?

**Source pin.** `bll-2013`, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 (re-fetched 2026-12-06, hash matched), read via `pdftotext -layout` in the ignored `sources/cache/`; printed page = PDF leaf − 4. Only labels, locators and mathematical content in my own words are recorded; no source text is reproduced. `bll-1998` not read (no copy).

**Frozen rules.**
1. *Exhaustive witness.* Each two-sort species is implemented with explicit structures on ([n],[k]) and explicit transport along pairs of bijections (σ, θ). For every n, k in a declared box (default n, k ≤ 4; smaller where enumeration is large) all of the following are checked exhaustively, not sampled: functoriality on all pairs of multibijections of ([n],[k]) to itself; bijectivity of a claimed isomorphism φ; naturality φ∘F[σ,θ] = G[σ,θ]∘φ for all (σ,θ).
2. *Series.* Generating, type and cycle index series are computed from the structures (Definition 3.27: fixed points of F[σ,θ] for all (σ,θ), Burnside for types) and compared with the closed forms of the exercises, expanded independently as truncated power series with exact rational coefficients, coefficientwise in the box.
3. *Standing.* An identity counts as *natural isomorphism, finite witness* only if rule 1 passes for an explicit φ; as *series identity, finite witness* if only rule 2 is checked. Every general claim also needs a written argument; a finite witness alone never yields "independently proved". A mismatch is recorded, not repaired by reinterpreting the statement after the fact; a reinterpretation must be stated as such with its reason.
4. *Coverage.* An exercise counts as covered only for the parts recorded; partial coverage is stated per part.

**Budget.** One session, one PR; witness under ~2 minutes CPU.

## 2026-12-06 — results

- Witness (`python3 witness.py`, ~7 s): 8 539 checks, 0 failures. Two negative controls (a bijection Bij → Bij(Y,X) that is not natural; Z_Sur compared with Z_Φ) are rejected, as required, before the final count.
- A first draft of the chain-rule test used F = X·E₊(Y), whose substitution has structures only at n = 1; the check passed but was nearly vacuous. Replaced by F = Φ, G = X + X·Y, H = Y + X² (structures at every n, k checked). Structure counts of the main composite species were printed and compared with known values (Oct: (m−1)!(2^m − 1); C_alt[3,3] = 12) to rule out vacuous passes.
- Readings stated in the record: Ex. 3.14 c-ii (garbled extraction) read as exp(Σ_n y_n/n · exp(Σ_m x_{nm}/m)), confirmed; Ex. 3.15 "adjacent" read as consecutive in a tentacle or consecutive heads along the body, confirmed against all three printed series; Ex. 3.27 "Exercise 5" read as Exercise 3.18, "degree" as number of children (conclusions independent of this).
- Coverage (`coverage.tsv`): §3.2.1 and Exercises 3.13, 3.14, 3.16, 3.17, 3.19, 3.21, 3.23–3.27 covered; 3.15, 3.20, 3.22 partial. Recount with `research/species-foundations/denominators-2013/inventory.py`: ch3 rises from 12/35 to 27/35 cited units. *Measurement defect found:* the frozen inventory rule counts any mention of a locator, including lists of what is *not* covered; a first recount gave 35/35 because this log and the record named the uncovered exercises. Those mentions are now written in words. The same defect inflates ch1 (25/34 by the inventory, while its own record reports 16 of 43 items covered, listing the open ones by number). Inventory counts are an upper bound on coverage, not the lower bound its README states.
- Not done: the §3.1 exercises numbered one to six, eight, nine; parts a, b, e of exercise twenty; explicit bijections for the chain rule and Ex. 3.15 a.

## 2026-12-06 — reconciliation with a concurrent investigation

A peer's investigation `enrichment-and-transport--two-sort-species` (PR #27, opened 22:15Z, after this one was acquired at 22:07Z under a different mechanism name) treats Ex. 3.14–3.17, 3.23–3.26 with written proofs and a 62-check cycle-index witness (`library/laws/two-sort-species.md`). Decision (delegated, mine): do not publish a second primary treatment of the same exercises. The library record is rewritten as a complement: it keeps what that record does not treat (Remark 3.21 / Ex. 3.19 equivalence, the generator criterion for naturality, Ex. 3.21 and 3.22, the general proof of (3.15 a), Ex. 3.27, Ex. 3.13) and reports the overlapping parts of this witness as independent corroboration at the level of naturality (that record checks those identities as cycle-index equalities). The witness itself is unchanged; its overlapping checks stand as computed. Findings rows 1–3 above duplicate content that is primary in the peer record; they are superseded by the peer record for attribution, and kept here unchanged as evidence. The integration waits for #27 so that the surface row and the dependency link refer to merged material.

## 2026-12-06 — rebase after #27 and #28

#27 (two-sort-species) merged as e13de87, together with #28 (weighted-species-exercises, §3.1). Rebased; surface.tsv conflict resolved by taking master's row and rewriting it. Recount with the inventory gives ch3 35/35 cited (an upper bound, see above). The record now points to weighted-species-exercises for §3.1, and notes that its Ex. 3.17 b check used the cylindrical extensions of ε(Y) and ℘^[2](X), the reading two-sort-species §4 now states (an objection accepted there). The witness is unchanged and passes again at this head.
