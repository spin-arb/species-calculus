#!/usr/bin/env python3
"""Finite witness for library/laws/structured-words-and-relations.md (bll-2013 Ex. 2.57-2.59).

Species are given in degree m as finite S_m-sets (a list of structures and a transport function);
F-structured words F<m>[V] are computed literally as orbit sets (F[m] x V^[m]) / S_m.
No source text is read or reproduced. Run: python3 witness.py
"""
import itertools as it
from fractions import Fraction
from math import factorial, gcd, comb
from collections import Counter

CHECKS = 0
FAIL = []


def check(cond, what):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAIL.append(what)


def perms(n):
    return list(it.permutations(range(n)))


def compose(a, b):  # (a o b)(i) = a[b[i]]
    return tuple(a[b[i]] for i in range(len(b)))


def inverse(a):
    r = [0] * len(a)
    for i, x in enumerate(a):
        r[x] = i
    return tuple(r)


def cycle_type(p):
    n, seen, ct = len(p), set(), Counter()
    for i in range(n):
        if i in seen:
            continue
        j, L = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            L += 1
        ct[L] += 1
    return ct


def power(p, k):
    r = tuple(range(len(p)))
    for _ in range(k):
        r = compose(p, r)
    return r


def nfix(p):
    return sum(1 for i, x in enumerate(p) if i == x)


def order(p):
    o = 1
    for L in cycle_type(p):
        o = o * L // gcd(o, L)
    return o


def ncycles(perm_on_set):
    """perm_on_set: dict x -> y, a permutation of a finite set; number of cycles."""
    seen, c = set(), 0
    for x in perm_on_set:
        if x in seen:
            continue
        c += 1
        y = x
        while y not in seen:
            seen.add(y)
            y = perm_on_set[y]
    return c


def phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)

# ---------------------------------------------------------------- species in degree m

def sp_L(m):
    return perms(m), lambda b, s: tuple(b[x] for x in s)


def sp_E(m):
    return [()], lambda b, s: s


def canon_cyc(t):
    if not t:
        return t
    i = t.index(min(t))
    return t[i:] + t[:i]


def sp_C(m):
    S = sorted({canon_cyc(p) for p in perms(m)}) if m >= 1 else []
    return S, lambda b, s: canon_cyc(tuple(b[x] for x in s))


def sp_S(m):  # permutations, transported by conjugation
    return perms(m), lambda b, s: compose(compose(b, s), inverse(b))


def sp_P(m):  # subsets
    S = [frozenset(c) for k in range(m + 1) for c in it.combinations(range(m), k)]
    return S, lambda b, s: frozenset(b[x] for x in s)


def sp_G(m):  # simple graphs
    E2 = list(it.combinations(range(m), 2))
    S = [frozenset(c) for k in range(len(E2) + 1) for c in it.combinations(E2, k)]
    return S, lambda b, s: frozenset(tuple(sorted((b[x], b[y]))) for x, y in s)


def sp_cosets(m, groups):
    """Sum of X^m/H over the listed subgroups H (each a set of permutations): cosets gH."""
    S = []
    for idx, H in enumerate(groups):
        seen = set()
        for g in perms(m):
            c = frozenset(compose(g, h) for h in H)
            if c not in seen:
                seen.add(c)
                S.append((idx, c))
    return S, lambda b, s: (s[0], frozenset(compose(b, g) for g in s[1]))


def gen_group(gens, m):
    G = {tuple(range(m))}
    frontier = list(G)
    while frontier:
        new = []
        for g in frontier:
            for h in gens:
                x = compose(g, h)
                if x not in G:
                    G.add(x)
                    new.append(x)
        frontier = new
    return frozenset(G)


def cycle_index_eval(sp, m, f):
    """Z_{F_m}(f(1), f(2), ...) = (1/m!) sum_beta fix F[beta] prod_k f(k)^{beta_k}."""
    S, act = sp
    tot = Fraction(0)
    for b in perms(m):
        fx = sum(1 for s in S if act(b, s) == s)
        if fx == 0:
            continue
        term = fx
        for L, c in cycle_type(b).items():
            term *= f(L) ** c
        tot += term
    return tot / factorial(m)

# ---------------------------------------------------------------- F<m>[V] literally

