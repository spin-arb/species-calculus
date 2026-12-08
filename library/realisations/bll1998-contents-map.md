# The contents of `bll-1998`: its units, their place in `bll-2013` and in this library, and what its free pages assert

- **id:** `bll1998-contents-map`
- **kind:** realisation (a reproducible source map: the 32 units of the 1998 monograph's printed contents with page spans, checked against four independent listings; their correspondence with the 2013 manuscript and with integrated records; the identity of the two bibliographies' numbering; and the mathematical assertions of the freely readable foreword and preface, each placed against the record that proves, qualifies or lacks it)
- **notation:** a *unit* is a leaf of the printed contents of `bll-1998` (pp. ix–x): Foreword, Preface, §c.s for every numbered section including the §c.0 introductions, Appendix 1, Appendix 2, Bibliography, Notation Index, Index. `[n]` is entry n of a bibliography, qualified by source where they differ.
- **standing:** observed for the contents, page spans and preface/foreword readings (page images of the publisher's free frontmatter sample, read 2026-12-08; three displays image-checked at 250 dpi); computational-evidence for the cross-checks, citation counts and bibliography comparison (two scripts, rules frozen before counting, 4/4 mutations detected); topic correspondence by title only for the §1 table's "2013 counterpart" and "records" columns where marked; conjecture where marked. No part of the 1998 body (pp. 1–457) was read. No second reader.
- **statement:** (1) The 1998 monograph has **32 contents units**: front matter 2, ch. 1 5 (§1.0–1.4), ch. 2 7 (§2.0–2.6), ch. 3 5, ch. 4 5, ch. 5 3, Appendix 1, Appendix 2, and 3 back-matter items; its preface states **more than 350 exercises**, at the end of each section (p. xviii); its bibliography has 340 entries. (2) Before this record 11 of the 32 units were cited by integrated records, and only §1.2 and §1.4 from an actual reading with page locators; every other citation states that the book was not read. (3) The 2013 Introduction §0.1 is the 1998 preface pp. xi–xiv, lightly edited; hence the k ≥ 0 misprint, the chapter map and the four polynomial families that [introduction-survey](../laws/introduction-survey.md) found in §0.1 all originate in the 1998 preface, where the chapter map matches the 1998 contents. (4) The two bibliographies agree in numbering at 167 of the 168 entry numbers the 1998 preface cites; the exception is 1998 [22] (Bergeron–Flajolet–Salvy) = 2013 [21], with 2013 [22] being the 1998 book. (5) Every mathematical claim of the preface's chapter summaries has a counterpart record here, several with qualifications the records prove (§3).
- **hypotheses:** the free frontmatter sample is the front matter of the printing the registry records ("Transferred to digital printing 2004", printed on its copyright page, p. iv); printings are not assumed to share body text (sources/README.md). Unit = contents leaf; exercises, examples and numbered results are not units here, because no free listing of them exists.
- **sources:** `bll-1998` (Cambridge University Press 1998, printing "Transferred to digital printing 2004"), pp. iv–vii and ix–xx read as page images from the publisher's frontmatter sample (https://assets.cambridge.org/97805215/73238/frontmatter/9780521573238_frontmatter.pdf, SHA-256 5c6038e6563db65552628fe0d5384d4737d69d69a29d6f96dccf083cf05bb7c9, retrieved 2026-12-08; not in the registry, see §5): contents pp. ix–x; foreword pp. v–vii; preface pp. xi–xix with its equations (1)–(14); acknowledgments pp. xix–xx. Cross-checks: Cambridge Core chapter list (DOI 10.1017/CBO9781107325913), the nLab page on the book (SHA-256 eb9f27e1…db2 at retrieval), the GBV/Bowker catalogue contents (SHA-256 5f195ad6…e4), zbMATH Zbl 0888.05001 (review by J. W. Moon: 340 bibliography entries), Rota's foreword as hosted by the author (https://bergeron.math.uqam.ca/wp-content/uploads/2013/11/introductionrota.pdf, SHA-256 9bd9c77d8bc75549bc327b02298fe598164b29821dce2f7ddb60270fbe228b11, linked from the author page registered as bergeron-species-page). `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, re-fetched and verified 2026-12-08): contents pp. i–ii; §0.1 pp. 1–4 in extracted text.
- **dependencies:** evidence in [bll98-denominators](../../research/species-foundations/bll98-denominators/) (`log.md` with the frozen rules R1–R4, `contents.tsv`, `units.py` and `units.out`, `preface_citations.tsv`, `compare_bibliography.py` and `.out`, `findings.tsv`); [bll2013-citation-map](bll2013-citation-map.md) (2013 bibliography identities and the seven deferrals to [22]); [introduction-survey](../laws/introduction-survey.md) (the §0.1 mathematics).

## 1. The units, their pages, and where each stands

Spans are derived from the contents' start pages (each unit ends the page before the next starts); they reproduce the publisher's chapter ranges exactly (check C2). "2013 counterpart" is by title, located in the 2013 contents (pp. i–ii). "Records" lists integrated records on the same topic; unless marked *located*, a record treats the 2013 counterpart or the topic, not the 1998 section, and says the 1998 book was not read.

| unit | 1998 title | pages | 2013 counterpart | records |
|---|---|---|---|---|
| Foreword | Foreword (G.-C. Rota) | v–vii | none | this record §4 |
| Preface | Preface, with acknowledgments | xi–xx | §0.1 (= pp. xi–xiv edited, §2) | this record §2–3; introduction-survey |
| §1.0 | Introduction | 1 | ch. 1 opening | — |
| §1.1 | Notion of Species of Structures | 1–11 | §1.1 (§1.1.1–1.1.7) | species-descriptions, species-axioms-and-cycle-types, ch1-presentations |
| §1.2 | Associated Series | 12–25 | §1.2 (§1.2.1–1.2.5) | associated-series, series-invariant-hierarchy; *located:* differentiation-and-forgetting (Def. 1.2.6 p. 17, Thm 1.2.8 p. 18) |
| §1.3 | Addition and Multiplication | 26–39 | §2.1 | sum-and-product |
| §1.4 | Substitution and Differentiation | 40–58 | §2.2 | substitution-exercises, derivative-exercises; *located:* differentiation-and-forgetting, one-hole-word-contexts, derivative-calculus, noncommutative-evaluation (Thm 1.4.2 p. 43 … Ex. 1.4.24 p. 58) |
| §2.0 | Introduction | 59 | — | — |
| §2.1 | Pointing and Cartesian Product | 60–69 | §2.3 | pointing, cartesian-product, site-pointing |
| §2.2 | Functorial Composition | 70–78 | §2.4 | functorial-composition, functorial-composition-as-restriction, functorial-types |
| §2.3 | Weighted Species | 79–99 | §3.1 | weighted-species-exercises, weighted-plethysm, weighted-multiplicative-species |
| §2.4 | Extension to the Multisort Context | 100–119 | §3.2 (same title) | multisort-species, two-sort-species, weighted-multisort-operations, sort-types |
| §2.5 | Virtual Species | 120–138 | none | product-cancellation (ring V), species-division, virtual-antiderivatives, substitution-flow, newton-iteration-virtual-species |
| §2.6 | Molecular and Atomic Species | 139–161 | none | product-cancellation (unique factorisation), molecular-algebra, centraliser-* records |
| §3.0 | Introduction | 162–163 | — | — |
| §3.1 | Lagrange Inversion | 164–190 | none (deferred to [22] ch. 3, §2 below) | introduction-survey (Cayley), newton-iteration-strahler |
| §3.2 | Implicit Species Theorem | 191–221 | none | multisort-newton-strahler, noncommutative-newton-strahler, block-newton-substitution |
| §3.3 | Quadratic Iterative Methods | 222–246 | none | newton-iteration-strahler, newton-iteration-virtual-species, block-newton-substitution |
| §3.4 | Elements of Asymptotic Analysis | 247–276 | none | none |
| §4.0 | Introduction | 277 | — | — |
| §4.1 | The Dissymmetry Theorem for Trees | 278–296 | §0.1 statement only | dissymmetry-trees |
| §4.2 | Connected Graphs and Blocks | 297–308 | none (§0.1 p. 3 names Norman and Robinson on 2-connected components) | block-dissymmetry, block-decomposition (both from definitions; the 1998 text unread) |
| §4.3 | Proof of the Substitution Formulas | 309–320 | Thm 2.15 b, c and (3.4 e′) stated, proofs deferred to [22] ch. 4 | substitution-exercises §1 d (Thm 2.15 c), weighted-plethysm, fixed-structures §2 |
| §4.4 | Asymmetric Structures | 321–340 | none | asymmetry-index |
| §5.0 | Introduction | 341 | — | — |
| §5.1 | 𝕃-Species | 342–357 | Remark 2.30 (pointer only) | ordered-label-calculus |
| §5.2 | Combinatorial Differential Equations | 358–392 | Remark 2.29–2.30 | ordered-label-calculus §2, virtual-antiderivatives |
| App. 1 | Group Actions and Pólya Theory | 393–407 | none | group-action-quotients, species-axioms-and-cycle-types |
| App. 2 | Miscellaneous Tables | 408–433 | none | none (the tables are not freely available) |
| Bibliography | | 434–446 | pp. 111–132 (§2 below) | bll2013-citation-map |
| Notation Index | printed "Notation Indexx" | 447–448 | — | — |
| Index | | 449–457 | — | — |

*Checks (units.py).* The 20 numbered non-introductory sections and their titles agree with the nLab list except in wording at §2.4 (nLab drops "the") and §4.3 (nLab "Formula"); the eight section start pages already recorded in this repository from a reading of the printed contents (journal 2026-12-05) agree; all 18 page-located items cited in the library fall inside their sections. The Bowker catalogue names ch. 4 "Complements on types of structures", where the contents and the publisher print "Complements on Unlabeled Enumeration".

*Exercises.* "More than 350", one set per section (preface p. xviii), is the only free figure; per-section counts, and those of examples, propositions, theorems and figures, are *unknown*.

## 2. How the two books relate

*The 2013 introduction is the 1998 preface.* Read side by side, `bll-2013` §0.1 (pp. 1–4) follows the preface (pp. xi–xiv) paragraph by paragraph, with these edits: a new first paragraph (the function concept, Dirichlet and Joyal); "algebra and" added before theoretical computer science; Figure 1.4.4 replaced by Figure 2.9 for A = X·E(A); the pointer "(see 4.1.44)" for the rooted-tree recurrence dropped; weighted and multisort species moved to "Chapter 3" (in the preface they extend the theory within chapter 2's paragraph, matching §2.3–2.4); "the book" became "the tex[t]"; and Kerber [169] (p. xi, image-checked) became Kerber [170] (p. 1), both Kerber entries (1990, 1991) in the 2013 list. §0.1 ends where the preface turns to virtual and molecular species and chapters 3–5 (pp. xv–xvii). Consequences:

- The misprint k ≥ 0 for k ≥ 1 in T(x) = x exp(Σ_k T(x^k)/k) (introduction-survey §3) is already in the 1998 preface, p. xiii, eq. (2) (image-checked).
- The chapter map that introduction-survey §8 found not to match the 2013 manuscript is the 1998 one, and it matches the 1998 contents: addition, multiplication, substitution and derivation close ch. 1 (§1.3–1.4); pointing, Cartesian product and functorial composition open ch. 2 (§2.1–2.2). The 2013 edit updated only the weighted/multisort sentence.
- The sentence naming Eulerian, Hermite, Laguerre and Jacobi polynomials describes the 1998 book (p. xiv). Whether its body treats all four is *unknown* (body and index not free).

*Bibliographies.* Of the 168 distinct entry numbers cited in the 1998 preface, 167 name authors of the 2013 entry with the same number, at positions from [1] to [340]; the 1998 list also has 340 entries (zbMATH). The single exception: 1998 [22] is Bergeron–Flajolet–Salvy (p. xvii), which is 2013 [21], and 2013 [22] is the 1998 book. *Conjecture:* the 2013 list is the 1998 list with entry [21] (identity *unknown*, not cited in the preface) dropped and the book itself inserted at [22]; 173 numbers are untested. So a 2013 citation [n], n ≠ 21, 22, very probably names the same work in the 1998 book, which makes [bll2013-citation-map](bll2013-citation-map.md) largely valid for the 1998 bibliography too.

*The seven 2013 deferrals to [22], now at section level (provisional, by title and preface description; pages within sections unknown).* Proof of the substitution theorem (Thm 2.15) and of the weighted plethysm (3.4 e′): §4.3, whose preface description (p. xvi) is exactly the detailed proof of the weighted substitution formulas (11)–(12). Pólya's theorem as (3.9): §4.3 (the preface says (12) generalises Pólya's wreath-product theorem) or Appendix 1; *unknown* which. Rooted trees A = X·E(A), their deeper study and series: §3.1 (Y = X·R(Y) with R = E; preface p. xv). Z_a, w₁, w₂ for a × C: ch. 4, most probably §4.1 (trees); *unknown*. L-species and differential equations: §5.1–5.2.

## 3. The preface's further mathematical claims, against the library

Equations (1)–(6) (p. xiii–xiv) are the §0.1 displays proved in introduction-survey; (2) carries the misprint above. The rest, each located, with its standing here:

| claim (p.) | library record | standing here |
|---|---|---|
| 1/F exists (as a virtual species) when F(0) = 1 (xv) | species-division (1) with d(G) = 0, G₀ = 1: the division recursion never fails exactness, so the quotient always exists among virtual species | proved there; agrees |
| G^{⟨−1⟩} exists when G(0) = 0, G′(0) = 1 (xv) | substitution-flow: G⟨−1⟩ = Σ (−1)^k T_k under exactly these hypotheses, with an explicit binomial form | proved there; agrees |
| solutions of Y = X·R(Y) are R-enriched rooted trees (xv) | introduction-survey (R = E), newton-iteration-strahler, dissymmetry-trees | proved there for the cases treated; general R not stated as a record (*gap*) |
| existence and "uniqueness" for systems Y = H(X, Y), Y(0) = 0 (xv) | multisort-newton-strahler, newton-iteration-virtual-species (H(0,0) = 0, ∂_Y H(0,0) = 0) | proved there under those hypotheses; the preface's own hypotheses are not visible in the free pages |
| Newton–Raphson analogue with quadratic convergence for Y = X·R(Y), Y = X + G(Y), Y = H(X, Y) (xv) | newton-iteration-strahler, newton-iteration-virtual-species, block-newton-substitution | proved there (k-th iterate = trees of Horton–Strahler number ≤ k; exact contact ord(A − N(C)) = 2·ord(A − C) + ord ∂²_Y H(X, A), so contact roughly doubles per step) |
| Read–Bajraktarević equations Y = H(X, Y∘G) admit an iterative approach (xv–xvi) | none | *gap*: no record |
| asymptotics: dominant singularities, Hayman, Meir–Moon for y = x·R(y), Bender for y = H(x, y) (xvi) | none | *gap* (§3.4 has no record) |
| substitution formulas (11) for type series and (12) for cycle index of weighted F_v∘G_w (xvi) | weighted-plethysm ((12) for weighted multisort F, G); type-generation §2, substitution-exercises §1 d ((11) unweighted, bijectively) | proved there; (11) in the weighted case is (12) specialised at x_k = x^k, (*provisional*: not separately recorded) |
| Z_F(p₁, p₂, …) is the Frobenius characteristic of the S_n-representations, and (12) is plethysm of characteristics (xvi) | colouring-identity (Young-orbit reading of (3.9)), fixed-structures | consistent; the representation-theoretic statement itself is source-stated, not proved here |
| asymmetric structures: Γ_F, and F ↦ Γ_F transforms identities into identities (xvii, after Labelle [186]) | asymmetry-index | **qualified:** proved there for +, ·, ∘ (G(0) = 0), ′ and •, but Γ_{F×G} and Γ_{F□G} are not determined by the factors' Γ-series, so the claim holds for those operations only |
| Y′ = R(Y), Y(0) = 0 has a natural solution by increasing R-enriched rooted trees, for L-species (xvii) | ordered-label-calculus §2 (Theorem 3: existence, uniqueness, increasing H-enriched trees) | proved there; agrees |
| species of structures as functors 𝔹 → 𝔹, "simply" (xii) | introduction-survey (1), species-descriptions §5 | **qualified:** equal to Remark 1.5's functors 𝔹 → 𝔼 on objects, not on morphisms |

## 4. The foreword (pp. v–vii)

The author-hosted typescript agrees with the printed foreword paragraph by paragraph and in its date line (Cambridge, April 27, 1997); it differs only by spelling slips in its title, running head and one word. Its assertions with mathematical content:

- *A labelled structure is a functor from the groupoid of finite sets and bijections to itself* (p. vi). Same qualification as the preface's (§3, last row): as a category of functors it has only isomorphisms as morphisms (introduction-survey (1)).
- *The species definition gives functional composition a rigorous combinatorial rendering* (p. vii): substitution, with Z_{F∘G} = Z_F(Z_G(x₁, x₂, …), Z_G(x₂, x₄, …), …) under G(0) = 0 (substitution-exercises §1 d; weighted-plethysm).
- *Species are to generating functions as random variables are to distributions* (p. vii): an analogy, not a theorem. What the library proves gives it content: passing to a series forgets (L and S share their exponential series; cycle-index collisions occur in every degree n ≥ 3, ch1-exercises; Z and Γ jointly separate species only up to degree 3, asymmetry-index (5)), yet sum, product, substitution and derivative are carried to operations on the series, as sums of independent variables are carried to convolutions; and, like joint laws that marginals do not determine, the type series of F × G is not determined by those of F and G (P̃ar = S̃ but (Par × Par)~ ≠ (S × S)~, [polya-sampling](polya-sampling.md)), nor Γ_{F×G} by Γ_F, Γ_G (asymmetry-index (4)).
- *"Fat graphs" are graphs whose vertices are labelled by cyclic permutations* (p. vi): source-stated terminology, no record.
- Historical and sociological statements (Bieberbach, Fermat, uniform convergence, groups, lattices, categories, probability in the 1930s, the prediction about reception, "first thorough treatment in English"): source-stated, outside the library's remit.

## 5. Unknowns and next levers

- Per-section numbered items (exercises, examples, propositions, theorems, figures): no free listing. A lawful reader of a copy could extend R1 to them, making the 1998 rows comparable with the 2013 ones.
- The 1998 entry [21]; agreement at the 173 bibliography numbers not cited in the preface.
- The body of the book: nothing here is a reading of pp. 1–457. Records that need a 1998 statement still say `unknown`.
- The frontmatter sample's bytes are not in sources/registry.tsv (outside this investigation's paths). A registry row pinning them as the freely available pp. iv–xx of `bll-1998` would let other records cite the preface and contents by hash.
