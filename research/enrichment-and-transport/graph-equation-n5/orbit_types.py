"""Orbit-type calculus for free-S_k G x S_k-sets (graph-equation-n5).

A transitive G x S_k-set with free S_k-action is (G x S_k)/K_{L,A}: a subgroup L <= G
and an L-set A of size k (the fibre over the base point).  Types are taken up to
G-conjugacy of L and isomorphism of A, twisted by N_G(L).  Knuth's equation
(E_k) Res F_{k+1} + F_k x [k] = Q x F_k is written directly in orbit-type counts:

  Res of (L, A')     = sum over L-orbits a of A'   of (L_a, Res A' - {a})
  (L, A) x [k]       = sum over L-orbits a of A    of (L_a, Res A)
  Q x (L, A)         = sum over L-orbits x of Q    of (L_x, Res A)

No table of marks is used.  Standard library only.
"""
import itertools
from math import comb, factorial


class Group:
    def __init__(self, n, qpoints, qact):
        self.n = n
        self.el = list(itertools.permutations(range(n)))
        self.idx = {g: i for i, g in enumerate(self.el)}
        N = len(self.el)
        self.N = N
        self.mul = [[self.idx[tuple(a[b[t]] for t in range(n))] for b in self.el] for a in self.el]
        self.e = self.idx[tuple(range(n))]
        self.inv = [self.mul[i].index(self.e) for i in range(N)]
        # conjugation g h g^-1
        self.cj = [[self.mul[self.mul[g][h]][self.inv[g]] for h in range(N)] for g in range(N)]
        self.Q = list(qpoints)
        qi = {x: i for i, x in enumerate(self.Q)}
        self.qperm = [tuple(qi[qact(g, x)] for x in self.Q) for g in self.el]
        self._subgroups()

    # ---- subgroups as bitmasks over element indices
    def members(self, H):
        return [i for i in range(self.N) if H >> i & 1]

    def closure(self, gens):
        S = {self.e}
        frontier = [self.e]
        while frontier:
            new = []
            for x in frontier:
                for g in gens:
                    y = self.mul[x][g]
                    if y not in S:
                        S.add(y)
                        new.append(y)
            frontier = new
        m = 0
        for i in S:
            m |= 1 << i
        return m

    def conjH(self, g, H):
        m = 0
        row = self.cj[g]
        for h in self.members(H):
            m |= 1 << row[h]
        return m

    def _subgroups(self):
        cyc = {self.closure([g]) for g in range(self.N)}
        subs = set(cyc)
        cyc = list(cyc)
        frontier = list(subs)
        while frontier:
            new = []
            for H in frontier:
                for C in cyc:
                    if C & ~H:
                        J = self.closure(self.members(H) + self.members(C)[:])
                        if J not in subs:
                            subs.add(J)
                            new.append(J)
            frontier = new
        self.subs = sorted(subs, key=lambda H: (-bin(H).count("1"), H))
        # conjugacy classes: rep and conjugating element x with x H x^-1 = rep
        self.torep = {}
        self.reps = []
        for H in self.subs:
            if H in self.torep:
                continue
            self.reps.append(H)
            for g in range(self.N):
                K = self.conjH(g, H)
                if K not in self.torep:
                    # g H g^-1 = K, so g^-1 K g = H: element mapping K to rep H is g^-1
                    self.torep[K] = (H, self.inv[g])
        self.order = {H: bin(H).count("1") for H in self.subs}
        self.local = {R: Local(self, R) for R in self.reps}

    def fixQ(self, H):
        return sum(1 for i in range(len(self.Q)) if all(self.qperm[h][i] == i for h in self.members(H)))


