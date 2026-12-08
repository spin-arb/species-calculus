"""Exactly uniform isomorphism types from type-series recurrences.

For species expressions over 1, X, E, E_k, L, C, S with +, ., o (G[0] empty),
derivative, pointing and guarded recursion (type-generation's typegen objects),
this module gives, with no sum over the partitions of n:

  P = compile(F)            the sampler for F (Cartesian products are refused);
  P.count(n)                t_n = [x^n] F~(x), the number of isomorphism types;
  P.sample(n, pick)         a canonical term of a type of order n, each type with
                            probability exactly 1/t_n when pick(weights) returns
                            index i with probability weights[i]/sum(weights);
  P.build(term)             an F-structure on [n] of that type, in typegen's format.

The arithmetic is the Polya operator Phi_F(w) = Z_F(w(x), w(x^2), ...): a node
is evaluated at an argument w given by a context (G1, (G2, ... None)), meaning
w = Phi_G1(Phi_G2(... x)), and Phi_{F o G}(w) = Phi_F(Phi_G(w)).  Every operator
is a recurrence with nonnegative integer weights; the sampler chooses a term of
the recurrence with probability proportional to its weight.

Standard library only.  MUT holds names of deliberately wrong rules (witness).
"""
import sys
from math import gcd
sys.setrecursionlimit(1000000)

MUT = set()

def phi(d):
    return sum(1 for k in range(1, d + 1) if gcd(k, d) == 1)

def min_rotation(seq):
    if "cyc-no-canon" in MUT: return tuple(seq)
    k = len(seq)
    return min(tuple(seq[i:]) + tuple(seq[:i]) for i in range(k)) if k else ()

class NotRealised(Exception):
    pass

# ------------------------------------------------------------------ arguments
# ctx None: w = x.  ctx (G, rest): w = Phi_G evaluated at rest.
def arg_coef(ctx, m):
    if ctx is None: return 1 if m == 1 else 0
    return ctx[0].coef(ctx[1], m)

def arg_sample(ctx, m, pick):
    if ctx is None:
        assert m == 1
        return ("x",)
    return ctx[0].sample(ctx[1], m, pick)

def arg_build(ctx, t, fresh):
    if ctx is None: return next(fresh)
    return ctx[0].build(ctx[1], t, fresh)

def choose(pick, weights):
    i = pick(weights)
    assert weights[i] > 0
    return i

# ------------------------------------------------------------------ nodes
class Node:
    """coef(ctx, n): [x^n] Phi_node(w_ctx); memoised; unguarded recursion raises."""
    def __init__(self):
        self._memo = {}
    def coef(self, ctx, n):
        key = (ctx, n)
        m = self._memo
        if key in m:
            v = m[key]
            if v is None: raise RecursionError("unguarded recursion at %r" % (self,))
            return v
        m[key] = None
        v = self._coef(ctx, n)
        m[key] = v
        return v
    def d(self, star):
        raise NotRealised(type(self).__name__)

class Zero(Node):
    def _coef(self, ctx, n): return 0
    def sample(self, ctx, n, pick): raise ValueError("empty")
    def build(self, ctx, t, fresh): raise ValueError("empty")
    def d(self, star): return self

class One(Node):
    def _coef(self, ctx, n): return 1 if n == 0 else 0
    def sample(self, ctx, n, pick): return ("1",)
    def build(self, ctx, t, fresh): return ("1",)
    def d(self, star): return Zero()

class Atom(Node):            # X
    def _coef(self, ctx, n): return arg_coef(ctx, n)
    def sample(self, ctx, n, pick): return arg_sample(ctx, n, pick)
    def build(self, ctx, t, fresh): return ("X", arg_build(ctx, t, fresh))
    def d(self, star): return Map(lambda s, st=star: ("X", st), One(), "X'")

class Sum(Node):
    def __init__(self, F, G): super().__init__(); self.F, self.G = F, G
    def _coef(self, ctx, n): return self.F.coef(ctx, n) + self.G.coef(ctx, n)
    def sample(self, ctx, n, pick):
        ws = [self.F.coef(ctx, n), self.G.coef(ctx, n)]
        if "sum-swap" in MUT: ws = ws[::-1]
        i = choose(pick, ws)
        return ("+", i, (self.F, self.G)[i].sample(ctx, n, pick))
    def build(self, ctx, t, fresh):
        return ("+", t[1], (self.F, self.G)[t[1]].build(ctx, t[2], fresh))
    def d(self, star): return Sum(self.F.d(star), self.G.d(star))

