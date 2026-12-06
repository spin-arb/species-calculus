#!/usr/bin/env python3
"""Finite witness for bll-2013 §3.1 weighted species: Exercises 3.1-3.6, 3.8, 3.9 (and the formulas
(3.5)-(3.12) of Examples 3.12-3.16 they ask about).

Everything is brute force over labelled structures on [n] = {0..n-1}, compared exactly (Fraction
coefficients, symbolic weight parameters) with closed formulas. No source text is reproduced.
Parameter names: a = alpha, t, s, l = lambda, y = the Laguerre variable (the source's x), and the
series variable is x (labelled / type series) or x1, x2, ... (cycle index series).

Run: python3 witness.py   (about a minute).  Prints one line per section and a final tally.
"""
import sys
from fractions import Fraction
from itertools import permutations, product, combinations
from math import factorial, gcd
from poly import P, sexp, slog1m_inv, spow_inv1m, rising, binom, mdeg

sys.setrecursionlimit(10000)
CHECKS = 0
FAIL = []


def check(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAIL.append(label)
        print('FAIL', label)


a, t, s, l, y = (P.var(v) for v in 'atsly')
X = P.var('x')


def xi(i):
    return P.var(f'x{i}')


# ---------------------------------------------------------------- combinatorial helpers
def partitions(n, maxp=None):
    if maxp is None:
        maxp = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxp), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def ctype(p):
    """cycle type of a permutation (tuple image list) as dict length->count"""
    n = len(p)
    seen = [False] * n
    ct = {}
    for i in range(n):
        if not seen[i]:
            L = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                L += 1
            ct[L] = ct.get(L, 0) + 1
    return ct


def rep(lam):
    """a permutation of [n] with cycle type lam (partition tuple)"""
    p = []
    start = 0
    for k in lam:
        for i in range(k):
            p.append(start + (i + 1) % k)
        start += k
    return tuple(p)


def zee(lam):
    r = 1
    for k in set(lam):
        m = lam.count(k)
        r *= k ** m * factorial(m)
    return r


def phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)


