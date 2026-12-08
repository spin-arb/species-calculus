"""Witness for library/laws/centraliser-cycle-index.md.
Finite exact checks over Q; computational evidence, not proofs.
Run: python3 witness.py  (writes nothing; print to stdout)."""
import sys, time
from fractions import Fraction as Fr
from ci import Ring, species, divisors
from solve import vertical_kernel

S = {
 'X+E2': ([(1, [('X',1)]), (1, [('E',2)])], 2),
 'X+X2': ([(1, [('X',1)]), (1, [('X',2)])], 2),
 'L+': ([(1, [('L+',0)])], 2),
 'X+C3': ([(1, [('X',1)]), (1, [('C',3)])], 3),
 'X+XE2': ([(1, [('X',1)]), (1, [('X',1),('E',2)])], 3),
 'X+3E3': ([(1, [('X',1)]), (3, [('E',3)])], 3),
 'X+E2+E3': ([(1, [('X',1)]), (1, [('E',2)]), (1, [('E',3)])], 2),
 'X+E2+E4': ([(1, [('X',1)]), (1, [('E',2)]), (1, [('E',4)])], 2),
 'X+X2+3C3': ([(1, [('X',1)]), (1, [('X',2)]), (3, [('C',3)])], 2),
 'X+X2+6E3': ([(1, [('X',1)]), (1, [('X',2)]), (6, [('E',3)])], 2),
}
fails = 0; checks = 0
def check(name, ok, info=''):
    global fails, checks
    checks += 1
    if not ok: fails += 1
    print(('PASS ' if ok else 'FAIL ') + name + (' | ' + info if info else ''), flush=True)

def setup(name, D, Dw, plethystic=True):
    terms, k = S[name]
    R = Ring(D, Dw + k - 1 + max(D))
    ZG = species(R, terms)
    if plethystic: P = R.phi_map(ZG)
    else:  # mutation M1: x_d -> Z_G(x_d) only (drops the higher Adams components)
        P = []
        for d in R.D:
            only1 = {e: c for e, c in ZG.items() if all(v == 0 for v in e[1:])}
            P.append(R.subst(only1, [R.var(d)] + [{}] * (R.n - 1)))
    return R, ZG, R.log_map(P), k

def mono(R, d, a=1):
    e = [0] * R.n; e[R.ix[d]] = a; return tuple(e)

# W1: exp(xi) = Phi_G, and plethystic components xi_d = psi_d xi_1, at D = Div(12)
for name in ['X+E2', 'X+C3', 'X+E2+E3']:
    R, ZG, xi, k = setup(name, divisors(12), 10)
    P = R.phi_map(ZG); E = R.exp_field(xi)
    check(f'W1 exp(log Phi) = Phi, {name}, D=Div(12), size<={R.N}', all(R.add(E[i], P[i], -1) == {} for i in range(R.n)))
    check(f'W1 xi_d = psi_d xi_1, {name}', all(R.add(xi[i], R.psi(xi[0], d), -1) == {} for i, d in enumerate(R.D)))

# W2: linear part (Dirichlet logarithm): [x_q] Z_xi = [x_q] Z_G at primes; differs at 4 for X+E2
for name in ['X+E2', 'X+C3', 'X+3E3', 'X+E2+E3', 'X+E2+E4']:
    R, ZG, xi, k = setup(name, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], 4)
    ok = all(xi[0].get(mono(R, q), 0) == ZG.get(mono(R, q), 0) for q in [2, 3, 5, 7, 11])
    check(f'W2 [x_q]Z_xi = [x_q]Z_G, q in 2,3,5,7,11, {name}', ok)
R, ZG, xi, k = setup('X+E2', [1, 2, 4], 4)
check('W2 composite: [x_4]Z_xi = -1/8 != 0 = [x_4]Z_G for X+E2 (Dirichlet log of 1 + 2^-s/2)', xi[0].get(mono(R, 4), 0) == Fr(-1, 8))

# W3: decoupled prime -> phi = w(z) solves the vertical PDE exactly (unconstrained kernel non-zero)
def residual(R, xi, ph, E):
    out = R.add(R.field(xi, ph), R.mul(ph, R.d(xi[0], 1)), -1)
    return {e: c for e, c in out.items() if R.wt(e) <= E}
