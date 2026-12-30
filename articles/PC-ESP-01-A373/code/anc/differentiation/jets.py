"""Validated jets for the real 3/2/4 family. All decisions use Arb enclosures."""
from flint import arb as R, arb_mat as M, ctx
import itertools,sys
if not __debug__:raise RuntimeError("Run without -O.")
ctx.prec=512
N=14
def eye(n):return M([[int(i==j)for j in range(n)]for i in range(n)])
class A:
 def __init__(s,v,d=None,h=None):
  s.v=v if isinstance(v,R) else R(v)
  s.d=M(N,1)if d is None else d
  s.h=M(N,N)if h is None else h
 def __add__(s,t):
  if isinstance(t,A):return A(s.v+t.v,s.d+t.d,s.h+t.h)
  return A(s.v+t,s.d,s.h)
 __radd__=__add__
 def __neg__(s):return A(-s.v,-s.d,-s.h)
 def __sub__(s,t):return s+(-t)
 def __rsub__(s,t):return (-s)+t
 def __mul__(s,t):
  if not isinstance(t,A):return A(s.v*t,s.d*t,s.h*t)
  u=s.d*t.d.transpose()
  return A(s.v*t.v,s.d*t.v+t.d*s.v,s.h*t.v+t.h*s.v+u+u.transpose())
 __rmul__=__mul__
 def un(s,f,g,h):return A(f,s.d*g,s.h*g+s.d*s.d.transpose()*h)
 def inv(s):
  x=1/s.v
  return s.un(x,-x*x,2*x*x*x)
 def __truediv__(s,t):
  return s*t.inv() if isinstance(t,A)else s*(R(1)/t)
 def sqrt(s):
  x=s.v.sqrt();assert x>0
  return s.un(x,1/(2*x),-1/(4*x*x*x))
def independent(v,i):
 d=M(N,1);d[i,0]=1
 return A(v,d)
def poly(P,x):
 f=P[-1]
 for a in P[-2::-1]:f=f*x+a
 return f
def derivative(P):return [t*i for i,t in enumerate(P)if i]
def largest(P,seed):
 P=P+[A(1)]
 D=derivative(P)
 C=[a.v for a in P];B=derivative(C)
 x=R(seed)
 for _ in range(24):
  y=(x-poly(C,x)/poly(B,x)).mid()
  if abs(x-y)<R("1e-115"):break
  x=y
 delta=R("1e-107")+16*poly(C,x).abs_upper()/abs(poly(B,x)).abs_lower()
 delta=delta.upper()
 assert poly(C,x-delta)<0 and poly(C,x+delta)>0
 b=R(x,delta)
 assert poly(B,b)>0 and poly(derivative(B),b)>0
 y=A(b)
 for _ in range(2):
  y=y-poly(P,y)/poly(D,y)
  y.v=b
 return y
def mat(n,fn):return [[fn(i,j)for j in range(n)]for i in range(n)]
def vadd(*a):return [[sum(row)for row in zip(*u)]for u in zip(*a)]
def scale(B,k):return [[x*k for x in row]for row in B]
def tr(B):return sum(B[i][i]for i in range(len(B)))
def trans(B):return list(zip(*B))
def mm(B,C):return [[sum(x*z for x,z in zip(v,w,strict=True))for w in trans(C)]for v in B]
def sign(p):
 k=0
 for i in range(len(p)):
  for j in range(i):k+=p[i]<p[j]
 return (-1)**k
def det(B):
 n=len(B);ds=[]
 for p in itertools.permutations(range(n)):
  u=sign(p)
  for i,j in enumerate(p):u=u*B[i][j]
  ds.append(u)
 return sum(ds)
def projector(t):
 k=sum(x*x for x in t);u=k.inv() if isinstance(k,A)else R(1)/k
 return mat(len(t),lambda i,j:t[i]*t[j]*u)
def arr(z,i):
 if i==0:
  a,b,c,d=z
  X=[projector([0,1,1]),projector([0,1,-1])]
  Y=[projector([1,-a,0]),projector([0,0,1])]
  S=[[1,0,0],[b,c,0],[0,0,d]]
 elif i==1:
  a,=z
  X=[projector([0,1]),[[0,0],[0,0]]]
  Y=[projector([1,1]),projector([1,-1])]
  S=[[1,0],[0,a]]
 else:
  a,b,c=z
  X=[projector([0,0,1,0]),projector([0,0,0,1])]
  Y=[projector([1,0,a,-a]),projector([0,1,-a,-a])]
  S=[[1,0,0,0],[0,1,0,0],[-b,b,c,0],[b,b,0,c]]
 return X,Y,S
def val(x):return x.v if isinstance(x,A)else R(x)
def inertia(G):
 n=len(G)
 B=[[val(x)for x in u]for u in G]
 k=0
 for i in range(n):
  p=B[i][i]
  assert p<0 or p>0
  if p>0:k+=1
  for j in range(i+1,n):
   for l in range(i+1,n):B[j][l]-=B[j][i]*B[i][l]/p
 return k
def tracepos(G,k):
 n=len(G);t=tr(G)
 assert inertia(G)==k
 if k==n:return t
 if n==2:
  assert k==1
  return (t+(t*t-4*det(G)).sqrt())/2
 if n==3:
  assert k in (1,2)
  if k==2:G=scale(G,-1)
  h=tr(G)
  e=(h*h-tr(mm(G,G)))/2
  f=largest([-det(G),e,-h],"0.1")
  return f if k==1 else f+t
 assert n==4 and k==2
 B=mat(n,lambda i,j:G[i][j]-(t/4 if i==j else 0))
 BB=mm(B,B);r=tr(BB);s=tr(mm(BB,B))/3
 w=largest([-s*s,r*r/4-4*det(B),-r],"0.022")
 return t/2+w.sqrt()
def fields(L):
 a,b,c,h=L
 return h,c-4*h,-4+2*a+3*b+3*c+4*h,2*b-c,-1+a+b+c,4-3*a-4*b-4*c
def form(X,Y,S,L,St=None):
 if St is None:St=trans(S)
 k,p,l,r,d,x=fields(L)
 n=len(S);I=mat(n,lambda i,j:int(i==j))
 R0=vadd(*X);C=vadd(*Y);W=vadd(R0,C)
 T=vadd(scale(I,k),scale(W,p/4),scale(R0,l/2),scale(C,r/4))
 G=[vadd(scale(Y[j],l/4),scale(X[i],-l/4),scale(X[1-i],r/8),scale(Y[1-j],-r/8))for i,j in itertools.product(range(2),repeat=2)]
 G.append(vadd(scale(I,d),scale(W,x/4)))
 f=lambda M:mm(St,mm(M,S))
 return tr(f(T)),[f(B)for B in G],tr(mm(St,S))
ranks=([1,2,1,2,2],[1,1,1,1,2],[2]*5)
def branch(X,Y,S,i,L):
 t,blocks,d=form(X,Y,S,L)
 return (t+sum(tracepos(H,k)for H,k in zip(blocks,ranks[i],strict=True)))/d
def Lagrange(x):
 t=[independent(u,i) for i,u in enumerate(x)]
 w=[t[8],t[9],1-t[8]-t[9]]
 fs=[branch(*arr(u,i),i,t[10:])for i,u in enumerate([t[:4],t[4:5],t[5:8]])]
 return sum(a*b for a,b in zip(w,fs)),fs
