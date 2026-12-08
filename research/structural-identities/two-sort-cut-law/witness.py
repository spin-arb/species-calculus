#!/usr/bin/env python3
"""Witness for library/laws/two-sort-cut-law.md (standard library only).

Species are handled as elements of Burnside rings: G_k is a mark vector over the
conjugacy classes of subgroups of S_k.  A two-sort species on (U, V), |U| = n,
|V| = m, is an S_n x S_m-set; two are isomorphic iff their marks agree on every
subgroup of S_n x S_m.

  A  subgroups, classes and tables of marks of S_k, k <= NMAX
  B  right-hand side marks of G(X).G(Y.L(X)) and F(Y.L(X)) on subgroups of S_n x S_m
  C  exhaustive search for G(X+Y) = G(X).G(Y.L(X)), G(0) = 1, G_1 = c
  D  exhaustive search for F(X+Y) = F(X) + F(Y.L(X)), F(0) = 0, F_1 = c
  E  cross-checks (S, L, C, products, cycle-index product form) and mutations

Usage: python3 witness.py [NMAX]   (default 5)
"""
import itertools
import math
import sys
from fractions import Fraction

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 5
FAIL = []
DEAD = []
NCHECK = [0]


def check(cond, msg):
    NCHECK[0] += 1
    if not cond:
        FAIL.append(msg)
        print("FAIL", msg)


# ------------------------------------------------------------------ A: groups

def compose(a, b):  # (a o b)(i) = a(b(i))
    return tuple(a[i] for i in b)


def inverse(a):
    r = [0] * len(a)
    for i, x in enumerate(a):
        r[x] = i
    return tuple(r)


def closure(gens, n):
    e = tuple(range(n))
    G = {e}
    frontier = [e]
    gens = list(gens)
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in G:
                    G.add(y)
                    new.append(y)
        frontier = new
    return frozenset(G)


class Sym:
    def __init__(self, n):
        self.n = n
        self.elems = list(itertools.permutations(range(n)))
        subs = {closure([g], n) for g in self.elems}
        todo = list(subs)
        while todo:
            nxt = []
            for H in todo:
                for g in self.elems:
                    if g not in H:
                        K = closure(list(H) + [g], n) if len(H) < 8 else closure(self._gens(H) + [g], n)
                        if K not in subs:
                            subs.add(K)
                            nxt.append(K)
            todo = nxt
        self.subgroups = subs
        self._canon = {}
        reps = {}
        for H in subs:
            reps.setdefault(self.canon(H), H)
        self.reps = sorted(reps.values(), key=lambda H: (-len(H), sorted(H)))
        self.index = {self.canon(H): i for i, H in enumerate(self.reps)}
        self.transitive = [self.is_transitive(H) for H in self.reps]
        # table of marks: mark[i][j] = |(S_n/H_i)^{K_j}|
        self.mark = [[self._mark(Hi, Kj) for Kj in self.reps] for Hi in self.reps]

    @staticmethod
    def _gens(H):
        # a small generating set
        H = list(H)
        n = len(H[0])
        gens = []
        cur = closure([], n)
        for h in sorted(H):
            if h not in cur:
                gens.append(h)
                cur = closure(gens, n)
                if len(cur) == len(H):
                    break
        return gens

    def canon(self, H):
        H = frozenset(H)
        c = self._canon.get(H)
        if c is None:
            best = None
            for g in self.elems:
                gi = inverse(g)
                t = tuple(sorted(compose(compose(g, h), gi) for h in H))
                if best is None or t < best:
                    best = t
            c = best
            self._canon[H] = c
        return c

    def cls(self, H):
        return self.index[self.canon(H)]

    def is_transitive(self, H):
        if self.n == 0:
            return True
        orb = {0}
        for h in H:
            orb.add(h[0])
        return len(orb) == self.n

    def _mark(self, H, K):
        cnt = 0
        for g in self.elems:
            gi = inverse(g)
            if all(compose(compose(gi, k), g) in H for k in K):
                cnt += 1
        return cnt // len(H)


