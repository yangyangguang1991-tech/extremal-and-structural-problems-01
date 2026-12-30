"""Independent reduction, reference representation, coefficient map, projections and margins."""
from isolate import *
import json,scipy.linalg as la,scipy.sparse as sparse
from collections import Counter
from functools import lru_cache
from itertools import product
def trans(W,k):
 a,b=W
 if k==0:return (a,tuple([2,3,0,1,4][v] for v in b)),(-1)**a.count(1)
 if k==1:return (a,tuple([1,0,3,2,4][v] for v in b)),(-1)**a.count(3)
 if k==2:return (tuple([2,3,0,1][v] for v in a),tuple([0,2,1,3,4][v] for v in b)),(-1)**sum(v<4 for v in b)
 return (a[::-1],b[::-1]),1
def multiply(X,Y):
 a,b=X;c,d=Y
 if a and c and a[-1]//2==c[0]//2:
  a=a[:-1]+(a[-1]^(c[0]&1),);c=c[1:]
 while b and d and b[-1]==d[0]:b=b[:-1];d=d[1:]
 return a+c,b+d
def orbit(x,cache={}):
 if x not in cache:
  seen={x:1};stack=[x];ok=True
  while stack:
   u=stack.pop()
   for k in range(4):
    v,f=trans(u,k);g=seen[u]*f
    if v in seen:ok &= seen[v]==g
    else:stack.append(v);seen[v]=g
  h=min(seen)
  for v,s in seen.items():cache[v]=(h,s*seen[h] if ok else 0)
 return cache[x]