def nu(k, w):
    """nu_k(w) = (1/k) sum_{d|k} phi(d) w^{k/d}"""
    return sum(((w ** (k // d)) * phi(d) for d in range(1, k + 1) if k % d == 0), P()) * Fraction(1, k)


def omega(k, w):
    return sum(((w ** (k // d)) * phi(d) for d in range(1, k + 1) if k % d == 0), P())


def conj_fun(f, sg):
    """transport of an endofunction / permutation / partial map along sigma: sigma f sigma^-1"""
    n = len(f)
    q = [None] * n
    for i in range(n):
        q[sg[i]] = None if f[i] is None else sg[f[i]]
    return tuple(q)


def cycles_of_fun(f):
    """number of cycles of the functional digraph of a (partial) endofunction given as tuple"""
    n = len(f)
    color = [0] * n
    cyc = 0
    for i in range(n):
        path = []
        j = i
        while j is not None and color[j] == 0:
            color[j] = 1
            path.append(j)
            j = f[j]
        if j is not None and color[j] == 1:
            cyc += 1
        for v in path:
            color[v] = 2
    return cyc


def recurrent(f):
    n = len(f)
    S = set(range(n))
    for _ in range(n):
        S = {f[i] for i in S}
    return len(S)


def set_partitions(elems):
    elems = list(elems)
    if not elems:
        yield []
        return
    first, rest = elems[0], elems[1:]
    for sp in set_partitions(rest):
        yield [[first]] + sp
        for i in range(len(sp)):
            yield sp[:i] + [[first] + sp[i]] + sp[i + 1:]


# ---------------------------------------------------------------- generic weighted species machinery
class WSpecies:
    def __init__(self, name, enum, transport, weight):
        self.name, self.enum, self.transport, self.weight = name, enum, transport, weight
        self.cache = {}

    def structs(self, n):
        if n not in self.cache:
            self.cache[n] = [(st, self.weight(st)) for st in self.enum(n)]
        return self.cache[n]

    def labelled(self, n):
        return sum((w for _, w in self.structs(n)), P())

    def fix(self, lam):
        n = sum(lam)
        sg = rep(lam)
        return sum((w for st, w in self.structs(n) if self.transport(st, sg) == st), P())

    def Z(self, N):
        r = P()
        for n in range(N + 1):
            for lam in partitions(n):
                mono = P.const(1)
                for k in lam:
                    mono = mono * xi(k)
                r = r + mono * self.fix(lam) * Fraction(1, zee(lam))
        return r


def to_labelled(Z, N):
    r = Z
    for i in range(2, N + 1):
        r = r.subs(f'x{i}', 0)
    return r.subs('x1', X)


def to_type(Z, N):
    r = Z
    for i in range(1, N + 1):
        r = r.subs(f'x{i}', X ** i)
    return r.trunc(N)


def egf_coeffs(F, N):
    """n! [x^n] F for n <= N"""
    return [F.coeff('x', n) * factorial(n) for n in range(N + 1)]


perm_enum = lambda n: list(permutations(range(n)))
Sw = WSpecies('S_w', perm_enum, conj_fun, lambda p: a ** cycles_of_fun(p))
Par = WSpecies('Par_w', lambda n: [frozenset(frozenset(b) for b in sp) for sp in set_partitions(range(n))],
               lambda st, sg: frozenset(frozenset(sg[i] for i in b) for b in st), lambda st: t ** len(st))
End = WSpecies('End_v', lambda n: list(product(range(n), repeat=n)), conj_fun,
               lambda f: (s ** recurrent(f)) * (a ** cycles_of_fun(f)))


def is_inv(p):
    return all(p[p[i]] == i for i in range(len(p)))


def inv_weight(p):
    fx = sum(1 for i in range(len(p)) if p[i] == i)
    tw = (len(p) - fx) // 2
    return (t ** fx) * ((-1) ** tw)


Inv = WSpecies('Inv_w', lambda n: [p for p in permutations(range(n)) if is_inv(p)], conj_fun, inv_weight)


def partial_injections(n):
    out = []
    for k in range(n + 1):
        for dom in combinations(range(n), k):
            for img in permutations(range(n), k):
                f = [None] * n
                for d, i in zip(dom, img):
                    f[d] = i
                out.append(tuple(f))
    return out


def lag_weight(f):
    """Laguerre configuration read as an injective partial endofunction: cycles weigh a+1, maximal
    paths (lists) weigh -y; the number of lists equals the number of points outside the domain."""
    lists = sum(1 for v in f if v is None)
    return ((a + 1) ** cycles_of_fun(f)) * ((-y) ** lists)


Lag = WSpecies('Lag', partial_injections, conj_fun, lag_weight)

# ---------------------------------------------------------------- §1 Ex. 3.1, 3.2: summability
def sec_summability():
    # 3.2 a: weights t1 t2^2 ... ta^a are pairwise distinct monomials, so every W_mu has <= 1 element
    seen = set()
    for A_ in range(1, 40):
        m = tuple((f't{i}', i) for i in range(1, A_ + 1))
        check(m not in seen, '3.2a distinct')
        seen.add(m)
    # 3.2 b: v(n) = t^tau(n); W_{t^2} is the set of primes, which is infinite (Euclid); finite evidence
    tau = lambda n: sum(1 for d in range(1, n + 1) if n % d == 0)
    primes = [n for n in range(2, 2000) if tau(n) == 2]
    check(len(primes) == 303, '3.2b W_{t^2} grows (303 primes < 2000)')
    # 3.2 c: trees on [n] weighted by degree counts; count by degree profile equals
    #        n!/prod n_i! * (n-2)!/prod ((i-1)!)^{n_i}   (Pruefer), and the weight determines n
    for n in range(2, 8):
        counts = {}
        for code in product(range(n), repeat=n - 2):
            deg = [1] * n
            for c in code:
                deg[c] += 1
            prof = {}
            for d in deg:
                prof[d] = prof.get(d, 0) + 1
            key = tuple(sorted(prof.items()))
            counts[key] = counts.get(key, 0) + 1
        for key, c in counts.items():
            num = factorial(n) * factorial(n - 2)
            den = 1
            for i, ni in key:
                den *= factorial(ni) * factorial(i - 1) ** ni
            check(c == num // den and num % den == 0, f'3.2c profile {n} {key}')
            check(sum(ni for _, ni in key) == n, '3.2c weight determines n')
    # brute: Pruefer count equals direct enumeration of trees for n <= 5
    for n in range(2, 6):
        edges = list(combinations(range(n), 2))
        ntrees = 0
        for es in combinations(edges, n - 1):
            par = list(range(n))

            def fnd(u):
                while par[u] != u:
                    u = par[u]
                return u
            ok = True
            for u, v in es:
                ru, rv = fnd(u), fnd(v)
                if ru == rv:
                    ok = False
                    break
                par[ru] = rv
            ntrees += ok
        check(ntrees == n ** (n - 2), f'3.2c Cayley {n}')
    print('summability (Ex 3.1, 3.2) done')


# ---------------------------------------------------------------- §2 Ex. 3.3: partial injections, first-return bijection
def injections(dom, cod):
    for img in permutations(cod, len(dom)):
        yield dict(zip(dom, img))


def cyc_dict(f):
    """cycles of an injective map f: D -> C given as dict (D subset of the vertex set)"""
    seen = set()
    c = 0
    for d0 in f:
        if d0 in seen:
            continue
        path = []
        j = d0
        while j in f and j not in seen:
            seen.add(j)
            path.append(j)
            j = f[j]
        if j in path:
            c += 1
    return c


def first_return(f, A, B):
    """f: A+B -> A+B+C injective  |->  (fA: A -> A+C, fB: B -> A+B+C)"""
    fA = {}
    for x in A:
        j = f[x]
        while j in B:
            j = f[j]
        fA[x] = j
    fB = {b: f[b] for b in B}
    return fA, fB


def first_return_inv(fA, fB, A, B):
    inv = {v: k for k, v in fB.items()}
    f = dict(fB)
    for x in A:
        j = fA[x]
        while j in inv:  # walk back along fB through B as far as possible
            j = inv[j]
        f[x] = j
    return f


def sec_ex33():
    for A_ in range(0, 5):
        for B_ in range(0, 4):
            A = list(range(A_))
            B = list(range(A_, A_ + B_))
            inv = sum((l ** cyc_dict(f) for f in injections(A, A + B)), P())
            check(inv == rising(l + B_, A_), f'3.3a {A_},{B_}')
    for A_, B_, C_ in [(1, 1, 0), (2, 1, 0), (1, 2, 1), (2, 2, 0), (2, 1, 2), (3, 1, 1), (1, 3, 1), (2, 2, 1), (3, 2, 0)]:
        A = list(range(A_))
        B = list(range(A_, A_ + B_))
        C = list(range(A_ + B_, A_ + B_ + C_))
        img = set()
        nn = 0
        for f in injections(A + B, A + B + C):
            fA, fB = first_return(f, set(A), set(B))
            nn += 1
            check(all(v in A + C for v in fA.values()) and len(set(fA.values())) == len(fA), '3.3b fA injective into A+C')
            check(cyc_dict(f) == cyc_dict(fA) + cyc_dict(fB), '3.3b weight preserved')
            check(first_return_inv(fA, fB, A, B) == f, '3.3b left inverse')
            key = (tuple(sorted(fA.items())), tuple(sorted(fB.items())))
            img.add(key)
        # surjectivity: image size equals size of the product, and the inverse lands in the domain
        nprod = 0
        for fA in injections(A, A + C):
            for fB in injections(B, A + B + C):
                nprod += 1
                f = first_return_inv(fA, fB, A, B)
                ok = sorted(f) == sorted(A + B) and len(set(f.values())) == len(f)
                check(ok and first_return(f, set(A), set(B)) == (fA, fB), '3.3b right inverse')
        check(nprod == nn == len(img), f'3.3b bijection {A_},{B_},{C_}')
        # naturality: equivariance under bijections preserving A, B, C
        f0 = next(iter(injections(A + B, A + B + C)))
        for pa in permutations(A):
            for pb in permutations(B):
                for pc in list(permutations(C))[:2]:
                    sg = dict(zip(A + B + C, list(pa) + list(pb) + list(pc)))
                    for f in list(injections(A + B, A + B + C))[:40]:
                        g = {sg[k]: sg[v] for k, v in f.items()}
                        fA, fB = first_return(f, set(A), set(B))
                        gA, gB = first_return(g, set(A), set(B))
                        check(gA == {sg[k]: sg[v] for k, v in fA.items()} and gB == {sg[k]: sg[v] for k, v in fB.items()},
                              '3.3b natural')
        check(rising(l + C_, A_ + B_) == rising(l + C_, A_) * rising(l + A_ + C_, B_), '3.3b identity')
    print('Ex 3.3 done')


# ---------------------------------------------------------------- §3 Ex. 3.4 a: Proposition 3.11 a'-d' by brute force
def product_species(F, G):
    def enum(n):
        out = []
        for k in range(n + 1):
            for S1 in combinations(range(n), k):
                S2 = tuple(i for i in range(n) if i not in S1)
                # structures of F on S1 via relabelling [k] -> S1
                for f, _ in F.structs(k):
                    for g, _ in G.structs(n - k):
                        out.append((S1, S2, f, g))
        return out

    def relabel_struct(Sp, st, m):
        # an abstract structure on [m] transported to the subset Sp by i -> Sp[i]
        return Sp, st

    def transport(st, sg):
        S1, S2, f, g = st
        T1 = tuple(sorted(sg[i] for i in S1))
        T2 = tuple(sorted(sg[i] for i in S2))
        # induced bijections [k] -> [k]: i -> position of sg[S1[i]] in T1
        p1 = tuple(T1.index(sg[S1[i]]) for i in range(len(S1)))
        p2 = tuple(T2.index(sg[S2[i]]) for i in range(len(S2)))
        return (T1, T2, F.transport(f, p1), G.transport(g, p2))

    def weight(st):
        S1, S2, f, g = st
        return F.weight(f) * G.weight(g)
    return WSpecies(F.name + '.' + G.name, enum, transport, weight)


def cartesian_species(F, G):
    def enum(n):
        return [(f, g) for f, _ in F.structs(n) for g, _ in G.structs(n)]
    return WSpecies(F.name + 'x' + G.name, enum, lambda st, sg: (F.transport(st[0], sg), G.transport(st[1], sg)),
                    lambda st: F.weight(st[0]) * G.weight(st[1]))


def derivative_species(F):
    def enum(n):
        return [f for f, _ in F.structs(n + 1)]
    return WSpecies(F.name + "'", enum, lambda st, sg: F.transport(st, tuple(sg) + (len(sg),)), F.weight)


def sum_species(F, G):
    return WSpecies(F.name + '+' + G.name, lambda n: [(0, f) for f, _ in F.structs(n)] + [(1, g) for g, _ in G.structs(n)],
                    lambda st, sg: (st[0], (F if st[0] == 0 else G).transport(st[1], sg)),
                    lambda st: (F if st[0] == 0 else G).weight(st[1]))


def zprod_cart(Z1, Z2, N):
    """coefficientwise (Hadamard in the z_lambda basis) product: Z_{FxG}"""
    r = P()
    for n in range(N + 1):
        for lam in partitions(n):
            xm = {}
            for k in lam:
                xm[f'x{k}'] = xm.get(f'x{k}', 0) + 1
            c1 = Z1.coeff_mono(xm)
            c2 = Z2.coeff_mono(xm)
            mono = P.const(1)
            for k in lam:
                mono = mono * xi(k)
            r = r + mono * c1 * c2 * zee(lam)
    return r


def sec_prop311():
    N = 4
    ZS, ZP = Sw.Z(N), Par.Z(N)
    check(sum_species(Sw, Par).Z(N) == ZS + ZP, "3.11 a' sum")
    check(product_species(Sw, Par).Z(N) == ZS.mul(ZP, N), "3.11 b' product")
    check(product_species(Inv, Sw).Z(N) == Inv.Z(N).mul(ZS, N), "3.11 b' product Inv.S")
    check(derivative_species(Sw).Z(N - 1) == ZS.diff('x1').trunc(N - 1), "3.11 c' derivative S")
    check(derivative_species(Par).Z(N - 1) == ZP.diff('x1').trunc(N - 1), "3.11 c' derivative Par")
    check(cartesian_species(Sw, Par).Z(N) == zprod_cart(ZS, ZP, N), "3.11 d' cartesian")
    # unprimed forms follow by x1 -> x, x_i -> 0 ; check one explicitly
    check(to_labelled(product_species(Sw, Par).Z(N), N) == to_labelled(ZS, N).mul(to_labelled(ZP, N), N), "3.11 b product")
    print("Prop 3.11 a'-d' done")


# ---------------------------------------------------------------- §4 Ex. 3.5: permutations by cycles, partitions by blocks
def sec_ex35():
    N = 6
    Z = Sw.Z(N)
    # (3.5) c and the plethystic route E(C_a)
    form_c = P.const(1)
    for k in range(1, N + 1):
        form_c = form_c.mul(spow_inv1m(xi(k), nu(k, a), N), N)
    check(Z == form_c, '(3.5)c Z_{S_w}')
    # (3.5) a
    lab = to_labelled(Z, N)
    check(lab == spow_inv1m(X, a, N), '(3.5)a S_w(x) = (1-x)^-a')
    # (3.5) b, both forms
    typ = to_type(Z, N)
    f1 = P.const(1)
    f2 = P.const(1)
    for k in range(1, N + 1):
        f1 = f1.mul(spow_inv1m(a * X ** k, P.const(1), N), N)
        f2 = f2.mul(spow_inv1m(X ** k, nu(k, a), N), N)
    check(typ == f1 and typ == f2, '(3.5)b type series, both products')
    # b i, b ii
    for n in range(N + 1):
        check(Sw.labelled(n) == rising(a, n), f'3.5 b i n={n}')
        for lam in partitions(n):
            prod = P.const(1)
            for j in set(lam):
                sj = lam.count(j)
                for i in range(sj):
                    prod = prod * (omega(j, a) + j * i)
            check(Sw.fix(lam) == prod, f'3.5 b ii {lam}')
    # (3.6) and d
    N = 6
    ZP = Par.Z(N)
    check(to_labelled(ZP, N) == sexp((sexp(X, N) - 1).mul(t, N), N), '(3.6)a')
    g1 = P.const(1)
    g2 = P.const(1)
    for k in range(1, N + 1):
        g1 = g1.mul(spow_inv1m(t * X ** k, P.const(1), N), N)
        g2 = g2.mul(spow_inv1m(X ** k, nu(k, t), N), N)
    check(to_type(ZP, N) == g1 == g2, '(3.6)b')
    inner = P()
    for k in range(1, N + 1):
        ek = sexp(sum((xi(k * m) * Fraction(1, m) for m in range(1, N // k + 1)), P()), N) - 1
        inner = inner + ek.mul(t ** k, N) * Fraction(1, k)
    check(ZP == sexp(inner, N), '(3.6)c')
    # Stirling numbers of the second kind by recurrence
    S2 = {(0, 0): 1}
    for n in range(1, N + 1):
        for k in range(0, n + 1):
            S2[(n, k)] = (k * S2.get((n - 1, k), 0)) + S2.get((n - 1, k - 1), 0)
    for n in range(N + 1):
        check(Par.labelled(n) == sum(((t ** k) * S2.get((n, k), 0) for k in range(n + 1)), P()), f'3.5d n={n}')
    print('Ex 3.5 done')


# ---------------------------------------------------------------- §5 Ex. 3.6: endofunctions
def rooted_tree_Z(N):
    ZA = P()
    for _ in range(N + 1):
        acc = P()
        for k in range(1, N + 1):
            sub = ZA
            for i in range(N, 0, -1):
                if i * k <= N:
                    sub = sub.subs(f'x{i}', P.var(f'x{i * k}'))
                else:
                    sub = sub.subs(f'x{i}', 0)
            acc = acc + sub.trunc(N) * Fraction(1, k)
        ZA = xi(1).mul(sexp(acc, N), N)
    return ZA


def sec_ex36():
    N = 5
    ZA = rooted_tree_Z(N)
    Ax = to_labelled(ZA, N)
    check(all(Ax.coeff('x', n) * factorial(n) == P.const(n ** (n - 1)) for n in range(1, N + 1)), 'A(x) Cayley')
    Z = End.Z(N)
    check(to_labelled(Z, N) == spow_inv1m(Ax.mul(s, N), a, N), '(3.7)a')
    At = to_type(ZA, N)
    tb = P.const(1)
    zc = P.const(1)
    for k in range(1, N + 1):
        Atk = At
        for _ in range(1):
            Atk = Atk.subs('x', X ** k).trunc(N)
        tb = tb.mul(spow_inv1m(Atk.mul(s ** k, N), nu(k, a), N), N)
        ZAk = ZA
        for i in range(N, 0, -1):
            ZAk = ZAk.subs(f'x{i}', P.var(f'x{i * k}') if i * k <= N else 0)
        zc = zc.mul(spow_inv1m(ZAk.trunc(N).mul(s ** k, N), nu(k, a), N), N)
    check(to_type(Z, N) == tb, '(3.7)b')
    check(Z == zc, '(3.7)c')
    for n in range(1, 7):
        lab = End.labelled(n) if n <= 6 else None
        form = sum((((s ** k) * rising(a, k)) * Fraction(k * binom(n, k) * n ** (n - k), n) for k in range(1, n + 1)), P())
        check(lab == form, f'(3.8) n={n}')
        # hint: forests of k rooted trees on n vertices = (k/n) C(n,k) n^(n-k) = C(n-1,k-1) n^(n-k)
        for k in range(1, n + 1):
            cnt = sum(1 for f, _ in End.structs(n) if recurrent(f) == k and all(f[i] == i for i in range(n) if _is_rec(f, i)))
            check(Fraction(cnt) == Fraction(k * binom(n, k) * n ** (n - k), n), f'forests n={n},k={k}')
    print('Ex 3.6 done')


def _is_rec(f, i):
    j = f[i]
    for _ in range(len(f)):
        if j == i:
            return True
        j = f[j]
    return False


# ---------------------------------------------------------------- §6 Ex. 3.8: Hermite
def H(n):
    return sum(((t ** (n - 2 * k)) * Fraction(factorial(n), factorial(k) * factorial(n - 2 * k) * (-2) ** k)
                for k in range(n // 2 + 1)), P())


def nu_fun(Q):
    """the functional nu on R[t]: nu(t^{2m}) = (2m-1)!!, odd moments 0 (Q may contain other variables? no)"""
    r = Fraction(0)
    for m, c in Q.c.items():
        e = dict(m).get('t', 0)
        assert all(v == 't' for v, _ in m)
        if e % 2 == 0:
            df = 1
            for i in range(e - 1, 0, -2):
                df *= i
            r += c * df
    return r


def sec_ex38():
    N = 7
    for n in range(N + 1):
        check(Inv.labelled(n) == H(n), f'3.8a H_{n}')
    Z = Inv.Z(N)
    # (3.10)
    check(to_labelled(Z, N) == sexp(t * X - X ** 2 * Fraction(1, 2), N), '(3.10)')
    # (3.12) type series and cycle index
    tser = spow_inv1m(t * X, P.const(1), N).mul(spow_inv1m(-(X ** 2), P.const(1), N), N)
    check(to_type(Z, N) == tser, '(3.12) type series')
    inner = P()
    for k in range(1, N + 1):
        term = (t ** k) * xi(k) + (xi(k) ** 2 + (xi(2 * k) if 2 * k <= N else P())) * Fraction((-1) ** k, 2)
        inner = inner + term * Fraction(1, k)
    check(Z == sexp(inner.trunc(N), N), '(3.12) Z_Inv')
    # b: renormalised Hermite: 2^{n/2} H_n(t sqrt 2) = sum_k (-1)^k 2^{n-2k} n!/(k!(n-2k)!) t^{n-2k}
    gen = sexp(t * X * 2 - X ** 2, N)
    for n in range(N + 1):
        Hb = sum(((t ** (n - 2 * k)) * Fraction((-1) ** k * 2 ** (n - 2 * k) * factorial(n), factorial(k) * factorial(n - 2 * k))
                  for k in range(n // 2 + 1)), P())
        check(gen.coeff('x', n) * factorial(n) == Hb, f'3.8b n={n}')
    # c: Fix Inv[sigma] = prod_j c_j^{s_j/2} H_{s_j}(xi_j), c_j = (-1)^{j-1} j, xi_j sqrt(c_j) = t^j + [j even](-1)^{j/2};
    #    expanded: sum_k s!/(k!(s-2k)!) (-c_j/2)^k (xi_j sqrt c_j)^{s-2k}  (polynomial, no square roots needed)
    for n in range(N + 1):
        for lam in partitions(n):
            prod = P.const(1)
            for j in set(lam):
                sj = lam.count(j)
                aj = (t ** j) + ((-1) ** (j // 2) if j % 2 == 0 else 0)
                cj = (-1) ** (j - 1) * j
                prod = prod * sum(((aj ** (sj - 2 * k)) * (Fraction(factorial(sj), factorial(k) * factorial(sj - 2 * k)) * Fraction(-cj, 2) ** k)
                                   for k in range(sj // 2 + 1)), P())
            check(Inv.fix(lam) == prod, f'3.8c {lam}')
    # d, e: derivative = marking a fixed point; ODE and three-term recurrence
    for n in range(1, 12):
        check(H(n).diff('t') == H(n - 1) * n, f'H_n\' = n H_(n-1), n={n}')
        check(H(n).diff('t').diff('t') - t * H(n).diff('t') + H(n) * n == P(), f'3.8d ODE n={n}')
        check(H(n + 1) == t * H(n) - H(n - 1) * n, f'3.8e n={n}')
    # f: Mehler, as series to degree 10
    M = 10
    t1, t2 = P.var('t1'), P.var('t2')
    lhs = P()
    for n in range(M + 1):
        lhs = lhs + H(n).subs('t', t1) * H(n).subs('t', t2) * (X ** n) * Fraction(1, factorial(n))
    geo = sum((X ** (2 * j) for j in range(M // 2 + 1)), P())
    Q = (t1 * t2 * X - (t1 ** 2 + t2 ** 2) * X ** 2 * Fraction(1, 2)).mul(geo, M)
    sq = sum(((X ** (2 * j)) * Fraction(binom(2 * j, j), 4 ** j) for j in range(M // 2 + 1)), P())
    check(lhs.trunc(M) == sq.mul(sexp(Q, M), M), '3.8f Mehler series')
    # f, combinatorial model: connected bicoloured graphs from pairs of involutions have EGF
    #    (1/2) log 1/(1-x^2) + Q ; checked by brute force for n <= 6
    conn = (slog1m_inv(X ** 2, M) * Fraction(1, 2) + Q).trunc(M)
    for n in range(1, 7):
        invs = [p for p in permutations(range(n)) if is_inv(p)]
        tot = P()
        for p1 in invs:
            for p2 in invs:
                par = list(range(n))

                def fnd(u):
                    while par[u] != u:
                        u = par[u]
                    return u
                for i in range(n):
                    for q in (p1, p2):
                        ru, rv = fnd(i), fnd(q[i])
                        if ru != rv:
                            par[ru] = rv
                if len({fnd(i) for i in range(n)}) == 1:
                    tot = tot + inv_weight(p1).subs('t', t1) * inv_weight(p2).subs('t', t2)
        check(tot == conn.coeff('x', n) * factorial(n), f'3.8f connected n={n}')
    # g: moments and linearisation coefficients
    for n in range(1, 9):
        fpf = sum(1 for p in permutations(range(n)) if is_inv(p) and all(p[i] != i for i in range(n))) if n <= 8 else None
        check(nu_fun(t ** n) == fpf, f'3.8g i n={n}')
        check(nu_fun(H(n)) == 0, f'3.8g ii n={n}')
        for m in range(0, 8):
            check(nu_fun(H(n) * H(m)) == (factorial(n) if n == m else 0), f'3.8g iii {n},{m}')
    for mc in [(1, 1), (2, 2), (1, 1, 2), (1, 2, 3), (2, 2, 2), (1, 1, 1, 1), (3, 3), (2, 3, 1), (1, 1, 1, 3), (2, 2, 2, 2)]:
        n = sum(mc)
        col = [j for j, k in enumerate(mc) for _ in range(k)]
        cnt = sum(1 for p in permutations(range(n)) if is_inv(p) and all(col[p[i]] != col[i] for i in range(n)))
        prod = P.const(1)
        for k in mc:
            prod = prod * H(k)
        check(nu_fun(prod) == cnt, f'3.8g iv {mc}')
    print('Ex 3.8 done')


# ---------------------------------------------------------------- §7 Ex. 3.9: Laguerre
def Lpoly(n, al=None):
    al = a if al is None else al
    return sum((rising(al + 1 + n - k, k) * ((-y) ** (n - k)) * binom(n, k) for k in range(n + 1)), P())


def psi_fun(Q):
    """Psi(y^n) = (a+1)^<n>, extended linearly in y (coefficients may involve a)"""
    r = P()
    for m, c in Q.c.items():
        e = dict(m).get('y', 0)
        rest = P({tuple((v, f) for v, f in m if v != 'y'): c})
        r = r + rest * rising(a + 1, e)
    return r


def sec_ex39():
    N = 5
    gen = spow_inv1m(X, a + 1, N).mul(sexp((-y * X).mul(spow_inv1m(X, P.const(1), N), N), N), N)
    for n in range(N + 1):
        check(Lag.labelled(n) == gen.coeff('x', n) * factorial(n), f'3.9a Lag[{n}] = n![u^n] gen')
        check(Lpoly(n) == gen.coeff('x', n) * factorial(n), f'3.9b explicit n={n}')
    # b bijection: Laguerre configurations with j lists on [n]  <->  (B, g) with B a j-set (list heads)
    #   and g in Inj(A, A+B), A = [n] - B, g = predecessor map; cycles weigh a+1, so Ex 3.3 a gives the count
    for n in range(1, 5):
        seen = set()
        for f, _ in Lag.structs(n):
            heads = frozenset(i for i in range(n) if i not in {v for v in f if v is not None})
            # heads = points with no f-preimage; on a list u1->u2->..->um (f(u_i)=u_{i+1}) the head is u1
            g = {f[i]: i for i in range(n) if f[i] is not None}  # predecessor map, defined off the heads
            check(set(g) == set(range(n)) - heads, '3.9b predecessor map domain')
            check(cyc_dict(g) == cycles_of_fun(f), '3.9b cycles preserved')
            check(sum(1 for v in f if v is None) == len(heads), '3.9b lists = heads = tails')
            seen.add((heads, tuple(sorted(g.items()))))
        tot = sum(binom(n, j) * factorial(n) // factorial(j) for j in range(n + 1))  # |Inj(A,A+B)| = n!/j!
        check(len(seen) == len(Lag.structs(n)) == tot, f'3.9b bijection n={n}')
    for n in range(1, 9):
        check(Lpoly(n + 1) == (a + 2 * n + 1 - y) * Lpoly(n) - Lpoly(n - 1) * (a + n) * n, f'3.9c n={n}')
        L, dL = Lpoly(n), Lpoly(n).diff('y')
        check(y * dL.diff('y') + (a + 1 - y) * dL + L * n == P(), f'3.9d i n={n}')
        check(y * dL == L * n - Lpoly(n - 1) * (a + n) * n, f'3.9d ii n={n}')
        check(dL == -(Lpoly(n - 1, a + 1) * n), f'3.9d iii n={n}')
    # e
    for n in range(0, 7):
        check(psi_fun(y ** n) == sum((Sw.labelled(n).subs('a', a + 1),), P()), f'3.9e i n={n}')
        if n:
            check(psi_fun(Lpoly(n)) == P(), f'3.9e ii n={n}')
    for n in range(0, 6):
        for m in range(0, 6):
            want = rising(a + 1, n) * factorial(n) if n == m else P()
            check(psi_fun(Lpoly(n) * Lpoly(m)) == want, f'3.9e iii {n},{m}')
    for mc in [(1, 1), (2, 2), (1, 1, 1), (1, 1, 2), (1, 2, 2), (2, 2, 1), (1, 1, 1, 1), (3, 3), (1, 2, 3), (2, 1, 1, 1)]:
        n = sum(mc)
        col = [j for j, k in enumerate(mc) for _ in range(k)]
        tot = P()
        for p in permutations(range(n)):
            if all(col[p[i]] != col[i] for i in range(n)):
                tot = tot + ((a + 1) ** cycles_of_fun(p)) * ((-1) ** n)
        prod = P.const(1)
        for k in mc:
            prod = prod * Lpoly(k)
        check(psi_fun(prod) == tot, f'3.9e iv {mc}')
    print('Ex 3.9 done')


if __name__ == '__main__':
    sec_summability()
    sec_ex33()
    sec_prop311()
    sec_ex35()
    sec_ex36()
    sec_ex38()
    sec_ex39()
    print(f'{CHECKS} checks, {len(FAIL)} failures')
    for f in FAIL[:30]:
        print('  ', f)
