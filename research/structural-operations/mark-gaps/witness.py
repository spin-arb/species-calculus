#!/usr/bin/env python3
"""Witness for library/laws/mark-gaps.md.

For every subgroup class K of S_n (n <= 6) compute the least m_K > 0 such
that m_K * delta_[K] is the mark vector of a virtual S_n-set, in two
independent ways:
  (a) exact rational inversion of the table of marks;
  (b) the congruence formula m_K = lcm_L |W(L)| / gcd(|W(L)|, c_K(L)),
      computed from normalisers and cosets only.
Also: the congruences on every transitive S_n-set, explicit pairs G, H with
marks differing by 2 at S_n only (marks checked by acting on the actual
coset sets), and three controls that must be detected.
Pure Python, no dependencies.
"""
import itertools
import sys
from fractions import Fraction
from math import gcd

N_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6

checks = 0
failures = 0


def check(name, ok, detail=""):
    global checks, failures
    checks += 1
    if not ok:
        failures += 1
        print("FAIL", name, detail)


def lcm(a, b):
    return a * b // gcd(a, b)


def comp(p, q):  # (p o q)(i) = p(q(i))
    return tuple(p[i] for i in q)


def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def closure(gens, n):
    e = tuple(range(n))
    elems = {e}
    frontier = [e]
    gens = [g for g in gens if g != e]
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = comp(g, x)
                if y not in elems:
                    elems.add(y)
                    new.append(y)
        frontier = new
    return frozenset(elems)


def coset_order(g, J):
    """least e >= 1 with g^e in J (the order of gJ in N(J)/J)."""
    x, e = g, 1
    while x not in J:
        x, e = comp(g, x), e + 1
    return e


def conj_set(g, H):
    gi = inv(g)
    return frozenset(comp(comp(g, h), gi) for h in H)


def is_subgroup(H, n):
    return all(comp(a, b) in H for a in H for b in H) and tuple(range(n)) in H


class Sym:
    def __init__(self, n):
        self.n = n
        self.elems = list(itertools.permutations(range(n)))
        self.order = len(self.elems)
        self.enumerate_classes()

    def enumerate_classes(self):
        n = self.n
        trivial = frozenset([tuple(range(n))])
        self.class_of = {}  # every subgroup -> class index
        self.reps = []      # representatives (frozensets)
        self.gens = []      # a generating list for each rep
        self.add_class(trivial, [])
        i = 0
        while i < len(self.reps):  # join each representative with every element
            H, hg = self.reps[i], self.gens[i]
            for g in self.elems:
                if g in H:
                    continue
                J = closure(hg + [g], n)
                if J not in self.class_of:
                    self.add_class(J, hg + [g])
            i += 1
        # order classes by subgroup order (marks triangular)
        idx = sorted(range(len(self.reps)), key=lambda k: (len(self.reps[k]), k))
        remap = {old: new for new, old in enumerate(idx)}
        self.reps = [self.reps[k] for k in idx]
        self.gens = [self.gens[k] for k in idx]
        self.class_of = {H: remap[c] for H, c in self.class_of.items()}

    def add_class(self, H, gens):
        c = len(self.reps)
        self.reps.append(H)
        self.gens.append(gens)
        for g in self.elems:
            self.class_of.setdefault(conj_set(g, H), c)

    def mark(self, K, L):
        """phi_K(S_n/L) = #{gL : g^-1 K g <= L}, from generators of K."""
        kg = self.gens[K]
        Lset = self.reps[L]
        cnt = 0
        for g in self.elems:
            gi = inv(g)
            if all(comp(comp(gi, k), g) in Lset for k in kg):
                cnt += 1
        assert cnt % len(Lset) == 0
        return cnt // len(Lset)

    def normaliser(self, L):
        Lset, lg = self.reps[L], self.gens[L]
        return [g for g in self.elems
                if all(comp(comp(g, h), inv(g)) in Lset for h in lg)]


def describe(S, L):
    H = S.reps[L]
    n = S.n
    # orbits
    seen, orbs = set(), []
    for i in range(n):
        if i in seen:
            continue
        orb = {h[i] for h in H}
        seen |= orb
        orbs.append(len(orb))
    cyclic = any(coset_order(g, frozenset([tuple(range(n))])) == len(H) for g in H)
    return "|L|=%d%s orbits=%s" % (len(H), " cyclic" if cyclic else "",
                                   sorted(orbs, reverse=True))


