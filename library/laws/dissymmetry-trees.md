# The dissymmetry identity for trees

- **id:** `dissymmetry-trees`
- **kind:** law (natural isomorphism with explicit forward map, inverse, naturality and boundaries; plus its enumerative corollaries)
- **notation:** A = species of trees (simple connected acyclic graphs on U). A^• = vertex-pointed, A^- = edge-pointed, A^→ = arc-pointed (an arc is an edge with a chosen direction). R = rooted trees = A^•. E₂ = unordered pairs. All structures are finite, F[U] finite.
- **standing:** independently proved (§2); computational evidence in `research/species-foundations/dissymmetry-trees/witness.py` (160 542 checks, 0 failures). Second reading 2026-12-08 (one reader, [dissymmetry-trees-second-reading](../../research/species-foundations/dissymmetry-trees-second-reading/log.md): every argument re-derived; an independent [witness.py](../../research/species-foundations/dissymmetry-trees-second-reading/witness.py), written before the first witness was read, four mutations each detected): no mathematical error found; naturality now checked exhaustively on generators of S_n for every labelled tree n ≤ 8; the unlabelled counts n ≤ 12 now independently enumerated; the source anchor upgraded from a bll-1998 chapter title to the statement printed in bll-2013 (p. 3); open end (ii) settled for enrichments and commutative weights (§5). Changes are marked *Second reading*. bll-1998 itself is still unread.
- **statement:** A + A^→ ≅ A^• + A^- as species, by an explicit natural isomorphism built from the centre of a tree. Consequences: A^→ ≅ R², A^- ≅ E₂(R), hence A ≅ₓ R + E₂(R) − R² (Otter's formula) in the sense of virtual species/series, and Z_A = Z_R + E₂∘Z_R − Z_R².
- **hypotheses:** n ≥ 1 vertices; for n = 1 there are no arcs or edges.
- **sources:** `bll-1998` ch. 4 title only; `bll-2013` p. 3 (Introduction, §0.1), which states the identity as the species isomorphism A + E₂(A) = a + A² (A rooted trees, a trees), calls it "the dissymmetry theorem for trees", derives Otter's formula and the labelled identity 2(n−1)n^{n−2} = Σ C(n,k)k^{k−1}(n−k)^{n−k−1} from it, and refers to Leroux [213] and Leroux–Miloudi [215] (*Second reading*: located in extracted text; the manuscript gives no proof and no centre argument there, and has no tree chapter). The argument here is the classical centre argument and is self-contained. Cross-check: unlabelled counts 1,1,1,2,3,6,11,23,47,106,235,551 (n = 1..12) agree with independent canonical-form enumerations, n ≤ 8 in the first witness and n ≤ 12 in the second (*Second reading*; the remembered sequence is no longer needed as evidence).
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

*Second reading.* Naturality of Φ on all of S_n follows from naturality on a generating set (if Φ commutes with transport along σ and τ, it commutes along στ); the second witness checks Φ, Φ⁻¹ and commutation with (1 2) and (1 2 … n) on every labelled tree for n ≤ 8, so the finite evidence for naturality is now exhaustive to n = 8. The free-tree counts are enumerated as centre-rooted canonical forms of all rooted trees (rooted counts 1,1,2,4,9,20,48,115,286,719,1842,4766) and equal Otter's formula for n ≤ 12. Read afterwards, the first witness's AHU encoding of bicentral trees concatenates two primitive balanced words without a separator; this is unambiguous, because such a word factors uniquely into primitives.

*Open.* (i) The same centre argument for the other dissymmetry applications of bll-1998 ch. 4 (connected graphs/blocks, cacti) is not attempted here. *Addendum 2026-12-08:* done in [block-dissymmetry](block-dissymmetry.md): for any class of blocks, C + B^•(C^•) ≅ C^• + B(C^•) by the centre of the block–vertex tree, which is always a node; this record is its case 𝓑 = {K₂}. The same centre argument for an arbitrary species of blocks (tree-like assemblies, not only graphs: hypertrees, ordered blocks) is in [block-decomposition](block-decomposition.md) §3. (ii) *Second reading:* settled for R-enriched trees and for every commutative weight in §5; ordered (noncommutative) weights, cf. [noncommutative-weights](noncommutative-weights.md), and multisort trees remain open. (iii) Anchoring to bll-1998's own statement requires someone with the printing; bll-2013's statement is now located (sources).

## 5. Enriched and weighted trees (*Second reading*, independently proved)

**Definition.** Let R be a species on one sort. An *R-enriched tree* on U is a pair (t, s) where t is a tree on U and s assigns to every vertex v an R-structure s_v ∈ R[N(v)] on its set of neighbours. Transport along σ : U → V relabels t and sends s_v to R[σ|N(v)](s_v) at σ(v). Write A_R, and A_R^•, A_R^-, A_R^→ for the vertex-, edge- and arc-pointed versions (the pointer is on the underlying tree; the enrichment is unchanged). R = E gives trees (A_E = A), R = E_{≤k} trees of maximal degree ≤ k, R = 1 + C plane (embedded) trees, R = L trees with a linear order at every neighbourhood. Following bll-2013's references, this generalisation is the subject named by the title of Leroux–Miloudi, *Généralisations de la formule d'Otter* [215]; that paper was not read, so nothing here is attributed to it.

**Theorem.** (a) A_R + A_R^→ ≅ A_R^• + A_R^- by (t, s, x) ↦ (t, s, Φ_t(x)), with Φ_t the centre map of §2. (b) With B = X·R′(B) (planted R-enriched trees),
- A_R^• ≅ X·R(B), A_R^- ≅ E₂(B), A_R^→ ≅ B²;
- hence A_R = X·R(B) + E₂(B) − B² as virtual species, so that a_R(x) = x R(b(x)) − b(x)²/2 (labelled) and ã_R(x) = x Z_R(B̃(x), B̃(x²), …) − (B̃(x)² − B̃(x²))/2 (unlabelled), with B̃(x) = x Z_{R′}(B̃(x), B̃(x²), …).

**Proof.** (a) Φ_t depends only on t, and s is carried unchanged; since the centre, the distances and incidence of t are transported by σ and s is transported componentwise, the map is natural, and it is a bijection fibrewise over each (t, s) by §2. (b) *Vertex-pointed:* a root v carries s_v ∈ R[N(v)]; deleting v leaves one subtree per neighbour w ∈ N(v), and in that subtree w's enrichment s_w lives on N(w) = (children of w) + {v}, that is, it is an R′-structure on the children of w with v as the distinguished point. So each component is a B-structure, B = X·R′(B), and the whole is X·R(B) (the R-structure s_v on the set of components, identified with N(v)). *Arc-pointed:* deleting the edge of an arc u → w leaves the component of u, where s_u is an R′-structure on N(u) − {w}, and likewise the component of w: an ordered pair of B-structures. *Edge-pointed:* the same with the pair unordered, E₂(B). Each step is reversible (reattach along the distinguished points) and built from incidence alone, so natural. For R = E, R′ = E and B = X·E(B) is the species of rooted trees; X·E(B) = B, and the formula is Otter's (§3).

**Weights.** For any weight function w on A_R that is invariant under transport (for instance a monomial Π_v y_{deg v}, or t^{#leaves}), the isomorphism of (a) preserves w because it does not change (t, s); so the weighted dissymmetry identity holds for every commutative weight. Weights of the form Π_v ρ(s_v), with ρ a weight on R, are realised as R-enrichment by the weighted species R_ρ, and (b) holds verbatim for R_ρ: for example R_t = 1 + tX + E_{≥2} counts trees by leaves.

**Evidence (second witness).** Labelled, n ≤ 8: Σ over all labelled trees of Π_v |R[deg v]| (with weights) equals n![xⁿ] of the formula for R ∈ {E, E_{≤3}, E_{≤4}, 1+C, L, R_t}, and the three cutting isomorphisms are checked separately by counting for n ≤ 7. Unlabelled, n ≤ 9: Burnside over Aut(t) of every free tree, counting fixed enrichments from the actual action of automorphisms on R-structures, equals the type series from cycle indices for the same six R. Values (n = 1..12, the n ≥ 10 terms from the formula only): E_{≤3}: 1,1,1,2,2,4,6,11,18,37,66,135; E_{≤4}: 1,1,1,2,3,5,9,18,35,75,159,355; plane trees (1+C): 1,1,1,2,3,6,14,34,95,280,854,2694; leaves weighted, n = 6: t² + 2t³ + 2t⁴ + t⁵. Mutations detected: E₂(B) replaced by B²/2, R′ replaced by R in B, Burnside over the identity only. These are finite checks; the theorem rests on the proof.
