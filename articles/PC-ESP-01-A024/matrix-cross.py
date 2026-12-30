"""Independent grid and fixed-point enclosures. Python 3.10+, standard library."""
from pathlib import Path
from functools import lru_cache
from math import isqrt

S = 10**21
B = 1 << 35

def need(ok):
    if not ok:
        raise ArithmeticError("unproved comparison")

def ceil_ratio(n,d):
    return -((-n)//d)

def exp_low(x):
    v = S+x//B
    need(v>0)
    for _ in range(35):
        v = v*v//S
    need(v>0)
    return v

def series(x):
    # Input x in [S,2*S]. Bound log(x/S) by the atanh series.
    a, b = x-S,x+S
    lo, hi = S*a//b,ceil_ratio(S*a,b)
    left = right = 0
    for k in range(1,48,2):
        left += 2*lo//k
        right += ceil_ratio(2*hi,k)
        lo = lo*a*a//(b*b)
        hi = ceil_ratio(hi*a*a,b*b)
    return left,right+1

LOG2 = series(2*S)
@lru_cache(maxsize=24000)
def log_pair(x):
    need(x>0)
    if x<S:
        a,b = log_pair(S*S//x)[0],log_pair(ceil_ratio(S*S,x))[1]
        return -b,-a
    k = 0
    while x >= (S<<(k+1)):
        k+=1
    return (series(x>>k)[0]+k*LOG2[0],
            series(ceil_ratio(x,1<<k))[1]+k*LOG2[1])

class I:
    __slots__ = ('l','h')
    def __init__(self,a,b=None):
        self.l,self.h = (a*S,a*S) if b is None else (a,b)
        need(self.l<=self.h)
    def __neg__(self):return I(-self.h,-self.l)
    def __add__(self,v):
        if isinstance(v,int):v=I(v)
        return I(self.l+v.l,self.h+v.h)
    __radd__=__add__
    def __sub__(self,v):return self+(-v)
    def __rsub__(self,v):return -self+v
    def __mul__(self,v):
        if isinstance(v,int):v=I(v)
        t=(self.l*v.l,self.l*v.h,self.h*v.l,self.h*v.h)
        return I(min(t)//S,ceil_ratio(max(t),S))
    __rmul__=__mul__
    def inverse(self):
        need(self.l>0)
        return I(S*S//self.h,ceil_ratio(S*S,self.l))
    def __truediv__(self,v):
        if isinstance(v,int):v=I(v)
        return self*v.inverse()
    def __rtruediv__(self,v):return self.inverse()*v
    def exp(self):return I(exp_low(self.l),ceil_ratio(S*S,exp_low(-self.h)))
    def __pow__(self,v):
        return (I(log_pair(self.l)[0],log_pair(self.h)[1])*v).exp()
    def root(self):
        need(self.l>0)
        return I(isqrt(self.l*S),1+isqrt(self.h*S))

PI = I(3141592653589793238462,3141592653589793238463)
G = 1000*3**9

@lru_cache(None)
def row(i,j):
    p=I(i)/G
    d=I(2*G)/j-1
    D=2/p-1
    x,y=d*(1-d),D*(1-D)
    m=I(min(x.l,y.l),min(x.h,y.h))
    gain=(m*(I(519)/1000-I(97)*D/1000)).exp()
    return p,d,D,m,gain

def test(i,j,k,l):
    p,d,D,m,gain = row(i,j)
    R = p/(2*p-2)
    t,T = 2*k*PI/G,2*l*PI/G
    need(t.l>S and D.h<S and d.l>0)
    base = (-T).exp()*gain
    a = base*((2*t)**d)*(1+2*m/(4*T+2-3*d+d*d))
    need(0<a.l and a.h<S)
    if j<=3*G//2:
        r,c,s=I(1)/20,p-1,3*a/5
        other = d*base/((2*T+2-d)**(1-d))
        right = (2*a*(t-D)+other*(1-D))/(1+D)
        A = 1+r*r
        L = A-2*c*s*(A*a+r*(other+right))
        need((2-D-r*(T+1-d)).l>0)
        M = a+2*r*other+r*r*(d*a/(2-d)-2*(T+1-d)*other/(2-D))
        Z = (A*L).root()+c-s*M
        det = 1-c*c-s*s
        need(det.l>0 and Z.l>0)
        v = 2*c*s
        V = (1-v)**R+(1-a)*((1+v)**R-(1-v)**R)/2
        norm = (c*Z+det)/Z
        lower = norm**p/V**(p-1)
    else:
        need(i>=3*G//2 and (2*D).h<S and S<R.l and R.h<2*S)
        n = 2*D*(1-2*d)
        b = ((4*T)**(2*D))*(29*n/50-2*t).exp()*(1+n/(4*t))
        s = a*(1/R-(2-p)*a/10)
        need(s.l>0 and s.h<S)
        K=1+s*s
        first=K**R
        linear=2*R*s*first/K
        rem=((1-s)**(2*R))-first+linear
        need(rem.l>0)
        den=first-linear*a+rem*(1+b)/2
        lower=1/(den**(p-1))
    return (1-(-p*t).exp())*lower

def constants():
    from fractions import Fraction as F
    def atan(n):
        u = sum(F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(24))
        return u,u+F(1,49*n**49)
    a,b=atan(5)
    c,d=atan(239)
    need(F(PI.l,S)<16*a-4*d<16*b-4*c<F(PI.h,S))
    need(2*9*S < 49*8*3**49)
    H=sum(F(1,i) for i in range(1,1025))
    A=F(log_pair(1025*S)[0],S)
    need(H-A+F(1,2048)<F(58,100))
    first=A-H+1-F(1,1025)
    need(first>F(422,1000))
    need(first-sum(F(1,2*i*i) for i in range(2,1026))>F(97,1000))

def check():
    constants()
    total=0
    price_rows=(Path(__file__).with_name("loss.txt")).read_text("ascii").splitlines()
    previous=1060
    heights=[274,272,268,254,254,254,254,254,258,258,258,251,251,248,248,
             246,246,246,246,240,240,240,228,228,228,225,215,215,193,182]
    need(len(price_rows)==31)
    for v,h in zip(price_rows,heights):
        a,b,c=map(int,v.split()[:3])
        need(a==previous and a<b)
        previous=b
        scale=G//1000
        cells=[(a*scale,b*scale,h*scale,300*scale)]
        least,count=S,0
        while cells:
            i,j,k,l=cells.pop()
            diff=test(i,j,k,l).l-c*(S//10**9)
            if diff>S//10**9:
                count+=1
                least=min(least,diff)
                continue
            if j-i>1 and (j-i>5*(l-k) or l-k==1):
                m=(i+j)//2
                cells.extend([(i,m,k,l),(m,j,k,l)])
            else:
                need(l-k>1)
                m=(k+l)//2
                cells.extend([(i,j,k,m),(i,j,m,l)])
        total+=count
        print(a,b,h,c,count,least//(S//10**12),flush=True)
    need(previous==1963)
    print("Leaves",total)

if __name__=="__main__":
    check()
