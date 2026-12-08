"""Burnside-level (mark) engine for species substitution and its Lie algebra.

Pure Python, fractions only.  A virtual Q-species is a dict {n: [marks]}: for
each degree n, its marks |F[n]^K| at the subgroup-class representatives K of
S_n (list index = class id).  Over Q the mark map is an isomorphism, so any
mark vector is a virtual Q-species and equality of marks is equality of
species (bll-2013 Definition 1.3, p. 9; species of one degree are S_n-sets).

Substitution F∘G (G[empty] = empty) at a group K <= S_n is a sum over the
K-invariant partitions pi of [n]: the mark of F at the group induced by K on
the blocks, times, for each K-orbit of blocks, the mark of G at the stabiliser
of one block restricted to that block.

delta_W(F) = d/dt F∘(X + tW) at t = 0 keeps the partitions whose non-singleton
blocks form exactly one K-orbit (each orbit of non-singleton blocks carries one
factor t; singleton blocks carry the mark 1 of X).
"""
import itertools
from fractions import Fraction as Fr
from math import factorial

def compose(p, q): return tuple(p[i] for i in q)          # (p∘q)(i) = p[q[i]]
def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)

def closure(gens, n):
    e = tuple(range(n)); G = {e}; fr = [e]
    gens = [g for g in gens if g != e]
    while fr:
        x = fr.pop()
        for g in gens:
            y = compose(g, x)
            if y not in G: G.add(y); fr.append(y)
    return frozenset(G)

def cycle_type(p):
    seen = set(); lam = []
    for i in range(len(p)):
        if i in seen: continue
        j = i; c = 0
        while j not in seen: seen.add(j); j = p[j]; c += 1
        lam.append(c)
    return tuple(sorted(lam, reverse=True))

def orbits(G, n):
    seen = set(); out = []
    for i in range(n):
        if i in seen: continue
        o = {g[i] for g in G}; seen |= o; out.append(len(o))
    return tuple(sorted(out))

def invariant(G, n):
    ct = {}
    for g in G:
        t = cycle_type(g); ct[t] = ct.get(t, 0) + 1
    return (len(G), orbits(G, n), tuple(sorted(ct.items())))

class Sym:
    """Subgroup classes of S_n for n <= nmax; classification by a dictionary of
    all conjugates (S_7 has 11300 subgroups in 96 classes)."""
    def __init__(self, nmax):
        self.nmax = nmax
        self.perms = {n: list(itertools.permutations(range(n))) for n in range(nmax + 1)}
        self.reps = {}       # n -> list of (frozenset group, gens)
        self.cls = {}        # n -> {frozenset subgroup: class id}
        for n in range(nmax + 1):
            self._classes(n)

    def classify(self, n, G):
        return self.cls[n][G]

    def _conjugates(self, n, H):
        seen = set(); out = set()
        for g in self.perms[n]:
            if g in seen: continue
            for h in H: seen.add(compose(g, h))       # coset gH
            gi = inverse(g)
            out.add(frozenset(compose(compose(g, h), gi) for h in H))
        return out

    def _classes(self, n):
        self.reps[n] = []; self.cls[n] = {}
        def add(G, gens):
            if G in self.cls[n]: return
            cid = len(self.reps[n]); self.reps[n].append((G, gens))
            for C in self._conjugates(n, G): self.cls[n][C] = cid
        cyc = {}
        for g in self.perms[n]:
            C = closure([g], n)
            if C not in cyc: cyc[C] = g
        add(closure([], n), [])
        i = 0
        while i < len(self.reps[n]):
            H, gens = self.reps[n][i]
            hg = gens
            NH = [g for g in self.perms[n]
                  if all(compose(compose(g, x), inverse(g)) in H for x in hg)]
            done = set()
            for C, g in cyc.items():
                if C in done or C <= H: continue
                for a in NH:
                    ai = inverse(a)
                    done.add(frozenset(compose(compose(a, x), ai) for x in C))
                J = closure(gens + [g], n)
                add(J, gens + [g])
            i += 1

    def ncls(self, n): return len(self.reps[n])

