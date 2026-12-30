"""Rank witnesses, exact local inequivalence, tangents, omitted-coordinate compatibility."""
from words import *
from geometry import calc,jr
def between(items):
 for a,(S,A,B) in enumerate(items):
  n=S.nrows();I=eye(n)
  for b,(T,C,D) in enumerate(items[:a+1]):
   m=T.nrows();J=eye(m)
   for u,v in [(A,C),(B,D)]:
    def extend(a,I):
     if len(a)==4:return a+[I-a[0]-a[1],I-a[2]-a[3]]
     return a+[I-x for x in a]
    # Row of the map sending an unknown matrix X to U X-X V
    d=[(i,j) for i,j in product(range(n),range(m))]
    r=[[(x[i,k] if j==l else R(0))-(y[l,j] if i==k else R(0)) for k,l in d[int(a==b):]] for x,y in zip(extend(u,I),extend(v,J),strict=True) for i,j in d]
    Z=M(r);pd(Z.transpose()*Z-eye(Z.ncols())*R('1e-9'))
 print('90 tests passed for the local intertwiner equations')
def variations(S,A,B):
 n=S.nrows();Z=M(n,n);c=[Z for _ in A];d=[Z for _ in B]
 for i,j in product(range(n),repeat=2):
  U=M(n,n);U[i,j]=1
  yield U,c,d
  if i<=j:continue
  U[j,i]=-1
  yield Z,[Z,Z]+[U*x-x*U for x in A[2:]],d
  for h,y in enumerate(B):
   l=d.copy();l[h]=U*y-y*U
   yield Z,c,l
def dot(A,B):return (A.transpose()*B).trace()
def binary(A,B):
 return [eye(A[0].nrows())]+A,[eye(A[0].nrows())]+B
def weights(items,N):
 Z=[];D=[]
 for S,A,B in items:
  R0,C=binary(A,B)
  z=[dot(S,a*S*b) for b,a in product(C,R0)]
  assert abs(z[0]-1)<R('1e-50')
  Z.append(z)
  for dS,dA,dB in variations(S,A,B):
   Y=M(S.nrows(),S.nrows())
   D.append([dot(S,(da*S+2*a*dS)*b+a*S*db) for b,db in zip(C,[Y]+dB) for a,da in zip(R0,[Y]+dA)])
 W=M([[1]*9]+(M([[int(v) for v in row] for row in N.tolist()])*M(Z).transpose()).tolist())
 for i,r in enumerate([8,9,8,9]):
  Q=M([row for k,row in enumerate(W.tolist()) if k==0 or (k-1)//8!=i])
  print('released row, rank lower bound, minor', [6,7,10,24][i],r,fmt(minor(Q,r)))
 # Changing two weights inside one orbit preserves J and F but violates a raw deletion row.
 assert any(W[i,0]-W[i,1]<0 for i in range(1,33))
 print('negative control passed: the twirled constraints alone do not pin down weights')
 print('affine minor',fmt(minor(W,9)),'tangent minor',fmt(minor(M(D),29)))
 assert len(D)==200
 # exact sign of each row, and no admissible transversal plane vector
 v,w=[jr(Z[i])[1:] for i in [0,4]]
 for i in range(4):
  for j in range(i):
   assert not (v[i]*w[j]-v[j]*w[i]).contains(0)
 print('all six two-row minors of the support plane are nonzero')
def dword(S,A,B,dS,dA,dB,w):
 a,b=w;U=S;V=dS
 for j in reversed(b):V=V*B[j]+U*dB[j];U=U*B[j]
 for i in reversed(a):V=A[i]*V+dA[i]*U;U=A[i]*U
 return dot(S,V)+dot(dS,U)
def translate(w):
 for flag in range(8):
  z=w;f=1
  for k in range(3):
   if (flag>>k)&1:z,s=trans(z,k);f*=s
  yield z,f
def check_tangent(parts,keys,O):
 G=[]
 for S,P,Q in parts:
  A,B=letters(P,Q)
  for dS,dP,dQ in variations(S,P,Q):
   U,_=letters(dP,dQ);V=[2*x for x in dQ]
   G.append([sum(f*dword(S,A,B,dS,U,V,w) for w,f in translate(keys[o])) for o in O])
 M0=M(G);q=minor(M0,18)
 print('omitted-coordinate derivative determinant',fmt(q))
def tests(parts,keys,O):
 S=list(nine(parts));between(S)
 N,_,_=calc()
 weights(S,N)
 check_tangent(parts,keys,O)
if __name__=='__main__':
 t,beta,K,parts=proof()
 keys,_,O=expansion(read()[0])
 tests(parts,keys,O)