"""Outward interval proof of all signs on the small rectangle."""
from fractions import Fraction as F
from math import isqrt

def box(x):
    return x if isinstance(x,I) else I(x)
class I:
    def __init__(self,x,y=None):
        self.a=F(str(x))
        self.b=self.a if y is None else F(str(y))
        if self.b<self.a:raise ValueError()
    def __neg__(x):return I(-x.b,-x.a)
    def __add__(x,y):
        y=box(y)
        return I(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __sub__(x,y):return x+(-box(y))
    def __rsub__(x,y):return box(y)+(-x)
    def __mul__(x,y):
        y=box(y)
        z=[a*b for a in (x.a,x.b) for b in (y.a,y.b)]
        return I(min(z),max(z))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=box(y)
        if y.a<=0:raise ArithmeticError()
        return x*I(1/y.b,1/y.a)
    def __rtruediv__(x,y):return box(y)/x

def rt(x):
    B=10**22
    return I(F(isqrt(x.a*B*B//1),B),F(1+isqrt(x.b*B*B//1),B))
def root(d,sign):
    l,r=(F(1),F(6)) if sign==1 else (F(1001,1000),F(3,2))
    def f(t):return (2*t+sign)**4-16*d**4*t**3*(t+sign)
    if not f(l)>0>f(r):raise ArithmeticError()
    while r-l>F(1,10**7):
        m=(l+r)/2
        if f(m)>0:l=m
        else:r=m
    return I(l,r)
def check(x,l=None,u=None):
    if l is not None and x.a<=F(str(l)):raise ArithmeticError((float(x.a),l))
    if u is not None and x.b>=F(str(u)):raise ArithmeticError((float(x.b),u))
h=I(".0978",".0979")
d=I("1.0551505","1.0551506")
X,Y=[I(root(d.b,i).a,root(d.a,i).b) for i in (1,-1)]
P=rt(X*X*X/(X+1))
Q=rt(Y*Y*Y/(Y-1))
V=1+h
N=1-h*h
m=(4*d*d-rt(h)*V)/rt(V)
r=2/(m+rt(m*m-4))
b=r*r*r*r*P/Q
Pd=-2*P*(2*X+1)/d
rh=r*r/(1-r*r)*(2*d*d/(V*rt(V))+(1+2*h)/(2*rt(h*V)))
rd=-r*r/(1-r*r)*8*d/rt(V)
bh=4*b*rh/r
bd=4*b*(rd/r-(X+Y)/d)
E=b/(1+b)
J=2*r*(1-N*E)-rt(h*V)
Fd=J*rd+N*(1-r*r)*bd/((1+b)*(1+b))
Fh=2*h*(1-(1-r*r)*E)+J*rh+N*(1-r*r)*bh/((1+b)*(1+b))-r*(1+2*h)/(2*rt(h*V))
Gh=P*N*(1-3*r*r)*rh-2*h*P*r*(1-r*r)-bh*rt(V)-(1+b)/(2*rt(V))
Gd=Pd*r*(1-r*r)*N+P*N*(1-3*r*r)*rd-bd*rt(V)
for x,l,u in [(X,"4.62","4.64"),(Y,"1.06","1.08"),(P,"4.17","4.23"),(Q,"4.17","4.23"),
              (r,".273",".275"),(rt(V),"1.047","1.049"),(rt(h*V),".327",".329"),
              (rh,".29",".32"),(-rd,".64",".67"),(b,0,".006"),(bh,0,".029"),(-bd,0,".2"),
              (J,0,None),(Fd,None,0),(Fh,None,"-.19"),(Gh,".18",None),(Gd,None,0)]:
    check(x,l,u)
print("17 interval tests passed")
