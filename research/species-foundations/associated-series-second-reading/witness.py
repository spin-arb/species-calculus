"""Independent witness for the second reading of library/laws/associated-series.md.

Written without reading research/species-foundations/associated-series-ch1/witness.py.
Method: structures are generated as explicit Python objects, transport is applied
literally, fixed points are counted per permutation, and every closed form of the
record is compared with these brute-force counts. Series identities are compared as
truncated polynomials in x_1..x_N with Fraction coefficients (exact arithmetic).
Run: python3 -I witness.py [--mutate]   (exit 1 on any failure).
"""
import sys
from fractions import Fraction as Q
from itertools import permutations, combinations, product
from math import factorial, gcd, comb, prod

FAIL = []
CHECKS = [0]


def ok(cond, msg):
    CHECKS[0] += 1
    if not cond:
        FAIL.append(msg)


def phi(d):
    return sum(1 for k in range(1, d + 1) if gcd(k, d) == 1)


def cycles(p):
    n, seen, out = len(p), set(), []
    for i in range(n):
        if i not in seen:
            c, j = [], i
            while j not in seen:
                seen.add(j); c.append(j); j = p[j]
            out.append(c)
    return out


def ctype(p):
    m = [0] * (len(p) + 1)
    for c in cycles(p):
        m[len(c)] += 1
    return tuple(m[1:])


def z(m):
    return prod(k ** mk * factorial(mk) for k, mk in enumerate(m, 1))


def compose(a, b):  # a after b
    return tuple(a[b[i]] for i in range(len(b)))


def inv(a):
    r = [0] * len(a)
    for i, x in enumerate(a):
        r[x] = i
    return tuple(r)

# ---- species as (structures on [n], transport) ----

def endos(n):
    return list(product(range(n), repeat=n))


def conj(s, f):  # s f s^-1
    return compose(compose(s, f), inv(s))

SPECIES = {
    'E': (lambda n: [frozenset(range(n))], lambda s, x: frozenset(s[i] for i in x)),
    'eps': (lambda n: list(range(n)), lambda s, x: s[x]),
    'L': (lambda n: list(permutations(range(n))), lambda s, x: tuple(s[i] for i in x)),
    'S': (lambda n: list(permutations(range(n))), conj),
    'C': (lambda n: [p for p in permutations(range(n)) if n >= 1 and len(cycles(p)) == 1], conj),
    'P': (lambda n: [frozenset(c) for k in range(n + 1) for c in combinations(range(n), k)],
          lambda s, x: frozenset(s[i] for i in x)),
    'Inv': (lambda n: [p for p in permutations(range(n)) if compose(p, p) == tuple(range(n))], conj),
    'End': (endos, conj),
    'G': (lambda n: [frozenset(c) for k in range(comb(n, 2) + 1) for c in combinations(list(combinations(range(n), 2)), k)],
          lambda s, x: frozenset(tuple(sorted((s[a], s[b]))) for a, b in x)),
    'D': (lambda n: [frozenset(c) for k in range(n * n + 1) for c in combinations(list(product(range(n), repeat=2)), k)],
          lambda s, x: frozenset((s[a], s[b]) for a, b in x)),
}
LIMIT = {'End': 5, 'G': 5, 'D': 4}


def t(k):
    return 1 if k % 2 else 2


