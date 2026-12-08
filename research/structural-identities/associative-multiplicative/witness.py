"""Witness for library/laws/associative-multiplicative-species.md.

A beta is an involution of A x A (A = range(a)) given as a dict.  It is
*braided* when (b x 1)(1 x b)(b x 1) = (1 x b)(b x 1)(1 x b) on A^3.  rho_n(s_i)
applies beta at positions i, i+1 of a word in A^n.

Sections (numbers match the record):
  s1  reduction: rho_n is a well-defined S_n-action (any two words for the same
      permutation act equally) exactly when beta is involutive and braided;
      restriction to S_k x S_(n-k) is the product action.
  s2  p_n counts walks in the fixed-pair digraph of beta.
  s3  census a <= 4: every class, its power sums p_1..p_5, the polynomial P;
      all P have integer roots; every integer-root P with sum a occurs.
  s4  constructions: disjoint union with the flip on mixed pairs realises the
      product of species, the coordinatewise product realises the Cartesian product.
  s5  rigidity of T_a: only beta = id realises x - a.
  s6  non-degenerate classes are exactly those realising (x - 1)^a (a <= 4).
  controls: named mutations that must be detected.
Run: python3 witness.py   (about 10 s).  The a = 5 census is census.c.
"""
import itertools
from fractions import Fraction

CHECKS = [0]
FAIL = []

def check(cond, what):
    CHECKS[0] += 1
    if not cond:
        FAIL.append(what)

def all_betas(a):
    pts = [(x, y) for x in range(a) for y in range(a)]
    def invs(points):
        if not points:
            yield {}
            return
        p, rest = points[0], points[1:]
        for d in invs(rest):
            e = dict(d); e[p] = p; yield e
        for j, q in enumerate(rest):
            for d in invs(rest[:j] + rest[j + 1:]):
                e = dict(d); e[p] = q; e[q] = p; yield e
    yield from invs(pts)

def is_braided(b, a):
    for x, y, z in itertools.product(range(a), repeat=3):
        u = b[(x, y)]; v = b[(u[1], z)]; w = b[(u[0], v[0])]
        L = (w[0], w[1], v[1])
        u = b[(y, z)]; v = b[(x, u[0])]; w = b[(v[1], u[1])]
        R = (v[0], w[0], w[1])
        if L != R:
            return False
    return True

def is_involutive(b):
    return all(b[b[p]] == p for p in b)

def act(b, word, gens):
    w = list(word)
    for i in gens:
        w[i], w[i + 1] = b[(w[i], w[i + 1])]
    return tuple(w)

def perm_of(gens, n):
    p = list(range(n))
    for i in gens:
        p[i], p[i + 1] = p[i + 1], p[i]
    return tuple(p)

def words_for(n, maxlen):
    """map permutation -> list of generator words of length <= maxlen realising it"""
    out = {}
    for L in range(maxlen + 1):
        for g in itertools.product(range(n - 1), repeat=L):
            out.setdefault(perm_of(g, n), []).append(g)
    return out

def well_defined(b, a, n, W):
    for p, ws in W.items():
        for word in itertools.product(range(a), repeat=n):
            imgs = {act(b, word, g) for g in ws}
            if len(imgs) != 1:
                return False
    return True

def cycle_rep(lam):
    g, pos = [], 0
    for l in lam:
        g += list(range(pos, pos + l - 1)); pos += l
    return g

def partitions(n, m=None):
    m = n if m is None else m
    if n == 0:
        yield (); return
    for k in range(min(n, m), 0, -1):
        for r in partitions(n - k, k):
            yield (k,) + r

def fix(b, a, lam):
    n = sum(lam); g = cycle_rep(lam)
    return sum(1 for w in itertools.product(range(a), repeat=n) if act(b, w, g) == w)

def powersums(b, a, N):
    return [fix(b, a, (k,)) for k in range(1, N + 1)]

def elementary(ps):
    e = [Fraction(1)]
    for k in range(1, len(ps) + 1):
        e.append(sum((-1) ** (i - 1) * e[k - i] * ps[i - 1] for i in range(1, k + 1)) / k)
    return e

def canon(b, a):
    best = None
    for g in itertools.permutations(range(a)):
        c = tuple(sorted(((g[x], g[y]), (g[b[(x, y)][0]], g[b[(x, y)][1]])) for (x, y) in b))
        best = c if best is None or c < best else best
    return best

