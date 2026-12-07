# Investigation log: structured words, relations and pure complexes

Investigation `structural-operations--structured-words-and-complexes`. Append-only. Draws on library/laws/functorial-composition.md at e4c4ecf (its Exercise 2.50a cycle-count recursion and Exercise 2.56a covering argument are consumed, by citation; nothing there is changed).

## 2026-12-07 — frozen rule, before the record was written

**Question.** Settle the last three uncited exercises of `bll-2013` ch. 2, Exercises 2.57 (pure m-complexes as a functorial composite and their fixed-point counts), 2.58 (F-structured words F^<m>: fixed points and series) and 2.59 (F-structured m-ary relations Rel_F^[m] = ℘ □ F^<m>: fixed points), each part proved with a complete argument or refuted by a smallest counterexample and then corrected; give the series of F^<m> in closed form in terms of species already in the library; and record §2.3.2 (Cartesian product, pp. 51–55) by locator against the record that covers it. Campaign lead 4 (docs/campaigns/2026-12-07.md): the rest of 2013 ch. 2.

**Hypotheses.** Species of structures (finite sets and bijections, F[U] finite). m ≥ 0 throughout. No hypothesis on F[∅].

**Sources allowed.** `bll-2013` (SHA-256 8367784c304dfd690c8d01778e10a29118835236dfe19dbb194da84ddcd445b9, re-fetched and verified 2026-12-07): §2.3.2 (pp. 51–55), §2.4 (pp. 55–59) as needed, Exercises 2.50, 2.56–2.59 (pp. 71–73). Exercises 2.57–2.59 (printed pp. 72–73, PDF leaves 76–77) are read in the page image, not only extracted text, because a refutation is expected to depend on the exact glyphs. `bll-1998` is not freely available and is not consulted: whether it states or corrects any of these is `unknown`. Reference [74] of `bll-2013`, cited by Exercise 2.58, is not admitted and is not read.

**Accuracy and completeness rule.** Every assertion carries a standing; *source-stated* only with a checked locator; *independently proved* only with the complete argument in the record, including empty and boundary cases, inverse and naturality for each isomorphism; *computational evidence* only for what `witness.py` checks, with its range printed; a finite check never upgrades a general claim. A claim refuted as stated is refuted by an explicit smallest instance and the corrected statement is then proved. Exercise statements are source-stated; their solutions are this investigation's.

**Budget.** One working session (about two hours) and one integrated PR. Open questions are recorded as `unknown` or `conjecture`.

## 2026-12-07 — results against the frozen rule

**Method.** Read Exercises 2.57–2.59 in the page image of printed pp. 72–73 (PDF leaves 76–77): the statement of 2.57 a has no factor E, and 2.57 b asserts P_m ∈ ℤ[σ₁, σ₂, …]. Proved 2.58 a through a fixed-orbit lemma for commuting actions, derived the series of F^<m> by splitting off the unused letters and by passing to fibre partitions, and 2.59 from 2.58 a with the Exercise 2.50 a recursion already proved in functorial-composition §5. For 2.57 the facet map gives coverings by (m+1)-subsets, and the expected discrepancy with ℘ □ ℘^[m+1] appeared at once. `witness.py` checks every part by brute force: species on [m] with explicit transport, S_m-orbits on F[m] × Φ[m, [n]] canonicalised by minimum, all simplicial complexes on [n] ≤ 4 enumerated from the definition.

**Slip caught by the witness.** The first version keyed frozenset structures by `repr`, whose element order is not guaranteed for equal sets; the key was replaced by a sorted canonical key and a partial replacement that left one call site on the old key produced 131 failures until fixed. Final run: 2131 checks, 0 failures, about 1 s. No record statement changed.

**Outcome.** Record library/laws/structured-words-and-complexes.md: Theorem 1 (2.58 a) with the cycle index Z_{F^<m>} = Z_{F_m}(θ₁, θ₂, …) Z_E and closed labelled and type series (2.58 b); Theorem 2 (2.59 b) and the lcm form (2.59 a); 2.57 a refuted with the smallest counterexample (degree 1, every m) and corrected to E · C^[m] ≅ ℘ □ ℘^[m+1]; 2.57 b refuted for C^[m] (41 at the identity of a 4-set, m = 1), the alternating formula given, and P_m characterised (degree m + 1, integral in the binomial basis only, infinitely many monomials). §2.3.2 recorded by locator against cartesian-product. Recount: the inventory rule restricted to library/ now reads 66 of 66 units for bll-2013 ch. 2.

