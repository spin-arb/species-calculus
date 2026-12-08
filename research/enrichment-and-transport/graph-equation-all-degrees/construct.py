"""Hypotheses of Theorem 12 (graph-equation-uniqueness §9), checked degree by degree.

For each n, the construction picks an odd prime p with n = 0 or 1 (mod p), a permutation c
of [n] made of floor(n/p) disjoint p-cycles, and an asymmetric graph with k edges, p | k:
  case A (p | n):     T_n, a triangle abc with a pendant edge at a and a pendant path of
                      n - 4 edges at b; k = n;
  case B (n = 2^a):   S_n, the spider with legs of 1, 2 and n - 4 edges; k = n - 1, p | n - 1.
Checked here, independently of the proof: c has order p and fixes no 2-subset of [n]; the
graph has k edges, p | k, uses every vertex and has trivial automorphism group (exhaustive
backtracking search over vertex maps preserving adjacency); and the cycle-index difference
(p - 1) x1^(n mod p) xp^(n div p) yp^(k/p) of Corollary 13, recomputed by counting, over all
pairs (g, s) of a conjugate of the generator class, the fixed points of the virtual set
D = p (G x S_k)/K - (G x S_k)/1 from its marks (mark of (G x S_k)/K at K is |N(K)|/p).
Also a mutation: T_5 (n = 5) and S_6 must be found symmetric.  Standard library only.
"""
import sys
from math import factorial


def odd_prime_factors(m):
    out, d = [], 2
    while d * d <= m:
        while m % d == 0:
            if d % 2 and d not in out:
                out.append(d)
            m //= d
        d += 1
    if m > 1 and m % 2:
        out.append(m)
    return out


def triangle_tails(n):
    # a = 0, b = 1, c = 2, pendant at a: 3; path at b: 4 .. n-1
    E = [(0, 1), (1, 2), (0, 2), (0, 3)]
    prev = 1
    for v in range(4, n):
        E.append((prev, v))
        prev = v
    return E


def spider(n):
    # centre 0; leg 1: 1; leg 2: 2-3; leg 3: 4 .. n-1
    E = [(0, 1), (0, 2), (2, 3)]
    prev = 0
    for v in range(4, n):
        E.append((prev, v))
        prev = v
    return E


def automorphisms(n, E, limit=2):
    """count automorphisms (stop at `limit`) by backtracking over vertex images"""
    adj = [set() for _ in range(n)]
    for a, b in E:
        adj[a].add(b)
        adj[b].add(a)
    deg = [len(s) for s in adj]
    count = 0
    img = [-1] * n
    used = [False] * n

    def rec(v):
        nonlocal count
        if count >= limit:
            return
        if v == n:
            count += 1
            return
        for w in range(n):
            if used[w] or deg[w] != deg[v]:
                continue
            if all((img[u] in adj[w]) == (u in adj[v]) for u in range(v)):
                img[v] = w
                used[w] = True
                rec(v + 1)
                used[w] = False
                img[v] = -1

    rec(0)
    return count


