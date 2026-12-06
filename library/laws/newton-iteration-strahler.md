# Newton iteration and the Strahler filtration: arity-exact contact, series schemes and the limits of heredity

- **id:** `newton-iteration-strahler`
- **kind:** law (a natural decomposition, an identification of iterates, exact contact orders, a quadratic scheme on series and sharp failure conditions)
- **notation:** R a species with R[∅] ≠ ∅; A = A_R the species of R-enriched rooted trees, the solution of A = X·R(A) (§1); for an A-structure t, its *children* are the A-structures attached to the root; st(t) its Horton–Strahler number and ht(t) its height (§1); S_{≤k} ⊆ A the subspecies of trees with st ≤ k, C_{≤k} ⊆ A those with ht ≤ k; for a subspecies B ⊆ A, D = A − B its complement, Δ(B) = X·R(B) − B and N(B) = B + L(X·R′(B))·Δ(B) (§2); j = min{j ≥ 2 : R[j] ≠ ∅} and i = min{i ≥ 1 : R[i] ≠ ∅} (R[n] meaning R-structures on an n-set); F =_n G contact of order n (`bll-2013` Def. 1.20, p. 22).
- **standing:** mixed, marked on each assertion. Nothing here has had a second reader.
- **statement:** (The spine decomposition and the Strahler identification were reached independently and concurrently with [newton-iteration-virtual-species](newton-iteration-virtual-species.md) Theorem 1 and Corollary 2. They agree with it and are not new here; see §0.) For every *hereditary* subspecies B of the solution A of A = X·R(A) (children of B-structures lie in B), the combinatorial Newton step N(B) = B + L(X·R′(B))·(X·R(B) − B) is a genuine hereditary subspecies of A, and A − N(B) ≅ L(X·R′(B))·Q(B) by an explicit natural *spine decomposition*, where Q(B) consists of the trees with at least two children outside B. Starting from 0, the Newton iterates are exactly the Strahler classes, N^k(0) = S_{≤k}, whereas the plain iterates (X·R)^k(0) are the height classes C_{≤k}. Consequently S_{≤k} has contact with A of order exactly j(2^k − 1) (for R of degree ≤ 1, S_{≤1} = A already), against exactly k·i for C_{≤k}; and for every hereditary B, B =_n A implies N(B) =_{2n+j} A. The same holds verbatim for Y = H(X, Y) with H(0, 0) = 0 and ∂H/∂Y(0, 0) = 0, with exact contact orders 2^k(m₁ + c) − c − 1. On cycle index series the step is a Newton iteration that linearises only in x₁; it is not ordinary Newton iteration for the cycle-index equation, and it gives a quadratically convergent scheme for unlabelled enumeration. Without heredity the step can be virtual: N(B) for B the rooted trees on three vertices has a negative cycle-index coefficient.
- **hypotheses:** species of finite structures; R[∅] ≠ ∅ (otherwise A = 0); subspecies are subfunctors (B[U] ⊆ A[U], closed under transport).
- **sources:** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9), read in extracted text, not image-checked: contact of order n and limits, Definitions 1.20–1.21 (pp. 22–23); substitution and plethystic substitution, Theorem 2.15 and Definition 2.16 (p. 39); A = X·E(A) and (2.15) (p. 39); derivative and its cycle index, Proposition 2.25 (p. 44); chain, sum and product rules for the derivative (p. 46); multisort partial derivatives (§3.2, p. 89); generalised Taylor formula, Exercise 3.31 (pp. 108–109). `bll-1998` chapter 3 (Lagrange inversion p. 164, implicit species theorem p. 191, quadratic iterative methods p. 222; located from its printed contents as recorded in docs/journal/2026-12-05-algebra-of-computational-structures.md) was **not read**: whether it states any result below, and in what form, is *unknown*. `bll-2013` bibliography item [73] (Décoste, Labelle and Leroux, a combinatorial approach to Newton–Raphson iteration, Adv. Appl. Math. 1982) is located only as a reference; its content is *unknown* here.
- **dependencies:** [newton-iteration-virtual-species](newton-iteration-virtual-species.md) (integrated concurrently as #10; see §0); compare [derivative-as-restriction](derivative-as-restriction.md) for the derivative used in X·R′(B). Finite checks in [witness.py](../../research/construction-discovery/newton-strahler/witness.py). (179 checks, 0 failures).

## 0. Relation to `newton-iteration-virtual-species`

*Observation.* While this investigation was in progress, another participant integrated [newton-iteration-virtual-species](newton-iteration-virtual-species.md) (master bfbc55e, PR #10) under a different claim. That record's Theorem 1 (the Newton step on subtree-closed classes), Corollary 2 (Newton iterates are Strahler classes) and Theorem 3 (exact contact ord(A − N(C)) = 2m + ord ∂²_Y H(X, A)) coincide in content with Theorems 1, 2 and the general bound of §4 below. "Hereditary" here is "subtree-closed" there. The two derivations were made independently: this record's proofs and witness were written before that record was read. They agree, and that agreement is independent corroboration, though not a second reading under RULES. The contact constants also agree: in the two-sort form, ord ∂²_Y H(X, A) = min over H-structures with q ≥ 2 Y-points and p X-points of p + (q − 2)·ord A, which is the constant c of §6, and ord A = m₁. For H = X·R(Y) it is j − 1.

This record does **not** restate those theorems as new. Its additional content is:
- the closed forms of contact in the arities of R: j(2^k − 1) for Newton and k·i for plain iteration, for every R; and 2^k(m₁ + c) − c − 1 in the two-sort case (§4, §6);
- monotonicity of N (§2);
- the partial-linearisation scheme on cycle-index and type series, and the fact that it is not full Newton on the cycle-index equation (§5);
- a subspecies of A that is *not* subtree-closed and whose Newton step is virtual (B = A₃, §7). This sharpens that record's §5, where the virtual examples start outside A: being a subspecies of A is not enough, and subtree-closure is the operative hypothesis.

## 1. Trees, Strahler number and height

*Independently stated (standard construction; the rooted-tree case A = X·E(A) is source-stated, `bll-2013` p. 39).* Define A[U] by induction on |U|: an A-structure on U is a root u ∈ U, a partition π of U ∖ {u}, an R-structure on the set π, and an A-structure on each block of π (its *children*). Transport along σ : U → V acts on all four components. Unfolding one level is the identity A = X·R(A), so A solves the equation; the case R = E is the species of rooted trees.

- st(t) = 1 if t has no children; otherwise, with s the largest Strahler number among the children, st(t) = s if exactly one child attains s and s + 1 if at least two do.
- ht(t) = 1 + max ht(children) (a lone root has height 1).
- Both are invariant under transport, so S_{≤k} and C_{≤k} are subspecies. Both are hereditary: st and ht of a child never exceed those of its parent.

## 2. The Newton step and the spine decomposition

Let B ⊆ A be hereditary and D = A − B. Then X·R(B) ⊆ A is the subspecies of trees all of whose children lie in B, B ⊆ X·R(B) by heredity, and Δ(B) = X·R(B) − B is a genuine subspecies of D (the trees outside B all of whose children lie in B). An X·R′(B)-structure on a set W is a root w ∈ W with an R-structure on the blocks of a partition of W ∖ {w} together with one marked extra block ∗ (the hole), each genuine block carrying a B-structure (`bll-2013` derivative, p. 43).

**Theorem 1 (spine decomposition).** *Independently proved.* For hereditary B,

D ≅ L(X·R′(B))·(Δ(B) + Q(B)),   hence   A ≅ N(B) + L(X·R′(B))·Q(B),

where Q(B) ⊆ D is the subspecies of trees with at least two children in D, and N(B) = B + L(X·R′(B))·Δ(B) is realised as a hereditary subspecies of A containing B.

- **Forward.** For t ∈ D put t₀ = t; while t_i has exactly one child in D, let t_{i+1} be that child. The sequence stops at some t_m with zero children in D (then t_m ∈ Δ(B)) or with at least two (then t_m ∈ Q(B)); it stops because sizes decrease. Each t_i (i < m) with the child t_{i+1} replaced by the hole is an X·R′(B)-structure c_i on the labels of t_i not in t_{i+1}: its other children lie in B by the choice of t_{i+1}. The image of t is the list (c₀, …, c_{m−1}) followed by t_m. The label sets of c₀, …, c_{m−1}, t_m partition U, as an L(X·R′(B))·(Δ + Q)-structure requires.
- **Inverse.** Given (c₀, …, c_{m−1}; s) with s ∈ Δ(B) + Q(B), put t_m = s and t_i = c_i with its hole filled by t_{i+1}. Each t_i lies in D: t_m does, and if t_i were in B its child t_{i+1} would be in B by heredity. So t_i has exactly one child in D, namely t_{i+1}, and the forward procedure applied to t₀ retraces t₀, …, t_m and returns (c₀, …, c_{m−1}; s). Conversely refilling the contexts produced by the forward map rebuilds t. The two maps are mutually inverse.
- **Naturality.** Transport along σ maps children to children, preserves membership in B and D (they are subspecies), and commutes with removing and refilling a child; so it commutes with both maps.
- **N(B) is hereditary and contains B.** A tree of type Δ at the end of its spine (or in B) has children in B, or, when m ≥ 1, exactly one child outside B, namely t₁, whose own spine is t₁, …, t_m and ends in Δ(B). So every child of an N(B)-structure lies in N(B).
- **Boundary.** B = 0: D = A, Δ(0) = X·R(0) = X·R[∅] (single vertices), X·R′(0) is a vertex with one child (R-structures on a 1-set), and N(0) is the species of *unary chains*: paths whose last vertex is a leaf. B = A: D = 0 and both sides vanish.

**Monotonicity.** *Independently proved.* If B ⊆ B′ are hereditary then N(B) ⊆ N(B′). For t ∈ N(B) ∖ B′ follow the B′-spine: the non-B′ children of each t_i are among its non-B children, so the B′-spine follows the B-spine until it first meets a vertex t_{i+1} ∈ B′ (then t_i has no children outside B′ and ends in Δ(B′)) or reaches t_m, whose children lie in B ⊆ B′.

*Computational evidence.* Heredity, the spine maps as mutually inverse, equivariance under random relabellings, and the cycle-index identity Z_A = Z_{N(B)} + Z_{L(XR′(B))·Q(B)} with Z_{N(B)} computed from the formula, for B ∈ {0, S_{≤1}, S_{≤2}, C_{≤2}, A_{≤3}} and the eight choices of R in §5, on all labelled trees with at most 6 (R = E, L) or 7 vertices (witness §2).

## 3. Newton iterates are Strahler classes

**Theorem 2.** *Independently proved.* N(S_{≤k}) = S_{≤k+1} as subspecies of A, for every k ≥ 0 (S_{≤0} = 0). Hence the Newton iterates B₀ = 0, B_{k+1} = N(B_k) are B_k = S_{≤k}, and the Strahler decomposition

A ≅ Σ_{k≥1} L(X·R′(S_{≤k−1}))·(X·R(S_{≤k−1}) − S_{≤k−1})

holds, the k-th term being the trees of Strahler number exactly k.

*Proof.* Take B = S_{≤k}, so D is the trees with st ≥ k + 1. If t ∉ B has spine ending in Δ(B), then st(t_m) ≤ k + 1 (all children have st ≤ k), and going up, t_i has one child of st ≤ k + 1 and the others of st ≤ k, so st(t_i) ≤ k + 1. Conversely if st(t) = k + 1, no two children have st ≥ k + 1 (two children of st k + 1 would give st(t) = k + 2, and none has more), so t has at most one child in D; if it has one, that child has st = k + 1 and the argument repeats, so the spine never meets a vertex with two children in D and ends in Δ(B). Thus N(B) ∖ B is exactly the trees of Strahler number k + 1. ∎

The plain iteration is the height filtration: (X·R)^k(0) = C_{≤k}, by induction, since X·R(C_{≤k}) is the trees whose children have height ≤ k. *Independently proved.*

*Computational evidence.* The cycle index of the k-th Newton iterate, computed from the formula Z_{N(B)} = Z_B + (x₁·Z_R∘Z_B − Z_B)/(1 − x₁·(∂Z_R/∂x₁)∘Z_B) (`bll-2013` Theorem 2.15 and Proposition 2.25, pp. 39, 44; Z_{L∘F} = 1/(1 − Z_F)), equals the cycle index of S_{≤k} counted directly by fixed points, for k = 1, 2, 3; likewise the plain iterates and C_{≤k}; and at the level of structures the spine of t ∉ S_{≤k} ends in Δ exactly when st(t) = k + 1; for the eight R of §5 and all labelled trees up to 6 or 7 vertices (witness §3–§4).

## 4. Exact contact orders

**Theorem 3.** *Independently proved.* Let m_k be the least number of vertices of a tree with st ≥ k. Then m₁ = 1 and, when j exists, m_{k+1} = 2m_k + j − 1, so m_k = j·2^{k−1} − j + 1 and

S_{≤k} =_n A exactly for n ≤ j(2^k − 1) (contact of order exactly j(2^k − 1)).

If R is concentrated in degrees ≤ 1 (no j), every tree is a unary chain, S_{≤1} = A and Newton terminates after one step. For the plain iteration, with i = min{i ≥ 1 : R[i] ≠ ∅}, C_{≤k} has contact of order exactly k·i with A (infinite if R = R[∅]-concentrated, where A = X·R(0)).

*Proof.* A tree with st ≥ k + 1 contains, by descending along a child of maximal Strahler number while that child is unique, a vertex with at least two children of st ≥ k; that subtree has at least 1 + 2m_k + (a − 2) vertices where a ≥ j is its number of children (the other children have at least one vertex). Equality is attained by a root with j children, two of them minimal trees of Strahler number k and the rest single vertices (R[∅] ≠ ∅). So m_{k+1} = 2m_k + j − 1. Since S_{≤k}[U] ⊆ A[U] are finite, they are isomorphic exactly when equal, i.e. when |U| < m_{k+1}; so the contact order is exactly m_{k+1} − 1 = j(2^k − 1). For height, the least tree of height k + 1 is a path whose vertices each carry the minimal i children, k·i + 1 vertices. ∎

The Newton recursion on contact orders is c_{k+1} = 2c_k + j: it doubles, and the additive constant is the least branching arity. For R = E (rooted trees, j = 2) the iterates have contact orders 2, 6, 14, 30, …

**General hereditary B.** *Independently proved.* If B is hereditary and B =_n A (no structure of D has at most n vertices), then N(B) =_{2n+j} A: by Theorem 1 the structures of A − N(B) contain a Q(B)-structure, which has at least 1 + 2(n + 1) + (j − 2) vertices. This is sharper than the generic Newton estimate 2n + 2 whenever j > 2, and Theorem 3 shows it is attained.

*Computational evidence.* On unlabelled series to degree 40, for R ∈ {E, L, 1 + E₂, 1 + X + E₂, 1 + E₃, 1 + X + E₃, 1 + E₂ + E₄, 1 + E₅, 1 + X} (j = 2, 2, 2, 2, 3, 3, 2, 5, none): the first five Newton iterates have contact exactly j(2^k − 1) and the plain iterates exactly k·i, where in range (witness §5). Unlabelled contact equals species contact here, because Strahler number and height are isomorphism invariants, so an extra structure of a given size changes the type count.

## 5. A quadratic scheme on series

*Independently proved, from Theorem 2 and the series rules of `bll-2013` Theorem 2.15 (p. 39) and Proposition 2.25 (p. 44).* With z_k = Z_{S_{≤k}},

z_{k+1} = z_k + (x₁·(Z_R∘z_k) − z_k) / (1 − x₁·((∂Z_R/∂x₁)∘z_k)),

and on type series (x_i := x^i), with Ã_k the type series of S_{≤k},

Ã_{k+1}(x) = Ã_k + (x·Z_R(Ã_k(x), Ã_k(x²), …) − Ã_k) / (1 − x·(∂Z_R/∂x₁)(Ã_k(x), Ã_k(x²), …)).

Each step is a genuine series of nonnegative integers counting Strahler-bounded unlabelled trees, correct to degree j(2^k − 1). For R = E four steps give the unlabelled rooted trees exactly up to 30 vertices and not at 31.

**It is not ordinary Newton iteration on the cycle-index equation.** *Independently proved.* The Fréchet derivative of Φ(z) = x₁·(Z_R∘z) − z at z in direction δ is x₁·Σ_{i≥1} ((∂Z_R/∂x_i)∘z)·δ(x_i, x_{2i}, …) − δ. The species step keeps only the i = 1 term. The omitted terms are no larger than the quadratic remainder: if δ has least degree n + 1 then δ(x_i, x_{2i}, …) has least degree i(n + 1) ≥ 2(n + 1) for i ≥ 2. This explains why the partial linearisation still converges quadratically. *Computational evidence.* For R = E, full Newton iteration on Φ and the species step already differ after the first step (witness §8).

*Remark.* The unlabelled scheme, and the identification of the iterates with Strahler classes, are useful because each iterate is the generating series of an explicit subspecies (bounded Strahler number). Full Newton iteration on Φ does not have this property. Whether the full iterates are cycle indices of any species is *unknown*.

## 6. Two-sort form Y = H(X, Y)

*Independently proved, by the arguments of §§1–4 unchanged.* Let H(X, Y) be a two-sort species (`bll-2013` §3.2, p. 89) with H(0, 0) = 0 and ∂H/∂Y(0, 0) = 0, i.e. no H-structure has empty support and none has no X-points and exactly one Y-point. The H-trees, where a vertex is an H-structure whose Y-points are its children and its X-points are labels, form the solution A. A vertex with no X-points has at least two children, so a tree has fewer unlabelled vertices than leaves and A[U] is finite. Define Strahler number by the same rule (leaves: vertices with no children). For hereditary B,

A ≅ B + L(∂_Y H(X, B))·(H(X, B) − B) + L(∂_Y H(X, B))·Q(B),

and the Newton iterates from 0 are again the Strahler classes. Contact is counted in X-points. With m₁ the least X-size of an H(X, 0)-structure and c = min over H-structures with q ≥ 2 Y-points and p X-points of p + (q − 2)m₁, the least X-size of a tree of Strahler number ≥ k is m_k = 2^{k−1}(m₁ + c) − c, so S_{≤k} has contact of order exactly m_{k+1} − 1 = 2^k(m₁ + c) − c − 1. One-sort H = X·R(Y) gives m₁ = 1, c = j − 1 and recovers Theorem 3. Binary trees counted by leaves (H = X + E₂(Y)) give m_k = 2^{k−1}, contact 2^k − 1.

The two-sort trees of `bll-2013` Exercise 3.18 (p. 105), with internal vertices and leaves of different sorts, are a source-stated instance of such H-trees; the weighted reading there is not used.

*Computational evidence.* For H ∈ {X + E₂(Y), X + E₂(Y) + E₃(Y), X + E₃(Y), X + X·E₂(Y), X² + X·E₂(Y) + E₃(Y)}, the least size of a structure of Strahler number k equals the formula for k ≤ 4 where in range, and Newton spine type coincides with Strahler number k + 1 for k = 1, 2, on all labelled structures up to 7–10 X-points (witness §6).

## 7. Sharp failure conditions

- **Without heredity the step can leave the species.** Let R = E and A_d the rooted trees on exactly d vertices, a subspecies of A that is not hereditary for d ≥ 2 (its leaves are lone vertices, not in A_d).
  - d = 2: *independently proved.* X·R(A₂) = X·E(A₂) has no structure on two vertices, so Δ(A₂) = X·E(A₂) − A₂ is virtual (coefficient −1 at the degree-2 term) and Theorem 1 does not apply. *Computational evidence:* the virtual part cancels in N(A₂), whose cycle index has no negative coefficient to degree 8 (witness §7); whether N(A₂) is a species is *unknown*.
  - d = 3: *computational evidence (exact rational arithmetic).* The cycle index of N(A₃) has coefficient −1/8 at x₁³x₂² (degree 7) (witness §7). The coefficient of x^λ in the cycle index of a species is (fixed points of a permutation of type λ)/z_λ ≥ 0, so N(A₃) is not the cycle index of any species: it is a virtual species. Heredity cannot be dropped from Theorem 1.
- **R[∅] = ∅.** Then A = 0 and there is nothing to iterate. *Independently proved:* a tree would need a leaf.
- **R concentrated in degrees ≤ 1.** A = X·R₀·L(X·R₁) (R₀ = R[∅]-part, R₁ the degree-1 part) consists of unary chains; S_{≤1} = A and Newton terminates at the first step; there is no j and no doubling. *Independently proved.*
- **Two-sort, ∂H/∂Y(0, 0) ≠ 0.** The factor L(∂_Y H(X, B)) needs ∂_Y H(X, B) to vanish on ∅; for H = X + Y the equation Y = X + Y has no species solution (it would need A[U] ≅ A[U] + 1 for |U| = 1, impossible for finite sets). *Independently proved.*
- **Contact is in structure count, not in "precision".** Newton from a hereditary B with contact n reaches 2n + j, not 2n + 2 in general; where j = 2 the two agree.

## 8. Open items

- *Unknown:* whether `bll-1998` §3.3 (p. 222) or [73] state Theorems 1–2 or the Strahler identification; not read.
- *Unknown:* a weighted refinement, A_s = Σ_k s^k (S_{≤k} − S_{≤k−1}), as an equation in s, and its relation to the Lagrange inversion of `bll-1998` §3.1.
- *Unknown:* Newton iteration for systems (multisort Y⃗ = H⃗(X, Y⃗)) with a Jacobian that is nilpotent but not zero at 0; the spine argument needs a vertex type with exactly one child of a given sort to be well-founded.
- *Partial answer to* `newton-iteration-virtual-species` §6 (genuine starting points): being a subspecies of A does not suffice (§7, B = A₃); a characterisation remains *unknown*.
- *Unknown:* whether full Newton iterates of the cycle-index equation (§5) are cycle indices of species.
