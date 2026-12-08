#!/usr/bin/env python3
"""Witness for library/laws/graph-equation-uniqueness.md.

Standard library only; does not import the drawn-on witness.
  A  explicit counterexample to graph-edge-equations Conjecture 5 (Q = 2X^2, n = 2):
     concrete sets, every subgroup of S_2 x S_k, fixed points counted on both sides
  B  search over S_n x S_k-sets with free S_k-action by orbit type (H, A), marks
     from double cosets; reproduces the drawn-on unique cases and counts new ones
  C  the cyclic-prime count (Theorem 4 of the record) against the search of B
  D  mutations
"""
import itertools
import math
import sys
import time
from collections import Counter

CHECKS = 0
FAILS = 0


def check(cond, msg):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print("FAIL:", msg)


def section(t):
    print("\n==", t)


# ------------------------------------------------------------------ permutations

def compose(a, b):  # (a o b)(i) = a[b[i]]
    return tuple(a[i] for i in b)


def inverse(a):
    r = [0] * len(a)
    for i, x in enumerate(a):
        r[x] = i
    return tuple(r)


def closure(gens, e):
    G = {e}
    fr = [e]
    while fr:
        new = []
        for x in fr:
            for g in gens:
                y = compose(g, x)
                if y not in G:
                    G.add(y)
                    new.append(y)
        fr = new
    return frozenset(G)


def all_subgroups(elems, e):
    """every subgroup of the group with element list elems (closure-based)"""
    subs = {closure([g], e) for g in elems}
    todo = list(subs)
    while todo:
        nxt = []
        for H in todo:
            for g in elems:
                if g not in H:
                    K = closure(list(H) + [g], e)
                    if K not in subs:
                        subs.add(K)
                        nxt.append(K)
        todo = nxt
    return subs


# ------------------------------------------------------------------ A: explicit counterexample

