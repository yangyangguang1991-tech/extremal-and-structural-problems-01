"""Second lower bound for the normal matrix, using a posteriori error analysis.
Requires classical binary64 matrix products (round-to-nearest, FMA permitted)."""
from words import *
def normup(Y):
 assert Y.size<=5204**2 and np.isfinite(Y).all()
 # All nonzero entries lie between 2^-110 and 2^100 in the calculations below.
 return R(float(np.sum(Y*Y))).sqrt()*R('1.00001')
def assemble(A,Z,absolute):
 n=A.shape[1]
 H=np.zeros((n,n))
 o=0
 for z in Z:
  r=len(z);T=A[o:o+r*r].T.tocsr().astype(float);o+=r*r
  if absolute:z=abs(z);T=abs(T)
  assert (T-T[:,np.arange(r*r).reshape(r,r).T.ravel()]).nnz==0
  for a in range(0,n,64):
   l=min(64,n-a)
   X=T[a:a+l].toarray().reshape(l,r,r)
   Y=(z@X)@z
   H[a:a+l,:]+=(T@Y.reshape(l,-1).T).T
 assert o==A.shape[0]
 return H
def normal(A,P,O):
 A=A[:,[k for k in range(A.shape[1]) if k not in O]].tocsr()
 n=A.shape[1];assert n==5204 and max(abs(A.data))<=16
 cnt=int(np.diff(A.tocsc().indptr).max())
 S2=sum(int(y)**2 for y in abs(A).sum(axis=0).A1);assert S2==837125028
 Z=[]
 for p in P:
  z=np.rint(num(p)*2**52)*2.**-52
  assert np.max(abs(z))<=1 and len(z)<=152
  assert all(abs(v-R(float(w)))<R(2)**-52 for v,w in zip(p.entries(),z.flat,strict=True))
  Z.append(z)
 # absolute majorant for all paths, including both dense products, one sparse and five additions
 u=R(2)**-53
 rho=(2*(304+cnt)+12)*u*2
 raw=normup(assemble(A,Z,True))
 err0=4*S2*u+rho*raw/(1-rho)
 print('column support',cnt,'majorant',fmt(raw),'assembly error bound',fmt(err0))
 H=assemble(A,Z,False)
 shift=2.**-14
 L=la.cholesky(H-np.eye(n)*shift,lower=True)
 assert np.max(abs(L))<256
 L=np.rint(L*2.**42)*2.**-42
 # || |L| |L|^T ||_F <= ||L||_F^2
 scale=normup(L)**2
 err1=2*(2*n+1)*u*scale
 err2=8*u*(normup(H)+2*scale+1)
 H[np.diag_indices(n)]-=shift
 for a in range(0,n,128):H[a:a+128]-=L[a:a+128]@L.T
 rem=normup(H)
 bound=R(shift)-err0-err1-err2-rem
 print('witness scale',fmt(scale),'Gram error bound',fmt(err1),'additions',fmt(err2),'remainder',fmt(rem))
 print('normal matrix strictly above',fmt(bound,15))
 assert bound>R('1e-6')
if __name__=='__main__':normal(*evaluate_all()[:3])