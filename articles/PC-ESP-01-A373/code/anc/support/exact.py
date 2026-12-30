"""Certified algebraic data, common evaluation kernel and restricted orbit map."""
from orbits import *
sys.path.insert(0,str(here.parent/'differentiation'))
from jets import R,M,fields,eye,ctx
import root,slacks
def flat(X):return [X[i,j]for i in range(X.nrows())for j in range(X.ncols())]
def approx(X):
 return np.array([float(t.mid())for t in flat(X)]).reshape(X.nrows(),X.ncols())
def mt(X):return X.transpose()
def ip(X,Y):return sum(x*y for x,y in zip(flat(X),flat(Y),strict=True))
def pd(Y):
 assert Y.nrows()==Y.ncols()
 root.pd(M(Y))
def branch(x,i):
 P,Q,S,B=slacks.construct(x,i)
 n=S.nrows();I=eye(n)
 return [P[0]+P[1],P[0]-P[1],Q[0]+Q[1],Q[0]-Q[1]],[2*b-I for b in B],S
def wordop(U):
 n=U[0].nrows()
 @lru_cache(None)
 def w(a):
  if not a:return eye(n)
  return U[a[0]]*w(a[1:])
 return w
def principal(X,rows,cols):
 return M([[X[int(i),int(j)]for j in cols]for i in rows])
def rankcols(T,n):
 # QR only proposes columns. The nonsingular arb matrix is the test.
 J=la.qr(approx(T),mode='economic',pivoting=True,check_finite=False)[2][:n]
 B=principal(T,range(T.nrows()),J)
 pd(mt(B)*B)
 return B
def kernels(cols,src):
 maps=[]
 for A,B,S in src:
  f,g=wordop(A),wordop(B)
  def make(f,g,S):
   @lru_cache(None)
   def ev(a,b):return f(a)*S*mt(g(b))
   return ev
  maps.append(make(f,g,S))
 ans=[]
 for j,(block,n) in enumerate(zip(cols,[9,9,8,8,17],strict=True)):
  L=[]
  for row in block:
   W=[]
   for ev in maps:
    for k in [0,1]:
     T=None
     for (a,b),z in row.items():
      p,q,s=action(a,b,0,0,k)
      v=ev(p,q)*(z*s)
      T=v if T is None else T+v
     W.extend(flat(T))
   L.append(W)
  U=rankcols(M(L),n)
  P=eye(len(block))-U*(mt(U)*U).inv()*mt(U)
  assert all(abs(v.rad())<R('1e-24')for v in flat(P))
  ans.append(P)
  log('genuine independent evaluations',j,n,'complement dimension',len(block)-n)
 return ans
def target(keys,x,beta):
 t=[((),()),((),(4,)),((0,),()),((0,),(0,)),((0,),(4,)),((1,),(0,))]
 k,p,e,r,d,z=fields(x[10:])
 c=[beta-k-d/2,-d/2,-p/2-e/2-r/4-z/4,e/2-r/4,-z/4,e/2+r/4]
 out=[R(0)for _ in keys]
 for (a,b),t0 in zip(t,c,strict=True):
  w,s=free.signed(a,b)
  assert s!=0
  out[keys.index(w)]+=t0*s
 return out
def tangent(src,omitted):
 # Free variation of the real state, followed by conjugation of measurement two and of each Bob observable.
 L=[]
 for A,B,S in src:
  f,g=wordop(A),wordop(B);n=S.nrows()
  dirs=[]
  for j in range(n):
   for i in range(j):
    h=M(n,n);h[i,j]=1;h[j,i]=-1
    dirs.append(h)
  T=[]
  for a,b in omitted:
   state=M(n,n);da=M(n,n);db=[M(n,n)for j in range(5)]
   for i,j,w in product(range(2),repeat=3):
    p,q,s=action(a,b,i,j,w)
    U=f(p);V=g(q)
    state+=(U*S*mt(V)+mt(U)*S*V)*s
    CA=S*mt(V)*mt(S)*s;CB=mt(S)*mt(U)*S*s
    # tr(CA dU), tr(CB dV) in each direction
    for m,h in enumerate(p):
     if h<2:continue
     W=f(p[m+1:])*CA*f(p[:m])
     da+=A[h]*W-W*A[h]
    for m,h in enumerate(q):
     W=g(q[m+1:])*CB*g(q[:m])
     db[h]+=B[h]*W-W*B[h]
   T.append(flat(state)+[ip(mt(Z),v)for Z in [da]+db for v in dirs])
  L.append(T)
 D=M([sum(z,[])for z in zip(*L,strict=True)])
 assert D.nrows()==18
 Y=rankcols(D,18)
 assert not Y.det().contains(0)
 log('18 independent stationary moments on omitted indices. Minor determinant',Y.det().str(8))
def setup():
 cols,X=dataset();keys,A=matrix(cols)
 x,h,_=root.prove()
 src=[branch(x,i) for i in range(3)]
 P=kernels(cols,src)
 O=json.loads((here/'omit.json').read_bytes())
 assert len(O)==len(set(O))==18 and all(type(q)==int and 0<=q<len(keys)for q in O)
 J=np.setdiff1d(np.arange(len(keys)),O)
 tangent(src,[keys[k]for k in O])
 b=target(keys,x,h.v)
 return X,A,P,b,J
def residual(X,A,P,b,marg='5e-12'):
 G=[]
 for M0,Pi in zip(X,P,strict=True):
  n=len(M0)
  W=M(M0)/R(1<<60)
  V=Pi*W*Pi
  Z=V+eye(n)-Pi-eye(n)*R(marg)
  ev,t=la.eigh(approx(Z))
  U=M(t.tolist())
  h=mt(U)*Z*U
  margins=[h[i,i]-sum(abs(h[i,j])for j in range(n)if i!=j) for i in range(n)]
  assert all(a>0 for a in margins)
  lo=min(a.lower() for a in margins)
  log('congruence strict diagonal lower',n,lo.str(8))
  assert lo>0
  G.extend(flat(V))
 log('compressed positivity, margin',marg)
 d=list(b)
 t=A.tocoo()
 for i,j,z in zip(t.row.tolist(),t.col.tolist(),t.data.tolist(),strict=True):
  d[j]-=G[i]*int(z)
 norm=sum(y*y for y in d).sqrt()
 log('L2 residual',norm.str(12))
 return d,norm
if __name__=='__main__':
 X,A,P,b,J=setup()
 d,norm=residual(X,A,P,b)