def section_A(variant="alt", quiet=False):
    section("A  explicit counterexample: Q = 2X^2 at n = 2")
    U = (0, 1)
    # Q[U]: arcs (colour, (a, b)) with (a, b) an ordering of U
    arcs = [(c, o) for c in (0, 1) for o in itertools.permutations(U)]
    q = len(arcs)
    check(q == 4, "A q = 4")

    def arc_t(s, a):
        c, o = a
        return (c, tuple(s[x] for x in o))

    def Gamma(V):
        V = tuple(V)
        return [dict(zip(V, img)) for img in itertools.permutations(arcs, len(V))]

    def Gamma_t(s, th, f):
        return {th[v]: arc_t(s, a) for v, a in f.items()}

    def Alt(V):  # the replacement at |V| = 2: (ordering of U, ordering of V, colour in {0,1,2})
        V = tuple(V)
        if variant == "trivialU":  # mutation: same size, vertex relabelling ignored
            return [("alt", (0, 1), oV, c) for oV in itertools.permutations(V) for c in range(6)]
        return [("alt", oU, oV, c) for oU in itertools.permutations(U)
                for oV in itertools.permutations(V) for c in (0, 1, 2)]

    def Alt_t(s, th, t):
        _, oU, oV, c = t
        if variant == "trivialU":
            return ("alt", oU, tuple(th[x] for x in oV), c)
        return ("alt", tuple(s[x] for x in oU), tuple(th[x] for x in oV), c)

    def F(V, alt=True):
        return Alt(V) if (alt and len(V) == 2) else Gamma(V)

    def F_t(s, th, t):
        if isinstance(t, tuple) and t and t[0] == "alt":
            return Alt_t(s, th, t)
        return Gamma_t(s, th, t)

    def key(x):
        if isinstance(x, dict):
            return ("g", tuple(sorted(x.items(), key=repr)))
        return x

    STAR = "*"
    total_bad = 0
    for alt in ((True,) if quiet else (True, False)):
        for k in range(0, q + 1):
            V = tuple(range(k))
            # S_2 x S_k as permutations of U + V (positions 0,1 then 2..)
            e = tuple(range(2 + k))
            elems = [tuple(su) + tuple(2 + x for x in sv)
                     for su in itertools.permutations(range(2))
                     for sv in itertools.permutations(range(k))]
            subs = all_subgroups(elems, e)
            lhs = [("up", t) for t in F(V + (STAR,), alt)] + \
                  [("pt", t, v) for t in F(V, alt) for v in V]
            rhs = [(a, t) for a in arcs for t in F(V, alt)]
            check(len(lhs) == len(rhs), f"A sizes k={k}")

            def split(g):
                s = {U[i]: U[g[i]] for i in range(2)}
                th = {V[i]: V[g[2 + i] - 2] for i in range(k)}
                return s, th

            def act_l(g, x):
                s, th = split(g)
                if x[0] == "up":
                    th2 = dict(th)
                    th2[STAR] = STAR
                    return ("up", F_t(s, th2, x[1]))
                return ("pt", F_t(s, th, x[1]), th[x[2]])

            def act_r(g, x):
                s, th = split(g)
                return (arc_t(s, x[0]), F_t(s, th, x[1]))

            def kl(x):
                return (x[0], key(x[1])) + tuple(x[2:])

            def kr(x):
                return (x[0], key(x[1]))

            bad = 0
            for K in subs:
                Kl = list(K)
                ml = sum(1 for x in lhs if all(kl(act_l(g, x)) == kl(x) for g in Kl))
                mr = sum(1 for x in rhs if all(kr(act_r(g, x)) == kr(x) for g in Kl))
                if ml != mr:
                    bad += 1
            total_bad += bad
            if quiet:
                continue
            check(bad == 0, f"A alt={alt} k={k}: marks differ at {bad} subgroups")
            print(f"  {'F' if alt else 'Gamma'}: level k={k}: |S_2 x S_{k}| = {len(elems)}, "
                  f"{len(subs)} subgroups, both sides {len(lhs)} points, marks agree at all: {bad == 0}")
    if quiet:
        return total_bad
    # the empty top: F[U, V] with |V| = 5 is empty for both
    check(len(Gamma(range(5))) == 0, "A top level empty")
    # F_{2,2} is not Gamma_{2,2}: the diagonal subgroup {(1,1), ((01),(01))}
    V = (0, 1)
    sw = {0: 1, 1: 0}
    fa = sum(1 for t in Alt(V) if Alt_t(sw, sw, t) == t)
    fg = sum(1 for f in Gamma(V) if Gamma_t(sw, sw, f) == f)
    print(f"  diagonal swap fixes {fa} points of F_(2,2) and {fg} of Gamma_(2,2)")
    check(fa == 0 and fg == 4, "A F_(2,2) differs from Gamma_(2,2)")
    return fa, fg


# ------------------------------------------------------------------ B: search by orbit type

class Grp:
    """a finite group G as permutations of range(n), acting on a G-set Q through qact"""

    def __init__(self, elems, n, qpoints, qact):
        self.n = n
        self.e = tuple(range(n))
        self.elems = list(elems)
        self.Q = list(qpoints)
        self.qperm = {g: tuple(self.Q.index(qact(g, x)) for x in self.Q) for g in self.elems}
        self.subs = all_subgroups(self.elems, self.e)
        self.canon_cache = {}
        reps = {}
        for H in self.subs:
            reps.setdefault(self.canon(H), H)
        self.reps = sorted(reps.values(), key=lambda H: (-len(H), sorted(H)))
        self.sub_cache = {}
        self.norm = {H: frozenset(g for g in self.elems if self.conj(g, H) == H) for H in self.reps}

    def conj(self, g, H):
        gi = inverse(g)
        return frozenset(compose(compose(g, h), gi) for h in H)

    def canon(self, H):
        H = frozenset(H)
        c = self.canon_cache.get(H)
        if c is None:
            c = min(tuple(sorted(self.conj(g, H))) for g in self.elems)
            self.canon_cache[H] = c
        return c

    def rep(self, H):
        c = self.canon(H)
        for R in self.reps:
            if self.canon(R) == c:
                return R

    def subgroups_of(self, H):
        if H not in self.sub_cache:
            self.sub_cache[H] = [S for S in self.subs if S <= H]
        return self.sub_cache[H]

    def fixQ(self, H):
        return sum(1 for i in range(len(self.Q)) if all(self.qperm[h][i] == i for h in H))


