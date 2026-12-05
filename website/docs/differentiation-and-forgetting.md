# Differentiation under forgetting

<div class="standing" markdown>
Source-stated series identities; independent arguments and counterexamples below. The underlying record has not had a second reader. Novelty is not established.
</div>

## Natural forgetting

A species $F$ assigns a finite set $F[U]$ of structures to each finite set $U$, with transport along bijections. Its derivative is $F'[U]=F[U\sqcup\{*\}]$.

If forgetting structure is a natural transformation $\alpha:F\to G$, define $\alpha'_U=\alpha_{U\sqcup\{*\}}$. Naturality of $\alpha$ applied to the bijection extending $\sigma:U\to V$ by fixing $*$ gives

$$
\alpha'_V\circ F'[\sigma]=G'[\sigma]\circ\alpha'_U.
$$

Differentiation therefore acts on natural transformations, preserving their composition and identities. For example, forgetting order gives $L\to E$, and differentiating gives $L'\cong L\cdot L\to E'\cong E$: both orders and the position of the hole disappear. Compare [word contexts](one-hole-word-contexts.md).

## Which counting series carry the derivative?

Write $F(x)$ for the exponential generating series, $\widetilde F(x)$ for the series counting isomorphism types, and $Z_F$ for the cycle index. For a permutation $\sigma$, let $c_i(\sigma)$ count its cycles of length $i$. Then

$$
Z_F(x_1,x_2,\ldots)=\sum_{n\geq0}\frac1{n!}
\sum_{\sigma\in S_n}|\operatorname{Fix}F[\sigma]|
\prod_{i\geq1}x_i^{c_i(\sigma)}.
$$

The source-stated identities are

$$
F'(x)=\frac{d}{dx}F(x),\qquad
Z_{F'}=\frac{\partial Z_F}{\partial x_1},\qquad
\widetilde{F'}(x)=\left(\frac{\partial Z_F}{\partial x_1}\right)(x,x^2,x^3,\ldots).
$$

See Bergeron–Labelle–Leroux (1998), Proposition 1.4.8, p. 49, or (2013), Proposition 2.25, p. 44, in the [literature](literature.md).

The type series alone does **not** determine the derivative’s type series. The species $X^2$ of orders on a two-element set and $E_2$ of two-element sets both have type series $x^2$. Yet $(X^2)'=2X$ and $E_2'=X$, with type series $2x$ and $x$. Their different symmetries were already forgotten.

## All derivative types still lose information

Formal Taylor expansion over $\mathbb Q$ gives

$$
Z_F(x+t,x^2,x^3,\ldots)
=\sum_{k\geq0}\widetilde{F^{(k)}}(x)\frac{t^k}{k!}.
$$

Consequently all the derivative type series together are equivalent to the specialisation $Z_F(y,x^2,x^3,\ldots)$. Substituting $y=x+t$ produces the displayed series, and $t=y-x$ reverses the substitution. These are well-defined formal substitutions for the weighted cycle-index series of a finite species.

The record gives a concrete loss of information. Let $C_4$ be the species of cycles of length four, and let $Q=X^4/V_4$, where $V_4$ is the regular Klein four subgroup of $S_4$ acting on the positions of bijections from $[4]$ to the underlying set. Their cycle indices are

$$
Z_{C_4}=\frac{x_1^4+x_2^2+2x_4}{4},\qquad
Z_Q=\frac{x_1^4+3x_2^2}{4}.
$$

Their difference $(x_4-x_2^2)/2$ vanishes under the specialisation. Thus every derivative has the same type series for these two species, despite their different cycle indices.

## Substitution detects the difference

Put $G=X+X^2$, so $G(0)=0$ and $\widetilde G(x)=x+x^2$. The source-stated substitution formula (1998, Theorem 1.4.2(b), p. 43; 2013, Theorem 2.15, p. 39) yields

$$
\widetilde{C_4\circ G}(x)-\widetilde{Q\circ G}(x)
=\frac{\widetilde G(x^4)-\widetilde G(x^2)^2}{2}
=-x^6.
$$

At size six, two of the four positions contain blocks of size two and the others blocks of size one. Rotations give two patterns; the Klein four action gives three. Hence retaining all derivative types is insufficient to support substitution: equality of this invariant is not a congruence for composition.

## Record and scope

These arguments are drawn from [the mathematical record, §§1–6](https://github.com/spin-arb/species-calculus/blob/aaa4ab7/library/laws/differentiation-and-forgetting.md). The record supplies additional constructions and finite checks, while explicitly leaving open the coarsest refinement of this invariant that supports substitution. The public exposition makes no claim that the full cycle index is a necessary answer.
