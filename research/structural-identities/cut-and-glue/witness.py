"""Finite witness for library/laws/cut-and-glue.md (frozen design in log.md).

W1  C^(k) = C[k] . L^k        (cut a cycle at k labelled holes; glue datum: cyclic order of holes)
W2  S^(k) = S[k] . L^k . S    (glue datum: a permutation of the holes; its cycles = cut cycles)
W3  two-sort cut laws: L(X+Y) = L(X).L(Y.L(X)), S(X+Y) = S(X).S(Y.L(X)), the decode form
    d/dX S(X+Y) = L(X).L(Y.L(X)).S(X).S(Y.L(X)), marked rows S x P = S . S(X.L), bounded segments
W4  Burnside rings of S_n (n <= 5): every solution of G' = L.G with G(0) = 1 to degree 4,
    against the description G = L.Psi with Psi' = 0; kernels of restriction.
M   named mutations, each of which must be detected.

Standard library only. Run: python3 -I witness.py
"""
import itertools
import math
import sys
from fractions import Fraction

CHECKS = 0
FAILS = []


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(msg)


def holes(k):
    return [("*", i) for i in range(1, k + 1)]


def all_perms(elems):
    elems = list(elems)
    for img in itertools.permutations(elems):
        yield dict(zip(elems, img))


def cycles_of(p):
    seen, out = set(), []
    for x in p:
        if x in seen:
            continue
        cyc, y = [], x
        while y not in seen:
            seen.add(y)
            cyc.append(y)
            y = p[y]
        out.append(cyc)
    return out


def all_cycles(elems):
    elems = list(elems)
    if not elems:
        return
    first, rest = elems[0], elems[1:]
    for order in itertools.permutations(rest):
        seq = (first,) + order
        yield {seq[i]: seq[(i + 1) % len(seq)] for i in range(len(seq))}


def freeze(p):
    return tuple(sorted(p.items(), key=repr))


def conj(p, sigma):
    """transport of a permutation p of a set containing dom(sigma) along sigma (identity elsewhere)."""
    s = lambda x: sigma.get(x, x)
    return {s(x): s(y) for x, y in p.items()}


# ---------------------------------------------------------------- W1, W2: k labelled holes

def cut(p, H):
    """p a permutation of U + H. Returns (glue, lists, rest).
    glue[h] = first hole after h along p; lists[h] = U-elements strictly between h and glue[h];
    rest = p restricted to the cycles that contain no hole."""
    Hs = set(H)
    glue, lists = {}, {}
    on_cut = set()
    for h in H:
        seg, y = [], p[h]
        while y not in Hs:
            seg.append(y)
            on_cut.add(y)
            y = p[y]
        glue[h], lists[h] = y, tuple(seg)
    rest = {x: y for x, y in p.items() if x not in Hs and x not in on_cut}
    return glue, lists, rest


def glue_back(glue, lists, rest):
    p = dict(rest)
    for h, seg in lists.items():
        chain = (h,) + seg + (glue[h],)
        for a, b in zip(chain, chain[1:]):
            p[a] = b
    return p


def lists_k(U, H):
    """all L^k-structures on U: k lists indexed by H, possibly empty, partitioning U."""
    U = list(U)
    for assign in itertools.product(range(len(H)), repeat=len(U)):
        blocks = [[u for u, a in zip(U, assign) if a == i] for i in range(len(H))]
        for orders in itertools.product(*[list(itertools.permutations(b)) for b in blocks]):
            yield {h: o for h, o in zip(H, orders)}


def transport_lists(lists, sigma):
    return {h: tuple(sigma[u] for u in seg) for h, seg in lists.items()}


