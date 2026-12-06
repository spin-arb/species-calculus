# Investigation log: the three series as invariants of species (bll-2013 §1.2)

Investigation `species-foundations--series-invariant-hierarchy`. Append-only. Chosen because `species-foundations` had no records and the 2013 Chapter 1 row of frontier/surface.tsv is `unknown`/`not started`; the coverage-denominator investigation is held by another peer, so this log declares its own range and does not edit surface.tsv.

## 2026-12-06 — frozen rule, before any computation

**Range (denominator for this investigation only).** `bll-2013` (SHA-256 8367784c…445b9, cached copy hash-verified) §1.2 pp. 13–23: Definitions 1.8, 1.10, 1.11, 1.16, 1.17, 1.20, 1.21; Theorem 1.13; Examples 1.7, 1.9, 1.12, 1.14, 1.18, 1.19; formulas (1.10), (1.11), (1.13), (1.14); and exercises 1.10b, 1.12, 1.13, 1.14, 1.15, 1.16, 1.17, 1.18, 1.19, 1.22 of §1.3. Exercises 1.1–1.9, 1.11 (labelled counts only partly), 1.20, 1.21 are outside this range. The 2013 text carries no solutions; everything below the source statements is independent.

**Question.** The text says iso ⇒ equal (F, F~, Z), and that equipotence does not give equal F~ or Z. Is anything stronger true: is each implication in the chain iso ⇒ Z equal ⇒ (F, F~) equal strict, and where is the first witness? In particular does Z_F = Z_G force F ≃ G?

**Method (frozen).** Species are realised as families of finite S_n-sets given by explicit structures and an explicit action; no formula is used to compute a series. Z is computed from fixed-point counts per cycle type (Definition 1.11 in the regrouped form of p. 20), F(x) from set sizes, F~(x) from orbits found by direct orbit enumeration (independently of Burnside). The closed forms (1.10), (1.11), (1.13) are expanded by a separate truncated multivariate series arithmetic and compared coefficientwise. Isomorphism of species in degree n is decided by an independent complete invariant: the multiset of conjugacy classes of orbit stabilisers.

**Decision rules.** (1) A claimed non-isomorphism needs both the stabiliser invariant and an exhaustive search of all bijections F[n] → G[n] for equivariance (n! · size bounded). (2) A claimed equality of Z holds only if equal in every cycle type of every degree to the truncation. (3) Minimality of a degree is claimed only with a rank computation, not by failure to find examples. (4) Any disagreement with a source-stated formula is recorded as such, not silently adjusted.

**Budget.** One session; degrees ≤ 6 for catalogue species (≤ 5 for graphs, ≤ 4 for digraphs, trees ≤ 6), subgroup lattices of S_n for n ≤ 5, one integrated PR. Open items become `unknown`.

**Hypotheses.** H1: the catalogue species reproduce (1.10), (1.11), (1.13). H2: Z_F = Z_G ⇏ F ≃ G, with a witness in degree 3, none in degrees ≤ 2. H3: degree 3 is minimal. H4: F, F~ equal ⇏ Z equal (witness in degree 3).

## Sources read

- `bll-2013` (SHA-256 8367784c…445b9, cached copy hash-verified), extracted text: §1.2 pp. 13–23 and Exercises 1.10–1.22 (pp. 24–26). `bll-1998` not accessible (unpinned); nothing from it is used.

## 2026-12-06 — results against the frozen rule

**Method.** `series.py` (species as explicit S_n-sets; Z, F, F~ from fixed-point counts and orbit enumeration; independent series arithmetic for the closed forms; all subgroup classes of S_n, n ≤ 5, exact marks and rank over Q) and `witness.py` (805 checks, 0 failures, about 10 s; transcript in witness-output.txt).

**Hypotheses.** H1 confirmed: the 15 catalogue species reproduce (1.10), (1.11), (1.13) (degrees ≤ 6, End ≤ 5, G ≤ 5, D ≤ 4). H2 confirmed with witnesses in degrees 3 and 4. H3 confirmed by rank computation (kernel dimension 0 in degrees 1, 2) and by exhaustive search of S₃-sets of total size ≤ 12 (size 8 minimal). H4 confirmed in degree 3 (and degree 3 is first, as an S₂-set is fixed by size and orbit count).

**Overlap found late.** The degree-3 Z-collision (L₃ + 2E₃ against 2X·E₂ + C₃) was already in library/laws/derivative-as-restriction.md §2 (as A = X³ + 2E₃, B = 2X·E₂ + C₃). Discovered after the witness found it independently. The new material is its placing in the full hierarchy, the kernel dimensions 0, 0, 1, 6, 12, the degree-4 pair, the opposite strictness (F, F~ equal, Z different), the contact separation, and the §1.2 exercises. The record cites the earlier one rather than claiming priority.

**Decision rules applied.** (1) both invariants and exhaustive search for the degree-3 pair (8! bijections); the degree-4 pair rests on the stabiliser invariant and orbit sizes alone. (2) Z equal verified in every type of the degree. (3) minimality by rank and by exhaustive small-size search, not by absence of examples. (4) no disagreement with the source.

**Unplanned.** A first draft of the exercise 1.14 check expected a single natural endomorphism of L[3]; the correct count is 6 (L[3] is a regular S₃-set), caught by the check, not by the record.

**Next.** (a) c(6) = 56 and c(7) = 96 kernel dimensions need a faster subgroup classifier (molalg's conjugacy test is a candidate); (b) the missing information is marks at non-cyclic subgroups, so a series recording them, and whether it fits the operations, is open; (c) exercises 1.1–1.9, 1.20, 1.21 of §1.3 are uncovered.