def setparts(s):
    s = list(s)
    if not s: yield []; return
    first, rest = s[0], s[1:]
    for p in setparts(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p

def relabel(group, pts):
    pts = sorted(pts); idx = {u: i for i, u in enumerate(pts)}
    return frozenset(tuple(idx[g[u]] for u in pts) for g in group)

class Marks:
    """Precomputed invariant-partition data for every class rep K of S_n."""
    def __init__(self, S):
        self.S = S
        self.data = {}   # n -> list over K of list of (b, imgcls, [(size, stabcls, orbitlen)])
        for n in range(1, S.nmax + 1):
            parts = [[frozenset(b) for b in p] for p in setparts(range(n))]
            self.data[n] = []
            for K, _ in S.reps[n]:
                lst = []
                for pi in parts:
                    bset = set(pi)
                    if any(frozenset(q[x] for x in b) not in bset for q in K for b in pi): continue
                    bi = {blk: i for i, blk in enumerate(pi)}
                    Kbar = frozenset(tuple(bi[frozenset(q[x] for x in blk)] for blk in pi) for q in K)
                    img = S.classify(len(pi), Kbar)
                    seen = set(); orbs = []
                    for blk in pi:
                        if blk in seen: continue
                        orb = {frozenset(q[x] for x in blk) for q in K}
                        seen |= orb
                        st = frozenset(q for q in K if frozenset(q[x] for x in blk) == blk)
                        orbs.append((len(blk), S.classify(len(blk), relabel(st, blk)), len(orb)))
                    lst.append((len(pi), img, orbs))
                self.data[n].append(lst)

    # ---- species constructors
    def mol(self, n, gens):
        """marks of X^n/H, H = <gens>: |{g : g^-1 K g <= H}| / |H|."""
        S = self.S; H = closure([tuple(g) for g in gens], n); out = []
        for K, kg in S.reps[n]:
            kg = kg or []
            c = 0
            for g in S.perms[n]:
                gi = inverse(g)
                if all(compose(compose(gi, x), g) in H for x in kg): c += 1
            out.append(Fr(c, len(H)))
        return out

    def X(self): return {1: [Fr(1)]}
    def E(self, n): return {n: [Fr(1)] * self.S.ncls(n)}

    # ---- arithmetic
    @staticmethod
    def add(A, B, s=1):
        r = {}
        for n in set(A) | set(B):
            a = A.get(n); b = B.get(n)
            if a is None: v = [s * y for y in b]
            elif b is None: v = list(a)
            else: v = [x + s * y for x, y in zip(a, b)]
            if any(v): r[n] = v
        return r

    @staticmethod
    def scale(A, c): return {n: [c * x for x in v] for n, v in A.items()} if c else {}

    def comp(self, F, G, N):
        """F∘G in degrees 1..N (G[empty] = empty, F[empty] ignored)."""
        r = {}
        for n in range(1, N + 1):
            v = []
            for lst in self.data[n]:
                tot = Fr(0)
                for b, img, orbs in lst:
                    f = F.get(b)
                    if not f or not f[img]: continue
                    p = f[img]
                    for size, st, _ in orbs:
                        g = G.get(size)
                        p *= g[st] if g else 0
                        if not p: break
                    tot += p
                v.append(tot)
            if any(v): r[n] = v
        return r

    def delta(self, W, F, N):
        """delta_W(F) in degrees 1..N: one t per K-orbit of non-singleton blocks."""
        r = {}
        for n in range(1, N + 1):
            v = []
            for lst in self.data[n]:
                tot = Fr(0)
                for b, img, orbs in lst:
                    ns = [o for o in orbs if o[0] > 1]
                    if len(ns) != 1: continue
                    f = F.get(b)
                    if not f or not f[img]: continue
                    size, st, _ = ns[0]
                    w = W.get(size)
                    if w and w[st]: tot += f[img] * w[st]
                v.append(tot)
            if any(v): r[n] = v
        return r

    def bracket(self, W, V, N):
        return self.add(self.delta(W, V, N), self.delta(V, W, N), -1)

    def trunc(self, A, N): return {n: v for n, v in A.items() if n <= N}

    def log(self, G, N):
        """W with exp(delta_W)(X) = G: log of f -> f∘G applied to X."""
        u = self.X(); W = {}
        for j in range(1, N + 1):
            u = self.add(self.comp(u, G, N), u, -1)
            if not u: break
            W = self.add(W, self.scale(u, Fr((-1) ** (j + 1), j)))
        return W

    def exp_flow(self, W, N, t=1):
        """exp(t delta_W)(X) = sum t^j delta_W^j(X)/j!."""
        u = self.X(); out = dict(u)
        for j in range(1, N + 1):
            u = self.delta(W, u, N)
            if not u: break
            out = self.add(out, self.scale(u, Fr(t) ** j / factorial(j)))
        return out

    def mul(self, A, B, N):
        """species product via marks: |(A.B)[n]^K| = sum over K-invariant U subset [n]."""
        r = {}
        for n in range(1, N + 1):
            v = []
            for K, _ in self.S.reps[n]:
                tot = Fr(0)
                for k in range(0, n + 1):
                    a = A.get(k) if k else A.get(0)
                    b = B.get(n - k) if n - k else B.get(0)
                    if not a or not b: continue
                    for U in itertools.combinations(range(n), k):
                        Us = set(U)
                        if any(q[x] not in Us for q in K for x in U): continue
                        comp_ = [x for x in range(n) if x not in Us]
                        ka = self.S.classify(k, relabel(K, U)) if k else 0
                        kb = self.S.classify(n - k, relabel(K, comp_)) if n - k else 0
                        tot += a[ka] * b[kb]
                v.append(tot)
            if any(v): r[n] = v
        return r

    def deriv(self, A, N):
        """A'(n-1) marks: |A[n]^K~| with K <= S_{n-1} acting and fixing the new point."""
        r = {}
        for n in range(1, N + 1):
            a = A.get(n + 1)
            if not a: continue
            v = []
            for K, _ in self.S.reps[n]:
                Kx = frozenset(k + (n,) for k in K)
                v.append(a[self.S.classify(n + 1, Kx)])
            if any(v): r[n] = v
        return r

    def cycle_index(self, A):
        """Z_A as {partition: Fraction}, from the marks at cyclic subgroups."""
        Z = {}
        for n, v in A.items():
            for s in self.S.perms[n]:
                cid = self.S.classify(n, closure([s], n))
                if v[cid]:
                    lam = cycle_type(s)
                    Z[lam] = Z.get(lam, 0) + Fr(v[cid], factorial(n))
        return {m: c for m, c in Z.items() if c}

# ---------------------------------------------------------------- linear algebra
def nullspace(rows, ncols):
    """rows: list of dict col -> Fraction. returns basis of {x : row.x = 0}."""
    piv = {}   # pivot col -> reduced row (dict)
    order = []
    for row in rows:
        r = {c: v for c, v in row.items() if v}
        for pc in order:
            if pc in r:
                f = r[pc]; pr = piv[pc]
                for c, v in pr.items():
                    r[c] = r.get(c, 0) - f * v
                    if not r[c]: del r[c]
        if not r: continue
        pc = min(r); f = r[pc]
        r = {c: v / f for c, v in r.items()}
        for oc in order:
            orow = piv[oc]
            if pc in orow:
                g = orow[pc]
                for c, v in r.items():
                    orow[c] = orow.get(c, 0) - g * v
                    if not orow[c]: del orow[c]
        piv[pc] = r; order.append(pc)
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for fc in free:
        x = {fc: Fr(1)}
        for pc, r in piv.items():
            if fc in r: x[pc] = -r[fc]
        basis.append(x)
    return basis

def rank(vecs):
    return len(vecs) - len(nullspace_rows_transpose(vecs))

def nullspace_rows_transpose(vecs):
    # vectors (dict) as columns; return dependencies
    n = len(vecs)
    keys = sorted({k for v in vecs for k in v})
    rows = [{j: vecs[j].get(k, 0) for j in range(n)} for k in keys]
    return nullspace(rows, n)