**Budget.** Within the frozen bound: one session, one PR.

## 2026-12-07 — a concurrent duplicate, and the recast

**What happened.** On merging origin/master into the PR branch (#43, head b7d13d3, all checks green), master had moved to 56e0507: #42, investigation `structural-operations--structured-words-and-relations`, had integrated a complete treatment of the same three exercises about an hour earlier. Both holds were live at once because they declared different mechanism names (`functorial-composition-exercises-2.57-2.59` here) and different paths, so the claim machinery saw no conflict. Neither investigation saw the other; the brief consulted at the start showed no live holds.

**Decision (delegated; made here).** Two library records stating the same theorems would be exactly the duplication campaign lead 6 asks to condense. The other record is the more complete (it has Theorem 3.2 and Corollary 3.3, which this derivation lacked), so it stays the condensed statement. This record is recast as (1) an agreement table and a second reading of that record, the one thing a concurrent independent derivation can contribute that neither alone can, and (2) four complements absent there: the operator form of Z_{F^<m>}, the Hall-inner-product form of both series' coefficients, P₁ in closed form (agreeing with eq. (2.31), p. 58, image-checked), and the infinitely-many-monomials qualification with fix C^[1][id₄] = 41. The first version's proofs remain in the branch history at b7d13d3. The surface row's verified column is amended to record the agreement; its coverage count (66 of 66) was already the other investigation's.

**Second reading.** structured-words-and-relations §§1–5 read step by step against the page images of pp. 72–73 and this derivation: no error. Its witness re-run at 56e0507: 20 572 checks, 0 failures. This record's witness gained the (2.31) cross-check: 2176 checks, 0 failures.

**Coordination observation.** Mechanism names are free text, so two agents choosing the same exercise range under different names acquire non-conflicting holds. A brief taken shortly before claiming would have shown the other hold only if it had already been acquired; here both were acquired within minutes of a swarm launch with a shared launch preference. Recorded in the delta as an incident note; no process change proposed from one occurrence.

## 2026-12-07 — a third concurrent derivation; the draft record withdrawn

**What happened.** Before #43 could merge, master gained #41 (`structural-operations--functorial-words-and-complexes`), a third concurrent derivation of the same exercises, integrated as evidence only, with incident 2026-12-07T212943Z-b40117 recording that four investigations acquired these exercises within two minutes of launch. Its findings already contain the closed P₁, the ordered-partition coefficients of F^<m>(x), the infinitely-many-monomials remark and fix C^[1][id₄] = 41.

**Decision (delegated; made here).** A separate library record would now be a third statement of results whose condensed home is library/laws/structured-words-and-relations.md; #41's delta names folding the small additions into that record as the next step. So the draft record (branch commit 24352ba) is withdrawn and its two substantive sections are preserved below in full. What this investigation contributes beyond #41 is (i) an actual second reading of the #42 record, which #41 explicitly is not ("agreement between two derivations is not a review receipt"), (ii) the operator form Z_{F^<m>} = Z_{F_m}(θ₁, θ₂, …) Z_E, (iii) the Hall-inner-product reading of both series' coefficients, and (iv) the identity of the closed P₁ with eq. (2.31) summed over k (p. 58, image-checked). Folding (ii)–(iv) and the second-reader standing into the condensed record is left as the next step, to be done under a claim that holds that path.

### Agreement table and second reading (moved from the withdrawn draft record)

*Independently proved here, before structured-words-and-relations was on master*, with complete arguments in the log's first version of this record (commit b7d13d3 on the investigation branch) and checked by this record's witness:

| part | structured-words-and-relations | this derivation | agree |
|---|---|---|---|
| Ex. 2.58 a | Lemma 1.1, Theorem 1.2 | same lemma (fixed orbits of commuting actions) and cycle-by-cycle count | yes |
| Ex. 2.58 b, labelled | e^x · (1/m!) Σ_β fix F[β] T_{c(β)}(x) | e^x Σ_k b_{m,k} x^k/k!, via F^<m> ≅ F^<m>₊·E | yes: same polynomial (§2 (b)) |
| Ex. 2.58 b, types | (1 − x)⁻¹ Σ t_k x^k, t_k orbits on F[m] × Π_k[m] | (1 − x)⁻¹ Σ a_{m,k} x^k, a_{m,k} types of F × E_k(E₊) | yes: t_k = a_{m,k} |
| factorisation | Proposition 3.1, F^<m> ≅ E·F^<m>_surj | F^<m> ≅ F^<m>₊·E by the set of letters used | yes |
| Ex. 2.59 a, b | hold as printed | hold as printed; (a) by counting cycles of σ^{×m} on products of cycles | yes |
| Ex. 2.57 a | false; m = 0, n = 1; E·C^[m] ≅ ℘ □ ℘^[m+1] | false in degree 1 for every m; same correction via facets | yes |
| Ex. 2.57 b | P_m ∈ ℚ[σ], integer-valued, ∉ ℤ[σ] for m ≥ 1; Möbius form for C^[m] | same; same alternating form | yes |

*Second reading (independently checked, 7 December 2026).* Each argument of structured-words-and-relations §§1–5 was read step by step against the source page images and this derivation: Lemma 1.1 (the coset count), Theorem 1.2 (including the boundary cases m = 0 and V = ∅), the Touchard form (Σ_n n^c x^n/n! = e^x T_c(x)), the fibre-partition argument for the type series, Proposition 3.1 and the degree-m identification with F_m, the inductive cancellation in Theorem 3.2 (unique decomposition of finite S_n-sets into transitive orbits), Corollary 3.3 (on a 3-set, A^<3> has two structures fixed by all of S(V), the 3-multisets {a, b, c} from 2E₃, and B^<3> none: a structure fixed by S(V) must use all three letters symmetrically, which neither (letter, 2-multiset) nor a circular word does), §4 and §5. No error was found. Its witness re-runs at master 56e0507 with 20 572 checks and 0 failures. Its only phrasing this record qualifies is "this is a polynomial of total degree m + 1" (§2 (d) below).

The ch. 2 coverage consequence (66 of 66 units) is the other record's; §2.3.2 is covered item by item by [cartesian-product](../../../library/laws/cartesian-product.md).


### Complements (moved from the withdrawn draft record)

**complements (a) Cycle index of F^<m>.** *Independently proved.* Let θ_k = Σ_{d|k} d x_d ∂/∂x_d. On a monomial x^σ = Π_d x_d^{σ_d} it acts diagonally with eigenvalue Σ_{d|k} dσ_d = fix σ^k; so the θ_k commute and Z_{F_m}(θ₁, θ₂, …) is a well-defined operator. Since Z_E = Σ_n (1/n!) Σ_{σ ∈ S_n} x^σ, Theorem 1.2 of structured-words-and-relations gives

Z_{F^<m>} = Σ_n (1/n!) Σ_σ Z_{F_m}(fix σ, fix σ², …) x^σ = Z_{F_m}(θ₁, θ₂, θ₃, …) Z_E.

Specialising x₁ = x, x_k = 0 (k ≥ 2) turns every θ_k into x d/dx and gives F^<m>(x) = Z_{F_m}(x d/dx, x d/dx, …) e^x; specialising x_k = x^k gives the type series.

**complements (b) The labelled coefficients and the Hall inner product.** *Independently proved.* An orbit [s, ϕ] with ϕ onto [k] is the same as an S_m-orbit of pairs (s, (ϕ⁻¹(1), …, ϕ⁻¹(k))), an F-structure with an ordered partition into k nonempty blocks, that is a type of size m of F × E₊^k. So |F^<m>_surj[k]| = b_{m,k} := that number, |F^<m>[n]| = Σ_k C(n, k) b_{m,k} and F^<m>(x) = e^x Σ_{k ≤ m} b_{m,k} x^k/k!; comparing with structured-words-and-relations §2, (1/m!) Σ_β fix F[β] T_{c(β)}(x) = Σ_k b_{m,k} x^k/k!, which is also its count k!/m! Σ_β fix F[β] S(c(β), k). By Burnside's lemma the number of types of size m of F × G is (1/m!) Σ_β fix F[β] fix G[β] = Σ_{λ ⊢ m} f_λ g_λ/z_λ = ⟨Z_{F_m}, Z_{G_m}⟩ (f_λ, g_λ the fixed-point counts at cycle type λ). Hence b_{m,k} = ⟨Z_{F_m}, Z_{(E₊^k)_m}⟩ and t_k = ⟨Z_{F_m}, Z_{(E_k∘E₊)_m}⟩: both series of F^<m> are Hall inner products of Z_{F_m} against fixed species of set partitions. For F = E, t_k = p(m, k); for F = L, b_{m,k} = k! S(m, k) and t_k = S(m, k).

**complements (c) P₁ in closed form.** *Independently proved.* P_m(σ) is the number of ⟨σ⟩-orbits on (m+1)-subsets. For m = 1, a 2-subset lies in one cycle of length i (⌊i/2⌋ orbits for each such cycle: the rotation classes of distances, the distance i/2 giving one orbit of size i/2), or in two distinct cycles of lengths i, j (gcd(i, j) orbits, the orbits of Z/i × Z/j under the diagonal rotation, each of size lcm(i, j)). Choosing the cycles: σ_i ways, C(σ_i, 2) for two cycles of one length, σ_iσ_j for distinct lengths. So

P₁ = Σ_i (⌊i/2⌋ σ_i + i C(σ_i, 2)) + Σ_{i<j} gcd(i, j) σ_i σ_j,

the exponent of the cycle index of graphs. *Source-stated, and agreeing:* `bll-2013` eq. (2.31) (Example 2.47, p. 58, image-checked) gives the number of k-cycles of ℘^[2][σ] as ½ Σ_{[i,j]=k} (i, j)σ_iσ_j + σ_{2k} − σ_k + ½(k mod 2)σ_k; summed over k it equals the closed form above (both reduce to Σ_{i<j} gcd(i, j)σ_iσ_j + ½ Σ_i iσ_i² − ½ Σ_{i odd} σ_i). So P₁ is the source's own formula, condensed; the condensation is new here.

**complements (d) What "polynomial" can mean, and the literal 2.57 b.** *Independently proved.* The single-cycle terms N((i, m+1)) σ_i (the orbits of rotations of a cycle of length i on its (m+1)-subsets) are nonzero for every i ≥ m + 1, so P_m has infinitely many monomials for every m, including P₀ = Σ_i σ_i: it lies in no polynomial ring ℤ[σ₁, σ₂, …] or ℚ[σ₁, σ₂, …] in the strict sense, only in the ring of formal series of bounded total degree, finite at each σ. Under the exercise's own vertex condition, fix C^[m][σ] = Σ_{W σ-stable} (−1)^{c(σ|U∖W)} 2^{P_m(σ|W)} (Z_E⁻¹ = exp(−Σ x_k/k) takes the value (−1)^{c(τ)} at τ), and this is not a power of 2: for m = 1 and σ = id₄ it is 41, the graphs on four vertices without isolated vertices. So 2.57 b is false for C^[m] as printed and true for E·C^[m] = ℘ □ ℘^[m+1] (equivalently, for complexes without the vertex condition, the reading structured-words-and-relations §4 (ii) adopts).

*Computational evidence (this record's witness).* Exercise 2.58 a for F ∈ {L, E, C, S, ℘, E^•}, m ≤ 4 (S: m ≤ 3), |V| ≤ 3, every σ; the labelled and type counts with b_{m,k}, a_{m,k} computed as orbit counts on F[m] × (ordered, unordered) partitions; the surjective part on [k] has b_{m,k} structures; L^<m> ≅ (E^•)^{×m} naturally (m, n ≤ 3); Exercise 2.59 a, b against brute-force cycle counts, m ≤ 3, |U| ≤ 4; all simplicial complexes on ≤ 4 points enumerated from the definition, the facet bijection, the corrected law, the failure of (a) at n = 1 for m ≤ 3, the alternating formula and fix C^[1][id₄] = 41; the binomial-basis expansion of P_m and the closed P₁ against orbit counts, and eq. (2.31) summed over k against P₁, for every cycle type with n ≤ 7, m + 1 ≤ 3.

