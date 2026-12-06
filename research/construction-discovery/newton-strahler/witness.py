#!/usr/bin/env python3
"""Finite checks for library/laws/newton-iteration-strahler.md.

Checks are numbered by record section. Every check prints PASS/FAIL; the script
exits non-zero on any failure. Pure Python 3 standard library.

Notation: an R-tree on a label set U is (root, children) where children is an
R-structure on the set of child subtrees (each child an R-tree on a block of
U - {root}). R is given by an allowed set of arities K and a kind, 'set' (E_K)
or 'list' (L_K). Two-sort trees for Y = H(X, Y) use nodes with a (possibly
empty) set of X-labels and an R-structure on child subtrees.
"""
import itertools, random, sys
from fractions import Fraction
from functools import lru_cache
from math import factorial

FAILS = 0
def check(name, ok, info=""):
    global FAILS
    if not ok:
        FAILS += 1
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + info) if info else ""))

# ---------------------------------------------------------------------------
# Partitions and permutations
# ---------------------------------------------------------------------------
def partitions(n, maxp=None):
    if maxp is None: maxp = n
    if n == 0:
        yield (); return
    for k in range(min(n, maxp), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest

def zee(lam):
    from collections import Counter
    z = 1
    for k, m in Counter(lam).items():
        z *= k**m * factorial(m)
    return z

def perm_of_type(lam):
    """A permutation of range(n) (as dict) with cycle type lam."""
    s, i = {}, 0
    for k in lam:
        cyc = list(range(i, i + k))
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            s[a] = b
        i += k
    return s

# ---------------------------------------------------------------------------
# Cycle index series truncated at total degree N: dict partition -> Fraction
# ---------------------------------------------------------------------------
class Z:
    def __init__(self, N, d=None):
        self.N, self.d = N, {k: v for k, v in (d or {}).items() if v != 0}
    @staticmethod
    def deg(lam): return sum(lam)
    def __add__(s, o):
        d = dict(s.d)
        for k, v in o.d.items(): d[k] = d.get(k, 0) + v
        return Z(s.N, d)
    def __neg__(s): return Z(s.N, {k: -v for k, v in s.d.items()})
    def __sub__(s, o): return s + (-o)
    def __mul__(s, o):
        if not isinstance(o, Z):
            return Z(s.N, {k: v * o for k, v in s.d.items()})
        d = {}
        for a, x in s.d.items():
            da = sum(a)
            for b, y in o.d.items():
                if da + sum(b) <= s.N:
                    k = tuple(sorted(a + b, reverse=True))
                    d[k] = d.get(k, 0) + x * y
        return Z(s.N, d)
    __rmul__ = __mul__
    def __eq__(s, o): return (s - o).d == {}
    def trunc(s, n): return Z(s.N, {k: v for k, v in s.d.items() if sum(k) <= n})
    def scale(s, k):  # g_k: multiply every variable index by k
        return Z(s.N, {tuple(k * i for i in lam): v for lam, v in s.d.items() if k * sum(lam) <= s.N})
    def d1(s):  # d/dp1
        d = {}
        for lam, v in s.d.items():
            m = lam.count(1)
            if m:
                l = list(lam); l.remove(1)
                d[tuple(l)] = d.get(tuple(l), 0) + v * m
        return Z(s.N, d)
    def const(s): return s.d.get((), 0)
    def mindeg(s): return min((sum(k) for k in s.d), default=None)

def one(N): return Z(N, {(): Fraction(1)})
def p(N, i): return Z(N, {(i,): Fraction(1)})

def inv_one_minus(g):
    """1/(1-g) for g with zero constant term."""
    assert g.const() == 0
    r, term = one(g.N), one(g.N)
    for _ in range(g.N):
        term = term * g
        if not term.d: break
        r = r + term
    return r

def plethysm(f, g):
    """f o g for g with zero constant term (bll-2013 Def. 2.16, p. 39)."""
    assert g.const() == 0
    N = f.N
    gk = {}
    res = Z(N)
    powcache = {}
    def gpow(k, m):
        if (k, m) not in powcache:
            if k not in gk: gk[k] = g.scale(k)
            powcache[(k, m)] = one(N) if m == 0 else gpow(k, m - 1) * gk[k]
        return powcache[(k, m)]
    from collections import Counter
    for lam, c in f.d.items():
        t = one(N) * c
        for k, m in Counter(lam).items():
            t = t * gpow(k, m)
            if not t.d: break
        res = res + t
    return res

def Z_EK(N, K):
    """Cycle index of E_K = sum_{k in K} E_k (h_k = sum p_lam / z_lam)."""
    d = {}
    for k in K:
        if k > N: continue
        for lam in partitions(k):
            d[lam] = d.get(lam, 0) + Fraction(1, zee(lam))
    return Z(N, d)

def Z_LK(N, K):
    return Z(N, {(1,) * k: Fraction(1) for k in K if k <= N})

def Z_R(N, kind, K):
    return Z_EK(N, K) if kind == 'set' else Z_LK(N, K)

# ---------------------------------------------------------------------------
# Labelled R-trees, transport, Strahler number
# ---------------------------------------------------------------------------
def set_partitions(items):
    items = list(items)
    if not items:
        yield []; return
    first, rest = items[0], items[1:]
    for part in set_partitions(rest):
        yield [[first]] + part
        for i in range(len(part)):
            yield part[:i] + [[first] + part[i]] + part[i + 1:]

class RTrees:
    """R-enriched rooted trees: solution of A = X . R(A)."""
    def __init__(self, kind, K):
        self.kind, self.K = kind, frozenset(K)
    def mk(self, root, kids):
        return (root, frozenset(kids) if self.kind == 'set' else tuple(kids))
    @lru_cache(maxsize=None)
    def trees(self, U):
        U = tuple(sorted(U)); out = []
        for i, r in enumerate(U):
            rest = U[:i] + U[i + 1:]
            for part in set_partitions(rest):
                if len(part) not in self.K: continue
                for combo in itertools.product(*[self.trees(tuple(b)) for b in part]):
                    if self.kind == 'set':
                        out.append(self.mk(r, combo))
                    else:
                        for perm in itertools.permutations(combo):
                            out.append(self.mk(r, perm))
        return tuple(out)
    def kids(self, t): return list(t[1])
    def relabel(self, t, s):
        return self.mk(s[t[0]], [self.relabel(c, s) for c in t[1]])
    def size(self, t): return 1 + sum(self.size(c) for c in t[1])
    def height(self, t): return 1 + max((self.height(c) for c in t[1]), default=0)
    def strahler(self, t):
        ss = sorted((self.strahler(c) for c in t[1]), reverse=True)
        if not ss: return 1
        return ss[0] + 1 if len(ss) > 1 and ss[1] == ss[0] else ss[0]
    # one-hole context: replace child c by HOLE
    def with_hole(self, t, c):
        kids = list(t[1]); j = kids.index(c); kids[j] = 'HOLE'
        return (t[0], frozenset(kids) if self.kind == 'set' else tuple(kids))
    def fill(self, ctx, c):
        kids = [c if k == 'HOLE' else k for k in ctx[1]]
        return self.mk(ctx[0], kids)

def cycle_index_of(trees_by_n, pred, N):
    """Cycle index (deg <= N) of the subspecies {t : pred(t)} from fixed points."""
    d = {}
    for n in range(N + 1):
        for lam in partitions(n):
            s = perm_of_type(lam)
            fix = sum(1 for t in trees_by_n[n] if pred(t) and T.relabel(t, s) == t)
            if fix:
                d[lam] = d.get(lam, 0) + Fraction(fix, zee(lam))
    return Z(N, d)

# ---------------------------------------------------------------------------
# Unlabelled series: Z_R(f(x), f(x^2), ...) for power series lists
# ---------------------------------------------------------------------------
def ps_mul(a, b, M):
    c = [0] * (M + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(0, M + 1 - i):
                if b[j]: c[i + j] += x * b[j]
    return c

def ps_sub_xk(f, k, M):
    g = [0] * (M + 1)
    for i, x in enumerate(f):
        if i * k <= M: g[i * k] = x
    return g

def ps_inv(a, M):  # a[0] == 1
    b = [Fraction(0)] * (M + 1); b[0] = Fraction(1) / a[0]
    for n in range(1, M + 1):
        b[n] = -sum(a[i] * b[n - i] for i in range(1, n + 1)) / a[0]
    return b

def ps_exp(a, M):  # a[0] == 0
    b = [Fraction(0)] * (M + 1); b[0] = Fraction(1)
    da = [i * a[i] for i in range(M + 1)]
    for n in range(1, M + 1):
        b[n] = sum(da[i] * b[n - i] for i in range(1, n + 1)) / n
    return b

def eval_ZR(kind, K, f, M, deriv=False):
    """Z_R(f(x), f(x^2), ...) or (d/dp1 Z_R)(...) as a power series to x^M.
    kind 'set' with K = 'all' means E; K finite set of arities otherwise."""
    if kind == 'set' and K == 'all':
        s = [Fraction(0)] * (M + 1)
        for k in range(1, M + 1):
            fk = ps_sub_xk(f, k, M)
            for i in range(M + 1): s[i] += Fraction(fk[i], k)
        return ps_exp(s, M)                       # E' = E
    if kind == 'list' and K == 'all':
        r = ps_inv([1 - f[0]] + [-x for x in f[1:]], M)
        return ps_mul(r, r, M) if deriv else r    # L' = L^2
    tot = [Fraction(0)] * (M + 1)
    for k in K:
        kk = k - 1 if deriv else k
        if kk < 0: continue
        mult = k if (deriv and kind == 'list') else 1
        if kind == 'list':
            term = [Fraction(1)] + [Fraction(0)] * M
            for _ in range(kk): term = ps_mul(term, f, M)
        else:  # h_kk in power sums evaluated at f(x^i)
            term = [Fraction(0)] * (M + 1)
            for lam in partitions(kk):
                t = [Fraction(1)] + [Fraction(0)] * M
                for i in lam: t = ps_mul(t, ps_sub_xk(f, i, M), M)
                for i in range(M + 1): term[i] += Fraction(t[i]) / zee(lam)
        for i in range(M + 1): tot[i] += mult * term[i]
    return tot

def unl_newton_step(kind, K, b, M):
    """B -> B + (x R(B) - B) / (1 - x R'(B)) on unlabelled (type) series."""
    xR = [0] + eval_ZR(kind, K, b, M)[:M]
    xRp = [0] + eval_ZR(kind, K, b, M, deriv=True)[:M]
    delta = [xR[i] - b[i] for i in range(M + 1)]
    den = ps_inv([1] + [-v for v in xRp[1:]], M)
    q = ps_mul(den, delta, M)
    return [b[i] + q[i] for i in range(M + 1)]

def unl_plain_step(kind, K, b, M):
    return [0] + eval_ZR(kind, K, b, M)[:M]

# ===========================================================================
if __name__ == '__main__':
    random.seed(20261206)
    SPECS = [  # name, kind, K (finite for enumeration), j, i
        ('E (rooted trees)', 'set', range(0, 8), 2, 1),
        ('L (plane trees)', 'list', range(0, 8), 2, 1),
        ('1+E2 (binary, unordered)', 'set', (0, 2), 2, 2),
        ('1+X+E2', 'set', (0, 1, 2), 2, 1),
        ('1+E3 (ternary)', 'set', (0, 3), 3, 3),
        ('1+X+E3', 'set', (0, 1, 3), 3, 1),
        ('1+L2 (binary, ordered)', 'list', (0, 2), 2, 2),
        ('1+X (degree <= 1)', 'set', (0, 1), None, 1),
    ]
    NMAX = {'E (rooted trees)': 6, 'L (plane trees)': 6}
    # §2-§3 structural checks on labelled trees ---------------------------------
    for name, kind, K, j, i_ in SPECS:
        T = RTrees(kind, K)
        n_max = NMAX.get(name, 7)
        trees = {n: T.trees(tuple(range(n))) for n in range(n_max + 1)}
        allt = [t for n in range(1, n_max + 1) for t in trees[n]]
        class _St(dict):
            def __missing__(self, t):
                v = self[t] = T.strahler(t); return v
        st = _St()
        # hereditary subspecies to test the spine decomposition on
        Bs = {
            'Strahler<=1': lambda t: st[t] <= 1,
            'Strahler<=2': lambda t: st[t] <= 2,
            'height<=2': lambda t: T.height(t) <= 2,
            'size<=3': lambda t: T.size(t) <= 3,
            'empty': lambda t: False,
        }
        for bname, inB in Bs.items():
            ok_bij, ok_nat, ok_her, ok_typeN = True, True, True, True
            for t in allt:
                if inB(t) and not all(inB(c) for c in T.kids(t)):
                    ok_her = False
            for t in allt:
                if inB(t): continue
                # spine
                ctxs, cur = [], t
                while True:
                    dk = [c for c in T.kids(cur) if not inB(c)]
                    if len(dk) == 1:
                        ctxs.append(T.with_hole(cur, dk[0])); cur = dk[0]
                    else:
                        break
                typ = 'N' if len(dk) == 0 else 'Q'
                # inverse: refill
                r = cur
                for c in reversed(ctxs): r = T.fill(c, r)
                if r != t: ok_bij = False
                # every context's other children lie in B
                for c in ctxs:
                    if not all(inB(k) for k in c[1] if k != 'HOLE'): ok_bij = False
                # naturality: transport commutes with the decomposition
                lab = sorted(set(sum(([x[0]] for x in [t]), [])) )
                n = T.size(t)
                perm = list(range(n)); random.shuffle(perm); s = dict(enumerate(perm))
                t2 = T.relabel(t, s)
                ctxs2, cur2 = [], t2
                while True:
                    dk2 = [c for c in T.kids(cur2) if not inB(c)]
                    if len(dk2) == 1:
                        ctxs2.append(T.with_hole(cur2, dk2[0])); cur2 = dk2[0]
                    else: break
                if cur2 != T.relabel(cur, s) or len(ctxs2) != len(ctxs): ok_nat = False
                # Theorem S: for B = Strahler<=k, type N  <=>  Strahler == k+1
                if bname.startswith('Strahler'):
                    k = int(bname[-1])
                    if (typ == 'N') != (st[t] == k + 1): ok_typeN = False
            check(f"§2 hereditary [{name}; B={bname}]", ok_her)
            check(f"§2 spine decomposition inverts and is natural [{name}; B={bname}; n<={n_max}]", ok_bij and ok_nat)
            if bname.startswith('Strahler'):
                check(f"§3 N(Strahler<=k) = Strahler<=k+1, structure level [{name}; k={bname[-1]}]", ok_typeN)
        # §3 cycle index: Newton formula vs direct fixed-point count ---------------
        N = n_max
        ZR = Z_R(N, kind, [k for k in K if k <= N])
        ZRp = ZR.d1()
        X = p(N, 1)
        Bk = Z(N)
        Hk = Z(N)
        for k in range(1, 4):
            newB = Bk + inv_one_minus(X * plethysm(ZRp, Bk)) * (X * plethysm(ZR, Bk) - Bk)
            Hk = X * plethysm(ZR, Hk)
            direct = cycle_index_of(trees, lambda t, k=k: (T.size(t) == 0) or st.get(t, 0) <= k, N)
            directH = cycle_index_of(trees, lambda t, k=k: T.height(t) <= k if T.size(t) else False, N)
            check(f"§3 Z(Newton iterate B_{k}) = Z(Strahler<={k}) [{name}; deg<={N}]", newB == direct)
            check(f"§4 Z(plain iterate C_{k}) = Z(height<={k}) [{name}; deg<={N}]", Hk == directH)
            Bk = newB
        # §2 identity A = N(B) + L(XR'(B)).Q(B) checked by cycle index of the remainder
        zA = cycle_index_of(trees, lambda t: T.size(t) > 0, N)
        for bname in ('size<=3', 'height<=2'):
            inB = Bs[bname]
            zB = cycle_index_of(trees, lambda t: T.size(t) > 0 and inB(t), N)
            zN = zB + inv_one_minus(X * plethysm(ZRp, zB)) * (X * plethysm(ZR, zB) - zB)
            # direct Q-type count: trees whose spine ends with >= 2 non-B children
            def isQ(t):
                if T.size(t) == 0 or inB(t): return False
                cur = t
                while True:
                    dk = [c for c in T.kids(cur) if not inB(c)]
                    if len(dk) != 1: return len(dk) >= 2
                    cur = dk[0]
            zQtype = cycle_index_of(trees, isQ, N)
            check(f"§2 Z_A = Z_N(B) + Z(remainder) with N(B) from the formula [{name}; B={bname}]", zA == zN + zQtype)
    # §5 contact orders on unlabelled series up to x^M --------------------------
    M = 40
    UNL = [  # name, kind, K for series, j, i
        ('E', 'set', 'all', 2, 1), ('L', 'list', 'all', 2, 1),
        ('1+E2', 'set', (0, 2), 2, 2), ('1+X+E2', 'set', (0, 1, 2), 2, 1),
        ('1+E3', 'set', (0, 3), 3, 3), ('1+X+E3', 'set', (0, 1, 3), 3, 1),
        ('1+E2+E4', 'set', (0, 2, 4), 2, 2), ('1+E5', 'set', (0, 5), 5, 5),
        ('1+X', 'set', (0, 1), None, 1),
    ]
    for name, kind, K, j, i_ in UNL:
        A = [Fraction(0)] * (M + 1)
        for _ in range(M + 1): A = unl_plain_step(kind, K, A, M)
        b, c = [Fraction(0)] * (M + 1), [Fraction(0)] * (M + 1)
        okN, okP, seen = True, True, []
        for k in range(1, 6):
            b = unl_newton_step(kind, K, b, M)
            c = unl_plain_step(kind, K, c, M)
            cN = next((n - 1 for n in range(M + 1) if b[n] != A[n]), None)
            cP = next((n - 1 for n in range(M + 1) if c[n] != A[n]), None)
            predN = None if j is None else j * (2**k - 1)
            predP = k * i_ if j is not None or i_ else None
            if predN is not None and predN >= M: predN = None  # beyond range
            if j is None: predP = None if K == (0, 1) else predP
            if cN != predN: okN = False
            if predP is not None and predP < M and cP != predP: okP = False
            if any(v < 0 for v in b): okN = False
            seen.append((cN, cP))
        check(f"§5 Newton contact order = j(2^k-1), plain = k*i [{name}; series to x^{M}]", okN and okP, str(seen))
    # rooted trees: Newton-type unlabelled counts reach A000081 (checked against fixed point)
    A = [Fraction(0)] * 32
    for _ in range(32): A = unl_plain_step('set', 'all', A, 31)
    known = [0, 1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842, 4766, 12486, 32973, 87811, 235381]
    check("§5 unlabelled rooted trees (plain iteration) agree with tabulated values to n=16",
          [int(v) for v in A[:17]] == known)
    b = [Fraction(0)] * 32
    for k in range(4): b = unl_newton_step('set', 'all', b, 31)
    fd = next((n for n in range(32) if b[n] != A[n]), None)
    check("§5 four Newton steps give unlabelled rooted trees exactly to n=30 and not at n=31", fd == 31, f"first difference at n={fd}")
    # §6 two-sort Y = H(X,Y): binary/phylogenetic trees by leaves ---------------
    def two_sort(Hsupp, nmax):
        """Hsupp: set of (p, q, kind) node types: p X-labels, q children, kind 'set'.
        Returns dict n -> list of trees; tree = (frozenset(Xlabels), frozenset(children))."""
        memo = {}
        def trees(U):
            U = frozenset(U)
            if U in memo: return memo[U]
            out = []
            Ul = sorted(U)
            for (pp, qq) in Hsupp:
                for labs in itertools.combinations(Ul, pp):
                    rest = [u for u in Ul if u not in labs]
                    if qq == 0:
                        if not rest: out.append((frozenset(labs), frozenset()))
                        continue
                    for part in set_partitions(rest):
                        if len(part) != qq: continue
                        for combo in itertools.product(*[trees(b) for b in part]):
                            out.append((frozenset(labs), frozenset(combo)))
            memo[U] = out
            return out
        return {n: trees(range(n)) for n in range(1, nmax + 1)}
    def st2(t):
        ss = sorted((st2(c) for c in t[1]), reverse=True)
        if not ss: return 1
        return ss[0] + 1 if len(ss) > 1 and ss[1] == ss[0] else ss[0]
    def m_seq(Hsupp, kmax):
        m1 = min(pp for pp, qq in Hsupp if qq == 0)
        cc = min(pp + (qq - 2) * m1 for pp, qq in Hsupp if qq >= 2)
        return [None] + [2**(k - 1) * (m1 + cc) - cc for k in range(1, kmax + 1)]
    for hname, Hsupp, nmax in [('X+E2(Y)', {(1, 0), (0, 2)}, 8),
                               ('X+E2(Y)+E3(Y)', {(1, 0), (0, 2), (0, 3)}, 7),
                               ('X+E3(Y)', {(1, 0), (0, 3)}, 9),
                               ('X+X.E2(Y)', {(1, 0), (1, 2)}, 9),
                               ('X^2+X.E2(Y)+E3(Y)', {(2, 0), (1, 2), (0, 3)}, 10)]:
        tr = two_sort(Hsupp, nmax)
        ms = m_seq(Hsupp, 5)
        ok = True
        for k in range(1, 5):
            first = next((n for n in range(1, nmax + 1) if any(st2(t) >= k for t in tr[n])), None)
            if first is not None and first != ms[k]: ok = False
            if first is None and ms[k] <= nmax: ok = False
        # Newton = Strahler at the structure level, via spine type for B = Strahler<=k
        for k in (1, 2):
            for n in range(1, nmax + 1):
                for t in tr[n]:
                    if st2(t) <= k: continue
                    cur = t
                    while True:
                        dk = [c for c in cur[1] if st2(c) > k]
                        if len(dk) != 1: break
                        cur = dk[0]
                    if (len(dk) == 0) != (st2(t) == k + 1): ok = False
        check(f"§6 two-sort {hname}: min size of Strahler-k structure = 2^(k-1)(m1+c)-c and Newton = Strahler (n<={nmax})", ok,
              str(ms[1:5]))
    # §7 failure: non-hereditary B (homogeneous parts A_d of rooted trees) ----------
    N = 8
    ZR = Z_EK(N, range(0, N + 1)); X = p(N, 1)
    zA = Z(N)
    for _ in range(N + 1): zA = X * plethysm(ZR, zA)
    res = {}
    for deg in (2, 3):
        zB = Z(N, {l: v for l, v in zA.d.items() if sum(l) == deg})
        delta = X * plethysm(ZR, zB) - zB
        NB = zB + inv_one_minus(X * plethysm(ZR.d1(), zB)) * delta
        res[deg] = (sorted(l for l, v in delta.d.items() if v < 0), {l: v for l, v in NB.d.items() if v < 0})
    check("§7 B = A_2 (trees on 2 vertices, not hereditary): X.R(B) - B has negative coefficients, N(B) has none to degree 8",
          bool(res[2][0]) and not res[2][1], str(res[2]))
    check("§7 B = A_3 (trees on 3 vertices, not hereditary): N(B) has coefficient -1/8 at p1^3 p2^2, so it is no species",
          res[3][1] == {(2, 2, 1, 1, 1): Fraction(-1, 8)}, str(res[3][1]))
    # §8 ordinary Newton on the cycle-index equation differs from species Newton --
    N = 6
    ZR = Z_EK(N, range(0, N + 1)); X = p(N, 1)
    zS = Z(N); zO = Z(N)
    diff_at = None
    for k in range(1, 3):
        zS = zS + inv_one_minus(X * plethysm(ZR.d1(), zS)) * (X * plethysm(ZR, zS) - zS)
        # Frechet derivative of Phi(z) = x1 Z_R o z - z in direction delta:
        #   x1 * sum_i (d_i Z_R) o z * delta_i - delta; solve the linear equation by iteration
        F = X * plethysm(ZR, zO) - zO
        def dZR_i(i):
            d = {}
            for lam, v in ZR.d.items():
                m = lam.count(i)
                if m:
                    l = list(lam); l.remove(i); d[tuple(l)] = d.get(tuple(l), 0) + v * m
            return Z(N, d)
        coeffs = {i: X * plethysm(dZR_i(i), zO) for i in range(1, N + 1)}
        delta = Z(N)
        for _ in range(N + 2):
            lin = Z(N)
            for i, cf in coeffs.items(): lin = lin + cf * delta.scale(i)
            delta = F + lin
        zO = zO + delta
        if not (zO == zS) and diff_at is None:
            diff_at = (k, min(sum(l) for l in (zO - zS).d))
    check("§8 ordinary Newton on the cycle-index equation gives different iterates from the species Newton step (rooted trees)",
          diff_at is not None, f"first differ at step {diff_at}")
    print(f"\n{FAILS} failure(s)")
    sys.exit(1 if FAILS else 0)
