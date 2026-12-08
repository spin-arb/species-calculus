"""Cross-check: normal-form obstruction (lib.obstruction) against the certificate of prime-kernel-lines."""
import sys
from lib import *
sys.path.insert(0, os.path.join(HERE, '..', 'prime-kernel-lines'))
from batch import B
from control import Gvirt
N = 18
for q in (2, 3, 5):
    R = Ring((1, q), N)
    items = list(B.items()) + [('G_v', Gvirt)]
    for name, G in items:
        if name == 'G_v' and q != 3: continue
        Z = G(R) if callable(G) else species(R, G)
        if not any(e[1] for e in Z): continue
        k, w, obs = obstruction(R, Z, N // q)
        ob = next((i + 1 for i, o in enumerate(obs) if any(o)), None)
        cert = next((E for E in range(4, N + 1) if not certificate(G, q, E)[0]), None)
        print(q, name, 'first obstructed order', ob, 'certificate infeasible at E =', cert, 'AGREE' if (ob is None) == (cert is None) else 'DISAGREE', flush=True)
