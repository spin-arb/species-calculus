# The dissymmetry identity for trees

- **id:** `dissymmetry-trees`
- **kind:** law (natural isomorphism with explicit forward map, inverse, naturality and boundaries; plus its enumerative corollaries)
- **notation:** A = species of trees (simple connected acyclic graphs on U). A^• = vertex-pointed, A^- = edge-pointed, A^→ = arc-pointed (an arc is an edge with a chosen direction). R = rooted trees = A^•. E₂ = unordered pairs. All structures are finite, F[U] finite.
- **standing:** independently proved (§2); computational evidence in `research/species-foundations/dissymmetry-trees/witness.py` (160 542 checks, 0 failures). Source anchoring to `bll-1998` is by *chapter title only* (ch. 4, pp. 277–340, "Dissymmetry theorem for trees"); no page, theorem number or statement has been read, because no copy was accessible. Nothing here has had a second reader.
- **statement:** A + A^→ ≅ A^• + A^- as species, by an explicit natural isomorphism built from the centre of a tree. Consequences: A^→ ≅ R², A^- ≅ E₂(R), hence A ≅ₓ R + E₂(R) − R² (Otter's formula) in the sense of virtual species/series, and Z_A = Z_R + E₂∘Z_R − Z_R².
- **hypotheses:** n ≥ 1 vertices; for n = 1 there are no arcs or edges.
- **sources:** `bll-1998` ch. 4 title only (see standing); the argument is the classical centre argument and is self-contained. Cross-check: unlabelled counts 1,1,1,2,3,6,11,23,47,106,235,551 (n = 1..12) agree with an independent canonical-form enumeration for n ≤ 8 and with the number sequence recorded in the witness (the sequence is from memory of the standard tree-count sequence; only the n ≤ 8 values were independently enumerated here).
- **dependencies:** none beyond the definitions above; related: [species-differential-operators](species-differential-operators.md) for pointing.

## 1. Counting shadow

For a tree on n vertices: |vertices| − |edges| = 1, |arcs| = 2|edges|. So |A^•| + |A^-| = n + (n−1) = 2n−1 = 1 + 2(n−1) = |A| + |A^→| per tree. The theorem upgrades this equality to a natural bijection.

## 2. The isomorphism (independently proved)

**Centre.** Repeatedly deleting all leaves of a tree with ≥ 3 vertices leaves a tree with fewer vertices; it stops at one vertex (centre c, type v) or one edge (centre e₀, type e). The centre is defined from the graph alone, so it commutes with every relabelling (naturality of the centre). Let d(x) = distance from x to the centre (to the nearer endpoint of e₀ for type e).

**Forward map Φ : A + A^→ → A^• + A^-** on a tree t:
- the unpointed t ↦ its centre (vertex if type v, edge if type e);
- an arc u→w along the central edge (type e only) ↦ the vertex u;
- any other arc u→w with d(w) < d(u) (*inward*) ↦ the vertex u (its tail);
- any other arc u→w with d(w) > d(u) (*outward*) ↦ the edge {u, w}.

**Why it is a bijection.** Every non-central vertex has exactly one inward arc (to its unique neighbour nearer the centre), so inward arcs ↔ non-central vertices. Every non-central edge has exactly one outward arc ↔ non-central edges. Type v: the vertices are {c} ∪ non-central vertices (hit by t and inward arcs) and the edges are exactly the non-central edges (hit by outward arcs). Type e: both endpoints of e₀ are hit by the two central arcs (as tails), all other vertices by inward arcs, e₀ by t, other edges by outward arcs. Inverse: read the pointed element; a vertex v ≠ centre goes to its inward arc (or, type e, to its central arc if an endpoint), a non-central edge to its outward arc, the centre to t.

**Naturality.** Φ is built only from centre, distance and incidence, all preserved by relabelling.

**Boundary.** n = 1: A + A^→ = 1 + 0 and A^• + A^- = 1 + 0 (centre vertex). n = 2: centre is the single edge; t ↦ edge, the two arcs ↦ the two vertices.

**What is preserved/forgotten.** Φ is not a map between pointed structures that respects the pointing (it deliberately moves the pointer to a canonical place); it is an isomorphism of species, so it preserves automorphism data: Aut(t) acts on both sides compatibly.

## 3. Corollaries (independently proved)

- A^→ ≅ R × R: delete the arc; the two components are rooted at its endpoints (ordered pair, since the arc has a direction). A^- ≅ E₂(R): same, unordered. A^• = R by definition.
- Hence A + R² ≅ R + E₂(R), in numbers a(x) = r(x) + (r(x)² + r(x²))/2 − r(x)², i.e. a = r − (r² − r(x²))/2 (**Otter's formula**), with r = x·Exp(r) the recursive equation of rooted trees (substitution and cycle index forms are routine and not re-derived here).
- Labelled: counting n^{n-2}, n^{n-1}, (n−1)n^{n-2}, 2(n−1)n^{n-2} verified for n ≤ 7.

## 4. Evidence and open ends

*Computational (witness.py).* For all labelled trees with n ≤ 7: Φ is a bijection onto A^• + A^-. Equivariance under all permutations for n ≤ 5, under 6 random permutations each for n = 6, 7. Unlabelled counts from Otter's formula for n ≤ 12 equal a canonical-form enumeration for n ≤ 8.

*Open.* (i) The same centre argument for the other dissymmetry applications of bll-1998 ch. 4 (connected graphs/blocks, cacti) is not attempted here. (ii) Whether the identity lifts to weighted/multisort or ordered-weight forms (cf. [noncommutative-weights](noncommutative-weights.md)) is open. (iii) Anchoring to bll-1998's own statement requires someone with the printing.
