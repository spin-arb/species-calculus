#!/usr/bin/env python3
"""Finite witness for library/laws/derivative-exercises.md.

bll-2013 (SHA-256 8367784c...445b9) Prop. 2.25 (p. 44) and Exercises 2.30, 2.31,
2.33-2.36 (pp. 67-68). Every isomorphism is an explicit map, checked to land in an
independently enumerated target, to be injective and onto, and to commute with every
permutation of the labels. Series are checked by brute fixed-point counting in exact
rationals. Finite agreement is evidence, not proof.

Run from the repository root:  python3 research/structural-operations/derivative-exercises/witness.py
"""
from fractions import Fraction
from itertools import permutations, product
from math import factorial
from collections import Counter
import sys

CHECKS = 0
FAILS = []


def ok(cond, what):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(what)


# ---------------------------------------------------------------- structures
# Labels are ints; external points are the strings '*', '*1', '*2', '*3'.
# Tags are other strings and are never relabelled because they are never keys.

def relabel(s, f):
    if isinstance(s, tuple):
        return tuple(relabel(x, f) for x in s)
    if isinstance(s, frozenset):
        return frozenset(relabel(x, f) for x in s)
    return f.get(s, s)


def atoms(s, acc=None):
    if acc is None:
        acc = set()
    if isinstance(s, (tuple, frozenset)):
        for x in s:
            atoms(x, acc)
    elif isinstance(s, int) or (isinstance(s, str) and s.startswith('*')):
        acc.add(s)
    return acc


def splits(U):
    """All ordered pairs (U1, U2) with U1 + U2 = U."""
    U = tuple(U)
    for bits in product((0, 1), repeat=len(U)):
        yield (tuple(u for u, b in zip(U, bits) if not b),
               tuple(u for u, b in zip(U, bits) if b))


def set_partitions(U):
    U = tuple(U)
    if not U:
        yield []
        return
    first, rest = U[0], U[1:]
    for p in set_partitions(rest):
        yield [(first,)] + p
        for i in range(len(p)):
            yield p[:i] + [(first,) + p[i]] + p[i + 1:]


def ordered_partitions(U):
    for p in set_partitions(U):
        for perm in permutations(p):
            yield list(perm)


# ------------------------------------------------------------------ species
def X(U):
    return [U[0]] if len(U) == 1 else []


def E(U):
    return [frozenset(U)]


def Eplus(U):
    return [frozenset(U)] if U else []


def L(U):
    return [tuple(p) for p in permutations(U)]


def Lplus(U):
    return L(U) if U else []


def one(U):
    return [()] if not U else []


def cyc_from_list(items):
    """Canonical cycle: frozenset of successor pairs."""
    k = len(items)
    return frozenset((items[i], items[(i + 1) % k]) for i in range(k))


def C(U):
    if not U:
        return []
    U = tuple(U)
    return [cyc_from_list((U[0],) + p) for p in permutations(U[1:])]


def prod2(F, G):
    def H(U):
        return [('P', s, t) for U1, U2 in splits(U) for s in F(U1) for t in G(U2)]
    return H


def prodn(*Fs):
    def H(U):
        out = []

        def rec(i, rest, acc):
            if i == len(Fs) - 1:
                for s in Fs[i](rest):
                    out.append(('Pn',) + tuple(acc + [s]))
                return
            for U1, U2 in splits(rest):
                for s in Fs[i](U1):
                    rec(i + 1, U2, acc + [s])
        rec(0, tuple(U), [])
        return out
    return H


def ssum(*Fs):
    def H(U):
        return [('S%d' % i, s) for i, F in enumerate(Fs) for s in F(U)]
    return H


def E_of(G):
    def H(U):
        out = []
        for p in set_partitions(U):
            for choice in product(*[G(b) for b in p]):
                out.append(frozenset(choice))
        return out
    return H


def L_of(G):
    def H(U):
        if not U:
            return [()]
        out = []
        for p in ordered_partitions(U):
            for choice in product(*[G(b) for b in p]):
                out.append(tuple(choice))
        return out
    return H


def C_of(G):
    def H(U):
        if not U:
            return []
        out = []
        for p in set_partitions(U):
            first, rest = p[0], p[1:]
            for perm in permutations(rest):
                blocks = [first] + list(perm)
                for choice in product(*[G(b) for b in blocks]):
                    out.append(cyc_from_list(choice))
        return out
    return H


