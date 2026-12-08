"""Exploratory bounded search (not part of the witness; needs the z3-solver package).

Looks for an n x n matrix over N[t], entries of t-degree <= D with coefficients <= C, whose
characteristic polynomial is x^(n-4) * P10(x) * (x^2 + t)   (target 'plus', section 4.1 of the record), or
x^(n-6) * P10(x) * (x^4 - t^2)                            (target 'full'), or
P1(x) * (x^2 - t^2), survivor #1's target                (target 'ctrl1', positive control),
P10(x) = x^2 - (3 + t + t^2) x + (2 + t + 3t^2), with the diagonal fixed to the given JSON list of
coefficient lists. Constraints: every elementary symmetric function e_k(A) (sum of principal k x k minors,
Leibniz expansion) equals its target coefficientwise. 'unsat' means no matrix in the box with that diagonal.
Usage: python solver_search.py n D C plus|full TIMEOUT_S '[[..],..]'
"""
import sys, itertools, z3
n=int(sys.argv[1]); D=int(sys.argv[2]); C=int(sys.argv[3]); target=sys.argv[4]
# target det(I - zA) coefficients as polys in t: list over z-power of list over t-power
# P10 (x^2 + t):  x^4 - c1 x^3 + (c2+t) x^2 - c1 t x + c2 t ; char poly x^(n-4) * that
c1=[3,1,1]; c2=[2,1,3]
def padd(a,b):
    r=[0]*max(len(a),len(b))
    for i,x in enumerate(a): r[i]+=x
    for i,x in enumerate(b): r[i]+=x
    return r
def shift(a,k): return [0]*k+a
def neg(a): return [-x for x in a]
if target=='plus':
    cp=[[1],neg(c1),padd(c2,[0,1]),neg(shift(c1,1)),shift(c2,1)]  # coefficients of x^4, x^3, ..., x^0
elif target=='ctrl1':  # P1 (x^2 - t^2), survivor #1's certificate must be found
    a1=[1,2,1]; a2=[0,0,3]
    cp=[[1],neg(a1),padd(a2,[0,0,-1]),shift(a1,2),neg(shift(a2,2))]
elif target=='full':  # P10 (x^4 - t^2)
    cp=[[1],neg(c1),c2,[0],[0,0,-1],shift(c1,2),neg(shift(c2,2))]
cp=cp+[[0]]*(n-len(cp)+1)
# e_k(A) = (-1)^k * coefficient of x^{n-k}
e=[[ (x if k%2==0 else -x) for x in cp[k]] for k in range(n+1)]
s=z3.Solver()
V=[[[z3.Int(f'a{i}{j}_{d}') for d in range(D+1)] for j in range(n)] for i in range(n)]
for i in range(n):
    for j in range(n):
        for d in range(D+1):
            s.add(V[i][j][d]>=0, V[i][j][d]<=C)
def pm(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            r[i+j]=r[i+j]+x*y
    return r
def det(S):
    # Leibniz
    tot=None
    for p in itertools.permutations(range(len(S))):
        sg=1
        for a in range(len(p)):
            for b in range(a+1,len(p)):
                if p[a]>p[b]: sg=-sg
        prod=[1]
        for a in range(len(p)): prod=pm(prod,V[S[a]][S[p[a]]])
        prod=[sg*x for x in prod]
        tot=prod if tot is None else padd(tot,prod)
    return tot
for k in range(1,n+1):
    acc=None
    for S in itertools.combinations(range(n),k):
        d=det(S); acc=d if acc is None else padd(acc,d)
    tgt=e[k]+[0]*(len(acc))
    for i in range(len(acc)):
        s.add(z3.simplify(acc[i])==tgt[i])
import json
diag=json.loads(sys.argv[6])
for i in range(n):
    dd=diag[i]+[0]*(D+1)
    for d in range(D+1): s.add(V[i][i][d]==dd[d])

s.set('timeout', int(sys.argv[5])*1000)
r=s.check(); print(r)
if r==z3.sat:
    m=s.model()
    print([[ [m.eval(V[i][j][d]).as_long() for d in range(D+1)] for j in range(n)] for i in range(n)])
