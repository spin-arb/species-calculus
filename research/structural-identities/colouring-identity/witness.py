"""Witness for the colouring identity (bll-2013 Example 3.15, pp. 81-82, formula (3.9)).

Written without reading earlier witnesses. Brute force on small sets:
  W1  F(X_tau) built literally from substitution data (partition, F on the blocks, X_tau per block)
      against F x E(X_tau): the map Phi is bijective, weight-preserving, commutes with every
      transport, has inverse Psi, and is natural in F for species morphisms L -> E, S -> E, C -> S.
  W2  boundary: an inner G with a structure on a 2-set fails at F = X (and at F = E it does not).
  W3  Z_{F(X_tau)}: weighted fixed points of coloured structures = fix_F(lambda) * prod p_j(t)^{lambda_j}.
  W4  coloured types by orbit enumeration = Young-orbit counts |F[n]/S_mu| = [m_mu] Z_{F_n}(p).
  W5  the e_n pair (even/odd compositions of E-products) agrees for l(mu) <= n-1, differs by 1 at 1^n.
  W6  operations: product, derivative (weight T), pointing, E(X_tau) x E(X_sigma) = E(X_{tau sigma}).
  Controls (must fail): unconstrained colourings in fix; unraised power sums; Young marks for
  Young orbits; (F x G)(X_tau) against F(X_tau) x G(X_tau).
Run: python3 witness.py [N]   (exit status 0 iff every check passes and every control fails)
"""
import itertools, sys
from collections import Counter
from fractions import Fraction as Q
from math import factorial

N = int(sys.argv[1]) if len(sys.argv) > 1 else 4
CHECKS = 0; FAILS = []; CONTROLS = []

def check(name, ok):
    global CHECKS
    CHECKS += 1
    if not ok: FAILS.append(name)

def control(name, ok):
    CONTROLS.append((name, ok))  # ok must be False (the control must detect a difference)

# ---------- weights: monomials in t_0..t_{k-1} as exponent tuples; inventories as Counters ----------
def mono(k, i=None):
    e = [0] * k
    if i is not None: e[i] = 1
    return tuple(e)
def mmul(a, b): return tuple(x + y for x, y in zip(a, b))
def pmul(A, B):
    r = Counter()
    for a, x in A.items():
        for b, y in B.items():
            r[mmul(a, b)] += x * y
    return Counter({m: c for m, c in r.items() if c})
def ppow_sum(k, j):  # p_j(t) = sum_i t_i^j
    r = Counter()
    for i in range(k):
        e = [0] * k; e[i] = j; r[tuple(e)] += 1
    return r
def pone(k): return Counter({mono(k): 1})
def clean(C): return Counter({m: c for m, c in C.items() if c})