def words(sp, m, n):
    """Orbit set (F[m] x V^[m]) / S_m for V = [n]; returns (orbits as canonical reps, canon)."""
    S, act = sp
    idx = {s: i for i, s in enumerate(S)}
    Bs = perms(m)
    Binv = [inverse(b) for b in Bs]

    def canon(s, ph):
        best = None
        for b, bi in zip(Bs, Binv):
            key = (idx[act(b, s)], tuple(ph[bi[i]] for i in range(m)))  # phi o beta^{-1}
            if best is None or key < best:
                best = key
        return best

    orbs = set()
    for s in S:
        for ph in it.product(range(n), repeat=m):
            orbs.add(canon(s, ph))
    return sorted(orbs), canon, S


def sigma_on_words(orbs, canon, S, sig):
    return {o: canon(S[o[0]], tuple(sig[x] for x in o[1])) for o in orbs}


SPECIES = {'L': sp_L, 'E': sp_E, 'C': sp_C, 'S': sp_S, 'P': sp_P, 'G': sp_G}

# ---------------------------------------------------------------- Exercise 2.58 a, b

def ex258():
    global CHECKS
    for name, mk in SPECIES.items():
        for m in range(0, 5):
            if name == 'G' and m > 3:
                continue
            sp = mk(m)
            for n in range(0, 5 if m <= 3 else 4):
                orbs, canon, S = words(sp, m, n)
                # (b) labelled: |F<m>[n]| = Z_{F_m}(n, n, ...)
                check(len(orbs) == cycle_index_eval(sp, m, lambda k: n), f'2.58b labelled {name} m={m} n={n}')
                fixsum = Fraction(0)
                for sig in perms(n):
                    act = sigma_on_words(orbs, canon, S, sig)
                    check(sorted(act.values()) == orbs, f'sigma permutes orbits {name}')
                    fx = sum(1 for o, t in act.items() if o == t)
                    fixsum += fx
                    want = cycle_index_eval(sp, m, lambda k: nfix(power(sig, k)))
                    check(fx == want, f'2.58a {name} m={m} n={n} sig={sig}: {fx} vs {want}')
                # (b) type series by the partition formula: types on n points = sum_{k<=n} T_k
                if n <= 4:
                    types_burnside = fixsum / factorial(n)
                    tf = sum(types_with_partition(sp, m, k) for k in range(0, n + 1))
                    check(types_burnside == tf, f'2.58b types {name} m={m} n={n}: {types_burnside} vs {tf}')
                    if n <= 3 and m <= 3:
                        check(types_direct(sp, m, n) == tf, f'2.58b direct types {name} m={m} n={n}')


def set_partitions(elems, k):
    elems = list(elems)
    if not elems:
        if k == 0:
            yield []
        return
    if k == 0:
        return
    first, rest = elems[0], elems[1:]
    for p in set_partitions(rest, k - 1):
        yield [[first]] + p
    for p in set_partitions(rest, k):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


def types_with_partition(sp, m, k):
    """Number of S_m-orbits on F[m] x (partitions of [m] into exactly k blocks)."""
    S, act = sp
    parts = [frozenset(frozenset(b) for b in p) for p in set_partitions(range(m), k)]
    seen, cnt = set(), 0
    idx = {s: i for i, s in enumerate(S)}
    for s in S:
        for p in parts:
            if (idx[s], p) in seen:
                continue
            cnt += 1
            for b in perms(m):
                seen.add((idx[act(b, s)], frozenset(frozenset(b[x] for x in B) for B in p)))
    return cnt


def types_direct(sp, m, n):
    """S_m x S_n orbits on F[m] x [n]^[m], computed without Burnside."""
    S, act = sp
    idx = {s: i for i, s in enumerate(S)}
    seen, cnt = set(), 0
    Bs = perms(m)
    Ss = perms(n)
    for s in S:
        for ph in it.product(range(n), repeat=m):
            if (idx[s], ph) in seen:
                continue
            cnt += 1
            for b in Bs:
                bi = inverse(b)
                s2 = idx[act(b, s)]
                for g in Ss:
                    seen.add((s2, tuple(g[ph[bi[i]]] for i in range(m))))
    return cnt

# ---------------------------------------------------------------- Exercise 2.59 a, b

