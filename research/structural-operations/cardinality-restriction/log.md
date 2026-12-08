# Investigation log: cardinality restriction as a structural operation

Investigation `structural-operations--cardinality-restriction`. Append-only. Draws on library/laws/sum-and-product.md (§2, Exercise 2.3) and library/laws/functorial-composition.md at 2e6a7c6 (provenance only).

## 2026-12-08 — frozen rule, before any record was written

**Question.** `bll-2013` uses restriction to cardinalities throughout (F≤n in Definition 1.20, p. 22; the canonical decomposition F = Σ F_n in Definition 2.6, p. 31; E_k, ℘^[k] = E_k·E; G = ℘ □ ℘^[2] "using the restriction to the cardinality 2", (2.27), p. 56; even and odd parts, Exercise 2.3, pp. 60–61), but no library record treats F ↦ F_A (A ⊆ ℕ) as an operation with its own laws. Settle: (1) F_A as a functor on species, its algebra (idempotence, intersections, complements) and the presentation F_A ≅ F × E_A; (2) its three associated series, and the m-fold multisection by roots of unity generalising Exercise 2.3 (m = 2); (3) its interaction with +, ·, ∘, ′, •, × and □, each as an explicit natural isomorphism (forward and inverse maps, transport) or an exact obstruction; in particular whether the twist x_k ↦ t^k x_k commutes with plethysm; (4) restricted solutions of recursive species equations: the residue-graded system obtained by restricting A = X·E(A) to sizes mod m, with its natural isomorphisms.

**Sources allowed.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, fetched and verified 2026-12-08), extracted text: Definition 1.20 (p. 22), Definition 2.6 and Example 2.7 (p. 31), Example 2.11's ℘^[k] = E_k·E (p. 35), Definition 2.40 and (2.26)–(2.27) (pp. 55–56), Exercise 2.3 (pp. 60–61). `bll-1998` is not accessible to this participant: every correspondence with it is `unknown`.

**Accuracy and completeness rule.** Every assertion carries a standing: *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record, including empty and boundary cases (A = ∅, A ∋ 0, F[∅] ≠ ∅, m = 1), and for every isomorphism the forward and inverse maps and the transport condition; *computational evidence* only for what `witness.py` checks, with its range printed. The witness implements every species and operation at the level of explicit structures with transport (not only series), checks each claimed isomorphism as a bijection on [n] and its naturality against every permutation for n ≤ 4 and sampled permutations at n = 5, computes cycle indices from fixed-point counts of the constructed structures, and must detect deliberate mutations (a wrong index shift, a missing boundary term, a naive twist). A finite check never upgrades a general claim; a contradicting check withdraws or corrects the statement, recorded here.

**Budget.** One working session (about three hours) and one integrated PR. Open questions recorded as `unknown` or `conjecture`.

## 2026-12-08 — results against the frozen rule

**Sources read.** `bll-2013` (SHA-256 verified 2026-12-08), extracted text: pp. 22, 31, 34, 55–56, 60–61 as frozen. Library records drawn on: sum-and-product §2, functorial-composition, cartesian-product, weighted-plethysm. `bll-1998` not accessible.

**Method.** Started from F_A ≅ F × E_A, which reduces the ×-laws to associativity. Treated the restriction to residues mod m as a ℤ/m-grading by size, carried by the weight t^{|U|}; at first expected τ_t to commute with plethysm, which is false: the witness's comparison exposed that the k-th plethystic argument must carry t^k (a k-cycle of blocks of size j covers kj points). The naive rule is kept as a mutation (24 failures). For □ the boundary term F[∅]·E_{A^c} was found by asking what F □ G_A does on sizes outside A, where G_A[U] = ∅.

**Witness.** Two crashes before the first full run, both witness defects, not mathematical findings: a functorial-composition transport cache keyed by object id (reused after garbage collection; now keyed by the object) and a malformed expected structure in the tree check. First full run: 8 368 046 checks, 0 failures, about 90 s. Mutations deriv-shift, naive-twist, fcomp-no-boundary, twist-x1-only: 68, 24, 82, 54 failures.

**Outcome.** Record library/laws/cardinality-restriction.md. Within budget: one session, one PR. Open items in record §7.
