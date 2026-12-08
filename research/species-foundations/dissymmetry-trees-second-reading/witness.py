#!/usr/bin/env python3
"""Second-reading witness for library/laws/dissymmetry-trees.md.

Written without reading research/species-foundations/dissymmetry-trees/witness.py.
Sections (see log.md, frozen rule):
  A  centre bijection Phi : A + A^-> -> A^o + A^- , bijective and natural on
     the generators (1 2), (1 2 ... n) of S_n, every labelled tree n <= 8
  B  unlabelled tree counts n <= 12: canonical enumeration vs Otter's formula
  C  R-enriched trees, labelled: brute force over all labelled trees n <= 8
     vs n![x^n] (x R(b) + b^2/2 - b^2), b = x R'(b); and the three cutting
     isomorphisms counted separately, n <= 7
  D  R-enriched trees, unlabelled: Burnside over Aut(t) for every free tree
     n <= 9 vs the type series of X R(B) + E2(B) - B^2 from cycle indices
  M  mutations, each of which must be detected
Run:  python3 -I witness.py      (standard library only)
"""
import itertools
import sys
from fractions import Fraction
from math import factorial, gcd

CHECKS = 0
FAILS = 0


def check(cond, msg):
    global CHECKS, FAILS
    CHECKS += 1
    if not cond:
        FAILS += 1
        print("FAIL:", msg, flush=True)


# ---------------------------------------------------------------- trees
def prufer_trees(n):
    """All labelled trees on {0..n-1} as frozensets of 2-element frozensets."""
    if n == 1:
        yield frozenset()
        return
    if n == 2:
        yield frozenset([frozenset((0, 1))])
        return
    for seq in itertools.product(range(n), repeat=n - 2):
        deg = [1] * n
        for a in seq:
            deg[a] += 1
        edges = []
        for a in seq:
            leaf = min(i for i in range(n) if deg[i] == 1)
            edges.append(frozenset((leaf, a)))
            deg[leaf] -= 1
            deg[a] -= 1
        u, w = [i for i in range(n) if deg[i] == 1]
        edges.append(frozenset((u, w)))
        yield frozenset(edges)


def adjacency(n, edges):
    adj = {v: set() for v in range(n)}
    for e in edges:
        u, w = tuple(e)
        adj[u].add(w)
        adj[w].add(u)
    return adj


def centre(n, adj, bug=False):
    """('v', c) or ('e', frozenset(e0)) by repeated leaf stripping."""
    alive = set(range(n))
    deg = {v: len(adj[v]) for v in alive}
    while len(alive) > 2:
        leaves = [v for v in alive if deg[v] <= 1]
        for v in leaves:
            alive.discard(v)
            for w in adj[v]:
                if w in alive:
                    deg[w] -= 1
    if len(alive) == 1:
        return ("v", next(iter(alive)))
    if bug:  # mutation: a bicentral tree treated as centred at a vertex
        return ("v", min(alive))
    return ("e", frozenset(alive))


def distances(n, adj, cen):
    src = [cen[1]] if cen[0] == "v" else list(cen[1])
    d = {s: 0 for s in src}
    frontier = list(src)
    while frontier:
        nxt = []
        for u in frontier:
            for w in adj[u]:
                if w not in d:
                    d[w] = d[u] + 1
                    nxt.append(w)
        frontier = nxt
    return d


def phi_map(n, edges, bug=False):
    """Phi on every element ('T',) or ('arc', u, w) of t; images ('v', x) or ('e', edge)."""
    adj = adjacency(n, edges)
    cen = centre(n, adj, bug)
    d = distances(n, adj, cen)
    out = {("T",): cen}
    for e in edges:
        a, b = tuple(e)
        for u, w in ((a, b), (b, a)):
            if cen[0] == "e" and e == cen[1]:
                out[("arc", u, w)] = ("v", u)
            elif d[w] < d[u]:
                out[("arc", u, w)] = ("v", u)
            else:
                out[("arc", u, w)] = ("e", e)
    return out