def conv_terms(F, G, ctx, n):
    """[(i, f_i * g_{n-i})], evaluating the factor at the smaller index first and
    skipping the other when it is zero (so guarded recursion never loops)."""
    out = []
    for i in range(n + 1):
        if i <= n - i:
            a = F.coef(ctx, i)
            b = G.coef(ctx, n - i) if a else 0
        else:
            b = G.coef(ctx, n - i)
            a = F.coef(ctx, i) if b else 0
        out.append(a * b)
    return out

class Prod(Node):
    def __init__(self, F, G): super().__init__(); self.F, self.G = F, G
    def _coef(self, ctx, n): return sum(conv_terms(self.F, self.G, ctx, n))
    def sample(self, ctx, n, pick):
        i = choose(pick, conv_terms(self.F, self.G, ctx, n))
        return (".", self.F.sample(ctx, i, pick), self.G.sample(ctx, n - i, pick))
    def build(self, ctx, t, fresh):
        return (".", self.F.build(ctx, t[1], fresh), self.G.build(ctx, t[2], fresh))
    def d(self, star):
        right = Zero() if "leibniz-left-only" in MUT else Prod(self.F, self.G.d(star))
        return Map(lambda s: s[2], Sum(Prod(self.F.d(star), self.G), right), "Leibniz")

class Comp(Node):            # F o G, G[empty] = empty
    def __init__(self, F, G): super().__init__(); self.F, self.G = F, G
    def _coef(self, ctx, n):
        if n >= 1:     # at n = 0 the check itself could recurse (P = X + E2(P))
            assert self.G.coef(ctx, 0) == 0, "substitution needs G[empty] = empty"
        return self.F.coef((self.G, ctx), n)
    def sample(self, ctx, n, pick): return self.F.sample((self.G, ctx), n, pick)
    def build(self, ctx, t, fresh): return ("o", self.F.build((self.G, ctx), t, fresh))
    def d(self, star):
        inner = Star("chain")
        def glue(s, inner=inner):        # ('.', ('o', f with inner), g with star)
            return ("o", replace(s[1][1], inner, s[2]))
        return Map(glue, Prod(Comp(self.F.d(inner), self.G), self.G.d(star)), "chain")

class Map(Node):
    """Same counts and terms as N; structures mapped by f (a natural isomorphism)."""
    def __init__(self, f, N, name=""): super().__init__(); self.f, self.N, self.name = f, N, name
    def _coef(self, ctx, n): return self.N.coef(ctx, n)
    def sample(self, ctx, n, pick): return self.N.sample(ctx, n, pick)
    def build(self, ctx, t, fresh): return self.f(self.N.build(ctx, t, fresh))
    def d(self, star): return Map(self.f, self.N.d(star), self.name + "'")

class Rec(Node):
    def __init__(self, name): super().__init__(); self.name = name; self.body = None; self._d = {}
    def _coef(self, ctx, n): return self.body.coef(ctx, n)
    def sample(self, ctx, n, pick): return self.body.sample(ctx, n, pick)
    def build(self, ctx, t, fresh): return self.body.build(ctx, t, fresh)
    def d(self, star):
        if star not in self._d:
            R = Rec(self.name + "'")
            self._d[star] = R
            R.body = self.body.d(star)
        return self._d[star]
    def __repr__(self): return "Rec(%s)" % self.name

