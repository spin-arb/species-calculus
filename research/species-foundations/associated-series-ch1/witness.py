#!/usr/bin/env python3
"""Finite witnesses for library/laws/associated-series.md (bll-2013 §1.2.1-1.2.4).

Species are realised as explicit finite S_n-sets: a list of structures on {0..n-1} and an explicit
transport. Every count below is computed from those structures (orbits by search under generators,
fixed points by applying the transport), never from the formula it is compared with.

Usage: python3 witness.py [--mutate NAME]; exit 0 iff every check passes. A mutation must make it exit 1.
"""
import itertools, math, sys
from fractions import Fraction
from collections import Counter

MUT = sys.argv[sys.argv.index('--mutate') + 1] if '--mutate' in sys.argv else None
CHECKS = 0
FAIL = []


def check(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAIL.append(label)


# ---------- permutations and cycle types ----------

def cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i not in seen:
            c, j = [], i
            while j not in seen:
                seen.add(j); c.append(j); j = p[j]
            out.append(c)
    return out


def ctype(p):
    """multiplicities (m_1, ..., m_n)"""
    n = len(p)
    m = [0] * n
    for c in cycles(p):
        m[len(c) - 1] += 1
    return tuple(m)


def partitions(n, mx=None):
    mx = n if mx is None else mx
    if n == 0:
        yield ()
        return
    for k in range(min(n, mx), 0, -1):
        for r in partitions(n - k, k):
            yield (k,) + r


def mult(lam, n):
    m = [0] * n
    for k in lam:
        m[k - 1] += 1
    return tuple(m)


def rep(lam):
    """a permutation of [n] of cycle type lam (parts as consecutive blocks)"""
    p, s = [], 0
    for k in lam:
        p += [s + (i + 1) % k for i in range(k)]
        s += k
    return tuple(p)


def z(m):
    r = 1
    for k, mk in enumerate(m, 1):
        r *= k ** mk * math.factorial(mk)
    return r


def gens(n):
    if n < 2:
        return []
    t = tuple([1, 0] + list(range(2, n)))
    c = tuple(list(range(1, n)) + [0])
    return [t, c]


# ---------- species as explicit S_n-sets ----------

def conj(sig, p):
    """transport of an endofunction/permutation p of [n] along sig: sig o p o sig^-1"""
    q = [None] * len(p)
    for i, pi in enumerate(p):
        q[sig[i]] = sig[pi]
    return tuple(q)


def is_ncycle(p):
    return len(p) >= 1 and len(cycles(p)) == 1


SPECIES = {
    # name: (structures(n), transport(sig, s), max n checked)
    '0': (lambda n: [], None, 6),
    '1': (lambda n: [()] if n == 0 else [], lambda sg, s: s, 6),
    'X': (lambda n: [0] if n == 1 else [], lambda sg, s: sg[s], 6),
    'E': (lambda n: [frozenset(range(n))], lambda sg, s: frozenset(sg[u] for u in s), 6),
    'eps': (lambda n: list(range(n)), lambda sg, s: sg[s], 6),
    'L': (lambda n: list(itertools.permutations(range(n))), lambda sg, s: tuple(sg[u] for u in s), 6),
    'S': (lambda n: list(itertools.permutations(range(n))), conj, 6),
    'C': (lambda n: [p for p in itertools.permutations(range(n)) if is_ncycle(p)], conj, 6),
    'P': (lambda n: [frozenset(c) for r in range(n + 1) for c in itertools.combinations(range(n), r)],
          lambda sg, s: frozenset(sg[u] for u in s), 6),
    'Inv': (lambda n: [p for p in itertools.permutations(range(n)) if all(p[p[i]] == i for i in range(n))], conj, 6),
    'End': (lambda n: list(itertools.product(range(n), repeat=n)), conj, 5),
    'G': (lambda n: [frozenset(c) for r in range(n * (n - 1) // 2 + 1)
                     for c in itertools.combinations(list(itertools.combinations(range(n), 2)), r)],
          lambda sg, s: frozenset(tuple(sorted((sg[a], sg[b]))) for a, b in s), 5),
    'D': (lambda n: [frozenset(c) for r in range(n * n + 1)
                     for c in itertools.combinations(list(itertools.product(range(n), repeat=2)), r)],
          lambda sg, s: frozenset((sg[a], sg[b]) for a, b in s), 4),
}


def orbits(structs, tr, n):
    left, k = set(structs), 0
    g = gens(n)
    while left:
        s = left.pop(); k += 1
        stack = [s]
        while stack:
            t = stack.pop()
            for h in g:
                u = tr(h, t)
                if u in left:
                    left.discard(u); stack.append(u)
    return k


def fix(structs, tr, sig):
    return sum(1 for s in structs if tr(sig, s) == s)


# ---------- independently derived fixed-point formulas (library §2) ----------

def phi(d):
    return sum(1 for j in range(1, d + 1) if math.gcd(j, d) == 1)


def dfact(k):  # (2k-1)!!
    r = 1
    for i in range(1, 2 * k, 2):
        r *= i
    return r


def fixformula(name, m):
    n = sum(k * mk for k, mk in enumerate(m, 1))
    ks = [k for k, mk in enumerate(m, 1) if mk]
    if name == '0':
        return 0
    if name == '1':
        return 1 if n == 0 else 0
    if name == 'X':
        return 1 if n == 1 else 0
    if name == 'E':
        return 1
    if name == 'eps':
        return m[0] if n else 0
    if name == 'L':
        return math.factorial(n) if n == 0 or m[0] == n else 0
    if name == 'S':
        return z(m)
    if name == 'C':
        if len(ks) != 1:
            return 0
        d = ks[0]; mm = m[d - 1]
        if MUT == 'cycle-fix':
            return phi(d) * d ** mm * math.factorial(mm - 1)
        return phi(d) * d ** (mm - 1) * math.factorial(mm - 1)
    if name == 'P':
        return 2 ** sum(m)
    if name == 'Inv':
        r = 1
        for k, mk in enumerate(m, 1):
            t = 1 if (k % 2 == 1 or MUT == 'inv-fix') else 2
            r *= sum(math.comb(mk, 2 * p) * dfact(p) * k ** p * t ** (mk - 2 * p) for p in range(mk // 2 + 1))
        return r
    if name == 'End':
        r = 1
        for k, mk in enumerate(m, 1):
            if MUT == 'end-fix':
                r *= sum(m[j - 1] for j in range(1, k + 1) if k % j == 0) ** mk
            else:
                r *= sum(j * m[j - 1] for j in range(1, k + 1) if k % j == 0) ** mk
        return r
    if name == 'G':
        o = 0
        for k, mk in enumerate(m, 1):
            o += mk * ((k + 1) // 2 if MUT == 'graph-orbits' else k // 2) + math.comb(mk, 2) * k
        for i, j in itertools.combinations(range(1, len(m) + 1), 2):
            o += m[i - 1] * m[j - 1] * math.gcd(i, j)
        return 2 ** o
    if name == 'D':
        return 2 ** sum(m[i - 1] * m[j - 1] * math.gcd(i, j)
                        for i in range(1, len(m) + 1) for j in range(1, len(m) + 1))
    raise KeyError(name)


# ---------- truncated multivariate series for the stated closed forms ----------

N = 6


class Ser(dict):
    """coefficients keyed by multiplicity tuples of length N (weighted degree <= N)"""

    @staticmethod
    def deg(key):
        return sum(k * e for k, e in enumerate(key, 1))

    def __mul__(a, b):
        r = Ser()
        for ka, va in a.items():
            for kb, vb in b.items():
                k = tuple(x + y for x, y in zip(ka, kb))
                if Ser.deg(k) <= N:
                    r[k] = r.get(k, 0) + va * vb
        return r

    def __add__(a, b):
        r = Ser(a)
        for k, v in b.items():
            r[k] = r.get(k, 0) + v
        return r

    def scale(a, c):
        return Ser({k: v * c for k, v in a.items()})


ZERO = tuple([0] * N)
ONE = Ser({ZERO: Fraction(1)})


def var(k, e=1):
    key = [0] * N; key[k - 1] = e
    return Ser({tuple(key): Fraction(1)}) if k * e <= N else Ser()


def sexp(s):  # s has zero constant term
    r, term = ONE, ONE
    for i in range(1, N + 1):
        term = (term * s).scale(Fraction(1, i))
        r = r + term
    return r


def geom(k):  # 1/(1-x_k)
    r = Ser()
    for e in range(0, N // k + 1):
        r = r + var(k, e) if e else r + ONE
    return r


def logneg(k):  # log 1/(1-x_k) = sum_m x_k^m / m
    r = Ser()
    for e in range(1, N // k + 1):
        r = r + var(k, e).scale(Fraction(1, e))
    return r


def coef(s, m):
    key = tuple(list(m) + [0] * (N - len(m)))
    return s.get(key, Fraction(0))


SUMXK = Ser()
for _k in range(1, N + 1):
    SUMXK = SUMXK + var(_k).scale(Fraction(1, _k))
ZE = sexp(SUMXK)
ZS = ONE
for _k in range(1, N + 1):
    ZS = ZS * geom(_k)
STATED_Z = {  # (1.13)
    '0': Ser(), '1': ONE, 'X': var(1), 'L': geom(1), 'S': ZS, 'E': ZE, 'eps': var(1) * ZE,
}
ZC = Ser()
for _d in range(1, N + 1):
    ZC = ZC + logneg(_d).scale(Fraction(phi(_d), _d))
ZINV_EXP = Ser()
for _k in range(1, N + 1):  # sum_k t_k x_k / k + x_k^2 / (2k), t_k = 1 (k odd), 2 (k even)
    ZINV_EXP = ZINV_EXP + var(_k).scale(Fraction(1 if _k % 2 else 2, _k)) + var(_k, 2).scale(Fraction(1, 2 * _k))
DERIVED_Z = {'C': ZC, 'P': sexp(SUMXK.scale(2)), 'Inv': sexp(ZINV_EXP)}  # Z_P = Z_E^2


def egf_stated(name, n):  # (1.10): n! [x^n]
    return {
        '0': 0, '1': 1 if n == 0 else 0, 'X': 1 if n == 1 else 0, 'E': 1, 'eps': n,
        'L': math.factorial(n), 'S': math.factorial(n), 'C': math.factorial(n - 1) if n else 0,
        'P': 2 ** n, 'Inv': sum(math.factorial(n) // (math.factorial(n - 2 * p) * 2 ** p * math.factorial(p))
                                 for p in range(n // 2 + 1)), 'G': 2 ** math.comb(n, 2), 'D': 2 ** (n * n), 'End': n ** n,
    }.get(name)


def p_count(n):
    return sum(1 for _ in partitions(n))


def ogf_stated(name, n):  # (1.11): [x^n]
    return {
        '0': 0, '1': 1 if n == 0 else 0, 'X': 1 if n == 1 else 0, 'E': 1, 'eps': 1 if n else 0,
        'L': 1, 'S': p_count(n), 'C': 1 if n else 0, 'P': (n if MUT == 'type-pset' else n + 1),
        'Inv': n // 2 + 1,  # 1/((1-x)(1-x^2)), derived in the record
    }.get(name)


# ---------- §A series of the species ----------

def series_checks():
    for name, (st, tr, nmax) in SPECIES.items():
        for n in range(0, nmax + 1):
            S = st(n)
            if name == '0':
                check(S == [], 'zero')
                continue
            fn = len(S)
            e = egf_stated(name, n)
            if e is not None:
                check(fn == e, f'(1.10) {name} n={n}')
            o = orbits(S, tr, n)
            t = ogf_stated(name, n)
            if t is not None:
                check(o == t, f'(1.11) {name} n={n}: {o} vs {t}')
            burn = Fraction(0)
            for lam in partitions(n):
                m = mult(lam, n)
                fx = fix(S, tr, rep(lam))
                check(fx == fixformula(name, m), f'fix {name} {lam}: {fx} vs {fixformula(name, m)}')
                burn += Fraction(fx, z(m))
                if name in STATED_Z and n <= N:
                    check(coef(STATED_Z[name], m) == Fraction(fx, z(m)), f'(1.13) {name} {lam}')
                if name in DERIVED_Z and n <= N:
                    check(coef(DERIVED_Z[name], m) == Fraction(fx, z(m)), f'Z derived {name} {lam}')
            check(burn == o, f'Burnside {name} n={n}')  # Theorem 1.13 b) against direct orbit count
            # Remark 1.15: fix F[sigma] is a class function; defining sum over all of S_n (n <= 5)
            if n <= 5 and len(S) * math.factorial(n) <= 2_000_000:
                seen = {}
                tot = Fraction(0)
                for sig in itertools.permutations(range(n)):
                    fx = fix(S, tr, sig)
                    ct = ctype(sig)
                    check(seen.setdefault(ct, fx) == fx, f'class function {name} n={n}')
                    tot += fx
                check(tot / math.factorial(n) == o, f'Burnside full sum {name} n={n}')


# ---------- §B Figure 1.11 and Definition 1.10 ----------

def figure_checks():
    st, tr, _ = SPECIES['Inv']
    sig = rep((3, 2))  # type (0,1,1) on 5 points
    check(ctype(sig)[:3] == (0, 1, 1), 'fig1.10 type')
    S = st(5)
    check(len(S) == 26, 'fig1.11: 26 involutions')
    img = {s: tr(sig, s) for s in S}
    m = [0] * 26
    seen = set()
    for s in S:
        if s in seen:
            continue
        c, t = 0, s
        while t not in seen:
            seen.add(t); t = img[t]; c += 1
        m[c - 1] += 1
    want = (2, 0, 2, 0, 0, 3) if MUT != 'fig111' else (2, 0, 2, 0, 0, 2)
    check(tuple(m[:6]) == want and sum(m[6:]) == 0, f'fig1.11 Inv[sigma] type {m[:6]}')
    check(m[0] == 2, 'fig1.11 fix = 2')
    # Definition 1.10 literal "sigma_k = 0 if k >= n" fails at k = n for an n-cycle (identity when n = 1)
    viol = [n for n in range(1, 7) if ctype(rep((n,)))[n - 1] != 0]
    check(viol == list(range(1, 7)), 'Def 1.10 literal slip: n-cycle has sigma_n = 1')
    # corrected reading k > n is vacuous for the vector (sigma_1..sigma_n); every type sums to n
    check(all(sum(k * e for k, e in enumerate(ctype(p), 1)) == len(p)
              for n in range(0, 6) for p in itertools.permutations(range(n))), 'sum k sigma_k = n')
    # Figure 1.9: type (3,4,0,3,2) is a permutation of 33 points
    check(sum(k * e for k, e in enumerate((3, 4, 0, 3, 2), 1)) == 33, 'fig1.9 size')


# ---------- §C Examples 1.18 and 1.19: order-dependent bijections L -> S ----------

def ex118(lst, order):
    """Example 1.18: the list (u_1..u_n) on an ordered set (w_1 < ... < w_n) becomes w_i -> u_i"""
    return {w: u for w, u in zip(order, lst)}


def ft(lst, order):
    """Example 1.19, fundamental transformation: cut before each left-to-right minimum, read cycles"""
    rank = {u: i for i, u in enumerate(order)}
    cut, best = [], None
    for i, u in enumerate(lst):
        if best is None or rank[u] < best:
            best = rank[u]; cut.append(i)
    if MUT == 'ft-split':
        cut = [0] + [c + 1 for c in cut[1:] if c + 1 < len(lst)]
    cut.append(len(lst))
    perm = {}
    for a, b in zip(cut, cut[1:]):
        blk = lst[a:b]
        for i, u in enumerate(blk):
            perm[u] = blk[(i + 1) % len(blk)]
    return perm


def ft_inv(perm, order):
    """write cycles starting at their minimum, in decreasing order of minima, drop parentheses"""
    rank = {u: i for i, u in enumerate(order)}
    seen, cyc = set(), []
    for u in order:
        if u in perm and u not in seen:
            c, v = [], u
            while v not in seen:
                seen.add(v); c.append(v); v = perm[v]
            cyc.append(c)  # starts at its minimum because order is scanned increasingly
    cyc.sort(key=lambda c: -rank[c[0]])
    return tuple(u for c in cyc for u in c)


def transport_list(f, lst):
    return tuple(f[u] for u in lst)


def transport_perm(f, perm):
    return {f[u]: f[v] for u, v in perm.items()}


def ex_checks():
    # the source's worked instance, with the natural order of 1..9
    order = list(range(1, 10))
    lam = (5, 9, 7, 3, 8, 1, 4, 6, 2)
    tau = ft(lam, order)
    want = {5: 9, 9: 7, 7: 5, 3: 8, 8: 3, 1: 4, 4: 6, 6: 2, 2: 1}
    check(tau == want, 'Ex 1.19 worked instance')
    check(ft_inv(tau, order) == lam, 'Ex 1.19 inverse on worked instance')
    for n in range(0, 8):
        order = list(range(n))
        lists = list(itertools.permutations(order))
        imgs = set()
        stirl = Counter()
        for l in lists:
            p = ft(l, order)
            check(sorted(p) == order and sorted(p.values()) == order, 'ft is a permutation')
            key = tuple(sorted(p.items()))
            imgs.add(key)
            check(ft_inv(p, order) == l, f'ft inverse n={n}')
            # left-to-right minima <-> cycles
            recs = sum(1 for i in range(n) if l[i] == min(l[:i + 1]))
            ncyc = len(cycles(tuple(p[i] for i in range(n)))) if n else 0
            check(recs == ncyc, 'records = cycles')
            stirl[ncyc] += 1
            # arcs: tau(u_i) = u_{i+1} exactly when u_{i+1} is not a record
            for i in range(n - 1):
                isrec = l[i + 1] == min(l[:i + 2])
                check((p[l[i]] == l[i + 1]) == (not isrec), 'arc preservation')
        check(len(imgs) == math.factorial(n), f'ft bijective n={n}')
        # unsigned Stirling numbers of the first kind, by the recurrence c(n,k)=c(n-1,k-1)+(n-1)c(n-1,k)
        c = {(0, 0): 1}
        for a in range(1, n + 1):
            for k in range(0, a + 1):
                c[(a, k)] = c.get((a - 1, k - 1), 0) + (a - 1) * c.get((a - 1, k), 0)
        check(all(stirl[k] == c.get((n, k), 0) for k in range(n + 1)), f'Stirling n={n}')
    # naturality along increasing bijections between ordered subsets of {0..7}; failure along others
    for n in range(1, 6):
        subsets = list(itertools.combinations(range(8), n))
        for U in subsets[:12]:
            for V in subsets[-12:]:
                inc = dict(zip(U, V))
                for l in itertools.permutations(U):
                    check(transport_perm(inc, ft(l, list(U))) == ft(transport_list(inc, l), list(V)),
                          'ft natural along increasing bijections')
                    a = ex118(l, list(U))
                    b = ex118(transport_list(inc, l), list(V))
                    check(transport_perm(inc, a) == b, 'Ex 1.18 natural along increasing bijections')
        if n >= 2:
            U = list(range(n))
            bad_ft = bad_118 = 0
            for sg in itertools.permutations(U):
                f = dict(zip(U, sg))
                for l in itertools.permutations(U):
                    if transport_perm(f, ft(l, U)) != ft(transport_list(f, l), U):
                        bad_ft += 1
                    if transport_perm(f, ex118(l, U)) != ex118(transport_list(f, l), U):
                        bad_118 += 1
            check(bad_ft > 0 and bad_118 > 0, f'not natural along arbitrary bijections n={n}')
    # no natural bijection L[n] -> S[n] at all for n >= 2: the identity permutation is S_n-fixed,
    # and L[n] is a free orbit, so an equivariant map hitting id is constant on n! >= 2 lists.
    for n in range(2, 6):
        st, tr, _ = SPECIES['L']
        free = all(fix(st(n), tr, rep(lam)) == 0 for lam in partitions(n) if lam != (1,) * n)
        stS, trS, _ = SPECIES['S']
        idfixed = all(trS(sg, tuple(range(n))) == tuple(range(n)) for sg in itertools.permutations(range(n)))
        check(free and idfixed, f'obstruction to natural L ~ S, n={n}')
    if MUT == 'nat-arbitrary':
        U = [0, 1]
        f = {0: 1, 1: 0}
        l = (0, 1)
        check(transport_perm(f, ex118(l, U)) == ex118(transport_list(f, l), U), 'mutation: arbitrary naturality')


# ---------- §D §1.2.4 equipotence ----------

def equipotence_checks():
    # F == G iff equal labelled series: build an explicit equipotence L -> S by enumeration order,
    # and show it changes type series (n = 2) while P and E.E agree in every series (they are isomorphic).
    for n in range(0, 6):
        L, S = SPECIES['L'][0](n), SPECIES['S'][0](n)
        alpha = dict(zip(L, S))
        check(len(set(alpha.values())) == len(L) == len(S), 'equipotence L -> S')
    check(orbits(SPECIES['L'][0](2), SPECIES['L'][1], 2) != orbits(SPECIES['S'][0](2), SPECIES['S'][1], 2),
          'equipotent, type series differ at n=2')
    # Z_P = Z_E^2 (P = E.E: a subset is a split of U into two labelled blocks)
    check(all(coef(DERIVED_Z['P'], mult(l, n)) == coef(ZE * ZE, mult(l, n))
              for n in range(N + 1) for l in partitions(n)), 'Z_P = Z_E^2')


series_checks()
figure_checks()
ex_checks()
equipotence_checks()
print(f'{CHECKS} checks, {len(FAIL)} failures' + (f' (mutation {MUT})' if MUT else ''))
for f in FAIL[:10]:
    print('FAIL', f)
sys.exit(1 if FAIL else 0)