SYM = {}


def sym(n):
    if n not in SYM:
        SYM[n] = Sym(n)
    return SYM[n]


def image(K, A):
    """Image of K (permutations of a set containing A, A K-invariant) on A, relabelled to 0..|A|-1."""
    A = sorted(A)
    pos = {a: i for i, a in enumerate(A)}
    return frozenset(tuple(pos[k[a]] for a in A) for k in K)


def orbits(K, pts):
    pts = set(pts)
    out = []
    while pts:
        x = pts.pop()
        o = {x} | {k[x] for k in K}
        pts -= o
        out.append(frozenset(o))
    return out


def invariant_subsets(K, pts):
    orbs = orbits(K, pts)
    for r in range(len(orbs) + 1):
        for c in itertools.combinations(orbs, r):
            yield frozenset().union(*c) if c else frozenset()


class Species:
    """Mark vectors by degree; marks[k][i] = mark of G_k at class i of S_k."""

    def __init__(self, marks):
        self.marks = marks

    def mark(self, K, A):
        k = len(A)
        if k == 0:
            return self.marks[0][0]
        I = image(K, A)
        return self.marks[k][sym(k).cls(I)]


def from_func(f, N):
    return Species({k: [f(k, H) for H in sym(k).reps] for k in range(N + 1)})


def L_f(k, H):
    return math.factorial(k) if len(H) == 1 else 0


def S_f(k, H):  # permutations under conjugation: order of the centraliser
    return sum(1 for p in sym(k).elems if all(compose(p, h) == compose(h, p) for h in H))


def C_f(k, H):
    if k == 0:
        return 0
    cyc = closure([tuple((i + 1) % k for i in range(k))], k)
    S = sym(k)
    return sum(1 for g in S.elems if all(compose(compose(inverse(g), h), g) in cyc for h in H)) // k


def product(F, G, N):
    out = {}
    for k in range(N + 1):
        row = []
        for H in sym(k).reps:
            tot = 0
            for A in invariant_subsets(H, range(k)):
                B = frozenset(range(k)) - A
                tot += F.mark(H, A) * G.mark(H, B)
            row.append(tot)
        out[k] = row
    return Species(out)


# ------------------------------------------------------------------ B: right-hand sides

def list_assignments(U2, V, kind="L"):
    """All ways to place the points of U2 into lists indexed by V (kind L), sets (E) or nonempty lists (L+)."""
    U2 = sorted(U2)
    V = sorted(V)
    res = []

    def rec(i, cur):
        if i == len(U2):
            if kind == "L+" and any(len(cur[v]) == 0 for v in V):
                return
            res.append({v: tuple(cur[v]) for v in V})
            return
        x = U2[i]
        for v in V:
            if kind == "E":
                cur[v].append(x)
                rec(i + 1, cur)
                cur[v].pop()
            else:
                for p in range(len(cur[v]) + 1):
                    cur[v].insert(p, x)
                    rec(i + 1, cur)
                    cur[v].pop(p)

    rec(0, {v: [] for v in V})
    return res


def invariant_assignment(K, asg, kind):
    for k in K:
        for v, l in asg.items():
            img = tuple(k[x] for x in l)
            tgt = asg[k[v]]
            if kind == "E":
                if set(img) != set(tgt):
                    return False
            elif img != tgt:
                return False
    return True


def rhs_mult(G, K, n, m, kind="L", drop_GX=False):
    U = frozenset(range(n))
    V = frozenset(range(n, n + m))
    tot = 0
    for U1 in invariant_subsets(K, U):
        if drop_GX and U1:
            continue
        U2 = U - U1
        gU1 = G.mark(K, U1)
        if gU1 == 0:
            continue
        gV = G.mark(K, V)
        if gV == 0:
            continue
        for asg in list_assignments(U2, V, kind):
            if invariant_assignment(K, asg, kind):
                tot += gU1 * gV
    return tot


