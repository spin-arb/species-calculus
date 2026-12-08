# Investigation log: preorders as orders of blocks, Preo ≅ Ord(E₊)

Investigation `structural-operations--preorder-quotients`. Append-only. Draws on library/laws/substitution-exercises.md §10 (Ord ≅ Red(L₊), reduced orders) at origin/master 6f53c02 (provenance only).

## 2026-12-08 — frozen rule, before any record was written

**Question.** `bll-2013` Example 2.21 (p. 42, Figure 2.13) states Preo = Ord(E₊) and three series identities a)–c), and calls the computation of the series themselves an open problem. A search of library/, research/ and frontier/deltas on 2026-12-08 for "Preo", "preorder", "Example 2.21" and "2.21" found no record of this example (the hits for "2.21" are Exercise 2.21 and unrelated locators). Bounded question: prove Preo ≅ Ord(E₊) with explicit forward and inverse maps and naturality; check a)–c) against an enumeration that does not use the isomorphism; and derive what it further gives: the inverse identities (Ord from Preo through the plethystic inverse of E₊), transport-closed subspecies (equivalence relations, total preorders, connected parts), the composite with Ord ≅ Red(L₊), and the derivative.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, re-fetched and verified 2026-12-08), extracted text (`pdftotext -layout`; printed page = PDF leaf − 4) and p. 42 image-read at 90 dpi: Example 2.21 and Figure 2.13 (p. 42), Theorem 2.15 (p. 39), the connected-component identities (2.15)–(2.17) (pp. 41–42), Proposition 2.25 (p. 44, derivative), Exercise 2.28 (p. 66). `bll-1998`: not accessible; whether it states this example is *unknown*. No external tables are consulted; any count is computed here.

**Accuracy and completeness rule.** Every assertion carries a standing. *Independently proved* only with a complete argument in the record, n = 0 included. The witness enumerates preorders and orders by one-point extension (a new point n with down-set D and up-set U, D down-closed, U up-closed, D × U ⊆ R; antisymmetric iff D ∩ U = ∅), checked against brute force over all relations for n ≤ 4; it builds Ord(E₊) structures independently (set partitions × orders on blocks) and checks that the two maps are mutually inverse for n ≤ 5 and natural on all of S_n for n ≤ 4 (generators for n = 5). Series identities are checked exactly (rational arithmetic, cycle indices as fixed-point counts by cycle type) to degree 6; type counts for n ≤ 5 are also checked against canonical forms (minimum over S_n), independent of Burnside. A mutated rule (substituting x_k/(1−x_k), i.e. L₊ in place of E₊, in c)) must be detected.

**Budget.** One working session (about ninety minutes) and one integrated PR; custody deadline 07:55Z.

## 2026-12-08 — results against the frozen rule

**Final run.** witness.py: 37 745 checks, 0 failures, about 50 s (output in witness-output.txt). The mutated rule (L₊ in place of E₊ in c)) is detected. The extension enumeration agrees with brute force over all relations for n ≤ 4; canonical-form type counts agree with Burnside for n ≤ 5.

**Verdicts.** Preo ≅ Ord(E₊) proved with explicit forward and inverse maps, naturality and boundaries; a)–c) proved from Theorem 2.15 and confirmed to degree 6. Located observation: the source's "Theorem 2" (p. 42, image-checked) means Theorem 2.15. Additions, each proved and witnessed: the naive type rule Õrd(x/(1−x)) is wrong (10 vs 9 at n = 3); Λ = Σ μ(k)/k log(1+x_k) inverts Z_{E₊}, giving Z_Ord = Z_Preo∘Λ, Ord(x) = Preo(log(1+x)), the Stirling form and the type identity; subspecies transfer (equivalence relations = Par, total preorders = Bal, connected); the composite Preo ≅ Red(L₊(E₊)) with Ex. 2.28; the derivative Preo′ ≅ Ord′(E₊)·E with an explicit map. Reduced-order counts agree with library/laws/substitution-exercises.md §10 (50 673 labelled, 150 types at n = 6).

**Not done.** No closed form for the series (the source calls it open); virtual-species reading of Λ not treated. No second reader.

**Outcome.** Record library/laws/preorder-quotients.md. Within budget: one session, one PR.