def w1_w2(maxtot=7):
    for k in range(1, 5):
        H = holes(k)
        for n in range(0, maxtot - k + 1):
            U = list(range(n))
            sigmas = list(all_perms(U))
            # W1: cycles
            images = set()
            cyc_count = 0
            for c in all_cycles(U + H):
                cyc_count += 1
                g, ls, rest = cut(c, H)
                check(rest == {}, "W1 rest empty")
                check(len(cycles_of(g)) == 1, "W1 glue is a cycle on the holes")
                check(glue_back(g, ls, rest) == c, "W1 inverse after forward")
                images.add((freeze(g), freeze(ls)))
                for s in sigmas[: 6]:
                    g2, ls2, _ = cut(conj(c, s), H)
                    check(g2 == g and ls2 == transport_lists(ls, s), "W1 naturality")
            target = math.factorial(k - 1) * math.factorial(n) * math.comb(n + k - 1, k - 1)
            check(cyc_count == math.factorial(n + k - 1), "W1 |C[n+k]|")
            check(len(images) == cyc_count == target, f"W1 bijection n={n} k={k}")
            # product side -> glue -> cut gives back
            for g in all_cycles(H):
                for ls in lists_k(U, H):
                    c = glue_back(g, ls, {})
                    check(len(cycles_of(c)) == 1, "W1 glued is one cycle")
                    g2, ls2, _ = cut(c, H)
                    check(g2 == g and ls2 == ls, "W1 forward after inverse")
            if n + k > 6:
                continue
            # W2: permutations
            images = set()
            cnt = 0
            for p in all_perms(U + H):
                cnt += 1
                g, ls, rest = cut(p, H)
                check(glue_back(g, ls, rest) == p, "W2 inverse after forward")
                marked = [cy for cy in cycles_of(p) if any(x in H for x in cy)]
                check(len(cycles_of(g)) == len(marked), "W2 glue cycles = cut cycles")
                images.add((freeze(g), freeze(ls), freeze(rest)))
                for s in sigmas[: 6]:
                    g2, ls2, r2 = cut(conj(p, s), H)
                    check(g2 == g and ls2 == transport_lists(ls, s) and r2 == conj(rest, s),
                          "W2 naturality")
            # |k! L^k S [n]| = k! * sum_j C(n,j) j! C(j+k-1,k-1) (n-j)!
            tgt = math.factorial(k) * sum(math.comb(n, j) * math.factorial(j) * math.comb(j + k - 1, k - 1)
                                          * math.factorial(n - j) for j in range(n + 1))
            check(cnt == math.factorial(n + k) == len(images) == tgt, f"W2 bijection n={n} k={k}")
            for g in all_perms(H):
                for A in (A for r in range(n + 1) for A in itertools.combinations(U, r)):
                  for ls in lists_k(A, H):
                    for rest in all_perms([u for u in U if u not in A]):
                        p = glue_back(g, ls, rest)
                        g2, ls2, r2 = cut(p, H)
                        check((g2, ls2, r2) == (g, ls, rest), "W2 forward after inverse")


def w2_weighted(maxn=6):
    """E(uC)^(k) = (sum_tau u^cyc(tau)) L^k E(uC): weighted counts, as polynomials in u."""
    for k in range(1, 4):
        H = holes(k)
        for n in range(0, maxn - k + 1):
            U = list(range(n))
            lhs = {}
            for p in all_perms(U + H):
                c = len(cycles_of(p))
                lhs[c] = lhs.get(c, 0) + 1
            rhs = {}
            for g in all_perms(H):
                for A in (A for r in range(n + 1) for A in itertools.combinations(U, r)):
                  for ls in lists_k(A, H):
                    for rest in all_perms([u for u in U if u not in A]):
                        c = len(cycles_of(g)) + len(cycles_of(rest))
                        rhs[c] = rhs.get(c, 0) + 1
            check(lhs == rhs, f"W2 u-weighted n={n} k={k}")


# ---------------------------------------------------------------- W3: two sorts

YS = "abcdef"


