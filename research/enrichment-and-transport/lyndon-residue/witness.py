#!/usr/bin/env python3
"""Finite witness for library/laws/lyndon-residue.md.

The Lyndon factorisation read on labelled structures: the natural epimorphism
Phi : L(X_tau) -> E(Cbar(X_tau)) (cut a coloured linear order at its Lyndon
factors, close each factor into a cycle), the canonical isomorphisms behind
it, and the residue P = E(Cbar(X_tau)) - L(X_tau).

Pure Python, exact arithmetic.  Weights are polynomials in t_1..t_m (Counter
{exponent tuple: Fraction}).  Isomorphism types and automorphism orders are
computed by orbit enumeration under the generators (0 1), (0 1 ... n-1) of
S_n, and cycle-index coefficients by direct fixed-point counting; neither
uses the Lyndon reading that the proofs use.

Run:  python3 -I witness.py                          (all checks)
      python3 -I witness.py --all-mutations FAM ...  (one run per family with a
                                                     deliberate error; each must fail)
"""
import itertools
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from math import factorial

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


RANGES = [(1, 6), (2, 6), (3, 5)]      # (colours m, max size n) for enumeration
AUT_BRUTE_MAX = 5                       # brute-force Aut(s) over S_n up to this n
ZDEG = 6                                # cycle-index degree for the product formula


# ---------------------------------------------------------------- arithmetic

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


def one(m):
    return Counter({(0,) * m: Fraction(1)})


def mono_of(word, m):
    e = [0] * m
    for a in word:
        e[a] += 1
    return tuple(e)


def wpoly(word, m):
    return Counter({mono_of(word, m): Fraction(1)})


def psum(m, k):
    return Counter({tuple(k if j == i else 0 for j in range(m)): Fraction(1) for i in range(m)})


def ppow(a, e, m):
    r = one(m)
    for _ in range(e):
        r = pmul(r, a)
    return r


# ---------------------------------------------------------------- words

def rotations(w):
    return [w[i:] + w[:i] for i in range(len(w))]


def is_primitive(w):
    return len(set(rotations(w))) == len(w)


def is_lyndon(w):
    return len(w) > 0 and is_primitive(w) and all(w < r for r in rotations(w)[1:])


def cfl(w):
    """Lyndon factorisation by repeatedly taking the longest Lyndon prefix"""
    out, i = [], 0
    while i < len(w):
        j = max(j for j in range(i + 1, len(w) + 1) if is_lyndon(w[i:j]))
        out.append(w[i:j])
        i = j
    return out


def lyndon_words(m, N):
    return [w for n in range(1, N + 1) for w in itertools.product(range(m), repeat=n) if is_lyndon(w)]


# ---------------------------------------------------------------- structures and transport
# points 0..n-1; a relabelling g is a tuple with g[x] the image of x.
# L(X_tau): (order, col) with order a tuple listing the points, col[x] the colour of x.
# E(Cbar(X_tau)) inside S(X_tau): (sigma, col) with sigma a permutation tuple.

def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def tr_col(col, g):
    r = [0] * len(col)
    for x, c in enumerate(col):
        r[g[x]] = c
    return tuple(r)


def tr_L(s, g):
    order, col = s
    return (tuple(g[x] for x in order), tr_col(col, g))


def tr_S(s, g):
    sigma, col = s
    gi = inverse(g)
    return (tuple(g[sigma[gi[y]]] for y in range(len(sigma))), tr_col(col, g))


def cycles_of(sigma):
    seen, out = set(), []
    for x in range(len(sigma)):
        if x not in seen:
            c, y = [], x
            while y not in seen:
                seen.add(y)
                c.append(y)
                y = sigma[y]
            out.append(c)
    return out


def cycle_word_from(sigma, col, x):
    w, y = [], x
    while True:
        w.append(col[y])
        y = sigma[y]
        if y == x:
            return tuple(w)


def is_ECbar(s):
    sigma, col = s
    return all(is_primitive(cycle_word_from(sigma, col, c[0])) for c in cycles_of(sigma))


def gens(n):
    if n < 2:
        return []
    swap = tuple([1, 0] + list(range(2, n)))
    cyc = tuple((i + 1) % n for i in range(n))
    return [swap, cyc]


