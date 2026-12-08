# Investigation log: Knuth's simple-graph equation at n = 5

Investigation `enrichment-and-transport--graph-equation-n5`, mechanism `graph-equation-uniqueness:conjecture-7`. Append-only. Draws on (provenance only): `enrichment-and-transport--graph-equation-uniqueness` at 54b7843f (library/laws/graph-equation-uniqueness.md, its Lemma 2, Theorem 3, Conjecture 7, and its witness §B, read unchanged). Declared write paths: this directory and library/laws/graph-equation-uniqueness.md.

## 2026-12-08 — question, rule and budget (acquired about 06:04Z)

**Question.** graph-equation-uniqueness Conjecture 7: is Γ_{1+Y,℘[2]} the only species F with (1 + Y)·∂_Y F ≅ ℘[2] × F and F(X, 0) ≅ E(X)? Decide n = 5 (q = 10), the first open degree; if it fails, find the mechanism and the smallest explicit counterexample; then try n = 6.

**How chosen.** Run 20261208T055530Z-c9a2d7, preference enrichment and transport, naming this conjecture. Fresh brief at 6f53c02: no flags, nothing needing Louis, three unrelated live holds. `frontier.py evidence "Conjecture 7"` finds only the drawn-on record's own "what's next" and no attempt or dead end.

**Sources.** None beyond the drawn-on record; the question is raised in this library, not in bll-2013 (Ex. 3.30, p. 108, states the equations only). bll-1998 and Janson–Knuth–Łuczak–Pittel: not read, `unknown`.

**Accuracy rule (frozen; the drawn-on record's rule, adopted unchanged).** Every assertion carries a standing. Species isomorphism at fixed n is isomorphism of S_n × S_k-sets, equivalently equal marks at every subgroup (Burnside). *Independently proved* needs a complete written argument. A counterexample must be an explicit species whose two sides are checked isomorphic by fixed-point counts at every subgroup of S_n × S_k, by a computation independent of the theory and of the search that found it. Search results are computational evidence with their range.

**Method.** The drawn-on search (a depth-first chain search over orbit types with a mark matrix at every level) did not reach n = 5 in its budget. New method, `orbit_types.py` (standard library): write (E_k) directly in orbit-type counts, with no table of marks. A transitive free-S_k set is (L ≤ G, L-set A of size k) up to conjugacy and N_G(L)-twist, and
- Res (L, A′) = Σ over L-orbits a of A′ of (L_a, Res A′ − a);
- (L, A) × [k] = Σ over L-orbits a of A of (L_a, Res A);
- Q × (L, A) = Σ over L-orbits x of Q of (L_x, Res A).
`solve.py` puts all levels into one integer program and asks CP-SAT (exact integer arithmetic; ortools 9.15.6755, Python 3.13) to enumerate every solution. Freeness is forced (graph-edge-equations Proposition 4 b), so nothing is lost by using free types only.

**Order of events, stated honestly.** The rule above was adopted at acquisition, but this log was written after the first runs. Before it: the validation runs of the next paragraph and one n = 5 enumeration (26 solutions). The explicit check, the cross-check with the drawn-on search and n = 6 were designed after that run and are reported as such.

**Budget.** One session inside the 3-hour lease, one integrated PR. A run that does not finish in about 50 minutes is recorded as not run.

## 2026-12-08 — results (about 06:15Z)

**Validation of the new search.** It reproduces every count of the drawn-on witness: ℘[2] unique at n = 2, 3, 4; X·E and E unique at n = 3; U × U and 2X² 4 solutions, L·L 64 at n = 2; arcs 36 at n = 3; Γ satisfies the equations in every case.

**n = 5.** 26 solutions, Γ among them (types per level 19, 19, 38, 45, 83, 95, 171, 187, 311, 350, 557; under 2 s). So Conjecture 7 is false.

**Smallest counterexample, explicit (explicit.py, standard library, independent of orbit_types.py and solve.py).** F = Γ except at k = 4, where the orbit of labelled paths P₅ (stabiliser ⟨(23)(45)⟩, acting freely on the four edges; 1 440 points) is replaced by two copies of (S₅ × S₄)/K with K the graph of ⟨(2345)⟩ acting regularly on the labels (720 points each). Checked on explicit sets: freeness in S_k of every set involved; E_3 and E_4 at every graph subgroup up to conjugacy (48 and 92 tests, all homomorphisms L → S_k for the 19 classes of S₅, which with freeness covers every subgroup); F₄ ≇ Γ₄ (24 against 8 fixed points at K); Z_F − Z_Γ = x₁x₄y₄; two mutations detected; Γ itself as a control at E_2, E_3, E_4. RESULT PASS, about 25 s.

**Mechanism.** The change touches only marks at symmetries L that fix no edge of K₅ (f_L = 0) and fix no label. Theorem 3 of the drawn-on record says the equation multiplies such a mark by (f_L)_j = 0 before passing it up, so it never sees it. Written as Proposition 8 of the record (independently proved). Classifying the 26 solutions by their mark differences (computed by the mark formula of the drawn-on Lemma 2 setting): 8 (Γ included) differ from Γ only at such invisible marks, 2 × 2 × 2 independent twists at k = 4, 5, 6. The other 18 also change ν at the double transposition ⟨(23)(45)⟩ (f = 2) with a four-label fixed-point-free action, by +32 or +64, propagated to k = 5, 6 by the factors (2)_1 and (2)_2 and dead by k = 7.

## 2026-12-08 — n = 6 and the twists one by one (about 06:45Z)

**Twists tested singly (twist.py, standard library).** A single-level change D solves the equations iff Σ D(t)·R(t) = 0 and Σ D(t)·(D(t) − P(t)) = 0 in orbit-type counts and Γ_k + D ≥ 0. At n = 5 the three twists (k = 4 paths → 2·⟨(2345)⟩ regular; k = 5 bull → pentagon + 2·⟨(12345)⟩ regular; k = 6 house → 2·⟨(2345)⟩ with label orbits 4 + 2) each pass. At n = 6 the k = 5 twist passes; the k = 4 and k = 6 twists fail (E_k residual in 2 orbit types), as Proposition 8 predicts, since ⟨(2345)⟩ then fixes the edge 16. These failures double as negative controls of the test. twist-output.txt.

**n = 6 search (n6.py).** Build 516 s; types per level 56 … 41 285; Γ satisfies the equations; CP-SAT finds a solution ≠ Γ (differences spread over k = 3 … 12; the solver's choice, not a minimal one). The enumeration's outcome is in n6-output.txt.

**n = 6 enumeration.** Stopped at its 1 500 s budget with 9 558 distinct solutions found (status FEASIBLE, so incomplete): the count at n = 6 is at least 9 558, otherwise unknown.

**Cross-check with the drawn-on search (crosscheck_old.py).** Its witness §B, imported unchanged, was run at n = 5 under a 3 500 s timeout. It was still building its per-level mark matrices when the timeout ended it, so it gives no count: not run, within budget. The n = 5 count therefore rests on the new search, validated by reproducing every earlier count; the counterexample itself rests on the hand proof and explicit.py, neither of which uses the solver.
