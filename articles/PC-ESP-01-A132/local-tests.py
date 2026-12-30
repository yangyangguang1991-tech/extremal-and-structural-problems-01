"""Use the ratio of the two scalar branches and the coordinate s=sqrt(h).
Requires python-flint 0.9.0. Python assertions must be active.
"""
from flint import arb as B, ctx
from functools import lru_cache
ctx.prec=368
def pow32(t,d):
    assert t>0 and d>0
    a=d.sqrt()
    return (t-a)*(t+2*a).sqrt()
x,u,y,z,b,v=[B(n)/10**8 for n in (462801184,7164997,1004186,3210468,564455,6931700)]
j=(1+u)*y-z*z
k=u*(y+b)-z*z
assert j>0 and k>0
t=u*(1+u)+y*(y+b)+2*z*z
V=(x*(1+x)).sqrt()
U=b*(v*(1+v)).sqrt()
N=V*V.sqrt()+pow32((t+2*(j*k).sqrt()).sqrt(),(j*k).sqrt())+U*U.sqrt()
L=b*(1+v)
D=x*x.sqrt()+pow32(1+u+y,j)+L*L.sqrt()
assert (N/D)**2>B('1.036437086')**3 and N/D>B('1.05513')
@lru_cache(None)
def end(a):
    R=B(a)/scale
    V=1+R+R*R
    f=R**3/V
    l=1/(R*V)
    X=1/(f-1)
    Y=1/(1-l)
    assert X>0 and 1<Y and Y<B('1.5')
    return (1+f)/2/f.sqrt().sqrt(),X/f.sqrt(),Y/l.sqrt()
scale=10**95
assert end(2*scale)[0]<B('1.05513') and end(24*scale//10)[0]>B('1.11')
queue=[(2*scale,24*scale//10,0,58*scale//100)]
tested=0
valid=[]
while queue:
    a,b,c,e=queue.pop()
    tested+=1
    d,P,Q=[x.union(y) for x,y in zip(end(a),end(b))]
    if d<B('1.05513') or d>B('1.11'):continue
    s=B(c).union(B(e))/scale
    h=s*s
    if h>B(1)/3:continue
    V=1+h
    W=V.sqrt()
    N=1-h*h
    m=4*d*d/W-s*W
    if m>2:
        r=2/(m+(m*m-4).sqrt())
        B0=r**4*P/Q
        F=h*h+r*r+N*(1-r*r)*B0/(1+B0)-r*s*W
        if not F.contains(0):continue
        G=P*r*(1-r*r)*N-(1+B0)*W
        if not G.contains(0):continue
        if max(b-a,e-c)<10**16:
            assert B('.0978')<h and h<B('.0979')
            assert B('1.0551505')<d and d<B('1.0551506')
            valid.append(d)
            continue
    if (e-c)>3*(b-a):
        j=(c+e)//2
        assert c<j<e
        queue.extend([(a,b,c,j),(a,b,j,e)])
    else:
        j=(a+b)//2
        assert a<j<b
        queue.extend([(a,j,c,e),(j,b,c,e)])
assert valid
E=valid[0]
for d in valid:E=E.union(d)
C=(E*E).root(3)
K=(C*10**75).floor().unique_fmpz()
assert K is not None and B(K)<C*10**75 and C*10**75<B(K+1)
assert int(K)//10**15==1036437086237640402393074897815729066525229502978329799719964
print("Cover boxes",tested,"survivors",len(valid))
print("floor(10^75 C)",K)
left,right=20811666*10**88,20811672*10**88
assert end(left)[0]<B('1.0551505') and end(right)[0]>B('1.0551506')
d,P,Q=[x.union(y) for x,y in zip(end(left),end(right))]
R=B(left).union(B(right))/scale
L=1+R+R*R
X=1/(R**3/L-1)
Y=1/(1-1/(R*L))
h=B('.0978').union(B('.0979'))
W=(1+h).sqrt()
N=1-h*h
T=h.sqrt()*W
m=4*d*d/W-T
r=2/(m+(m*m-4).sqrt())
rh=r*r/(1-r*r)*(2*d*d/W**3+(1+2*h)/(2*T))
rd=-r*r/(1-r*r)*(8*d/W)
b=r**4*P/Q
bh=4*b*rh/r
bd=4*b*(rd/r-(X+Y)/d)
for x,l,u in [(X,'4.62','4.64'),(Y,'1.06','1.08'),(P,'4.17','4.23'),(Q,'4.17','4.23'),(r,'.273','.275'),(W,'1.047','1.049'),(T,'.327','.329'),(rh,'.29','.32'),(-rd,'.64','.67'),(b,'0','.006'),(bh,'0','.029'),(-bd,'0','.2')]:
    assert B(l)<x and x<B(u)
E=b/(1+b)
J=2*r*(1-N*E)-T
assert J>0
def deriv(dh,dd,dr,db):
    dP=-2*P*(2*X+1)/d*dd
    dN=-2*h*dh
    dW=dh/(2*W)
    dT=(1+2*h)*dh/(2*T)
    a=r*(1-r*r)
    da=dr*(1-3*r*r)
    return (2*h*dh+2*r*dr+dN*(1-r*r)*E-2*N*r*dr*E+N*(1-r*r)*db/(1+b)**2-dr*T-r*dT,
            (dP*a+P*da)*N+P*a*dN-db*W-(1+b)*dW)
fh,gh=deriv(1,0,rh,bh)
fd,gd=deriv(0,1,rd,bd)
assert fh<B('-.19') and gh>B('.18') and fd<0 and gd<0
print("All 17 enclosure tests passed.")
