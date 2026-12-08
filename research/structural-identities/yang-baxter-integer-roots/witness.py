"""Witness for library/laws/yang-baxter-integer-roots.md (independent of the associative-multiplicative witness).

W1  Theorem 1: the head letter h_e(i), computed from the definition (re-coordinatise e in an order starting
    with i, using a bubble-sort word for the relabelling), agrees with the closed formula
    J(w)_k = sigma_{w_1} ... sigma_{w_{k-1}}(w_k), and J(rho(s_i) w) = s_i . J(w)  (n <= 4).
W2  Corollary 2: |sigma_x^{-1}(y)| = |sigma_y^{-1}(x)| and |tau_x^{-1}(y)| = |tau_y^{-1}(x)|.
W3  Lemmas 3 (A, B) and 4 (F under x in im tau_x, and the mirror).
W4  Theorem 5: when the out-degree is constant along arcs, p_n = sum_x d(x)^(n-1) and the roots read off are the
    out-degrees c with multiplicity N_c / c; check against walk counts.
Controls: (c1) a non-braided involution breaks W1; (c2) the transposed head-letter formula
(sigma applied in the opposite order) breaks W1; (c3) a digraph with out-degree not constant along arcs breaks W4.
Exhaustive over all involutive braided beta for |A| <= 3, and |A| = 4 for W2-W4.
"""
import itertools, sys

def solutions(a):
    pts = [(x, y) for x in range(a) for y in range(a)]
    b = {}
    out = []
    def braid_ok():
        for x, y, z in itertools.product(range(a), repeat=3):
            try:
                u = b[(x, y)]; v = b[(u[1], z)]; w = b[(u[0], v[0])]
                t = b[(y, z)]; s = b[(x, t[0])]; r = b[(s[1], t[1])]
            except KeyError:
                continue
            if (w[0], w[1], v[1]) != (s[0], r[0], r[1]):
                return False
        return True
    def rec(i):
        while i < len(pts) and pts[i] in b:
            i += 1
        if i == len(pts):
            out.append(dict(b)); return
        p = pts[i]
        b[p] = p
        if braid_ok(): rec(i + 1)
        del b[p]
        for q in pts[i + 1:]:
            if q not in b:
                b[p] = q; b[q] = p
                if braid_ok(): rec(i + 1)
                del b[p]; del b[q]
    rec(0)
    return out

def act(b, w, i):
    w = list(w); w[i], w[i + 1] = b[(w[i], w[i + 1])]; return tuple(w)

def coords_in_order(b, w, order):
    """Theta_order(e) for the element e with standard coordinates w: sort `order` to the standard order by
    adjacent exchanges; each exchange of the order at positions (j, j+1) applies rho(s_j) to the word."""
    order = list(order); word = list(w)
    # start from the standard order and bubble towards `order`, tracking the word
    cur = list(range(len(w)))
    target = order
    for k in range(len(w)):
        j = cur.index(target[k])
        while j > k:
            cur[j - 1], cur[j] = cur[j], cur[j - 1]
            word = list(act(b, word, j - 1))
            j -= 1
    assert cur == target
    return tuple(word)

def head_by_definition(b, w):
    n = len(w)
    return tuple(coords_in_order(b, w, [i] + [j for j in range(n) if j != i])[0] for i in range(n))

def J(b, w, reverse=False):
    out = []
    for k in range(len(w)):
        v = w[k]
        rng = range(k - 1, -1, -1) if not reverse else range(0, k)
        for j in rng:
            v = b[(w[j], v)][0]
        out.append(v)
    return tuple(out)

checks = 0; failures = 0
def check(cond, what):
    global checks, failures
    checks += 1
    if not cond:
        failures += 1
        if failures <= 10: print('FAIL', what)

def w1(b, a, nmax=4, reverse=False, count=True):
    ok = True
    for n in range(1, nmax + 1):
        for w in itertools.product(range(a), repeat=n):
            h = head_by_definition(b, w); j = J(b, w, reverse)
            if h != j: ok = False
            for i in range(n - 1):
                jj = list(j); jj[i], jj[i + 1] = jj[i + 1], jj[i]
                if J(b, act(b, w, i), reverse) != tuple(jj): ok = False
    return ok