for name, q in [('X+E2', 3), ('X+E2', 5), ('X+C3', 2), ('X+XE2', 3), ('L+', 2), ('L+', 3)]:
    R, ZG, xi, k = setup(name, [1, q], 16)
    w = {e: c for e, c in xi[0].items() if e[1] == 0}
    check(f'W3 decoupled at q={q}: phi = w(z) solves the PDE, {name}', residual(R, xi, w, 16 + k - 1) == {})

# W4: Lemma A: covered (G, q): no solution of the unconstrained C_q problem starts at the weight of w (= k);
# truncated kernels empty or with lowest weight rising with truncation.
for name, q in [('X+E2', 2), ('X+C3', 3), ('X+XE2', 2), ('X+3E3', 2), ('X+3E3', 3), ('X+E2+E3', 2), ('X+E2+E3', 3)]:
    lo = []
    for Dw in (14, 20):
        R, ZG, xi, k = setup(name, [1, q], Dw)
        nc, lows, _ = vertical_kernel(R, xi, k, Dw)
        lo.append(min(lows) if lows else None)
    ok = all(l is None or l > k for l in lo) and (lo[0] is None or lo[1] is None or lo[1] > lo[0])
    check(f'W4 Lemma A, S_q = 0 evidence, {name}, q={q}', ok, f'lowest weights at Dw 14, 20: {lo}')

# W5: composite orders (frozen rule, log.md attempt 4): lowest surviving weight of the constrained
# truncated kernel K_m rises from Dw to Dw+6, or the kernel is empty.
table = [('X+E2', 4), ('X+E2', 6), ('X+E2', 8), ('X+E2', 9), ('X+E2', 12), ('X+C3', 4), ('X+C3', 6), ('X+C3', 9),
         ('X+XE2', 6), ('X+3E3', 6), ('X+E2+E3', 6), ('X+X2', 6), ('L+', 4)]
for name, m in table:
    lo = []
    base = 14 if m in (8, 12) else 16
    for Dw in (base, base + 6):
        t = time.time()
        R, ZG, xi, k = setup(name, divisors(m), Dw)
        nc, lows, _ = vertical_kernel(R, xi, k, Dw, 'ideal', m)
        lo.append(min(lows) if lows else None)
    ok = lo[1] is None or (lo[0] is not None and lo[1] > lo[0])
    check(f'W5 K_m truncation rise, {name}, m={m}', ok, f'lowest weights at Dw {base}, {base+6}: {lo}')

# Mutations (each must be detected, i.e. the corresponding check must fail)
# M1: non-plethystic map (x_d -> Z_G(x_d)): X+E2 at q=2 becomes decoupled, w(z) solves -> Lemma A check would fail
R, ZG, xi, k = setup('X+E2', [1, 2], 14, plethystic=False)
w = {e: c for e, c in xi[0].items() if e[1] == 0}
check('M1 detected: non-plethystic map makes w(z) a solution at q=2 for X+E2', residual(R, xi, w, 14 + k - 1) == {})
R, ZG, xi, k = setup('X+E2', [1, 2], 14)
w = {e: c for e, c in xi[0].items() if e[1] == 0}
check('M1 control: with plethysm w(z) is not a solution at q=2 for X+E2', residual(R, xi, w, 14 + k - 1) != {})
# M2: drop the constraint phi(z, 0, ...) = 0 of Theorem 8 (decoupled X+X^2 at Div(6)): the solution w(z) of weight 2 appears
R, ZG, xi, k = setup('X+X2', divisors(6), 14)
nc, lows, _ = vertical_kernel(R, xi, k, 14, 'unconstrained')
check('M2 detected: unconstrained decoupled kernel at Div(6) has a solution of weight k = 2', bool(lows) and min(lows) == 2, f'lowest {lows[:4]}')
R, ZG, xi, k = setup('X+E2', [1, 2, 4], 4)
# M3: claim Dirichlet equality at composite 4 (would read [x_4]Z_xi = 0): refuted by W2 composite value
check('M3 detected: [x_4]Z_xi != [x_4]Z_G for X+E2', xi[0].get(mono(R, 4), 0) != 0)

print(f'{checks} checks, {fails} failures')
sys.exit(1 if fails else 0)
