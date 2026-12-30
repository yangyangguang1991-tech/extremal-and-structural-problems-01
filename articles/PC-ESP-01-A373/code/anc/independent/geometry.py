"""Coordinates, dual rows, primal local models and active tangent space built without active.json."""
from isolate import *
import sympy as sp
from scipy.optimize import linprog
from itertools import product
rows=[[0,-1,-1,0,0,0,1,0,0,-1,0,0,0,0,0,0,0,1,0,-1,-1,1,1,0,1],
[0,-1,-2,-1,0,0,1,0,0,-1,0,0,1,-1,0,0,-1,1,1,-1,-1,1,1,1,1],
[0,-1,-2,0,0,0,1,0,-1,-1,0,0,1,-1,0,0,0,1,0,-1,-1,1,1,1,1],
[-1,-1,-1,1,1,0,1,0,-1,0,0,1,0,0,-1,0,0,1,-1,0,0,0,1,0,-1]]
def change(v,g):
 a=v[0]
 Z=v[1:]
 if g&4:
  a=a[:1]+a[3:]+a[1:3];Z=[w[:1]+w[3:]+w[1:3] for w in Z]
  Z=[[x-y for x,y in zip(a,Z[i])] for i in (0,2,1,3)]+[Z[4]]
 if g&2:
  Z=[Z[i] for i in (2,3,0,1,4)]
  a,*Z=[[x[i] for i in (0,2,1,3,4)] for x in [a]+Z]
 if g&1:
  Z=[Z[i] for i in (1,0,3,2,4)]
  a,*Z=[[x[i] for i in (0,1,2,4,3)] for x in [a]+Z]
 return sum([a]+Z,[])
def jr(z):
 u=z[0];p=sum(z[1:5],0*u)/4;d=z[25];x=sum(z[26:],0*u)/4;e=m=0*u
 for i,j in product(range(2),repeat=2):
  k=5*(1+2*i+j)
  e+=z[1+i]-z[k+1+i]+z[k+3+j]
  m+=z[k+2-i]+z[4-j]-z[k+4-j]
 e=e/4;m=m/8
 return [4*x-d-4*e,2*e+d-3*x,3*e+2*m+d-4*x,p+3*e-m+d-4*x,u-4*p+4*e]
def inv(t):
 u,p,e,m,d,x=t
 z=[u,p,p,p,p]
 for i,j in product(range(2),repeat=2):
  z+=[u/2]+[p-e/2 if a==i else m for a in [0,1]]+[e/2 if a==j else p-m for a in [0,1]]
 return sp.Matrix(z+[d,x,x,x,x])
def deterministic(bits):
 for i,j in product(range(3),repeat=2):
  a=[1,int(i==0),int(i==1),int(j==0),int(j==1)]
  for v in product(range(2),repeat=bits):
   yield [b*c for b in (1,)+v for c in a]
def rep(A,b):
 # Obtain a proposed basic support. Solve over the rationals and check all coordinates.
 r=linprog(np.zeros(A.cols),A_eq=np.array(A,float),b_eq=np.array(b,float).ravel(),bounds=(0,None),method='highs-ds')
 assert r.success
 ix=np.flatnonzero(r.x>1e-9).tolist();B=A[:,ix]
 x=(B.T*B).inv()*B.T*b
 assert B*x==b and min(x)>0
 return ix,x
def face(D,I,b):
 H=[]
 for y in range(5):
  pos=[i for i in range(30) if i//5!=1+y];R0=I[pos,:]
  mid=R0*b;ok=set(rep(D,mid)[0])
  while True:
   c=np.array([0 if i in ok else -1 for i in range(144)])
   t=linprog(c,A_eq=np.array(D,float),b_eq=np.array(mid,float).ravel(),bounds=(0,None),method='highs-ds')
   assert t.success
   if -t.fun<1e-9:break
   ix=np.flatnonzero(t.x>1e-9).tolist();Z=D[:,ix];x=(Z.T*Z).inv()*Z.T*mid
   assert Z*x==mid and min(x)>0 and set(ix)-ok;ok.update(ix)
  Z=D[:,sorted(ok)]
  for r in Z.T.nullspace():H.append(r.T*R0)
  print('drop',y,'certified positive columns and rank',len(ok),Z.rank())
 return sp.Matrix.vstack(*H)
def calc():
 I=sp.eye(30)
 v=[[I[5*i+j,:] for j in range(5)] for i in range(6)]
 G=[sp.Matrix.vstack(*change(v,g)) for g in range(8)]
 assert len({tuple(T) for T in G})==8 and all(U*V in G for U in G for V in G)
 J,*F=jr(sum(v,[]))
 t=sp.symbols('u p e m d x');u,p,e,m,d,x=t
 D=sp.Matrix(list(deterministic(4))).T
 N=[]
 for j,row in enumerate(rows):
  w=-sp.Matrix([row])
  assert min(w*D)>=0
  b=w[:,0:5].row_join(sp.zeros(1,5)).row_join(w[:,5:]) if j<3 else w.row_join(sp.zeros(1,5))
  S=sp.Matrix.vstack(*(b*T for T in G));assert sp.ones(1,8)*S==8*F[j]
  N.append(S)
 N=sp.Matrix.vstack(*N)
 assert N.rank()==17
 assert all(J*T==J for T in G)
 assert sp.Matrix.vstack(I[0,:],N,J).rank()==19
 tw=sum(G,sp.zeros(30))/8
 assert tw.rank()==6 and tw*inv(t)==inv(t)
 assert sp.Matrix.vstack(I[0,:],J,*F)*tw==sp.Matrix.vstack(I[0,:],J,*F)
 assert sp.Matrix.vstack(I[0,:],J,*F).rank()==6
 q=sp.Rational
 zs=[inv(list(map(sp.Integer,a)))/a[0] for a in [[8,3,1,1,7,3],[12,3,0,1,6,2],[12,3,0,1,10,3],[4,1,0,1,0,0],[4,1,0,0,0,0],[4,0,0,0,0,0]]]
 assert sp.Matrix.vstack(*F)*sp.Matrix.hstack(*zs)==sp.zeros(4,2).row_join(sp.diag(q(1,12),q(1,2),q(1,4),1))
 for a,z in zip([q(1,8),q(1,6)],zs[:2]):
  assert (J*z)[0]==a and z==inv([sp.Integer(1),q(3,4)-3*a,q(1,2)-3*a,q(1,4)-a,2-9*a,1-5*a])
 for y in range(5):
  sel=I[[i for i in range(30) if i//5!=1+y],:]
  for z in zs:rep(D,sel*z)
 W=face(D,I,(zs[0]+zs[1])/2)
 assert W.rank()==W.col_join(N).rank()==17
 print('independent classical models PASS: 30 primal models, 32 rows, tangent dimension 11')
 for i,rank in [(0,13),(2,9)]:
  L=N[[k for k in range(32) if k//8!=i],:]
  # A sufficient primal face. Never use a numerical LP optimum to bound the face.
  T=face(D,I,(zs[0]+zs[1]+zs[i+2])/3)
  assert T.rank()==L.rank()==T.col_join(L).rank()==rank
  C=sum(G[:4],sp.zeros(30))-sum(G[4:],sp.zeros(30))
  assert (L*C).rank()==1
  print('released row', [6,7,10,24][i], 'joint and odd ranks',rank,1)
 return N,J,F
if __name__=='__main__':calc()