def read():
 raw=json.loads((src/'core.json').read_text())
 assert raw['D']==2**60
 blocks=[];X=[]
 for j,(T,x) in enumerate(raw['blocks']):
  assert len(T)==len(x)==[79,77,75,75,152][j]
  assert all(len(v)==len(x) and all(type(y)==int for y in v) for v in x)
  assert x==list(map(list,zip(*x)))
  L=[]
  for row in T:
   w={(tuple(a),tuple(b)):c for c,a,b in row}
   assert len(w)==len(row)
   for (a,b),u in w.items():
    assert type(u)==int and u and len(a)+len(b)<=5
    assert all(type(h)==int and 0<=h<4 for h in a) and all(type(h)==int and 0<=h<5 for h in b)
    assert all(i//2!=j//2 for i,j in zip(a,a[1:])) and all(i!=j for i,j in zip(b,b[1:]))
   for k,s in enumerate([(1,1,1),(1,1,-1),(-1,-1,1),(-1,-1,-1),(1,-1)][j]):
    assert {trans(z,k)[0]:trans(z,k)[1]*v for z,v in w.items()}=={z:s*v for z,v in w.items()}
   L.append(w)
  blocks.append(L);X.append(M(x)/2**60)
 partner=[{trans(a,2)[0]:v*trans(a,2)[1] for a,v in w.items()} for w in blocks[-1]]
 C=sum(blocks,[])+partner;W=sorted(set().union(*C))
 assert len(W)==len(C)==610 and W[0]==((),())
 V=np.array([[q.get(w,0) for w in W] for q in C],dtype=np.int64)
 assert np.max(abs(V))<=32
 G=V@V.T;assert np.count_nonzero(G)==610 and min(np.diag(G))>0
 print('610 orthogonal nonzero rows')
 return blocks,X,W,M(V.tolist())
def expansion(blocks):
 T=[];rows=0
 for L in blocks:
  for v in L:
   for w in L:
    b=Counter()
    for x,i in v.items():
     a=trans(x,3)[0]
     for y,j in w.items():
      k,f=orbit(multiply(a,y));b[k]+=f*i*j
    T.extend((rows,k,m) for k,m in b.items() if m)
    rows+=1
 keys=sorted({k for _,k,_ in T})
 ind={k:r for r,k in enumerate(keys)}
 A=sparse.coo_matrix(([m for _,_,m in T],([u for u,k,m in T],[ind[k] for u,k,m in T])),shape=(rows,len(keys)),dtype=np.int64).tocsr()
 assert A.nnz==191868 and A.shape==(46524,5222)
 assert max(map(lambda k:len(k[0])+len(k[1]),keys))<=10
 q=json.loads((src/'omit.json').read_text());assert len(q)==len(set(q))==18 and all(type(i)==int and 0<=i<len(keys) for i in q)
 print('All ordered products reduced',A.shape,A.nnz,'distinct signed orbits before pruning',len(orbit.__defaults__[0]))
 return keys,A,q
def nine(parts):
 for (S,A,B),ms in zip(parts,[[0,1,4,6],[0,2,4,5],[0]]):
  assert not S.det().contains(0)
  S=S/(S.transpose()*S).trace().sqrt()
  I=eye(S.nrows())
  for k in ms:
   a=A[:];b=B[:]
   if k&4:a=a[2:]+a[:2];b=[I-b[i] for i in (0,2,1,3)]+[b[4]]
   if k&2:a[0],a[1]=a[1],a[0];b=b[2:4]+b[:2]+b[4:]
   if k&1:a[2],a[3]=a[3],a[2];b=[b[i] for i in [1,0,3,2,4]]
   yield S,a,b
def letters(A,B):
 return [A[0]+A[1],A[0]-A[1],A[2]+A[3],A[2]-A[3]],[2*t-eye(t.nrows()) for t in B]
def num(H):return np.array([[float(x.mid()) for x in row] for row in H.tolist()])
def independent(T,r):
 k=la.qr(num(T).T,pivoting=True,mode='r')[1][:r].tolist()
 rows=T.tolist();return M([rows[i] for i in k])
def minor(T,r):
 A=independent(T,r)
 B=independent(A.transpose(),r)
 d=B.det();assert not d.contains(0)
 return d
def evaluate_words(W,parts):
 D=[]
 for S,A,B in nine(parts):
  X,Y=letters(A,B)
  Q=[]
  for a,b in W:
   U=S
   for i in reversed(a):U=X[i]*U
   for i in reversed(b):U=U*Y[i]
   Q.append(U.entries())
  D+=list(map(list,zip(*Q)))
 E=M(D);assert E.nrows()==68
 for k,l in enumerate([378,346,378,346,210,210,210,210,258]):
  t=((k,),()) if k<4 else ((),(k-4,))
  I=[i for i,w in enumerate(W) if multiply(t,w) in W]
  assert len(I)==l
  U=M([[row[j] for j in I] for row in D]);d=minor(U,68)
  print('left multiplication',k,l,fmt(d,5))
 return E
def kernels(E,V):
 Y=E*V.transpose()
 P=[];o=0
 for n,r in zip([79,77,75,75,152,152],[9,9,8,8,17,17]):
  T=independent(M([row[o:o+n] for row in Y.tolist()]),r)
  G=T*T.transpose()
  pd(M(G));P.append(eye(n)-T.transpose()*G.inv()*T);o+=n
 print('evaluation via all nine representatives, PASSED')
 return P[:-1]
def target(keys,t,beta):
 from geometry import jr
 # Each raw probability is expanded first, without the six-moment conversion.
 u=t[10:];coef={}
 for j in range(30):
  w=[R(int(k==j)) for k in range(30)]
  a,*f=jr(w);c=beta*w[0]-a-sum(y*z for y,z in zip(u,f))
  m,k=divmod(j,5)
  A=[((),1)] if k==0 else [((i,),(-1 if k in (2,4) and i%2 else 1)) for i in ([0,1] if k<=2 else [2,3])]
  B=[()] if not m else [(),(m-1,)]
  for (x,i),y in product(A,B):
   key,s=orbit((x,y))
   if s:coef[key]=coef.get(key,R(0))+s*i*c/(len(A)*len(B))
 assert len(coef)==6 and set(coef)<=set(keys)
 return [coef.get(k,R(0)) for k in keys]
def margins(P,X,A,b):
 V=[]
 for p,x in zip(P,X):
  g=p*x*p;n=g.nrows()
  h=g+eye(n)-p-eye(n)*R('5e-12')
  # A Cholesky inverse only proposes the congruence. Verify every row.
  D=M(la.inv(la.cholesky(num(h),lower=True)).tolist())
  Z=D*h*D.transpose()
  assert inf(Z-eye(n))<R('0.01')
  print('preconditioned gap matrix distance from I',n,fmt(inf(Z-eye(n)),6))
  V+=g.entries()
 A=A.tocsr()
 for i,y in enumerate(V):
  for k in range(A.indptr[i],A.indptr[i+1]):
   j=int(A.indices[k]);b[j]-=y*int(A.data[k])
 e=sum(t*t for t in b).sqrt()
 print('residual',fmt(e,24));assert e<R('3.527e-15')
def evaluate_all():
 t,f,K,parts=proof()
 B,X,W,V=read()
 keys,A,O=expansion(B)
 E=evaluate_words(W,parts)
 P=kernels(E,V)
 margins(P,X,A,target(keys,t,f))
 return A,P,O,parts,keys
if __name__=='__main__':evaluate_all()
