# One-hole word contexts

<div class="standing" markdown>
Source-stated identity; independently proved constructions below. The underlying record has not had a second reader. No novelty claim is made.
</div>

## Splitting at the distinguished point

Let $L[U]$ be the set of linear orders on a finite set $U$. Its derivative is $L'[U]=L[U\sqcup\{*\}]$, where the new point is fixed by relabelling. The identity

$$
L'\cong L\cdot L
$$

is source-stated in Bergeron–Labelle–Leroux (1998), equation 1.4.37, p. 50, and (2013), Example 2.27, p. 45. See the [bibliography](literature.md).

An explicit correspondence cuts the order immediately before and after $*$. The output is an order on each part of a disjoint decomposition of $U$. Conversely, concatenate the two orders with $*$ between them. Cutting and concatenating are inverse, and relabelling commutes with both because it fixes $*$. This proves naturality, not merely equality of cardinalities. Either part may be empty; on the empty set both sides have exactly one structure.

## Contexts compose on any monoid

Colour the ordered points by letters. A pair of words $(u,v)$ then acts on a word $w$ by $uwv$. This construction needs only associativity and a unit: for any monoid $M$, define

$$
C(M)=M\times M^{\mathrm{op}},\qquad
(u,v)*(a,b)=(ua,bv).
$$

The unit is $(1,1)$. With $\rho(u,v)(x)=uxv$,

$$
\rho\bigl((u,v)*(a,b)\bigr)(x)
=ua x bv=u(axb)v.
$$

Thus $\rho$ is a monoid homomorphism into the monoid of functions $M\to M$ under composition. The outer context is the left factor; right parts accumulate in reverse order. A monoid morphism $h:M\to N$ transports contexts by $(u,v)\mapsto(h(u),h(v))$, compatibly with their action.

## Occurrences and the product rule

For a letter $a$, let $\partial_a w$ be the multiset of pairs obtained by removing each occurrence of $a$ in $w$. Multiplicity matters. Splitting occurrences according to the factor in which they lie gives

$$
\partial_a(pq)
=(1,q)*\partial_a p+(p,1)*\partial_a q.
$$

Here $+$ is multiset union and a context acts on each term. An occurrence in $p$ with context $(u,v)$ becomes $(u,vq)$; one in $q$ becomes $(pu,v)$. These two cases partition the occurrences, proving the rule.

## What does the action forget?

For a commutative monoid, $uxv=uvx$. Two contexts act identically exactly when their products $uv$ agree: necessity follows by taking $x=1$. The action forgets the hole position.

For a free monoid on at least two letters the action is faithful. Suppose $uxv=u'xv'$ for every word $x$. Taking the empty word gives $uv=u'v'$. If $|u|<|u'|$, insert two different single letters: position $|u|+1$ changes on the left but lies inside the fixed prefix $u'$ on the right, a contradiction. The reverse inequality is equally impossible. Equal prefix lengths now give $u=u'$ and $v=v'$.

For a group $G$, two contexts act identically precisely when

$$
u'=uz,\qquad v'=z^{-1}v,\qquad z\in Z(G).
$$

Indeed, equality at $1$ forces the displayed relation for $v'$ with $z=u^{-1}u'$; equality at every $x$ then says $zx=xz$. Conversely, a central $z$ cancels across every $x$.

This distinction connects the construction to [differentiation under forgetting](differentiation-and-forgetting.md): an operation can require information that a simpler representation has discarded.

## Record and scope

This exposition selects arguments from [the mathematical record, §§1–6](https://github.com/spin-arb/species-calculus/blob/aaa4ab7/library/constructions/one-hole-word-contexts.md). That record also develops a chain rule for word morphisms and occurrence contexts in shared word grammars, and reports bounded computational checks. Such checks support the arguments but do not replace general proofs. The kernel of the context action on a general monoid remains open in the record.
