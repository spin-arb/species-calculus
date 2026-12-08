"""Certificates over a batch (exploratory, then frozen in witness.py)."""
import sys, time
from fractions import Fraction as Fr
from cert import certificate, rho
X=('X',1)
def E(n): return ('E',n)
def C(n): return ('C',n)
B = {
 'X+E2+E4': [(1,[X]),(1,[E(2)]),(1,[E(4)])],
 'X+E2+X.C3': [(1,[X]),(1,[E(2)]),(1,[X,C(3)])],
 'X+E2+X2.C3': [(1,[X]),(1,[E(2)]),(1,[X,X,C(3)])],
 'X+E2+E5': [(1,[X]),(1,[E(2)]),(1,[E(5)])],
 'X+E2+C4': [(1,[X]),(1,[E(2)]),(1,[C(4)])],
 'X+E2+E2.E3': [(1,[X]),(1,[E(2)]),(1,[E(2),E(3)])],
 'X+E2+X.E4': [(1,[X]),(1,[E(2)]),(1,[X,E(4)])],
 'X+E2+E6': [(1,[X]),(1,[E(2)]),(1,[E(6)])],
 'X+C3+E4': [(1,[X]),(1,[C(3)]),(1,[E(4)])],
 'X+C3+X2.E2': [(1,[X]),(1,[C(3)]),(1,[X,X,E(2)])],
 'X+E3+C4': [(1,[X]),(1,[E(3)]),(1,[C(4)])],
}
if __name__ == "__main__":
  Emax = int(sys.argv[1])
  for q in (2,3,5):
      for name,G in B.items():
          res=None
          for Ew in range(4, Emax+1):
              ok,k,w,f,_ = certificate(G,q,Ew)
              nd = any(e[1] for e in f)
              if not nd: res='decoupled'; break
              if not ok: res='INFEASIBLE at E=%d'%Ew; break
          else: res='consistent through E=%d'%Emax
          f1 = {e[0]:c for e,c in f.items() if e[1]==1}
          e1 = min(f1) if f1 else None
          print(q, name, 'k=%d rho=%s ord f1=%s'%(k,rho(w,k),e1), res, flush=True)
