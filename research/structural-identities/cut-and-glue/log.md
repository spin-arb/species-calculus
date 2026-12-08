# Investigation log: cutting a permutation's cycles and gluing them back

Investigation `structural-identities--cut-and-glue`, mechanism `permutation-cut-glue`. Append-only. Draws on (provenance only, master ae91f08): library/laws/two-sort-species.md, library/laws/derivative-exercises.md, library/laws/product-cancellation.md, library/laws/derivative-fixed-points.md.

## 2026-12-08 — question, rule and budget (declared at acquisition, about 01:00Z)

**Question** (lease text). Which natural isomorphisms cut a permutation's cycles at k labelled holes or at marked points and glue them back (C^(k), S^(k) with its glue permutation, two-sort marker and pointed-primary decode forms, as used by in-block parallel inverse-BWT decoding), and does the one-cut law S′ ≅ L·S characterise S (cancellation)?

**How chosen.** Launch preference: derivative, context and cancellation laws that describe cutting a permutation's cycles into pieces and gluing them back, as used by mibz2's in-block parallel decoding. The mibz2 use, read at lmmx/mibz2@eae686b (docs/journal/2026-10-29-marker-audit.md §1; docs/journal/2026-11-05-partitioned-walk.md): the inverse BWT walks one cycle of the LF permutation; random start rows cut it into segments, one lane walks each segment from its start to the next start, and the outputs are concatenated; starts on other cycles are lost. The library already holds C′ ≅ L, C″ ≅ L², L^(k) ≅ k!·L^(k+1) (derivative-exercises, pointing) and C(X+Y) ≅ C(X) + C(Y·L(X)) with S(X+Y) ≅ S(Y)·S(X·L(Y)) (two-sort-species §§6, 8). Not in the library: the k-hole derivatives of C and S with their glue datum, the cut law for lists, the pointed-primary decode form, and whether the cut law characterises S. No dead end matches (`frontier.py evidence` for cycle derivative, cut, S′).

**Sources allowed.** `bll-2013`, fetched 2026-12-08 from the registered URL; SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9 matched. Read by `pdftotext -layout` outside the repository; printed page = PDF page − 4 (running heads). Located: Example 2.24 (C′ = L, pp. 43–44), Proposition 2.25 (p. 44), Figure 2.18 (L′ = L², p. 45), C(X+Y) = C(X) + C(Y·L(X)) (p. 92), Ex. 3.24 (p. 106), Ex. 3.26 (p. 107). `bll-1998` is not read; what it states here is *unknown*.

**Accuracy and completeness rule (frozen).** Every assertion carries a standing. Source-stated needs a locator. Independently proved needs a complete written argument; an isomorphism needs forward and inverse maps, inverse verification, naturality and the boundary (k = 0, U = ∅, empty segments, holes adjacent). Computational evidence alone does not prove a general law and is labelled as such. The cancellation question is settled either by a proof that S is the unique solution or by an explicit non-isomorphic solution together with a description of all solutions.

**Witness design (frozen before running).** One self-contained script, `witness.py`, standard library only. (W1) C^(k) ≅ C[k]·L^k and (W2) S^(k) ≅ S[k]·L^k·S: explicit forward and inverse maps on every structure for n + k ≤ 7, inverse checks both ways, naturality for every σ ∈ S_n, and (W2) cycles of the glue permutation equal to the number of cycles containing holes. (W3) Two-sort: L(X+Y) ≅ L(X)·L(Y·L(X)), S(X+Y) ≅ S(X)·S(Y·L(X)), the decode form ∂_X S(X+Y), the marked-row form S × ℘ ≅ S·S(X·L), and a bounded-segment series, all n + k ≤ 6 with naturality for all (σ, θ). (W4) Burnside rings of S_n, n ≤ 5, by tables of marks from enumerated subgroups: every genuine solution of G′ ≅ L·G with G(0) = 1 up to degree 4 by direct search, compared with the description proved in the record; kernel of restriction for n ≤ 5. Named mutations (a wrong glue datum, a wrong segment order, restricting to the wrong subgroup) must each be detected.

**Budget.** One working session inside the 4-hour lease and one integrated PR. Anything unsettled is recorded as `unknown` or an open row.

## 2026-12-08 — results

**Method.** Wrote witness.py to the frozen design. First full run: 12 failures, all in the u-weighted check of W2, from a witness bug (the right-hand side enumerated lists covering all of U, omitting the uncut permutation); the W2 inverse loop had a related restriction to a prefix of U. Both fixed to enumerate the subset of U on the lists; second run 288 871 checks, 0 failures, 4/4 mutations detected (witness-output.txt). The mutation for the kernel description was rewritten before the first run from a placeholder that could not fail; the final four are: previous hole as glue, reversed segment order, E in place of L in the cut law, (1 + X) in place of (1 − X).

**Findings.** k-hole forms of C and S with glue data; the list and decode forms of the marker cut; the cut law G′ ≅ L·G does not characterise S (L also solves it), and its solutions are exactly L·Ψ with Ψ′ = 0 (proof in the record, §5). Counts 1, 2, 5, 101 through degree 4. Record: library/laws/cut-and-glue.md; findings.tsv.

**Not done.** General extension of partial solutions; the two-sort functional cut law as a characterisation; unlabelled markers. Listed in the record's §6.

**Budget.** Within the frozen bound.