def rhs_add(F, K, n, m, kind="L"):
    U = frozenset(range(n))
    V = frozenset(range(n, n + m))
    fV = F.mark(K, V)
    if fV == 0:
        return 0
    return sum(fV for asg in list_assignments(U, V, kind) if invariant_assignment(K, asg, kind))


def young_conjugate(K, A, N):
    """Conjugate K by the permutation sending A onto 0..|A|-1 and its complement onto the rest, order-preservingly."""
    order = sorted(A) + sorted(set(range(N)) - set(A))
    g = [0] * N
    for new, old in enumerate(order):
        g[old] = new
    g = tuple(g)
    gi = inverse(g)
    return frozenset(compose(compose(g, k), gi) for k in K)


def prescribed_marks(G, N, rhs):
    """For each intransitive class of S_N, the value the law at every (n, m) prescribes; None if inconsistent."""
    S = sym(N)
    out = {}
    for j, K in enumerate(S.reps):
        if S.transitive[j]:
            continue
        vals = set()
        for A in invariant_subsets(K, range(N)):
            if 0 < len(A) < N:
                Kc = young_conjugate(K, A, N)
                vals.add(rhs(G, Kc, len(A), N - len(A)))
        if len(vals) != 1:
            return None
        out[j] = vals.pop()
    return out


# ------------------------------------------------------------------ C/D: search

