"""Cross-check the root, physical attainment and every ordered coefficient product."""
from exact import *
from itertools import groupby
def AA(w):
 return tuple(2*i+sum(g)%2 for i,g in groupby(w,key=lambda v:v//2))
def BB(w):
 while True:
  j=next((i for i,(x,y)in enumerate(zip(w,w[1:]))if x==y),None)
  if j is None:return w
  w=w[:j]+w[j+2:]
from fractions import Fraction as Q
import jets
CENTRE="""0.3601196388063386522989976069
0.1658347225917432998132726349
0.9219251502127528260427434182
0.3880495199683085106577839920
0.4100576231791551646422572763
0.2738213701150914546000179701
0.1019244742255536856471715115
0.9314431847326401174494057438
0.7646279171527316382076453125
0.1299058561729745820334808788
0.0226302045851718108258642273
0.3103013376141347222469585219
0.6338160545630336091009353002
0.1477344944724636316854613947"""
def isolate(x,h):
 c=[R(s) for s in CENTRE.split()]
 r=R(1)/10**27
 assert len(c)==14 and all(abs(t-s)<r for t,s in zip(x,c,strict=True))
 B=[s+R(0,r.upper())for s in c]
 f,_=jets.Lagrange(c)
 u,_=jets.Lagrange(B)
 Y=f.h.inv()
 eta=root.norm(Y*f.d)
 err=root.norm(eye(14)-Y*u.h)
 assert eta<r/2 and err<R('0.01')
 lo=R('0.16466076499634155387586279730499278')
 assert lo<h.v<lo+R(1)/10**35 and R(1)/8<h.v<R(1)/6
 log('PASS fixed rational cube radius 10^-27. eta, contraction:',eta.str(9),err.str(9))
def direct(x,h):
 scores=[]
 for i in range(3):
  P,Q,S,B=slacks.construct(x,i)
  I=eye(S.nrows());N=ip(S,S)
  def ev(A,b):return ip(S,A*S*mt(b))/N
  R0=P[0]+P[1];C=Q[0]+Q[1]
  p=ev(R0+C,I)/4;d=ev(I,B[-1]);z=ev(R0+C,B[-1])/4
  ell=R(0);r=R(0)
  for j,k in product(range(2),repeat=2):
   A=B[2*j+k]
   ell+=(ev(P[j],I-A)+ev(Q[k],A))/4
   r+=(ev(P[1-j],A)+ev(Q[1-k],I-A))/8
  scores.append((p,ell,r,d,z))
  J=4*z-d-4*ell
  F=[2*ell+d-3*z,3*ell+2*r+d-4*z,p+3*ell-r+d-4*z,1-4*p+4*ell]
  err=J+sum(t*u for t,u in zip(F,x[10:],strict=True))-h.v
  assert err.contains(0) and abs(err)<R('1e-30')
  log('direct branch J (diagnostic)',i+1,J.str(23))
 w=x[8:10]+[1-x[8]-x[9]]
 vals=[sum(a*b for a,b in zip(w,z,strict=True))for z in zip(*scores)]
 expected=[R(3)/4-3*h.v,R(1)/2-3*h.v,R(1)/4-h.v,2-9*h.v,1-5*h.v]
 assert all((u-v).contains(0) and abs(u-v)<R('1e-30') for u,v in zip(vals,expected,strict=True))
 assert R(0)<vals[1]<R(1)/8
 log('direct statistics (diagnostic)',*[v.str(21)for v in vals])
def low():
 # Check coefficients of beta-J-lambda.F as formal rational linear forms.
 for j in range(6):
  u,p,e,r,d,z=[Q(i==j)for i in range(6)]
  m=[u,2*d-u,2*p,2*r-e,4*z-2*p,2*p-e-2*r]
  for f in range(6):
   beta,t,a,b,c,h=[Q(i==f)for i in range(6)]
   K,P,E,T,D,Z=h,c-4*h,-4*t+2*a+3*b+3*c+4*h,2*b-c,-t+a+b+c,4*t-3*a-4*b-4*c
   y=[beta-K-D/2,-D/2,-P/2-E/2-T/4-Z/4,E/2-T/4,-Z/4,E/2+T/4]
   assert sum(v*s for v,s in zip(y,m))==beta*u-t*(4*z-d-4*e)-a*(2*e+d-3*z)-b*(3*e+2*r+d-4*z)-c*(p+3*e-r+d-4*z)-h*(u-4*p+4*e)
 log('PASS all low-coefficient identities')
@lru_cache(None)
def canonical(a,b):
 # Independent signed permutations, explicitly reversing both subwords.
 imgs=set()
 for swap,i,j in product(range(2),repeat=3):
  x=tuple((t+swap*2)%4 for t in a)
  y=[];v=(-1)**(i*x.count(1)+j*x.count(3))
  for t in b:
   if t==4:y.append(4);continue
   r,c=divmod(t,2)
   if swap:r,c=c,r;v=-v
   y.append(2*((r+i)%2)+(c+j)%2)
  y=tuple(y)
  assert (x,y,v)==action(a,b,i,j,swap)
  imgs.add(((x,y),v));imgs.add(((x[::-1],y[::-1]),v))
 k,s=min(imgs)
 if (k,-s)in imgs:return None,0
 return k,s
def crosscheck(A):
 cols,_=dataset()
 pos=0;keys=set();rows=[]
 for block in cols:
  for q in block:
   for u in block:
    D=Counter()
    for (a,b),v in q.items():
     for (c,d),t in u.items():
      p=AA(a[::-1]+c);r=BB(b[::-1]+d)
      k,s=canonical(p,r)
      if s:D[k]+=s*v*t
    d={k:v for k,v in D.items() if v}
    keys.update(d)
    rows.append(d)
 T=sorted(keys)
 assert len(rows)==A.shape[0] and len(keys)==A.shape[1]
 for m,z in enumerate(rows):
  i,j=A.indptr[m:m+2]
  assert z=={T[t]:int(v)for t,v in zip(A.indices[i:j],A.data[i:j])}
 for a,b in T:
  assert free.signed(a,b)==((a,b),1)
 log('PASS all ordered products via second normal form:',A.shape,'nonzero coefficients',A.nnz)

def forward(src,words):
 # Independent direct differentiation of unnormalized moments using the product rule.
 cols=[]
 for A,B,S in src:
  f=wordop(A);g=wordop(B);n=S.nrows()
  rows=[]
  for a,b in words:
   t=[]
   for i,j,z in product(range(2),repeat=3):
    p,q,s=action(a,b,i,j,z)
    U,V=f(p),g(q)
    t.append((p,q,s,U,V))
   rows.append(t)
  for i,j in product(range(n),repeat=2):
   T=M(n,n);T[i,j]=1
   cols.append([sum(s*(ip(T,U*S*mt(V))+ip(S,U*T*mt(V))) for p,q,s,U,V in t)for t in rows])
   if i<=j:continue
   K=T-mt(T)
   for k in range(-1,5):
    def deriv(p,q,s,U,V):
     if k==-1:
      d=M(n,n)
      for l,y in enumerate(p):
       if y>=2:d+=f(p[:l])*(K*A[y]-A[y]*K)*f(p[l+1:])
      return s*ip(S,d*S*mt(V))
     e=M(n,n)
     for l,y in enumerate(q):
      if y==k:e+=g(q[:l])*(K*B[y]-B[y]*K)*g(q[l+1:])
     return s*ip(S,U*S*mt(e))
    cols.append([sum(deriv(*u)for u in t)for t in rows])
 W=rankcols(mt(M(cols)),18)
 assert not W.det().contains(0)
 log('PASS independent forward differentiation on omitted coordinates, determinant',W.det().str(12))

if __name__=='__main__':
 x,h,_=root.prove();isolate(x,h);direct(x,h);low()
 crosscheck(matrix(dataset()[0])[1])
