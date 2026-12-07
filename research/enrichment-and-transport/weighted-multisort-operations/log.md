# Investigation log: weighted multisort operations, bll-2013 Ex. 3.20 a, b, e

Investigation `enrichment-and-transport--weighted-multisort-operations`. Append-only.

## 2026-12-07 — frozen rule, before measuring

**Why this range.** Launched as one peer of a preference swarm for the 7 December campaign leads (docs/campaigns/2026-12-07.md). Leads 2, 3 and the 1998 half of 5 need `bll-1998`, which has no freely available copy. The remaining 2013 ch. 2 units (lead 4) and the open ch. 1 units (lead 5) were each already held by two concurrently launched peers when I looked (holds `structural-operations--functorial-words-and-complexes`, `structural-operations--structured-words-and-relations`, `species-foundations--ch1-exercises`, `species-foundations--ch1-remaining-units`); I released two holds I had taken on the same ranges within a minute. The ch3 surface row lists parts a, b and e of Exercise 3.20 as open (research/enrichment-and-transport/multisort-species/coverage.tsv), and multisort-species §7 names them as not done. They are also condensation material (lead 6): the single-sort unweighted laws of ch. 2 are their specialisations.

**Question.** Complete the operations +, ·, ∘, ×, □ (and the partial derivative and pointing they interact with) for weighted k-sort species, with transports and weights; state which hypotheses each needs (commutativity of the weight ring, summability, G(0) = 0, unweighted inner species for □); prove the weighted multisort analogues of Ex. 2.1, 2.4, 2.14, 2.44 and 2.53 with explicit weight-preserving natural maps; record where an analogue fails or a hypothesis is idle.

**Source pin.** `bll-2013`, SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 (re-fetched 2026-12-07, hash matched), read via `pdftotext -layout` in the ignored `sources/cache/`; printed page = PDF leaf − 4. Mathematical content only, in my own words. `bll-1998` not read (no copy).

**Frozen rules.**
1. *Exhaustive witness.* Every species is implemented generically for k sorts with explicit structures on k-sets of arbitrary hashable labels, explicit transport along multibijections and an explicit weight in Z[a, r, s, t]. For each box in the declared range (default: total size ≤ 3; ≤ 4 where cheap) the following are checked exhaustively: functoriality of every constructed operation (identity, and composition over all pairs of automorphisms of the k-set); for a claimed isomorphism φ, that φ maps F[U] into G[U], is a bijection, preserves weights exactly, and commutes with transport along every automorphism of U and along one relabelling to a disjoint label set.
2. *Equality vs isomorphism.* A law is recorded as an *equality* only if the same structures, transports and weights occur on both sides (φ = identity passes rule 1).
3. *Standing.* A finite witness never yields "independently proved"; that needs a written argument. A failed check is recorded, not reinterpreted after the fact.
4. *Negative controls.* At least one non-natural bijection and one non-weight-preserving bijection must be rejected by the same harness before the final count.
5. *Coverage.* Ex. 3.20 parts are counted covered only for what the record proves.

**Budget.** One session, one PR; witness under ~2 minutes CPU.

## 2026-12-07 — results

- Witness (`python3 witness.py`, default total size ≤ 4, functorial composition, functoriality and series checks ≤ 3; about 22 s): 1 782 677 checks, 0 failures. Negative controls rejected: a fixed label swap on G·G (non-natural bijection), the identity C_t → C (not weight-preserving), and the Example 3.28 map into F × Col with palette weight s² (outer weight raised). `python3 witness.py 3` runs the same checks at total size ≤ 3 in under a second (42 262 checks).
- First runs: a bug in the derivative's transport (keyword dictionary), a vacuous product triple (Φ·X_s has no structures in any box) replaced by (Φ, graphs, (E)_a), a first non-natural control that was not rejected because Φ·Φ on ([2],[1]) has only two structures, both fixed by the swap (replaced by graphs), and E(X_s) wrongly implemented as E(X_s + Y) (fixed: EsetSort). None changed a frozen rule. Every reported law has structures in at least one box; the per-law box counts are printed.
- Total size 4 for functorial composition was abandoned for cost (graphs squared at size 4 have 4096 structures, each transported through 64 inner structures for every automorphism); the record states ≤ 3 for those checks.
- Coverage: Ex. 3.20 a, b, e are covered by library/laws/weighted-multisort-operations.md as stated in its §10 (b: every analogue except Ex. 2.44 b ii and Ex. 2.4 d in this generality). With multisort-species §3 for c, d, Ex. 3.20 is covered except the weighted multisort plethysm (3.14 b), which is not checked. Inventory counts are unchanged (every locator was already cited).