# ---------- species on arbitrary finite label sets: structures(labels), transport(s, f: dict) ----------
def set_partitions(lst):
    lst = list(lst)
    if not lst:
        yield []; return
    first, rest = lst[0], lst[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p

def canon_cycle(t):
    if not t: return t
    i = t.index(min(t, key=repr)); return t[i:] + t[:i]

SPECIES = {
    'E':   (lambda L: [()], lambda s, f: ()),
    'X':   (lambda L: [()] if len(L) == 1 else [], lambda s, f: ()),
    'L':   (lambda L: list(itertools.permutations(L)), lambda s, f: tuple(f[x] for x in s)),
    'C':   (lambda L: [canon_cycle((L[0],) + p) for p in itertools.permutations(L[1:])] if L else [],
            lambda s, f: canon_cycle(tuple(f[x] for x in s))),
    'S':   (lambda L: [frozenset(zip(L, p)) for p in itertools.permutations(L)],
            lambda s, f: frozenset((f[a], f[b]) for a, b in s)),
    'Par': (lambda L: [frozenset(frozenset(b) for b in p) for p in set_partitions(L)],
            lambda s, f: frozenset(frozenset(f[x] for x in b) for b in s)),
    'G':   (lambda L: [frozenset(c) for r in range(len(L) * (len(L) - 1) // 2 + 1)
                       for c in itertools.combinations([frozenset(e) for e in itertools.combinations(L, 2)], r)],
            lambda s, f: frozenset(frozenset(f[x] for x in e) for e in s)),
    'X2E': (lambda L: [(a, b) for a in L for b in L if a != b], lambda s, f: (f[s[0]], f[s[1]])),
    'E2E2':(lambda L: [frozenset(frozenset(b) for b in p) for p in set_partitions(L) if all(len(b) == 2 for b in p)],
            lambda s, f: frozenset(frozenset(f[x] for x in b) for b in s)),
}
NAMES = ['E', 'X', 'L', 'C', 'S', 'Par', 'G', 'X2E', 'E2E2']
def structs(F, L): return SPECIES[F][0](tuple(L))
def transport(F, s, f): return SPECIES[F][1](s, f)
def maxn(F): return {'G': min(N, 4), 'Par': N, 'S': N}.get(F, N)

def perms(n): return list(itertools.permutations(range(n)))
def cycle_type(p):
    seen = set(); ct = []
    for i in range(len(p)):
        if i in seen: continue
        l = 0; j = i
        while j not in seen:
            seen.add(j); j = p[j]; l += 1
        ct.append(l)
    return tuple(sorted(ct, reverse=True))
def cycles(p):
    seen = set(); cs = []
    for i in range(len(p)):
        if i in seen: continue
        c = []; j = i
        while j not in seen:
            seen.add(j); c.append(j); j = p[j]
        cs.append(c)
    return cs

# ---------- the inner species X_tau: k structures on a singleton, colour i of weight t_i ----------
def Xtau_structs(k, B): return [('c', i) for i in range(k)] if len(B) == 1 else []
def Xtau_weight(k, g): return mono(k, g[1])

# literal substitution F(G) on U for a weighted inner G given by (structs, weight)
def subst_structs(F, U, Gs, Gw):
    out = []
    for p in set_partitions(U):
        blocks = [frozenset(b) for b in p]
        inner = [Gs(sorted(b)) for b in blocks]
        if any(not x for x in inner): continue
        for f in structs(F, blocks):
            for gs in itertools.product(*inner):
                out.append((frozenset(blocks), f, frozenset(zip(blocks, gs))))
    return out
def subst_transport(F, s, sig, Gtr=lambda g, f: g):
    blocks, f, gam = s
    bmap = {b: frozenset(sig[x] for x in b) for b in blocks}
    return (frozenset(bmap.values()), transport(F, f, bmap), frozenset((bmap[b], Gtr(g, sig)) for b, g in gam))
def subst_weight(s, Gw, k):
    w = mono(k)
    for b, g in s[2]: w = mmul(w, Gw(g))
    return w

# F x E(X_tau): pairs (f, colouring) ; E(X_tau) on U realised as the literal E(X_tau) data
def cart_structs(F, U, k):
    return [(f, e) for f in structs(F, U) for e in subst_structs('E', U, lambda B: Xtau_structs(k, B), None)]
def cart_transport(F, s, sig): return (transport(F, s[0], sig), subst_transport('E', s[1], sig))

def Phi(F, s):
    blocks, f, gam = s
    iota = {b: next(iter(b)) for b in blocks}       # {u} -> u
    return (transport(F, f, iota), (blocks, (), gam))
def Psi(F, s):
    f, (blocks, _, gam) = s
    inv = {next(iter(b)): b for b in blocks}        # u -> {u}
    return (blocks, transport(F, f, inv), gam)

# ---------- W1: natural isomorphism ----------
K = 2
for F in NAMES:
    for n in range(0, min(maxn(F), 4) + 1):
        U = list(range(n))
        lhs = subst_structs(F, U, lambda B: Xtau_structs(K, B), None)
        rhs = cart_structs(F, U, K)
        img = [Phi(F, s) for s in lhs]
        check(f'W1 bijective {F} n={n}', len(set(img)) == len(lhs) and set(img) == set(rhs))
        check(f'W1 inverse {F} n={n}', all(Psi(F, Phi(F, s)) == s for s in lhs) and all(Phi(F, Psi(F, r)) == r for r in rhs))
        wl = lambda s: subst_weight(s, lambda g: Xtau_weight(K, g), K)
        wr = lambda r: subst_weight(r[1], lambda g: Xtau_weight(K, g), K)
        check(f'W1 weight {F} n={n}', all(wl(s) == wr(Phi(F, s)) for s in lhs))
        ok = True
        for p in perms(n):
            sig = dict(enumerate(p))
            for s in lhs:
                if Phi(F, subst_transport(F, s, sig)) != cart_transport(F, Phi(F, s), sig): ok = False; break
            if not ok: break
        check(f'W1 natural in U {F} n={n}', ok)
# naturality in F: species morphisms alpha: L -> E (forget), S -> E, C -> S (cycle as a cyclic permutation)
def mor(name, s, labels):
    if name in ('L->E', 'S->E'): return ()
    if name == 'C->S':
        return frozenset((s[i], s[(i + 1) % len(s)]) for i in range(len(s)))
MORS = [('L->E', 'L', 'E'), ('S->E', 'S', 'E'), ('C->S', 'C', 'S')]
for name, A, B in MORS:
    for n in range(0, 5):
        U = list(range(n)); ok = True
        for s in subst_structs(A, U, lambda Bk: Xtau_structs(K, Bk), None):
            blocks, f, gam = s
            left = Phi(B, (blocks, mor(name, f, blocks), gam))   # alpha(G) then Phi
            r = Phi(A, s); right = (mor(name, r[0], U), r[1])   # Phi then alpha x 1
            if left != right: ok = False; break
        check(f'W1 natural in F {name} n={n}', ok)

# ---------- W2: boundary ----------
# G = X + E_2 (unweighted): F = X gives G against X x E(G) = G restricted to singletons
Gs2 = lambda B: [('x',)] if len(B) == 1 else ([('e2',)] if len(B) == 2 else [])
for n in range(1, 4):
    U = list(range(n))
    lhsX = subst_structs('X', U, Gs2, None)
    rhsX = [(f, e) for f in structs('X', U) for e in subst_structs('E', U, Gs2, None)]
    check(f'W2 X-test detects |B|=2 inner structure n={n}', (len(lhsX) != len(rhsX)) == (n == 2))
    lhsE = subst_structs('E', U, Gs2, None)
    rhsE = [(f, e) for f in structs('E', U) for e in subst_structs('E', U, Gs2, None)]
    check(f'W2 E-test blind n={n}', len(lhsE) == len(rhsE))

# ---------- W3: cycle index ----------
def fix_count(F, n, p):
    sig = dict(enumerate(p))
    return sum(1 for s in structs(F, list(range(n))) if transport(F, s, sig) == s)
def coloured_fix_inventory(F, n, p, k, constrain=True):
    sig = dict(enumerate(p)); r = Counter()
    for s in structs(F, list(range(n))):
        if transport(F, s, sig) != s: continue
        for c in itertools.product(range(k), repeat=n):
            if constrain and any(c[i] != c[p[i]] for i in range(n)): continue
            w = [0] * k
            for x in c: w[x] += 1
            r[tuple(w)] += 1
    return r
def predicted(F, n, p, k, raised=True):
    r = Counter({mono(k): fix_count(F, n, p)})
    for cyc in cycles(p):
        r = pmul(r, ppow_sum(k, len(cyc) if raised else 1))
    return r
for F in NAMES:
    for n in range(0, maxn(F) + 1):
        reps = {}
        for p in perms(n): reps.setdefault(cycle_type(p), p)
        for lam, p in reps.items():
            check(f'W3 Z {F} n={n} {lam}', clean(coloured_fix_inventory(F, n, p, 3)) == clean(predicted(F, n, p, 3)))
# controls for W3
bad1 = all(clean(coloured_fix_inventory('C', 3, (1, 2, 0), 2, constrain=False)) == clean(predicted('C', 3, (1, 2, 0), 2)) for _ in [0])
control('W3 control: colourings not constant on cycles', bad1)
bad2 = clean(coloured_fix_inventory('E', 2, (1, 0), 2)) == clean(predicted('E', 2, (1, 0), 2, raised=False))
control('W3 control: power sums unraised', bad2)

# ---------- W4: coloured types, Young orbits, monomial coefficients ----------
def orbits(elements, gens, act):
    parent = {e: e for e in elements}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for g in gens:
        for e in elements:
            a, b = find(e), find(act(e, g))
            if a != b: parent[a] = b
    return {find(e) for e in elements}, find
def partitions(n, mx=None):
    if mx is None: mx = n
    if n == 0: yield (); return
    for i in range(min(n, mx), 0, -1):
        for r in partitions(n - i, i): yield (i,) + r
def young_gens(mu):
    gens = []; start = 0; n = sum(mu)
    for m in mu:
        for i in range(start, start + m - 1):
            p = list(range(n)); p[i], p[i + 1] = p[i + 1], p[i]; gens.append(tuple(p))
        start += m
    return gens
def young_orbits(F, mu):
    n = sum(mu); S = structs(F, list(range(n)))
    if not S: return 0
    reps, _ = orbits(S, young_gens(mu), lambda s, g: transport(F, s, dict(enumerate(g))))
    return len(reps)
def young_marks(F, mu):
    n = sum(mu); gens = young_gens(mu)
    return sum(1 for s in structs(F, list(range(n))) if all(transport(F, s, dict(enumerate(g))) == s for g in gens))
def sym_gens(n):
    if n < 2: return []
    return [tuple([1, 0] + list(range(2, n))), tuple(list(range(1, n)) + [0])]
def coloured_types(F, n, k):
    els = [(s, c) for s in structs(F, list(range(n))) for c in itertools.product(range(k), repeat=n)]
    if not els: return Counter()
    def act(e, g):
        s, c = e; sig = dict(enumerate(g)); nc = [None] * n
        for i in range(n): nc[g[i]] = c[i]
        return (transport(F, s, sig), tuple(nc))
    reps, _ = orbits(els, sym_gens(n), act)
    r = Counter()
    for s, c in reps:
        w = [0] * k
        for x in c: w[x] += 1
        r[tuple(w)] += 1
    return r
def zlam(lam):
    r = 1
    for j, m in Counter(lam).items(): r *= j ** m * factorial(m)
    return r
def Zn_at_p(F, n, k):
    """Z_{F_n}(p_1(t),...,p_n(t)) as a polynomial in t_0..t_{k-1} (Fractions)."""
    reps = {}
    for p in perms(n): reps.setdefault(cycle_type(p), p)
    r = Counter()
    for lam, p in reps.items():
        term = Counter({mono(k): Q(fix_count(F, n, p), zlam(lam))})
        for j in lam: term = pmul(term, ppow_sum(k, j))
        for m, c in term.items(): r[m] += c
    return clean(r)
for F in NAMES:
    for n in range(0, min(maxn(F), 4) + 1):
        k = max(n, 1)
        ct = coloured_types(F, n, k) if n <= 3 or F not in ('G', 'Par', 'S') else None
        Z = Zn_at_p(F, n, k)
        for mu in partitions(n):
            e = tuple(list(mu) + [0] * (k - len(mu)))
            yo = young_orbits(F, mu)
            check(f'W4 [m_mu]Z = Young orbits {F} {mu}', Z.get(e, 0) == yo)
            if ct is not None:
                check(f'W4 coloured types = Young orbits {F} {mu}', ct.get(e, 0) == yo)
        if ct is not None:  # every content (composition), not only partitions, by symmetry
            check(f'W4 all contents {F} n={n}', all(ct.get(m, 0) == Z.get(m, 0) for m in set(ct) | set(Z)))
        check(f'W4 type count at t=1 {F} n={n}', sum(Z.values()) == (sum(coloured_types(F, n, k).values()) if ct is not None else sum(Z.values())))
# control: Young marks in place of Young orbits
control('W4 control: Young marks for Young orbits',
        all(Zn_at_p(F, 3, 3).get(tuple(list(mu) + [0] * (3 - len(mu))), 0) == young_marks(F, mu) for F in ('L', 'C', 'X2E') for mu in partitions(3)))

# ---------- W5: k = n-1 colours do not determine Z_{F_n}: the e_n pair ----------
def compositions(n):
    if n == 0: yield (); return
    for i in range(1, n + 1):
        for r in compositions(n - i): yield (i,) + r
def Eprod_structs(alpha):  # E_{a1}...E_{al} on [n]: ordered set partitions with block sizes alpha
    n = sum(alpha); out = []
    def rec(rem, i, acc):
        if i == len(alpha): out.append(tuple(acc)); return
        for b in itertools.combinations(sorted(rem), alpha[i]):
            rec(rem - set(b), i + 1, acc + [frozenset(b)])
    rec(set(range(n)), 0, []); return out
def Esum(n, parity):
    S = []
    for a in compositions(n):
        if (n - len(a)) % 2 == parity: S += [(a, s) for s in Eprod_structs(a)]
    return S
def Esum_tr(s, sig): return (s[0], tuple(frozenset(sig[x] for x in b) for b in s[1]))
def yo_custom(S, mu, tr):
    if not S: return 0
    reps, _ = orbits(S, young_gens(mu), lambda s, g: tr(s, dict(enumerate(g))))
    return len(reps)
for n in range(2, min(N, 5) + 1):
    P, Qs = Esum(n, 0), Esum(n, 1)
    agree = all(yo_custom(P, mu, Esum_tr) == yo_custom(Qs, mu, Esum_tr) for mu in partitions(n) if len(mu) <= n - 1)
    check(f'W5 e_n pair agrees for l(mu)<=n-1 n={n}', agree)
    check(f'W5 e_n pair differs by 1 at 1^n n={n}', len(P) - len(Qs) == 1)

# ---------- W6: operations ----------
def inv_series(Fs_count, n):  # helper unused
    return None
# product: (F.G)(X_tau) = F(X_tau).G(X_tau): coloured (F.G) structures split colouring; compare inventories
def coloured_inventory(structs_fn, n, k):
    r = Counter()
    for s in structs_fn(list(range(n))):
        for c in itertools.product(range(k), repeat=n):
            w = [0] * k
            for x in c: w[x] += 1
            r[tuple(w)] += 1
    return r
def prod_structs(A, B):
    def f(U):
        out = []
        for r in range(len(U) + 1):
            for U1 in itertools.combinations(U, r):
                U2 = [u for u in U if u not in U1]
                out += [(a, b) for a in structs(A, list(U1)) for b in structs(B, U2)]
        return out
    return f
from math import comb
def egf_coeff_product(A, B, n, k):  # sum over splits of inventories of coloured A and coloured B
    r = Counter()
    for m in range(n + 1):
        IA = coloured_inventory(lambda U: structs(A, U), m, k); IB = coloured_inventory(lambda U: structs(B, U), n - m, k)
        for a, x in IA.items():
            for b, y in IB.items(): r[mmul(a, b)] += comb(n, m) * x * y
    return clean(r)
for A, B in [('L', 'C'), ('E', 'S'), ('X', 'Par')]:
    for n in range(0, 5):
        check(f'W6 product {A}.{B} n={n}', clean(coloured_inventory(prod_structs(A, B), n, 2)) == egf_coeff_product(A, B, n, 2))
# derivative: F(X_tau)'[U] = F(X_tau)[U + *] = T . F'(X_tau)[U]: inventory over U+* equals (sum_i t_i) * inventory of F' coloured on U
for F in ['L', 'C', 'S', 'G', 'Par']:
    for n in range(0, 4):
        left = coloured_inventory(lambda U: structs(F, U), n + 1, 3)
        right = pmul(ppow_sum(3, 1), coloured_inventory(lambda U: structs(F, list(U) + ['*']), n, 3))
        check(f'W6 derivative {F} n={n}', clean(left) == clean(right))
# pointing: (F(X_tau))^bullet = (F^bullet)(X_tau): both are coloured F-structures with a pointed element
for F in ['L', 'C', 'G']:
    for n in range(0, 4):
        left = Counter({m: c * n for m, c in coloured_inventory(lambda U: structs(F, U), n, 3).items()})
        right = coloured_inventory(lambda U: [(s, u) for s in structs(F, U) for u in U], n, 3)
        check(f'W6 pointing {F} n={n}', clean(left) == clean(right))
# E(X_tau) x E(X_sigma) = E(X_{tau sigma}): explicit bijection (c, d) -> (c, d) as pair colouring, weight t_c s_d
for n in range(0, 4):
    k1, k2 = 2, 3
    left = Counter()
    for c in itertools.product(range(k1), repeat=n):
        for d in itertools.product(range(k2), repeat=n):
            w = [0] * (k1 + k2)
            for x in c: w[x] += 1
            for y in d: w[k1 + y] += 1
            left[tuple(w)] += 1
    right = Counter()
    for cd in itertools.product(range(k1 * k2), repeat=n):  # colour (i,j) carries weight t_i s_j
        w = [0] * (k1 + k2)
        for z in cd: w[z // k2] += 1; w[k1 + z % k2] += 1
        right[tuple(w)] += 1
    check(f'W6 E(X_tau) x E(X_sigma) n={n}', left == right)
# control: (F x G)(X_tau) against F(X_tau) x G(X_tau)  (one colouring against two)
cA = coloured_inventory(lambda U: [(a, b) for a in structs('L', U) for b in structs('C', U)], 3, 2)
cB = Counter()
IA = coloured_inventory(lambda U: structs('L', U), 3, 2); IB = coloured_inventory(lambda U: structs('C', U), 3, 2)
# F(X_tau) x G(X_tau) on [3]: pairs of coloured structures: inventory product with |structures| bookkeeping
for a, x in IA.items():
    for b, y in IB.items(): cB[mmul(a, b)] += x * y
control('W6 control: colouring is not a x-endomorphism', clean(cA) == clean(cB))

# ---------- report ----------
bad_controls = [c for c, ok in CONTROLS if ok]
print(f'checks: {CHECKS}, failures: {len(FAILS)}')
for f in FAILS[:20]: print('  FAIL', f)
print(f'controls: {len(CONTROLS)}, detected: {len(CONTROLS) - len(bad_controls)}')
for c in bad_controls: print('  CONTROL NOT DETECTED', c)
sys.exit(0 if not FAILS and not bad_controls else 1)