def phi_inv(n, edges, tgt):
    adj = adjacency(n, edges)
    cen = centre(n, adj)
    if tgt == cen:
        return ("T",)
    d = distances(n, adj, cen)
    if tgt[0] == "v":
        x = tgt[1]
        if cen[0] == "e" and x in cen[1]:
            (y,) = cen[1] - {x}
            return ("arc", x, y)
        (y,) = [w for w in adj[x] if d[w] < d[x]]
        return ("arc", x, y)
    u, w = tuple(tgt[1])
    if d[u] > d[w]:
        u, w = w, u
    return ("arc", u, w)


def relabel_tree(edges, s):
    return frozenset(frozenset(s[x] for x in e) for e in edges)


def relabel_elt(elt, s):
    if elt[0] == "T":
        return elt
    if elt[0] == "arc":
        return ("arc", s[elt[1]], s[elt[2]])
    if elt[0] == "v":
        return ("v", s[elt[1]])
    return ("e", frozenset(s[x] for x in elt[1]))


def section_A(nmax=8, bug=False):
    bad = 0
    for n in range(1, nmax + 1):
        gens = []
        if n >= 2:
            gens.append({i: (1 - i if i < 2 else i) for i in range(n)})
            gens.append({i: (i + 1) % n for i in range(n)})
        trees = 0
        for edges in prufer_trees(n):
            trees += 1
            pm = phi_map(n, edges, bug)
            srcs = list(pm)
            imgs = [pm[x] for x in srcs]
            targets = {("v", v) for v in range(n)} | {("e", e) for e in edges}
            ok = len(set(imgs)) == len(imgs) and set(imgs) == targets
            if not bug:
                ok = ok and all(phi_inv(n, edges, y) == x for x, y in zip(srcs, imgs))
            for s in gens:
                pm2 = phi_map(n, relabel_tree(edges, s), bug)
                if any(pm2[relabel_elt(x, s)] != relabel_elt(y, s) for x, y in zip(srcs, imgs)):
                    ok = False
            if not ok:
                bad += 1
            if not bug:
                check(ok, f"A: Phi fails on tree {sorted(map(sorted, edges))}")
        if not bug:
            check(trees == (n ** (n - 2) if n >= 2 else 1), f"A: Cayley count n={n}")
            print(f"A n={n}: {trees} labelled trees, Phi bijective, inverse checked, "
                  f"commutes with (1 2) and (1 2 ... n)")
    return bad


# ------------------------------------------------- unlabelled enumeration
def rooted_forms(N):
    """forms[n] = sorted list of canonical strings of rooted trees with n vertices."""
    forms = {1: ["()"]}
    for n in range(2, N + 1):
        out = set()
        # multisets of children: choose sizes as a partition of n-1
        def rec(rem, maxkey, acc):
            if rem == 0:
                out.add("(" + "".join(sorted(acc)) + ")")
                return
            for size in range(min(rem, maxkey[0]), 0, -1):
                lst = forms[size]
                for i, f in enumerate(lst):
                    if (size, i) > maxkey:
                        continue
                    rec(rem - size, (size, i), acc + [f])
        rec(n - 1, (n, 0), [])
        forms[n] = sorted(out)
    return forms


def parse(form):
    """Canonical string -> (n, adjacency)."""
    adj = {}
    stack = []
    nxt = 0
    for ch in form:
        if ch == "(":
            v = nxt
            nxt += 1
            adj[v] = set()
            if stack:
                adj[v].add(stack[-1])
                adj[stack[-1]].add(v)
            stack.append(v)
        else:
            stack.pop()
    return nxt, adj


def canon_rooted(adj, root, parent=None):
    return "(" + "".join(sorted(canon_rooted(adj, w, root) for w in adj[root] if w != parent)) + ")"


def canon_free(n, adj):
    cen = centre(n, adj)
    if cen[0] == "v":
        return canon_rooted(adj, cen[1])
    u, w = tuple(cen[1])
    return "|".join(sorted((canon_rooted(adj, u, w), canon_rooted(adj, w, u))))