def fixed(b, p): return b[p] == p

def w2(b, a):
    s = lambda x, z: b[(x, z)][0]; t = lambda z, x: b[(x, z)][1]  # tau_z(x) = second letter of beta(x, z)
    for x, y in itertools.product(range(a), repeat=2):
        if sum(s(x, z) == y for z in range(a)) != sum(s(y, z) == x for z in range(a)): return False
        if sum(t(x, z) == y for z in range(a)) != sum(t(y, z) == x for z in range(a)): return False
    return True

def w3(b, a):
    s = lambda x, z: b[(x, z)][0]; t = lambda z, x: b[(x, z)][1]
    for x, y, z in itertools.product(range(a), repeat=3):
        if fixed(b, (y, z)):
            u, v = b[(x, y)]
            if not fixed(b, (u, s(v, z))): return False          # Lemma A
        if fixed(b, (x, y)):
            u, v = b[(y, z)]
            if not fixed(b, (t(u, x), v)): return False          # Lemma B
    for x in range(a):
        if x in {t(x, q) for q in range(a)}:                     # x in im tau_x
            for z in range(a):
                if s(x, z) == x and not fixed(b, (x, z)): return False
        if x in {s(x, q) for q in range(a)}:                     # mirror
            for z in range(a):
                if t(x, z) == x and not fixed(b, (z, x)): return False
    return True

def walk_counts(R, a, N):
    v = [1] * a; out = []
    for _ in range(N):
        out.append(sum(v)); v = [sum(v[y] for y in range(a) if (x, y) in R) for x in range(a)]
    return out

def w4(R, a, N=7):
    d = [sum((x, y) in R for y in range(a)) for x in range(a)]
    if not all(d[x] == d[y] for (x, y) in R): return None
    p = walk_counts(R, a, N)
    if p != [sum(d[x] ** (n - 1) for x in range(a)) for n in range(1, N + 1)]: return False
    roots = []
    for c in sorted(set(d)):
        k = d.count(c)
        if c == 0 or k % c: return False
        roots += [c] * (k // c)
    return p == [sum(r ** n for r in roots) for n in range(1, N + 1)]

def main():
    amax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for a in range(1, amax + 1):
        sols = solutions(a)
        print(f'|A| = {a}: {len(sols)} labelled involutive braided beta')
        for b in sols:
            if a <= 3: check(w1(b, a), ('W1', a, b))
            check(w2(b, a), ('W2', a, b))
            check(w3(b, a), ('W3', a, b))
            R = {p for p in b if fixed(b, p)}
            check(w4(R, a) is True, ('W4', a, b))
    # controls
    detected = 0
    # c1: a non-braided involution on 2 letters
    bad = {(0, 0): (0, 0), (0, 1): (1, 1), (1, 0): (1, 0), (1, 1): (0, 1)}
    assert all(bad[bad[p]] == p for p in bad) and tuple(sorted(bad.items())) not in {tuple(sorted(s.items())) for s in solutions(2)}
    detected += (not w1(bad, 2, 3)); print('control c1 (non-braided involution) detected:', not w1(bad, 2, 3))
    # c2: wrong composition order in J for a solution where it matters
    c2 = any(not w1(b, 3, 3, reverse=True) for b in solutions(3))
    detected += c2; print('control c2 (reversed head-letter formula) detected:', c2)
    # c3: digraph 0->1, 1->1, 1->2, 2->1 (out-degree not constant along 0->1)
    R = {(0, 1), (1, 1), (1, 2), (2, 1), (2, 2)}
    c3 = w4(R, 3) is None
    detected += c3; print('control c3 (non-constant out-degree) detected:', c3)
    print(f'{checks} checks, {failures} failures; {detected} of 3 controls detected')

if __name__ == '__main__':
    main()
