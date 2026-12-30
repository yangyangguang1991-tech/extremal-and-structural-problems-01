"""Certified ranks for the evaluation space and for the untwirled equality case."""
from exact import *
import lift
import liftcheck as lc
def nine(x,h):
 lc.m.co=fields(x[10:])
 lc.m.beta=h.v
 items=[]
 for i,labels in enumerate([[0,1,4,6],[0,2,4,5],[0]]):
  X=slacks.construct(x,i)
  items.extend(lc.m.stage(X,c)for c in labels)
 for i,u in enumerate(items):
  for j,v in enumerate(items[:i+1]):
   for A,B in zip(lc.groups(u),lc.groups(v)):lc.comm(A,B,i==j)
 log('PASS both local algebras irreducible and inequivalent across representatives. 90 tests.')
 return items
def measure(C):
 H=[];E=[]
 for P,Q,S,_,_,B,_ in C:
  I=eye(S.nrows()); A=[I]+P+Q
  H.append([ip(S,u*S*v)for v in [I]+B for u in A])
  E.append((wordop([P[0]+P[1],P[0]-P[1],Q[0]+Q[1],Q[0]-Q[1]]),wordop([2*b-I for b in B]),S))
 tw,_=lift.functionals()
 V=[[R(1)]*9]
 for f in sum(tw,[]):
  V.append([sum(s*R(int(k.numerator))/int(k.denominator) for s,k in zip(t,f,strict=True))for t in H])
 Y=M(V);log('weights',la.svdvals(approx(Y)))
 W=rankcols(mt(Y),9)
 log('weights determinant',W.det().str(12))
 assert not W.det().contains(0)
 return E
def check(E):
 cols,_=dataset()
 V=sum(cols,[])+[{action(a,b,0,0,1)[:2]:s*action(a,b,0,0,1)[2]for (a,b),s in q.items()}for q in cols[-1]]
 W=sorted(set().union(*V));assert len(W)==len(V)==610 and W[0]==((),())
 U=sp.csr_matrix([[z.get(w,0)for w in W]for z in V],dtype=np.int64)
 D=U@U.T
 assert min(D.diagonal())>0 and D.nnz==610
 log('PASS all 610 word polynomials span the 610 raw words')
 F=M([[t for f,g,S in E for t in flat(f(a)*S*mt(g(b)))]for a,b in W])
 assert F.ncols()==68
 for j in range(9):
  def mult(a,b):
   if j<4:return free.reduceA((j,)+a),b
   return a,free.reduceB((j-4,)+b)
  L=[i for i,t in enumerate(W)if mult(*t) in W]
  T=mt(principal(F,L,range(68)))
  log('left multiply',j,'choices',len(L),'min singular (diagnostic only)',la.svdvals(approx(T))[-1])
  B=rankcols(T,68)
  assert not B.det().contains(0)
  log('PASS rank 68',j)
if __name__=='__main__':
 x,h,_=root.prove()
 C=nine(x,h)
 E=measure(C)
 check(E)