def cut_word(w, V):
    """L(X+Y) -> L(X) . L(Y.L(X)): the initial X-run, then (y, following X-run) in order."""
    head, segs, cur = [], [], None
    for x in w:
        if x in V:
            cur = [x, []]
            segs.append(cur)
        elif cur is None:
            head.append(x)
        else:
            cur[1].append(x)
    return tuple(head), tuple((y, tuple(s)) for y, s in segs)


def glue_word(head, segs):
    out = list(head)
    for y, s in segs:
        out.append(y)
        out.extend(s)
    return tuple(out)


def cut_perm(p, V):
    """S(X+Y) -> S(X) . S(Y.L(X)): unmarked cycles; glue permutation on V and the segment after each y."""
    g, ls, rest = cut(p, list(V))
    return rest, g, ls


def w3(maxtot=6):
    for n in range(0, maxtot + 1):
        for k in range(0, maxtot - n + 1):
            U, V = list(range(n)), list(YS[:k])
            pairs = [(s, t) for s in all_perms(U) for t in all_perms(V)][:12]
            # lists
            seen = set()
            for w in itertools.permutations(U + V):
                h, segs = cut_word(w, V)
                check(glue_word(h, segs) == w, "W3 list inverse")
                check([y for y, _ in segs] == [x for x in w if x in V], "W3 glue order = Y-shadow")
                seen.add((h, segs))
                for s, t in pairs:
                    st = {**s, **t}
                    h2, segs2 = cut_word(tuple(st[x] for x in w), V)
                    check(h2 == tuple(s[x] for x in h) and segs2 == tuple((t[y], tuple(s[x] for x in sg)) for y, sg in segs),
                          "W3 list naturality")
            check(len(seen) == math.factorial(n + k), "W3 list bijection")
            # permutations
            seen = set()
            for p in all_perms(U + V):
                rest, g, ls = cut_perm(p, V)
                check(glue_back(g, ls, rest) == p, "W3 perm inverse")
                seen.add((freeze(rest), freeze(g), freeze(ls)))
                for s, t in pairs:
                    st = {**s, **t}
                    r2, g2, l2 = cut_perm(conj(p, st), V)
                    check(r2 == conj(rest, s) and g2 == conj(g, t)
                          and l2 == {t[y]: tuple(s[x] for x in sg) for y, sg in ls.items()},
                          "W3 perm naturality")
            check(len(seen) == math.factorial(n + k), "W3 perm bijection")
            # decode form: permutations of U + V + {*}, the cycle through * read after *
            if n + k <= 5:
                seen = set()
                for p in all_perms(U + V + ["*"]):
                    w, y = [], p["*"]
                    while y != "*":
                        w.append(y)
                        y = p[y]
                    head, segs = cut_word(tuple(w), V)
                    rest_p = {x: z for x, z in p.items() if x != "*" and x not in w}
                    rest, g, ls = cut_perm(rest_p, [v for v in V if v in rest_p])
                    lost = sorted(g)  # markers on cycles other than the primary's
                    check(set(lost) | {y for y, _ in segs} == set(V), "W3 decode: every marker used or lost")
                    seen.add((head, segs, freeze(rest), freeze(g), freeze(ls)))
                    # reconstruct
                    word = glue_word(head, segs)
                    q = glue_back(g, ls, rest)
                    chain = ("*",) + word + ("*",)
                    for a, b in zip(chain, chain[1:]):
                        q[a] = b
                    check(q == p, "W3 decode inverse")
                check(len(seen) == math.factorial(n + k + 1), "W3 decode bijection")
        # marked rows: S x P = S . S(X.L(X))
        U = list(range(n))
        if n <= 6:
            seen = set()
            for p in all_perms(U):
                for r in range(n + 1):
                    for M in itertools.combinations(U, r):
                        g, ls, rest = cut(p, list(M))
                        q = glue_back(g, ls, rest)
                        check(q == p, "W3 marked-row inverse")
                        seen.add((freeze(g), freeze(ls), freeze(rest)))
            check(len(seen) == math.factorial(n) * 2 ** n, "W3 marked-row bijection")


