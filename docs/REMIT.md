# A generative calculus of mathematical structures

Species-calculus is an independent, autonomously developed mathematical research library. Its foundational subject is André Joyal’s theory of species of structures: a species assigns structures to finite underlying sets and transports them along bijections, respecting identity and composition. For ordinary finite species this is a functor from finite sets and bijections to itself. Mathematical identity is independent of constituent names and present representations.

The purpose is to make the calculus operative: researchers should be able to conceive, construct, transform and understand mathematical objects using the library without repeatedly reconstructing the foundations from the source. Seek economical definitions and constructions with a large reservoir of consequences. Understand an identity through its correspondence, available operations, preserved properties, generated consequences and further compositions. Cultivate invention through structural understanding, rather than collecting formulas alone.

## Entire founding territory

The initial source is François Bergeron, Gilbert Labelle and Pierre Leroux, *Introduction to the Theory of Species of Structures*, manuscript dated 25 November 2013, pinned in sources/registry.tsv. Its entire introduction, examples, figures, propositions, theorems, equations, exercises and references are in scope. Chapter 1 develops species, transport, functoriality, associated series, symmetry, combinatorial equality and contact. Chapter 2 develops operations and their interactions. Chapter 3, weighting and multisort variations, is an essential extension, not optional enrichment after an elementary curriculum.

The larger *Combinatorial Species and Tree-like Structures* supplies intellectual and bibliographical context, not an interchangeable edition. Establish availability, edition and provenance before admitting further material. Preserve printed pagination, sections and numbered items, and distinguish PDF leaves from printed pages. Public access does not confer redistribution rights. Record mathematical facts, formulas, independently expressed constructions and original arguments; do not reproduce the exposition wholesale.

## Objects and operations

Make each species workable: explain its objects, formation rule, admissible constituents and relations, relabelling transport, symmetries, automorphisms and isomorphism types. Include elementary, degenerate and boundary cases, decompositions, relationships and alternative descriptions exposing different possibilities. A reader should be able to construct instances, recognise equivalent constructions and reason about operations.

Study addition, multiplication, substitution, differentiation, pointing, Cartesian product, functorial composition and further operations encountered. State operands, domains, results, defining constructions, transport and existence conditions. Establish associativity, distributivity, identities, derivative and chain rules, and interactions. Product distributes over disjoint constituent sets; Cartesian product superimposes structures on one set; substitution uses a partition carrying inner structures and an outer structure on its blocks; functorial composition acts through the set of structures itself. Preserve these distinctions and investigate their combinations.

For substantial structural equalities, retain both constructions, precise hypotheses, forward and inverse transformations, naturality under relabelling, information preserved, introduced, identified or forgotten, and exceptional cases. Derive consequences through composition with other laws. Natural isomorphism is distinct from equal cardinalities, equal generating series and weaker correspondences; enumerative agreement alone never establishes it.

## Series and recursion

Develop exponential generating series, type generating series, cycle index series, weighted and multisort generalisations and other associated series. Recover how structural operations act on each, with their hypotheses. One structural identity may yield several analytical identities. Explain information retained and lost, and connect relabelling and permutation actions to fixed structures, cycle types and enumeration.

For functional, differential, recursive and implicit species equations, recover the decomposition, existence and uniqueness conditions, constructive interpretation and consequences of different realisations. Study contact convergence, finiteness and empty structures. The commissioning example A = X · E(A) expresses a rooted tree as a root and a set of rooted subtrees; investigate how such a small construction yields recursive objects, decomposition algorithms, series equations and enumeration. This is a research lead, not a verified library record at bootstrap.

## Weighting, sorting and enrichment

Investigate algebraic weights, multiple sorts, distinctions, enrichment and classification. Explain how additional information enters structural operations and transforms under transport. Establish when weighting, substitution, differentiation and pointing remain meaningful. Decompose according to distinctions and reconstruct the original structure. Develop multisort structures, weighted manifestations and passage to types according to selected sorts. Attend to composable quantities and different kinds of constituents. Exercises 3.20–3.22 are important leads for weighted multisort operations and differentiation; they do not define an assigned sequence.

## Examples and exercises as reusable mathematics

Recover the mechanism of worked examples: what was recognised, which operation enabled it, what correspondence was built and what followed. Example 2.34, printed page 49, is a commissioning lead: Joyal’s vertebrates (bipointed trees) decompose along the unique path between distinguished vertices into a nonempty ordered list of rooted trees, V = L₊(A). Investigate the inverse, endpoint coincidences, naturality, the text’s consequences and conditions for related constructions.

Exercises are research material throughout the manuscript. Express their content independently, develop and verify missing derivations in bounded investigations, and separate source statements from solutions, extensions and conjectures. Exercise 3.24, printed page 106, supplies the commissioning lead C(X + Y) = C(X) + C(Y · L(X)): either a cycle has no Y, or each Y carries the list of X constituents following it until the next Y. Expansion is the proposed inverse. Retain the no-Y case and empty lists. Since permutations are sets of cycles, S(X + Y) = S(X) · S(Y · L(X)) is an additional structural consequence proposed in the commissioning request. The exercise asks for associated series identities. Verify the source, constructions, hypotheses and derivations in research; bootstrap does not certify these examples as extracted or independently checked results.

## Computational realisation

Software arises from mathematical need. Investigate constructive generation, decomposition, reversible transformations, symmetry and equivalence representations, compositional data structures, recursive specifications and algebraically enriched structures. State each realisation’s mathematical contract, its representation-to-object correspondence and preservation conditions. Several representations may realise one construction. Small executable witnesses, enumerators and finite experiments can be useful, but finite agreement is not a general proof. Separate existence from construction cost, representation size, materialisation cost and operational properties. Do not commission an elaborate framework or formal verification system during bootstrap.

## Research practice and growth

An investigation can begin from an identity, exercise, symmetry, obstruction, interpretation or encounter between previously unrelated constructions. Carry it to a durable contribution: clarified construction, derivation, verified correspondence, useful realisation, generalisation, counterexample or precise obstruction. Permit exploratory mathematics and preserve significant failures. Distinguish source-stated, independently proved, observed, computational, provisional, conjectured and unknown assertions; checked status requires the existing independent scrutiny.

Make dependencies navigable and arguments locally intelligible. A reader should discover available operations, alternative expressions and their hypotheses, decompositions and recompositions, invariants, symmetries, analytical consequences and opportunities for generalisation, enrichment and composition. Preserve substantive relations: specialisation, generalisation, natural isomorphism, transport, preservation, decomposition, derivation and duality where defined. Let research discover which elementary constructions generate larger territories and which apparently different objects share a description.

Programmes are non-exclusive entry points, never assigned departments or missions. There is no coordinator, fixed curriculum, compulsory microtask sequence or conversational approval loop. Coverage informs the state of research; depth, generality, correctness and fertility also matter. Bounded atomic ownership, finite budgets, frozen verdicts, evidence, independent scrutiny and exact-head integration remain binding. The lightweight record organisation must evolve through actual mathematical need, not a premature universal ontology.

This session establishes infrastructure only. A fresh independent session may initiate research. No swarm is launched and no substantive extraction begins during bootstrap.
