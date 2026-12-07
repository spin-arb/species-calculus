"""Species as explicit structure sets with transport, from the definitions of
bll-2013 (Def. 2.1 sum, 2.9 product, 2.14 substitution, 2.22 derivative,
2.31 pointing, 2.35 Cartesian product, 2.40 functorial composition).

A species has structs(V) -> list of hashable structures on the label tuple V
and act(s, p) -> transported structure, p a dict bijection defined on V.
Optional weight(s) -> polynomial (dict exponent -> int coefficient).
Second reader's own implementation.
"""
from itertools import combinations, permutations, product as iproduct

_star = [0]


def subsets(V):
    for k in range(len(V) + 1):
        for c in combinations(V, k):
            yield c


def set_partitions(V):
    V = list(V)
    if not V:
        yield []
        return
    first, rest = V[0], V[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


ONE = {0: 1}


def pmul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, 0) + x * y
    return {k: v for k, v in out.items() if v}


def padd(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}


def ppow(a, m):
    out = ONE
    for _ in range(m):
        out = pmul(out, a)
    return out


def psi(a, m):
    """Adams operation t -> t^m (ring map on Z[t])."""
    return {k * m: v for k, v in a.items()}


class Species:
    def __init__(self, name, structs, act, weight=None):
        self.name, self.structs, self.act = name, structs, act
        self.weight = weight or (lambda s: ONE)

    def __repr__(self):
        return self.name


def img(p, S):
    return frozenset(p[x] for x in S)


# ---- basic species --------------------------------------------------------
X = Species('X', lambda V: [V[0]] if len(V) == 1 else [], lambda s, p: p[s])
E = Species('E', lambda V: [frozenset(V)], lambda s, p: img(p, s))


def Ek(k):
    return Species('E%d' % k, lambda V: [frozenset(V)] if len(V) == k else [], lambda s, p: img(p, s))


Eplus = Species('E+', lambda V: [frozenset(V)] if V else [], lambda s, p: img(p, s))
L = Species('L', lambda V: list(permutations(V)), lambda s, p: tuple(p[x] for x in s))
Lplus = Species('L+', lambda V: list(permutations(V)) if V else [], lambda s, p: tuple(p[x] for x in s))


def _cycles(V):
    if not V:
        return []
    V = list(V)
    out = []
    for rest in permutations(V[1:]):
        seq = [V[0]] + list(rest)
        out.append(frozenset((seq[i], seq[(i + 1) % len(seq)]) for i in range(len(seq))))
    return out


C = Species('C', _cycles, lambda s, p: frozenset((p[a], p[b]) for a, b in s))
Pset = Species('P', lambda V: [frozenset(c) for c in subsets(V)], lambda s, p: img(p, s))
Graphs = Species('Gra', lambda V: [frozenset(frozenset(e) for e in es)
                                    for es in subsets(list(combinations(V, 2)))],
                 lambda s, p: frozenset(img(p, e) for e in s))
Par = Species('Par', lambda V: [frozenset(frozenset(b) for b in q) for q in set_partitions(V)],
              lambda s, p: frozenset(img(p, b) for b in s))
Perm = Species('S', lambda V: [frozenset(zip(V, q)) for q in permutations(V)],
               lambda s, p: frozenset((p[a], p[b]) for a, b in s))
Zero = Species('0', lambda V: [], lambda s, p: s)


def restrict_degrees(F, degs):
    return Species('%s|%s' % (F.name, sorted(degs)), lambda V: F.structs(V) if len(V) in degs else [],
                   F.act, F.weight)


def coset_species(n, H, name):
    """X^n/H: cosets fH of bijections f: [n] -> V, H a set of perm tuples of range(n)."""
    H = list(H)

    def structs(V):
        if len(V) != n:
            return []
        seen, out = set(), []
        for f in permutations(V):
            c = frozenset(tuple(f[h[i]] for i in range(n)) for h in H)
            if c not in seen:
                seen.add(c)
                out.append(c)
        return out
    return Species(name, structs, lambda s, p: frozenset(tuple(p[x] for x in f) for f in s))


# ---- operations, from their definitions ------------------------------------
def Sum(F, G):
    return Species('(%s+%s)' % (F, G),
                   lambda V: [(0, f) for f in F.structs(V)] + [(1, g) for g in G.structs(V)],
                   lambda s, p: (s[0], (F if s[0] == 0 else G).act(s[1], p)),
                   lambda s: (F if s[0] == 0 else G).weight(s[1]))


def Times(F, G):  # Cartesian product, Def. 2.35
    return Species('(%sx%s)' % (F, G),
                   lambda V: [(f, g) for f in F.structs(V) for g in G.structs(V)],
                   lambda s, p: (F.act(s[0], p), G.act(s[1], p)),
                   lambda s: pmul(F.weight(s[0]), G.weight(s[1])))


def Prod(F, G):  # Def. 2.9
    def structs(V):
        out = []
        for U in subsets(V):
            W = tuple(x for x in V if x not in U)
            for f in F.structs(U):
                for g in G.structs(W):
                    out.append((frozenset(U), f, g))
        return out
    return Species('(%s.%s)' % (F, G), structs,
                   lambda s, p: (img(p, s[0]), F.act(s[1], p), G.act(s[2], p)),
                   lambda s: pmul(F.weight(s[1]), G.weight(s[2])))


def Deriv(F):  # Def. 2.22
    _star[0] += 1
    star = ('*', _star[0])

    def act(s, p):
        q = dict(p)
        q[star] = star
        return F.act(s, q)
    return Species("%s'" % F, lambda V: F.structs(tuple(V) + (star,)), act, F.weight)


def Point(F):  # Def. 2.31
    return Species('%s*' % F, lambda V: [(f, u) for f in F.structs(V) for u in V],
                   lambda s, p: (F.act(s[0], p), p[s[1]]), lambda s: F.weight(s[0]))


def Subst(F, G):  # Def. 2.14, G[empty] = empty assumed
    assert not G.structs(())

    def structs(V):
        out = []
        for q in set_partitions(V):
            blocks = [frozenset(b) for b in q]
            for f in F.structs(tuple(blocks)):
                for gs in iproduct(*[G.structs(tuple(b)) for b in q]):
                    out.append((frozenset(blocks), f, frozenset(zip(blocks, gs))))
        return out

    def act(s, p):
        bp = {B: img(p, B) for B in s[0]}
        return (frozenset(bp.values()), F.act(s[1], bp), frozenset((bp[B], G.act(g, p)) for B, g in s[2]))

    def weight(s):
        w = F.weight(s[1])
        for B, g in s[2]:
            w = pmul(w, G.weight(g))
        return w
    return Species('%s(%s)' % (F, G), structs, act, weight)


def Func(F, G):  # Def. 2.40
    def structs(V):
        return F.structs(tuple(G.structs(V)))

    def act(s, p):
        q = {g: G.act(g, p) for g in G.structs(tuple(p.keys()))}
        return F.act(s, q)
    return Species('%s[]%s' % (F, G), structs, act, F.weight)


# ---- marks -----------------------------------------------------------------
def fixed(F, V, K):
    """F-structures on V fixed by every element of K (a list of dict perms)."""
    return [s for s in F.structs(V) if all(F.act(s, k) == s for k in K)]


def mark(F, V, K):
    return len(fixed(F, V, K))


def wmark(F, V, K):
    out = {}
    for s in fixed(F, V, K):
        out = padd(out, F.weight(s))
    return out


def powersum(F, V, K, m):
    out = {}
    for s in fixed(F, V, K):
        out = padd(out, ppow(F.weight(s), m))
    return out
