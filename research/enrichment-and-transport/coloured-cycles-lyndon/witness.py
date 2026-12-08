#!/usr/bin/env python3
"""Finite witness for bll-2013 Exercise 3.7 b-g, 3.11 b and 3.12 d.

Coloured cycles C(X_tau), coloured permutations S(X_tau), Lyndon words and the
cyclotomic identities.  Pure Python, exact integer and rational arithmetic.

Isomorphism types of labelled structures are computed by orbit enumeration
under the generators (0 1) and (0 1 ... n-1) of S_n, independently of the
circular-word reading used by the proofs; the proofs' maps are then checked
against these orbits.

Run:  python3 -I witness.py                          (all checks)
      python3 -I witness.py --all-mutations FAM ...  (one run per family with a
                                                     deliberate error; each must fail)
"""
import itertools
import sys
from collections import Counter
from fractions import Fraction
from math import factorial, gcd

MUT = sys.argv[sys.argv.index('--mutate') + 1] if '--mutate' in sys.argv else None


def M(family):
    """true only in a run that deliberately breaks this check family"""
    return MUT == family

CHECKS = Counter()
FAILS = Counter()


def check(cond, family):
    CHECKS[family] += 1
    if not cond:
        FAILS[family] += 1


# ---------------------------------------------------------------- arithmetic

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    r, p, m = 1, 2, n
    while p * p <= m:
        if m % p == 0:
            m //= p
            if m % p == 0:
                return 0
            r = -r
        p += 1
    return -r if m > 1 else r


def phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)


# polynomials in t_1..t_m: Counter {exponent tuple: int}

def padd(a, b, s=1):
    r = Counter(a)
    for k, v in b.items():
        r[k] += s * v
    return Counter({k: v for k, v in r.items() if v})


def pmul(a, b):
    r = Counter()
    for ka, va in a.items():
        for kb, vb in b.items():
            r[tuple(x + y for x, y in zip(ka, kb))] += va * vb
    return Counter({k: v for k, v in r.items() if v})


def pscale(a, c):
    return Counter({k: c * v for k, v in a.items() if c * v})


def ppow(a, e, m):
    r = Counter({(0,) * m: 1})
    for _ in range(e):
        r = pmul(r, a)
    return r


def psum(m, k):
    """power sum p_k = t_1^k + ... + t_m^k"""
    return Counter({tuple(k if j == i else 0 for j in range(m)): 1 for i in range(m)})


def wword(word, m, power=1):
    e = [0] * m
    for a in word:
        e[a] += power
    return Counter({tuple(e): 1})


def mono(word, m):
    e = [0] * m
    for a in word:
        e[a] += 1
    return tuple(e)


# ---------------------------------------------------------------- words

def rotations(w):
    return [w[i:] + w[:i] for i in range(len(w))]


def is_primitive(w):
    n = len(w)
    return all(w[i:] + w[:i] != w for i in range(1, n))


def stabiliser_order(w):
    n = len(w)
    return sum(1 for i in range(n) if w[i:] + w[:i] == w)


def is_lyndon(w):
    """source definition: primitive and strictly smaller than all its other conjugates"""
    if not w:
        return False
    rs = rotations(w)
    if M('lyndon'):
        return all(w <= r for r in rs)          # drops primitivity
    return is_primitive(w) and all(w < r for r in rs[1:])


def is_lyndon_suffix(w):
    """characterisation L1: w < every proper nonempty suffix"""
    return bool(w) and all(w < w[i:] for i in range(2 if M('L1') else 1, len(w)))


def circ(w):
    return min(rotations(w)) if w else w


def words(m, n):
    return [tuple(w) for w in itertools.product(range(m), repeat=n)]


# ---------------------------------------------------------------- orbit enumeration

