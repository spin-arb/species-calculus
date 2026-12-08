"""SAT encoding of involutive braided beta on A x A, |A| = a (possibly degenerate).

beta(x, y) = (sigma_x(y), tau_y(x)).  Variables S[x][y][v] <=> sigma_x(y) = v and
T[y][x][u] <=> tau_y(x) = u, each one-hot.  Involution: beta(beta(p)) = p.  Braid:
(b x 1)(1 x b)(b x 1) = (1 x b)(b x 1)(1 x b) on every triple, with one-hot auxiliary
letters for the intermediate words.  Statements (C1, D1, D2, F, T) are encoded negated,
with relabelling symmetry breaking only, and solved with CaDiCaL through python-sat.

Usage: ybsat.py count A            enumerate all labelled solutions (validation)
       ybsat.py refute STMT A [nobraid] [solver=NAME]   try to refute STMT at size A (UNSAT = holds)
Independent of the dependency's census.c and witness.py.
"""
import itertools
import sys
import time

from pysat.solvers import Solver
from pysat.card import CardEnc, EncType


class Enc:
    def __init__(self, a, braid=True, involution=True):
        self.a = a
        self.n = 0
        self.cl = []
        A = range(a)
        self.S = [[[self.new() for v in A] for y in A] for x in A]
        self.T = [[[self.new() for u in A] for x in A] for y in A]
        for x in A:
            for y in A:
                self.exactly_one(self.S[x][y])
                self.exactly_one(self.T[y][x])
        if involution:
            for x, y, u, v in itertools.product(A, repeat=4):
                # beta(x,y) = (u,v)  ->  beta(u,v) = (x,y)
                pre = [-self.S[x][y][u], -self.T[y][x][v]]
                self.cl.append(pre + [self.S[u][v][x]])
                self.cl.append(pre + [self.T[v][u][y]])
        if braid:
            for x, y, z in itertools.product(A, repeat=3):
                self.braid_triple(x, y, z)

    def new(self):
        self.n += 1
        return self.n

    def exactly_one(self, lits):
        self.cl.append(list(lits))
        for i in range(len(lits)):
            for j in range(i + 1, len(lits)):
                self.cl.append([-lits[i], -lits[j]])

    def const(self, c):
        """a one-hot letter fixed to the constant c (as a list of literals or None)."""
        return ("c", c)

    def letter(self):
        v = [self.new() for _ in range(self.a)]
        self.exactly_one(v)
        return ("v", v)

    def is_(self, L, i):
        """list of literals whose conjunction means L = i; None if impossible."""
        if L[0] == "c":
            return [] if L[1] == i else None
        return [L[1][i]]

    def apply(self, P, Q):
        """beta applied to the pair of letters (P, Q); returns the new pair of letters."""
        R1, R2 = self.letter(), self.letter()
        for i in range(self.a):
            ci = self.is_(P, i)
            if ci is None:
                continue
            for j in range(self.a):
                cj = self.is_(Q, j)
                if cj is None:
                    continue
                pre = [-l for l in ci + cj]
                for k in range(self.a):
                    self.cl.append(pre + [-self.S[i][j][k], R1[1][k]])
                    self.cl.append(pre + [-self.T[j][i][k], R2[1][k]])
        return R1, R2

    def braid_triple(self, x, y, z):
        c = self.const
        # left: (b x 1), (1 x b), (b x 1)
        p, q = self.apply(c(x), c(y)); r = c(z)
        q, r = self.apply(q, r)
        p, q = self.apply(p, q)
        L = (p, q, r)
        # right: (1 x b), (b x 1), (1 x b)
        p = c(x); q, r = self.apply(c(y), c(z))
        p, q = self.apply(p, q)
        q, r = self.apply(q, r)
        R = (p, q, r)
        for X, Y in zip(L, R):
            for i in range(self.a):
                self.cl.append([-X[1][i], Y[1][i]])

    # ---- derived quantities -------------------------------------------------
    def arc(self, x, y):
        """fresh literal <=> beta(x, y) = (x, y)."""
        v = self.new()
        s, t = self.S[x][y][x], self.T[y][x][y]
        self.cl += [[-v, s], [-v, t], [v, -s, -t]]
        return v

    def unary(self, lits):
        """c[k] <=> sum(lits) >= k, k = 0..len, both directions (sequential DP)."""
        prev = [None]  # prev[k] for k>=1; >=0 is true
        top = self.new(); self.cl.append([top])
        prev = [top]
        for i, x in enumerate(lits):
            cur = [top]
            for k in range(1, i + 2):
                v = self.new()
                a_ = prev[k] if k < len(prev) else None  # >=k among first i
                b_ = prev[k - 1]                           # >=k-1 among first i
                # v <-> a_ or (x and b_)
                if a_ is not None:
                    self.cl.append([-a_, v])
                self.cl.append([-x, -b_, v])
                self.cl.append([-v] + ([a_] if a_ is not None else []) + [x])
                self.cl.append([-v] + ([a_] if a_ is not None else []) + [b_])
                cur.append(v)
            prev = cur
        return prev  # length len(lits)+1

    def differ(self, U, V):
        """clauses forcing the unary counters U, V (same length) to differ."""
        ds = []
        for k in range(1, len(U)):
            d = self.new()  # d -> U[k] xor V[k]
            self.cl += [[-d, U[k], V[k]], [-d, -U[k], -V[k]]]
            ds.append(d)
        self.cl.append(ds)

    def decode(self, model):
        pos = set(l for l in model if l > 0)
        a = self.a
        sig = [[next(v for v in range(a) if self.S[x][y][v] in pos) for y in range(a)] for x in range(a)]
        tau = [[next(u for u in range(a) if self.T[y][x][u] in pos) for x in range(a)] for y in range(a)]
        return {(x, y): (sig[x][y], tau[y][x]) for x in range(a) for y in range(a)}