def otter(N):
    r = [0, 1] + [0] * (N - 1)
    for n in range(1, N):  # r_{n+1} from Euler transform
        s = 0
        for k in range(1, n + 1):
            dk = sum(d * r[d] for d in range(1, k + 1) if k % d == 0)
            s += dk * r[n - k + 1]
        r[n + 1] = s // n
    sq = [sum(r[i] * r[m - i] for i in range(m + 1)) for m in range(N + 1)]
    r2 = [r[m // 2] if m % 2 == 0 else 0 for m in range(N + 1)]
    a = [r[m] - Fraction(sq[m] - r2[m], 2) for m in range(N + 1)]
    return r, a


def section_B(N=12):
    forms = rooted_forms(N)
    r, a = otter(N)
    free = {}
    for n in range(1, N + 1):
        check(len(forms[n]) == r[n], f"B: rooted count n={n}")
        seen = set()
        for f in forms[n]:
            m, adj = parse(f)
            assert m == n
            seen.add(canon_free(n, adj))
        free[n] = sorted(seen)
        check(len(seen) == a[n], f"B: free count n={n}: enum {len(seen)} vs Otter {a[n]}")
    print("B rooted:", [len(forms[n]) for n in range(1, N + 1)], flush=True)
    print("B free  :", [len(free[n]) for n in range(1, N + 1)], "(enumeration = Otter's formula)", flush=True)
    return forms, free


# --------------------------------------------- polynomials in t, series in x
def padd(p, q, c=1):
    out = dict(p)
    for e, v in q.items():
        out[e] = out.get(e, 0) + c * v
        if out[e] == 0:
            del out[e]
    return out


def pmul(p, q):
    out = {}
    for e1, v1 in p.items():
        for e2, v2 in q.items():
            out[e1 + e2] = out.get(e1 + e2, 0) + v1 * v2
    return {e: v for e, v in out.items() if v != 0}


def pscale(p, c):
    return {e: v * c for e, v in p.items() if v * c != 0}


def pstr(p):
    return " + ".join(f"{v}t^{e}" for e, v in sorted(p.items())) or "0"


ONE = {0: Fraction(1)}


def szero(N):
    return [{} for _ in range(N + 1)]


def sadd(a, b, c=1):
    return [padd(x, y, c) for x, y in zip(a, b)]


def smul(a, b):
    N = len(a) - 1
    out = szero(N)
    for i in range(N + 1):
        if not a[i]:
            continue
        for j in range(N + 1 - i):
            if b[j]:
                out[i + j] = padd(out[i + j], pmul(a[i], b[j]))
    return out


def spow(a, k):
    N = len(a) - 1
    out = szero(N)
    out[0] = dict(ONE)
    for _ in range(k):
        out = smul(out, a)
    return out


def sshift(a):  # x * a
    return [{}] + a[:-1]


def splethk(a, k):  # x -> x^k, t -> t^k
    N = len(a) - 1
    out = szero(N)
    for i in range(N + 1):
        if i * k <= N and a[i]:
            out[i * k] = {e * k: v for e, v in a[i].items()}
    return out


# ------------------------------------------------- enrichment species R
def partitions(k, maxp=None):
    if maxp is None:
        maxp = k
    if k == 0:
        yield ()
        return
    for p in range(min(k, maxp), 0, -1):
        for rest in partitions(k - p, p):
            yield (p,) + rest


def zlam(lam):
    z = 1
    for part in set(lam):
        m = lam.count(part)
        z *= part ** m * factorial(m)
    return z


def phi_euler(d):
    return sum(1 for i in range(1, d + 1) if gcd(i, d) == 1)


class Species:
    """An enrichment species R with explicit structures on a finite set,
    a weight per structure (polynomial in t), and its cycle index as terms
    (coef_poly, partition)."""

    def __init__(self, name, kmax, structures, weight, zterms):
        self.name = name
        self.kmax = kmax
        self.structures = structures   # structures(tuple_of_points) -> list
        self.weight = weight           # weight(k) -> poly (all structures on k points)
        self.zterms = zterms           # zterms(k) -> list of (poly, partition)

    def count(self, k):  # weighted labelled count of R[k]
        return pscale(self.weight(k), len(self.structures(tuple(range(k)))))


def E_le(m):
    return Species(f"E<={m}", m,
                   lambda pts: [frozenset(pts)] if len(pts) <= m else [],
                   lambda k: dict(ONE),
                   lambda k: [({0: Fraction(1, zlam(l))}, l) for l in partitions(k)] if k <= m else [])


def leaf_weighted_E():
    return Species("E_t (leaves weighted t)", 99,
                   lambda pts: [frozenset(pts)],
                   lambda k: {1: Fraction(1)} if k == 1 else dict(ONE),
                   lambda k: [({1 if k == 1 else 0: Fraction(1, zlam(l))}, l) for l in partitions(k)])


def cyc_structures(pts):
    if len(pts) == 0:
        return [()]  # 1 + C: the empty set carries one structure
    if len(pts) == 1:
        return [pts]
    first = pts[0]
    return [(first,) + p for p in itertools.permutations(pts[1:])]


def C_species():
    def zt(k):
        if k == 0:
            return [({0: Fraction(1)}, ())]
        return [({0: Fraction(phi_euler(d), k)}, (d,) * (k // d)) for d in range(1, k + 1) if k % d == 0]
    return Species("1+C (plane trees)", 99, cyc_structures, lambda k: dict(ONE), zt)


def L_species():
    return Species("L", 99, lambda pts: list(itertools.permutations(pts)), lambda k: dict(ONE),
                   lambda k: [({0: Fraction(1)}, (1,) * k)])


def canon_cyc(s):
    if len(s) == 0:
        return s
    i = s.index(min(s))
    return s[i:] + s[:i]


def act(R, s, perm):
    """Transport of an R-structure s along perm (dict)."""
    if isinstance(s, frozenset):
        return frozenset(perm[x] for x in s)
    t = tuple(perm[x] for x in s)
    return canon_cyc(t) if R.name.startswith("1+C") else t


# ------------------------------------------------------ formula side
def labelled_formula(R, N, derivative_bug=False):
    """EGF coefficients (polys) of x R(b), b^2/2, b^2 and a = xR(b) + b^2/2 - b^2."""
    def egf_of(rcoef):  # list of polys r_k/k!
        return rcoef

    rk = [pscale(R.count(k), Fraction(1, factorial(k))) for k in range(N + 2)]
    rprime = [pscale(R.count(k + 1), Fraction(1, factorial(k))) for k in range(N + 1)]
    if derivative_bug:
        rprime = rk[: N + 1]
    b = szero(N)
    for _ in range(N + 1):
        new = szero(N)
        pw = szero(N)
        pw[0] = dict(ONE)
        for k in range(N + 1):
            new = sadd(new, [pmul(rprime[k], c) for c in pw])
            pw = smul(pw, b)
        b = sshift(new)
    rb = szero(N)
    pw = szero(N)
    pw[0] = dict(ONE)
    for k in range(N + 1):
        rb = sadd(rb, [pmul(rk[k], c) for c in pw])
        pw = smul(pw, b)
    xrb = sshift(rb)
    b2 = smul(b, b)
    e2b = [pscale(c, Fraction(1, 2)) for c in b2]
    a = sadd(sadd(xrb, e2b), b2, -1)
    nf = lambda s: [pscale(s[n], factorial(n)) for n in range(N + 1)]
    return nf(xrb), nf(e2b), nf(b2), nf(a)


def eval_z(terms, P):
    """Sum coef * prod P[part] (P[k] = series substituted for p_k)."""
    N = len(P[1]) - 1
    out = szero(N)
    for coef, lam in terms:
        s = szero(N)
        s[0] = dict(coef)
        for part in lam:
            s = smul(s, P[part])
        out = sadd(out, s)
    return out


def dp1(terms):
    out = []
    for coef, lam in terms:
        m = lam.count(1)
        if m:
            lam2 = list(lam)
            lam2.remove(1)
            out.append((pscale(coef, m), tuple(lam2)))
    return out


def unlabelled_formula(R, N, e2_bug=False, derivative_bug=False):
    Z = []
    for k in range(N + 1):
        Z += R.zterms(k)
    Zp = Z if derivative_bug else dp1(Z)
    B = szero(N)
    for _ in range(N + 1):
        P = [None] + [splethk(B, k) for k in range(1, N + 1)]
        B = sshift(eval_z(Zp, P))
    P = [None] + [splethk(B, k) for k in range(1, N + 1)]
    xrb = sshift(eval_z(Z, P))
    b2 = smul(B, B)
    e2b = [pscale(c, Fraction(1, 2)) for c in b2]
    if not e2_bug:
        e2b = sadd(e2b, [pscale(c, Fraction(1, 2)) for c in splethk(B, 2)])
    return sadd(sadd(xrb, e2b), b2, -1)


# ------------------------------------------------------ section C
def degree_profiles(N):
    """prof[n][sorted degree sequence] = number of labelled trees on n vertices with it."""
    prof = {}
    for n in range(1, N + 1):
        c = {}
        for edges in prufer_trees(n):
            adj = adjacency(n, edges)
            key = tuple(sorted(len(adj[v]) for v in range(n)))
            c[key] = c.get(key, 0) + 1
        prof[n] = c
    return prof


def section_C(Rs, N=8, Ncut=7):
    prof = degree_profiles(N)
    for R in Rs:
        xrb, e2b, b2, a = labelled_formula(R, N)
        got = []
        for n in range(1, N + 1):
            tot = {}
            for degs, mult in prof[n].items():
                w = dict(ONE)
                for d in degs:
                    w = pmul(w, R.count(d))
                tot = padd(tot, pscale(w, mult))
            got.append(tot)
            check(tot == a[n], f"C {R.name} n={n}: brute {pstr(tot)} vs formula {pstr(a[n])}")
            if n <= Ncut:
                check(pscale(tot, n) == xrb[n], f"C {R.name} A^o = X R(B) n={n}")
                check(pscale(tot, n - 1) == e2b[n], f"C {R.name} A^- = E2(B) n={n}")
                check(pscale(tot, 2 * (n - 1)) == b2[n], f"C {R.name} A^-> = B^2 n={n}")
        print(f"C {R.name}: labelled", [pstr(g) for g in got], flush=True)


# ------------------------------------------------------ section D
def automorphisms(n, adj):
    deg = [len(adj[v]) for v in range(n)]
    out = []

    def rec(v, img, used):
        if v == n:
            out.append(dict(img))
            return
        for w in range(n):
            if w in used or deg[w] != deg[v]:
                continue
            if all((img[u] in adj[w]) == (u in adj[v]) for u in range(v)):
                img[v] = w
                used.add(w)
                rec(v + 1, img, used)
                used.discard(w)
                del img[v]

    rec(0, {}, set())
    return out


FIXCACHE = {}


def cycle_type(pts, perm):
    seen, out = set(), []
    for p in pts:
        if p in seen:
            continue
        m, q = 0, p
        while q not in seen:
            seen.add(q)
            q = perm[q]
            m += 1
        out.append(m)
    return tuple(sorted(out))


def fix_count(R, pts, perm):
    """Number of R-structures on pts fixed by perm, counted by applying perm to
    every structure; cached per cycle type, since transport makes the count a
    class function (conjugate permutations fix equally many structures)."""
    key = (R.name, cycle_type(pts, perm))
    if key not in FIXCACHE:
        k = len(pts)
        lam = key[1]
        canon, i = {}, 0  # a permutation of range(k) with cycle type lam
        for m in lam:
            for j in range(m):
                canon[i + j] = i + (j + 1) % m
            i += m
        FIXCACHE[key] = sum(1 for s in R.structures(tuple(range(k))) if act(R, s, canon) == s)
    return FIXCACHE[key]


def fixed_weighted(R, n, adj, g):
    w = dict(ONE)
    seen = set()
    for v in range(n):
        if v in seen:
            continue
        cyc = [v]
        x = g[v]
        while x != v:
            cyc.append(x)
            x = g[x]
        seen.update(cyc)
        m = len(cyc)
        gm = {}
        for u in adj[v]:
            y = u
            for _ in range(m):
                y = g[y]
            gm[u] = y
        pts = tuple(sorted(adj[v]))
        fix = fix_count(R, pts, gm)
        wv = R.weight(len(pts))
        wcyc = dict(ONE)
        for _ in range(m):
            wcyc = pmul(wcyc, wv)
        w = pmul(w, pscale(wcyc, fix))
    return w


def burnside_types(R, free, N, identity_only=False):
    out = [{} for _ in range(N + 1)]
    for n in range(1, N + 1):
        tot = {}
        for f in free[n]:
            parts = f.split("|")
            if len(parts) == 1:
                m, adj = parse(parts[0])
            else:  # bicentral: join the two halves by an edge between their roots
                m1, a1 = parse(parts[0])
                m2, a2 = parse(parts[1])
                adj = {v: set(s) for v, s in a1.items()}
                for v, s in a2.items():
                    adj[v + m1] = {x + m1 for x in s}
                adj[0].add(m1)
                adj[m1].add(0)
                m = m1 + m2
            assert m == n
            auts = automorphisms(n, adj)
            if identity_only:
                auts = [g for g in auts if all(g[v] == v for v in g)]
                size = len(automorphisms(n, adj))
            else:
                size = len(auts)
            s = {}
            for g in auts:
                s = padd(s, fixed_weighted(R, n, adj, g))
            tot = padd(tot, pscale(s, Fraction(1, size)))
        out[n] = tot
    return out


def section_D(Rs, free, N=9):
    for R in Rs:
        form = unlabelled_formula(R, N)
        bur = burnside_types(R, free, N)
        for n in range(1, N + 1):
            check(bur[n] == form[n], f"D {R.name} n={n}: Burnside {pstr(bur[n])} vs formula {pstr(form[n])}")
        print(f"D {R.name}: unlabelled", [pstr(bur[n]) for n in range(1, N + 1)], flush=True)
        far = unlabelled_formula(R, 12)
        print(f"  formula continued to n=12:", [pstr(far[n]) for n in range(1, 13)], flush=True)


# ------------------------------------------------------ mutations
def mutations(free):
    print("M mutations (each must be detected):", flush=True)
    det = section_A(5, bug=True) > 0
    check(det, "M1 bicentral centre bug not detected")
    print("  M1 bicentral tree centred at a vertex:", "detected" if det else "MISSED", flush=True)
    E = leaf_weighted_E()
    good = unlabelled_formula(E, 8)
    bad = unlabelled_formula(E, 8, e2_bug=True)
    det = good != bad
    check(det, "M2 E2(B) -> B^2/2 not detected")
    print("  M2 E2(B) replaced by B^2/2 (unlabelled):", "detected" if det else "MISSED", flush=True)
    C = C_species()
    a = labelled_formula(C, 7)[3]
    a_bad = labelled_formula(C, 7, derivative_bug=True)[3]
    det = a != a_bad
    check(det, "M3 R' -> R not detected")
    print("  M3 R' replaced by R in B (labelled, R = C):", "detected" if det else "MISSED", flush=True)
    bur = burnside_types(C, free, 8, identity_only=True)
    det = bur != burnside_types(C, free, 8)
    check(det, "M4 identity-only Burnside not detected")
    print("  M4 Burnside over the identity only:", "detected" if det else "MISSED", flush=True)


def main():
    import time
    t0 = time.time()
    section_A(8)
    print(f"  [{time.time() - t0:.0f} s]", flush=True)
    forms, free = section_B(12)
    Rs_lab = [E_le(99), E_le(3), E_le(4), C_species(), L_species(), leaf_weighted_E()]
    Rs_lab[0].name = "E (Otter)"
    section_C(Rs_lab, 8, 7)
    Rs_unl = [E_le(99), E_le(3), E_le(4), C_species(), L_species(), leaf_weighted_E()]
    Rs_unl[0].name = "E (Otter)"
    section_D(Rs_unl, free, 9)
    print(f"  [{time.time() - t0:.0f} s]", flush=True)
    mutations(free)
    print(f"{CHECKS} checks, {FAILS} failures", flush=True)
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