def formula(F, m):
    n = sum(k * mk for k, mk in enumerate(m, 1))
    c = sum(m)
    if F == 'E': return 1
    if F == 'eps': return m[0] if m else 0
    if F == 'L': return factorial(n) if c == n else 0
    if F == 'S': return z(m)
    if F == 'C':
        supp = [k for k, mk in enumerate(m, 1) if mk]
        if n == 0 or len(supp) != 1: return 0
        d = supp[0]; j = m[d - 1]
        return phi(d) * d ** (j - 1) * factorial(j - 1)
    if F == 'P': return 2 ** c
    if F == 'Inv':
        r = 1
        for k, mk in enumerate(m, 1):
            r *= sum(comb(mk, 2 * p) * prod(range(1, 2 * p, 2)) * k ** p * t(k) ** (mk - 2 * p) for p in range(mk // 2 + 1))
        return r
    if F == 'End':
        return prod(sum(j * m[j - 1] for j in range(1, k + 1) if k % j == 0) ** mk for k, mk in enumerate(m, 1))
    if F == 'G':
        o = sum(mk * (k // 2) + comb(mk, 2) * k for k, mk in enumerate(m, 1))
        o += sum(m[i - 1] * m[j - 1] * gcd(i, j) for i in range(1, len(m) + 1) for j in range(i + 1, len(m) + 1))
        return 2 ** o
    if F == 'D':
        return 2 ** sum(m[i - 1] * m[j - 1] * gcd(i, j) for i in range(1, len(m) + 1) for j in range(1, len(m) + 1))


def mutate(F, m):
    v = formula(F, m)
    if MUT == F and sum(m) >= 2: return v + 1
    return v

MUT = None
if '--mutate' in sys.argv:
    MUT = sys.argv[sys.argv.index('--mutate') + 1]

# ---- 1. fixed points: formula vs brute force for every sigma in S_n ----
NMAX = 5
data = {}
for F, (gen, tr) in SPECIES.items():
    for n in range(0, LIMIT.get(F, NMAX) + 1):
        structs = gen(n)
        sset = set(structs)
        for s in permutations(range(n)):
            ok(all(tr(s, x) in sset for x in structs), f'{F} closure n={n}')
            fx = sum(1 for x in structs if tr(s, x) == x)
            m = ctype(s)
            ok(fx == mutate(F, m), f'{F} fix {m}: brute {fx} formula {formula(F, m)}')
            data.setdefault(F, {}).setdefault(n, {})[m] = fx
        # orbits (type counts) by literal orbit enumeration
        seen, orbits = set(), 0
        for x in structs:
            if x in seen: continue
            orbits += 1
            for s in permutations(range(n)):
                seen.add(tr(s, x))
        data[F].setdefault('types', {})[n] = orbits
        data[F].setdefault('labelled', {})[n] = len(structs)

# ---- 2. series: labelled and type series from Theorem 1.13 vs closed forms ----

def series_coeffs(expr_coeff, N):
    return [expr_coeff(n) for n in range(N + 1)]

# coefficient of x^n in 1/((1-x)(1-x^2)) is floor(n/2)+1 ; C~ = x/(1-x); P~ = 1/(1-x)^2 ; S~ = partitions
def partitions(n):
    p = [1] + [0] * n
    for k in range(1, n + 1):
        for i in range(k, n + 1):
            p[i] += p[i - k]
    return p[n]

closed_type = {'E': lambda n: 1, 'eps': lambda n: int(n >= 1), 'L': lambda n: 1, 'S': partitions,
               'C': lambda n: int(n >= 1), 'P': lambda n: n + 1, 'Inv': lambda n: n // 2 + 1}
closed_lab = {'C': lambda n: factorial(n - 1) if n else 0, 'P': lambda n: 2 ** n, 'eps': lambda n: n,
              'G': lambda n: 2 ** comb(n, 2), 'D': lambda n: 2 ** (n * n), 'End': lambda n: n ** n,
              'Inv': lambda n: sum(factorial(n) // (factorial(n - 2 * p) * 2 ** p * factorial(p)) for p in range(n // 2 + 1))}

for F in SPECIES:
    for n, row in data[F].items():
        if not isinstance(n, int): continue
        # Theorem 1.13 a): Z_F(x,0,0,...) coefficient n!*[x^n] = fix at identity
        idm = tuple([n] + [0] * (n - 1)) if n else ()
        ok(row[idm] == data[F]['labelled'][n], f'{F} Th1.13a n={n}')
        # Theorem 1.13 b): (1/n!) sum_sigma fix = number of orbits (Burnside)
        tot = sum(row[ctype(s)] for s in permutations(range(n)))
        ok(Q(tot, factorial(n)) == data[F]['types'][n], f'{F} Th1.13b n={n}')
        if F in closed_type: ok(closed_type[F](n) == data[F]['types'][n], f'{F} type count n={n}')
        if F in closed_lab: ok(closed_lab[F](n) == data[F]['labelled'][n], f'{F} labelled n={n}')

# Inv labelled = n![x^n] exp(x + x^2/2): check by recurrence a_n = a_{n-1} + (n-1) a_{n-2}
a = [1, 1]
for n in range(2, 12): a.append(a[-1] + (n - 1) * a[-2])
ok(all(closed_lab['Inv'](n) == a[n] for n in range(12)), 'Inv exp(x+x^2/2)')

# ---- 3. closed cycle-index forms as truncated multivariate series ----
# Represent series in x_1..x_N truncated at weight N: dict {m(tuple len N): Fraction}
N = 7

def mono_types(N):
    out = []
    def rec(k, rem, cur):
        if k > N:
            out.append(tuple(cur)); return
        for j in range(rem // k + 1):
            rec(k + 1, rem - j * k, cur + [j])
    rec(1, N, [])
    return out
TYPES = mono_types(N)

def weight(m): return sum(k * mk for k, mk in enumerate(m, 1))

def mul(A, B):
    C = {}
    for a, x in A.items():
        for b, y in B.items():
            c = tuple(i + j for i, j in zip(a, b))
            if weight(c) <= N: C[c] = C.get(c, 0) + x * y
    return C

def exp_series(L):  # exp of a series with zero constant term
    R = {tuple([0] * N): Q(1)}; term = dict(R)
    for i in range(1, N + 1):
        term = {k: v / i for k, v in mul(term, L).items()}
        for k, v in term.items(): R[k] = R.get(k, 0) + v
    return R

def var(k, power=1, coef=Q(1)):
    m = [0] * N; m[k - 1] = power
    return {tuple(m): coef}

def add(*Ss):
    R = {}
    for S in Ss:
        for k, v in S.items(): R[k] = R.get(k, 0) + v
    return R

def from_fix(F, cap):
    return {m: Q(formula(F, m), z(m)) for m in TYPES if weight(m) <= cap}

def agree(A, B, cap, msg):
    for m in TYPES:
        if weight(m) <= cap:
            ok(A.get(m, 0) == B.get(m, 0), f'{msg} at {m}')

ZE = exp_series(add(*[var(k, 1, Q(1, k)) for k in range(1, N + 1)]))
agree(from_fix('E', N), ZE, N, 'Z_E')
agree(from_fix('P', N), mul(ZE, ZE), N, 'Z_P = Z_E^2')
agree(from_fix('eps', N), mul(var(1), ZE), N, 'Z_eps')
ZC = add(*[var(d, j, Q(phi(d), d * j)) for d in range(1, N + 1) for j in range(1, N // d + 1)])
agree(from_fix('C', N), ZC, N, 'Z_C')
ZInv = exp_series(add(*[var(k, 1, Q(t(k), k)) for k in range(1, N + 1)], *[var(k, 2, Q(1, 2 * k)) for k in range(1, N // 2 + 1)]))
agree(from_fix('Inv', N), ZInv, N, 'Z_Inv')
ZS = {m: Q(1) for m in TYPES}
agree(from_fix('S', N), ZS, N, 'Z_S')

# ---- 4. fundamental transformation (Example 1.19) on [n] with natural order ----

def lr_min_blocks(lam):
    blocks, cur = [], None
    for u in lam:
        if cur is None or u < cur:
            cur = u
            blocks.append([u])
        else:
            blocks[-1].append(u)
    return blocks

def fund(lam):
    n = len(lam); p = [None] * n
    for b in lr_min_blocks(lam):
        for i, u in enumerate(b): p[u] = b[(i + 1) % len(b)]
    return tuple(p)

def fund_inv(p):
    cyc = []
    for c in cycles(p):
        i = c.index(min(c)); cyc.append(c[i:] + c[:i])
    cyc.sort(key=lambda c: -c[0])
    return tuple(u for c in cyc for u in c)

# the source's instance, with labels 1..9 shifted to 0..8
lam = tuple(x - 1 for x in (5, 9, 7, 3, 8, 1, 4, 6, 2))
tau = fund(lam)
expect = {}
for c in [(5, 9, 7), (3, 8), (1, 4, 6, 2)]:
    for i, u in enumerate(c): expect[u - 1] = c[(i + 1) % len(c)] - 1
ok(tau == tuple(expect[i] for i in range(9)), 'Example 1.19 instance')
for n in range(0, 8):
    for lam in permutations(range(n)):
        p = fund(lam)
        ok(fund_inv(p) == lam, f'fund inverse {lam}')
        k = len(lr_min_blocks(lam))
        ok(len(cycles(p)) == k, 'cycles = LR minima')
        kept = sum(1 for i in range(n - 1) if p[lam[i]] == lam[i + 1])
        ok(kept == n - k, f'kept arcs {lam}')
    ok(len({fund(l) for l in permutations(range(n))}) == factorial(n), f'fund bijective n={n}')

# naturality along increasing bijections, failure along some bijection for n>=2
for n in range(1, 6):
    for V in combinations(range(8), n):
        f = dict(zip(range(n), V))
        for lam in permutations(range(n)):
            # transport to V, apply fund relative to V's order (relabel through rank)
            lamV = tuple(f[u] for u in lam)
            rank = {v: i for i, v in enumerate(V)}
            pV = {v: V[fund(tuple(rank[w] for w in lamV))[rank[v]]] for v in V}
            ok(all(pV[f[u]] == f[fund(lam)[u]] for u in range(n)), 'naturality increasing')
    if n >= 2:
        bad = any(fund(tuple(s[u] for u in lam)) != conj(s, fund(lam))
                  for s in permutations(range(n)) for lam in permutations(range(n)))
        ok(bad, f'some bijection breaks naturality n={n}')

# obstruction: id is fixed by all of S_n while L[n] is a free orbit
for n in range(2, 6):
    idn = tuple(range(n))
    ok(all(conj(s, idn) == idn for s in permutations(range(n))), 'id fixed')
    ok(len({tuple(s[u] for u in idn) for s in permutations(range(n))}) == factorial(n), 'L free orbit')

# ---- 5. Figure 1.11 instance: sigma=(a b)(c d e) on Inv[{a..e}] ----
s = (1, 0, 3, 4, 2)  # a<->b, c->d->e->c
invs = SPECIES['Inv'][0](5)
seen, sizes = set(), []
for x in invs:
    if x in seen: continue
    orb, y = [], x
    while y not in orb:
        orb.append(y); y = conj(s, y)
    seen.update(orb); sizes.append(len(orb))
ok(len(invs) == 26, 'Inv[5] = 26')
ok(sorted(sizes) == [1, 1, 3, 3, 6, 6, 6], f'Inv[sigma] type {sorted(sizes)}')
fixed = sorted(x for x in invs if conj(s, x) == x)
ok(fixed == [(0, 1, 2, 3, 4), (1, 0, 2, 3, 4)], 'fixed involutions are id and (a b)')
# Figure 1.9 arithmetic
ok(sum(k * mk for k, mk in enumerate((3, 4, 0, 3, 2), 1)) == 33, 'Fig 1.9 points')
# Def 1.10 slip: an n-cycle has sigma_n = 1
ok(all(ctype(tuple(list(range(1, n)) + [0]))[n - 1] == 1 for n in range(1, 8)), 'n-cycle sigma_n=1')

print(f'{CHECKS[0]} checks, {len(FAIL)} failures')
for f in FAIL[:10]: print('FAIL', f)
sys.exit(1 if FAIL else 0)
