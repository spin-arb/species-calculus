"""Algorithmic descriptions of species (bll-2013 §1.1.4, pp. 11-12), realised.

For species expressions over 1, X, E, E_k, L, C, S with +, ., o (G[0] empty),
derivative, pointing, cartesian product and guarded recursion, this module gives

  count(n)            |F[n]|, from the operations' counting rules;
  enum(U)             F[U], written directly from the definitions (the oracle);
  transport(s, sig)   F[sig](s) for a bijection sig given as a dict;
  unrank(lab, r)      the r-th structure on the ordered label tuple lab;
  rank(lab, s)        its inverse;
  types(n)            one representative per isomorphism type on [n], with
                      generators and order of its automorphism group, computed
                      from types and automorphism groups of the operands only.

Standard library only.  Permutations of [n] are tuples p with p[i] the image of i.
"""
from math import comb, factorial
from itertools import permutations, combinations, product as iproduct
from collections import Counter

MUT = set()          # names of deliberately wrong rules switched on by the witness

def lk(x):
    """A total order on labels of any kind (ints, nested tuples, sentinels)."""
    return (0, x) if isinstance(x, int) else (1, repr(x))

def srt(xs):
    return tuple(sorted(xs, key=lk))

# ------------------------------------------------------------------ permutations
def compose(p, q):            # (p o q)(i) = p[q[i]]
    return tuple(p[i] for i in q)

def inverse(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)

def closure(gens, n):
    e = tuple(range(n))
    seen, frontier = {e}, [e]
    while frontier:
        nxt = []
        for g in frontier:
            for s in gens:
                h = compose(s, g)
                if h not in seen:
                    seen.add(h)
                    nxt.append(h)
        frontier = nxt
    return seen

def schreier_stabiliser(x, gens, act, ident):
    """Orbit of x and Schreier generators of Stab(x) (Schreier's lemma)."""
    u = {x: ident}
    order = [x]
    for y in order:
        for s in gens:
            z = act(s, y)
            if z not in u:
                u[z] = compose(s, u[y])
                order.append(z)
    stab = set()
    for y in order:
        for s in gens:
            z = act(s, y)
            h = compose(inverse(u[z]), compose(s, u[y]))
            if h != ident:
                stab.add(h)
    return order, sorted(stab)

# ------------------------------------------------------------------ ranking helpers
def comb_unrank(m, k, r):
    """r-th k-subset of range(m) in lexicographic order."""
    out, start = [], 0
    for i in range(k):
        for c in range(start, m):
            cnt = comb(m - c - 1, k - i - 1)
            if r < cnt:
                out.append(c)
                start = c + 1
                break
            r -= cnt
    return out

def comb_rank(m, idx):
    r, start, k = 0, 0, len(idx)
    for i, c in enumerate(idx):
        for d in range(start, c):
            r += comb(m - d - 1, k - i - 1)
        start = c + 1
    return r

