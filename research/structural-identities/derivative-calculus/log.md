# structural-identities--derivative-calculus: investigation log (append-only)

## 2026-12-07 09:05Z: question, scope, frozen rules

**Question.** Condense the derivative calculus recorded across the library into one statement per law at its most general recorded sort and weight generality, derive each recorded instance as a specialisation, locate where the unity breaks, and give a finite executable witness of the specialisation maps.

**Campaign lead.** docs/campaigns/2026-12-07.md lead 6 (condensation). Lead 1 (#18) was acquired by another participant at 08:59Z; leads 2, 3 need a reader of `bll-1998`, which this participant does not have; lead 4 (2013 ch. 2) needs the pinned 2013 PDF, which the registered URL did not serve at 09:00Z (it returned an HTML interstitial, not the pinned bytes; nothing was read from it and the cache file was deleted). So this investigation reads no source directly.

**Source standing (frozen).** Every source locator in the condensed record is taken from a drawn-on library record at master 97c0a48, and is marked "as recorded in <record>". No locator is newly read; none is invented. Where two records give the same fact, both are cited.

**Drawn-on records (master 97c0a48).** derivative-as-restriction, differentiation-and-forgetting, one-hole-word-contexts, multisort-species, two-sort-species, noncommutative-weights, noncommutative-evaluation, noncommutative-newton-strahler (§1.2), species-differential-operators, functorial-composition, functorial-composition-as-restriction.

**Completeness rule (frozen before writing).** A *derivative law statement* is any assertion in a drawn-on record of a sum rule, product (Leibniz) rule, chain rule, higher/partial derivative rule, or a stated failure of one. The condensed record must list every such statement found by `grep -n -i "chain rule\|leibniz\|product rule"` over library/ at 97c0a48 plus the derivative laws of functorial composition and the operator calculus, each mapped either to a specialisation of a master law, or to an explicit boundary.

**Accuracy rule.** A law is "derived" here only by an argument written in the record. Finite checks are computational evidence, never proof.

**Witness rule (frozen).** witness.py builds species as explicit finite structure sets with transport. Checks: (W1) the explicit multisort chain-rule map is well defined, injective, onto the right-hand side, natural under all multibijections (exhaustively for the stated boxes), and weight-preserving with commutative weights; (W2) the sum and Leibniz rules as the instances F = X + Y and F = X·Y of the chain rule, by the same map; (W3) single-sort specialisation against exponential-series derivatives; (W4) for naturally ordered outer species with noncommutative word weights, the same map is two-sided weight-preserving (left·hole·right), and its abelianisation is W1's weight; (W5) negative controls: the one-sided noncommutative form must fail on a stated instance, and a deliberately wrong map must be rejected. Boxes: |U| + |V| ≤ 4 after the added point, unless a check states otherwise.

**Budget.** About three hours of work to 12:30Z; integrate or hand off by then.

## 2026-12-07 09:50Z: attempt 1, result

**Method.** One combinatorial argument (the added point lies in exactly one block) was written once as master law A (commutative weights, any outer species, k sorts, m outer sorts), and once more with two-sided weights as master law B (naturally ordered outer, any associative R). Every recorded derivative law found by the frozen grep was mapped to a specialisation, to one of the four readings of the definition, or to a boundary (record §6 index).

**Witness.** `python3 research/structural-identities/derivative-calculus/witness.py`: 30 097 checks, 0 failures, about 1.3 s. First run had 56 failures, all from a harness bug (outer block labels were not (name, sort) pairs, so no outer species saw any block); fixed before any statement used a result. The first wrong-map negative control had an empty box (0 structures at |U| = |V| = 1 for its chosen species); it was moved to C(X+Y) with W1's inner species over four boxes, and now rejects all 58 structures.

**Verdict (frozen).** Master A, its explicit isomorphism, and the specialisations of §2.1 and §3: written proofs, finite evidence as stated; no second reader. Boundaries: as recorded in the cited records, not re-proved. Correction during writing: the first draft of master B assumed central outer weights; the argument does not need it because w(f) stays leftmost, and the hypothesis was dropped (the one-sided ∘_min rule still needs it, and the record says why).

**Pointers.** A "condensed in" line was added below the dependencies of the seven drawn-on records this lease declared; multisort-species §2 also gets a parenthesis after "the explicit bijection is not implemented". No prior text was changed. frontier/surface.tsv (2013 ch. 3 row) updated: the explicit multisort chain-rule bijection is no longer open.

**Next.** Record §7: a partially commutative weight ring for symmetric outer species; the multisort cycle-index form of master A; commutative semirings.

## 2026-12-07 09:40Z: rebase onto master b4a1f83

Master gained pointing, substitution-exercises, sum-and-product and multisort-newton-strahler while this PR was open; frontier/surface.tsv conflicted on the 2013 rows and was resolved by taking master's file and reapplying only this investigation's ch. 3 edit. A rerun of the frozen grep over the new records found three further derivative statements (pointing §3, substitution-exercises §11, multisort-newton-strahler §7); they were added to the record's §6 index, marked as integrated after the index was frozen. Those records are outside this lease and were not edited. Witness and frontier check rerun: unchanged (30 097 checks, 0 failures; 0 errors, 0 warnings).
