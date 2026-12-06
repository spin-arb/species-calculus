# Investigation log: functorial composition as restriction

Investigation `structural-operations--functorial-composition-as-restriction`. Append-only. Draws on library/laws/derivative-as-restriction.md at 8c1dcd8 (provenance only; that record is not edited here).

## 2026-12-06 — frozen rule, before the record was written

**Question.** Read functorial composition (F□G)[U] = F[G[U]] as restriction of the S_m-set F[m] along the action homomorphism ρ_n : S_n → Sym(G[n]) (m = |G[n]|), and develop what follows: (1) an explicit natural decomposition of X^m/K □ G into molecular species (double cosets / orbits), with inverse and naturality; (2) laws with other operations: derivative, two-sort substitution, pointing, sums and Cartesian products, with sharp counterexamples where a law fails; (3) right cancellation: exactly which G make F ↦ F□G injective on isomorphism classes; (4) exactly when ℘□G ≅ ℘□H (as species, not only series); (5) whether □ descends to the invariant Z_F(y, x², x³, …) (an open row of derivative-as-restriction); (6) executable checks of the bll-2013 §2.4 formulas (Prop. 2.42, (2.31)–(2.36), the unlabelled-graph series) and of every finite claim made.

**Sources allowed.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, fetched and verified 2026-12-06), extracted text: §2.4 (Def. 2.40, Ex. 2.41, Prop. 2.42, Def. 2.43, Prop. 2.44, Ex. 2.45, Prop. 2.46, Ex. 2.47, Lemma 2.48) and Exercises 2.48–2.59, plus Def. 2.22 (derivative) and Def. 2.35 (Cartesian product) as needed. Page numbers taken from the running heads of the extracted text. `bll-1998` is not accessible to this participant; none of its locators is newly cited. No supplementary literature as evidence; standard finite group theory (Burnside marks, normal subgroups of S_n, Aut S_6) is named as standard where used, with the argument given where it is short.

**Accuracy and completeness rule.** Every assertion carries a standing. *Source-stated* only with a checked locator. *Independently proved* only with the complete argument in the record, including empty and boundary cases, and for each isomorphism forward and inverse maps, inverse verification and naturality. *Computational evidence* only for what `witness.py` checks, with its range printed. A finite check never upgrades a general claim; a contradicting check withdraws or corrects the statement and is recorded here. A suspected source discrepancy is recorded only after a computational check, with both readings stated.

**Budget.** One working session (about three hours) and one integrated PR. Open questions are recorded as `unknown` or `conjecture`.

## Sources read

- `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06), extracted text: §2.4 pp. 55–59 (Def. 2.40, Ex. 2.41, Prop. 2.42, Def. 2.43, Prop. 2.44, Ex. 2.45, Prop. 2.46, Ex. 2.47, Lemma 2.48), Exercises 2.48–2.59 pp. 71–73, Def. 2.22 p. 43, Def. 2.35 p. 51. The source covers Chapters 1–3 only (contents, pp. i–ii of the extracted text); molecular species, virtual species and the 1998 chapters are not in it. `bll-1998` not accessible here.

## 2026-12-06 — results against the frozen rule

**Method.** Read □ as restriction along ρ_n : S_n → Sym(G[n]) and proved each statement by hand: the double-coset decomposition with explicit forward/inverse maps; the observation that F′ = F□(E^• + E), from which the derivative laws follow by associativity; the right-cancellation theorem through Burnside marks, normal subgroups of S_n and Aut(S_m); the ℘-detection theorem through orbit counts of cyclic subgroups (bll-2013 Ex. 2.50a). `witness.py` (36 checks, 0 failures, about 10 s) checks the source formulas and every finite claim.

**A refuted guess.** I expected the exotic 6-point set T_6 to be invisible to graphs on four vertices (E^•_6□℘^[2] ≅ T_6□℘^[2]). The first run refuted it. A search, outside the witness (scratch scripts: all 56 conjugacy classes of subgroups of S_6 by closure, then marks of restrictions to the image of S_4 on the edges of K_4), found instead (a) the smallest pair, 2E_6 against the orientations X⁶/A₆, explained by the image lying in A_6 (vertex transpositions act on edges as n − 2 transpositions), and (b) transitive pairs of equal restriction, the smallest of index 20: E₃·E₃ against its outer twist. Both pairs, and the refutation itself, are now witness checks; no record statement was written on the wrong guess. The search's full list of transitive pairs is not recorded as evidence.

**A corrected hand computation.** In drafting §6 of the record I first wrote 144 for the C₄ total; the witness gives 96 (a 4-cycle acts on C₄[4] with 3 cycles, not 4). The record states the corrected computation.

**Outcome.** Record library/laws/functorial-composition-as-restriction.md. The open row of derivative-as-restriction §6 on functorial composition is answered there (§6: no descent, either argument); that record itself was not edited (not in this lease).

**Budget.** Within the frozen bound: one session, one PR. Open items recorded as `unknown`.