def perm_unrank(m, r):
    """r-th permutation of range(m) (Lehmer code, lexicographic)."""
    items, out = list(range(m)), []
    for i in range(m, 0, -1):
        f = factorial(i - 1)
        out.append(items.pop(r // f))
        r %= f
    return out

def perm_rank(seq):
    items, r = sorted(seq), 0
    for i, x in enumerate(seq):
        j = items.index(x)
        r += j * factorial(len(seq) - i - 1)
        items.pop(j)
    return r

def set_partitions(U):
    U = list(U)
    if not U:
        yield []
        return
    first, rest = U[0], U[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]

class Type:
    __slots__ = ("rep", "gens", "order", "n")
    def __init__(self, rep, gens, order, n):
        self.rep, self.gens, self.order, self.n = rep, gens, order, n

def shift_perm(p, a, n):
    """p on [len(p)] acting on a..a+len(p)-1 inside [n]."""
    q = list(range(n))
    for i, j in enumerate(p):
        q[a + i] = a + j
    return tuple(q)

def young_gens(c, k):
    """Generators of the stabiliser in S_k of a sorted colouring c (Young subgroup)."""
    gens = []
    for i in range(k - 1):
        if c[i] == c[i + 1]:
            g = list(range(k)); g[i], g[i + 1] = i + 1, i
            gens.append(tuple(g))
    return gens

# ------------------------------------------------------------------ species
class Species:
    def __init__(self):
        self._count, self._types = {}, {}
    def __add__(self, o): return Sum(self, o)
    def __mul__(self, o): return Prod(self, o)
    def __call__(self, g): return Comp(self, g)
    def count(self, n):
        if n not in self._count:
            self._count[n] = None
            self._count[n] = self._cnt(n)
        if self._count[n] is None:
            raise RecursionError("unguarded recursion in count")
        return self._count[n]
    def types(self, n):
        if n not in self._types:
            self._types[n] = None
            self._types[n] = self._typ(n)
        if self._types[n] is None:
            raise RecursionError("unguarded recursion in types")
        return self._types[n]
    def relabel(self, s, m):
        return self.transport(s, m)

class One(Species):
    def _cnt(self, n): return 1 if n == 0 else 0
    def enum(self, U): return [("1",)] if not U else []
    def support(self, s): return frozenset()
    def transport(self, s, sig): return s
    def unrank(self, lab, r): assert not lab and r == 0; return ("1",)
    def rank(self, lab, s): return 0
    def _typ(self, n): return [Type(("1",), [], 1, 0)] if n == 0 else []

class Xs(Species):
    def _cnt(self, n): return 1 if n == 1 else 0
    def enum(self, U): return [("X", U[0])] if len(U) == 1 else []
    def support(self, s): return frozenset([s[1]])
    def transport(self, s, sig): return ("X", sig[s[1]])
    def unrank(self, lab, r): return ("X", lab[0])
    def rank(self, lab, s): return 0
    def _typ(self, n): return [Type(("X", 0), [], 1, 1)] if n == 1 else []

def sym_gens(n):
    if n < 2: return []
    t = list(range(n)); t[0], t[1] = 1, 0
    c = tuple(list(range(1, n)) + [0])
    return [tuple(t), c] if n > 2 else [tuple(t)]

class Ek(Species):
    """Sets; k = None for E (all sizes)."""
    def __init__(self, k=None):
        super().__init__(); self.k = k
    def ok(self, n): return self.k is None or n == self.k
    def _cnt(self, n): return 1 if self.ok(n) else 0
    def enum(self, U): return [("E", srt(U))] if self.ok(len(U)) else []
    def support(self, s): return frozenset(s[1])
    def transport(self, s, sig): return ("E", srt(sig[x] for x in s[1]))
    def unrank(self, lab, r): return ("E", srt(lab))
    def rank(self, lab, s): return 0
    def _typ(self, n):
        return [Type(("E", tuple(range(n))), sym_gens(n), factorial(n), n)] if self.ok(n) else []

class Ls(Species):
    def _cnt(self, n): return factorial(n)
    def enum(self, U): return [("L", p) for p in permutations(U)]
    def support(self, s): return frozenset(s[1])
    def transport(self, s, sig): return ("L", tuple(sig[x] for x in s[1]))
    def unrank(self, lab, r): return ("L", tuple(lab[i] for i in perm_unrank(len(lab), r)))
    def rank(self, lab, s): return perm_rank([lab.index(x) for x in s[1]])
    def _typ(self, n): return [Type(("L", tuple(range(n))), [], 1, n)]

def cyc_norm(seq):
    if not seq: return seq
    i = min(range(len(seq)), key=lambda j: lk(seq[j]))
    return tuple(seq[i:]) + tuple(seq[:i])

class Cs(Species):
    def _cnt(self, n): return factorial(n - 1) if n >= 1 else 0
    def enum(self, U):
        if not U: return []
        U = srt(U)
        return [("C", (U[0],) + p) for p in permutations(U[1:])]
    def support(self, s): return frozenset(s[1])
    def transport(self, s, sig): return ("C", cyc_norm(tuple(sig[x] for x in s[1])))
    def unrank(self, lab, r):
        rest = lab[1:]
        return ("C", cyc_norm((lab[0],) + tuple(rest[i] for i in perm_unrank(len(rest), r))))
    def rank(self, lab, s):
        seq = list(s[1]); i = seq.index(lab[0]); seq = seq[i:] + seq[:i]
        return perm_rank([lab.index(x) for x in seq[1:]])
    def _typ(self, n):
        if n < 1: return []
        rot = tuple(list(range(1, n)) + [0])
        return [Type(("C", tuple(range(n))), [rot] if n > 1 else [], n, n)]

def partitions(n, m=None):
    if m is None: m = n
    if n == 0: yield []; return
    for k in range(min(n, m), 0, -1):
        for p in partitions(n - k, k):
            yield [k] + p

class Ss(Species):
    def _cnt(self, n): return factorial(n)
    def enum(self, U):
        U = srt(U)
        return [("S", tuple(zip(U, p))) for p in permutations(U)]
    def support(self, s): return frozenset(a for a, _ in s[1])
    def transport(self, s, sig): return ("S", tuple(sorted(((sig[a], sig[b]) for a, b in s[1]), key=lambda ab: lk(ab[0]))))
    def unrank(self, lab, r):
        pi = perm_unrank(len(lab), r)
        return ("S", tuple(sorted(((lab[i], lab[pi[i]]) for i in range(len(lab))), key=lambda ab: lk(ab[0]))))
    def rank(self, lab, s):
        d = dict(s[1])
        return perm_rank([lab.index(d[x]) for x in lab])
    def _typ(self, n):
        out = []
        for lam in partitions(n):
            pairs, gens, off, order = [], [], 0, 1
            starts = []
            for L in lam:
                starts.append(off)
                for i in range(L):
                    pairs.append((off + i, off + (i + 1) % L))
                if L > 1:
                    gens.append(shift_perm(tuple(list(range(1, L)) + [0]), off, n))
                off += L
            for j in range(len(lam) - 1):
                if lam[j] == lam[j + 1] and "S-no-swap" not in MUT:
                    g, a, b = list(range(n)), starts[j], starts[j + 1]
                    for i in range(lam[j]):
                        g[a + i], g[b + i] = b + i, a + i
                    gens.append(tuple(g))
            for L, m in Counter(lam).items():
                order *= L ** m * factorial(m)
            out.append(Type(("S", tuple(sorted(pairs))), gens, order, n))
        return out

class Sum(Species):
    def __init__(self, F, G): super().__init__(); self.F, self.G = F, G
    def _cnt(self, n): return self.F.count(n) + self.G.count(n)
    def enum(self, U): return [("+", 0, s) for s in self.F.enum(U)] + [("+", 1, s) for s in self.G.enum(U)]
    def part(self, i): return self.F if i == 0 else self.G
    def support(self, s): return self.part(s[1]).support(s[2])
    def transport(self, s, sig): return ("+", s[1], self.part(s[1]).transport(s[2], sig))
    def unrank(self, lab, r):
        f = self.F.count(len(lab))
        return ("+", 0, self.F.unrank(lab, r)) if r < f else ("+", 1, self.G.unrank(lab, r - f))
    def rank(self, lab, s):
        return self.F.rank(lab, s[2]) if s[1] == 0 else self.F.count(len(lab)) + self.G.rank(lab, s[2])
    def _typ(self, n):
        return [Type(("+", 0, t.rep), t.gens, t.order, n) for t in self.F.types(n)] + \
               [Type(("+", 1, t.rep), t.gens, t.order, n) for t in self.G.types(n)]

class Prod(Species):
    def __init__(self, F, G): super().__init__(); self.F, self.G = F, G
    def _cnt(self, n):
        tot = 0
        for k in range(n + 1):
            f = self.F.count(k)
            if f: tot += comb(n, k) * f * self.G.count(n - k)
        return tot
    def enum(self, U):
        out = []
        for k in range(len(U) + 1):
            for U1 in combinations(U, k):
                U2 = tuple(x for x in U if x not in U1)
                out += [(".", f, g) for f in self.F.enum(U1) for g in self.G.enum(U2)]
        return out
    def support(self, s): return self.F.support(s[1]) | self.G.support(s[2])
    def transport(self, s, sig): return (".", self.F.transport(s[1], sig), self.G.transport(s[2], sig))
    def unrank(self, lab, r):
        n = len(lab)
        for k in range(n + 1):
            f = self.F.count(k)
            if not f: continue
            g = self.G.count(n - k)
            blk = comb(n, k) * f * g
            if r < blk:
                ci, rest = divmod(r, f * g)
                rf, rg = divmod(rest, g)
                idx = comb_unrank(n, k, ci)
                U1 = tuple(lab[i] for i in idx)
                U2 = tuple(x for x in lab if x not in U1)
                return (".", self.F.unrank(U1, rf), self.G.unrank(U2, rg))
            r -= blk
        raise IndexError
    def rank(self, lab, s):
        n = len(lab)
        sup = self.F.support(s[1])
        idx = sorted(lab.index(x) for x in sup)
        k = len(idx)
        base = 0
        for j in range(k):
            f = self.F.count(j)
            if f: base += comb(n, j) * f * self.G.count(n - j)
        f, g = self.F.count(k), self.G.count(n - k)
        U1 = tuple(lab[i] for i in idx)
        U2 = tuple(x for x in lab if x not in U1)
        return base + (comb_rank(n, idx) * f + self.F.rank(U1, s[1])) * g + self.G.rank(U2, s[2])
    def _typ(self, n):
        out = []
        for k in range(n + 1):
            TF = self.F.types(k)
            if not TF: continue
            for tg in self.G.types(n - k):
                for tf in TF:
                    rep = (".", tf.rep, self.G.relabel(tg.rep, {i: i + k for i in range(n - k)}))
                    gens = [shift_perm(g, 0, n) for g in tf.gens] + [shift_perm(g, k, n) for g in tg.gens]
                    order = tf.order + tg.order if "prod-aut-sum" in MUT else tf.order * tg.order
                    out.append(Type(rep, gens, order, n))
        return out

class Comp(Species):
    """F o G, G[empty] = empty.  An F o G-structure is ('o', f) where f is an
    F-structure whose labels are the G-structures on the blocks."""
    def __init__(self, F, G): super().__init__(); self.F, self.G = F, G; self._asm = {}
    def asm(self, n, k):
        """Number of sets of k G-structures on disjoint nonempty blocks covering [n]."""
        if (n, k) not in self._asm:
            if k == 0: v = 1 if n == 0 else 0
            else:
                v = 0
                for j in range(1, n - k + 2):
                    g = self.G.count(j)
                    if g: v += comb(n - 1, j - 1) * g * self.asm(n - j, k - 1)
            self._asm[(n, k)] = v
        return self._asm[(n, k)]
    def _cnt(self, n):
        return sum(self.F.count(k) * self.asm(n, k) for k in range(n + 1) if self.F.count(k))
    def enum(self, U):
        out = []
        for pi in set_partitions(list(U)):
            if not self.F.count(len(pi)): continue     # F[pi] empty: no structures
            for gs in iproduct(*[self.G.enum(tuple(B)) for B in pi]):
                out += [("o", f) for f in self.F.enum(srt(gs))]
        return out
    def support(self, s):
        r = frozenset()
        for g in self.F.support(s[1]): r |= self.G.support(g)
        return r
    def transport(self, s, sig):
        m = {g: self.G.transport(g, sig) for g in self.F.support(s[1])}
        return ("o", self.F.transport(s[1], m))
    def unrank_asm(self, lab, k, r):
        n = len(lab)
        if k == 0: return []
        for j in range(1, n - k + 2):
            g = self.G.count(j)
            if not g: continue
            a = self.asm(n - j, k - 1)
            blk = comb(n - 1, j - 1) * g * a
            if r < blk:
                ci, rest = divmod(r, g * a)
                rg, ra = divmod(rest, a)
                idx = [0] + [1 + i for i in comb_unrank(n - 1, j - 1, ci)]
                if "asm-anchor-last" in MUT: idx = [n - 1] + comb_unrank(n - 1, j - 1, ci)
                B = tuple(lab[i] for i in idx)
                R = tuple(x for x in lab if x not in B)
                return [self.G.unrank(B, rg)] + self.unrank_asm(R, k - 1, ra)
            r -= blk
        raise IndexError
    def rank_asm(self, lab, blocks):
        n, k = len(lab), len(blocks)
        if k == 0: return 0
        g0 = blocks[0]
        sup = self.G.support(g0)
        j = len(sup)
        base = 0
        for jj in range(1, j):
            g = self.G.count(jj)
            if g: base += comb(n - 1, jj - 1) * g * self.asm(n - jj, k - 1)
        idx = sorted(lab.index(x) for x in sup)
        B = tuple(lab[i] for i in idx)
        R = tuple(x for x in lab if x not in B)
        g, a = self.G.count(j), self.asm(n - j, k - 1)
        ci = comb_rank(n - 1, [i - 1 for i in idx[1:]])
        return base + (ci * g + self.G.rank(B, g0)) * a + self.rank_asm(R, blocks[1:])
    def unrank(self, lab, r):
        n = len(lab)
        for k in range(n + 1):
            f = self.F.count(k)
            if not f: continue
            blk = f * self.asm(n, k)
            if r < blk:
                ra, rf = divmod(r, f)
                blocks = self.unrank_asm(lab, k, ra)
                return ("o", self.F.unrank(tuple(blocks), rf))
            r -= blk
        raise IndexError
    def rank(self, lab, s):
        n = len(lab)
        gs = list(self.F.support(s[1]))
        pos = {g: min(lab.index(x) for x in self.G.support(g)) for g in gs}
        blocks = sorted(gs, key=lambda g: pos[g])
        k = len(blocks)
        base = sum(self.F.count(j) * self.asm(n, j) for j in range(k) if self.F.count(j))
        f = self.F.count(k)
        return base + self.rank_asm(lab, blocks) * f + self.F.rank(tuple(blocks), s[1])
    def _typ(self, n):
        if n == 0:
            return [Type(("o", t.rep), [], 1, 0) for t in self.F.types(0)]
        out = []
        for k in range(1, n + 1):
            TF = self.F.types(k)
            if not TF: continue
            TG = {j: self.G.types(j) for j in range(1, n - k + 2)}
            colours = [(j, i) for j in TG for i in range(len(TG[j]))]
            for tf in TF:
                full = tf.order == factorial(k) and "comp-no-young" not in MUT
                for c, stab_gens, stab_order in self._colourings(n, k, TG, colours, tf, full):
                    out.append(self._build(n, k, tf, c, TG, stab_gens, stab_order))
        return out
    def _colourings(self, n, k, TG, colours, tf, full):
        if full:
            # Aut(t) = S_k: orbits of colourings are multisets; the sorted
            # colouring is the representative, stabiliser the Young subgroup.
            def rec(rem, slots, mn):
                if slots == 0:
                    if rem == 0: yield []
                    return
                for c in colours:
                    if c < mn or c[0] > rem - (slots - 1): continue
                    for rest in rec(rem - c[0], slots - 1, c):
                        yield [c] + rest
            for c in rec(n, k, (0, 0)):
                st = 1
                for m in Counter(c).values(): st *= factorial(m)
                yield tuple(c), young_gens(c, k), st
            return
        def rec(rem, slots):
            if slots == 0:
                if rem == 0: yield ()
                return
            for c in colours:
                if c[0] <= rem - (slots - 1):
                    for rest in rec(rem - c[0], slots - 1):
                        yield (c,) + rest
        seen = set()
        for c in rec(n, k):
            if c in seen: continue
            orb, sg = schreier_stabiliser(c, tf.gens, _act_col, tuple(range(k)))
            seen.update(orb)
            if "comp-no-orbits" in MUT:
                for d in orb:
                    yield d, [], tf.order
                continue
            rep = min(orb)
            if rep != c:
                orb, sg = schreier_stabiliser(rep, tf.gens, _act_col, tuple(range(k)))
            yield rep, sg, tf.order // len(orb)
    def _build(self, n, k, tf, c, TG, stab_gens, stab_order):
        offs, off = [], 0
        for (j, i) in c:
            offs.append(off); off += j
        gam = [self.G.relabel(TG[j][i].rep, {p: offs[b] + p for p in range(j)}) for b, (j, i) in enumerate(c)]
        f = self.F.relabel(tf.rep, {b: gam[b] for b in range(k)})
        gens = []
        for a in stab_gens:
            g = list(range(n))
            for b in range(k):
                for p in range(c[b][0]):
                    g[offs[b] + p] = offs[a[b]] + p
            gens.append(tuple(g))
        order = stab_order
        for b, (j, i) in enumerate(c):
            t = TG[j][i]
            gens += [shift_perm(h, offs[b], n) for h in t.gens]
            order *= t.order
        return Type(("o", f), gens, order, n)

def _act_col(a, col):
    """(a.c)(a(i)) = c(i)."""
    out = [None] * len(col)
    for i, x in enumerate(col):
        out[a[i]] = x
    return tuple(out)

class Star:
    __slots__ = ("k",)
    def __init__(self, k): self.k = k
    def __repr__(self): return f"*{self.k}"
    def __eq__(self, o): return isinstance(o, Star) and o.k == self.k
    def __hash__(self): return hash(("*", self.k))

_stars = [0]
class Der(Species):
    def __init__(self, F):
        super().__init__(); self.F = F; _stars[0] += 1; self.star = Star(_stars[0])
    def _cnt(self, n): return self.F.count(n + 1)
    def enum(self, U): return [("d", s) for s in self.F.enum(tuple(U) + (self.star,))]
    def support(self, s): return self.F.support(s[1]) - {self.star}
    def transport(self, s, sig):
        m = dict(sig); m[self.star] = self.star
        return ("d", self.F.transport(s[1], m))
    def unrank(self, lab, r): return ("d", self.F.unrank(tuple(lab) + (self.star,), r))
    def rank(self, lab, s): return self.F.rank(tuple(lab) + (self.star,), s[1])
    def _typ(self, n):
        out = []
        for t in self.F.types(n + 1):
            for v, orb, sg in _point_orbits(t, n + 1):
                m = {}
                others = [x for x in range(n + 1) if x != v]
                for i, x in enumerate(others): m[x] = i
                m[v] = self.star
                rep = ("d", self.F.relabel(t.rep, m))
                gens = [tuple(m[g[x]] for x in others) for g in sg]
                order = t.order if "der-no-orbits" in MUT else t.order // len(orb)
                out.append(Type(rep, gens, order, n))
                if "der-no-orbits" in MUT: break
        return out

def _point_orbits(t, n):
    seen = set()
    for v in range(n):
        if v in seen: continue
        orb, sg = schreier_stabiliser(v, t.gens, lambda a, x: a[x], tuple(range(n)))
        seen.update(orb)
        yield v, orb, sg

class Point(Species):
    def __init__(self, F): super().__init__(); self.F = F
    def _cnt(self, n): return n * self.F.count(n)
    def enum(self, U): return [("p", s, v) for s in self.F.enum(U) for v in U]
    def support(self, s): return self.F.support(s[1])
    def transport(self, s, sig): return ("p", self.F.transport(s[1], sig), sig[s[2]])
    def unrank(self, lab, r):
        q, i = divmod(r, len(lab))
        return ("p", self.F.unrank(lab, q), lab[i])
    def rank(self, lab, s): return self.F.rank(lab, s[1]) * len(lab) + lab.index(s[2])
    def _typ(self, n):
        out = []
        for t in self.F.types(n):
            for v, orb, sg in _point_orbits(t, n):
                out.append(Type(("p", t.rep, v), sg, t.order // len(orb), n))
        return out

class Cart(Species):
    def __init__(self, F, G): super().__init__(); self.F, self.G = F, G
    def _cnt(self, n): return self.F.count(n) * self.G.count(n)
    def enum(self, U): return [("x", f, g) for f in self.F.enum(U) for g in self.G.enum(U)]
    def support(self, s): return self.F.support(s[1])
    def transport(self, s, sig): return ("x", self.F.transport(s[1], sig), self.G.transport(s[2], sig))
    def unrank(self, lab, r):
        q, i = divmod(r, self.G.count(len(lab)))
        return ("x", self.F.unrank(lab, q), self.G.unrank(lab, i))
    def rank(self, lab, s): return self.F.rank(lab, s[1]) * self.G.count(len(lab)) + self.G.rank(lab, s[2])
    def _typ(self, n):
        out = []
        perms = list(permutations(range(n)))
        for tf in self.F.types(n):
            A1 = closure(tf.gens, n)
            for tg in self.G.types(n):
                A2 = closure(tg.gens, n)
                seen = set()
                for s in perms:
                    if s in seen: continue
                    dc = {compose(compose(a, s), b) for a in A1 for b in A2}
                    seen |= dc
                    sA2 = {compose(compose(s, b), inverse(s)) for b in A2}
                    aut = sorted(A1 & sA2)
                    rep = ("x", tf.rep, self.G.relabel(tg.rep, {i: s[i] for i in range(n)}))
                    out.append(Type(rep, aut, len(aut), n))
                    if "cart-one-coset" in MUT: break
        return out

class Rec(Species):
    """Guarded recursive species: body(self) must only call self on smaller sets."""
    def __init__(self, name):
        super().__init__(); self.name = name; self.body = None
    def define(self, body): self.body = body; return self
    def _cnt(self, n): return self.body.count(n)
    def enum(self, U): return self.body.enum(U)
    def support(self, s): return self.body.support(s)
    def transport(self, s, sig): return self.body.transport(s, sig)
    def unrank(self, lab, r): return self.body.unrank(lab, r)
    def rank(self, lab, s): return self.body.rank(lab, s)
    def _typ(self, n): return self.body.types(n)

# convenient atoms
ONE, X, E, L, C, S = One(), Xs(), Ek(), Ls(), Cs(), Ss()
def E_(k): return Ek(k)

def rooted_trees():
    A = Rec("A"); return A.define(X * E(A))
def plane_trees():
    A = Rec("A_L"); return A.define(X * L(A))
def parenthesizations():
    P = Rec("P"); return P.define(X + E_(2)(P))