def A(U):
    """Rooted trees A = X.E(A): ('T', root, forest)."""
    out = []
    U = tuple(U)
    for i, r in enumerate(U):
        rest = U[:i] + U[i + 1:]
        for forest in E_of(A)(rest):
            out.append(('T', r, forest))
    return out


Forest = E_of(A)


def deriv(F, star='*'):
    return lambda U: F(tuple(U) + (star,))


def coloured(U):
    """L(2X): words whose letters carry colour 'c0' or 'c1'."""
    return [tuple(zip(p, cs)) for p in permutations(U)
            for cs in product(('c0', 'c1'), repeat=len(U))]


def trees(U):
    """Unrooted trees a: frozenset of 2-element frozensets (edges)."""
    U = tuple(U)
    n = len(U)
    if n == 0:
        return []
    if n == 1:
        return [frozenset()]
    out = []
    for seq in product(range(n), repeat=n - 2):  # Pruefer codes
        deg = [1] * n
        for s in seq:
            deg[s] += 1
        edges = []
        for s in seq:
            leaf = min(i for i in range(n) if deg[i] == 1)
            edges.append(frozenset((U[leaf], U[s])))
            deg[leaf] -= 1
            deg[s] -= 1
        u, v = [i for i in range(n) if deg[i] == 1]
        edges.append(frozenset((U[u], U[v])))
        out.append(frozenset(edges))
    return out


# --------------------------------------------------------- iso checker
def check_iso(name, phi, lhs, rhs, nmax, nat_max, inverse=None):
    for n in range(nmax + 1):
        U = tuple(range(1, n + 1))
        src = lhs(U)
        tgt = set(rhs(U))
        img = [phi(s) for s in src]
        ok(all(t in tgt for t in img), '%s lands n=%d' % (name, n))
        ok(len(set(img)) == len(src), '%s injective n=%d' % (name, n))
        ok(len(src) == len(tgt), '%s onto n=%d (%d vs %d)' % (name, n, len(src), len(tgt)))
        if inverse is not None:
            ok(all(inverse(phi(s)) == s for s in src), '%s psi.phi n=%d' % (name, n))
            ok(all(phi(inverse(t)) == t for t in tgt), '%s phi.psi n=%d' % (name, n))
        if n <= nat_max:
            for p in permutations(U):
                f = dict(zip(U, p))
                for s in src:
                    ok(phi(relabel(s, f)) == relabel(phi(s), f), '%s natural n=%d' % (name, n))
    return True


def rejects(name, phi, lhs, rhs, nmax, nat_max):
    """Negative control: the wrong map must fail somewhere."""
    global CHECKS
    before = len(FAILS)
    saved = CHECKS
    check_iso(name, phi, lhs, rhs, nmax, nat_max)
    caught = len(FAILS) > before
    del FAILS[before:]
    CHECKS = saved + 1
    if not caught:
        FAILS.append('negative control %s not rejected' % name)


# ------------------------------------------------ cycle index (Prop 2.25)
def cycle_type(perm_map, U):
    seen, ct = set(), []
    for u in U:
        if u in seen:
            continue
        k, v = 0, u
        while v not in seen:
            seen.add(v)
            v = perm_map[v]
            k += 1
        ct.append(k)
    return tuple(sorted(ct))


def Z_deg(F, n, extra=()):
    """Degree-n part of Z_F (or of Z_{F'} etc. when extra external points are given):
    dict cycle type -> Fraction."""
    U = tuple(range(1, n + 1))
    S = F(U + tuple(extra))
    Sset = S
    z = Counter()
    for p in permutations(U):
        f = dict(zip(U, p))
        fix = sum(1 for s in Sset if relabel(s, f) == s)
        if fix:
            z[cycle_type(f, U)] += Fraction(fix, factorial(n))
    return dict(z)


def d_x1(z):
    """d/dx1 of a homogeneous polynomial in cycle-type monomials."""
    out = Counter()
    for ct, c in z.items():
        m = ct.count(1)
        if m:
            lst = list(ct)
            lst.remove(1)
            out[tuple(lst)] += c * m
    return {k: v for k, v in out.items() if v}


def spec_type(z):
    """Coefficient of x^n after x_k -> x^k (the type series)."""
    return sum(z.values(), Fraction(0))


def spec_egf(z, n):
    """Coefficient of x^n/n! after x_1 -> x, x_k -> 0 (k >= 2)."""
    return z.get((1,) * n, Fraction(0)) * factorial(n)