def series_coeffs_inv(a, N):
    """1/(1 - a(x)) for a(0) = 0, coefficients up to N."""
    out = [Fraction(0)] * (N + 1)
    out[0] = Fraction(1)
    for m in range(1, N + 1):
        out[m] = sum(a[j] * out[m - j] for j in range(1, m + 1))
    return out


def w3_bounded(maxn=6):
    """(perm, marked set) with every marked segment of length <= m (head + following unmarked):
    egf 1/(1-x) * 1/(1 - x(1-x^m)/(1-x))."""
    N = maxn
    for m in range(1, 4):
        a = [Fraction(0)] + [Fraction(1) if j <= m else Fraction(0) for j in range(1, N + 1)]
        inv = series_coeffs_inv(a, N)
        egf = [sum(inv[:j + 1]) for j in range(N + 1)]  # times 1/(1-x)
        for n in range(N + 1):
            U = list(range(n))
            cnt = 0
            for p in all_perms(U):
                for r in range(n + 1):
                    for M in itertools.combinations(U, r):
                        _, ls, _ = cut(p, list(M))
                        if all(1 + len(s) <= m for s in ls.values()):
                            cnt += 1
            check(cnt == egf[n] * math.factorial(n), f"W3 bounded segments m={m} n={n}")


# ---------------------------------------------------------------- W4: Burnside rings