class Set(Node):
    """E (k None) or E_k.  Multisets of argument types.
    k None:  n e_n = sum_{l>=1} sum_m m a_m e_{n-lm}           (x d/dx log)
    k fixed: j e_{n,j} = sum_{l=1..j} sum_m a_m e_{n-lm, j-l}   (u d/du log)"""
    def __init__(self, k=None): super().__init__(); self.k = k; self._t = {}
    def _terms(self, ctx, n, j):
        out = []
        for l in range(1, (n if j is None else min(j, n)) + 1):
            for m in range(1, n // l + 1):
                if j is None:
                    r = self.e(ctx, n - l * m, None)
                    a = arg_coef(ctx, m) if r else 0
                    wgt = a * r if "set-no-m" in MUT else m * a * r
                else:
                    if "setk-l1" in MUT and l > 1: continue
                    r = self.e(ctx, n - l * m, j - l)
                    a = arg_coef(ctx, m) if r else 0
                    wgt = a * r
                out.append((wgt, l, m))
        return out
    def e(self, ctx, n, j):
        key = (ctx, n, j)
        if key not in self._t:
            if n == 0: v = 1 if j in (None, 0) else 0
            elif j == 0: v = 0
            else:
                self._t[key] = None
                v = sum(w for w, _, _ in self._terms(ctx, n, j)) // (n if j is None else j)
            self._t[key] = v
        v = self._t[key]
        if v is None: raise RecursionError("unguarded recursion in E")
        return v
    def _coef(self, ctx, n): return self.e(ctx, n, self.k)
    def sample(self, ctx, n, pick):
        out, j = [], self.k
        while n > 0:
            ts = self._terms(ctx, n, j)
            if "set-sample-no-m" in MUT and j is None:   # counts intact, sampling weights wrong
                ts = [(w // m, l, m) for w, l, m in ts]
            w, l, m = ts[choose(pick, [w for w, _, _ in ts])]
            t = arg_sample(ctx, m, pick)
            out += [t] * l
            n -= l * m
            if j is not None: j -= l
        assert j in (None, 0)
        return ("E", tuple(sorted(out)))
    def build(self, ctx, t, fresh):
        return ("E", tuple(arg_build(ctx, x, fresh) for x in t[1]))
    def d(self, star):
        if self.k == 0: return Zero()
        return Map(lambda s, st=star: ("E", tuple(s[1]) + (st,)), Set(None if self.k is None else self.k - 1), "E'")

class Seq(Node):
    """L: l_n = sum_m a_m l_{n-m}."""
    def _terms(self, ctx, n):
        out = []
        for m in range(1, n + 1):
            r = self.coef(ctx, n - m)
            out.append((arg_coef(ctx, m) * r if r else 0, m))
        return out
    def _coef(self, ctx, n):
        return 1 if n == 0 else sum(w for w, _ in self._terms(ctx, n))
    def sample(self, ctx, n, pick):
        out = []
        while n > 0:
            ts = self._terms(ctx, n)
            w, m = ts[choose(pick, [w for w, _ in ts])]
            out.append(arg_sample(ctx, m, pick))
            n -= m
        return ("L", tuple(out))
    def build(self, ctx, t, fresh):
        return ("L", tuple(arg_build(ctx, x, fresh) for x in t[1]))
    def d(self, star):
        if "L-der-end" in MUT:
            return Map(lambda s, st=star: ("L", tuple(s[1][1]) + tuple(s[2][1]) + (st,)), Prod(Seq(), Seq()), "L'")
        return Map(lambda s, st=star: ("L", tuple(s[1][1]) + (st,) + tuple(s[2][1])), Prod(Seq(), Seq()), "L'")

class Cyc(Node):
    """C:  n c_n = sum_{d | n} phi(d) rho_{n/d},  rho_s = sum_m m a_m l_{s-m}
    (rho = x w'/(1-w): sequences whose first entry carries a marked atom)."""
    def __init__(self): super().__init__(); self.L = Seq()
    def _rho_terms(self, ctx, s):
        out = []
        for m in range(1, s + 1):
            r = self.L.coef(ctx, s - m)
            a = arg_coef(ctx, m) if r else 0
            out.append(((a if "cyc-no-point" in MUT else m * a) * r, m))
        return out
    def _d_terms(self, ctx, n):
        out = []
        for d in range(1, n + 1):
            if n % d: continue
            rho = sum(w for w, _ in self._rho_terms(ctx, n // d))
            out.append(((1 if "cyc-no-phi" in MUT else phi(d)) * rho, d))
        return out
    def _coef(self, ctx, n):
        if n == 0: return 0
        return sum(w for w, _ in self._d_terms(ctx, n)) // n
    def sample(self, ctx, n, pick):
        ds = self._d_terms(ctx, n)
        _, d = ds[choose(pick, [w for w, _ in ds])]
        s = n // d
        ms = self._rho_terms(ctx, s)
        if "cyc-sample-no-point" in MUT:       # counts intact, choice of first bead unweighted
            ms = [(w // m, m) for w, m in ms]
        _, m = ms[choose(pick, [w for w, _ in ms])]
        first = arg_sample(ctx, m, pick)
        rest = self.L.sample(ctx, s - m, pick)[1]
        word = (first,) + rest
        return ("C", min_rotation(word * d))
    def build(self, ctx, t, fresh):
        return ("C", tuple(arg_build(ctx, x, fresh) for x in t[1]))
    def d(self, star):
        return Map(lambda s, st=star: ("C", (st,) + tuple(s[1])), Seq(), "C'")

def perm_of_cycles(s):
    """('o', ('E', (('C', seq), ...))) -> ('S', pairs): S = E o C."""
    pairs = []
    for c in s[1][1]:
        seq = c[1]
        for i in range(len(seq)): pairs.append((seq[i], seq[(i + 1) % len(seq)]))
    return ("S", tuple(pairs))

def Perm():
    return Map(perm_of_cycles, Comp(Set(None), Cyc()), "S=E(C)")

class Star:
    """A fresh label for the point added by a derivative."""
    __slots__ = ("tag",)
    def __init__(self, tag): self.tag = tag
    def __repr__(self): return "*" + str(self.tag)

def replace(s, old, new):
    if s is old: return new
    if isinstance(s, tuple): return tuple(replace(x, old, new) for x in s)
    return s

# ------------------------------------------------------------------ from typegen
def compile(F, T, memo=None):
    """Translate a typegen expression into a sampler node."""
    if memo is None: memo = {}
    if id(F) in memo: return memo[id(F)]
    c = lambda G: compile(G, T, memo)
    if isinstance(F, T.Rec):
        R = Rec(F.name); memo[id(F)] = R; R.body = c(F.body); return R
    if isinstance(F, T.One): N = One()
    elif isinstance(F, T.Xs): N = Atom()
    elif isinstance(F, T.Ek): N = Set(F.k)
    elif isinstance(F, T.Ls): N = Seq()
    elif isinstance(F, T.Cs): N = Cyc()
    elif isinstance(F, T.Ss): N = Perm()
    elif isinstance(F, T.Sum): N = Sum(c(F.F), c(F.G))
    elif isinstance(F, T.Prod): N = Prod(c(F.F), c(F.G))
    elif isinstance(F, T.Comp): N = Comp(c(F.F), c(F.G))
    elif isinstance(F, T.Der):
        # typegen's Der labels its point with F.star; reuse it so structures match
        N = Map(lambda s: ("d", s), c(F.F).d(F.star), "d")
    elif isinstance(F, T.Point):
        st = Star("point")
        def pt(s, st=st):           # ('.', ('X', v), f with st)  ->  ('p', f[st := v], v)
            v = s[1][1]
            return ("p", replace(s[2], st, v), v)
        N = Map(pt, Prod(Atom(), c(F.F).d(st)), "X.F'")
    elif isinstance(F, T.Cart):
        raise NotRealised("cartesian product: the type series of FxG is not a function of the type series of F and G")
    else:
        raise NotRealised(type(F).__name__)
    memo[id(F)] = N
    return N

class Sampler:
    def __init__(self, F, T):
        self.F, self.T, self.N = F, T, compile(F, T)
    def count(self, n):
        for k in range(n + 1): self.N.coef(None, k)   # bottom-up keeps recursion shallow
        return self.N.coef(None, n)
    def sample(self, n, pick):
        if not self.count(n): raise ValueError("no structures of order %d" % n)
        return self.N.sample(None, n, pick)
    def build(self, term, n=None):
        """An F-structure on [n] of the sampled type, normalised by typegen transport."""
        it = iter(range(10 ** 9))
        s = self.N.build(None, term, it)
        used = next(it)
        return self.F.transport(s, {i: i for i in range(used)})

def rng_pick(rng):
    def pick(ws):
        r = rng.randrange(sum(ws))
        for i, w in enumerate(ws):
            if r < w: return i
            r -= w
    return pick