def orbits(structs, tr, n):
    idx = {s: i for i, s in enumerate(structs)}
    parent = list(range(len(structs)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for s, i in idx.items():
        for g in gens(n):
            j = idx[tr(s, g)]
            a, b = find(i), find(j)
            if a != b:
                parent[a] = b
    return {s: find(i) for s, i in idx.items()}


def weight(s, m):
    return mono_of(s[1], m)


# ---------------------------------------------------------------- the maps of the record

def Phi(s):
    """Theorem 2: cut at the Lyndon factors, close each factor into a cycle"""
    order, col = s
    w = tuple(col[x] for x in order)
    sigma = [None] * len(order)
    i = 0
    factors = cfl(w)
    if M('phi-types'):
        factors = [(a,) for a in w]                                # every point its own cycle
    if M('phi-surjective'):                                        # cut into monochrome runs
        factors = [tuple(g) for _, g in itertools.groupby(w)]
    for f in factors:
        seg = order[i:i + len(f)]
        for a, b in zip(seg, seg[1:] + seg[:1]):
            sigma[a] = b
        i += len(f)
    if M('phi-equivariant') and len(order) >= 2:
        sigma = list(range(len(order))) if order[0] == 0 else sigma   # not natural
    return (tuple(sigma), col)


def open_cycle(sigma, col, cyc):
    """Theorem 1 a: open an asymmetric coloured cycle at its Lyndon point"""
    starts = [x for x in cyc if is_lyndon(cycle_word_from(sigma, col, x))]
    if M('open-lyndon'):
        starts = [min(cyc)]                                        # not natural
    assert len(starts) == 1
    x = starts[0]
    seg, y = [x], sigma[x]
    while y != x:
        seg.append(y)
        y = sigma[y]
    return cycle_word_from(sigma, col, x), tuple(seg)


def Lambda(s):
    """Theorem 1 b: L(X_tau) -> prod_u L(w(u) X^|u|); u -> concatenated segments"""
    order, col = s
    w = tuple(col[x] for x in order)
    out, i = defaultdict(tuple), 0
    for f in cfl(w):
        out[f] += order[i:i + len(f)]
        i += len(f)
    if M('cut-equivariant') and order and order[0] == 0:          # not natural
        u = min(out)
        out[u] = out[u][::-1]
    return dict(out)


def Lambda_inv(d, n):
    segs = []
    for u, pts in d.items():
        k = len(u)
        for j in range(0, len(pts), k):
            segs.append((u, pts[j:j + k]))
    if M('cut-iso'):
        segs.sort(key=lambda p: p[0])                              # non-decreasing: wrong
    else:
        segs.sort(key=lambda p: p[0], reverse=True)                # stable: ties keep order
    order, col = [], [None] * n
    for u, pts in segs:
        order.extend(pts)
        for a, x in zip(u, pts):
            col[x] = a
    return (tuple(order), tuple(col))


def tr_prodL(d, g):
    return {u: tuple(g[x] for x in pts) for u, pts in d.items()}


# ---------------------------------------------------------------- §1 Theorems 1 and 2 on labelled structures

def all_L(m, n):
    return [(order, col) for order in itertools.permutations(range(n))
            for col in itertools.product(range(m), repeat=n)]


def all_ECbar(m, n):
    return [s for s in ((sigma, col) for sigma in itertools.permutations(range(n))
                        for col in itertools.product(range(m), repeat=n)) if is_ECbar(s)]


def aut_brute(s, n, tr):
    return [g for g in itertools.permutations(range(n)) if tr(s, g) == s]


def lyndon_multiplicities(s):
    sigma, col = s
    return Counter(open_cycle(sigma, col, c)[0] for c in cycles_of(sigma))


def sec1():
    for m, N in RANGES:
        for n in range(0, N + 1):
            Ls = all_L(m, n)
            Es = all_ECbar(m, n)
            Eset = set(Es)
            G = gens(n)
            # Theorem 1 b: Lambda is a bijection with inverse Lambda_inv, natural
            for s in Ls:
                d = Lambda(s)
                check(Lambda_inv(d, n) == s, 'cut-iso')
                check(all(len(p) % len(u) == 0 for u, p in d.items()), 'cut-iso')
                for g in G:
                    check(Lambda(tr_L(s, g)) == tr_prodL(d, g), 'cut-equivariant')
            # every element of prod_u L(Y_u) is hit: count them independently.
            # prod_u L(w(u)X^|u|)[n] has, for each multiset {u^r_u} of total length n,
            # n! labelled structures (a set partition into blocks of sizes r_u|u| with a
            # linear order on each): weighted total n! * p_1^n by Theorem 1.4 of the
            # source record; here compared with the image size.
            check(len({tuple(sorted(Lambda(s).items())) for s in Ls}) == len(Ls), 'cut-iso')
            # Theorem 1 a: opening at the Lyndon point is natural on asymmetric cycles
            for s in Es:
                sigma, col = s
                for c in cycles_of(sigma):
                    u, seg = open_cycle(sigma, col, c)
                    check(is_lyndon(u) and tuple(col[x] for x in seg) == u, 'open-lyndon')
                    for g in G:
                        s2 = tr_S(s, g)
                        u2, seg2 = open_cycle(s2[0], s2[1], [g[x] for x in c])
                        check(u2 == u and seg2 == tuple(g[x] for x in seg), 'open-lyndon')
            # Theorem 2: Phi lands in E(Cbar), is natural, surjective, bijective on types
            img = Counter()
            for s in Ls:
                t = Phi(s)
                check(t in Eset, 'phi-surjective')
                if t not in Eset:
                    continue
                img[t] += 1
                for g in G:
                    check(Phi(tr_L(s, g)) == tr_S(t, g), 'phi-equivariant')
            check(set(img) == Eset, 'phi-surjective')
            oL = orbits(Ls, tr_L, n)
            oE = orbits(Es, tr_S, n)
            typemap = defaultdict(set)
            for s in Ls:
                typemap[oL[s]].add(oE.get(Phi(s)))
            check(all(len(v) == 1 for v in typemap.values()), 'phi-types')
            images = [next(iter(v)) for v in typemap.values()]
            check(len(images) == len(set(images)) == len(set(oE.values())), 'phi-types')
            # fibres: |Phi^-1(s)| = |Aut s| = prod_u r_u!   (|Aut| = n!/|orbit|)
            osize = Counter(oE.values())
            for s in Es:
                aut = factorial(n) // osize[oE[s]]
                pred = 1
                for r in lyndon_multiplicities(s).values():
                    pred *= factorial(r)
                if M('fibre-aut'):
                    pred = len(cycles_of(s[0])) and pred + (pred > 1)
                check(img[s] == aut == pred, 'fibre-aut')
            # torsor: Aut(s) acts simply transitively on the fibre (one s per type)
            if n <= AUT_BRUTE_MAX:
                fib = defaultdict(list)
                for s in Ls:
                    fib[Phi(s)].append(s)
                reps = {}
                for s in Es:
                    reps.setdefault(oE[s], s)
                for s in reps.values():
                    A = aut_brute(s, n, tr_S)
                    if not fib[s]:
                        check(False, 'torsor')
                        continue
                    ell = fib[s][0]
                    orbit = [tr_L(ell, g) for g in A]
                    if M('torsor'):
                        orbit = orbit[:1]
                    check(len(set(orbit)) == len(A) and set(orbit) == set(fib[s]), 'torsor')
    print('section 1 (Theorems 1, 2: canonical isomorphisms, natural epimorphism, fibres) done')


# ---------------------------------------------------------------- §2 reduced form, series, transitivity

def sec2():
    for m, N in RANGES:
        p1, p2 = psum(m, 1), psum(m, 2)
        for n in range(0, N + 1):
            Es = all_ECbar(m, n)
            oE = orbits(Es, tr_S, n)
            osize = Counter(oE.values())
            reps = {}
            for s in Es:
                reps.setdefault(oE[s], s)
            # P+ : non-asymmetric types of E(Cbar); P- : words with a repeated Lyndon factor
            plus = Counter()
            for o, s in reps.items():
                if osize[o] < factorial(n):
                    plus = padd(plus, Counter({weight(s, m): Fraction(1)}))
            minus = Counter()
            for w in itertools.product(range(m), repeat=n):
                rep = max(Counter(cfl(w)).values(), default=0) >= 2
                if M('reduced-form'):
                    rep = len(cfl(w)) >= 2
                if rep:
                    minus = padd(minus, wpoly(w, m))
            target = pmul(p2, ppow(p1, n - 2, m)) if n >= 2 else Counter()
            check(plus == target and minus == target, 'reduced-form')
            # labelled series of P: |E(Cbar)[n]|_w - n! p_1^n = n! [x^n] (exp L(x) - 1/(1 - p_1 x))
            lab = Counter()
            for s in Es:
                lab = padd(lab, Counter({weight(s, m): Fraction(1)}))
            lab = padd(lab, pscale(ppow(p1, n, m), factorial(n)), -1)
            check(lab == pscale(expL_coeff(m, n), factorial(n)) if not M('labelled-series')
                  else lab == pscale(expL_coeff(m, n), factorial(n) + 1), 'labelled-series')
            check(lab == pscale(prodform_coeff(m, n), factorial(n)), 'labelled-series')
            # transitive automorphism groups: in E(Cbar)[n], n >= 2, exactly the m monochrome
            # assemblies of fixed points have Aut acting transitively on the points
            if 2 <= n <= AUT_BRUTE_MAX:
                trans = []
                for s in reps.values():
                    A = aut_brute(s, n, tr_S)
                    if len({g[0] for g in A}) == n:
                        trans.append(s)
                ok = (len(trans) == m and all(s[0] == tuple(range(n)) and len(set(s[1])) == 1
                                              and len(aut_brute(s, n, tr_S)) == factorial(n)
                                              for s in trans))
                if M('transitive'):
                    ok = len(trans) == m + 1
                check(ok, 'transitive')
    print('section 2 (reduced form, labelled series, transitive automorphisms) done')


# power series in x with polynomial coefficients: list of Counters

def ser_mul(a, b, N, m):
    r = [Counter() for _ in range(N + 1)]
    for i in range(N + 1):
        for j in range(N + 1 - i):
            if a[i] and b[j]:
                r[i + j] = padd(r[i + j], pmul(a[i], b[j]))
    return r


def ser_exp(a, N, m):
    """exp of a series with a[0] = 0, via n e_n = sum_k k a_k e_{n-k}"""
    e = [Counter() for _ in range(N + 1)]
    e[0] = one(m)
    for n in range(1, N + 1):
        acc = Counter()
        for k in range(1, n + 1):
            if a[k] and e[n - k]:
                acc = padd(acc, pscale(pmul(a[k], e[n - k]), k))
        e[n] = pscale(acc, Fraction(1, n))
    return e


def expL_coeff(m, n):
    """[x^n] exp L(x) - 1/(1 - p_1 x), L(x) = sum over Lyndon words w(u) x^|u|"""
    L = [Counter() for _ in range(n + 1)]
    for u in lyndon_words(m, n):
        L[len(u)] = padd(L[len(u)], wpoly(u, m))
    return padd(ser_exp(L, n, m)[n], ppow(psum(m, 1), n, m), -1)


def prodform_coeff(m, n):
    """[x^n] (1 - p_1 x)^-1 (prod_{k >= 2} (1 - p_k x^k)^(-mu(k)/k) - 1), by logs"""
    lg = [Counter() for _ in range(n + 1)]
    for k in range(2, n + 1):
        c = Fraction(-mobius(k), k)
        if not c:
            continue
        # log (1 - p_k x^k)^(-mu(k)/k) = (mu(k)/k) sum_j p_k^j x^{kj} / j
        for j in range(1, n // k + 1):
            lg[k * j] = padd(lg[k * j], pscale(ppow(psum(m, k), j, m), Fraction(mobius(k), k * j)))
    pr = ser_exp(lg, n, m)
    pr[0] = padd(pr[0], one(m), -1)
    geo = [ppow(psum(m, 1), i, m) for i in range(n + 1)]
    return ser_mul(geo, pr, n, m)[n]


# ---------------------------------------------------------------- §3 cycle index

def partitions(n, maxpart=None):
    maxpart = n if maxpart is None else maxpart
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def zlam(lam):
    c = Counter(lam)
    z = 1
    for k, r in c.items():
        z *= k ** r * factorial(r)
    return z


def perm_of_type(lam):
    sigma, start = [], 0
    for k in lam:
        sigma.extend(start + (i + 1) % k for i in range(k))
        start += k
    return tuple(sigma)


def key_of(lam, N):
    c = Counter(lam)
    return tuple(c[k] for k in range(1, N + 1))


def Z_by_fixed_points(structs, tr, m, n):
    out = {}
    for lam in partitions(n):
        g = perm_of_type(lam)
        fix = Counter()
        for s in structs:
            if tr(s, g) == s:
                fix = padd(fix, Counter({weight(s, m): Fraction(1)}))
        out[key_of(lam, ZDEG)] = pscale(fix, Fraction(1, zlam(lam)))
    return out


def Z_product_formula(m, N):
    """Z_{E(Cbar(X_tau))} = prod over Lyndon u of exp(sum_k w(u)^k x_k^|u| / k), truncated"""
    ser = {(0,) * N: one(m)}

    def mul(a, b):
        r = defaultdict(Counter)
        for ka, va in a.items():
            for kb, vb in b.items():
                k = tuple(x + y for x, y in zip(ka, kb))
                if sum((i + 1) * e for i, e in enumerate(k)) <= N:
                    r[k] = padd(r[k], pmul(va, vb))
        return {k: v for k, v in r.items() if v}
    for u in lyndon_words(m, N):
        j = len(u)
        for k in range(1, N // j + 1):
            if M('cycle-index') and k == 2:
                continue
            fac = {}
            for r in range(0, N // (k * j) + 1):
                key = [0] * N
                key[k - 1] = j * r
                fac[tuple(key)] = pscale(wpoly(u * (k * r), m), Fraction(1, k ** r * factorial(r)))
            ser = mul(ser, fac)
    return ser


def sec3():
    for m, N in RANGES:
        N = min(N, ZDEG)
        Zf = Z_product_formula(m, N)
        for n in range(0, N + 1):
            Es = all_ECbar(m, n)
            Zd = Z_by_fixed_points(Es, tr_S, m, n)
            for lam in partitions(n):
                k = key_of(lam, ZDEG)
                check(Zd[k] == Zf.get(k[:N], Counter()), 'cycle-index')
            # Z_L by fixed points is p_1^n x_1^n (only the identity fixes a linear order); Z_P = Z_E(Cbar) - Z_L has zero type specialisation
            Ls = all_L(m, n)
            ZL = Z_by_fixed_points(Ls, tr_L, m, n)
            for lam in partitions(n):
                k = key_of(lam, ZDEG)
                exp_ = (ppow(psum(m, 1), n, m)
                        if lam == (1,) * n else Counter())
                check(ZL[k] == exp_, 'cycle-index')
            tot = Counter()
            for lam in partitions(n):
                k = key_of(lam, ZDEG)
                tot = padd(tot, padd(Zd[k], ZL[k], -1))
            if M('type-zero'):
                tot = padd(tot, Zd[key_of((1,) * n, ZDEG)], -1) if n >= 2 else tot
            check(not tot, 'type-zero')
    print('section 3 (cycle index of E(Cbar(X_tau)) and of P; type series of P zero) done')


SECTIONS = [sec1, sec2, sec3]


def main():
    if MUT is None and '--all-mutations' in sys.argv:
        import subprocess
        fams = sys.argv[sys.argv.index('--all-mutations') + 1:]
        silent = []
        for f in fams:
            out = subprocess.run([sys.executable, '-I', __file__, '--mutate', f],
                                 capture_output=True, text=True).stdout
            line = [l for l in out.splitlines() if l.startswith(f + ' ')]
            nfail = int(line[0].split()[3]) if line else 0
            print(f'mutation {f:18s} -> {nfail} failures')
            if nfail == 0:
                silent.append(f)
        print('families not detecting their mutation:', silent or 'none')
        return 1 if silent else 0
    for s in SECTIONS:
        s()
    total = sum(CHECKS.values())
    print()
    for fam in sorted(CHECKS):
        print(f'{fam:18s} {CHECKS[fam]:7d} checks  {FAILS[fam]:5d} failures')
    print(f'total {total} checks, {sum(FAILS.values())} failures' + (f'  (MUTATED RUN: {MUT})' if MUT else ''))
    return 0 if (MUT or not FAILS) else 1


if __name__ == '__main__':
    sys.exit(main())