# ---- independent plain-Python checks on a decoded beta -------------------------
def is_involutive_braided(b, a):
    for p in b:
        if b[b[p]] != p:
            return False
    def B1(w):
        u, v = b[(w[0], w[1])]; return (u, v, w[2])
    def B2(w):
        u, v = b[(w[1], w[2])]; return (w[0], u, v)
    for w in itertools.product(range(a), repeat=3):
        if B1(B2(B1(w))) != B2(B1(B2(w))):
            return False
    return True


def stats(b, a):
    arcs = {(x, y) for x in range(a) for y in range(a) if b[(x, y)] == (x, y)}
    dout = [sum((x, y) in arcs for y in range(a)) for x in range(a)]
    din = [sum((y, x) in arcs for y in range(a)) for x in range(a)]
    sig = lambda x, y: b[(x, y)][0]
    tau = lambda y, x: b[(x, y)][1]
    C1 = all(dout[x] == dout[y] for (x, y) in arcs)
    D1 = all(d >= 1 for d in dout) and all(d >= 1 for d in din)
    D2 = dout == din
    F = all((sig(x, z) == x) == ((x, z) in arcs) == (tau(z, x) == z)
            for x in range(a) for z in range(a))
    T = all(any(tau(x, z) == x for z in range(a)) and any(sig(x, z) == x for z in range(a))
            for x in range(a))
    return dict(C1=C1, D1=D1, D2=D2, F=F, T=T)


