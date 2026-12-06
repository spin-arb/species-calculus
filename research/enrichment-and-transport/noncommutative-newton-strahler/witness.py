"""Exact witness for noncommutative & valuation-graded multisort Newton-Strahler iteration.

Verifies with exact rational arithmetic (Fractions) and exhaustive labelled-tree enumeration:
  §1. Noncommutative algebra R = Q<Sigma> and enveloping algebra R tensor R^op (context monoid C(R))
      with exact nilpotent matrix Kleene star (I - J)^{-1}.
  §2. Exhaustive labelled multisort H-trees for systems with nonzero nilpotent J_0 (index 2 and 3)
      and analytic L_+ nodes: explicit forward/inverse two-sided matrix-spine bijection,
      mutual-inverse checks, exact noncommutative weight preservation, S_n transport equivariance,
      and exact agreement of algebraic enveloping-algebra Newton iterates with Strahler classes S_{<=k}.
  §3. Subtraction-free positive quadratic-remainder recurrence for exact Strahler strata T_k
      and Strahler-weighted generating systems A_s = sum s^k T_k.
  §4. Sharp counterexamples:
      (4a) failure of one-sided (left/right) Newton with exact commutator obstruction;
      (4b) failure of non-joint (per-sort only) heredity yielding genuinely virtual noncommutative iterates.
  §5. Symmetry trichotomy: cyclic sink lift W = C(Y_1) (exact trace-valued Newton in R/[R, R])
      vs cyclic recursion obstruction (C o C).
  §6. Valuation/weight-bounded contact: exact tropical Bellman-Ford law, nonzero nilpotent
      valuation-0 Jacobian, component-wise non-doubling, and non-nilpotent valuation-0 divergence.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
import math


# =============================================================================
# §1. Exact Noncommutative Formal Power Series & Enveloping Algebra R tensor R^op
# =============================================================================

def _clean_nc(d: dict[str, Fraction]) -> dict[str, Fraction]:
    return {w: c for w, c in d.items() if c != 0}


def _clean_env(d: dict[tuple[str, str], Fraction]) -> dict[tuple[str, str], Fraction]:
    return {p: c for p, c in d.items() if c != 0}


def canonical_cyclic(word: str) -> str:
    """Canonical representative of a word modulo cyclic rotation (trace quotient R/[R, R])."""
    if not word:
        return ""
    n = len(word)
    return min(word[i:] + word[:i] for i in range(n))


def abelianize(word: str) -> str:
    """Commutative shadow of a word (sorted letters)."""
    return "".join(sorted(word))


class NCSeries:
    """Truncated series sum_{n=0}^{deg} c_n x^n with coefficients c_n in Q<Sigma>."""

    def __init__(self, deg: int, coeffs: list[dict[str, Fraction]] | None = None):
        self.deg = deg
        if coeffs is None:
            self.c = [{} for _ in range(deg + 1)]
        else:
            assert len(coeffs) == deg + 1
            self.c = [_clean_nc(dict(d)) for d in coeffs]

    @classmethod
    def zero(cls, deg: int) -> "NCSeries":
        return cls(deg)

    @classmethod
    def const(cls, deg: int, word: str = "", coeff: Fraction | int = 1) -> "NCSeries":
        s = cls(deg)
        if coeff != 0:
            s.c[0] = {word: Fraction(coeff)}
        return s

    @classmethod
    def mono(cls, deg: int, power: int, word: str = "", coeff: Fraction | int = 1) -> "NCSeries":
        s = cls(deg)
        if 0 <= power <= deg and coeff != 0:
            s.c[power] = {word: Fraction(coeff)}
        return s

    def __add__(self, other: "NCSeries") -> "NCSeries":
        assert self.deg == other.deg
        out = NCSeries(self.deg)
        for n in range(self.deg + 1):
            acc = dict(self.c[n])
            for w, v in other.c[n].items():
                acc[w] = acc.get(w, Fraction(0)) + v
            out.c[n] = _clean_nc(acc)
        return out

    def __sub__(self, other: "NCSeries") -> "NCSeries":
        assert self.deg == other.deg
        out = NCSeries(self.deg)
        for n in range(self.deg + 1):
            acc = dict(self.c[n])
            for w, v in other.c[n].items():
                acc[w] = acc.get(w, Fraction(0)) - v
            out.c[n] = _clean_nc(acc)
        return out

    def __neg__(self) -> "NCSeries":
        out = NCSeries(self.deg)
        for n in range(self.deg + 1):
            out.c[n] = {w: -v for w, v in self.c[n].items()}
        return out

    def scale(self, k: Fraction | int) -> "NCSeries":
        kf = Fraction(k)
        out = NCSeries(self.deg)
        if kf == 0:
            return out
        for n in range(self.deg + 1):
            out.c[n] = {w: kf * v for w, v in self.c[n].items()}
        return out

    def __mul__(self, other: "NCSeries") -> "NCSeries":
        assert self.deg == other.deg
        out = NCSeries(self.deg)
        for i in range(self.deg + 1):
            if not self.c[i]:
                continue
            for j in range(self.deg + 1 - i):
                if not other.c[j]:
                    continue
                acc = out.c[i + j]
                for w1, v1 in self.c[i].items():
                    for w2, v2 in other.c[j].items():
                        w = w1 + w2
                        acc[w] = acc.get(w, Fraction(0)) + v1 * v2
        for n in range(self.deg + 1):
            out.c[n] = _clean_nc(out.c[n])
        return out

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, NCSeries):
            return False
        return self.deg == other.deg and self.c == other.c

    def is_zero(self) -> bool:
        return all(not d for d in self.c)

    def ord(self) -> int | None:
        for n, d in enumerate(self.c):
            if d:
                return n
        return None

    def is_nonnegative(self) -> bool:
        return all(v >= 0 for d in self.c for v in d.values())

    def negative_terms(self) -> list[tuple[int, str, Fraction]]:
        return [(n, w, v) for n, d in enumerate(self.c) for w, v in d.items() if v < 0]

    def pow(self, k: int) -> "NCSeries":
        if k == 0:
            return NCSeries.const(self.deg)
        res = NCSeries.const(self.deg)
        base = self
        e = k
        while e > 0:
            if e & 1:
                res = res * base
            e >>= 1
            if e > 0:
                base = base * base
        return res

    def list_star(self) -> "NCSeries":
        """Ordered L(F) = sum_{k>=0} F^k, requiring F(0) = 0."""
        assert not self.c[0], "L(F) requires F(0) = 0"
        res = NCSeries.const(self.deg)
        cur = NCSeries.const(self.deg)
        for _ in range(1, self.deg + 1):
            cur = cur * self
            if cur.is_zero():
                break
            res = res + cur
        return res

    def list_plus(self) -> "NCSeries":
        """Ordered L_+(F) = sum_{k>=1} F^k, requiring F(0) = 0."""
        return self.list_star() - NCSeries.const(self.deg)

    def trace(self) -> "NCSeries":
        """Project to trace quotient R/[R, R] (canonical minimal cyclic rotations)."""
        out = NCSeries(self.deg)
        for n in range(self.deg + 1):
            acc: dict[str, Fraction] = {}
            for w, v in self.c[n].items():
                cw = canonical_cyclic(w)
                acc[cw] = acc.get(cw, Fraction(0)) + v
            out.c[n] = _clean_nc(acc)
        return out

    def cyclic_series(self) -> "NCSeries":
        """Trace-valued cyclic substitution C(F) = sum_{k>=1} tr(F^k)/k (bll-2013 & noncommutative-evaluation §4)."""
        assert not self.c[0], "C(F) requires F(0) = 0"
        res = NCSeries.zero(self.deg)
        cur = NCSeries.const(self.deg)
        for k in range(1, self.deg + 1):
            cur = cur * self
            if cur.is_zero():
                break
            res = res + cur.trace().scale(Fraction(1, k))
        return res

    def abelianize(self) -> "NCSeries":
        out = NCSeries(self.deg)
        for n in range(self.deg + 1):
            acc: dict[str, Fraction] = {}
            for w, v in self.c[n].items():
                aw = abelianize(w)
                acc[aw] = acc.get(aw, Fraction(0)) + v
            out.c[n] = _clean_nc(acc)
        return out


class EnvSeries:
    """Truncated series with coefficients in enveloping algebra R tensor R^op.

    Multiplication: (u1, v1) * (u2, v2) = (u1 + u2, v2 + v1).
    Action rho((u, v))[w] = u + w + v.
    """

    def __init__(self, deg: int, coeffs: list[dict[tuple[str, str], Fraction]] | None = None):
        self.deg = deg
        if coeffs is None:
            self.c = [{} for _ in range(deg + 1)]
        else:
            assert len(coeffs) == deg + 1
            self.c = [_clean_env(dict(d)) for d in coeffs]

    @classmethod
    def zero(cls, deg: int) -> "EnvSeries":
        return cls(deg)

    @classmethod
    def one(cls, deg: int) -> "EnvSeries":
        s = cls(deg)
        s.c[0] = {("", ""): Fraction(1)}
        return s

    @classmethod
    def const(cls, deg: int, u: str, v: str, coeff: Fraction | int = 1) -> "EnvSeries":
        s = cls(deg)
        if coeff != 0:
            s.c[0] = {(u, v): Fraction(coeff)}
        return s

    @classmethod
    def tensor(cls, left: NCSeries, right: NCSeries) -> "EnvSeries":
        """Form left tensor right^op in (R tensor R^op)[[x]]."""
        assert left.deg == right.deg
        deg = left.deg
        out = cls(deg)
        for i in range(deg + 1):
            if not left.c[i]:
                continue
            for j in range(deg + 1 - i):
                if not right.c[j]:
                    continue
                acc = out.c[i + j]
                for u, c1 in left.c[i].items():
                    for v, c2 in right.c[j].items():
                        acc[(u, v)] = acc.get((u, v), Fraction(0)) + c1 * c2
        for n in range(deg + 1):
            out.c[n] = _clean_env(out.c[n])
        return out

    @classmethod
    def left_mul(cls, left: NCSeries) -> "EnvSeries":
        return cls.tensor(left, NCSeries.const(left.deg))

    @classmethod
    def right_mul(cls, right: NCSeries) -> "EnvSeries":
        return cls.tensor(NCSeries.const(right.deg), right)

    def __add__(self, other: "EnvSeries") -> "EnvSeries":
        assert self.deg == other.deg
        out = EnvSeries(self.deg)
        for n in range(self.deg + 1):
            acc = dict(self.c[n])
            for p, v in other.c[n].items():
                acc[p] = acc.get(p, Fraction(0)) + v
            out.c[n] = _clean_env(acc)
        return out

    def __sub__(self, other: "EnvSeries") -> "EnvSeries":
        assert self.deg == other.deg
        out = EnvSeries(self.deg)
        for n in range(self.deg + 1):
            acc = dict(self.c[n])
            for p, v in other.c[n].items():
                acc[p] = acc.get(p, Fraction(0)) - v
            out.c[n] = _clean_env(acc)
        return out

    def __mul__(self, other: "EnvSeries") -> "EnvSeries":
        """Context composition: (u1, v1) * (u2, v2) = (u1 u2, v2 v1)."""
        assert self.deg == other.deg
        out = EnvSeries(self.deg)
        for i in range(self.deg + 1):
            if not self.c[i]:
                continue
            for j in range(self.deg + 1 - i):
                if not other.c[j]:
                    continue
                acc = out.c[i + j]
                for (u1, v1), c1 in self.c[i].items():
                    for (u2, v2), c2 in other.c[j].items():
                        key = (u1 + u2, v2 + v1)
                        acc[key] = acc.get(key, Fraction(0)) + c1 * c2
        for n in range(self.deg + 1):
            out.c[n] = _clean_env(out.c[n])
        return out

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, EnvSeries):
            return False
        return self.deg == other.deg and self.c == other.c

    def is_zero(self) -> bool:
        return all(not d for d in self.c)

    def ord(self) -> int | None:
        for n, d in enumerate(self.c):
            if d:
                return n
        return None

    def deg0_part(self) -> "EnvSeries":
        out = EnvSeries(self.deg)
        out.c[0] = dict(self.c[0])
        return out

    def pos_part(self) -> "EnvSeries":
        out = EnvSeries(self.deg)
        for n in range(1, self.deg + 1):
            out.c[n] = dict(self.c[n])
        return out

    def act(self, target: NCSeries) -> NCSeries:
        """Context action rho(self)[target]: (u, v) acts on w as u w v."""
        assert self.deg == target.deg
        out = NCSeries(self.deg)
        for i in range(self.deg + 1):
            if not self.c[i]:
                continue
            for j in range(self.deg + 1 - i):
                if not target.c[j]:
                    continue
                acc = out.c[i + j]
                for (u, v), c1 in self.c[i].items():
                    for w, c2 in target.c[j].items():
                        key = u + w + v
                        acc[key] = acc.get(key, Fraction(0)) + c1 * c2
        for n in range(self.deg + 1):
            out.c[n] = _clean_nc(out.c[n])
        return out

    def collapse_mu(self) -> NCSeries:
        """Multiplication collapse mu: R tensor R^op -> R, (u, v) |-> u v (valid when commutative)."""
        out = NCSeries(self.deg)
        for n in range(self.deg + 1):
            acc: dict[str, Fraction] = {}
            for (u, v), c in self.c[n].items():
                w = u + v
                acc[w] = acc.get(w, Fraction(0)) + c
            out.c[n] = _clean_nc(acc)
        return out


class EnvMatrix:
    """d x d matrix over EnvSeries = (R tensor R^op)[[x]]."""

    def __init__(self, deg: int, rows: list[list[EnvSeries]]):
        self.deg = deg
        self.d = len(rows)
        self.m = rows

    @classmethod
    def identity(cls, d: int, deg: int) -> "EnvMatrix":
        return cls(deg, [
            [EnvSeries.one(deg) if i == j else EnvSeries.zero(deg) for j in range(d)]
            for i in range(d)
        ])

    @classmethod
    def zero(cls, d: int, deg: int) -> "EnvMatrix":
        return cls(deg, [[EnvSeries.zero(deg) for _ in range(d)] for _ in range(d)])

    def __add__(self, other: "EnvMatrix") -> "EnvMatrix":
        return EnvMatrix(self.deg, [
            [self.m[i][j] + other.m[i][j] for j in range(self.d)]
            for i in range(self.d)
        ])

    def __sub__(self, other: "EnvMatrix") -> "EnvMatrix":
        return EnvMatrix(self.deg, [
            [self.m[i][j] - other.m[i][j] for j in range(self.d)]
            for i in range(self.d)
        ])

    def __mul__(self, other: "EnvMatrix") -> "EnvMatrix":
        d, deg = self.d, self.deg
        rows = []
        for i in range(d):
            row = []
            for j in range(d):
                acc = EnvSeries.zero(deg)
                for k in range(d):
                    if not self.m[i][k].is_zero() and not other.m[k][j].is_zero():
                        acc = acc + self.m[i][k] * other.m[k][j]
                row.append(acc)
            rows.append(row)
        return EnvMatrix(deg, rows)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, EnvMatrix):
            return False
        return self.d == other.d and self.deg == other.deg and self.m == other.m

    def is_zero(self) -> bool:
        return all(self.m[i][j].is_zero() for i in range(self.d) for j in range(self.d))

    def act_vec(self, vec: list[NCSeries]) -> list[NCSeries]:
        out = []
        for i in range(self.d):
            acc = NCSeries.zero(self.deg)
            for j in range(self.d):
                if not self.m[i][j].is_zero() and not vec[j].is_zero():
                    acc = acc + self.m[i][j].act(vec[j])
            out.append(acc)
        return out

    def kleene_star(self) -> "EnvMatrix":
        """Compute (I - J)^{-1} = (I - J_0)^{-1} * sum_{r>=0} (J_+ (I - J_0)^{-1})^r.

        Verifies nilpotence of J_0: raises ValueError if J_0^d != 0.
        """
        d, deg = self.d, self.deg
        J0 = EnvMatrix(deg, [[self.m[i][j].deg0_part() for j in range(d)] for i in range(d)])
        Jp = EnvMatrix(deg, [[self.m[i][j].pos_part() for j in range(d)] for i in range(d)])

        # (I - J_0)^{-1} = sum_{k=0}^{d-1} J_0^k
        inv0 = EnvMatrix.identity(d, deg)
        cur = EnvMatrix.identity(d, deg)
        for _ in range(1, d):
            cur = cur * J0
            if cur.is_zero():
                break
            inv0 = inv0 + cur
        # Check J_0^d == 0
        if not (cur * J0).is_zero():
            raise ValueError("Degree-0 Jacobian J_0 is not nilpotent!")

        # M = J_+ * (I - J_0)^{-1} has strictly positive x-degree
        M = Jp * inv0
        res = inv0
        term = inv0
        for _ in range(1, deg + 1):
            term = term * M  # wait: inv0 * M^r = inv0 * (J_+ inv0)^r!
            # Wait: check associativity! (I - J_0 - J_+)^{-1} = inv0 * (I - J_+ inv0)^{-1}
            # = inv0 + inv0 * J_+ * inv0 + inv0 * J_+ * inv0 * J_+ * inv0 + ...
            # Wait: if term_0 = inv0, term_1 = term_0 * (J_+ * inv0) = inv0 * J_+ * inv0. YES!
            if term.is_zero():
                break
            res = res + term
        return res


# =============================================================================
# §2. Labelled Multisort H-Tree Engine & Explicit Two-Sided Spine Bijection
# =============================================================================

# Represent a labelled multisort H-tree as a canonical immutable tuple:
#   (sort, rule_tag, label_or_None, children_tuple)
# where:
#   - sort in {0, ..., d-1}
#   - rule_tag identifies which production of H_sort was used
#   - label_or_None is an int label (if this node carries an X-atom) or None (if zero-X node)
#   - children_tuple is an ordered tuple of child trees.
# Wait: for S1:
#   Y_0 = X_a + u * Y_1 * v
#   Y_1 = X_b * Y_0 * Y_0 + X_c * Y_1 * Y_0
# Every node carries 0 or 1 X-atom, and its ordered children give exact noncommutative weight!

Tree = tuple  # (sort: int, tag: str, label: int | None, children: tuple[Tree, ...])


def tree_labels(t: Tree) -> frozenset[int]:
    _, _, lbl, ch = t
    s = set()
    if lbl is not None:
        s.add(lbl)
    for c in ch:
        s.update(tree_labels(c))
    return frozenset(s)


def tree_strahler(t: Tree) -> int:
    _, _, _, ch = t
    if not ch:
        return 1
    vals = [tree_strahler(c) for c in ch]
    m = max(vals)
    return m + 1 if vals.count(m) >= 2 else m


def tree_height(t: Tree) -> int:
    _, _, _, ch = t
    if not ch:
        return 1
    return 1 + max(tree_height(c) for c in ch)


def tree_weight_S1(t: Tree) -> str:
    """Exact noncommutative word weight in free monoid {a,b,c,u,v}^* for S1."""
    sort, tag, _, ch = t
    if (sort, tag) == (0, "leaf_a"):
        return "a"
    elif (sort, tag) == (0, "bridge_uv"):
        return "u" + tree_weight_S1(ch[0]) + "v"
    elif (sort, tag) == (1, "bin_b"):
        return "b" + tree_weight_S1(ch[0]) + tree_weight_S1(ch[1])
    elif (sort, tag) == (1, "mix_c"):
        return "c" + tree_weight_S1(ch[0]) + tree_weight_S1(ch[1])
    raise ValueError(f"Unknown node {(sort, tag)}")


def transport_tree(t: Tree, perm: dict[int, int]) -> Tree:
    sort, tag, lbl, ch = t
    new_lbl = perm[lbl] if lbl is not None else None
    return (sort, tag, new_lbl, tuple(transport_tree(c, perm) for c in ch))


def ordered_partitions_2(U: tuple[int, ...]):
    """Yield all ordered pairs (U1, U2) partitioning U with U1, U2 nonempty."""
    n = len(U)
    for mask in range(1, (1 << n) - 1):
        u1 = tuple(U[i] for i in range(n) if (mask >> i) & 1)
        u2 = tuple(U[i] for i in range(n) if not ((mask >> i) & 1))
        yield u1, u2


def enumerate_S1_trees(max_n: int) -> dict[tuple[int, tuple[int, ...]], list[Tree]]:
    """Exhaustively enumerate all labelled S1-trees on canonical sorted label tuples up to size max_n.

    System S1:
      Y_0 = X_a + u * Y_1 * v        (J_0[0, 1] = u tensor v^op != 0, nilpotent!)
      Y_1 = X_b * Y_0 * Y_0 + X_c * Y_1 * Y_0
    """
    cache: dict[tuple[int, tuple[int, ...]], list[Tree]] = {}

    def get(sort: int, U: tuple[int, ...]) -> list[Tree]:
        key = (sort, U)
        if key in cache:
            return cache[key]
        n = len(U)
        res: list[Tree] = []
        if sort == 1:
            # Y_1 = X_b * Y_0 * Y_0 + X_c * Y_1 * Y_0
            if n >= 3:
                for idx in range(n):
                    lbl = U[idx]
                    rest = U[:idx] + U[idx + 1:]
                    for u1, u2 in ordered_partitions_2(rest):
                        # bin_b: Y_0, Y_0
                        for t1 in get(0, u1):
                            for t2 in get(0, u2):
                                res.append((1, "bin_b", lbl, (t1, t2)))
                        # mix_c: Y_1, Y_0
                        for t1 in get(1, u1):
                            for t2 in get(0, u2):
                                res.append((1, "mix_c", lbl, (t1, t2)))
        else:
            # Y_0 = X_a + u * Y_1 * v
            if n == 1:
                res.append((0, "leaf_a", U[0], ()))
            # zero-X unary bridge from Y_1 (well-founded since J_0 is strictly upper-triangular)
            for t1 in get(1, U):
                res.append((0, "bridge_uv", None, (t1,)))
        cache[key] = res
        return res

    # Populate for [1..n]
    for n in range(1, max_n + 1):
        U = tuple(range(1, n + 1))
        get(1, U)
        get(0, U)
    return cache


def is_jointly_hereditary(trees_by_sort: list[set[Tree]]) -> bool:
    for s in range(len(trees_by_sort)):
        for t in trees_by_sort[s]:
            for c in t[3]:
                if c not in trees_by_sort[c[0]]:
                    return False
    return True


# Explicit two-sided context representation for S1:
#   (sort, tag, label_or_None, left_siblings: tuple[Tree,...], right_siblings: tuple[Tree,...], hole_sort: int)
ContextStep = tuple


def context_step_weight_S1(step: ContextStep) -> tuple[str, str]:
    sort, tag, _, left_sibs, right_sibs, _ = step
    if (sort, tag) == (0, "bridge_uv"):
        assert not left_sibs and not right_sibs
        return ("u", "v")
    elif (sort, tag) == (1, "bin_b"):
        lw = "b" + "".join(tree_weight_S1(x) for x in left_sibs)
        rw = "".join(tree_weight_S1(x) for x in right_sibs)
        return (lw, rw)
    elif (sort, tag) == (1, "mix_c"):
        lw = "c" + "".join(tree_weight_S1(x) for x in left_sibs)
        rw = "".join(tree_weight_S1(x) for x in right_sibs)
        return (lw, rw)
    raise ValueError(f"Unknown context step {step}")


def compose_context_weights(steps: list[ContextStep]) -> tuple[str, str]:
    """Product in context monoid C(M) = M x M^op: (u1, v1) * (u2, v2) = (u1 u2, v2 v1)."""
    u, v = "", ""
    for st in steps:
        su, sv = context_step_weight_S1(st)
        u = u + su
        v = sv + v
    return (u, v)


def transport_context_step(step: ContextStep, perm: dict[int, int]) -> ContextStep:
    sort, tag, lbl, ls, rs, hsort = step
    return (
        sort,
        tag,
        perm[lbl] if lbl is not None else None,
        tuple(transport_tree(x, perm) for x in ls),
        tuple(transport_tree(x, perm) for x in rs),
        hsort,
    )


def forward_spine_S1(t: Tree, B_sets: list[set[Tree]]) -> tuple[tuple[ContextStep, ...], str, Tree]:
    """Explicit forward two-sided matrix-spine map Phi_B: D_i -> Paths(J(B)) * (Delta(B) + Q(B))."""
    assert t not in B_sets[t[0]], "Input must lie in D = A \\ B"
    steps: list[ContextStep] = []
    cur = t
    while True:
        sort, tag, lbl, ch = cur
        bad_indices = [idx for idx, c in enumerate(ch) if c not in B_sets[c[0]]]
        if len(bad_indices) == 0:
            return (tuple(steps), "Delta", cur)
        elif len(bad_indices) >= 2:
            return (tuple(steps), "Q", cur)
        else:
            bidx = bad_indices[0]
            bad_child = ch[bidx]
            step = (sort, tag, lbl, ch[:bidx], ch[bidx + 1:], bad_child[0])
            steps.append(step)
            cur = bad_child


def inverse_spine_S1(decomp: tuple[tuple[ContextStep, ...], str, Tree]) -> Tree:
    """Explicit inverse grafting map Psi_B."""
    steps, _, term = decomp
    cur = term
    for step in reversed(steps):
        sort, tag, lbl, ls, rs, hsort = step
        assert cur[0] == hsort
        cur = (sort, tag, lbl, ls + (cur,) + rs)
    return cur


# =============================================================================
# Algebraic System Evaluators (H, two-sided Jacobian J, positive remainder R_H)
# =============================================================================

def eval_S1(deg: int, Y: list[NCSeries]):
    """S1:
      Y_0 = X_a + u * Y_1 * v
      Y_1 = X_b * Y_0^2 + X_c * Y_1 * Y_0
    Returns (H(Y), EnvMatrix J(Y)).
    """
    Xa = NCSeries.mono(deg, 1, "a")
    Xb = NCSeries.mono(deg, 1, "b")
    Xc = NCSeries.mono(deg, 1, "c")
    U = NCSeries.const(deg, "u")
    V = NCSeries.const(deg, "v")
    Y0, Y1 = Y

    H0 = Xa + U * Y1 * V
    H1 = Xb * Y0 * Y0 + Xc * Y1 * Y0

    # Two-sided Jacobian J_{ij} in (R tensor R^op)[[x]]:
    # d H0 / d Y0 = 0
    # d H0 / d Y1 = u tensor v^op
    # d H1 / d Y0 = (Xb tensor Y0^op) + (Xb*Y0 tensor 1) + (Xc*Y1 tensor 1)
    # d H1 / d Y1 = Xc tensor Y0^op
    J00 = EnvSeries.zero(deg)
    J01 = EnvSeries.const(deg, "u", "v")
    J10 = (
        EnvSeries.tensor(Xb, Y0)
        + EnvSeries.left_mul(Xb * Y0)
        + EnvSeries.left_mul(Xc * Y1)
    )
    J11 = EnvSeries.tensor(Xc, Y0)
    return [H0, H1], EnvMatrix(deg, [[J00, J01], [J10, J11]])


def rem_S1_positive(deg: int, S: list[NCSeries], T: list[NCSeries]) -> list[NCSeries]:
    """Subtraction-free positive quadratic remainder R_H(S; T) for S1.

    Terms of H(S + T) with >= 2 factors from T:
      R_0(S; T) = 0 (H_0 is linear in Y!)
      R_1(S; T) = X_b * T_0 * T_0 + X_c * T_1 * T_0
    """
    Xb = NCSeries.mono(deg, 1, "b")
    Xc = NCSeries.mono(deg, 1, "c")
    return [NCSeries.zero(deg), Xb * T[0] * T[0] + Xc * T[1] * T[0]]


def eval_S2(deg: int, Y: list[NCSeries]):
    """S2 (3-sort, nilpotence index 3: J_0^2 != 0, J_0^3 = 0, AND analytic L_+(Y_0)):
      Y_0 = X_a + p * Y_1 * q
      Y_1 = r * Y_2 * s + X_b * Y_0 * Y_1
      Y_2 = X_c * Y_0 * L_+(Y_0) = X_c * sum_{m>=2} Y_0^m
    """
    Xa = NCSeries.mono(deg, 1, "a")
    Xb = NCSeries.mono(deg, 1, "b")
    Xc = NCSeries.mono(deg, 1, "c")
    P, Q = NCSeries.const(deg, "p"), NCSeries.const(deg, "q")
    R, S = NCSeries.const(deg, "r"), NCSeries.const(deg, "s")
    Y0, Y1, Y2 = Y

    L0 = Y0.list_star()
    Lp0 = Y0.list_plus()

    H0 = Xa + P * Y1 * Q
    H1 = R * Y2 * S + Xb * Y0 * Y1
    H2 = Xc * Y0 * Lp0

    # Two-sided Jacobian:
    # d H0 / d Y1 = p tensor q^op
    # d H1 / d Y0 = Xb tensor Y1^op
    # d H1 / d Y1 = Xb*Y0 tensor 1
    # d H1 / d Y2 = r tensor s^op
    # d H2 / d Y0: H2 = Xc * (Y0^2 + Y0^3 + ...) = Xc * (L(Y0) - 1 - Y0)
    #   d(L(Y0))/dY0 = L(Y0) tensor L(Y0)^op
    #   so d(Y0^2 + Y0^3 + ...)/dY0 = (L(Y0) tensor L(Y0)^op) - (1 tensor 1^op)
    #   and multiplying on the left by Xc gives:
    #   (Xc tensor 1^op) * (L(Y0) tensor L(Y0)^op - 1 tensor 1^op)
    J = [[EnvSeries.zero(deg) for _ in range(3)] for _ in range(3)]
    J[0][1] = EnvSeries.const(deg, "p", "q")
    J[1][0] = EnvSeries.tensor(Xb, Y1)
    J[1][1] = EnvSeries.left_mul(Xb * Y0)
    J[1][2] = EnvSeries.const(deg, "r", "s")
    J[2][0] = EnvSeries.left_mul(Xc) * (EnvSeries.tensor(L0, L0) - EnvSeries.one(deg))
    return [H0, H1, H2], EnvMatrix(deg, J)


def rem_S2_positive(deg: int, S: list[NCSeries], T: list[NCSeries]) -> list[NCSeries]:
    """Subtraction-free positive quadratic remainder R_H(S; T) for S2.

    For H_2 = X_c * sum_{m>=2} Y_0^m:
    A word in (S_0 + T_0)^m with >= 2 occurrences of T_0 splits uniquely at its
    first and second occurrences of T_0:
      L(S_0) * T_0 * L(S_0) * T_0 * L(S_0 + T_0) !!
    (Notice: purely positive! Zero subtraction! Works for arbitrary analytic L(Y)!)
    """
    Xb = NCSeries.mono(deg, 1, "b")
    Xc = NCSeries.mono(deg, 1, "c")
    LS0 = S[0].list_star()
    LST0 = (S[0] + T[0]).list_star()
    R0 = NCSeries.zero(deg)
    R1 = Xb * T[0] * T[1]
    R2 = Xc * LS0 * T[0] * LS0 * T[0] * LST0
    return [R0, R1, R2]


def eval_bin_prefix(deg: int, Y: list[NCSeries]):
    """Scalar noncommutative prefix-weighted binary trees: Y = X_a + X_c * Y^2."""
    Xa = NCSeries.mono(deg, 1, "a")
    Xc = NCSeries.mono(deg, 1, "c")
    Y0 = Y[0]
    H0 = Xa + Xc * Y0 * Y0
    J00 = EnvSeries.tensor(Xc, Y0) + EnvSeries.left_mul(Xc * Y0)
    return [H0], EnvMatrix(deg, [[J00]])


def rem_bin_prefix_positive(deg: int, S: list[NCSeries], T: list[NCSeries]) -> list[NCSeries]:
    Xc = NCSeries.mono(deg, 1, "c")
    return [Xc * T[0] * T[0]]


def newton_step_nc(eval_fn, deg: int, B: list[NCSeries]) -> list[NCSeries]:
    H_B, J_B = eval_fn(deg, B)
    Delta = [H_B[i] - B[i] for i in range(len(B))]
    M = J_B.kleene_star()
    corr = M.act_vec(Delta)
    return [B[i] + corr[i] for i in range(len(B))]


def fixed_point_solve(eval_fn, d: int, deg: int, max_steps: int = 100) -> list[NCSeries]:
    B = [NCSeries.zero(deg) for _ in range(d)]
    for _ in range(max_steps):
        H_B, _ = eval_fn(deg, B)
        if H_B == B:
            return B
        B = H_B
    raise RuntimeError("Fixed-point iteration did not stabilize within max_steps")


# =============================================================================
# Tropical Bellman-Ford Exact Contact Engine
# =============================================================================

INF = 10**9


def shortest_paths_tropical(W: list[list[int]]) -> list[list[int]]:
    """All-pairs shortest path distances in nonnegative weight matrix W (Floyd-Warshall)."""
    d = len(W)
    dist = [[0 if i == j else W[i][j] for j in range(d)] for i in range(d)]
    for k in range(d):
        for i in range(d):
            if dist[i][k] >= INF:
                continue
            for j in range(d):
                if dist[k][j] >= INF:
                    continue
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


def tropical_contact_step(
    m_vec: list[int],
    W_J: list[list[int]],
    hess_ord: list[list[list[int]]],
) -> list[int]:
    """Compute exact m_i(N(B)) = min_{j,a,b} (d_B(i->j) + m_a + m_b + h_{j;a,b})."""
    d = len(m_vec)
    dist = shortest_paths_tropical(W_J)
    q_ord = [INF] * d
    for j in range(d):
        best = INF
        for a in range(d):
            if m_vec[a] >= INF:
                continue
            for b in range(d):
                if m_vec[b] >= INF:
                    continue
                h = hess_ord[j][a][b]
                if h < INF:
                    cand = m_vec[a] + m_vec[b] + h
                    if cand < best:
                        best = cand
        q_ord[j] = best
    out = [INF] * d
    for i in range(d):
        best = INF
        for j in range(d):
            if dist[i][j] < INF and q_ord[j] < INF:
                cand = dist[i][j] + q_ord[j]
                if cand < best:
                    best = cand
        out[i] = best
    return out


# =============================================================================
# Main Verification Suite
# =============================================================================

def main():
    checks = 0

    def check(cond: bool, msg: str):
        nonlocal checks
        if not cond:
            raise AssertionError(f"FAILED: {msg}")
        checks += 1

    # -------------------------------------------------------------------------
    # §1. Enveloping algebra & Kleene star axioms
    # -------------------------------------------------------------------------
    deg = 7
    e1 = EnvSeries.const(deg, "a", "b") + EnvSeries.tensor(NCSeries.mono(deg, 1, "c"), NCSeries.mono(deg, 1, "d"))
    e2 = EnvSeries.const(deg, "p", "q") + EnvSeries.tensor(NCSeries.mono(deg, 1, "r"), NCSeries.const(deg, "s"))
    e3 = EnvSeries.tensor(NCSeries.mono(deg, 2, "u"), NCSeries.mono(deg, 1, "v"))
    f = NCSeries.mono(deg, 1, "x") + NCSeries.mono(deg, 2, "yz")
    check((e1 * e2) * e3 == e1 * (e2 * e3), "EnvSeries associativity")
    check(e1 * EnvSeries.one(deg) == e1 and EnvSeries.one(deg) * e1 == e1, "EnvSeries unit")
    check((e1 * e2).act(f) == e1.act(e2.act(f)), "Context action homomorphism rho(e1 * e2) = rho(e1) o rho(e2)")
    # Verify order reversal in R^op: (a, b) * (p, q) = (ap, qb)
    p1 = EnvSeries.const(deg, "a", "b")
    p2 = EnvSeries.const(deg, "p", "q")
    check((p1 * p2).c[0] == {("ap", "qb"): Fraction(1)}, "R^op reversal in enveloping product")

    # Verify Kleene star inverse on S2 (nilpotence index 3!)
    A_S2 = fixed_point_solve(eval_S2, 3, deg=9)
    _, J_S2_0 = eval_S2(9, [NCSeries.zero(9)] * 3)
    _, J_S2_A = eval_S2(9, A_S2)
    I3 = EnvMatrix.identity(3, 9)
    # Check J_0^2 != 0 and J_0^3 == 0
    J0_S2 = EnvMatrix(9, [[J_S2_0.m[i][j].deg0_part() for j in range(3)] for i in range(3)])
    check(not (J0_S2 * J0_S2).is_zero(), "S2 has J_0^2 != 0")
    check((J0_S2 * J0_S2 * J0_S2).is_zero(), "S2 has J_0^3 == 0 (nilpotence index 3)")
    check((J0_S2 * J0_S2).m[0][2].c[0] == {("pr", "sq"): Fraction(1)}, "S2 length-2 nilpotent bridge reverses right weights (pr, sq)")
    M_S2 = J_S2_A.kleene_star()
    check((I3 - J_S2_A) * M_S2 == I3, "(I - J) * (I - J)^{-1} == I for S2")
    check(M_S2 * (I3 - J_S2_A) == I3, "(I - J)^{-1} * (I - J) == I for S2")

    # Non-nilpotent J_0 must be rejected
    J_bad = EnvMatrix(5, [
        [EnvSeries.zero(5), EnvSeries.const(5, "u", "v")],
        [EnvSeries.const(5, "p", "q"), EnvSeries.zero(5)],
    ])
    rejected = False
    try:
        J_bad.kleene_star()
    except ValueError:
        rejected = True
    check(rejected, "Non-nilpotent J_0 cycle rejected by kleene_star")

    # -------------------------------------------------------------------------
    # §2. Exhaustive Labelled Multisort Trees & Explicit Matrix-Spine Bijection (S1)
    # -------------------------------------------------------------------------
    max_n = 5  # all labelled trees on [1..5] (n=5 has 5! = 120 permutations)
    cache_S1 = enumerate_S1_trees(max_n)
    all_S1 = [
        [t for n in range(1, max_n + 1) for t in cache_S1[(s, tuple(range(1, n + 1)))]]
        for s in (0, 1)
    ]
    # Note: for heredity on arbitrary subsets U subset [max_n], collect ALL cached trees across all U
    all_subtrees_S1 = [set(), set()]
    for (s, _U), tlist in cache_S1.items():
        all_subtrees_S1[s].update(tlist)

    # Test jointly hereditary classes B in {0, S_{<=1}, S_{<=2}, C_{<=2}, A_{<=3}}
    hereditary_classes = {
        "zero": [set(), set()],
        "S<=1": [{t for t in all_subtrees_S1[s] if tree_strahler(t) <= 1} for s in (0, 1)],
        "S<=2": [{t for t in all_subtrees_S1[s] if tree_strahler(t) <= 2} for s in (0, 1)],
        "C<=2": [{t for t in all_subtrees_S1[s] if tree_height(t) <= 2} for s in (0, 1)],
        "A<=3": [{t for t in all_subtrees_S1[s] if len(tree_labels(t)) <= 3} for s in (0, 1)],
    }

    for cname, B_sets in hereditary_classes.items():
        check(is_jointly_hereditary(B_sets), f"S1 class {cname} is jointly hereditary")
        # Check forward/inverse, weight preservation, and S_n equivariance on all labelled trees on [1..n]
        for n in range(1, max_n + 1):
            U = tuple(range(1, n + 1))
            # Generators of S_n: adjacent transposition (1 2) and full cycle (1 2 ... n)
            gens: list[dict[int, int]] = []
            if n >= 2:
                g1 = {i: i for i in U}
                g1[1], g1[2] = 2, 1
                gens.append(g1)
                g2 = {i: (i % n) + 1 for i in U}
                gens.append(g2)
            for s in (0, 1):
                seen_images = set()
                for t in cache_S1[(s, U)]:
                    if t in B_sets[s]:
                        continue
                    decomp = forward_spine_S1(t, B_sets)
                    steps, kind, term = decomp
                    # Bijectivity (injective + left inverse)
                    check(decomp not in seen_images, f"Phi injective ({cname}, n={n}, s={s})")
                    seen_images.add(decomp)
                    rebuilt = inverse_spine_S1(decomp)
                    check(rebuilt == t, f"Psi(Phi(t)) == t ({cname}, n={n}, s={s})")
                    # Exact noncommutative weight preservation in free monoid!
                    cw_u, cw_v = compose_context_weights(list(steps))
                    check(
                        tree_weight_S1(t) == cw_u + tree_weight_S1(term) + cw_v,
                        f"Exact NC weight preservation ({cname}, n={n}, s={s})",
                    )
                    # Check Strahler characterization when B = S<=k
                    if cname == "S<=1":
                        check(
                            (kind == "Delta") == (tree_strahler(t) == 2),
                            f"S<=1 spine ends in Delta iff st == 2 (n={n}, s={s})",
                        )
                    elif cname == "S<=2":
                        check(
                            (kind == "Delta") == (tree_strahler(t) == 3),
                            f"S<=2 spine ends in Delta iff st == 3 (n={n}, s={s})",
                        )
                    elif cname == "zero":
                        check(
                            (kind == "Delta") == (tree_strahler(t) == 1),
                            f"zero spine ends in Delta iff st == 1 (n={n}, s={s})",
                        )
                    # Naturality under S_n generators!
                    for perm in gens:
                        pt = transport_tree(t, perm)
                        p_decomp = forward_spine_S1(pt, B_sets)
                        expected_decomp = (
                            tuple(transport_context_step(st, perm) for st in steps),
                            kind,
                            transport_tree(term, perm),
                        )
                        check(p_decomp == expected_decomp, f"Naturality under S_n ({cname}, n={n}, s={s})")

    # Verify algebraic enveloping-algebra Newton iterates on S1 match brute-force labelled inventories!
    deg_S1 = 9
    A_S1 = fixed_point_solve(eval_S1, 2, deg_S1)
    # Build brute-force EGF series (sum_t w(t) x^n / n!) for S_{<=k} up to max_n = 5
    bf_S1_all = [NCSeries.zero(max_n), NCSeries.zero(max_n)]
    bf_S1_st = {k: [NCSeries.zero(max_n), NCSeries.zero(max_n)] for k in range(1, 5)}
    for n in range(1, max_n + 1):
        U = tuple(range(1, n + 1))
        inv_fact = Fraction(1, math.factorial(n))
        for s in (0, 1):
            for t in cache_S1[(s, U)]:
                w = tree_weight_S1(t)
                bf_S1_all[s].c[n][w] = bf_S1_all[s].c[n].get(w, Fraction(0)) + inv_fact
                st_val = tree_strahler(t)
                for k in range(st_val, 5):
                    bf_S1_st[k][s].c[n][w] = bf_S1_st[k][s].c[n].get(w, Fraction(0)) + inv_fact
    # Check A_S1 agrees with brute-force to degree max_n
    for s in (0, 1):
        for n in range(max_n + 1):
            check(A_S1[s].c[n] == bf_S1_all[s].c[n], f"S1 algebraic A[{s}] matches brute force at deg {n}")

    # Run enveloping-algebra Newton iterates from 0 for S1
    B = [NCSeries.zero(deg_S1), NCSeries.zero(deg_S1)]
    newton_S1 = [B]
    for k in range(1, 5):
        B = newton_step_nc(eval_S1, deg_S1, B)
        newton_S1.append(B)
        for s in (0, 1):
            check(B[s].is_nonnegative(), f"S1 Newton iterate k={k}, sort {s} is nonnegative")
            for n in range(max_n + 1):
                check(
                    B[s].c[n] == bf_S1_st[k][s].c[n],
                    f"S1 Newton iterate k={k} sort {s} matches Strahler<=k brute force at deg {n}",
                )

    # -------------------------------------------------------------------------
    # §3. Subtraction-Free Positive Quadratic-Remainder Recurrence (S1, S2, Binary)
    # -------------------------------------------------------------------------
    def run_positive_strata(eval_fn, rem_fn, d: int, deg_s: int, K: int):
        # T_1 = rho((I - J(0))^{-1})[H(0)]
        H0, J0 = eval_fn(deg_s, [NCSeries.zero(deg_s) for _ in range(d)])
        T1 = J0.kleene_star().act_vec(H0)
        T_list = [T1]
        S_prev2 = [NCSeries.zero(deg_s) for _ in range(d)]  # S_{<=0} = 0
        S_prev1 = T1                                        # S_{<=1} = T_1
        S_list = [S_prev2, S_prev1]
        for k in range(2, K + 1):
            R_k = rem_fn(deg_s, S_prev2, T_list[-1])
            _, J_prev1 = eval_fn(deg_s, S_prev1)
            T_k = J_prev1.kleene_star().act_vec(R_k)
            T_list.append(T_k)
            S_prev2 = S_prev1
            S_prev1 = [S_prev1[i] + T_k[i] for i in range(d)]
            S_list.append(S_prev1)
        return T_list, S_list

    # Test on S1 (deg 9, K=4)
    T_S1, S_pos_S1 = run_positive_strata(eval_S1, rem_S1_positive, 2, deg_S1, 4)
    for k in range(1, 5):
        for s in (0, 1):
            check(T_S1[k - 1][s].is_nonnegative(), f"S1 positive stratum T_{k}[{s}] nonnegative")
            check(S_pos_S1[k][s] == newton_S1[k][s], f"S1 positive sum S_<={k}[{s}] == Newton^{k}(0)")
            check(T_S1[k - 1][s] == newton_S1[k][s] - newton_S1[k - 1][s], f"S1 T_{k}[{s}] == S_<={k} - S_<={k-1}")

    # Test on S2 (3-sort, nilpotence index 3, analytic L_+, deg 10, K=4)
    deg_S2 = 10
    A_S2_10 = fixed_point_solve(eval_S2, 3, deg_S2)
    B2 = [NCSeries.zero(deg_S2) for _ in range(3)]
    newton_S2 = [B2]
    for k in range(1, 5):
        B2 = newton_step_nc(eval_S2, deg_S2, B2)
        newton_S2.append(B2)
    T_S2, S_pos_S2 = run_positive_strata(eval_S2, rem_S2_positive, 3, deg_S2, 4)
    for k in range(1, 5):
        for s in range(3):
            check(T_S2[k - 1][s].is_nonnegative(), f"S2 positive stratum T_{k}[{s}] nonnegative")
            check(S_pos_S2[k][s] == newton_S2[k][s], f"S2 positive sum S_<={k}[{s}] == Newton^{k}(0)")
    # At K=4, S_pos_S2[4] must already match A_S2_10 through degree 10
    for s in range(3):
        check(S_pos_S2[4][s] == A_S2_10[s], f"S2 Strahler<=4 matches full solution A[{s}] through deg 10")

    # Test on prefix-weighted binary trees Y = X_a + X_c * Y^2 (deg 15, K=4)
    deg_bin = 15
    A_bin = fixed_point_solve(eval_bin_prefix, 1, deg_bin)
    B_bin = [NCSeries.zero(deg_bin)]
    newton_bin = [B_bin]
    for k in range(1, 5):
        B_bin = newton_step_nc(eval_bin_prefix, deg_bin, B_bin)
        newton_bin.append(B_bin)
    T_bin, S_pos_bin = run_positive_strata(eval_bin_prefix, rem_bin_prefix_positive, 1, deg_bin, 4)
    for k in range(1, 5):
        check(S_pos_bin[k][0] == newton_bin[k][0], f"Binary prefix positive sum S_<={k} == Newton^{k}(0)")
    # Check classical Flajolet-Raoult-Vuillemin counts on abelianized total counts (Catalan by Strahler):
    # Binary trees with m internal nodes (total size 2m+1):
    # Strahler 1: m=0 -> 1
    # Strahler 2: m=1 -> 1, m=2 -> 2, m=3 -> 4, m=4 -> 8, m=5 -> 16 (2^{m-1}!)
    # Strahler 3: m=3 -> 1, m=4 -> 6, m=5 -> 26, m=6 -> 100
    # Wait: sum of word coefficients at x^{2m+1} equals number of planar binary trees with m internal nodes!
    def total_count(ser: NCSeries, n: int) -> Fraction:
        return sum(ser.c[n].values(), Fraction(0))

    check(total_count(T_bin[0][0], 1) == 1, "FRV binary Strahler 1 at 1 vertex")
    for m, expected in [(1, 1), (2, 2), (3, 4), (4, 8), (5, 16)]:
        check(total_count(T_bin[1][0], 2 * m + 1) == expected, f"FRV binary Strahler 2 at {m} internal nodes")
    for m, expected in [(3, 1), (4, 6), (5, 26), (6, 100)]:
        check(total_count(T_bin[2][0], 2 * m + 1) == expected, f"FRV binary Strahler 3 at {m} internal nodes")
    check(total_count(T_bin[3][0], 15) == 1, "FRV binary Strahler 4 first appears at 15 vertices (7 internal nodes)")

    # -------------------------------------------------------------------------
    # §4a. Sharp Counterexample: Failure of One-Sided Newton & Commutator Obstruction
    # -------------------------------------------------------------------------
    deg_ce = 7
    S1_bin = [NCSeries.mono(deg_ce, 1, "a")]  # S_{<=1} = X_a
    H_bin, J_bin = eval_bin_prefix(deg_ce, S1_bin)
    Delta_bin = H_bin[0] - S1_bin[0]  # c a^2 x^3
    N_nc_2 = newton_step_nc(eval_bin_prefix, deg_ce, S1_bin)[0]
    # Naive one-sided collapse mu(J_bin) = 2 c a x^2
    J_flat = J_bin.m[0][0].collapse_mu()
    check(J_flat.c[2] == {"ca": Fraction(2)}, "Collapsed Jacobian is 2 c a x^2")
    N_left_2 = S1_bin[0] + J_flat.list_star() * Delta_bin
    N_right_2 = S1_bin[0] + Delta_bin * J_flat.list_star()

    check(N_nc_2.c[5] == {"ccaaa": Fraction(1), "cacaa": Fraction(1)}, "Exact NC Newton gives c^2 a^3 + c a c a^2 at x^5")
    check(N_left_2.c[5] == {"cacaa": Fraction(2)}, "One-sided left Newton wrongly gives 2 c a c a^2 at x^5")
    check(N_right_2.c[5] == {"caaca": Fraction(2)}, "One-sided right Newton wrongly gives impossible word 2 c a^2 c a at x^5")
    diff_left = N_nc_2 - N_left_2
    check(diff_left.c[5] == {"ccaaa": Fraction(1), "cacaa": Fraction(-1)}, "Exact commutator error c[c, a]a^2 x^5")
    # Abelianizations all agree!
    check(N_nc_2.abelianize() == N_left_2.abelianize() == N_right_2.abelianize(), "Commutative shadow hides one-sided error")

    # Also check S1: one-sided fails already at step 2, degree 3!
    # In S1: N_0(S_{<=1}) has u b a^2 v at deg 3, while left collapse gives u v b a^2!
    S1_0 = [NCSeries.mono(deg_ce, 1, "a"), NCSeries.zero(deg_ce)]
    H_s1, J_s1 = eval_S1(deg_ce, S1_0)
    N_s1_nc = newton_step_nc(eval_S1, deg_ce, S1_0)
    # Left-collapsed matrix multiplication (I - J_flat)^{-1} Delta
    J01_flat = J_s1.m[0][1].collapse_mu()  # uv
    Delta1_s1 = H_s1[1] - S1_0[1]  # b a^2 x^3
    N0_s1_left_deg3 = (J01_flat * Delta1_s1).c[3]
    check(N_s1_nc[0].c[3] == {"ubaav": Fraction(1)}, "S1 exact NC Newton gives u b a^2 v at deg 3")
    check(N0_s1_left_deg3 == {"uvbaa": Fraction(1)}, "S1 one-sided left Newton wrongly gives u v b a^2 at deg 3")
    check(N_s1_nc[0].c[3] != N0_s1_left_deg3, "S1 two-sided nilpotent bridge separates NC from one-sided at deg 3")

    # -------------------------------------------------------------------------
    # §4b. Sharp Counterexample: Partial (Per-Sort Only) Heredity Yields Virtual Iterate
    # -------------------------------------------------------------------------
    # Coupled 2-sort system S4:
    #   Y_0 = X_a + X_p * Y_1^2
    #   Y_1 = X_b + X_q * Y_0^2
    # Take B_0 = {X_a, X_p(X_b, X_b)} (weight a x + p b^2 x^3), B_1 = 0.
    # - Per-sort heredity holds for BOTH sorts:
    #     sort-0 proper descendants of B_0 are empty (X_p(X_b, X_b) has only sort-1 children);
    #     B_1 = 0 is trivially closed under sort-1 descendants.
    # - Cross-sort heredity FAILS: X_p(X_b, X_b) in B_0 has TWO sort-1 children (X_b, X_b) outside B_1.
    # Result: N_1(B) has exact negative coefficient -1 on the word q p b^2 p b^2 at degree 7!
    def eval_S4(deg_s: int, Y: list[NCSeries]):
        Xa = NCSeries.mono(deg_s, 1, "a")
        Xb = NCSeries.mono(deg_s, 1, "b")
        Xp = NCSeries.mono(deg_s, 1, "p")
        Xq = NCSeries.mono(deg_s, 1, "q")
        Y0, Y1 = Y
        H0 = Xa + Xp * Y1 * Y1
        H1 = Xb + Xq * Y0 * Y0
        J00 = EnvSeries.zero(deg_s)
        J01 = EnvSeries.tensor(Xp, Y1) + EnvSeries.left_mul(Xp * Y1)
        J10 = EnvSeries.tensor(Xq, Y0) + EnvSeries.left_mul(Xq * Y0)
        J11 = EnvSeries.zero(deg_s)
        return [H0, H1], EnvMatrix(deg_s, [[J00, J01], [J10, J11]])

    deg_s4 = 7
    A_S4 = fixed_point_solve(eval_S4, 2, deg_s4)
    check(A_S4[0].c[3].get("pbb", Fraction(0)) == 1, "S4 contains genuine tree pbb in A_0 at deg 3")
    B_nonjoint = [NCSeries.mono(deg_s4, 1, "a") + NCSeries.mono(deg_s4, 3, "pbb"), NCSeries.zero(deg_s4)]
    N_nonjoint = newton_step_nc(eval_S4, deg_s4, B_nonjoint)
    check(N_nonjoint[0] == NCSeries.mono(deg_s4, 1, "a"), "Non-joint B: N_0 collapses to X_a")
    check(
        N_nonjoint[1].c[7].get("qpbbpbb", Fraction(0)) == Fraction(-1),
        "Per-sort hereditary but non-joint B produces exact virtual coefficient -1 at qpbbpbb x^7",
    )
    check(not N_nonjoint[1].is_nonnegative(), "N_1(B) is genuinely virtual")
    # Even the abelianized (commutative) shadow has coefficient -1 at b^4 p^2 q x^7:
    check(
        N_nonjoint[1].abelianize().c[7].get("bbbbppq", Fraction(0)) == Fraction(-1),
        "Virtual negative coefficient persists in commutative shadow",
    )

    # -------------------------------------------------------------------------
    # §5. Symmetry Trichotomy: Cyclic Sink Lift W = C(Y_0) on Prefix Binary Trees
    # -------------------------------------------------------------------------
    # System: Y_0 = X_a + X_c * Y_0^2 (asymmetric recursive), W = C(Y_0) (cyclic sink, trace-valued!)
    # Enumerate labelled Y_0-trees and labelled W = C(Y_0)-structures on [1..n] up to n = 5!
    max_n_cyc = 5
    cache_bin: dict[tuple[int, ...], list[Tree]] = {}

    def get_bin(U: tuple[int, ...]) -> list[Tree]:
        if U in cache_bin:
            return cache_bin[U]
        n = len(U)
        res = []
        if n == 1:
            res.append((0, "a", U[0], ()))
        elif n >= 3 and n % 2 == 1:
            for idx in range(n):
                lbl = U[idx]
                rest = U[:idx] + U[idx + 1:]
                for u1, u2 in ordered_partitions_2(rest):
                    if len(u1) % 2 == 1 and len(u2) % 2 == 1:
                        for t1 in get_bin(u1):
                            for t2 in get_bin(u2):
                                res.append((0, "c", lbl, (t1, t2)))
        cache_bin[U] = res
        return res

    def weight_bin(t: Tree) -> str:
        _, tag, _, ch = t
        if tag == "a":
            return "a"
        return "c" + weight_bin(ch[0]) + weight_bin(ch[1])

    def set_partitions_ordered_cycles(U: tuple[int, ...]):
        """Yield all cyclic partitions of U into nonempty blocks, canonically anchored by min(U) in block 0."""
        # A cyclic order of k blocks is uniquely represented by placing the block containing min(U) first,
        # and then choosing an ordered sequence of the remaining k-1 blocks.
        if not U:
            return
        m = U[0]
        rest = U[1:]
        # Choose subset S subset rest to join m in block 0
        nr = len(rest)
        for mask in range(1 << nr):
            b0 = (m,) + tuple(rest[i] for i in range(nr) if (mask >> i) & 1)
            rem = tuple(rest[i] for i in range(nr) if not ((mask >> i) & 1))
            if not rem:
                yield (b0,)
            else:
                # Generate all ordered partitions of rem
                for op in _ordered_partitions(rem):
                    yield (b0,) + op

    def _ordered_partitions(U: tuple[int, ...]):
        if not U:
            yield ()
            return
        n = len(U)
        for mask in range(1, 1 << n):
            first = tuple(U[i] for i in range(n) if (mask >> i) & 1)
            rem = tuple(U[i] for i in range(n) if not ((mask >> i) & 1))
            for tail in _ordered_partitions(rem):
                yield (first,) + tail

    # Brute-force trace inventory of W = C(Y_0) stratified by Strahler number!
    # A cycle (t_1, ..., t_k) has Strahler number = max(st) if max unique, else max(st) + 1.
    bf_W_st = {k: NCSeries.zero(max_n_cyc) for k in range(1, 5)}
    for n in range(1, max_n_cyc + 1):
        U = tuple(range(1, n + 1))
        inv_fact = Fraction(1, math.factorial(n))
        for cyc_blocks in set_partitions_ordered_cycles(U):
            if any(len(b) % 2 == 0 for b in cyc_blocks):
                continue
            lists_of_trees = [get_bin(b) for b in cyc_blocks]
            for tup in product(*lists_of_trees):
                vals = [tree_strahler(t) for t in tup]
                mx = max(vals)
                st_w = mx + 1 if vals.count(mx) >= 2 else mx
                w_cyc = canonical_cyclic("".join(weight_bin(t) for t in tup))
                for k in range(st_w, 5):
                    bf_W_st[k].c[n][w_cyc] = bf_W_st[k].c[n].get(w_cyc, Fraction(0)) + inv_fact

    # Algebraic Cyclic-Sink Lift Newton iterates for W = C(Y_0):
    # W_0 = 0
    # W_{k+1} = W_k + (C(S_{<=k}) - W_k) + tr(L(S_{<=k}) * (S_{<=k+1} - S_{<=k}))
    #         = C(S_{<=k}) + tr(L(S_{<=k}) * T_{k+1})  !!
    deg_w = 10
    S_bin_w = [NCSeries.zero(deg_w)]
    cur_b = [NCSeries.zero(deg_w)]
    for _ in range(4):
        cur_b = newton_step_nc(eval_bin_prefix, deg_w, cur_b)
        S_bin_w.append(cur_b[0])

    W_alg = [NCSeries.zero(deg_w)]
    for k in range(4):
        Sk = S_bin_w[k]
        T_next = S_bin_w[k + 1] - Sk
        # C(Sk) (0 when Sk = 0) + tr(L(Sk) * T_next)
        C_Sk = NCSeries.zero(deg_w) if Sk.is_zero() else Sk.cyclic_series()
        W_next = C_Sk + (Sk.list_star() * T_next).trace()
        W_alg.append(W_next)

    for k in range(1, 5):
        for n in range(1, max_n_cyc + 1):
            check(
                W_alg[k].c[n] == bf_W_st[k].c[n],
                f"Cyclic sink lift W_{k} matches brute-force trace Strahler<={k} at deg {n}",
            )
    # Also verify W_4 == C(A_bin) through degree 10
    A_bin_10 = fixed_point_solve(eval_bin_prefix, 1, deg_w)[0]
    check(W_alg[4] == A_bin_10.cyclic_series(), "Cyclic sink W_4 == C(A_bin) through deg 10")

    # Verify cyclic recursion obstruction: C o C on 4 points ({1,2},{3,4}) has |Aut| = 8,
    # and no cyclic order on [4] is fixed by all 8 automorphisms!
    # Aut of C_2({C_2(1,2), C_2(3,4)}) = wreath product S_2 wr S_2 = D_4 of order 8:
    aut_CoC = []
    for p in permutations((1, 2, 3, 4)):
        blocks = {frozenset((p[0], p[1])), frozenset((p[2], p[3]))}
        if blocks == {frozenset((1, 2)), frozenset((3, 4))}:
            aut_CoC.append(p)
    check(len(aut_CoC) == 8, "|Aut(C_2 o C_2)| == 8")
    # Distinct cyclic orders on (1,2,3,4): fix 1 first -> 3! = 6 cyclic orders
    cyc_orders_4 = [(1,) + p for p in permutations((2, 3, 4))]
    def act_cyc(perm, cyc):
        mapped = tuple(perm[x - 1] for x in cyc)
        i = mapped.index(1)
        return mapped[i:] + mapped[:i]
    fixed_cyc = [c for c in cyc_orders_4 if all(act_cyc(g, c) == c for g in aut_CoC)]
    check(len(fixed_cyc) == 0, "No cyclic order fixed by Aut(C_2 o C_2) -> no natural C o C -> 1 + C")

    # -------------------------------------------------------------------------
    # §6. Valuation-Graded Contact & Exact Tropical Bellman-Ford Law
    # -------------------------------------------------------------------------
    # 6a. Exact tropical contact on S1 (deg_S1 = 9) and S2 (deg_S2 = 10)
    # For S1: Y_0 = X_a + u Y_1 v, Y_1 = X_b Y_0^2 + X_c Y_1 Y_0
    # Hessian orders h_{j; a, b} = ord(d^2 H_j / (d Y_a d Y_b)(X, A)):
    #   j=0: all INF (linear)
    #   j=1: (0,0) -> ord(X_b) = 1; (1,0) and (0,1) -> ord(X_c) = 1; (1,1) -> INF
    hess_S1 = [
        [[INF, INF], [INF, INF]],
        [[1, 1], [1, INF]],
    ]
    m_S1_pred = [A_S1[0].ord(), A_S1[1].ord()]  # [1, 3]
    for k in range(1, 4):
        _, J_prev = eval_S1(deg_S1, newton_S1[k - 1])
        W_J = [[J_prev.m[i][j].ord() if J_prev.m[i][j].ord() is not None else INF for j in range(2)] for i in range(2)]
        m_S1_pred = tropical_contact_step(m_S1_pred, W_J, hess_S1)
        for s in (0, 1):
            actual = (A_S1[s] - newton_S1[k][s]).ord()
            if actual is not None:
                check(actual == m_S1_pred[s], f"S1 tropical contact exact at k={k}, sort {s}: {actual} == {m_S1_pred[s]}")

    # For S2: Y_0 = X_a + p Y_1 q, Y_1 = r Y_2 s + X_b Y_0 Y_1, Y_2 = X_c sum_{m>=2} Y_0^m
    # Hessian orders:
    #   j=0: all INF
    #   j=1: (0,1) and (1,0) -> ord(X_b) = 1
    #   j=2: (0,0) -> ord(X_c) = 1 (from X_c Y_0^2)
    hess_S2 = [
        [[INF, INF, INF], [INF, INF, INF], [INF, INF, INF]],
        [[INF, 1, INF], [1, INF, INF], [INF, INF, INF]],
        [[1, INF, INF], [INF, INF, INF], [INF, INF, INF]],
    ]
    # Exact NC S2 through deg 10 (checks k=1 -> 3, k=2 -> 7):
    m_S2_pred = [A_S2_10[i].ord() for i in range(3)]  # [1, 3, 3]
    for k in range(1, 4):
        _, J_prev = eval_S2(deg_S2, newton_S2[k - 1])
        W_J = [[J_prev.m[i][j].ord() if J_prev.m[i][j].ord() is not None else INF for j in range(3)] for i in range(3)]
        m_S2_pred = tropical_contact_step(m_S2_pred, W_J, hess_S2)
        for s in range(3):
            actual = (A_S2_10[s] - newton_S2[k][s]).ord()
            if actual is not None:
                check(actual == m_S2_pred[s], f"S2 NC tropical contact exact at k={k}, sort {s}: {actual} == {m_S2_pred[s]}")

    # Unweighted shadow of S2 through deg 20 (checks k=1 -> 3, k=2 -> 7, k=3 -> 15):
    def eval_S2_unw(deg_u: int, Y: list[NCSeries]):
        X1 = NCSeries.mono(deg_u, 1, "")
        Y0, Y1, Y2 = Y
        L0 = Y0.list_star()
        Lp0 = Y0.list_plus()
        H0 = X1 + Y1
        H1 = Y2 + X1 * Y0 * Y1
        H2 = X1 * Y0 * Lp0
        J = [[EnvSeries.zero(deg_u) for _ in range(3)] for _ in range(3)]
        J[0][1] = EnvSeries.one(deg_u)
        J[1][0] = EnvSeries.tensor(X1, Y1)
        J[1][1] = EnvSeries.left_mul(X1 * Y0)
        J[1][2] = EnvSeries.one(deg_u)
        J[2][0] = EnvSeries.left_mul(X1) * (EnvSeries.tensor(L0, L0) - EnvSeries.one(deg_u))
        return [H0, H1, H2], EnvMatrix(deg_u, J)

    deg_S2_hi = 20
    A_S2_hi = fixed_point_solve(eval_S2_unw, 3, deg_S2_hi)
    B_hi = [NCSeries.zero(deg_S2_hi) for _ in range(3)]
    m_S2_hi_pred = [A_S2_hi[i].ord() for i in range(3)]
    for k in range(1, 5):
        _, J_prev = eval_S2_unw(deg_S2_hi, B_hi)
        W_J = [[J_prev.m[i][j].ord() if J_prev.m[i][j].ord() is not None else INF for j in range(3)] for i in range(3)]
        m_S2_hi_pred = tropical_contact_step(m_S2_hi_pred, W_J, hess_S2)
        B_hi = newton_step_nc(eval_S2_unw, deg_S2_hi, B_hi)
        for s in range(3):
            actual = (A_S2_hi[s] - B_hi[s]).ord()
            if actual is not None:
                check(actual == m_S2_hi_pred[s], f"S2 shadow tropical contact exact at k={k}, sort {s}: {actual} == {m_S2_hi_pred[s]}")

    # 6b. Non-uniform valuation v(X_1)=1, v(X_2)=0 with NONZERO NILPOTENT J_{v=0}:
    #   Y_0 = X_1 + X_2 * Y_1
    #   Y_1 = X_2 * Y_0^2
    # Here x tracks v-weight (power of X_1), while letter "z" tracks X_2 (weight 0, noncommuting with "a" for X_1)!
    # Notice J_{v=0} = [[0, z], [0, 0]] is NONZERO AND NILPOTENT!
    def eval_val_nilp(deg_v: int, Y: list[NCSeries]):
        X1 = NCSeries.mono(deg_v, 1, "a")   # v-weight 1
        X2 = NCSeries.const(deg_v, "z")     # v-weight 0!
        Y0, Y1 = Y
        H0 = X1 + X2 * Y1
        H1 = X2 * Y0 * Y0
        J00 = EnvSeries.zero(deg_v)
        J01 = EnvSeries.const(deg_v, "z", "")
        J10 = EnvSeries.tensor(X2, Y0) + EnvSeries.left_mul(X2 * Y0)
        J11 = EnvSeries.zero(deg_v)
        return [H0, H1], EnvMatrix(deg_v, [[J00, J01], [J10, J11]])

    deg_v = 8
    A_val = fixed_point_solve(eval_val_nilp, 2, deg_v)
    # Check each v-weight coefficient is finite and exact:
    # Y_0 = X_1 + X_2^2 Y_0^2 -> at v=1: "a"; at v=2: "zzaa"; at v=3: "zzzzaaa" + "zzazzaa"
    check(A_val[0].c[1] == {"a": Fraction(1)}, "Val-nilp v=1 finite")
    check(A_val[0].c[2] == {"zzaa": Fraction(1)}, "Val-nilp v=2 finite")
    check(A_val[0].c[3] == {"zzzzaaa": Fraction(1), "zzazzaa": Fraction(1)}, "Val-nilp v=3 finite")
    B_v = [NCSeries.zero(deg_v), NCSeries.zero(deg_v)]
    expected_v_orders = [(2, 2), (4, 4), (8, 8)]  # exact doubling in v-weight!
    for k, (e0, e1) in enumerate(expected_v_orders, start=1):
        B_v = newton_step_nc(eval_val_nilp, deg_v, B_v)
        check((A_val[0] - B_v[0]).ord() == e0, f"Val-nilp sort 0 v-contact at k={k} is {e0}")
        check((A_val[1] - B_v[1]).ord() == e1, f"Val-nilp sort 1 v-contact at k={k} is {e1}")

    # 6c. Component-wise NON-DOUBLING counterexample:
    #   Y_0 = X_a + X_b^4 * Y_1^2
    #   Y_1 = X_a + X_c * Y_1^2
    # Check in unweighted shadow to deg 19 (exact orders 6, 10, 18) AND exact NC words to deg 11 (orders 6, 10)!
    def eval_nondouble(deg_nd: int, Y: list[NCSeries], nc: bool = True):
        Xa = NCSeries.mono(deg_nd, 1, "a" if nc else "")
        Xb4 = NCSeries.mono(deg_nd, 4, "bbbb" if nc else "")
        Xc = NCSeries.mono(deg_nd, 1, "c" if nc else "")
        Y0, Y1 = Y
        H0 = Xa + Xb4 * Y1 * Y1
        H1 = Xa + Xc * Y1 * Y1
        J00 = EnvSeries.zero(deg_nd)
        J01 = EnvSeries.tensor(Xb4, Y1) + EnvSeries.left_mul(Xb4 * Y1)
        J10 = EnvSeries.zero(deg_nd)
        J11 = EnvSeries.tensor(Xc, Y1) + EnvSeries.left_mul(Xc * Y1)
        return [H0, H1], EnvMatrix(deg_nd, [[J00, J01], [J10, J11]])

    deg_nd_nc = 11
    A_nd_nc = fixed_point_solve(lambda d, Y: eval_nondouble(d, Y, True), 2, deg_nd_nc)
    B_nd_nc = [NCSeries.zero(deg_nd_nc), NCSeries.zero(deg_nd_nc)]
    for k, (e0, e1) in enumerate([(6, 3), (10, 7)], start=1):
        B_nd_nc = newton_step_nc(lambda d, Y: eval_nondouble(d, Y, True), deg_nd_nc, B_nd_nc)
        check((A_nd_nc[0] - B_nd_nc[0]).ord() == e0, f"Non-doubling NC sort 0 at k={k} is {e0}")
        check((A_nd_nc[1] - B_nd_nc[1]).ord() == e1, f"Non-doubling NC sort 1 at k={k} is {e1}")

    deg_nd = 19
    A_nd = fixed_point_solve(lambda d, Y: eval_nondouble(d, Y, False), 2, deg_nd)
    B_nd = [NCSeries.zero(deg_nd), NCSeries.zero(deg_nd)]
    hess_nd = [
        [[INF, INF], [INF, 4]],
        [[INF, INF], [INF, 1]],
    ]
    m_nd_pred = [1, 1]
    actual_m0_seq = []
    for k in range(1, 4):
        _, J_prev = eval_nondouble(deg_nd, B_nd, False)
        W_J = [[J_prev.m[i][j].ord() if J_prev.m[i][j].ord() is not None else INF for j in range(2)] for i in range(2)]
        m_nd_pred = tropical_contact_step(m_nd_pred, W_J, hess_nd)
        B_nd = newton_step_nc(lambda d, Y: eval_nondouble(d, Y, False), deg_nd, B_nd)
        o0 = (A_nd[0] - B_nd[0]).ord()
        o1 = (A_nd[1] - B_nd[1]).ord()
        actual_m0_seq.append(o0)
        check(o0 == m_nd_pred[0] and o1 == m_nd_pred[1], f"Non-doubling tropical exact at k={k}: ({o0},{o1})")
    # At k=1: o0 = 6 (4+1+1), o1 = 3; at k=2: o0 = 8 (4+1+3? wait: d(0->1)=4+1=5 + Q_1(7)=12, Q_0=4+3+3=10 -> o0=10 < 2*6=12!!)
    # Check: o0(1)=6, o0(2)=10 < 12 = 2*6; o0(3)=18 < 20 = 2*10!!
    check(actual_m0_seq == [6, 10, 18], f"Component 0 orders are [6, 10, 18] (fails doubling 10 < 12, 18 < 20), got {actual_m0_seq}")
    check(actual_m0_seq[1] < 2 * actual_m0_seq[0], "Component-wise doubling strictly fails for sort 0")

    # 6d. Non-nilpotent valuation-0 Jacobian obstruction:
    #   Y = X_1 + X_2 * Y + X_2 * Y^2 with v(X_1)=1, v(X_2)=0
    #   J_0^{(X)} = 0 (fine in total X-size), but J_{v=0} = X_2 != 0 (NOT nilpotent!).
    #   At fixed v = 1, the number of trees of total X-size n = 1, 2, ..., 8 is 1 at EVERY n
    #   (unary chains X_2^{n-1} X_1), so the v = 1 fibre is infinite!
    # Verify via 2-variable total-size fixed point where letter "a" counts X_1 (v=1) and "z" counts X_2 (v=0):
    def eval_bad_val(deg_tot: int, Y: list[NCSeries]):
        X1 = NCSeries.mono(deg_tot, 1, "a")
        X2 = NCSeries.mono(deg_tot, 1, "z")
        Y0 = Y[0]
        return [X1 + X2 * Y0 + X2 * Y0 * Y0], EnvMatrix(deg_tot, [[EnvSeries.zero(deg_tot)]])

    A_badv = fixed_point_solve(eval_bad_val, 1, 8)[0]
    v1_count = sum(
        int(c) for n in range(1, 9) for w, c in A_badv.c[n].items() if w.count("a") == 1
    )
    check(v1_count == 8, "Non-nilpotent J_{v=0} = X_2 gives unbounded v=1 fibre (1 tree at every total size n=1..8)")
    # And EnvMatrix rejects J_{v=0} = X_2 as non-nilpotent:
    J_badv = EnvMatrix(5, [[EnvSeries.const(5, "z", "")]])
    rej2 = False
    try:
        J_badv.kleene_star()
    except ValueError:
        rej2 = True
    check(rej2, "Valuation-0 non-nilpotent Jacobian rejected")

    # -------------------------------------------------------------------------
    # §7. Boundary Cases, Linear 1-Step Termination, Monotonicity & NC Schur Star
    # -------------------------------------------------------------------------
    # 7a. Boundary B = A gives fixed point N^{nc}(A) = A
    check(newton_step_nc(eval_S1, deg_S1, A_S1) == A_S1, "Boundary B = A is fixed point for S1")
    check(newton_step_nc(eval_S2, deg_S2, A_S2_10) == A_S2_10, "Boundary B = A is fixed point for S2")

    # 7b. No leaves H(X, 0) = 0 gives A = 0 and N(0) = 0
    def eval_noleaf(deg_nl: int, Y: list[NCSeries]):
        Xc = NCSeries.mono(deg_nl, 1, "c")
        Y0, Y1 = Y
        H0 = NCSeries.const(deg_nl, "u") * Y1 * NCSeries.const(deg_nl, "v")
        H1 = Xc * Y0 * Y0
        J01 = EnvSeries.const(deg_nl, "u", "v")
        J10 = EnvSeries.tensor(Xc, Y0) + EnvSeries.left_mul(Xc * Y0)
        return [H0, H1], EnvMatrix(deg_nl, [[EnvSeries.zero(deg_nl), J01], [J10, EnvSeries.zero(deg_nl)]])

    check(
        newton_step_nc(eval_noleaf, 6, [NCSeries.zero(6), NCSeries.zero(6)]) == [NCSeries.zero(6), NCSeries.zero(6)],
        "No-leaf system has N(0) = 0 = A",
    )

    # 7c. Linear 2-sort noncommutative system with nonzero nilpotent J_0 terminates in 1 Newton step!
    #   Y_0 = X_a + u * Y_1 * v
    #   Y_1 = X_b + X_p * Y_0 * X_q
    # Notice J_0 = [[0, u tensor v^op], [0, 0]] (nilpotent), Hessian = 0!
    def eval_linear_nc(deg_l: int, Y: list[NCSeries]):
        Xa = NCSeries.mono(deg_l, 1, "a")
        Xb = NCSeries.mono(deg_l, 1, "b")
        Xp = NCSeries.mono(deg_l, 1, "p")
        Xq = NCSeries.mono(deg_l, 1, "q")
        U, V = NCSeries.const(deg_l, "u"), NCSeries.const(deg_l, "v")
        Y0, Y1 = Y
        H0 = Xa + U * Y1 * V
        H1 = Xb + Xp * Y0 * Xq
        J01 = EnvSeries.const(deg_l, "u", "v")
        J10 = EnvSeries.tensor(Xp, Xq)
        return [H0, H1], EnvMatrix(deg_l, [[EnvSeries.zero(deg_l), J01], [J10, EnvSeries.zero(deg_l)]])

    deg_l = 9
    A_lin = fixed_point_solve(eval_linear_nc, 2, deg_l)
    N1_lin = newton_step_nc(eval_linear_nc, deg_l, [NCSeries.zero(deg_l), NCSeries.zero(deg_l)])
    check(N1_lin == A_lin, "Linear NC multisort system with nilpotent J_0 solved exactly in 1 Newton step")

    # 7d. Monotonicity on labelled S1 tree sets: B subset B' => N(B) subset N(B')
    def newton_tree_class_S1(B_sets: list[set[Tree]]) -> list[set[Tree]]:
        out = [set(B_sets[0]), set(B_sets[1])]
        for s in (0, 1):
            for t in all_subtrees_S1[s]:
                if t not in B_sets[s]:
                    _steps, kind, _term = forward_spine_S1(t, B_sets)
                    if kind == "Delta":
                        out[s].add(t)
        return out

    pairs_mono = [
        ("zero", "S<=1"),
        ("S<=1", "S<=2"),
        ("S<=1", "C<=2"),
        ("S<=1", "A<=3"),
        ("C<=2", "S<=2"),
    ]
    for n1, n2 in pairs_mono:
        B1_set = hereditary_classes[n1]
        B2_set = hereditary_classes[n2]
        if all(B1_set[s].issubset(B2_set[s]) for s in (0, 1)):
            NB1 = newton_tree_class_S1(B1_set)
            NB2 = newton_tree_class_S1(B2_set)
            check(is_jointly_hereditary(NB1), f"N({n1}) is jointly hereditary")
            check(all(NB1[s].issubset(NB2[s]) for s in (0, 1)), f"Monotonicity N({n1}) subset N({n2})")

    # 7e. Exact noncommutative Schur-complement / Conway Kleene star in M_2(R tensor R^op) on S1!
    def env_scalar_star(e: EnvSeries) -> EnvSeries:
        assert not e.c[0], "Scalar star requires e(0) = 0"
        res = EnvSeries.one(e.deg)
        cur = EnvSeries.one(e.deg)
        for _ in range(1, e.deg + 1):
            cur = cur * e
            if cur.is_zero():
                break
            res = res + cur
        return res

    _, J_s1_full = eval_S1(deg_S1, A_S1)
    a_e, b_e = J_s1_full.m[0][0], J_s1_full.m[0][1]
    c_e, e_e = J_s1_full.m[1][0], J_s1_full.m[1][1]
    e_star = env_scalar_star(e_e)
    S0_star = env_scalar_star(a_e + b_e * e_star * c_e)
    schur_mat = EnvMatrix(deg_S1, [
        [S0_star, S0_star * b_e * e_star],
        [e_star * c_e * S0_star, e_star + e_star * c_e * S0_star * b_e * e_star],
    ])
    check(schur_mat == J_s1_full.kleene_star(), "Noncommutative Schur-complement Kleene star exact in M_2(R tensor R^op)")

    print(f"ALL CHECKS PASSED: {checks} checks, 0 failures.")


if __name__ == "__main__":
    main()
