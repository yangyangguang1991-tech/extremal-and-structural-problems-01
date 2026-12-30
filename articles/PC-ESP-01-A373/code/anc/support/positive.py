"""Rigorous right-inverse bound by a fixed-point Gram witness.
Only integer dot products are evaluated using binary64. Use classical BLAS.
For a platform-independent slower mode pass --int64.
"""
from exact import *
from fractions import Fraction as Q
from concurrent.futures import ThreadPoolExecutor
INT='--int64' in sys.argv
DT=np.int64 if INT else np.float64
def digits(P):
 out=[]
 for W in P:
  f=np.rint(approx(W)*2.**52).astype(np.int64)
  f=np.tril(f)+np.tril(f,-1).T
  assert np.max(abs(f))<=1<<52
  for i in range(len(f)):
   for j in range(len(f)):
    assert abs(W[i,j]*(1<<52)-R(int(f[i,j])))<1
  out.append([None]+[(np.sign(f)*((abs(f)>>(52-13*k))&(16383 if k==1 else 8191))).astype(DT)for k in range(1,5)])
  assert max(abs(v).max()for v in out[-1][1:])<=8192
 return out
def gram(x,y):
 if not INT:return x@y.T
 assert np.count_nonzero(np.triu(x,1))==np.count_nonzero(np.triu(y,1))==0
 n=len(x)
 out=np.empty((n,n),dtype=DT)
 def work(i):
  a=min(i+128,n)
  for j in range(0,n,192):
   b=min(j+192,n);c=min(a,b)
   out[i:a,j:b]=x[i:a,:c]@y[j:b,:c].T
 with ThreadPoolExecutor(4)as pool:list(pool.map(work,range(0,n,128)))
 return out
def exact_term(A,Z,k,l):
 m=A.shape[1]
 T=np.zeros((m,m),order='F',dtype=DT)
 t=0
 for z in Z:
  n=len(z[1]);a=A[t:t+n*n].tocsc().astype(DT);t+=n*n;u=a.T.tocsr()
  q=np.arange(n*n).reshape(n,n).T.ravel()
  assert (a[q]!=a).nnz==0
  s=np.flatnonzero(np.diff(a.indptr))
  def work(j):
   c=s[j:j+64]
   if INT:
    # Compute X Z_l by sparse integer multiplication, then multiply by Z_k on the left.
    w=u[c].reshape((len(c)*n,n)).tocsr()
    D=(w@z[l]).reshape(-1,n,n)
    C=(D.transpose(0,2,1).reshape(-1,n)@z[k].T).reshape(D.shape).transpose(0,2,1)
   else:
    X=u[c].toarray(order='C').reshape(-1,n,n)
    D=(X.reshape(-1,n)@z[l]).reshape(X.shape)
    C=(D.transpose(0,2,1).reshape(-1,n)@z[k]).reshape(X.shape).transpose(0,2,1)
   T[:,c]+=u@C.reshape(len(c),-1).T
  if INT:
   with ThreadPoolExecutor(4)as pool:list(pool.map(work,range(0,len(s),64)))
  else:
   for j in range(0,len(s),64):work(j)
 assert t==A.shape[0]
 assert np.array_equal(T,T.T)
 return T
def fixed(T,shift):
 # At most one grid unit per retained product, including signed shifts.
 F=np.empty(T.shape,dtype=np.int64)
 for i in range(0,len(F),128):
  y=T[i:i+128]
  assert np.max(abs(y)) < (1<<53)
  z=y.astype(np.int64)
  assert np.array_equal(y,z)
  if shift>=0:
   assert np.max(abs(z))<1<<(58-shift)
   z=z<<shift
  else:
   z=(z+(1<<(-1-shift)))>>(-shift)
  assert np.max(abs(z))<1<<58
  F[i:i+128]=z
 return F
def certify(A,P,J):
 A=A[:,J].tocsr()
 n=A.shape[1];assert n==5204
 a=[int(t)for t in abs(A).sum(axis=0).A1]
 assert max(a)<=5392 and (5392*8192)**2 < 1<<53
 S=sum(x*x for x in a)
 Z=digits(P)
 H=np.zeros((n,n),dtype=np.int64)
 log('integer dot implementation',DT,'sum squared column norms',S)
 for k,l in [(1,1),(1,2),(1,3),(1,4),(2,2),(2,3)]:
  C=fixed(exact_term(A,Z,k,l),38-13*(k+l))
  H+=C
  if k!=l:H+=C
  log('normal term',k,l,'max fixed-point entry',abs(C).max())
  del C
 assert np.array_equal(H,H.T)
 H[np.diag_indices(n)]-=1<<(38-14)
 # L is only a proposal. The following tests use its integer digits.
 L=la.cholesky(H.astype(float)/2.**38,lower=True,check_finite=False)
 assert np.max(abs(L))<255
 f=np.rint(L*2.**52).astype(np.int64)
 del L
 B=[None]+[(np.sign(f)*((abs(f)>>(60-20*k))&1048575)).astype(DT)for k in [1,2,3]]
 del f
 assert max(abs(v).max()for v in B[1:])<1<<20 and n*2**40<1<<53
 for k,l in [(1,1),(1,2),(1,3),(2,2)]:
  C=fixed(gram(B[k],B[l]),38+16-20*(k+l))
  H-=C
  if k!=l:H-=C.T
  log('witness term',k,l,'max fixed-point entry',abs(C).max())
  del C
 # Total of <= 16 integer matrices bounded by 2^58 each and a shift. No wrap.
 assert np.array_equal(H,H.T)
 m=int(abs(H).max())
 err=Q(10*S,1<<52)+Q((16+m)*n,1<<38)+Q(3*n*n,1<<44)
 bd=Q(1,1<<14)-err
 log('largest absolute fixed-point residual',m,'error <=',err,'lower >=',bd,float(bd))
 assert bd>Q(1,10**6)
 log('PASS normal matrix > 10^-6 I. Exact correction costs < 4*10^-12.')
 return bd
if __name__=='__main__':
 X,A,P,b,J=setup()
 d,norm=residual(X,A,P,b)
 assert norm<R('4e-15')
 certify(A,P,J)
