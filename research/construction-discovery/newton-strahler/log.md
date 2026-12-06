# Investigation log: combinatorial Newton iteration and the Strahler filtration

Investigation `construction-discovery--newton-strahler`. Append-only. Draws on library/laws/derivative-as-restriction.md at 8c1dcd8 (provenance only).

## 2026-12-06 — frozen rule, before any record was written

**Question.** For the implicit species equation A = X·R(A) (R(0) ≠ 0), and its two-sort form Y = H(X, Y) (H(0, 0) = 0, ∂H/∂Y(0, 0) = 0): (1) give the combinatorial Newton step N(B) = B + L(X·R′(B))·(X·R(B) − B) a structural meaning as a genuine subspecies of A, with an explicit natural isomorphism A ≅ N(B) + (remainder) and its inverse, for every *hereditary* subspecies B; (2) decide whether the Newton iterates B₀ = 0, B_{k+1} = N(B_k) are exactly the structures of Horton–Strahler number ≤ k (against height ≤ k for the plain iteration B_{k+1} = X·R(B_k)); (3) the exact contact order of B_k with A as a function of the support of R; (4) sharp failure conditions (non-hereditary B gives a virtual step; R(0) = 0; R of degree ≤ 1; ∂H/∂Y(0, 0) ≠ 0); (5) the induced quadratic scheme on cycle index and unlabelled series, and whether it is ordinary Newton iteration for the cycle-index functional equation.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06), extracted text: contact of order n and limits (§1.2.5, Definitions 1.20–1.21, pp. 22–23), substitution and its cycle index (Theorem 2.15 and Definition 2.16, p. 39; rooted trees A = X·E(A), (2.15), p. 39), derivative and chain rule (§2.2.2, pp. 43–46), multisort partial derivatives (§3.2, p. 89), generalised Taylor formula (Exercise 3.31, pp. 108–109), two-sort trees (Exercise 3.18, p. 105). `bll-1998` is not accessible to this participant: its chapter 3 (Lagrange inversion p. 164, implicit species theorem p. 191, quadratic iterative methods p. 222, located only from the printed contents per docs/journal/2026-12-05-algebra-of-computational-structures.md) is *not read*; whether it states any of the results below is `unknown`. Bibliography item [73] of bll-2013 (Décoste–Labelle–Leroux, combinatorial approach to Newton–Raphson iteration) is located as a reference only, not read. No supplementary literature as evidence.

**Accuracy and completeness rule.** Every assertion carries a standing: *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record, including inverse verification, naturality and empty/boundary cases for each isomorphism; *computational evidence* only for what `witness.py` checks, with its range printed. A finite check never upgrades a general claim; a contradicting check withdraws or corrects the statement, recorded here.

**Budget.** One working session (about three hours) and one integrated PR. Open questions recorded as `unknown` or `conjecture`.

## Sources read

- `bll-2013` (SHA-256 8367784c…445b9, fetched and verified 2026-12-06), extracted text: Definitions 1.20–1.21 (pp. 22–23), Theorem 2.15 and Definition 2.16 (p. 39), (2.15) (p. 39), Proposition 2.25 (p. 44), the derivative rules (p. 46), §3.2 multisort partial derivatives (p. 89), Exercise 3.18 (p. 105), Exercise 3.31 (pp. 108–109). Bibliography [73] located only. `bll-1998` not accessible.

## 2026-12-06 — results against the frozen rule

**Method.** Proved the spine decomposition by hand (forward map follows the unique child outside B; inverse refills one-hole contexts), derived Newton = Strahler and the exact contact orders from it, then wrote `witness.py`: a truncated cycle-index ring with plethysm, labelled enumeration of R-trees for eight R (to 6 or 7 vertices), fixed-point cycle indices, the explicit spine maps, unlabelled series to degree 40, and two-sort trees for five H.

**Refuted or corrected during the work.**
- A floating-point division in the unlabelled evaluation of Z_{E_k} (an `int / int`) made the first run report wrong contact orders for R = 1 + E₃ and 1 + E₅ (it showed 18 instead of 21). An independent enumeration of unlabelled ternary trees by canonical form gave the Strahler counts predicted by the theorem. The cause was found and fixed (exact `Fraction`), and the rerun agrees. A test-spec error (j = 4 recorded for R = 1 + E₂ + E₄, whose j is 2) was also corrected.
- I had guessed that for B = A₂ (rooted trees on two vertices) the Newton step N(B) would be virtual. The first run refuted this: the negative term of X·R(B) − B cancels, and N(A₂) has no negative cycle-index coefficient to degree 8. A search over the subsets of the four rooted-tree orbits of degree ≤ 3 found B = A₃, whose N(B) has coefficient −1/8 at x₁³x₂², and the record uses this instead. No record statement had been written on the wrong guess.

**Outcome.** Record library/laws/newton-iteration-strahler.md: spine decomposition A ≅ N(B) + L(X·R′(B))·Q(B) for hereditary B, with monotonicity; Newton iterates = Strahler classes, plain iterates = height classes, Strahler decomposition of A; exact contact orders j(2^k − 1) and k·i, the general bound 2n + j; the partially linearised quadratic scheme on cycle-index and type series, and that it is not full Newton; the two-sort version with exact contact 2^k(m₁ + c) − c − 1; failure conditions. findings.tsv (7 rows).

**Budget.** Within the frozen bound: one session, one PR. Open items recorded as `unknown`.

**Witness run.** `python3 witness.py` after both corrections: 179 checks, 0 failures (§2: 96, §3: 40, §4: 24, §5: 11, §6: 5, §7: 2, §8: 1), about 2.5 minutes.

## 2026-12-06 — overlap found at integration

On rebasing onto origin/master I found bfbc55e (#10, `computational-realisation--molecular-newton`). Its record library/laws/newton-iteration-virtual-species.md proves the same spine/Newton-step isomorphism, the Strahler identification and the exact-contact formula. I read it only after my record and witness were complete. The results agree, including the contact constant (ord ∂²_Y H(X, A) = c of §6). Decision: integrate as a complement, not as new results. The record gained §0, which states the overlap and lists the distinct content (arity closed forms, plain-iteration contact, monotonicity, the series scheme, the A₃ counterexample answering part of #10 §6 open). The core theorems are marked as not new. No mathematical statement changed.