def prop_2_25(name, F, nmax):
    for n in range(nmax + 1):
        zF1 = Z_deg(F, n + 1)
        zFp = Z_deg(F, n, extra=('*',))
        dz = d_x1(zF1)
        ok({k: v for k, v in zFp.items() if v} == dz, 'Prop 2.25 c %s n=%d' % (name, n))
        # a) egf: |F'[n]| = |F[n+1]|, i.e. coefficient matching d/dx
        ok(spec_egf(zFp, n) == spec_egf(zF1, n + 1), 'Prop 2.25 a %s n=%d' % (name, n))
        ok(spec_egf(zFp, n) == len(F(tuple(range(1, n + 2)))), 'Prop 2.25 a count %s n=%d' % (name, n))
        # b) type series of F' = (dZ_F/dx1)(x, x^2, ...)
        ok(spec_type(zFp) == spec_type(dz), 'Prop 2.25 b %s n=%d' % (name, n))


def type_count(F, n, extra=()):
    return spec_type(Z_deg(F, n, extra))


# ======================================================================
def main():
    # ---- Ex 2.30 a and Prop 2.25 a-c, b for C, E, L (and further species)
    for name, F, nmax in [('C', C, 5), ('E', E, 5), ('L', L, 5),
                          ('E2', lambda U: E(U) if len(U) == 2 else [], 4),
                          ('X^2', prod2(X, X), 4), ('A', A, 4),
                          ('Bal', L_of(Eplus), 4), ('Oct', C_of(Lplus), 4),
                          ('Par', E_of(Eplus), 5)]:
        prop_2_25(name, F, nmax)
    # Closed forms for Ex 2.30 a: Z_{C'} = Z_L, Z_{E'} = Z_E, Z_{L'} = Z_{L^2}.
    for n in range(6):
        ok(Z_deg(C, n, ('*',)) == Z_deg(L, n), 'Z_C\' = Z_L n=%d' % n)
        ok(Z_deg(E, n, ('*',)) == Z_deg(E, n), 'Z_E\' = Z_E n=%d' % n)
        ok(Z_deg(L, n, ('*',)) == Z_deg(prod2(L, L), n), 'Z_L\' = Z_L^2 n=%d' % n)
    # The type series is not differentiated: d/dx C~(x) != C'~(x) (C~ = x/(1-x)).
    for n in range(1, 6):
        # coefficient of x^n in d/dx C~ is (n+1)*[x^{n+1}]C~ = n+1; C'~ = L~ has 1.
        ok(type_count(C, n, ('*',)) == 1 and (n + 1) * type_count(C, n + 1) == n + 1,
           'type series of C\' is not d/dx of C~ n=%d' % n)

    # ---- Ex 2.31 a / 2.33: Bal' = Bal^2 . E
    Bal = L_of(Eplus)

    def bal_map(s):
        i = next(i for i, b in enumerate(s) if '*' in b)
        return ('P', ('P', s[:i], s[i + 1:]), s[i] - {'*'})

    def bal_inv(t):
        _, (_, left, right), b = t
        return left + (b | {'*'},) + right
    check_iso('Bal\'=Bal^2.E', bal_map, deriv(Bal), prod2(prod2(Bal, Bal), E), 5, 4, bal_inv)

    def bal_wrong(s):  # forgets which side: puts every earlier block on the right
        i = next(i for i, b in enumerate(s) if '*' in b)
        return ('P', ('P', (), s[:i] + s[i + 1:]), s[i] - {'*'})
    rejects('Bal wrong', bal_wrong, deriv(Bal), prod2(prod2(Bal, Bal), E), 4, 3)

    # ---- Ex 2.31 b / 2.33: Oct' = L . L(2X)
    Oct = C_of(Lplus)

    def succ_map(cyc):
        return {a: b for a, b in cyc}

    def oct_map(s):
        nxt = succ_map(s)
        T = next(t for t in nxt if '*' in t)
        i = T.index('*')
        word = [(x, 'c0') for x in T[i + 1:]]
        t = nxt[T]
        while t != T:
            word += [(t[0], 'c1')] + [(x, 'c0') for x in t[1:]]
            t = nxt[t]
        return ('P', T[:i], tuple(word))

    def oct_inv(p):
        _, before, word = p
        tent = [list(before) + ['*']]
        for x, c in word:
            if c == 'c1':
                tent.append([x])
            else:
                tent[-1].append(x)
        return cyc_from_list([tuple(t) for t in tent])
    check_iso('Oct\'=L.L(2X)', oct_map, deriv(Oct), prod2(L, coloured), 5, 4, oct_inv)

    def oct_wrong(p):  # drops the 'after' segment's colour discipline
        _, before, word = oct_map(p)
        return ('P', before, tuple((x, 'c1') for x, _ in word))
    rejects('Oct wrong', oct_wrong, deriv(Oct), prod2(L, coloured), 4, 3)

    # The chain-rule route of Ex 2.33: C'(L+) . (L+)' = L(L+) . L^2, and L . L(L+) = L(2X).
    def lLplus_map(p):  # L . L(L+) -> L(2X): colour 1 marks the first letter of a block
        _, head, blocks = p
        word = [(x, 'c0') for x in head]
        for b in blocks:
            word += [(b[0], 'c1')] + [(x, 'c0') for x in b[1:]]
        return tuple(word)
    check_iso('L.L(L+)=L(2X)', lLplus_map, prod2(L, L_of(Lplus)), coloured, 5, 4)

    # ---- Ex 2.34: rooted trees
    def path_to(t, star):
        """Return list of (tree node) from root down to the node labelled star."""
        _, r, forest = t
        if r == star:
            return [t]
        for c in forest:
            if star in atoms(c):
                return [t] + path_to(c, star)
        raise ValueError

    def side(node, child):
        _, r, forest = node
        return ('T', r, forest - {child})

    # a) A' = F . L(A)
    def Ap_map(t):
        path = path_to(t, '*')      # root ... '*'
        star_node = path[-1]
        lst = tuple(side(path[j], path[j + 1]) for j in range(len(path) - 2, -1, -1))
        return ('P', star_node[2], lst)

    def Ap_inv(p):
        _, forest, lst = p
        t = ('T', '*', forest)
        for node in lst:
            _, r, fo = node
            t = ('T', r, fo | {t})
        return t
    check_iso("A'=F.L(A)", Ap_map, deriv(A), prod2(Forest, L_of(A)), 5, 4, Ap_inv)

    # Reading the list root-first is a second natural isomorphism (record §4 a).
    def Ap_rev(t):
        _, f, lst = Ap_map(t)
        return ('P', f, lst[::-1])
    check_iso("A'=F.L(A) reversed", Ap_rev, deriv(A), prod2(Forest, L_of(A)), 5, 4)

    # (Reading the list root-first instead is another natural isomorphism: L(A) has the
    # reversal automorphism. The control is a genuine error: the hole's parent keeps
    # the branch through the hole, so labels are counted twice.)
    def Ap_wrong(t):
        path = path_to(t, '*')
        lst = tuple(path[j] if j == len(path) - 2 else side(path[j], path[j + 1])
                    for j in range(len(path) - 2, -1, -1))
        return ('P', path[-1][2], lst)
    rejects("A' wrong", Ap_wrong, deriv(A), prod2(Forest, L_of(A)), 4, 3)

    # lemma: a' = F (root the tree at '*')
    def root_at(edges, r, parent=None):
        kids = [next(iter(e - {r})) for e in edges if r in e]
        kids = [k for k in kids if k != parent]
        return ('T', r, frozenset(root_at(edges, k, r) for k in kids))

    def ap_map(edges):
        return root_at(edges, '*')[2]
    check_iso("a'=F", ap_map, deriv(trees), Forest, 5, 4)

    # b) a'' = F . A'   (a' = F, then F' = E(A)' = E(A) . A')
    def app_map(edges):
        forest = root_at(edges, '*1')[2]
        t = next(c for c in forest if '*2' in atoms(c))
        return ('P', forest - {t}, t)
    check_iso("a''=F.A'", app_map, deriv(deriv(trees, '*1'), '*2'),
              prod2(Forest, deriv(A, '*2')), 4, 4)

    # c) A'' = (A')^2 + (A')^2 . L(A)
    def App_map(t):
        p1 = path_to(t, '*1')
        star1 = p1[-1]
        if '*2' in atoms(star1):    # case (i): *2 a proper descendant of *1
            c = next(c for c in star1[2] if '*2' in atoms(c))
            top = replace_sub(t, star1, ('T', '*1', star1[2] - {c}))
            return ('S0', ('P', top, c))
        # case (ii): *2 in the side tree of an ancestor v_i of *1
        k = len(p1) - 1
        i = next(j for j in range(k - 1, -1, -1) if '*2' in atoms(side(p1[j], p1[j + 1])))
        a1 = p1[i + 1]
        a2 = side(p1[i], p1[i + 1])
        lst = tuple(side(p1[j], p1[j + 1]) for j in range(i - 1, -1, -1))
        return ('S1', ('P', ('P', a1, a2), lst))

    def App_inv(s):
        tag, p = s
        if tag == 'S0':
            _, top, c = p
            star1 = path_to(top, '*1')[-1]
            return replace_sub(top, star1, ('T', '*1', star1[2] | {c}))
        _, (_, a1, a2), lst = p
        t = ('T', a2[1], a2[2] | {a1})
        for node in lst:
            t = ('T', node[1], node[2] | {t})
        return t
    App_rhs = ssum(prod2(deriv(A, '*1'), deriv(A, '*2')),
                   prod2(prod2(deriv(A, '*1'), deriv(A, '*2')), L_of(A)))
    check_iso("A''=(A')^2+(A')^2L(A)", App_map, deriv(deriv(A, '*1'), '*2'), App_rhs, 4, 4, App_inv)

    def App_wrong(t):  # case (ii) split at the root ancestor instead of the meeting point
        tag, p = App_map(t)
        if tag == 'S0':
            return (tag, p)
        _, (_, a1, a2), lst = p
        if not lst:
            return (tag, p)
        return ('S1', ('P', ('P', a1, lst[-1]), lst[:-1] + (a2,)))
    rejects("A'' wrong", App_wrong, deriv(deriv(A, '*1'), '*2'), App_rhs, 4, 3)

    # ---- Ex 2.35 a: (E^2)^(k) = 2^k E^2 ; b: L^(k) = k! L^(k+1)
    Pw = prod2(E, E)
    for k in (1, 2, 3):
        stars = tuple('*%d' % j for j in range(1, k + 1))
        lhs = lambda U, stars=stars: Pw(tuple(U) + stars)

        def pw_map(s, stars=stars):
            _, S, T = s
            bits = ''.join('1' if st in S else '0' for st in stars)
            return ('b' + bits, ('P', S - set(stars), T - set(stars)))
        rhs = lambda U, k=k: [('b' + ''.join(bs), s) for bs in product('10', repeat=k) for s in Pw(U)]
        check_iso('(E^2)^(%d)' % k, pw_map, lhs, rhs, 4, 4)

        lhsL = lambda U, stars=stars: L(tuple(U) + stars)
        segs = prodn(*([L] * (k + 1)))

        def L_map(w, stars=stars):
            order = tuple(x for x in w if x in stars)
            parts, cur = [], []
            for x in w:
                if x in stars:
                    parts.append(tuple(cur))
                    cur = []
                else:
                    cur.append(x)
            parts.append(tuple(cur))
            return ('o' + ''.join(o[1:] for o in order), ('Pn',) + tuple(parts))
        rhsL = lambda U, stars=stars: [('o' + ''.join(o[1:] for o in perm), s)
                                       for perm in permutations(stars) for s in segs(U)]
        check_iso('L^(%d)' % k, L_map, lhsL, rhsL, 4, 4)
        ok(all(len(lhsL(tuple(range(n)))) == factorial(k) * len(segs(tuple(range(n))))
               for n in range(5)), 'L^(k) count k=%d' % k)

    # ---- Ex 2.36: (E(H).F)' = E(H).(F' + H'.F)
    Hs = [('C', C), ('E+', Eplus), ('L+', Lplus), ('A', A), ('X+X^2', ssum(X, prod2(X, X)))]
    Fs = [('L', L), ('E', E), ('C', C), ('1', one), ('X.L', prod2(X, L))]
    for hn, H in Hs:
        for fn, F in Fs:
            EH = E_of(H)
            lhs = deriv(prod2(EH, F))
            rhs = ssum(prod2(EH, deriv(F)), prod2(prod2(EH, deriv(H)), F))

            def m36(s):
                _, hs, f = s
                if '*' in atoms(f):
                    return ('S0', ('P', hs, f))
                h = next(h for h in hs if '*' in atoms(h))
                return ('S1', ('P', ('P', hs - {h}, h), f))

            def i36(t):
                tag, p = t
                if tag == 'S0':
                    return ('P',) + p[1:]
                _, (_, hs, h), f = p
                return ('P', hs | {h}, f)
            check_iso('Ex2.36 H=%s F=%s' % (hn, fn), m36, lhs, rhs, 4, 3, i36)

    print('checks: %d, failures: %d' % (CHECKS, len(FAILS)))
    for f in FAILS[:20]:
        print('FAIL', f)
    return 1 if FAILS else 0


def replace_sub(t, old, new):
    if t == old:
        return new
    _, r, forest = t
    return ('T', r, frozenset(replace_sub(c, old, new) for c in forest))


if __name__ == '__main__':
    sys.exit(main())
