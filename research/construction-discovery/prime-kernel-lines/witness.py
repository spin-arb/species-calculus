"""Witness for library/laws/centraliser-prime-kernel.md (checks frozen before the first run)."""
import sys, time
from fractions import Fraction as Fr
from cert import certificate, nu_xi, rho
from ci import Ring, species
from conj import conjugate, fixed_counts
from control import Gvirt
from batch import B

fails = 0; n = 0
def check(name, cond):
    global fails, n
    n += 1
    if not cond: fails += 1
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)

t0 = time.time()
# W1 Proposition E: restriction of the virtual conjugate, rho, non-decoupling
R = Ring((1, 3), 20)
ZG = Gvirt(R)
check('W1a Z_{G_v}|{1,3} = x1 + x1^2/2 + x1 x3 through size 20', ZG == {(1, 0): 1, (2, 0): Fr(1, 2), (1, 1): 1})
R8 = Ring(tuple(range(1, 9)), 8)
bad = fixed_counts(R8, Gvirt(R8))
check('W1b G_v is not genuine (negative fixed-point count through size 8)', any(m < 0 for e, m in bad))
# W2 Theorem A (ii)=>(i) instance: phi = w(z + y) solves the S_3 equation exactly through weight 30
R, xi = nu_xi(Gvirt, 3, 30)
f, wy = xi[0], xi[1]
w = {e: c for e, c in f.items() if e[1] == 0}
zy = R.add(R.var(1), R.var(3))
phi = R.subst(w, [zy, R.var(3)])
res = R.add(R.add(R.mul(f, R.d(phi, 1)), R.mul(wy, R.d(phi, 3))), R.mul(phi, R.d(f, 1)), -1)
check('W2 phi = w(z+y) lies in S_3(G_v) through weight 30', all(R.wt(e) > 30 for e in res))
check('W2b f is not decoupled for G_v (y-terms in Z_xi)', any(e[1] for e in f))
# W3 certificates (Proposition C): every non-decoupled pair of the batch is infeasible by E <= 26
for q in (2, 3, 5):
    for name, G in B.items():
        verdict = None
        for E in range(4, 27):
            ok, k, wz, fz, _ = certificate(G, q, E)
            if not any(e[1] for e in fz): verdict = 'decoupled'; break
            if not ok: verdict = E; break
        if verdict != 'decoupled':
            check('W3 %s at q=%d: rho=%s != 0, certificate infeasible at E=%s' % (name, q, rho(wz, k), verdict), isinstance(verdict, int) and rho(wz, k) != 0)
# W4 controls: consistent where S_q != 0
G0 = [(1, [('X', 1)]), (1, [('E', 2)])]
check('W4a X+E2 at q=3 (decoupled) consistent at E=24', certificate(G0, 3, 24)[0])
check('W4b X+E2+C4 at q=3 (decoupled) consistent at E=24', certificate(B['X+E2+C4'], 3, 24)[0])
check('W4c G_v at q=3 (not decoupled, rho=1) consistent at E=30', certificate(Gvirt, 3, 30)[0])
# W5 mutations, each must be detected
G = B['X+E2+E4']
check('W5 M1 (drop w(y)d_y) detected: X+E2+E4 at q=3 becomes consistent at E=12', certificate(G, 3, 12, drop_wy=True)[0])
check('W5 M2 (omit weight E-1 unknowns) detected: G_v becomes infeasible at E=14', not certificate(Gvirt, 3, 14, top=2)[0])
# W6 fresh pairs, never run before this witness was frozen: rule = certificate infeasible at some E <= 30
X = ('X', 1)
fresh = {('X+E2+X.C5', 5): [(1, [X]), (1, [('E', 2)]), (1, [X, ('C', 5)])],
         ('X+E2+E7', 7): [(1, [X]), (1, [('E', 2)]), (1, [('E', 7)])],
         ('X+E2+X.E2.C3', 3): [(1, [X]), (1, [('E', 2)]), (1, [X, ('E', 2), ('C', 3)])],
         ('X+C3+E2.E2', 2): [(1, [X]), (1, [('C', 3)]), (1, [('E', 2), ('E', 2)])]}
for (name, q), G in fresh.items():
    Rq = Ring((1, q), 10); Zq = species(Rq, G)
    nd = any(e[1] for e in Zq)
    verdict = None
    for E in range(4, 31):
        ok, k, wz, fz, _ = certificate(G, q, E)
        if not ok: verdict = E; break
    check('W6 %s at q=%d: not decoupled, rho=%s, certificate infeasible at E=%s' % (name, q, rho(wz, k), verdict), nd and verdict is not None and rho(wz, k) != 0)
# W7 (frozen after W6 ran, before its own first run): every other prime <= 7 for the W6 species,
# certificate infeasible at some E <= 30 wherever G is not decoupled
for (name, q0), G in fresh.items():
    for q in (2, 3, 5, 7):
        if q == q0: continue
        Rq = Ring((1, q), 10); Zq = species(Rq, G)
        if not any(e[1] for e in Zq): continue
        verdict = None
        for E in range(4, 31):
            ok, k, wz, fz, _ = certificate(G, q, E)
            if not ok: verdict = E; break
        check('W7 %s at q=%d: not decoupled, certificate infeasible at E=%s' % (name, q, verdict), verdict is not None)
print('%d checks, %d failures, %.0fs' % (n, fails, time.time() - t0))
sys.exit(1 if fails else 0)