def extensions(G, N, rhs):
    """All genuine G_N with G(X+Y) = rhs through total degree N given G_<N; list of (coeffs, marks)."""
    S = sym(N)
    pres = prescribed_marks(G, N, rhs)
    if pres is None:
        return None
    nc = len(S.reps)
    trans = [i for i in range(nc) if S.transitive[i]]
    intr = [i for i in range(nc) if not S.transitive[i]]
    triv = nc - 1  # trivial subgroup is last (smallest)
    size = pres[triv]
    orbit = {i: math.factorial(N) // len(S.reps[i]) for i in range(nc)}
    sols = []

    def rec(t, left, c):
        if t == len(trans):
            cc = dict(c)
            # solve the intransitive coefficients, largest subgroups first
            for i in intr:  # reps sorted by decreasing order, so i ascending is fine
                r = pres[i] - sum(cc.get(h, 0) * S.mark[h][i] for h in cc)
                if r < 0 or r % S.mark[i][i]:
                    return
                cc[i] = r // S.mark[i][i]
            vec = [0] * nc
            for i, v in cc.items():
                vec[i] = v
            marks = [sum(vec[i] * S.mark[i][j] for i in range(nc)) for j in range(nc)]
            sols.append((tuple(vec), marks))
            return
        i = trans[t]
        for v in range(left // orbit[i] + 1):
            if v:
                c[i] = v
            elif i in c:
                del c[i]
            rec(t + 1, left - v * orbit[i], c)
        c.pop(i, None)

    rec(0, size, {})
    return sols


def search(c, N, rhs, g0):
    level = [Species({0: [g0], 1: [c]})]
    counts = {1: 1}
    dead = {}
    for k in range(2, N + 1):
        nxt = []
        d = 0
        for G in level:
            ext = extensions(G, k, rhs)
            if not ext:
                d += 1
                DEAD.append((k, [str(x) for x in a_seq(G, k - 1)], "inconsistent" if ext is None else "no genuine G_k"))
                continue
            for vec, marks in ext:
                M = dict(G.marks)
                M[k] = marks
                nxt.append(Species(M))
        counts[k] = len(nxt)
        dead[k] = d
        level = nxt
    return level, counts, dead


# ------------------------------------------------------------------ E: series, checks

def cycle_type_rep(lam):
    perm = []
    start = 0
    n = sum(lam)
    p = list(range(n))
    for l in lam:
        for i in range(l):
            p[start + i] = start + (i + 1) % l
        start += l
    return tuple(p)


def partitions(n, mx=None):
    if mx is None:
        mx = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, mx), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def fix_of(G, k, perm):
    return G.marks[k][sym(k).cls(closure([perm], k))] if k else G.marks[0][0]


def a_seq(G, N):
    return [Fraction(fix_of(G, j, cycle_type_rep((j,))), j) for j in range(1, N + 1)]


def rising(a, m):
    r = Fraction(1)
    for i in range(m):
        r *= a + i
    return r


def product_form_ok(G, N):
    a = a_seq(G, N)
    for k in range(1, N + 1):
        for lam in partitions(k):
            mult = {}
            for l in lam:
                mult[l] = mult.get(l, 0) + 1
            pred = Fraction(1)
            for j, mj in mult.items():
                pred *= Fraction(j) ** mj * rising(a[j - 1], mj)
            if fix_of(G, k, cycle_type_rep(lam)) != pred:
                return False
    return True


def additive_form_ok(F, N):
    """Z_F = sum_j a_j log 1/(1 - p_j): fix of type j^m equals j^m (m-1)! a_j, and 0 on mixed types."""
    a = a_seq(F, N)
    for k in range(1, N + 1):
        for lam in partitions(k):
            f = fix_of(F, k, cycle_type_rep(lam))
            if len(set(lam)) == 1:
                j, mm = lam[0], len(lam)
                pred = Fraction(j) ** mm * math.factorial(mm - 1) * a[j - 1]
            else:
                pred = 0
            if f != pred:
                return False
    return True


def same(G, H, N):
    return all(G.marks[k] == H.marks[k] for k in range(N + 1))


def law_holds(G, N, rhs):
    for k in range(2, N + 1):
        pres = prescribed_marks(G, k, rhs)
        if pres is None:
            return False
        if any(G.marks[k][j] != v for j, v in pres.items()):
            return False
    return True


def name_of(G, named, N):
    for nm, H in named.items():
        if same(G, H, N):
            return nm
    return None


def describe(G, N):
    out = []
    for k in range(2, N + 1):
        S = sym(k)
        # decompose into transitive S_k-sets
        nc = len(S.reps)
        c = [0] * nc
        for i in range(nc):
            r = G.marks[k][i] - sum(c[h] * S.mark[h][i] for h in range(i))
            c[i] = r // S.mark[i][i]
        parts = [f"{c[i]}*S{k}/[{len(S.reps[i])}{'t' if S.transitive[i] else ''}]" for i in range(nc) if c[i]]
        out.append(" + ".join(parts))
    return out


def main():
    import time
    t0 = time.time()
    N = NMAX
    counts_expected = {1: 1, 2: 2, 3: 4, 4: 11, 5: 19, 6: 56}
    for k in range(1, N + 1):
        check(len(sym(k).reps) == counts_expected[k], f"A classes of S_{k}")
    print(f"A: subgroup classes {[len(sym(k).reps) for k in range(1, N + 1)]}, "
          f"transitive {[sum(sym(k).transitive) for k in range(1, N + 1)]}  ({time.time() - t0:.1f}s)")

    L = from_func(L_f, N)
    S = from_func(S_f, N)
    C = from_func(C_f, N)
    LS = product(L, S, N)
    LL = product(L, L, N)
    SS = product(S, S, N)

    # B: the known solutions satisfy the law, and the mutations are detected
    mult = lambda G, K, n, m: rhs_mult(G, K, n, m)
    add = lambda F, K, n, m: rhs_add(F, K, n, m)
    for nm, G in [("L", L), ("S", S), ("L.S", LS), ("L^2", LL), ("S^2", SS)]:
        check(law_holds(G, N, mult), f"B {nm} satisfies the multiplicative law through degree {N}")
        check(product_form_ok(G, N), f"B {nm} cycle index has the product form")
    check(law_holds(C, N, add), f"B C satisfies the additive law through degree {N}")
    check(additive_form_ok(C, N), "B C cycle index has the additive form")
    mut = {
        "E in place of L": (S, lambda G, K, n, m: rhs_mult(G, K, n, m, "E")),
        "L+ in place of L": (S, lambda G, K, n, m: rhs_mult(G, K, n, m, "L+")),
        "S against the additive law": (S, add),
        "G(X) factor dropped": (L, lambda G, K, n, m: rhs_mult(G, K, n, m, drop_GX=True)),
    }
    detected = 0
    for nm, (G, rhs) in mut.items():
        if not law_holds(G, min(N, 4), rhs):
            detected += 1
        else:
            print("mutation not detected:", nm)
    check(detected == len(mut), "mutations")
    print(f"B: known solutions and {detected}/{len(mut)} mutations  ({time.time() - t0:.1f}s)")

    named = {"L": L, "S": S, "L.S": LS, "L^2": LL, "S^2": SS, "C": C, "2C": Species({k: [2 * x for x in C.marks[k]] for k in C.marks}),
             "3C": Species({k: [3 * x for x in C.marks[k]] for k in C.marks})}

    # C: multiplicative search, c = 1
    sols, counts, dead = search(1, N, mult, 1)
    print(f"C: c = 1, solutions by degree {counts}, partial solutions with no extension {dead}  ({time.time() - t0:.1f}s)")
    check(any(same(G, L, N) for G in sols) and any(same(G, S, N) for G in sols), "C L and S found")
    for G in sols:
        check(law_holds(G, N, mult), "C solution re-verified")
        check(product_form_ok(G, N), "C solution has the product-form cycle index")
        a = a_seq(G, N)
        print("   ", name_of(G, named, N) or "other", "a =", [str(x) for x in a], "|", " ; ".join(describe(G, N)))
    for k, a, why in DEAD:
        print(f"    partial solution a = {a} has no extension to degree {k} ({why})")
    DEAD.clear()
    res_c1 = (counts, [(name_of(G, named, N), [str(x) for x in a_seq(G, N)]) for G in sols])

    # C: multiplicative search, c = 2 (to degree min(N, 4))
    N2 = min(N, 4)
    sols2, counts2, dead2 = search(2, N2, mult, 1)
    DEAD.clear()
    print(f"C: c = 2, solutions by degree {counts2}, no extension {dead2}  ({time.time() - t0:.1f}s)")
    for G in sols2:
        check(product_form_ok(G, N2), "C c=2 solution has the product-form cycle index")
        print("   ", name_of(G, named, N2) or "other", "a =", [str(x) for x in a_seq(G, N2)])
    for nm in ["L^2", "L.S", "S^2"]:
        check(any(same(G, named[nm], N2) for G in sols2), f"C {nm} found at c = 2")

    # D: additive search
    for c in (1, 2, 3):
        Nd = N if c <= 2 else min(N, 4)
        solsA, countsA, deadA = search(c, Nd, add, 0)
        print(f"D: additive c = {c}, solutions by degree {countsA}, no extension {deadA}  ({time.time() - t0:.1f}s)")
        for F in solsA:
            check(additive_form_ok(F, Nd), "D additive solution has the additive cycle index form")
            print("   ", name_of(F, named, Nd) or "other", "a =", [str(x) for x in a_seq(F, Nd)], "|", " ; ".join(describe(F, Nd)))
        for k, a, why in DEAD:
            print(f"    partial solution a = {a} has no extension to degree {k} ({why})")
        DEAD.clear()
        if c == 1:
            check(len(solsA) == 1 and same(solsA[0], C, Nd), "D the only additive solution with c = 1 is C")

    print(f"\n{NCHECK[0]} checks, {len(FAIL)} failures, {time.time() - t0:.1f}s")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