def cyc_perm(n, p):
    """floor(n/p) disjoint p-cycles on 0 .. p*floor(n/p)-1, the rest fixed"""
    g = list(range(n))
    for b in range(n // p):
        for i in range(p):
            g[b * p + i] = b * p + (i + 1) % p
    return g


def order(g):
    n, h, k = len(g), list(g), 1
    while h != list(range(n)):
        h = [g[x] for x in h]
        k += 1
    return k


def fixed_edges(g):
    n = len(g)
    return [(a, b) for a in range(n) for b in range(a + 1, n) if {g[a], g[b]} == {a, b}]


def construction(n):
    ps = odd_prime_factors(n)
    if ps:
        p = ps[0]
        return "A", p, triangle_tails(n)
    ps = odd_prime_factors(n - 1)
    return "B", ps[0], spider(n)


def z_coefficient(n, k, p):
    """sum over pairs (g, s) of the class of the generator of (fixed points of D), / (n! k!).
    D has mark |N(K)| at every conjugate of K and 0 elsewhere (Proposition 11); a pair
    generates a conjugate of K iff g has cycle type p^(n div p) 1^(n mod p) and s has p^(k/p)."""
    def z(m, a, b):  # centraliser order of type p^a 1^b in S_m
        return (p ** a) * factorial(a) * factorial(b)
    zg, zs = z(n, n // p, n % p), z(k, k // p, 0)
    pairs = (factorial(n) // zg) * (factorial(k) // zs)
    NK = (p - 1) * zg * zs            # (x, y) with x c x^-1 = c^j and y r y^-1 = r^j, j = 1 .. p-1
    total = pairs * NK                # each pair fixes |N(K)| points of D
    num, den = total, factorial(n) * factorial(k)
    assert num % den == 0
    return num // den


def tails(n, i, j):
    """triangle abc, pendant path of i edges at a and of j edges at b (n = 3 + i + j)"""
    E = [(0, 1), (1, 2), (0, 2)]
    v = 3
    for root, L in ((0, i), (1, j)):
        prev = root
        for _ in range(L):
            E.append((prev, v))
            prev = v
            v += 1
    assert v == n
    return E


def spider3(n, a, b, c):
    E, v = [], 1
    for L in (a, b, c):
        prev = 0
        for _ in range(L):
            E.append((prev, v))
            prev = v
            v += 1
    assert v == n
    return E


def isomorphic(n, E1, E2):
    """exhaustive backtracking for an isomorphism E1 -> E2"""
    a1 = [set() for _ in range(n)]
    a2 = [set() for _ in range(n)]
    for x, y in E1:
        a1[x].add(y); a1[y].add(x)
    for x, y in E2:
        a2[x].add(y); a2[y].add(x)
    img, used = [-1] * n, [False] * n

    def rec(v):
        if v == n:
            return True
        for w in range(n):
            if not used[w] and len(a2[w]) == len(a1[v]) and all((img[u] in a2[w]) == (u in a1[v]) for u in range(v)):
                img[v], used[w] = w, True
                if rec(v + 1):
                    return True
                img[v], used[w] = -1, False
        return False

    return rec(0)


def families(N):
    """Corollary 14: many asymmetric graphs with the admissible edge count"""
    ok = True
    for n in range(6, N + 1):
        case, p, _ = construction(n)
        if case == "A":
            fam = [tails(n, i, n - 3 - i) for i in range(1, n - 3) if i < n - 3 - i]
            claim = (n - 4) // 2
        else:
            fam = [spider3(n, a, b, n - 1 - a - b) for a in range(1, n) for b in range(a + 1, n)
                   if b < n - 1 - a - b]
            claim = len(fam)
        asym = all(automorphisms(n, E) == 1 for E in fam)
        distinct = all(not isomorphic(n, fam[x], fam[y]) for x in range(len(fam)) for y in range(x))
        good = asym and distinct and len(fam) == claim and all(len(E) % p == 0 for E in fam)
        ok &= good
        print(f"n={n:2d} case {case}: {len(fam)} pairwise non-isomorphic asymmetric graphs with {len(fam[0])} edges "
              f"(claimed {claim}) -> {'PASS' if good else 'FAIL'}")
    return ok


def main(N):
    allok = True
    for n in range(6, N + 1):
        case, p, E = construction(n)
        k = len(E)
        c = cyc_perm(n, p)
        verts = {v for e in E for v in e}
        aut = automorphisms(n, E)
        fe = fixed_edges(c)
        zc = z_coefficient(n, k, p)
        ok = (order(c) == p and not fe and n % p in (0, 1) and k % p == 0 and len(verts) == n
              and aut == 1 and zc == p - 1 and len(set(map(frozenset, E))) == k)
        allok &= ok
        print(f"n={n:2d} case {case} p={p} k={k:2d} |c|={order(c)} fixed edges of c={len(fe)} "
              f"vertices used={len(verts)} automorphisms={aut} Z coefficient={zc} -> {'PASS' if ok else 'FAIL'}")
    # mutations: the same shapes one size too small are symmetric
    m1 = automorphisms(5, triangle_tails(5))
    m2 = automorphisms(6, spider(6))
    print(f"mutation T_5 (tails 1, 1): automorphisms >= {m1} -> {'detected' if m1 > 1 else 'MISSED'}")
    print(f"mutation spider(1, 2, 2) on 6 vertices: automorphisms >= {m2} -> {'detected' if m2 > 1 else 'MISSED'}")
    allok &= m1 > 1 and m2 > 1
    allok &= families(min(N, 20))
    print("overall", "PASS" if allok else "FAIL")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 40)