_SOL = {}

def braided_search(a):
    """all involutive braided beta on range(a), by backtracking with partial braid checks"""
    pts = [(x, y) for x in range(a) for y in range(a)]
    b = {}
    out = []
    def partial_ok():
        for x, y, z in itertools.product(range(a), repeat=3):
            u = b.get((x, y))
            if u is None: continue
            v = b.get((u[1], z))
            if v is None: continue
            w = b.get((u[0], v[0]))
            if w is None: continue
            t = b.get((y, z))
            if t is None: continue
            s_ = b.get((x, t[0]))
            if s_ is None: continue
            r = b.get((s_[1], t[1]))
            if r is None: continue
            if (w[0], w[1], v[1]) != (s_[0], r[0], r[1]): return False
        return True
    def rec(i):
        while i < len(pts) and pts[i] in b: i += 1
        if i == len(pts):
            out.append(dict(b)); return
        p = pts[i]
        b[p] = p
        if partial_ok(): rec(i + 1)
        del b[p]
        for q in pts[i + 1:]:
            if q not in b:
                b[p] = q; b[q] = p
                if partial_ok(): rec(i + 1)
                del b[p]; del b[q]
    rec(0)
    return out

def solutions(a):
    if a not in _SOL:
        seen = {}
        for b in braided_search(a):
            seen.setdefault(canon(b, a), b)
        _SOL[a] = list(seen.values())
    return _SOL[a]

def integer_root_multisets(a):
    """multisets of positive integers summing to a = partitions of a"""
    return list(partitions(a))

def ps_of_roots(roots, N):
    return [sum(r ** k for r in roots) for k in range(1, N + 1)]

def nondegenerate(b, a):
    for x in range(a):
        if len({b[(x, y)][0] for y in range(a)}) != a: return False
        if len({b[(y, x)][1] for y in range(a)}) != a: return False
    return True

def union(b1, a1, b2, a2):
    a = a1 + a2; b = {}
    for x in range(a):
        for y in range(a):
            if x < a1 and y < a1:
                b[(x, y)] = b1[(x, y)]
            elif x >= a1 and y >= a1:
                u = b2[(x - a1, y - a1)]; b[(x, y)] = (u[0] + a1, u[1] + a1)
            else:
                b[(x, y)] = (y, x)
    return b, a

def cartesian(b1, a1, b2, a2):
    a = a1 * a2; b = {}
    for x in range(a):
        for y in range(a):
            x1, x2 = divmod(x, a2); y1, y2 = divmod(y, a2)
            u = b1[(x1, y1)]; v = b2[(x2, y2)]
            b[(x, y)] = (u[0] * a2 + v[0], u[1] * a2 + v[1])
    return b, a