def orbits(structs, transport, n):
    """partition `structs` into S_n-orbits using generators; returns list of orbits"""
    gens = []
    if n >= 2:
        gens.append(tuple([1, 0] + list(range(2, n))))
        gens.append(tuple(list(range(1, n)) + [0]))
    index = {s: i for i, s in enumerate(structs)}
    parent = list(range(len(structs)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for s in structs:
        for g in gens:
            t = transport(s, g)
            a, b = find(index[s]), find(index[t])
            if a != b:
                parent[a] = b
    groups = {}
    for s in structs:
        groups.setdefault(find(index[s]), []).append(s)
    return list(groups.values())


def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def transport_perm_col(s, g):
    """(sigma, f) -> (g sigma g^-1, f o g^-1); sigma a permutation tuple, f a colouring tuple"""
    sigma, f = s
    gi = inverse(g)
    n = len(sigma)
    new_sigma = tuple(g[sigma[gi[i]]] for i in range(n))
    new_f = tuple(f[gi[i]] for i in range(n))
    return (new_sigma, new_f)


def cyclic_perms(n):
    if n == 0:
        return []
    res = []
    for rest in itertools.permutations(range(1, n)):
        order = (0,) + rest
        s = [0] * n
        for i in range(n):
            s[order[i]] = order[(i + 1) % n]
        res.append(tuple(s))
    return res


def cycles_of(sigma):
    seen, cyc = set(), []
    for i in range(len(sigma)):
        if i not in seen:
            c, j = [], i
            while j not in seen:
                seen.add(j)
                c.append(j)
                j = sigma[j]
            cyc.append(c)
    return cyc


def read_word(sigma, f, start):
    w, j = [], start
    while True:
        w.append(f[j])
        j = sigma[j]
        if j == start:
            break
    return tuple(w)


# ---------------------------------------------------------------- §1 coloured cycles (Ex 3.7 a, b, c)

def sec1():
    for m in (1, 2, 3):
        for n in range(1, 7 if m < 3 else 6):
            structs = [(c, f) for c in cyclic_perms(n) for f in itertools.product(range(m), repeat=n)]
            orbs = orbits(structs, transport_perm_col, n)
            # circular words, independently
            circs = {}
            for w in words(m, n):
                circs.setdefault(circ(w), []).append(w)
            # map type -> circular class: constant on orbits, bijective
            images = []
            for o in orbs:
                cl = {circ(read_word(c, f, 0)) for (c, f) in o}
                if M('b-bijection'):
                    cl = {read_word(c, f, 0) for (c, f) in o}   # forgets rotation
                check(len(cl) == 1, 'b-bijection')
                images.append(next(iter(cl)))
            check(len(set(images)) == len(images) and set(images) == set(circs), 'b-bijection')
            # weights and automorphisms
            for o, cw in zip(orbs, images):
                c0, f0 = o[0]
                check(mono(f0, m) == mono(cw[1:] if M('b-weight') else cw, m), 'b-weight')
                aut = factorial(n) // len(o)
                st = stabiliser_order(cw) if not M('c-asym') else len(set(rotations(cw)))
                check(aut == st, 'c-asym')
                check((aut == 1) == (n == 1 or is_primitive(cw)), 'c-asym')
            # inventories
            inv_C = Counter()
            inv_Ca = Counter()
            for cw in images:
                inv_C = padd(inv_C, wword(cw, m))
                if is_primitive(cw):
                    inv_Ca = padd(inv_Ca, wword(cw, m))
            # Ex 3.7 a iv / b: n |C(n)| = sum_{d|n} phi(d) p_d^{n/d}
            rhs = Counter()
            for d in divisors(n):
                coef = phi(d) if not M('b-series') else mobius(d)
                rhs = padd(rhs, pscale(ppow(psum(m, d), n // d, m), coef))
            check(pscale(inv_C, n) == rhs, 'b-series')
            # Ex 3.7 a iii / c: n |L(n)| = sum mu(d) p_d^{n/d}; Lyndon words <-> asymmetric types
            rhs = Counter()
            for d in divisors(n):
                coef = mobius(d) if not M('c-series') else phi(d)
                rhs = padd(rhs, pscale(ppow(psum(m, d), n // d, m), coef))
            check(pscale(inv_Ca, n) == rhs, 'c-series')
            lyn = [w for w in words(m, n) if is_lyndon(w)]
            check(sorted(lyn) == sorted(cw for cw in images if is_primitive(cw)), 'lyndon')
            # Ex 3.7 a i: |C(n)|_w = sum_{d|n} |L(n/d)|_{w^d}
            s = Counter()
            for d in divisors(n):
                for u in words(m, n // d):
                    if is_lyndon(u):
                        s = padd(s, wword(u, m, 1 if M('a-identities') else d))
            check(s == inv_C, 'a-identities')
            # Ex 3.7 a ii: p_1^n = sum_{d|n} (n/d) |L(n/d)|_{w^d}
            s = Counter()
            for d in divisors(n):
                for u in words(m, n // d):
                    if is_lyndon(u):
                        s = padd(s, pscale(wword(u, m, d), n // d))
            check(s == ppow(psum(m, 1), n, m), 'a-identities')
    print('section 1 (coloured cycles, Lyndon words) done')


# ---------------------------------------------------------------- §2 Z_C from the type series (Ex 3.7 b, (2.20))

def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def zlam(lam):
    c = Counter(lam)
    r = 1
    for i, mi in c.items():
        r *= i ** mi * factorial(mi)
    return r


def ZC_coeffs(n):
    """coefficients of Z_C in degree n by direct fixed-point count:
    |Fix C[sigma]| = number of cyclic permutations commuting with sigma"""
    cyc = cyclic_perms(n)
    res = {}
    for lam in partitions(n):
        # a permutation of cycle type lam
        sigma, pos = [0] * n, 0
        for k in lam:
            for i in range(k):
                sigma[pos + i] = pos + (i + 1) % k
            pos += k
        sigma = tuple(sigma)
        fix = sum(1 for c in cyc if all(c[sigma[i]] == sigma[c[i]] for i in range(n)))
        res[lam] = Fraction(fix, zlam(lam))
    return res


def sec2():
    for n in range(1, 7):
        zc = ZC_coeffs(n)
        # (2.20): Z_C = sum_k phi(k)/k log 1/(1-x_k): only x_k^{n/k} terms, coefficient phi(k)/n
        for lam, c in zc.items():
            if len(set(lam)) == 1:
                k = lam[0]
                exp = Fraction(mobius(k) if M('ZC-(2.20)') else phi(k), n)
            else:
                exp = Fraction(0)
            check(c == exp, 'ZC-(2.20)')
        # type series of C(X_tau) = Z_C(p_1 x, p_2 x^2, ...): with m = n colours, compare with
        # the circular-word inventory, as rationals scaled by n
        for m in range(1, min(n, 3) + 1):
            lhs = Counter()
            for lam, c in zc.items():
                if c:
                    term = Counter({(0,) * m: 1})
                    for k in lam:
                        term = pmul(term, ppow(psum(m, 1), k, m) if M('ZC-types') else psum(m, k))
                    lhs = padd(lhs, pscale(term, int(c * n)))
            inv = Counter()
            for w in words(m, n):
                if circ(w) == w:
                    inv = padd(inv, wword(w, m))
            check(lhs == pscale(inv, n), 'ZC-types')
    # with m colours, x_lam -> p_lam x^n is not injective once n > m
    check(ppow(psum(1, 1), 3 if M('ZC-noninjective') else 2, 1) == psum(1, 2), 'ZC-noninjective')
    check(ppow(psum(2, 1), 2, 2) != psum(2, 2), 'ZC-noninjective')
    # m = 2, degree 3: p_1^3, p_1 p_2, p_3 linearly dependent
    p1, p2, p3 = psum(2, 1), psum(2, 2), psum(2, 3)
    # p_3 = (3/2) p_1 p_2 - (1/2) p_1^3 for two variables
    check(pscale(p3, 2) == padd(pscale(pmul(p1, p2), 3), pscale(ppow(p1, 3, 2), -1)), 'ZC-noninjective')
    print('section 2 (Z_C from the type series) done')


# ---------------------------------------------------------------- §3 Lyndon factorisation (Ex 3.7 d)

def lyndon_words(m, N):
    return [w for n in range(1, N + 1) for w in words(m, n) if is_lyndon(w)]


def multisets_of(items, n, size=len):
    """nonincreasing sequences of items (items sorted decreasingly) with total size n"""
    items = sorted(items, reverse=True)

    def rec(start, rem):
        if rem == 0:
            yield ()
            return
        for i in range(start, len(items)):
            s = size(items[i])
            if s <= rem:
                for rest in rec(i, rem - s):
                    yield (items[i],) + rest
    return list(rec(0, n))


def cfl(w):
    """factorisation by repeatedly taking the longest Lyndon prefix"""
    out = []
    while w:
        k = max(i for i in range(1, len(w) + 1) if is_lyndon(w[:i]))
        if M('d-factorisation'):
            k = 1
        out.append(w[:k])
        w = w[k:]
    return tuple(out)


def sec3():
    for m in (1, 2, 3):
        N = 8 if m < 3 else 6
        # L1: Lyndon iff smaller than every proper suffix
        for n in range(1, N + 1):
            for w in words(m, n):
                check(is_lyndon(w) == is_lyndon_suffix(w), 'L1')
        lyn = lyndon_words(m, N)
        for n in range(0, N + 1):
            ms = multisets_of(lyn, n)
            concat = [tuple(itertools.chain.from_iterable(s)) for s in ms]
            check(len(concat) == len(set(concat)) and set(concat) == set(words(m, n)), 'd-factorisation')
            for s, c in zip(ms, concat):
                check(cfl(c) == s, 'd-factorisation')
        # merge lemma used in the record: u < v Lyndon => uv Lyndon
        small = [u for u in lyn if len(u) <= N // 2]
        for u in small:
            for v in small:
                if u < v:
                    check(is_lyndon(v + u if M('merge') else u + v), 'merge')
    print('section 3 (Lyndon factorisation) done')


# ---------------------------------------------------------------- §4 k-symmetric (Ex 3.7 e) and coloured permutations (f, g)

def sec4():
    for m in (1, 2, 3):
        N = 8 if m < 3 else 6
        lyn = lyndon_words(m, N)
        # e: circular words of length nk with stabiliser exactly k <-> L(n), weight w^k
        for k in range(1, N + 1):
            for n in range(1, N // k + 1):
                lhs = Counter()
                for w in words(m, n * k):
                    if circ(w) == w and stabiliser_order(w) == k:
                        lhs = padd(lhs, wword(w, m))
                rhs = Counter()
                for u in lyn:
                    if len(u) == n:
                        rhs = padd(rhs, wword(u, m, k if not M('e-ksym') else 1))
                check(lhs == rhs, 'e-ksym')
        # e: multisets of k-symmetric circular words of total length n: inventory = [x^n] 1/(1-p_k x^k)
        for k in range(1, 4):
            ksym = [w for n in range(1, N + 1) for w in words(m, n) if circ(w) == w and stabiliser_order(w) == k]
            for n in range(0, N + 1):
                inv = Counter()
                for s in multisets_of(ksym, n):
                    inv = padd(inv, wword(tuple(itertools.chain.from_iterable(s)), m))
                exp = ppow(psum(m, 1 if M('e-assemblies') else k), n // k, m) if n % k == 0 else Counter()
                check(inv == exp, 'e-assemblies')
        # g: non-injective multisets of Lyndon words <-> (letter i, word of length n-2), weight t_i^2 w
        for n in range(0, N + 1):
            noninj = [s for s in multisets_of(lyn, n) if len(set(s)) < len(s)]
            images = [g_bijection(s) for s in noninj]
            target = [(i, w) for i in range(m) for w in words(m, n - 2)] if n >= 2 else []
            check(len(images) == len(set(images)) and set(images) == set(target), 'g-bijection')
            for s, (i, w) in zip(noninj, images):
                lhs = wword(tuple(itertools.chain.from_iterable(s)), m)
                rhs = pmul(wword((i, i), m), wword(w, m))
                check(lhs == rhs, 'g-bijection')
            # injective: type series (1 - p_2 x^2)/(1 - p_1 x)
            inj = Counter()
            for s in multisets_of(lyn, n):
                if len(set(s)) == len(s):
                    inj = padd(inj, wword(tuple(itertools.chain.from_iterable(s)), m))
            exp = ppow(psum(m, 1), n, m)
            if n >= 2:
                exp = padd(exp, pmul(psum(m, 2), ppow(psum(m, 1), n - 2, m)), -1 if not M('g-series') else 1)
            check(inj == exp, 'g-series')
    print('section 4 (k-symmetric cycles, non-injective assemblies) done')


def g_bijection(s):
    """non-injective multiset M of Lyndon words -> (letter i, word).
    M = S + 2D with S injective, D nonempty; v = concatenation of D (nonincreasing);
    v = i v'; D' = factorisation of v'; output (i, concatenation of S + 2D')."""
    c = Counter(s)
    S = [] if M('g-bijection') else [u for u, k in c.items() if k % 2 == 1]
    D = []
    for u, k in c.items():
        D += [u] * (k // 2)
    D.sort(reverse=True)
    v = tuple(itertools.chain.from_iterable(D))
    i, vp = v[0], v[1:]
    Dp = list(cfl(vp)) if vp else []
    Mp = sorted(S + Dp + Dp, reverse=True)
    return (i, tuple(itertools.chain.from_iterable(Mp)))


def sec5():
    """coloured permutations: type series prod 1/(1-p_k x^k), automorphisms, asymmetric ones"""
    for m, N in ((1, 6), (2, 6), (3, 5)):
        for n in range(0, N + 1):
            perms = list(itertools.permutations(range(n)))
            structs = [(s, f) for s in perms for f in itertools.product(range(m), repeat=n)]
            orbs = orbits(structs, transport_perm_col, n) if n else [[((), ())]]
            inv = Counter()
            inv_a = Counter()
            types_prim = Counter()      # types of E(C^a(X_tau)): every cycle primitive
            lab_prim = Counter()        # labelled E(C^a(X_tau))-structures
            for o in orbs:
                s, f = o[0]
                if all(is_primitive(read_word(s, f, c[0])) for c in cycles_of(s)):
                    types_prim = padd(types_prim, Counter({mono(f, m): 1}))
                    lab_prim = padd(lab_prim, Counter({mono(f, m): len(o)}))
                wt = Counter({mono(f, m): 1})
                inv = padd(inv, wt)
                aut = factorial(n) // len(o)
                cw = [circ(read_word(s, f, c[0])) for c in cycles_of(s)]
                pred = all(is_primitive(w) for w in cw) and len(set(cw)) == len(cw)
                if M('f-automorphisms'):
                    pred = all(is_primitive(w) for w in cw)          # forgets injectivity
                check((aut == 1) == pred, 'f-automorphisms')
                # automorphism order = prod over circular classes of (mult! * stab^mult)
                cnt = Counter(cw)
                o_pred = 1
                for w, k in cnt.items():
                    o_pred *= factorial(k) * stabiliser_order(w) ** k
                check(aut == o_pred, 'f-automorphisms')
                if aut == 1:
                    inv_a = padd(inv_a, wt)
            # [x^n] prod_k 1/(1 - p_k x^k) = sum over partitions lam of n of p_lam
            exp = Counter()
            for lam in partitions(n):
                term = Counter({(0,) * m: 1})
                for k in lam:
                    term = pmul(term, psum(m, k if not M('f-series') else 1))
                exp = padd(exp, term)
            check(inv == exp, 'f-series')
            # Ex 3.7 d: types of E(C^a(X_tau)) have inventory p_1^n (Lyndon factorisation),
            # but the labelled inventory is not n! p_1^n once n >= 2: not isomorphic to L(X_tau)
            pn = ppow(psum(m, 2 if M('d-types-vs-labelled') else 1), n, m)
            check(types_prim == pn, 'd-types-vs-labelled')
            check((lab_prim == pscale(pn, factorial(n))) == (n <= 1), 'd-types-vs-labelled')
            exp_a = ppow(psum(m, 1), n, m)
            if n >= 2:
                exp_a = padd(exp_a, pmul(psum(m, 2), ppow(psum(m, 1), n - 2, m)), -1)
            check(inv_a == exp_a, 'g-series')
    print('section 5 (coloured permutations) done')


# ---------------------------------------------------------------- §6 cyclotomic identities (Ex 3.11 b)

# polynomials in alpha: tuple of Fractions, index = power

def aadd(a, b, s=1):
    n = max(len(a), len(b))
    return tuple((a[i] if i < len(a) else 0) + s * (b[i] if i < len(b) else 0) for i in range(n))


def amul(a, b):
    r = [Fraction(0)] * (len(a) + len(b) - 1) if a and b else []
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return tuple(r)


def anorm(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)


def lam_alpha(k):
    r = [Fraction(0)] * (k + 1)
    for d in divisors(k):
        r[d] += Fraction(mobius(k // d), k)
    return tuple(r)


def nu_alpha(k):
    r = [Fraction(0)] * (k + 1)
    for d in divisors(k):
        r[k // d] += Fraction(phi(d), k)
    return tuple(r)


def abinom_neg(lam, j):
    """coefficient of y^j in (1 - y)^(-lam) = lam (lam+1) ... (lam+j-1) / j!"""
    r = (Fraction(1),)
    for i in range(j):
        r = amul(r, aadd(lam, (Fraction(i),)))
    return tuple(x / factorial(j) for x in r)


def sec6():
    N = 10
    # (i) prod_k (1 - x^k)^(-lambda_k(alpha)) = 1/(1 - alpha x), coefficientwise in Q[alpha]
    lamf = nu_alpha if M('cyclotomic-i') else lam_alpha
    series = [(Fraction(1),)] + [()] * N
    for k in range(1, N + 1):
        lam = lamf(k)
        fac = [()] * (N + 1)
        for j in range(0, N // k + 1):
            fac[j * k] = abinom_neg(lam, j)
        new = [()] * (N + 1)
        for a in range(N + 1):
            if series[a]:
                for b in range(N + 1 - a):
                    if fac[b]:
                        new[a + b] = aadd(new[a + b], amul(series[a], fac[b]))
        series = new
    for n in range(N + 1):
        check(anorm(series[n]) == tuple([Fraction(0)] * n + [Fraction(1)]), 'cyclotomic-i')
    # (ii) exp(sum_i alpha^i x_i / i) = prod_k exp(lambda_k(alpha) sum_j x_{jk}/j), graded to degree DEG
    DEG = 8

    def exp_linear(terms):
        """exp(sum c_i * x_{idx_i}) truncated at weighted degree DEG; terms: list of (idx, alpha-poly)
        result: dict {sorted tuple of indices (multiset): alpha-poly}"""
        res = {(): (Fraction(1),)}
        for idx, c in terms:
            new = {}
            for mono_, coef in res.items():
                deg = sum(mono_)
                r, cr = 0, (Fraction(1),)
                while deg + r * idx <= DEG:
                    key = tuple(sorted(mono_ + (idx,) * r))
                    new[key] = aadd(new.get(key, ()), tuple(x / factorial(r) for x in amul(coef, cr)))
                    r += 1
                    cr = amul(cr, c)
            res = new
        return {k: anorm(v) for k, v in res.items() if anorm(v)}

    lhs = exp_linear([(i, tuple([Fraction(0)] * i + [Fraction(1, i)])) for i in range(1, DEG + 1)])
    terms = []
    for k in range(1, DEG + 1):
        for j in range(1, DEG // k + 1):
            terms.append((j * k, tuple(x / j for x in lamf(k))))
    if M('cyclotomic-ii'):
        terms = [(i, c) for (i, c) in terms if i != 2]
    rhs = exp_linear(terms)
    check(lhs == rhs, 'cyclotomic-ii')
    for key in set(lhs) | set(rhs):
        check(lhs.get(key) == rhs.get(key), 'cyclotomic-ii')
    # (i) at alpha = m is the Lyndon factorisation count: lambda_k(m) = number of Lyndon words
    for m in (1, 2, 3):
        for k in range(1, 7):
            val = sum(c * m ** i for i, c in enumerate(lam_alpha(k)))
            check(val == sum(1 for w in words(m, k) if is_lyndon(w)), 'cyclotomic-i')
    # psi_k Z_E (k >= 2) is not the cycle index of a species: on sigma of type (k^j) its
    # coefficient times z_sigma is k^j > 0, while its labelled part vanishes
    for k in range(2, 5):
        for j in range(1, 4):
            mu = (1,) * j                      # x_k^j comes from x_1^j / j! in Z_E
            coef = Fraction(1, zlam(mu))
            check(coef * zlam((k,) * j) == k ** (j + M('psiZE-not-species')), 'psiZE-not-species')
    print('section 6 (cyclotomic identities) done')


# ---------------------------------------------------------------- §7 Ex 3.12 d: F_w = E(X_y)

def sec7():
    DEG = 7
    # cycle indices as {(partition, y-exponent): Fraction}
    # E(X_y)^(-1): every structure (the set U) fixed by every sigma, weight (-y)^n
    Zneg = {}
    for n in range(DEG + 1):
        for lam in partitions(n):
            Zneg[(lam, n)] = Fraction((-1) ** n, zlam(lam))
    # Z_{F_{w^2}}(x_2, x_4, ...) / Z_{F_w}: (exp sum y^{2k} x_{2k}/k) * exp(- sum y^k x_k / k)

    def expo(terms):
        res = {((), 0): Fraction(1)}
        for idx, ypow, c in terms:
            new = {}
            for (lam, e), v in res.items():
                r, cr = 0, Fraction(1)
                while sum(lam) + r * idx <= DEG:
                    key = (tuple(sorted(lam + (idx,) * r, reverse=True)), e + r * ypow)
                    new[key] = new.get(key, 0) + v * cr / factorial(r)
                    r += 1
                    cr *= c
            res = new
        return {k: v for k, v in res.items() if v}

    ratio = expo([(2 * k, 2 * k, Fraction(1, k)) for k in range(1, DEG // 2 + 1)]
                 + [(k, k, Fraction(-1, k)) for k in range(1, DEG + 1)])
    check(ratio == {k: v for k, v in Zneg.items() if v}, 'E(X_y)^(-1)')
    # the ring-homomorphism reading psi_k(-y) = -y^k gives 1/Z_{E(X_y)}, a different series
    inv = expo([(k, k, Fraction(-1, k)) for k in range(1, DEG + 1)])
    if M('E(X_y)^(-1)'):
        inv = ratio
    check(inv != ratio, 'E(X_y)^(-1)')
    check(inv.get(((2,), 2)) == Fraction(-1, 2) and ratio.get(((2,), 2)) == Fraction(1, 2), 'E(X_y)^(-1)')
    # type series: x_i -> x^i : 1/(1 + yx) = sum (-y)^n x^n; labelled: x_1 -> x, x_i -> 0: e^{-yx}
    for n in range(DEG + 1):
        t = sum(v for (lam, e), v in ratio.items() if sum(lam) == n)
        check(t == (-1) ** n, 'E(X_y)^(-1)')
        lab = sum(v for (lam, e), v in ratio.items() if lam == (1,) * n)
        check(lab == Fraction((-1) ** n, factorial(n)), 'E(X_y)^(-1)')
        t_inv = sum(v for (lam, e), v in inv.items() if sum(lam) == n)
        check(t_inv == (1 if n == 0 else -1 if n == 1 else 0), 'E(X_y)^(-1)')
    print('section 7 (Exercise 3.12 d) done')


SECTIONS = [sec1, sec2, sec3, sec4, sec5, sec6, sec7]


def main():
    if MUT is None and '--all-mutations' in sys.argv:
        import subprocess
        fams = sys.argv[sys.argv.index('--all-mutations') + 1:]
        silent = []
        for f in fams:
            out = subprocess.run([sys.executable, '-I', __file__, '--mutate', f], capture_output=True, text=True).stdout
            line = [l for l in out.splitlines() if l.startswith(f + ' ')]
            nfail = int(line[0].split()[3]) if line else 0
            print(f'mutation {f:22s} -> {nfail} failures')
            if nfail == 0:
                silent.append(f)
        print('families not detecting their mutation:', silent or 'none')
        return 1 if silent else 0
    for s in SECTIONS:
        s()
    total = sum(CHECKS.values())
    print()
    for fam in sorted(CHECKS):
        print(f'{fam:22s} {CHECKS[fam]:7d} checks  {FAILS[fam]:5d} failures')
    print(f'total {total} checks, {sum(FAILS.values())} failures' + (f'  (MUTATED RUN: {MUT})' if MUT else ''))
    return 0 if (MUT or not FAILS) else 1


if __name__ == '__main__':
    sys.exit(main())