def ex259():
    for name, mk in SPECIES.items():
        for m in range(1, 4):
            sp = mk(m)
            for n in range(1, 6 if m <= 2 else 5):
                orbs, canon, S = words(sp, m, n)
                for sig in perms(n):
                    act = sigma_on_words(orbs, canon, S, sig)
                    cyc = ncycles(act)  # fix Rel_F[sigma] = 2^cyc (fixed subsets = unions of cycles)
                    w = order(sig)
                    f = lambda k: nfix(power(sig, k))
                    # f_k = sum_{d|k} d sigma_d
                    ct = cycle_type(sig)
                    for k in range(1, 7):
                        check(f(k) == sum(d * ct[d] for d in range(1, k + 1) if k % d == 0), 'f_k')
                    rhs = Fraction(0)
                    for d in range(1, w + 1):
                        if w % d == 0:
                            rhs += phi(w // d) * cycle_index_eval(sp, m, lambda k, d=d: f(d * k))
                    rhs /= w
                    check(cyc == rhs, f'2.59b {name} m={m} n={n} sig={sig}: {cyc} vs {rhs}')
                    if name == 'L':
                        a = 0
                        lens = list(ct.elements())
                        for tup in it.product(lens, repeat=m):
                            pass
                        # sum over ordered m-tuples of cycle lengths (i_1..i_m), weighted by multiplicities
                        a = Fraction(0)
                        keys = list(ct)
                        for tup in it.product(keys, repeat=m):
                            prod_i, prod_s, l = 1, 1, 1
                            for i in tup:
                                prod_i *= i
                                prod_s *= ct[i]
                                l = l * i // gcd(l, i)
                            a += Fraction(prod_i * prod_s, l)
                        check(cyc == a, f'2.59a m={m} n={n} sig={sig}: {cyc} vs {a}')
    # literal fixed-subset count for tiny cases: 2^cycles equals the number of sigma-stable subsets
    for name in ('L', 'C', 'S'):
        for m in (1, 2):
            sp = SPECIES[name](m)
            for n in (1, 2, 3):
                orbs, canon, S = words(sp, m, n)
                if len(orbs) > 16:
                    continue
                for sig in perms(n):
                    act = sigma_on_words(orbs, canon, S, sig)
                    stable = 0
                    for r in range(len(orbs) + 1):
                        for sub in it.combinations(orbs, r):
                            ss = set(sub)
                            if {act[o] for o in ss} == ss:
                                stable += 1
                    check(stable == 2 ** ncycles(act), f'fixed subsets {name} m={m} n={n}')

# ---------------------------------------------------------------- Exercise 2.57

def P_m_poly(k, ct):
    """Cycles of sigma on k-subsets, by the record's polynomial formula: sum over multisets of
    distinct cycles met, with intersection sizes a_j >= 1, of (choice count) x (orbit count)."""
    # enumerate compositions of k into r positive parts a_1..a_r attached to cycle lengths i_1..i_r
    # with a_j <= i_j; count choices of distinct cycles as products of binomials.
    total = Fraction(0)
    lengths = sorted(ct)
    # shapes: multiset of (length, a) pairs; generate as nondecreasing sequences
    pairs = [(i, a) for i in lengths for a in range(1, i + 1) if a <= k]

    def rec(start, rem, chosen):
        nonlocal total
        if rem == 0:
            mult = Counter(chosen)
            # choose distinct cycles: for each length i, the pairs with that length need distinct cycles
            bylen = Counter()
            for (i, a), c in mult.items():
                bylen[i] += c
            ways = Fraction(1)
            for i, c in bylen.items():
                ways *= comb(ct[i], c) * factorial(c)
            for c in mult.values():
                ways /= factorial(c)
            total += ways * orbit_count_shape(chosen)
            return
        for j in range(start, len(pairs)):
            i, a = pairs[j]
            if a <= rem:
                rec(j, rem - a, chosen + [pairs[j]])

    rec(0, k, [])
    return total


_shape_cache = {}


def orbit_count_shape(shape):
    """Number of <sigma>-orbits on tuples (T_1..T_r), T_j an a_j-subset of a fixed i_j-cycle,
    the cycles being distinct and labelled by position (unordered among equal pairs is handled by
    the caller's division). Computed by Burnside over the cyclic group of order lcm(i_j)."""
    key = tuple(shape)
    if key in _shape_cache:
        return _shape_cache[key]
    lens = [i for i, a in shape]
    w = 1
    for i in lens:
        w = w * i // gcd(w, i)
    # Burnside: (1/w) sum_t prod_j #{a_j-subsets of Z_{i_j} invariant under +t}
    tot = 0
    for t in range(w):
        p = 1
        for i, a in shape:
            g = gcd(t % i, i) if t % i else i  # rotation by t on Z_i has g cycles of length i/g
            L = i // g
            p *= comb(g, a // L) if a % L == 0 else 0
        tot += p
    # Orbits of tuples; when equal pairs (i,a) repeat, the unordered choice of cycles was counted
    # in 'ways' as an unordered set, and tuples over an unordered set of cycles correspond bijectively
    # to subsets, so no further division.
    r = Fraction(tot, w)
    _shape_cache[key] = r
    return r


def ex257():
    for n in range(0, 7):
        for m in range(0, 4):
            k = m + 1
            ks = [frozenset(c) for c in it.combinations(range(n), k)]
            for sig in perms(n):
                act = {s: frozenset(sig[x] for x in s) for s in ks}
                cyc = ncycles(act)
                check(cyc == P_m_poly(k, cycle_type(sig)), f'2.57b P_m n={n} m={m} sig={sig}')
            # literal pure m-complexes (vertex condition) vs P □ P^[m+1]
            if n <= 5 and comb(n, k) <= 10:
                pure, comp_all = 0, 2 ** len(ks)
                for r in range(len(ks) + 1):
                    for sub in it.combinations(ks, r):
                        if set().union(*sub) == set(range(n)) if sub else n == 0:
                            pure += 1
                # E . C^[m] = P □ P^[m+1]: sum_j C(n,j) |C^[m][j]| = 2^{C(n,m+1)}
                PC = {}
                for j in range(n + 1):
                    kj = [frozenset(c) for c in it.combinations(range(j), k)]
                    cnt = 0
                    for r in range(len(kj) + 1):
                        for sub in it.combinations(kj, r):
                            if (set().union(*sub) if sub else set()) == set(range(j)):
                                cnt += 1
                    PC[j] = cnt
                check(sum(comb(n, j) * PC[j] for j in range(n + 1)) == comp_all, f'2.57 E.C=PoP n={n} m={m}')
                LITERAL.append((m, n, pure, comp_all))


LITERAL = []


def ex257_literal():
    """Literal reading (vertex condition): fix C^[m][sigma] by Mobius inversion over sigma-stable
    subsets W: sum_W (-1)^{cycles of sigma off W} 2^{P_m(sigma|W)}, against direct enumeration."""
    for n in range(0, 5):
        for m in range(0, 3):
            k = m + 1
            ks = [frozenset(c) for c in it.combinations(range(n), k)]
            if len(ks) > 10:
                continue
            pures = []
            for r in range(len(ks) + 1):
                for sub in it.combinations(ks, r):
                    if (set().union(*sub) if sub else set()) == set(range(n)):
                        pures.append(frozenset(sub))
            for sig in perms(n):
                direct = sum(1 for c in pures if frozenset(frozenset(sig[x] for x in S) for S in c) == c)
                # cycles of sigma on U
                cyc, seen = [], set()
                for i in range(n):
                    if i in seen:
                        continue
                    c, j = [], i
                    while j not in seen:
                        seen.add(j); c.append(j); j = sig[j]
                    cyc.append(c)
                tot = 0
                for r in range(len(cyc) + 1):
                    for chosen in it.combinations(range(len(cyc)), r):
                        W = [x for t in chosen for x in cyc[t]]
                        ct = Counter(len(cyc[t]) for t in chosen)
                        tot += (-1) ** (len(cyc) - r) * 2 ** int(P_m_poly(k, ct))
                check(direct == tot, f'2.57 literal Mobius n={n} m={m} sig={sig}: {direct} vs {tot}')


def ex258_surjective():
    """F<m> = E . F<m>_surj, with F<m>_surj[k] the S_m-orbits on F[m] x Surj([m],[k]); the degree-m
    part of F<m>_surj is F_m. Labelled counts: |F<m>[n]| = sum_k C(n,k) |F<m>_surj[k]|; and the
    labelled series is e^x (1/m!) sum_beta fix F[beta] T_{c(beta)}(x), T the Touchard polynomial."""
    def stirling2(c, k):
        if c == k:
            return 1
        if k == 0 or k > c:
            return 0
        return k * stirling2(c - 1, k) + stirling2(c - 1, k - 1)
    for name, mk in SPECIES.items():
        for m in range(0, 4):
            sp = mk(m)
            S, act = sp
            surj = {}
            for k in range(0, m + 1):
                orbs, canon, _ = words(sp, m, k)
                surj[k] = sum(1 for o in orbs if set(o[1]) == set(range(k)))
            check(surj.get(m, 0) == len(S), f'degree-m surjective part is F_m {name} m={m}')
            # Touchard form: |F<m>_surj[k]| / k! ... coefficient of x^k/k! in (1/m!) sum fix T_c
            for k in range(0, m + 1):
                coef = Fraction(0)
                for b in perms(m):
                    fx = sum(1 for s in S if act(b, s) == s)
                    c = sum(cycle_type(b).values())
                    coef += fx * stirling2(c, k)
                coef = coef * factorial(k) / factorial(m)
                check(coef == surj[k], f'Touchard {name} m={m} k={k}: {coef} vs {surj[k]}')
            for n in range(0, 5):
                orbs, _, _ = words(sp, m, n)
                check(len(orbs) == sum(comb(n, k) * surj[k] for k in range(0, min(n, m) + 1)), f'E.surj {name} m={m} n={n}')

# ---------------------------------------------------------------- is F<m> determined by Z_{F_m}?

def subgroups(n):
    els = perms(n)
    subs = set()
    for a in els:
        for b in els:
            subs.add(gen_group([a, b], n))
    return subs


def marks(sp, m, n, subs):
    orbs, canon, S = words(sp, m, n)
    acts = {sig: sigma_on_words(orbs, canon, S, sig) for sig in perms(n)}
    out = {}
    for K in subs:
        out[K] = sum(1 for o in orbs if all(acts[g][o] == o for g in K))
    return out


def ex_marks():
    m = 3
    ident = tuple(range(3))
    S3 = frozenset(perms(3))
    A3 = gen_group([(1, 2, 0)], 3)
    S2 = gen_group([(1, 0, 2)], 3)
    triv = frozenset([ident])
    A = sp_cosets(3, [triv, S3, S3])          # X^3 + 2 E_3
    B = sp_cosets(3, [S2, S2, A3])            # 2 X.E_2 + C_3
    for b in perms(3):  # same cycle index
        check(sum(1 for s in A[0] if A[1](b, s) == s) == sum(1 for s in B[0] if B[1](b, s) == s), 'Z_A = Z_B')
    res = {}
    for n in (2, 3, 4):
        subs = subgroups(n)
        ma, mb = marks(A, m, n, subs), marks(B, m, n, subs)
        diff = [(len(K), ma[K], mb[K]) for K in subs if ma[K] != mb[K]]
        res[n] = (len(subs), diff)
    return res


if __name__ == '__main__':
    ex257()
    print('Ex 2.57: literal pure m-complexes (vertex condition) vs |P □ P^[m+1][n]|:')
    for m, n, pure, comp in LITERAL:
        print(f'  m={m} n={n}: pure={pure}  P□P^[m+1]={comp}')
    # the coefficient of sigma_1^2 in P_1 is 1/2: P_1(sigma = id_n) = C(n,2)
    check(all(P_m_poly(2, Counter({1: n})) == comb(n, 2) for n in range(0, 9)), 'P_1(id)')
    ex257_literal()
    c0 = CHECKS
    ex258()
    ex258_surjective()
    c1 = CHECKS
    ex259()
    print(f'Ex 2.57: {c0} checks; Ex 2.58: {c1 - c0}; Ex 2.59 and marks: counted below')
    r = ex_marks()
    for n, (ns, diff) in r.items():
        print(f'marks of A<3>, B<3> on {n}-sets: {ns} subgroups, differing at (|K|, mark A, mark B): {sorted(diff)}')
    print(f'{CHECKS} checks, {len(FAIL)} failures')
    for f in FAIL[:20]:
        print('FAIL', f)