def negate(e, stmt):
    """add the negation of stmt, up to relabelling, to encoding e."""
    a = e.a
    if stmt == "C1":            # some arc 0 -> 1 with d+(0) != d+(1)  (loops are trivial)
        e.cl.append([e.arc(0, 1)])
        U = e.unary([e.arc(0, y) for y in range(a)])
        V = e.unary([e.arc(1, y) for y in range(a)])
        e.differ(U, V)
    elif stmt.startswith("C1case"):   # C1case:i:j  arc 0 -> 1, d+(0) = i, d+(1) = j (i != j)
        _, i, j = stmt.split(":"); i, j = int(i), int(j)
        e.cl.append([e.arc(0, 1)])
        U = e.unary([e.arc(0, y) for y in range(a)])
        V = e.unary([e.arc(1, y) for y in range(a)])
        for W, c in ((U, i), (V, j)):
            e.cl.append([W[c]])
            if c + 1 < len(W):
                e.cl.append([-W[c + 1]])
    elif stmt == "D1out":       # vertex 0 has no out-arc
        for y in range(a):
            e.cl.append([-e.arc(0, y)])
    elif stmt == "D1in":        # vertex 0 has no in-arc
        for y in range(a):
            e.cl.append([-e.arc(y, 0)])
    elif stmt == "D2":          # d+(0) != d-(0)
        U = e.unary([e.arc(0, y) for y in range(a)])
        V = e.unary([e.arc(y, 0) for y in range(a)])
        e.differ(U, V)
    elif stmt == "Fsig":        # sigma_0(z) = 0 but no arc 0 -> z; WLOG z in {0, 1}
        z = e.new()  # z selector: z true means z=1, else z=0
        for zz, lit in ((0, -z), (1, z)):
            # lit -> sigma_0(zz)=0 and not arc
            e.cl.append([-lit, e.S[0][zz][0]])
            e.cl.append([-lit, -e.T[zz][0][zz]])
    elif stmt == "Ftau":        # tau_z(0) = z but no arc 0 -> z; WLOG z in {0, 1}
        z = e.new()
        for zz, lit in ((0, -z), (1, z)):
            e.cl.append([-lit, e.T[zz][0][zz]])
            e.cl.append([-lit, -e.S[0][zz][0]])
    elif stmt == "Ttau":        # 0 not in image of tau_0
        for zz in range(a):
            e.cl.append([-e.T[0][zz][0]])
    elif stmt == "Tsig":        # 0 not in image of sigma_0
        for zz in range(a):
            e.cl.append([-e.S[0][zz][0]])
    # mutations (controls): statements that are false, so the solver must say SAT
    elif stmt == "MUT-noarc01":  # some solution with no arc 0 -> 1 exists (true for a >= 2)
        e.cl.append([-e.arc(0, 1)])
    elif stmt == "MUT-d2":       # an arc 0 -> 1 with d+(0) = 2 (true for a >= 2: id on 2 letters + ...)
        e.cl.append([e.arc(0, 1)])
        U = e.unary([e.arc(0, y) for y in range(a)])
        e.cl.append([U[2]]); e.cl.append([-U[3]] if a >= 3 else [U[0]])
    else:
        raise SystemExit("unknown statement " + stmt)


def count(a):
    e = Enc(a)
    n = 0
    t0 = time.time()
    with Solver(name="cadical195", bootstrap_with=e.cl) as s:
        prim = [v for x in range(a) for y in range(a) for v in e.S[x][y]] + \
               [v for y in range(a) for x in range(a) for v in e.T[y][x]]
        primset = set(prim)
        while s.solve():
            m = s.get_model()
            b = e.decode(m)
            assert is_involutive_braided(b, a), "decoded model fails independent check"
            n += 1
            s.add_clause([-l for l in m if abs(l) in primset and l > 0])
    print(f"count a={a}: {n} labelled solutions ({time.time()-t0:.1f}s; vars {e.n}, clauses {len(e.cl)})", flush=True)
    return n


def refute(stmt, a, braid=True, solver="cadical195", assume=()):
    e = Enc(a, braid=braid)
    if "F" in assume:  # add F as clauses: sound only at sizes where F has been decided (UNSAT of Fsig, Ftau)
        for x in range(a):
            for z in range(a):
                e.cl += [[-e.S[x][z][x], e.T[z][x][z]], [e.S[x][z][x], -e.T[z][x][z]]]
    negate(e, stmt)
    t0 = time.time()
    with Solver(name=solver, bootstrap_with=e.cl) as s:
        r = s.solve()
        dt = time.time() - t0
        if r:
            b = e.decode(s.get_model())
            ok = is_involutive_braided(b, a)
            print(f"refute {stmt} a={a} braid={braid} solver={solver} assume={assume}: SAT ({dt:.1f}s); model braided+involutive={ok}; stats={stats(b, a)}", flush=True)
            print("  beta =", sorted(b.items()), flush=True)
        else:
            print(f"refute {stmt} a={a} braid={braid} solver={solver} assume={assume}: UNSAT ({dt:.1f}s; vars {e.n}, clauses {len(e.cl)})", flush=True)
    return r


if __name__ == "__main__":
    if sys.argv[1] == "count":
        count(int(sys.argv[2]))
    elif sys.argv[1] == "refute":
        opts = sys.argv[4:]
        solver = next((o.split("=", 1)[1] for o in opts if o.startswith("solver=")), "cadical195")
        assume = tuple(o.split("=", 1)[1] for o in opts if o.startswith("assume="))
        refute(sys.argv[2], int(sys.argv[3]), braid=("nobraid" not in opts), solver=solver, assume=assume)
