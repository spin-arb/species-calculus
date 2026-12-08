# Investigation log: the Lie algebra of species substitution and centralisers of non-free species

Investigation `construction-discovery--centraliser-lie-algebra`. Append-only. Draws on library/laws/commuting-species.md and library/laws/iteration-times.md at 0b9dfc8 (provenance only). commuting-species §4–§5 leave open which species commute with a non-free G = X + G_k + ⋯ (X + E₂, X + C₃, X + X·E₂): the cycle-index centraliser was observed one-parameter (O1, unproved), and even granting it "deciding H ≅ G^{∘r} needs a Burnside-level argument".

## 2026-12-08 — frozen rule

Written after a short exploration and before any measured computation, record or witness.

**Question.** Build the Lie algebra of the pro-unipotent group of (rational, virtual) substitutions X + ⋯ at the Burnside level, i.e. in mark coordinates at every subgroup class, not only at cyclic subgroups. Show species-level commutation is equivalent to vanishing of a bracket of logarithms. Then compute, for G = X + E₂, X + C₃, X + X·E₂, the Lie centraliser of log G in mark coordinates and test whether it is the line through log G (which with iteration-times would make the species centraliser exactly {0} ∪ {G^⟨t⟩ : t ∈ T(G)}). Prove what can be proved; otherwise record the precise obstruction (the leading-order kernel and what the next order does to it).

**Hypotheses to test.** (i) δ_W(F) = d/dt F∘(X + tW) at t = 0 is a derivation given at marks by the K-invariant partitions whose non-singleton blocks form one K-orbit. (ii) log of f ↦ f∘H equals δ_{W_H} with W_H its value at X; so G∘H ≅ H∘G iff {W_G, W_H} = 0 with {W, V} = δ_W V − δ_V W. (iii) The Lie centraliser of log(X + E₂) is one-dimensional in every degree the computation can project to. (iv) The leading-order kernel {E₂·C : C′ = 0} is killed at the next order.

**Sources allowed.** `bll-2013` (SHA-256 8367784c…445b9), extracted text, only for definitions already located in the drawn-on records (Definition 1.3 p. 9, Definition 2.14 p. 37, Theorem 2.15 p. 39, p. 42, Definition 2.22 p. 43, Leibniz rule p. 46). `bll-1998` not accessible: anything it states is `unknown`. Logarithms of unipotent automorphisms over ℚ and pro-unipotent exp/log are standard facts, stated as used.

**Accuracy rule.** Independently proved only with the complete argument written in the record. Computational evidence only for what witness.py checks with its range printed; finite truncations never upgrade a general claim; the witness never takes an expected value from the record's proofs. Marks at every subgroup class (a complete invariant over ℚ) are the only species-level equality test. Every named mutation must be detected. No conjecture written as a result.

**Budget.** One working session (about three hours of compute and writing), pure-Python witness under ten minutes, degrees ≤ 7 (S₇ has 96 subgroup classes), one integrated PR.

## Attempts

### Attempt 1 — a chain-rule derivative (rejected before measurement)

First idea: δ_W(F) = F′·W (one marked point replaced by W). It is a derivation but not the derivative of substitution: an orbit of s ≥ 2 blocks also contributes one factor t in the mark formula, which is where p_{2i} terms of the cycle-index derivation come from. Kept as mutation M1 (exp(log G) ≠ G for G = X + E₂).

### Attempt 2 — Burnside engine, slow classifier

engine.py: subgroup classes of S_n by adding cyclic subgroups to class representatives; classification by an invariant (order, orbit sizes, element cycle types) plus a brute-force conjugacy test. Correct to n = 6 (classes 1, 1, 2, 4, 11, 19, 56) but did not finish n = 7 within 12 minutes. Replaced by a dictionary of all conjugates (enumerated over left cosets of H) and normaliser-orbit deduplication of the cyclic subgroups added: n = 7 (96 classes) in about 60 s. S₈ (296 classes, about 151 000 subgroups) is out of reach for this design.

### Attempt 3 — Lie centralisers (measured under the frozen rule)

Unknown V of degrees 2..N, equations {log G, V} = 0 in degrees ≤ N + 1, nullspace over ℚ, projection onto degrees ≤ M compared with span(log G).
- With degrees ≤ 6 (N = 5): X + E₂ span through 4; X + C₃, X + X·E₂, X + X² span through 4 (X + X² rank 1 at 4 only once degree 7 is in; with degree 6 it was rank 2 at 4).
- With degrees ≤ 7 (N = 6): X + E₂ span through 5 (solution space dim 8); X + C₃, X + X·E₂ through 4 (dim 58); X + X² through 4 (dim 10).
- The leading-order kernel at marks is G_k·ker(d/dX) (proved for atomic G_k; dimensions 1, 2, 7 in degrees 4, 5, 6 for E₂), and the degree-4 element E₂·(X² − 2E₂) is killed at degree 6 (W6). So rigidity through degree 5 for X + E₂ is a second-order effect.
- No closed proof of the second-order elimination was found within budget; the general statement is recorded as a conjecture.

### Outcome

library/laws/substitution-lie-algebra.md: the construction (§1–§2, proved), the commutation criterion and leading order (Theorem 5, proved), exact finite rigidity (Theorem 6, Corollary 7), conjecture and remaining route (§4). witness.py: 65 checks, 0 failures, M1–M3 detected, about 60 s.