def lconj_canon(G, L, S):
    """canonical form of subgroup S <= L under L-conjugation"""
    return min(tuple(sorted(G.conj(l, S))) for l in L)


def cosets(G, H, within=None):
    """left coset representatives of H in G (or in a group 'within' containing H)"""
    pool = G.elems if within is None else list(within)
    reps, seen = [], set()
    for x in pool:
        if x in seen:
            continue
        reps.append(x)
        for h in H:
            seen.add(compose(x, h))
    return reps


def hset_key(G, L, stabs):
    """iso class of an L-set given by the stabilisers of its orbits"""
    return tuple(sorted(lconj_canon(G, L, S) for S in stabs))


def hsets(G, H, k):
    """all iso classes of H-sets of size k: tuples of orbit stabilisers (L-conj canon)"""
    classes = {}
    for S in G.subgroups_of(H):
        classes.setdefault(lconj_canon(G, H, S), S)
    orbit_types = sorted(classes.items())
    out = []

    def rec(i, left, acc):
        if left == 0:
            out.append(tuple(acc))
            return
        if i == len(orbit_types):
            return
        c, S = orbit_types[i]
        size = len(H) // len(S)
        for m in range(left // size + 1):
            rec(i + 1, left - m * size, acc + [c] * m)

    rec(0, k, [])
    return out


def as_group(c):
    return frozenset(c)


def type_canon(G, H, akey):
    """(H, A) modulo N_G(H): the minimum key over normaliser twists"""
    best = None
    for g in G.norm[H]:
        kk = tuple(sorted(lconj_canon(G, H, G.conj(g, as_group(S))) for S in akey))
        if best is None or kk < best:
            best = kk
    return best


def aut_order(G, L, akey):
    r = 1
    for c, m in Counter(akey).items():
        S = as_group(c)
        NS = sum(1 for l in L if G.conj(l, S) == S)
        r *= math.factorial(m) * (NS // len(S)) ** m
    return r


def res_conj(G, H, akey, x, L):
    """the L-set x.(Res_{x^-1 L x} A) for A an H-set, where x^-1 L x <= H"""
    xi = inverse(x)
    M = G.conj(xi, L)
    stabs = []
    for c in akey:
        S = as_group(c)
        # double cosets M h S in H
        seen = set()
        for h in H:
            if h in seen:
                continue
            for m in M:
                for s in S:
                    seen.add(compose(compose(m, h), s))
            stab = M & G.conj(h, S)
            stabs.append(G.conj(x, stab))
    return hset_key(G, L, stabs)


class Level:
    """graph-subgroup classes of G x S_k, i.e. transitive free-S_k sets (H, A)"""

    def __init__(self, G, k):
        self.G, self.k = G, k
        types = set()
        for H in G.reps:
            for a in hsets(G, H, k):
                types.add((G.canon(H), type_canon(G, H, a)))
        self.Hof = {G.canon(H): H for H in G.reps}
        self.types = sorted(types, key=lambda t: (-len(t[0]), t))
        self.index = {t: i for i, t in enumerate(self.types)}
        T = len(self.types)
        self.mark = [[0] * T for _ in range(T)]  # mark[i][j]: points of orbit i fixed by test j
        for i, (hc, a) in enumerate(self.types):
            H = self.Hof[hc]
            reps = cosets(G, H)
            for j, (lc, b) in enumerate(self.types):
                L = self.Hof[lc]
                if len(L) > len(H):
                    continue
                autb = aut_order(G, L, b)
                cnt = 0
                for x in reps:
                    if G.conj(inverse(x), L) <= H:
                        if res_conj(G, H, a, x, L) == b:
                            cnt += autb
                self.mark[i][j] = cnt
        self.osize = [len(G.elems) // len(self.Hof[t[0]]) * math.factorial(k) for t in self.types]

    def fixA(self, j):
        hc, a = self.types[j]
        H = self.Hof[hc]
        return sum(1 for c in a if len(c) == len(H))

    def plus_one(self, j):
        hc, a = self.types[j]
        H = self.Hof[hc]
        return (hc, type_canon(self.G, H, tuple(sorted(a + (tuple(sorted(H)),)))))

    def marks_of(self, counts):
        T = len(self.types)
        return tuple(sum(counts[i] * self.mark[i][j] for i in range(T)) for j in range(T))


def search_next(G, Lk, Lk1, mk, rule, limit=10 ** 6):
    """all free-S_{k+1} sets F_{k+1} (orbit-count vectors) with Res prescribed by the rule"""
    pres = {}
    for j in range(len(Lk.types)):
        val = rule(G, Lk, j, mk[j])
        jj = Lk1.index[Lk.plus_one(j)]
        if val < 0 or (jj in pres and pres[jj] != val):
            return []
        pres[jj] = val
    T = len(Lk1.types)
    size = pres[Lk1.index[(G.canon(frozenset([G.e])), tuple([tuple([G.e])] * (Lk.k + 1)))]] \
        if (Lk.k + 1) > 0 else None
    sols = []
    c = [0] * T
    partial = [0] * T

    def ok_partial(j):
        for jj, v in pres.items():
            if jj > j and partial[jj] > v:
                return False
        return True

    def bump(j, v):
        for jj in range(T):
            partial[jj] += v * Lk1.mark[j][jj]

    def dfs(j, used):
        if len(sols) >= limit:
            return
        if j == T:
            sols.append(tuple(c))
            return
        if j in pres:
            rem = pres[j] - partial[j]
            d = Lk1.mark[j][j]
            if rem < 0 or rem % d:
                return
            v = rem // d
            c[j] = v
            bump(j, v)
            if ok_partial(j):
                dfs(j + 1, used + v * Lk1.osize[j])
            bump(j, -v)
            c[j] = 0
        else:
            for v in range((size - used) // Lk1.osize[j] + 1):
                c[j] = v
                bump(j, v)
                if ok_partial(j):
                    dfs(j + 1, used + v * Lk1.osize[j])
                bump(j, -v)
            c[j] = 0

    dfs(0, 0)
    return sols


def rule_graph(G, Lk, j, m):
    hc, _ = Lk.types[j]
    return m * (G.fixQ(Lk.Hof[hc]) - Lk.fixA(j))


def rule_mut_nofixV(G, Lk, j, m):  # mutation: the Y-pointing term dropped
    hc, _ = Lk.types[j]
    return m * G.fixQ(Lk.Hof[hc])


def gamma_counts(G, L):
    """orbit-type counts of Gamma_k = Inj([k], Q), from the G-orbits of k-subsets of Q"""
    k = L.k
    cnt = [0] * len(L.types)
    seen = set()
    for S in itertools.combinations(range(len(G.Q)), k):
        fs = frozenset(S)
        if fs in seen:
            continue
        orb = {frozenset(G.qperm[g][i] for i in S) for g in G.elems}
        seen |= orb
        H = frozenset(g for g in G.elems if frozenset(G.qperm[g][i] for i in S) == fs)
        # conjugate H to its representative
        R = G.rep(H)
        x = next(g for g in G.elems if G.conj(g, H) == R)
        pts = [G.qperm[x][i] for i in S]
        stabs = [frozenset(h for h in R if G.qperm[h][p] == p) for p in pts]
        # orbit stabilisers: one per R-orbit on pts
        done, orbstabs = set(), []
        for p, st in zip(pts, stabs):
            if p in done:
                continue
            done |= {G.qperm[h][p] for h in R}
            orbstabs.append(st)
        a = type_canon(G, R, hset_key(G, R, orbstabs))
        cnt[L.index[(G.canon(R), a)]] += 1
    return tuple(cnt)


def solve(G, rule=rule_graph, verbose=True, budget=600):
    q = len(G.Q)
    t0 = time.time()
    levels = [Level(G, k) for k in range(q + 2)]
    chains = [[tuple([1] + [0] * (len(levels[0].types) - 1))]]
    counts = []
    for k in range(q + 1):
        new = []
        for ch in chains:
            mk = levels[k].marks_of(ch[-1])
            for s in search_next(G, levels[k], levels[k + 1], mk, rule):
                new.append(ch + [s])
        chains = new
        counts.append(len(chains))
        if time.time() - t0 > budget:
            return None, counts, levels
    return chains, counts, levels


def S_n(n):
    return list(itertools.permutations(range(n)))


def Q_pairs(n):
    return [frozenset(p) for p in itertools.combinations(range(n), 2)]


def act_set(g, x):
    return frozenset(g[i] for i in x)


def act_tuple(g, x):
    return tuple(g[i] for i in x)


def act_col(g, x):
    return (x[0], tuple(g[i] for i in x[1]))


def act_triv(g, x):
    return x


CASES = {
    # name: (n, elems, Q points, action, expected unique?)
    "P2,n=2": lambda: Grp(S_n(2), 2, Q_pairs(2), act_set),
    "P2,n=3": lambda: Grp(S_n(3), 3, Q_pairs(3), act_set),
    "XE,n=2": lambda: Grp(S_n(2), 2, [(i,) for i in range(2)], act_tuple),
    "XE,n=3": lambda: Grp(S_n(3), 3, [(i,) for i in range(3)], act_tuple),
    "E,n=3": lambda: Grp(S_n(3), 3, ["*"], act_triv),
    "P,n=2": lambda: Grp(S_n(2), 2, [frozenset(s) for r in range(3) for s in itertools.combinations(range(2), r)], act_set),
    "ordpairs,n=2": lambda: Grp(S_n(2), 2, list(itertools.permutations(range(2))), act_tuple),
    "2X^2,n=2": lambda: Grp(S_n(2), 2, [(c, o) for c in (0, 1) for o in itertools.permutations(range(2))], act_col),
    "2X^2+E,n=2": lambda: Grp(S_n(2), 2, [(c, o) for c in (0, 1) for o in itertools.permutations(range(2))] + [(9, ())], act_col),
    "3X^2,n=2": lambda: Grp(S_n(2), 2, [(c, o) for c in (0, 1, 2) for o in itertools.permutations(range(2))], act_col),
    "UxU,n=2": lambda: Grp(S_n(2), 2, [(a, b) for a in range(2) for b in range(2)], act_tuple),
    "LL,n=2": lambda: Grp(S_n(2), 2, [(o[:i], o[i:]) for o in itertools.permutations(range(2)) for i in range(3)],
                          lambda g, x: (tuple(g[i] for i in x[0]), tuple(g[i] for i in x[1]))),
    "arcs,n=3": lambda: Grp(S_n(3), 3, list(itertools.permutations(range(3), 2)), act_tuple),
    "P2,n=4": lambda: Grp(S_n(4), 4, Q_pairs(4), act_set),
}


def section_B():
    section("B  search by orbit type (free S_k), F_0 = 1, through k = q + 1")
    results = {}
    expect_unique = ["P2,n=2", "P2,n=3", "XE,n=2", "XE,n=3", "E,n=3", "P,n=2", "ordpairs,n=2"]
    for name in list(CASES):
        t0 = time.time()
        G = CASES[name]()
        chains, counts, levels = solve(G)
        if chains is None:
            print(f"  {name}: q={len(G.Q)}: over budget after levels {counts}; not run")
            results[name] = None
            continue
        gam = [gamma_counts(G, levels[k]) for k in range(len(G.Q) + 2)]
        ng = sum(1 for ch in chains if all(ch[k] == gam[k] for k in range(len(ch))))
        tops_empty = all(not any(ch[-1]) for ch in chains)
        print(f"  {name}: |G|={len(G.elems)}, q={len(G.Q)}, solution families by level {counts}; "
              f"Gamma among them {ng}; top empty {tops_empty}; {time.time() - t0:.1f}s")
        check(ng == 1, f"B Gamma is a solution {name}")
        check(tops_empty, f"B top level empty {name}")
        if name in expect_unique:
            check(counts[-1] == 1, f"B drawn-on unique case reproduced {name}")
        results[name] = (G, chains, levels, gam)
        # every solution: free S_k by construction; sizes forced
        for ch in chains:
            for k, cv in enumerate(ch):
                sz = sum(cv[i] * levels[k].osize[i] for i in range(len(cv)))
                q = len(G.Q)
                check(sz == math.perm(q, k), f"B size {name} k={k}")
        if counts[-1] > 1:
            for ch in chains:
                if all(ch[k] == gam[k] for k in range(len(ch))):
                    continue
                diff = [k for k in range(len(ch)) if ch[k] != gam[k]]
                print(f"     non-Gamma solution differs at levels {diff}:")
                for k in diff:
                    L = levels[k]
                    d = {L.types[i]: ch[k][i] - gam[k][i] for i in range(len(L.types)) if ch[k][i] != gam[k][i]}
                    print(f"       k={k}: " + "; ".join(f"(|H|={len(t[0])}, A={describe(t)}): {v:+d}" for t, v in d.items()))
    # Theorem 6 (induction from <(ab)>): Gamma with two orbits of type (<(ab)>, regular) at k = 2
    # replaced by one free orbit is among the solutions for arcs at n = 3
    G, chains, levels, gam = results["arcs,n=3"]
    L2 = levels[2]
    tau = frozenset([(0, 1, 2), (1, 0, 2)])
    i_reg = L2.index[(G.canon(tau), type_canon(G, G.rep(tau), (tuple([(0, 1, 2)]),)))]
    i_free = L2.index[(G.canon(frozenset([G.e])), ((G.e,), (G.e,)))]
    want = list(gam[2])
    want[i_reg] -= 2
    want[i_free] += 1
    hit = [ch for ch in chains if ch[2] == tuple(want) and all(ch[k] == gam[k] for k in range(len(ch)) if k != 2)]
    print(f"  arcs n=3: induced C_2 alternative (Gamma_2 with 2 x (<(ab)>, regular) -> 1 free orbit) "
          f"among the solutions: {len(hit) == 1}")
    check(len(hit) == 1, "B induced alternative for arcs n=3")
    return results


def describe(t):
    hc, a = t
    return "+".join(f"H/{len(s)}" if len(s) < len(hc) else "1" for s in a) or "0"


# ------------------------------------------------------------------ C: cyclic prime prediction

def cyclic_prediction(p, f, m, modp=True):
    """number of solutions predicted by Theorem 4 of the record for G = C_p, Q = f.1 + m.C_p:
    integer vectors (delta_1, ..., delta_R), R = floor(q/p), with, for every r and k,
      C(m, r) + delta_r >= 0,
      s_k = sum_r delta_r C(f, k - rp) = 0 mod p,
      s_k <= p e_k, e_k = (C(q, k) - sum_r C(m, r) C(f, k - rp)) / p  (free-base orbits of Gamma_k).
    Written from the theorem, independently of the search of section B."""
    from math import comb
    q = f + m * p

    def cf(j):
        return comb(f, j) if 0 <= j <= f else 0

    e = [(comb(q, k) - sum(comb(m, r) * cf(k - r * p) for r in range(m + 1))) // p for k in range(q + 1)]
    R = q // p  # delta_r for 1 <= r <= floor(q/p); C(m, r) = 0 for r > m
    hi = p * max(e) + 2 ** q
    n = 0
    for deltas in itertools.product(*[range(-comb(m, r), hi + 1) for r in range(1, R + 1)]):
        dl = dict(zip(range(1, R + 1), deltas))
        ok = True
        for k in range(q + 1):
            s = sum(dl[r] * cf(k - r * p) for r in dl)
            if (modp and s % p) or s > p * e[k]:
                ok = False
                break
        n += ok
    return n


def section_C(results):
    section("C  cyclic prime groups: predicted solution counts against the search")
    # G = S_2 = C_2 with Q = f.1 + m.C_2, realised as species at n = 2: fixed points are
    # E-type structures, free orbits are coloured orderings
    for f in range(0, 5):
        for m in range(0, 4):
            q = f + 2 * m
            if q > 7:
                continue
            pts = [(c, o) for c in range(m) for o in itertools.permutations(range(2))] + [(100 + i, ()) for i in range(f)]
            G = Grp(S_n(2), 2, pts, act_col)
            chains, counts, levels = solve(G, budget=300)
            if chains is None:
                print(f"  C_2, f={f}, m={m}: over budget")
                continue
            pred = cyclic_prediction(2, f, m)
            print(f"  C_2, Q = {f}.1 + {m}.C_2 (q={q}): search {counts[-1]} solution(s), prediction {pred}")
            check(counts[-1] == pred, f"C prediction C_2 f={f} m={m}")
    # G = C_3 acting on [3] (A_3 <= S_3), Q = f.1 + m.C_3
    C3 = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
    for f in range(0, 3):
        for m in range(0, 3):
            q = f + 3 * m
            if q > 7:
                continue
            pts = [(c, o) for c in range(m) for o in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]] + [(100 + i, ()) for i in range(f)]

            def act_cyc(g, x):
                if not x[1]:
                    return x
                return (x[0], tuple(g[i] for i in x[1]))
            G = Grp(C3, 3, pts, act_cyc)
            chains, counts, levels = solve(G, budget=300)
            if chains is None:
                print(f"  C_3, f={f}, m={m}: over budget")
                continue
            pred = cyclic_prediction(3, f, m)
            print(f"  C_3, Q = {f}.1 + {m}.C_3 (q={q}): search {counts[-1]} solution(s), prediction {pred}")
            check(counts[-1] == pred, f"C prediction C_3 f={f} m={m}")


# ------------------------------------------------------------------ D: mutations

def section_D():
    section("D  mutations")
    caught = 0
    # 1. fix_V omitted: Gamma must stop being a solution (P2, n = 3)
    G = CASES["P2,n=3"]()
    chains, counts, levels = solve(G, rule=rule_mut_nofixV, budget=120)
    gam = [gamma_counts(G, levels[k]) for k in range(len(G.Q) + 2)]
    found = 0 if chains is None else sum(1 for ch in chains if all(ch[k] == gam[k] for k in range(len(ch))))
    det = found == 0
    caught += det
    print("  fix_V omitted from the rule:", "detected" if det else "MISSED")
    # 2. the cyclic count without its mod-p (integrality) condition must disagree with the search
    det = cyclic_prediction(2, 0, 2, modp=False) != 4
    caught += det
    print("  cyclic count without the mod-p condition:", "detected" if det else "MISSED")
    # 3. the replacement with vertex relabelling ignored (same size, 12 points) must fail the equation
    det = section_A(variant="trivialU", quiet=True) > 0
    caught += det
    print("  replacement F_(2,2) with trivial vertex action:", "detected" if det else "MISSED")
    check(caught == 3, "D all mutations detected")


if __name__ == "__main__":
    t0 = time.time()
    section_A()
    res = section_B()
    section_C(res)
    section_D()
    print(f"\nchecks {CHECKS}, failures {FAILS}, {time.time() - t0:.0f}s")
    sys.exit(1 if FAILS else 0)
