#!/usr/bin/env python3
"""Finite witness for bll-2013 Ex. 2.57-2.59 (investigation functorial-words-and-complexes;
condensed record: library/laws/structured-words-and-relations.md; draft record at c314756).

Standard library only. Every check increments CHECKS; any failure increments
FAILS and is printed. Negative controls must fail and are counted as checks
when they do. Run: python3 witness.py
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from functools import lru_cache
from math import comb, factorial, gcd

CHECKS = 0
FAILS = 0


def check(cond, what):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print("FAIL:", what)


def control(cond, what):
    """A negative control: cond must be False."""
    check(not cond, "negative control unexpectedly held: " + what)


# ---------------------------------------------------------------- permutations
def compose(p, q):  # (p o q)(i) = p[q[i]]
    return tuple(p[i] for i in q)


def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def cycle_type(p):
    seen, ct = set(), {}
    for i in range(len(p)):
        if i not in seen:
            ln, j = 0, i
            while j not in seen:
                seen.add(j)
                j = p[j]
                ln += 1
            ct[ln] = ct.get(ln, 0) + 1
    return ct


def power(p, k):
    r = tuple(range(len(p)))
    for _ in range(k):
        r = compose(p, r)
    return r


def order(p):
    o = 1
    for ln in cycle_type(p):
        o = o * ln // gcd(o, ln)
    return o


def fixcount(p):
    return sum(1 for i, x in enumerate(p) if i == x)


def cycles_of_action(points, act):
    """Number of cycles of a permutation given as a function on a finite set."""
    seen, c = set(), 0
    for x in points:
        if x not in seen:
            c += 1
            y = x
            while y not in seen:
                seen.add(y)
                y = act(y)
    return c


def gens(n):
    """A transposition and an n-cycle generate S_n."""
    g = []
    if n >= 2:
        t = list(range(n)); t[0], t[1] = 1, 0; g.append(tuple(t))
        g.append(tuple((i + 1) % n for i in range(n)))
    return g


# ---------------------------------------------------------------- species on [m]
def canon_cycle(t):
    if not t:
        return t
    i = t.index(min(t))
    return t[i:] + t[:i]


SPECIES = {
    # name: (structures on range(m), transport act(perm, s))
    "L": (lambda m: list(permutations(range(m))),
          lambda p, s: tuple(p[x] for x in s)),
    "E": (lambda m: [()], lambda p, s: s),
    "C": (lambda m: [canon_cycle((0,) + q) for q in permutations(range(1, m))] if m else [],
          lambda p, s: canon_cycle(tuple(p[x] for x in s))),
    "P": (lambda m: [frozenset(c) for k in range(m + 1) for c in combinations(range(m), k)],
          lambda p, s: frozenset(p[x] for x in s)),
    "G": (lambda m: [frozenset(es) for k in range(comb(m, 2) + 1)
                     for es in combinations([frozenset(e) for e in combinations(range(m), 2)], k)],
          lambda p, s: frozenset(frozenset(p[x] for x in e) for e in s)),
    # X . E_2 : a distinguished point and the rest has exactly two points
    "XE2": (lambda m: [(i,) for i in range(m)] if m == 3 else [],
            lambda p, s: (p[s[0]],)),
}


def skey(s):
    if isinstance(s, frozenset):
        return (1, tuple(sorted(skey(x) for x in s)))
    if isinstance(s, tuple):
        return (0, tuple(skey(x) for x in s))
    return (2, s)


def cycle_index_eval(name, m, ys):
    """Z_{F_m}(y_1, y_2, ...) = (1/m!) sum_beta fix F[beta] prod y_k^{beta_k}."""
    structs, act = SPECIES[name]
    S = structs(m)
    tot = Fraction(0)
    for b in permutations(range(m)):
        fx = sum(1 for s in S if act(b, s) == s)
        if fx:
            term = Fraction(fx)
            for ln, cnt in cycle_type(b).items():
                term *= Fraction(ys[ln - 1]) ** cnt
            tot += term
    return tot / factorial(m)


# ---------------------------------------------------------------- F<m>[V]
def structured_words(name, m, n):
    """F<m>[V] for V = range(n): S_m-orbits of F[m] x V^[m], beta.(s,phi) = (F[beta]s, phi o beta^-1).

    Returns (canonical orbit map rep(s, phi), list of orbit representatives)."""
    structs, act = SPECIES[name]
    S = structs(m)
    betas = list(permutations(range(m)))

    def rep(s, phi):
        best = None
        for b in betas:
            bi = inverse(b)
            cand = (act(b, s), tuple(phi[bi[i]] for i in range(m)))
            k = (skey(cand[0]), cand[1])
            if best is None or k < best[0]:
                best = (k, cand)
        return best[1]

    reps = {}
    for s in S:
        for phi in product(range(n), repeat=m):
            r = rep(s, phi)
            reps[(skey(r[0]), r[1])] = r
    return rep, list(reps.values())


def word_action(rep, sigma):
    """sigma acts on F<m>[V] by phi -> sigma o phi."""
    return lambda w: rep(w[0], tuple(sigma[x] for x in w[1]))


def wkey(w):
    return (skey(w[0]), w[1])


# =========================================================== Ex. 2.57: complexes
def all_subsets(n):
    return [frozenset(c) for k in range(1, n + 1) for c in combinations(range(n), k)]


def is_complex(Cset, n):
    if any(frozenset([u]) not in Cset for u in range(n)):
        return False
    for S in Cset:
        for k in range(1, len(S)):
            for T in combinations(sorted(S), k):
                if frozenset(T) not in Cset:
                    return False
    return True


def maximal(Cset):
    return {S for S in Cset if not any(S < T for T in Cset)}


def is_pure(Cset, m):
    return all(len(S) == m + 1 for S in maximal(Cset))


def downclose(Fam):
    out = set()
    for S in Fam:
        for k in range(1, len(S) + 1):
            for T in combinations(sorted(S), k):
                out.add(frozenset(T))
    return frozenset(out)


def block_257():
    global CHECKS
    for n in range(0, 5):
        subs = all_subsets(n)
        complexes = []
        for mask in range(1 << len(subs)):
            Cset = frozenset(s for i, s in enumerate(subs) if mask >> i & 1)
            if is_complex(Cset, n):
                complexes.append(Cset)
        for m in range(0, 5):
            pure = [c for c in complexes if is_pure(c, m)]
            # source statement (a): C^[m] = P box P^[m+1]; cardinalities 2^C(n, m+1)
            lhs = len(pure)
            rhs = 2 ** comb(n, m + 1)
            # corrected statement: E . C^[m] = P box P^[m+1]
            corr = sum(comb(n, k) * pure_count(k, m) for k in range(n + 1))
            check(corr == rhs, f"E.C^[{m}] vs P box P^[{m+1}] at n={n}")
            check(lhs == pure_count(n, m), f"inclusion-exclusion count C^[{m}][{n}]")
            # fix C^[m][sigma] = sum over sigma-invariant W of (-1)^{c(sigma|W)} 2^{P_m(sigma off W)}
            for sigma in permutations(range(n)):
                fx = sum(1 for c in pure if frozenset(frozenset(sigma[x] for x in S) for S in c) == c)
                tot = 0
                for mask in range(1 << n):
                    W = {i for i in range(n) if mask >> i & 1}
                    if {sigma[i] for i in W} != W:
                        continue
                    cW = cycles_of_action(sorted(W), lambda x: sigma[x])
                    rest = [i for i in range(n) if i not in W]
                    pts = [frozenset(c) for c in combinations(rest, m + 1)]
                    tot += (-1) ** cW * 2 ** cycles_of_action(pts, lambda S: frozenset(sigma[x] for x in S))
                check(fx == tot, f"fix C^[{m}][sigma] by the virtual factor E^-1, n={n}")
            if (n, m) == (1, 0):
                control(lhs == rhs, "Ex. 2.57 a literal at n=1, m=0 (1 vs 2)")
            # explicit map Psi: family S of (m+1)-subsets -> (V = union, downclose(S) on V, U \ V)
            fams = [frozenset(f) for k in range(comb(n, m + 1) + 1)
                    for f in combinations([frozenset(c) for c in combinations(range(n), m + 1)], k)]
            images = set()
            for f in fams:
                V = frozenset().union(*f) if f else frozenset()
                cx = downclose(f)
                # cx is a pure m-complex on V
                check(all(frozenset([u]) in cx for u in V) and is_pure(cx, m)
                      and frozenset().union(*cx) == V if cx else V == frozenset(),
                      "Psi lands in pure m-complexes on V")
                check(maximal(cx) == set(f), "inverse: maximal simplices recover the family")
                images.add((V, cx))
                for g in gens(n):
                    fg = frozenset(frozenset(g[x] for x in S) for S in f)
                    Vg = frozenset(g[x] for x in V)
                    cg = frozenset(frozenset(g[x] for x in S) for S in cx)
                    check(downclose(fg) == cg and (frozenset().union(*fg) if fg else frozenset()) == Vg,
                          "Psi natural")
            check(len(images) == len(fams) == corr, "Psi bijective onto E.C^[m]")
    # (b) fix C^[m][sigma] is not a power of two: identity on 4 points, m = 1
    v = pure_count(4, 1)
    check(v == 41, "graphs without isolated vertices on 4 points = 41")
    control(v & (v - 1) == 0, "fix C^[1][id_4] a power of two")


def pure_count(n, m):
    return sum((-1) ** i * comb(n, i) * 2 ** comb(n - i, m + 1) for i in range(n + 1))


# -------- Ex. 2.57 b: c(P^[k][sigma]) as a bounded-degree polynomial in sigma_1, sigma_2, ...
@lru_cache(maxsize=None)
def support_orbit_counts(k, lens):
    """N(lens): number of <sigma>-orbits of k-subsets meeting every cycle of a permutation
    whose cycles have the given lengths (and nothing else)."""
    n = sum(lens)
    p, start = [], 0
    for ln in lens:
        p += [start + (i + 1) % ln for i in range(ln)]
        start += ln
    p = tuple(p)
    blocks, start = [], 0
    for ln in lens:
        blocks.append(set(range(start, start + ln)))
        start += ln
    pts = [frozenset(c) for c in combinations(range(n), k)
           if all(set(c) & B for B in blocks)]
    return cycles_of_action(pts, lambda S: frozenset(p[x] for x in S))


def multisets_of_lengths(r, maxlen):
    def rec(r, lo):
        if r == 0:
            yield ()
            return
        for ln in range(lo, maxlen + 1):
            for rest in rec(r - 1, ln):
                yield (ln,) + rest
    return rec(r, 1)


def P_poly(k, ct, maxlen):
    """sum_{r<=k} sum_{multisets of r cycle lengths} N * prod_l C(sigma_l, mult_l)."""
    tot = 0
    for r in range(0, k + 1):
        for ms in multisets_of_lengths(r, maxlen):
            if sum(ms) < k:
                continue
            mult = {}
            for ln in ms:
                mult[ln] = mult.get(ln, 0) + 1
            coef = 1
            for ln, c in mult.items():
                coef *= comb(ct.get(ln, 0), c)
            if coef:
                tot += support_orbit_counts(k, ms) * coef
    return tot


def P1_closed(ct):
    tot = sum((ln // 2) * c for ln, c in ct.items())
    tot += sum(a * comb(c, 2) for a, c in ct.items())
    ls = sorted(ct)
    for i, a in enumerate(ls):
        for b in ls[i + 1:]:
            tot += gcd(a, b) * ct[a] * ct[b]
    return tot


def block_257b():
    for n in range(0, 8):
        for sigma in permutations(range(n)):
            ct = cycle_type(sigma)
            for k in range(1, 5):
                pts = [frozenset(c) for c in combinations(range(n), k)]
                direct = cycles_of_action(pts, lambda S: frozenset(sigma[x] for x in S))
                check(direct == P_poly(k, ct, n), f"P_{k-1} polynomial at n={n}")
                if k == 2:
                    check(direct == P1_closed(ct), "closed P_1")
            if n == 4 and sigma == tuple(range(4)):
                control(P1_closed(ct) == ct.get(1, 0) * (ct.get(1, 0) - 1), "P_1 without its factor 1/2 on C(sigma_1, 2)")
    # rational coefficients: on identities P_1 = C(sigma_1, 2), whose sigma_1^2 coefficient is 1/2
    check(all(P1_closed({1: s}) == s * (s - 1) // 2 for s in range(0, 9)), "P_1 on identities")


# =========================================================== Ex. 2.58, 2.59
RANGES = {"L": 4, "E": 4, "C": 4, "P": 3, "G": 3, "XE2": 3}


def block_258_259():
    for name, mmax in RANGES.items():
        for m in range(0, mmax + 1):
            for n in range(0, 5 if m <= 3 else 4):
                rep, words = structured_words(name, m, n)
                wset = {wkey(w) for w in words}
                for sigma in permutations(range(n)):
                    act = word_action(rep, sigma)
                    # transport lands in F<m>[V]
                    fixed = 0
                    for w in words:
                        im = act(w)
                        check(wkey(im) in wset, "transport closed")
                        fixed += wkey(im) == wkey(w)
                    ys = [fixcount(power(sigma, k)) for k in range(1, m + 1)] or [0]
                    z = cycle_index_eval(name, m, ys)
                    check(fixed == z, f"Ex. 2.58 a {name}<{m}> on {n} points")
                    if name == "C" and m == 2 and n == 2 and sigma == (1, 0):
                        control(fixed == cycle_index_eval(name, m, [fixcount(sigma)] * m),
                                "Ex. 2.58 a with every argument fix sigma")
                    # Ex. 2.59 b: cycles of F<m>[sigma]
                    cyc = cycles_of_action(sorted(words, key=wkey), lambda w: act(w))
                    om = order(sigma)
                    f = lambda k: fixcount(power(sigma, k))
                    tot = Fraction(0)
                    for d in range(1, om + 1):
                        if om % d == 0:
                            tot += totient(om // d) * cycle_index_eval(name, m, [f(d * j) for j in range(1, m + 1)] or [0])
                    check(cyc == tot / om, f"Ex. 2.59 b {name}<{m}> on {n} points")
                    if name == "L":
                        ct = cycle_type(sigma)
                        s = Fraction(0)
                        for ls in product(sorted(ct), repeat=m):
                            pr, l, c = 1, 1, 1
                            for x in ls:
                                pr *= x
                                c *= ct[x]
                                l = l * x // gcd(l, x)
                            s += Fraction(pr * c, l)
                        check(cyc == s, "Ex. 2.59 a")
                # Ex. 2.58 b: series, labelled count and type count
                labelled = len(words)
                check(labelled == cycle_index_eval(name, m, [n] * max(m, 1)), "|F<m>[n]| = Z_{F_m}(n,n,...)")
                check(labelled == sum(comb(n, k) * v_k(name, m, k) for k in range(m + 1)),
                      "|F<m>[n]| = sum C(n,k) types(F x E_+^k)_m")
                types = cycles_of_action_types(rep, words, n)
                check(types == sum(t_k(name, m, k) for k in range(min(n, m) + 1)),
                      "types F<m> on n = sum_{k<=n} types(F x E_k(E_+))_m")
    # L<m> = (E^.)^{x m}: the map phi -> class of (identity order, phi o order^-1)
    for m in range(0, 4):
        for n in range(0, 4):
            rep, words = structured_words("L", m, n)
            ident = tuple(range(m))
            mp = {}
            for phi in product(range(n), repeat=m):
                w = rep(ident, phi)
                mp[phi] = wkey(w)
                for g in gens(n):
                    check(wkey(rep(ident, tuple(g[x] for x in phi))) == wkey(word_action(rep, g)(w)),
                          "L<m> = (E^.)^xm natural")
            check(len(set(mp.values())) == n ** m == len(words), "L<m> = (E^.)^xm bijective")


def totient(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)


def types_of(structs, act, m):
    """Number of S_m-orbits on a finite S_m-set."""
    seen, c = set(), 0
    perms = list(permutations(range(m)))
    for s in structs:
        k = skey(s)
        if k in seen:
            continue
        c += 1
        for b in perms:
            seen.add(skey(act(b, s)))
    return c


def v_k(name, m, k):
    """types of F x E_+^k in degree m (E_+^k: surjections [m] -> [k])."""
    structs, act = SPECIES[name]
    surj = [f for f in product(range(k), repeat=m) if set(f) == set(range(k))]
    pairs = [(s, f) for s in structs(m) for f in surj]
    return types_of(pairs, lambda b, sf: (act(b, sf[0]), tuple(sf[1][inverse(b)[i]] for i in range(m))), m)


def set_partitions(m, k):
    out = set()
    for f in product(range(k), repeat=m):
        if set(f) == set(range(k)):
            out.add(frozenset(frozenset(i for i in range(m) if f[i] == j) for j in range(k)))
    return list(out)


def t_k(name, m, k):
    """types of F x E_k(E_+) in degree m."""
    structs, act = SPECIES[name]
    pairs = [(s, p) for s in structs(m) for p in set_partitions(m, k)]
    return types_of(pairs, lambda b, sp: (act(b, sp[0]), frozenset(frozenset(b[x] for x in B) for B in sp[1])), m)


def cycles_of_action_types(rep, words, n):
    """Unlabelled F<m>-structures on n points: S_n-orbits on F<m>[n]."""
    seen, c = set(), 0
    perms = list(permutations(range(n)))
    for w in words:
        if wkey(w) in seen:
            continue
        c += 1
        for g in perms:
            seen.add(wkey(word_action(rep, g)(w)))
    return c


if __name__ == "__main__":
    block_257()
    print("after Ex. 2.57 a:", CHECKS, "checks,", FAILS, "failures")
    block_257b()
    print("after Ex. 2.57 b:", CHECKS, "checks,", FAILS, "failures")
    block_258_259()
    print("total:", CHECKS, "checks,", FAILS, "failures")
    raise SystemExit(1 if FAILS else 0)
