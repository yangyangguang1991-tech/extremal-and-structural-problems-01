"""Ranks for the local shape of the deletion-constrained quantum set."""
from rigidity import *
import faces
def proof(items):
 normals,fixed=faces.check()
 tw,_=lift.functionals()
 N=sum(tw,[])
 assert len(faces.span(normals,30))==len(faces.span(N,30))==len(faces.span(N+normals,30))==13
 assert len(fixed)==11
 log('PASS 17 independent deletion normals. 11 normalized equal-score directions.')
 rows=[]
 for P,Q,S,T,G,B,L in items:
  I=eye(S.nrows());n=S.nrows();Z=M(n,n)
  A=[I]+P+Q;V=[I]+B
  cols=[2*a*S*b for b in V for a in A]
  rows.extend(list(t)for t in zip(*(flat(f) for f in cols)))
  for i in range(n):
   for j in range(i):
    k=M(n,n);k[i,j]=1;k[j,i]=-1
    rows.append([ip(S,(k*a-a*k)*S*b) if r>=3 else R(0)for b in V for r,a in enumerate(A)])
    for r in range(1,6):
     rows.append([ip(S,a*S*(k*b-b*k)) if y==r else R(0)for y,b in enumerate(V)for a in A])
 D=M(rows)
 log('homogeneous behavior differential',D.nrows(),D.ncols(),'last singular values (diagnostic)',la.svdvals(approx(D))[-6:])
 V=rankcols(mt(D),29)
 W=rankcols(mt(V),29)
 assert not W.det().contains(0)
 log('PASS unnormalized behavior differential rank at least 29. Minor',W.det().str(12))
if __name__=='__main__':
 x,h,_=root.prove()
 proof(nine(x,h))
