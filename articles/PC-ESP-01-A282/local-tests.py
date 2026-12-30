"""Two rational certificates. Use Python 3.10+ with assertions enabled."""
from fractions import Fraction as F
from math import comb

def row(d):
    return (F(d,4*d+4) if d<8 else F(1,4))+sum(F(d*d,2*k*k*comb(k+d-1,k)) for k in range(3,33))+F(1,1024)

assert F(9,64)+F(1,9)<F(27,50)**2
for d in range(2,9):
    assert row(d)<F(27,50)**2

def split1(L):
    a,b=[],[]
    while L:
        a.append(L[0])
        b.append(L[-1])
        L=[(x+y)/2 for x,y in zip(L,L[1:])]
    return a,b[::-1]

def halves(B):
    U,V=zip(*(split1(r) for r in B))
    for H in (U,V):
        for sub in zip(*(split1(c) for c in zip(*H))):
            yield list(zip(*sub))

def grid(f,d):
    # Lagrange inversion at integer abscissae by Newton differences.
    data=[f(F(i)) for i in range(d+1)]
    coeff=[F(0)]*(d+1)
    power=[F(1)]+[F(0)]*d
    for k in range(d+1):
        coeff=[c+data[0]*v for c,v in zip(coeff,power)]
        power=[((power[j-1] if j else 0)-k*power[j])/(k+1) for j in range(d+1)]
        data=[b-a for a,b in zip(data,data[1:])]
    return [sum(coeff[k]*F(comb(j,k),comb(d,k)) for k in range(j+1)) for j in range(d+1)]

def start(f):
    cols=[grid(lambda x:f(x,F(i)),6) for i in range(4)]
    return [grid(lambda s:cols[int(s)][j],3) for j in range(7)]

def proof(B,n=0):
    if min(map(min,B))>=0:
        return 1,n
    assert n<22
    results=[proof(H,n+1) for H in halves(B)]
    return sum(a for a,b in results),max(b for a,b in results)

def form(x,s):
    u=x*x
    v=(1-x)**2
    D=(6-2*s)*u+(2*s-s*s)*v
    A=(1+2*lam)*(u+s*v)+2*s*(F(27,50)*x*(1-x)+lam*u)/3
    return 3*A*(u+v)**2-D*((2*A-u)*c*v+lam*(u+v)**2)

for ell,micro in zip((3,4,5,6,8,10,15,20,30,80),
                     (273180,283210,289250,293340,298540,301720,306040,308240,310470,313300)):
    lam=F(1,2*ell)
    c=F(micro,250000)
    B=start(form)
    for x,s in [(F(1,7),F(5,8)),(F(5,7),F(1)),(F(1),F(0))]:
        u=x*x
        v=(1-x)**2
        computed=sum(B[i][j]*comb(6,i)*x**i*(1-x)**(6-i)*comb(3,j)*s**j*(1-s)**(3-j) for i in range(7) for j in range(4))
        assert computed==form(x,s)
        if 0<x<1:
            p=u/(u+v)
            q=1-p
            t=s*q
            C=(1+t/p)*(1+2*lam)+2*(F(27,50)*t*(u+v)/(x*(1-x))+lam*t/q)/3
            h=18/(9-(6*p-3+2*t)**2-2*t**2)
            assert computed==(C*h-(2*C-1)*c-lam/(p*q))*u*v*((6-2*s)*u+(2*s-s*s)*v)
    print('ell',ell,'numerator',micro,'leaves and depth',proof(B))