def main():
    # s1: reduction
    W3 = words_for(3, 5); W4 = words_for(4, 6)
    for a in (2, 3):
        for b in all_betas(a):
            br = is_braided(b, a)
            wd = well_defined(b, a, 3, W3)
            check(br == wd, f"s1 braided <=> well-defined S3 action, a={a}")
    for b in solutions(3):
        check(well_defined(b, 3, 4, W4), "s1 S4 action well defined, a=3")
        # restriction to S_k x S_(n-k): marks at Young subgroups multiply
        ps = powersums(b, 3, 4)
        for lam in partitions(4):
            prod = 1
            for l in lam: prod *= ps[l - 1]
            check(fix(b, 3, lam) == prod, "s1 marks multiply over cycle types")
    # non-involutive bijections are excluded already in degree 2 (s_1^2 = 1)
    a = 2
    pts = [(x, y) for x in range(a) for y in range(a)]
    for perm in itertools.permutations(pts):
        b = dict(zip(pts, perm))
        if not is_involutive(b):
            check(any(act(b, w, (0, 0)) != w for w in itertools.product(range(a), repeat=2)),
                  "s1 non-involutive beta violates s^2=1")
    for a in (1, 2, 3):
        brute = {canon(b, a) for b in all_betas(a) if is_braided(b, a)}
        check(brute == {canon(b, a) for b in solutions(a)}, f"s3 backtracking = brute force, a={a}")
    # s2: p_n = number of words fixed by every s_i = walks with n vertices in the
    #     fixed-pair digraph D of beta; equal to the n-cycle fixed points
    for a in (1, 2, 3, 4):
        for b in solutions(a):
            D = [[1 if b[(x, y)] == (x, y) else 0 for y in range(a)] for x in range(a)]
            vec = [1] * a
            for n in range(1, 5):
                walks = sum(vec)
                allfix = sum(1 for w in itertools.product(range(a), repeat=n)
                             if all(b[(w[i], w[i + 1])] == (w[i], w[i + 1]) for i in range(n - 1)))
                check(walks == allfix == fix(b, a, (n,)), f"s2 walks = S_n-fixed = n-cycle-fixed, a={a}, n={n}")
                vec = [sum(vec[x] * D[x][y] for x in range(a)) for y in range(a)]
    # s3: census
    census = {}
    for a in (1, 2, 3, 4):
        sols = solutions(a)
        found = {}
        for b in sols:
            ps = powersums(b, a, min(a, 4) if a < 4 else 4)
            ps = tuple(ps)
            found.setdefault(ps, []).append(b)
        expected = {tuple(ps_of_roots(r, min(a, 4) if a < 4 else 4)): r for r in integer_root_multisets(a)}
        check(set(found) == set(expected), f"s3 census a={a}: realised P = integer-root P")
        census[a] = {expected.get(k): (len(v), sum(nondegenerate(b, a) for b in v)) for k, v in found.items()}
        check(len(sols) == {1: 1, 2: 3, 3: 8, 4: 64}[a], f"s3 class count a={a}")
    # x^2 - 3x + 1: p = 3, 7, 18
    check(all(tuple(powersums(b, 3, 3)) != (3, 7, 18) for b in solutions(3)), "s3 x^2-3x+1 not realised")
    # s4: constructions
    small = [(b, a) for a in (1, 2) for b in solutions(a)] + [(b, 3) for b in solutions(3)[:4]]
    for (b1, a1), (b2, a2) in itertools.product(small, repeat=2):
        if a1 + a2 > 4: continue
        b, a = union(b1, a1, b2, a2)
        check(is_involutive(b) and is_braided(b, a), "s4 union is a solution")
        p1 = powersums(b1, a1, 3); p2 = powersums(b2, a2, 3)
        check(powersums(b, a, 3) == [x + y for x, y in zip(p1, p2)], "s4 union realises product (power sums add)")
        if a1 * a2 <= 4:
            c, ac = cartesian(b1, a1, b2, a2)
            check(is_involutive(c) and is_braided(c, ac), "s4 cartesian is a solution")
            check(powersums(c, ac, 3) == [x * y for x, y in zip(p1, p2)], "s4 cartesian realises x (power sums multiply)")
    # s5: rigidity of T_a
    for a in (1, 2, 3, 4):
        for b in solutions(a):
            ident = all(b[p] == p for p in b)
            check(ident == (powersums(b, a, 2) == [a, a * a]), f"s5 T_{a} only from identity")
    # s6: non-degenerate <=> (x-1)^a
    for a in (1, 2, 3, 4):
        for b in solutions(a):
            check(nondegenerate(b, a) == (powersums(b, a, 3) == [a, a, a]), f"s6 nondegenerate <=> E(aX), a={a}")
    # controls
    detected = 0
    # c1: drop the braid requirement -> census gains classes whose S3 'action' is ill defined
    bad = [b for b in all_betas(2) if is_involutive(b) and not is_braided(b, 2)]
    detected += any(not well_defined(b, 2, 3, W3) for b in bad)
    # c2: union with identity (not flip) on mixed pairs: product not realised
    b1 = solutions(1)[0]; bflip = {(x, y): (y, x) for x in range(2) for y in range(2)}
    b, a = union(b1, 1, b1, 1)
    bm = dict(b); bm[(0, 1)] = (0, 1); bm[(1, 0)] = (1, 0)
    detected += (powersums(bm, 2, 3) != [2, 2, 2])
    # c3: irrational target x^2-4x+2 (p = 4, 12, 40) absent from a=4, but a mutated census
    #     that only looks at p_1 would 'find' it
    detected += all(tuple(powersums(b, 4, 3)) != (4, 12, 40) for b in solutions(4))
    check(detected == 3, "controls detected")
    print("census (a: {roots: (classes, non-degenerate classes)}):")
    for a, d in census.items():
        print(" ", a, d)
    print(f"checks {CHECKS[0]}, failures {len(FAIL)}, controls detected {detected}/3")
    for f in FAIL[:20]:
        print("FAIL", f)

if __name__ == "__main__":
    main()
