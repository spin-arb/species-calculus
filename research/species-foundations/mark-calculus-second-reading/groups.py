"""Subgroup classes of S_n, group properties and tables of marks.

Second reader's own implementation (written without reading
research/species-foundations/mark-calculus/witness.py). Permutations of
range(n) are tuples p with p[i] the image of i; composition (p*q)(i) = p[q[i]].
"""
from fractions import Fraction
from itertools import permutations


class Sym:
    def __init__(self, n):
        self.n = n
        self.elts = list(permutations(range(n)))
        self.idx = {p: i for i, p in enumerate(self.elts)}
        N = len(self.elts)
        self.N = N
        self.mul = [[self.idx[tuple(p[q[i]] for i in range(n))] for q in self.elts] for p in self.elts]
        self.e = self.idx[tuple(range(n))]
        self.inv = [0] * N
        for a in range(N):
            for b in range(N):
                if self.mul[a][b] == self.e:
                    self.inv[a] = b
                    break
        # conj[g][x] = g x g^-1
        self.conj = [[self.mul[self.mul[g][x]][self.inv[g]] for x in range(N)] for g in range(N)]

    def closure(self, gens):
        S = {self.e}
        frontier = [self.e]
        gens = list(gens)
        while frontier:
            nxt = []
            for a in frontier:
                for g in gens:
                    b = self.mul[a][g]
                    if b not in S:
                        S.add(b)
                        nxt.append(b)
            frontier = nxt
        return frozenset(S)

    def mask(self, S):
        m = 0
        for x in S:
            m |= 1 << x
        return m

    def conj_set(self, g, S):
        return frozenset(self.conj[g][x] for x in S)

    def canon(self, S):
        return min(self.mask(self.conj_set(g, S)) for g in range(self.N))

    def subgroup_classes(self):
        """Representatives of conjugacy classes of subgroups, by joining
        class representatives with cyclic subgroups until nothing new appears.
        Every subgroup H != 1 is <H0, x> for a maximal proper subgroup H0 and
        x in H, and conjugating a join conjugates its parts, so joining every
        representative with every cyclic subgroup reaches every class."""
        cyc_gen = {}
        for x in range(self.N):
            m = self.mask(self.closure([x]))
            cyc_gen.setdefault(m, x)
        conj_index = {}      # mask of any conjugate -> class id
        reps, gens = [], []

        def add(J, g):
            reps.append(J)
            gens.append(g)
            cid = len(reps) - 1
            for h in range(self.N):
                conj_index.setdefault(self.mask(self.conj_set(h, J)), cid)
            return cid

        add(frozenset([self.e]), [])
        todo = [0]
        while todo:
            i = todo.pop()
            H, gH = reps[i], gens[i]
            for m, x in cyc_gen.items():
                if x in H:
                    continue
                J = self.closure(gH + [x])
                if self.mask(J) not in conj_index:
                    todo.append(add(J, gH + [x]))
        order = sorted(range(len(reps)), key=lambda i: (len(reps[i]), self.canon(reps[i]) if self.N <= 120 else i))
        return [reps[i] for i in order]

    # ---- properties -------------------------------------------------
    def order(self, x):
        k, y = 1, x
        while y != self.e:
            y = self.mul[y][x]
            k += 1
        return k

    def is_cyclic(self, H):
        return any(self.order(x) == len(H) for x in H)

    def is_abelian(self, H):
        return all(self.mul[a][b] == self.mul[b][a] for a in H for b in H)

    def is_nilpotent(self, H):
        # finite H is nilpotent iff each Sylow subgroup is unique iff, for each
        # prime p | |H|, the elements of p-power order number exactly |H|_p.
        h = len(H)
        ps = [p for p in range(2, h + 1) if h % p == 0 and all(p % q for q in range(2, p))]
        for p in ps:
            pa = 1
            while h % (pa * p) == 0:
                pa *= p
            cnt = 0
            for x in H:
                o = self.order(x)
                while o % p == 0:
                    o //= p
                if o == 1:
                    cnt += 1
            if cnt != pa:
                return False
        return True

    def derived(self, H):
        comms = {self.mul[self.mul[a][b]][self.mul[self.inv[a]][self.inv[b]]] for a in H for b in H}
        return self.closure(comms)

    def is_solvable(self, H):
        while len(H) > 1:
            D = self.derived(H)
            if len(D) == len(H):
                return False
            H = D
        return True

    # ---- marks ------------------------------------------------------
    def mark_table(self, reps):
        """M[i][j] = number of cosets of reps[i] fixed by reps[j]
        = |{g : g^-1 K g <= H}| / |H|."""
        masks = [self.mask(H) for H in reps]
        M = []
        conjK = []
        for K in reps:
            conjK.append([self.mask(self.conj_set(self.inv[g], K)) for g in range(self.N)])
        for i, H in enumerate(reps):
            row = []
            for j in range(len(reps)):
                c = sum(1 for m in conjK[j] if m & ~masks[i] == 0)
                assert c % len(H) == 0
                row.append(c // len(H))
            M.append(row)
        return M


def rank(rows):
    A = [[Fraction(x) for x in r] for r in rows]
    if not A:
        return 0
    r = 0
    ncol = len(A[0])
    for c in range(ncol):
        piv = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                f = A[i][c] / A[r][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        r += 1
    return r
