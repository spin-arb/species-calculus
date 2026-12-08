# structural-identities--associative-multiplicative: investigation log (append-only)

## 2026-12-08 02:57Z: question, scope, frozen rules

**Question.** Which multiplicative species F_P (library/laws/multiplicative-species.md) admit a natural isomorphism F(X + Y) ≅ F(X)F(Y) that is associative but not necessarily symmetric? That record's §4 proves associative + symmetric forces E(aX), notes T_b is associative and not symmetric, and leaves the associative case unknown (§7). Launch preference: structural identities and natural isomorphisms.

**Coverage ordering.** Every unobstructed 2013 row of frontier/surface.tsv has had a first pass; the bll-1998 rows have no freely available copy. This deepens 2013 ch. 2 (§2.1, §2.3, Ex. 2.44 b) through an open item of an existing record. No source text is read; only operations already located in sum-and-product, cartesian-product and multisort-species are used.

**Hypotheses.** Finite species as families of finite S_n-sets; naturality of θ in pairs of bijections; associativity under the canonical identification of iterated cartesian products.

**Accuracy rule (frozen).** "Proved" only by an argument written in the record. Finite enumerations are computational evidence, stated with their bounds. External mathematics (Coxeter presentation of S_n) is cited as standard; Yang–Baxter literature is a lead, cited, not admitted; anything recalled from it and not checked is labelled so.

**Witness rule (frozen).** witness.py (pure Python, a ≤ 4) and census.c (C, a ≤ 5): exhaustive enumeration of involutions of A × A, braid test, fixed points of every cycle type for n ≤ 5, power sums, root identification by Newton's identities; Python enumeration cross-checked against brute force for a ≤ 3. Pass: every check passes and every named control is detected.

**Budget.** About two hours of work (to about 05:00Z), lease to 08:56Z.

## 2026-12-08 03:20Z: attempt 1, result

**Route.** Peeling points along a total order turns associative θ into coordinates F[U] → A^n; transport invariance and the concatenation rule show S_n acts on A^n through a local β on A², which must be involutive and braided; conversely such a β defines a species with a strictly associative θ (Coxeter presentation). P is then read from the fixed-pair digraph of β (walk formula), because S_n-fixed points of F_P count p_n(α).

**Census.** First Python enumeration of all involutions of A² was too slow for a = 4 (46 million involutions); replaced by backtracking with partial braid checks (cross-checked against brute force for a ≤ 3). a = 5 in C, about 4 minutes. Realised P for a ≤ 5: exactly the partitions of a (integer roots); non-degenerate classes 1, 2, 5, 23, 88 are exactly the E(aX) classes. The working hypothesis before computing was that integer roots would be forced; nothing contradicted it. An attempt at a general proof (that D_β's walk series has integer poles) did not close: transitivity of D_β fails (β(x, y) = (τy, τx)), so D_β is not an equivalence relation; recorded as Conjecture 6.

**Witness.** 3 257 checks, 0 failures, 3 of 3 controls detected (non-braided involution gives ill-defined S_3 action; identity instead of flip on mixed pairs breaks the product; x² − 4x + 2 absent from a = 4). An earlier witness revision called the brute-force enumerator for a = 4 and was stopped; not evidence.

**Verdict (frozen).** Theorems 1–3 and Proposition 4: written proofs. Theorem 5: exhaustive computation, a ≤ 5. Conjecture 6 open. No second reader.