class Local:
    """data attached to a representative subgroup L: its subgroup classes and N_G(L)-twists"""

    def __init__(self, G, L):
        self.G, self.L = G, L
        self.Lel = G.members(L)
        self.order = len(self.Lel)
        subsL = [S for S in G.subs if S & L == S]
        self.cls_of = {}
        self.cls = []  # representative subgroup per L-class
        for S in subsL:
            if S in self.cls_of:
                continue
            c = len(self.cls)
            self.cls.append(S)
            for l in self.Lel:
                self.cls_of[G.conjH(l, S)] = c
        self.size = [self.order // G.order[S] for S in self.cls]
        Nel = [g for g in range(G.N) if G.conjH(g, L) == L]
        # twists: permutation of classes induced by n in N_G(L), deduplicated
        tw = set()
        for g in Nel:
            tw.add(tuple(self.cls_of[G.conjH(g, S)] for S in self.cls))
        self.twists = sorted(tw)
        self.trivial = self.cls_of[L]
        self.res_cache = {}

    def canon(self, vec):
        best = None
        for t in self.twists:
            w = [0] * len(vec)
            for c, m in enumerate(vec):
                if m:
                    w[t[c]] += m
            w = tuple(w)
            if best is None or w < best:
                best = w
        return best

    def sets(self, k):
        """all L-sets of size k as multiplicity vectors over classes"""
        out = []
        C = len(self.cls)

        def rec(i, left, acc):
            if left == 0:
                out.append(tuple(acc + [0] * (C - i)))
                return
            if i == C:
                return
            s = self.size[i]
            for m in range(left // s + 1):
                rec(i + 1, left - m * s, acc + [m])

        rec(0, k, [])
        return out

    def res(self, M, c):
        """Res^L_M (L/S_c) for M <= L (any subgroup, not necessarily a rep):
        returns list of point stabilisers (subgroups of M), one per M-orbit"""
        key = (M, c)
        r = self.res_cache.get(key)
        if r is not None:
            return r
        G = self.G
        S = self.cls[c]
        Sel = G.members(S)
        seen = set()
        out = []
        Mel = G.members(M)
        for h in self.Lel:
            if h in seen:
                continue
            # M-orbit of the coset hS
            for m in Mel:
                mh = G.mul[m][h]
                for s in Sel:
                    seen.add(G.mul[mh][s])
            out.append(M & G.conjH(h, S))
        self.res_cache[key] = out
        return out


class Calculus:
    def __init__(self, G):
        self.G = G
        self.types = {}  # k -> list of (L, vec)
        self.tindex = {}

    def level(self, k):
        if k not in self.types:
            ts = set()
            for L in self.G.reps:
                loc = self.G.local[L]
                for v in loc.sets(k):
                    ts.add((L, loc.canon(v)))
            ts = sorted(ts, key=lambda t: (-self.G.order[t[0]], t))
            self.types[k] = ts
            self.tindex[k] = {t: i for i, t in enumerate(ts)}
        return self.types[k]

    def restrict(self, L, vec, M, minus_fixed=False):
        """type (M, Res_M A) conjugated to its representative; A = (L, vec); M <= L"""
        G = self.G
        loc = G.local[L]
        R, x = G.torep[M]
        rloc = G.local[R]
        w = [0] * len(rloc.cls)
        for c, m in enumerate(vec):
            if not m:
                continue
            for T in loc.res(M, c):
                w[rloc.cls_of[G.conjH(x, T)]] += m
        if minus_fixed:
            assert w[rloc.trivial] > 0
            w[rloc.trivial] -= 1
        return (R, rloc.canon(tuple(w)))

    def orbits_A(self, L, vec):
        loc = self.G.local[L]
        for c, m in enumerate(vec):
            for _ in range(m):
                yield loc.cls[c]

    def orbits_Q(self, L):
        G = self.G
        Lel = G.members(L)
        seen = set()
        for i in range(len(G.Q)):
            if i in seen:
                continue
            orb = {G.qperm[l][i] for l in Lel}
            seen |= orb
            st = 0
            for l in Lel:
                if G.qperm[l][i] == i:
                    st |= 1 << l
            yield st

    def R(self, k1, t):
        """restriction of a level-k1 type to level k1-1, as {type: mult}"""
        L, vec = t
        out = {}
        for S in self.orbits_A(L, vec):
            u = self.restrict(L, vec, S, minus_fixed=True)
            out[u] = out.get(u, 0) + 1
        return out

    def D(self, t):
        L, vec = t
        out = {}
        for S in self.orbits_A(L, vec):
            u = self.restrict(L, vec, S)
            out[u] = out.get(u, 0) + 1
        return out

    def P(self, t):
        L, vec = t
        out = {}
        for S in self.orbits_Q(L):
            u = self.restrict(L, vec, S)
            out[u] = out.get(u, 0) + 1
        return out

    def gamma(self, k):
        """orbit-type counts of Gamma_k = Inj([k], Q): G-orbits of k-subsets of Q"""
        G = self.G
        cnt = {}
        seen = set()
        for Sb in itertools.combinations(range(len(G.Q)), k):
            fs = frozenset(Sb)
            if fs in seen:
                continue
            orb = set()
            st = 0
            for g in range(G.N):
                im = frozenset(G.qperm[g][i] for i in Sb)
                orb.add(im)
                if im == fs:
                    st |= 1 << g
            seen |= orb
            R, x = G.torep[st]
            # x st x^-1 = R; points of x.S with stabilisers in R
            pts = [G.qperm[x][i] for i in Sb]
            rloc = G.local[R]
            Rel = G.members(R)
            w = [0] * len(rloc.cls)
            done = set()
            for p in pts:
                if p in done:
                    continue
                done |= {G.qperm[h][p] for h in Rel}
                T = 0
                for h in Rel:
                    if G.qperm[h][p] == p:
                        T |= 1 << h
                w[rloc.cls_of[T]] += 1
            t = (R, rloc.canon(tuple(w)))
            cnt[t] = cnt.get(t, 0) + 1
        return cnt

    def bound(self, t, k):
        L, _ = t
        q = len(self.G.Q)
        return comb(q, k) * self.G.order[L] // self.G.N
