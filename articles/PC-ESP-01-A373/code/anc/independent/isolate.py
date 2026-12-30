"""Independent proof via matrix sign and a Sylvester derivative. No original solver imports."""
import os,sys,itertools,time
for env in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):os.environ[env]='1'
if not __debug__:raise RuntimeError('Do not disable assertions')
from flint import arb as R, arb_mat as M,ctx
from pathlib import Path
import numpy as np
ctx.prec=640
here=Path(__file__).resolve().parent
src=here.parent/'support'
C=[R('0.'+x) for x in """
3601196388063386522989976069 1658347225917432998132726349 9219251502127528260427434182 3880495199683085106577839920
4100576231791551646422572763 2738213701150914546000179701 1019244742255536856471715115 9314431847326401174494057438
7646279171527316382076453125 1299058561729745820334808788 0226302045851718108258642273 3103013376141347222469585219
6338160545630336091009353002 1477344944724636316854613947""".split()]
def eye(n):return M([[int(i==j) for j in range(n)] for i in range(n)])
def maximum(w):return max(x.abs_upper() for x in w)
def inf(A):return maximum(sum(abs(x) for x in row) for row in A.tolist())
def fmt(x,n=13):return x.str(n)
def pd(A): # leading principal minors by symmetric elimination, no pivoting
 for i in range(A.nrows()):
  assert A[i,i]>0,(i,A[i,i])
  for j in range(i+1,A.nrows()):
   v=A[j,i]/A[i,i]
   for k in range(j,A.nrows()):
    A[k,j]=A[j,k]=A[j,k]-v*A[i,k]
class J(dict):
 # coefficient of a monomial in the second-order Taylor polynomial
 __array_priority__=-100
 def __init__(self,a=0,i=None):
  super().__init__(a if isinstance(a,dict) else {():R(a)})
  if i is not None:self[(i,)]=R(1)
 def __add__(self,b):
  out=J(self)
  for t,v in J(b).items():out[t]=out.get(t,0)+v
  return out
 __radd__=__add__
 def __neg__(self):return J({k:-v for k,v in self.items()})
 def __sub__(self,b):return self+-J(b)
 def __rsub__(self,b):return -self+b
 def __mul__(self,b):
  out=J()
  for i,v in self.items():
   for j,w in J(b).items():
    if len(i)+len(j)>2:continue
    k=tuple(sorted(i+j));out[k]=out.get(k,0)+v*w
  return out
 __rmul__=__mul__
 def __truediv__(self,b):
  b=J(b);a=1/b[()];d=(b-b[()])*a
  return self*((1-d+d*d)*a)
def mat(a):return np.array([[J(v) for v in row] for row in a],dtype=object)
def proj(l):
 x=mat([l]);t=(x@x.T)[0,0];return x.T@x/t if t[()]>0 else x.T@x
def data(t):
 u,v,w,z,c,q,r,s,g,h,a,b,f,k=[J(x,i) for i,x in enumerate(t)]
 for S,l in [
 (mat([[1,0,0],[v,w,0],[0,0,z]]),[[0,1,1],[0,1,-1],[1,-u,0],[0,0,1]]),
 (mat([[1,0],[0,c]]),[[0,1],[0,0],[1,1],[1,-1]]),
 (mat([[1,0,0,0],[0,1,0,0],[-r,r,s,0],[r,r,0,s]]),[[0,0,1,0],[0,0,0,1],[1,0,q,-q],[0,1,-q,-q]])]:
  n=len(S);I=mat(np.eye(n,dtype=int).tolist())
  P=list(map(proj,l));X,Y=P[:2],P[2:]
  A=sum(P)
  H=[]
  # Assemble each coefficient by differencing the score on scalar 0/1 responses
  for y in range(-1,5):
   D=int(y==4);p=A/4;x=p*D;d=I*D
   e=sum((X[i] if y!=2*i+j else Y[j]) for i,j in itertools.product(range(2),repeat=2))/4
   m=sum((Y[1-j] if y!=2*i+j else X[1-i]) for i,j in itertools.product(range(2),repeat=2))/8
   L=4*x-d-4*e+(2*e+d-3*x)*a+(3*e+2*m+d-4*x)*b+(p+3*e-m+d-4*x)*f+(I-4*p+4*e)*k
   if y==-1:L0=L
   else:L=L-L0
   H.append((S.T@L@S)/np.trace(S.T@S))
  yield S,P,H
