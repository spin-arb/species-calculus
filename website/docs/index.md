---
title: A calculus of mathematical structures
---
<div class="eyebrow">Species calculus · Mathematical research library</div>

# Structures, transformations, consequences

<div class="lead" markdown>
An independent research library developing a generative calculus of mathematical structures, beginning with André Joyal’s theory of combinatorial species.
</div>

A species assigns structures to finite sets and transports them along bijections. Relabelling respects identity and composition: the mathematics belongs to the structure, independently of the names given to its constituents.

Our aim is to make this calculus usable: to construct objects, transform them, and understand what those transformations preserve. A structural identity matters through its correspondence, its hypotheses and the further constructions it makes possible. Equality of counting series alone is not a natural isomorphism.

## An entry through a hole

For the species $L$ of linear orders, removing a distinguished point leaves an ordered part on either side:

$$
L' \cong L\cdot L.
$$

Read as words, those two parts form a context $w\mapsto uwv$. Composition leads to a construction on any monoid. Forgetting the position of the hole leads to a different question: which operations survive a loss of information?

These are the library’s first connected records:

- [One-hole word contexts](one-hole-word-contexts.md): a natural correspondence, a monoid of contexts, and the information retained by its action.
- [Differentiation under forgetting](differentiation-and-forgetting.md): natural transformations, counting series and an obstruction to substitution.

<div class="standing" markdown>
These pages present selected arguments from the existing library records. The records distinguish source-stated results from independent proofs and computational evidence; neither record currently reports second-reader scrutiny. “Independently proved” describes the argument’s provenance, not a claim of novelty or independent review.
</div>

## A library that grows through mathematics

The scope includes structural operations and their laws, recursive constructions, symmetry, associated series, weighting, multiple sorts and computational realisations. The foundational territory is the complete 1998 Bergeron–Labelle–Leroux monograph and their distinct 2013 introductory manuscript; see the [literature](literature.md).

The organisation follows constructions and the relations discovered between them. New pages should arise from substantive mathematical records: a correspondence, a generalisation, a derivation or a precise obstruction. The links between arguments can grow without imposing a fixed taxonomy in advance.