def pmul(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def pinv(a):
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
                y = pmul(x, g)
                if y not in G:
                    G.add(y)
                    new.append(y)
        frontier = new
    return frozenset(G)


class Sym:
    def __init__(self, n):
        self.n = n
        self.els = list(itertools.permutations(range(n)))
        subs = {closure([], n)}
        queue = [closure([], n)]
        while queue:
            Hs = queue.pop()
            for g in self.els:
                if g in Hs:
                    continue
                K = closure(list(Hs) + [g], n) if len(Hs) < 8 else closure(self._gens(Hs) + [g], n)
                if K not in subs:
                    subs.add(K)
                    queue.append(K)
        self.subs = subs
        self.canon = {}
        reps = {}
        for Hs in subs:
            c = min(tuple(sorted(pmul(pmul(g, h), pinv(g)) for h in Hs)) for g in self.els)
            self.canon[Hs] = c
            reps.setdefault(c, Hs)
        self.reps = sorted(reps.values(), key=lambda K: (len(K), sorted(K)))
        self.index = {self.canon[K]: i for i, K in enumerate(self.reps)}
        # marks table: M[i][j] = |Fix_{H_i}(S_n / K_j)|
        r = len(self.reps)
        self.M = [[0] * r for _ in range(r)]
        for i, Hs in enumerate(self.reps):
            for j, K in enumerate(self.reps):
                cnt = sum(1 for g in self.els if all(pmul(pmul(pinv(g), h), g) in K for h in Hs))
                self.M[i][j] = cnt // len(K)

    @staticmethod
    def _gens(Hs):
        gens, cur = [], frozenset([next(iter(Hs))])
        n = len(next(iter(Hs)))
        cur = closure([], n)
        for h in sorted(Hs):
            if h not in cur:
                gens.append(h)
                cur = closure(gens, n)
        return gens

    def cls(self, Hs):
        return self.index[self.canon[frozenset(Hs)]]

    def coeffs(self, marks):
        """solve marks = sum_j c_j M[.][j]; M is triangular in a size-sorted order."""
        r = len(self.reps)
        A = [[Fraction(self.M[i][j]) for j in range(r)] + [Fraction(marks[i])] for i in range(r)]
        for col in range(r):
            piv = next(i for i in range(col, r) if A[i][col] != 0)
            A[col], A[piv] = A[piv], A[col]
            for i in range(r):
                if i != col and A[i][col] != 0:
                    f = A[i][col] / A[col][col]
                    A[i] = [a - f * b for a, b in zip(A[i], A[col])]
        return [A[i][r] / A[i][i] for i in range(r)]


def restrict_sub(Hs, keep):
    """H acting on the H-invariant set `keep` (sorted), relabelled 0..len-1 order-preservingly."""
    pos = {x: i for i, x in enumerate(keep)}
    return frozenset(tuple(pos[h[x]] for x in keep) for h in Hs)


def fixed_points(Hs, n):
    return [x for x in range(n) if all(h[x] == x for h in Hs)]


SYMS = {}


def sym(n):
    if n not in SYMS:
        SYMS[n] = Sym(n)
    return SYMS[n]


def marks_of(species_marks, n):
    """species_marks: function(H frozenset in S_n) -> |Fix_H|; returns marks at class reps."""
    return [species_marks(H) for H in sym(n).reps]


def mark_at(Gmarks, n, Hs):
    """mark of an S_n-set (given by marks at reps) at an arbitrary subgroup."""
    return Gmarks[n][sym(n).cls(Hs)] if n > 0 else Gmarks[0][0]


def product_marks(F, G, n):
    """marks of (F.G)_n at reps: sum over H-invariant splits A + B of [n] (A for F)."""
    out = []
    for Hs in sym(n).reps:
        tot = 0
        for r in range(n + 1):
            for A in itertools.combinations(range(n), r):
                Aset = set(A)
                if any(h[a] not in Aset for h in Hs for a in A):
                    continue
                B = [x for x in range(n) if x not in Aset]
                fa = F(len(A), restrict_sub(Hs, list(A)))
                gb = G(len(B), restrict_sub(Hs, B))
                tot += fa * gb
        out.append(tot)
    return out


def S0():  # S_0 as a one-element group
    return frozenset([()])


def L_mark(n, Hs):
    return math.factorial(n) if len(Hs) == 1 else 0


def X_mark(n, Hs):
    return 1 if n == 1 else 0


def E_mark(n, Hs):
    return 1


def Sp_mark(n, Hs):  # permutations under conjugation: centraliser size
    if n == 0:
        return 1
    return sum(1 for p in sym(n).els if all(pmul(pmul(h, p), pinv(h)) == p for h in Hs))


def from_table(T):
    """species-mark function from a dict n -> marks at reps."""
    def f(n, Hs):
        if n == 0:
            return T[0][0]
        return T[n][sym(n).cls(Hs)]
    return f


def deriv_marks(Gm, n):
    """marks of G' in degree n-1 at reps of S_{n-1}: H embedded fixing the last point."""
    out = []
    for Hs in sym(n - 1).reps if n - 1 > 0 else [S0()]:
        if n - 1 == 0:
            emb = frozenset([(0,)])
        else:
            emb = frozenset(h + (n - 1,) for h in Hs)
        out.append(mark_at(Gm, n, emb) if n > 0 else None)
    return out


def genuine_with(n, total, ok):
    """all nonnegative coefficient vectors over transitive S_n-sets with the given total size,
    filtered by ok(marks)."""
    Sy = sym(n)
    sizes = [math.factorial(n) // len(K) for K in Sy.reps]
    r = len(sizes)
    res = []

    def rec(j, left, coeffs):
        if j == r:
            if left == 0:
                marks = [sum(c * Sy.M[i][jj] for jj, c in enumerate(coeffs)) for i in range(r)]
                if ok(marks):
                    res.append(marks)
            return
        for c in range(left // sizes[j] + 1):
            rec(j + 1, left - c * sizes[j], coeffs + [c])
    rec(0, total, [])
    return res


def w4():
    # tables
    counts = {1: 1, 2: 2, 3: 4, 4: 11, 5: 19}
    for n in range(1, 6):
        check(len(sym(n).reps) == counts[n], f"W4 subgroup classes of S_{n}")
    # kernel of restriction Res: B(S_n) -> B(S_{n-1}), n <= 5
    kdims = {}
    for n in range(1, 6):
        Sy = sym(n)
        rows = []
        for j in range(len(Sy.reps)):
            col = [Sy.M[i][j] for i in range(len(Sy.reps))]
            Gm = {n: col}
            rows.append([mark_at(Gm, n, frozenset(h + (n - 1,) for h in Hs)) if n > 1 else 1
                         for Hs in (sym(n - 1).reps if n > 1 else [None])])
        # rank over Q
        A = [[Fraction(x) for x in row] for row in rows]
        rank, c = 0, 0
        ncols = len(A[0])
        for c in range(ncols):
            piv = next((i for i in range(rank, len(A)) if A[i][c] != 0), None)
            if piv is None:
                continue
            A[rank], A[piv] = A[piv], A[rank]
            for i in range(len(A)):
                if i != rank and A[i][c] != 0:
                    f = A[i][c] / A[rank][c]
                    A[i] = [a - f * b for a, b in zip(A[i], A[rank])]
            rank += 1
        kdims[n] = len(rows) - rank
        check(rank == ncols, f"W4 Res_{n} is rationally onto")
    check(kdims == {1: 0, 2: 1, 3: 2, 4: 7, 5: 8}, f"W4 kernel dims {kdims}")

    # S and L both solve G' = L.G (n <= 5); S != L from degree 2
    for name, F in (("S", Sp_mark), ("L", L_mark)):
        T = {0: [1]}
        for n in range(1, 6):
            T[n] = [F(n, H) for H in sym(n).reps]
        f = from_table(T)
        for n in range(1, 6):
            lhs = [mark_at(T, n, frozenset(h + (n - 1,) for h in Hs)) for Hs in (sym(n - 1).reps if n > 1 else [frozenset([()])])] if n > 1 else [T[1][0]]
            rhs = product_marks(L_mark, f, n - 1) if n > 1 else [1]
            check(lhs == rhs, f"W4 {name}' = L.{name} in degree {n-1}")
    for n in range(2, 6):
        check([Sp_mark(n, H) for H in sym(n).reps] != [L_mark(n, H) for H in sym(n).reps], f"W4 S_{n} != L_{n}")

    # all solutions with G(0) = 1 up to degree 4, by direct search, and the L.Psi description
    sols = [{0: [1]}]
    for n in range(1, 5):
        new = []
        for T in sols:
            f = from_table(T)
            target = product_marks(L_mark, f, n - 1) if n > 1 else [T[0][0]]
            total = target[0]

            def res_ok(m, n=n, target=target):
                Gm = {n: m}
                if n == 1:
                    return m[0] == target[0]
                return [mark_at(Gm, n, frozenset(h + (n - 1,) for h in Hs)) for Hs in sym(n - 1).reps] == target

            # every genuine candidate of this size: check the equivalence with Psi_n in ker Res
            allc = genuine_with(n, total, lambda m: True)
            for m in allc:
                T2 = dict(T)
                T2[n] = m
                f2 = from_table(T2)
                xg = product_marks(X_mark, f2, n)
                psi = [a - b for a, b in zip(m, xg)]  # Psi_n = G_n - X.G_{n-1}
                Pm = {n: psi}
                if n == 1:
                    in_ker = psi[0] == 0
                else:
                    in_ker = all(x == 0 for x in [mark_at(Pm, n, frozenset(h + (n - 1,) for h in Hs)) for Hs in sym(n - 1).reps])
                check(res_ok(m) == in_ker, f"W4 G' = L.G iff (1-X)G has zero derivative, degree {n}")
                if res_ok(m):
                    new.append(T2)
        sols = new
        sols_counts = len(sols)
        print(f"  solutions of G' = L.G, G(0) = 1, through degree {n}: {sols_counts}")
        if n == 2:
            check(sols_counts == 2, "W4 two solutions through degree 2 (L and S)")
    # S and L are among them
    tabS = {n: [Sp_mark(n, H) for H in sym(n).reps] for n in range(1, 5)}
    tabL = {n: [L_mark(n, H) for H in sym(n).reps] for n in range(1, 5)}
    check(any(all(T[n] == tabS[n] for n in range(1, 5)) for T in sols), "W4 S found")
    check(any(all(T[n] == tabL[n] for n in range(1, 5)) for T in sols), "W4 L found")
    # every solution satisfies G'' = 2 L^2 G (the k = 2 cut law follows from k = 1)
    for T in sols:
        f = from_table(T)
        for n in range(2, 5):
            emb = lambda Hs, n=n: frozenset(h + (n - 2, n - 1) for h in Hs) if n > 2 else frozenset([(0, 1)])
            lhs = [mark_at(T, n, emb(Hs)) for Hs in (sym(n - 2).reps if n > 2 else [None])]
            L2 = lambda m, Hs: (m + 1) * L_mark(m, Hs)
            rhs = [2 * x for x in (product_marks(L2, f, n - 2) if n > 2 else [1])]
            check(lhs == rhs, "W4 G'' = 2 L^2 G")
    return len(sols)


# ---------------------------------------------------------------- mutations

def mutations():
    detected = {}
    # M1 wrong glue datum: previous hole instead of next
    H = holes(3)
    U = list(range(2))
    bad = False
    for p in all_perms(U + H):
        g, ls, rest = cut(p, H)
        ginv = {v: k for k, v in g.items()}
        if glue_back(ginv, ls, rest) != p:
            bad = True
            break
    detected["wrong glue datum (previous hole)"] = bad
    # M2 wrong segment order in the list cut
    bad = False
    for w in itertools.permutations([0, 1, "a", "b"]):
        h, segs = cut_word(w, ["a", "b"])
        if glue_word(h, tuple(reversed(segs))) != w:
            bad = True
            break
    detected["reversed segment order"] = bad
    # M3 wrong cut species: E in place of L (S' = E.S is false)
    T = {0: [1]}
    for n in range(1, 4):
        T[n] = [Sp_mark(n, Hs) for Hs in sym(n).reps]
    f = from_table(T)
    lhs = [mark_at(T, 3, frozenset(h + (2,) for h in Hs)) for Hs in sym(2).reps]
    detected["E in place of L in the cut law"] = lhs != product_marks(E_mark, f, 2)
    # M4 wrong kernel description: (1 + X)G in place of (1 - X)G
    n = 2
    Tb = {0: [1], 1: [1]}
    bad = False
    for m in genuine_with(2, 2, lambda m: True):
        T2 = dict(Tb); T2[2] = m
        xg = product_marks(X_mark, from_table(T2), 2)
        psi = [a + b for a, b in zip(m, xg)]
        in_ker = all(x == 0 for x in [mark_at({2: psi}, 2, frozenset(h + (1,) for h in Hs)) for Hs in sym(1).reps])
        target = product_marks(L_mark, from_table(Tb), 1)
        ok = [mark_at({2: m}, 2, frozenset(h + (1,) for h in Hs)) for Hs in sym(1).reps] == target
        if ok != in_ker:
            bad = True
    detected["(1 + X) in place of (1 - X)"] = bad
    for k, v in detected.items():
        check(v, f"mutation not detected: {k}")
    return detected


if __name__ == "__main__":
    import time
    t0 = time.time()
    print("W1, W2 ..."); w1_w2()
    print("W2 weighted ..."); w2_weighted()
    print("W3 ..."); w3()
    print("W3 bounded ..."); w3_bounded()
    print("W4 ...")
    nsol = w4()
    det = mutations()
    print(f"mutations detected: {sum(det.values())}/{len(det)}")
    print(f"checks: {CHECKS}, failures: {len(FAILS)}, time {time.time() - t0:.1f}s")
    for f in FAILS[:20]:
        print("FAIL", f)
    sys.exit(1 if FAILS else 0)
