# Investigation log: the residue of the Lyndon factorisation as species

Investigation `enrichment-and-transport--lyndon-residue`. Append-only. Draws on (provenance only) library/laws/coloured-cycles-lyndon.md at dbfc92c.

## 2026-12-08 — frozen rule, before any record or witness was written

**Why this.** Run 20261208T034837Z-566006, preference enrichment and transport, with the coloured-cycle questions left open tonight. coloured-cycles-lyndon §7 leaves two items *unknown*: a natural description of the virtual species P(X_τ) = E(C̄(X_τ)) − L(X_τ), whose type series is zero, and whether its Proposition 3.4 (the bijection realising p₂x²/(1 − p₁x)) can be chosen compatible with the S_n-actions. No other record or live hold touches them (`frontier.py evidence Lyndon`, `evidence "coloured cycle"`; live holds at dbfc92c are sort-types-functorial, yang-baxter-integer-roots and cardinality-restriction-second-reading).

**Question.** (1) Is the Lyndon factorisation a natural transformation between L(X_τ) and E(C̄(X_τ)) in either direction, and if so what are its fibres? (2) What is P's reduced molecular form (positive and negative parts with no common molecule), and its labelled series and cycle index? (3) Is there a species-level form of Proposition 3.4: is the non-asymmetric part of E(C̄(X_τ)) isomorphic to any species of the shape (monochrome pair)·G?

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9) only through the definitions already located in coloured-cycles-lyndon (Definitions 3.8, 3.9; Exercise 3.7, pp. 96–97); no new source reading is needed, and none is cited beyond those locators. `bll-1998` not accessible. Lie-theoretic analogues (free Lie algebras, Poincaré–Birkhoff–Witt) are not admitted sources and are not used.

**Accuracy and completeness rule.** Every assertion carries a standing; *independently proved* only with the complete argument in the record, including both directions of each bijection, naturality (equivariance under every relabelling, not only the identity) and the empty and size-1 cases. The witness computes isomorphism types and automorphism orders by orbit enumeration under generators of S_n, independently of the Lyndon reading, and computes cycle-index coefficients by direct fixed-point counting, independently of the product formula. Finite checks never upgrade a general claim. Each check family is mutated at least once and must detect the mutation.

**Budget.** One working session (about two hours), one witness, one record, one integrated PR. Whatever is not settled goes to `unknown`.

## 2026-12-08 — witness

`witness.py` (pure Python, exact arithmetic; weights polynomials in t₁, …, t_m) enumerates coloured linear orders and coloured permutations with primitive cycles for m = 1, 2 with n ≤ 6 and m = 3 with n ≤ 5. It computes types and |Aut| as orbits under (0 1), (0 1 … n−1), brute-forces Aut(s) over S_n for n ≤ 5, and computes cycle-index coefficients by fixed-point counting at one permutation per cycle type. First run: 14 failures, all in the Z_{L(X_τ)} expectation, which the witness had written as p₁ⁿ/n! instead of p₁ⁿ (a witness error, not a mathematical one; only the identity fixes a linear order, so |L[n]|_w/n! = p₁ⁿ). After the fix: 1 011 314 checks, 0 failures. The first mutation pass left four families silent: three mutated runs crashed before printing their family line, and the cut and Φ families lacked a mutation that keeps the run going. Added non-crashing mutations (an unnatural reversal in the cut, every point its own cycle, monochrome runs instead of Lyndon factors) and guards. Second pass: every one of the 13 families detects its mutation (mutation-output.txt).

## 2026-12-08 — results against the frozen rule

**Outcome.** Record library/laws/lyndon-residue.md. (1) The Lyndon factorisation is a natural epimorphism L(X_τ) → E(C̄(X_τ)), bijective on types, with Aut-torsor fibres; no natural map runs back. Equivalently, L(X_τ) ≅ E^ord(C̄(X_τ)) canonically, the general fact being that ordered assemblies rigidify E of any asymmetric species. (2) The residue P has molecular form Σ_μ w(μ)(Π_u E_{r_u}(X^{|u|}) − X^{|μ|}), reduced form N − L_rep with both parts of type series p₂x²/(1 − p₁x), and closed labelled series and cycle index. (3) No species of shape (degree-2 species)·G is isomorphic to N, because monochrome fixed-point assemblies have transitive automorphism groups. So Proposition 3.4 of coloured-cycles-lyndon has no equivariant form of that shape. Its asymmetric half lifts, but only non-canonically.

**Not done.** No second reader. A canonical isomorphism L_rep ≅ Σ_i t_i²X²·L(X_τ) stays unknown.

**Budget.** Within the frozen bound: one session, one PR.