def run(n):
    S = Sym(n)
    C = len(S.reps)
    total = len(S.class_of)
    print("n=%d: %d subgroup classes, %d subgroups" % (n, C, total))
    # sanity: every enumerated subgroup is a subgroup (n <= 5 exhaustively)
    if n <= 5:
        for H in S.class_of:
            check("closed n=%d" % n, is_subgroup(H, n))
    # closed under conjugation
    for H in S.class_of:
        g = S.elems[-1]
        check("conj-closed", conj_set(g, H) in S.class_of)

    # table of marks M[L][K] = phi_K(S_n/L)
    M = [[S.mark(K, L) for K in range(C)] for L in range(C)]
    for L in range(C):
        for K in range(C):
            if len(S.reps[K]) > len(S.reps[L]):
                check("triangular", M[L][K] == 0)
        check("diag = |W(L)|", M[L][L] == len(S.normaliser(L)) // len(S.reps[L]))

    # (a) m_K from the inverse of the mark table: solve a.M = e_K
    def solve(target):  # a with sum_L a_L M[L][K] = target[K], triangular
        a = [Fraction(0)] * C
        for K in reversed(range(C)):
            s = Fraction(target[K]) - sum(a[L] * M[L][K] for L in range(K + 1, C))
            a[K] = s / M[K][K]
        return a

    m_table = []
    for K in range(C):
        a = solve([1 if j == K else 0 for j in range(C)])
        m = 1
        for x in a:
            m = lcm(m, x.denominator)
        m_table.append(m)
        # m*e_K realisable, m/p not, for each prime p | m
        am = [x * m for x in a]
        check("integral", all(x.denominator == 1 for x in am))
        for p in range(2, m + 1):
            if m % p == 0 and all(p % q for q in range(2, p)):
                check("minimal", any((x * (m // p)).denominator != 1 for x in a))

    # (b) the congruence formula from normalisers and cosets
    W = [0] * C
    coset_classes = []  # for each L: list over cosets gL in N(L)/L of class of <g,L>
    for L in range(C):
        Lset, lg = S.reps[L], S.gens[L]
        Nl = S.normaliser(L)
        W[L] = len(Nl) // len(Lset)
        seen, cls = set(), []
        for g in Nl:
            if g in seen:
                continue
            coset = frozenset(comp(g, h) for h in Lset)
            seen |= coset
            cls.append(S.class_of[closure(lg + [g], n)])
        check("|W(L)| cosets", len(cls) == W[L])
        coset_classes.append(cls)
    formula, variant_all_normal, variant_weyl = [], [], []
    for K in range(C):
        m = 1
        for L in range(C):
            c = coset_classes[L].count(K)
            m = lcm(m, W[L] // gcd(W[L], c))
        formula.append(m)
        # control (i): every normal L of (a conjugate of) K counts with c := 1
        m1 = 1
        Kset = S.reps[K]
        for L in range(C):
            # is some conjugate of L normal in K?
            for g in S.elems:
                Lc = conj_set(g, S.reps[L])
                if Lc <= Kset and all(conj_set(k, Lc) == Lc for k in S.gens[K]):
                    m1 = lcm(m1, W[L])
                    break
        variant_all_normal.append(m1)
        variant_weyl.append(W[K])
    for K in range(C):
        check("formula = inverse", formula[K] == m_table[K],
              "n=%d K=%s inv=%d formula=%d" % (n, describe(S, K), m_table[K], formula[K]))
        check("W(K) | m_K", m_table[K] % W[K] == 0)
        # Gluck-type upper bound, proved in the record: m_K | |N(K)|
        check("m_K | |N(K)|", (W[K] * len(S.reps[K])) % m_table[K] == 0)

    # (c) the reduced formula m_K = |W(K)| * t_K,
    # t_K = lcm over normal L of K with K/L cyclic of order k of
    #       k / gcd(k, phi(k) * s_K(L)),
    # s_K(L) = number of G-conjugates of L normal in K with cyclic quotient.
    def euler_phi(k):
        return sum(1 for j in range(1, k + 1) if gcd(j, k) == 1)

    all_subs = list(S.class_of.items())
    for K in range(C):
        Kset, kg = S.reps[K], S.gens[K]
        cyc_normal = []  # (L, class of L, k)
        for J, cJ in all_subs:
            if not J <= Kset or len(Kset) % len(J):
                continue
            if not all(conj_set(k, J) == J for k in kg):
                continue
            k = len(Kset) // len(J)
            if any(coset_order(g, J) == k for g in Kset):
                cyc_normal.append((J, cJ, k))
        t = 1
        expo = 1
        for J, cJ, k in cyc_normal:
            s_ = sum(1 for J2, c2, k2 in cyc_normal if c2 == cJ)
            t = lcm(t, k // gcd(k, euler_phi(k) * s_))
            expo = lcm(expo, k)
        check("reduced formula", m_table[K] == W[K] * t,
              "n=%d K=%s m=%d W=%d t=%d" % (n, describe(S, K), m_table[K], W[K], t))
        check("m_K | |W(K)| exp(K^ab)", (W[K] * expo) % m_table[K] == 0)
        primes_t = {p for p in range(2, t + 1) if t % p == 0 and all(p % q for q in range(2, p))}
        primes_ab = {p for p in range(2, expo + 1) if expo % p == 0 and all(p % q for q in range(2, p))}
        check("primes of t_K = primes of |K^ab|", primes_t == primes_ab)

    # perfect K: m_K = |W(K)| (proved); report the converse as observed
    perfect = []
    for K in range(C):
        Kl = list(S.reps[K])
        comms = {comp(comp(a, b), comp(inv(a), inv(b))) for a in Kl for b in Kl}
        perfect.append(closure(list(comms), n) == S.reps[K])
        if perfect[K]:
            check("perfect => m_K = |W(K)|", m_table[K] == W[K])
    print("  perfect classes: %d; classes with m_K = |W(K)|: %d" % (
        sum(perfect), sum(1 for K in range(C) if m_table[K] == W[K])))
    check("m_K = |W(K)| only for perfect K",
          all(perfect[K] for K in range(C) if m_table[K] == W[K]))

    # congruences on every transitive S_n-set (and so on all of B(S_n))
    for U in range(C):
        for L in range(C):
            s = sum(M[U][k] for k in coset_classes[L])
            check("congruence", s % W[L] == 0)

    top = C - 1
    assert len(S.reps[top]) == S.order
    res = {"n": n, "classes": C, "subgroups": total, "m": m_table, "W": W,
           "top": m_table[top], "S": S, "M": M, "solve": solve,
           "ctrl_all_normal": variant_all_normal != m_table,
           "ctrl_weyl": variant_weyl != m_table}
    return res


_cosets = {}


def coset_list(S, L):
    if (S.n, L) in _cosets:
        return _cosets[(S.n, L)]
    Lset = S.reps[L]
    seen, cos = set(), []
    for g in S.elems:
        if g in seen:
            continue
        c = frozenset(comp(g, h) for h in Lset)
        seen |= c
        cos.append(c)
    _cosets[(S.n, L)] = cos
    return cos


def direct_marks(S, combo):
    """marks of sum_L combo[L] * S_n/L, by acting on the actual cosets."""
    marks = []
    for K in range(len(S.reps)):
        kg = S.gens[K]
        tot = 0
        for L, mult in combo.items():
            for c in coset_list(S, L):
                if all(frozenset(comp(k, x) for x in c) == c for k in kg):
                    tot += mult
        marks.append(tot)
    return marks


results = []
for n in range(0, N_MAX + 1):
    r = run(n)
    results.append(r)
    S = r["S"]
    C = r["classes"]
    top = C - 1
    expect = 1 if n <= 1 else 2
    check("m_{S_n}", r["top"] == expect, "n=%d m=%d" % (n, r["top"]))
    if n >= 2:
        a = r["solve"]([2 if j == top else 0 for j in range(C)])
        G = {L: int(x) for L, x in enumerate(a) if x > 0}
        H = {L: int(-x) for L, x in enumerate(a) if x < 0}
        mg, mh = direct_marks(S, G), direct_marks(S, H)
        diff = [x - y for x, y in zip(mg, mh)]
        check("pair marks", diff == [0] * (C - 1) + [2], "n=%d %s" % (n, diff))
        check("pair sizes equal", mg[0] == mh[0])
        print("  K=S_%d: m=2; G = %s" % (n, " + ".join(
            "%d*[%s]" % (v, describe(S, L)) for L, v in G.items())))
        print("          H = %s ; |G[n]| = |H[n]| = %d" % (" + ".join(
            "%d*[%s]" % (v, describe(S, L)) for L, v in H.items()), mg[0]))
    if n >= 2:
        check("control (ii) Weyl-only detected", r["ctrl_weyl"])
        # §4: delta_{A_n} + delta_{S_n} is a mark vector iff n = 2 or n >= 5
        An = [K for K in range(C) if 2 * len(S.reps[K]) == S.order]
        assert len(An) == 1
        v = [1 if j in (An[0], top) else 0 for j in range(C)]
        ok = all(x.denominator == 1 for x in r["solve"](v))
        check("delta_An + delta_Sn", ok == (n == 2 or n >= 5), "n=%d ok=%s" % (n, ok))
        print("  delta_[A_n] + delta_[S_n] is a mark vector: %s" % ok)
    if n >= 3:
        # control (iii): a ghost vector violating the A_n congruence
        bad = [0] * (C - 1) + [1]
        a = r["solve"](bad)
        check("control (iii) delta_{S_n} not realisable",
              any(x.denominator != 1 for x in a))
    # report
    eqW = sum(1 for K in range(C) if r["m"][K] == r["W"][K])
    print("  m_K = |W(K)| for %d of %d classes; max m_K/|W(K)| = %d" % (
        eqW, C, max(r["m"][K] // r["W"][K] for K in range(C))))
    for K in range(C):
        if r["m"][K] != r["W"][K]:
            print("    %s: |W(K)| = %d, m_K = %d" % (describe(S, K), r["W"][K], r["m"][K]))

check("control (i) all-normal variant detected somewhere",
      any(r["ctrl_all_normal"] for r in results))
print("checks: %d, failures: %d" % (checks, failures))
sys.exit(1 if failures else 0)