def coeff(A,k=()):return M([[x.get(k,0) for x in row] for row in A])
def spectral(A,expected):
 n=A.nrows();I=eye(n);V=(A+A.transpose()).mid()/2;C=V;prev=R(10)
 # Scalar sign Newton converges monotonically in modulus after its first iteration.
 for _ in range(35):
  V=(V+V.inv())/2
  e=inf(V*V-I)
  if e<R('1e-160'):break
  if _>8 and e<R('1e-12') and e>R('1e-155'):
   if e>=prev*R('0.1'):break
  prev=e
 assert e<R('1e-12'),e
 # sign(C) is bounded using the residual. In mixed C,A eigenbases,
 # |sign(a)-sign(c)| <= 2*|a-c|/gap(C). The Frobenius bound follows.
 W=V+M(n,n,[R(0,e)]*(n*n))
 pd(C*W-eye(n)*R('1e-7'))
 error=inf(A-C)*n
 assert error<R('1e-8')
 W=W+M(n,n,[R(0,2*error*10**7)]*(n*n))
 E=(I+W)/2
 assert abs(E.trace()-expected)<R('0.4')
 B=A*W
 pd(B-eye(n)*R('1e-7'))
 return E,B
def component(t,k,objects):
 S,P,H=objects;n=len(S)
 val=J(np.trace(H[0]));es=[]
 for y,L in enumerate(H[1:]):
  A=coeff(L)
  E,B=spectral(A,[[1,2,1,2,2],[1,1,1,1,2],[2,2,2,2,2]][k][y]);es.append(E)
  for ix in set().union(*(v.keys() for v in L.flat)):
   val[ix]=val.get(ix,0)+(E*coeff(L,ix)).trace()
  ij=list(itertools.product(range(n),repeat=2))
  D=M([[(B[i,h] if j==l else 0)+(B[l,j] if i==h else 0) for h,l in ij] for i,j in ij]).inv()
  inds=[*([range(4),[4],range(5,8)][k]),10,11,12,13]
  for i in inds:
   V=coeff(L,(i,));Y=E*V*(eye(n)-E)
   dE=M(n,n,(D*M(n*n,1,(Y+Y.transpose()).entries())).entries())
   for j in inds:
    if i>j:continue
    val[i,j]=val.get((i,j),0)+(dE*coeff(L,(j,))).trace()/(1+(i==j))
 return val,(coeff(S),list(map(coeff,P)),es)
def evaluate(t):
 parts=[component(t,i,u) for i,u in enumerate(data(t))]
 g,h=J(t[8],8),J(t[9],9)
 z=sum(w*p[0] for w,p in zip([g,h,1-g-h],parts))
 return z[()],M([[z[i,]] for i in range(14)]),M([[z.get(tuple(sorted([i,j])),0)*(1+(i==j)) for j in range(14)] for i in range(14)]),parts
def proof():
 x=C
 for step in range(4):
  f,g,H,_=evaluate(x);Y=H.inv();d=Y*g
  print('correction',step,fmt(inf(d)))
  if step in (0,3):
   r=R('1e-27' if step==0 else '1e-88')
   cube=[v+R(0,r) for v in x]
   assert all(T.contains(x0-r) and T.contains(x0+r) for T,x0 in zip(cube,x))
   f,gg,A,parts=evaluate(cube)
   t=inf(eye(14)-Y*A)
   print('contraction',fmt(t),'value',fmt(f,50))
   assert t<R('0.01') and inf(d)<r/2
   if step==3:break
  x=[(v-h).mid() for v,h in zip(x,d.entries())]
 assert maximum(v-h for v,h in zip(C,cube))<R('1e-27')
 assert all(y>0 for y in cube) and 1-cube[8]-cube[9]>0
 assert R('0.16466076499634155387586279730499278')<f<R('0.16466076499634155387586279730499279')
 pd(M([[-A[i,j] for i in range(8)] for j in range(8)]))
 Y=A.inv();K=M([[Y[i,j] for j in range(10,14)] for i in range(10,14)])
 lam=['02263020458517181082','31030133761413472224','63381605456303360910','14773449447246363168']
 for i,l in enumerate(['1.1160316868','1.9252711737','0.9147728376','2.7574239232']):
  q=1/(2*K[i,i]);a=cube[i+10]
  assert 0<q-R(l)<R('1e-10') and 0<a-R('0.'+lam[i])<R('1e-20')
  print('price, onset',fmt(a,36),fmt(q,35))
 for j in range(4):
  v,w=[p[0][10+j,] for p in parts[:2]];sigma=1 if j==3 else -1
  assert v*sigma>0 and w*sigma<0
  ratio=-w/v;assert [ratio>0,ratio>12,ratio<1,11<ratio<12][j]
 for i in range(4):
  for j in range(i):
   delta=K[i,i]*K[j,j]-K[i,j]*K[j,i]
   print('order-two principal minor',i,j,fmt(delta))
   assert delta>R('0.00011')
 print('K',K.str(10))
 return cube,f,K,[b for a,b in parts]
if __name__=='__main__':proof()

