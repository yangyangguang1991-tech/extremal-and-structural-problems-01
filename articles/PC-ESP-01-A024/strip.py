"""Integer and rational tests for the strip estimate. Python 3.10 or later."""
from fractions import Fraction as F
from math import isqrt, factorial
from functools import lru_cache

TABLE=[[60,65,4,6,15,68547],[65,70,3,3,14,65589],[70,80,3,1,13,63595],[80,100,4,9,13,62353],[100,125,3,3,11,56855],[125,150,3,8,10,54638],[150,200,3,3,9,48135],[200,250,3,7,8,45969],[250,300,3,4,7,42206],[300,400,3,8,7,37399],[400,500,3,4,6,32602],[500,600,3,1,5,28453],[600,700,3,2,5,27492],[700,800,0,3,5,550],[800,900,0,9,5,640],[900,950,0,2,4,650],[950,963,0,3,4,680]]
def need(ok,why):
    if not ok:raise ArithmeticError(why)

W=10**32
def low(z):return F((z*W)//1,W)
def high(z):return -low(-z)
def series(z):
    need(abs(z)<=F(1,2),'atan argument')
    a=sum((-1)**j*z**(2*j+1)/(2*j+1) for j in range(19))
    b=a-z**39/39
    return low(min(a,b)),high(max(a,b))
a,b=series(F(1,5))
c,d=series(F(1,239))
lo,hi=16*a-4*d,16*b-4*c
need(3<lo<hi<F(22,7) and hi**2< F('9.87'),'pi')
@lru_cache(None)
def angle(z):
    if z>1:
        l,u=angle(1/z)
        return low(lo/2-u),high(hi/2-l)
    if z>F(1,2):
        l,u=series((z-1)/(z+1))
        return low(lo/4+l),high(hi/4+u)
    return series(z)

def exponential(z,upper=False):
    q=2**58
    need(abs(z)<q,'exponential input')
    if upper:
        v=-((-W*q*z.denominator)//(q*z.denominator-z.numerator))
        for _ in range(58):v=(v*v+W-1)//W
    else:
        v=W+(W*z.numerator)//(q*z.denominator)
        for _ in range(58):v=v*v//W
    return F(v,W)
def atanh2(z):
    w=(z-1)/(z+1)
    need(0<=w<=F(1,3),'logarithm argument')
    v=(w*W)//1
    p=v
    result=0
    for j in range(25):
        result+=p//(2*j+1)
        p=p*v*v//(W*W)
    return F(2*result,W)
ln2=atanh2(F(2))
def logdown(z):
    need(z>0,'logarithm')
    j=z.numerator.bit_length()-z.denominator.bit_length()
    scale=F(2)**j
    if z<scale:
        j-=1
        scale/=2
    return low(atanh2(z/scale)+j*(ln2 if j>=0 else F(694,1000)))

def curve(base,p,q,steps=3):
    u=low(base*(p if base>=0 else q)/2)
    c=2*exponential(u)
    y=low(logdown(1+c)/(2*hi))
    for _ in range(1,steps):
        z=low(lo*y)
        a=exponential(z)
        s=low((a-1/a)/(2*z))
        need(s>=1,'sinh')
        y=low(logdown(1+c*exponential((2-q)*logdown(s)))/(2*hi))
    need(y>0,'axis')
    j=exponential(2*hi*y,True)
    k=low((2-q)*(lo*(j+1)/(j-1)-1/y))
    v=low(1-1/exponential(2*lo*y))
    need(0<=k<lo and 0<v<1,'tilt')
    b=low(v/(2*hi)*(1+v*k/(2*hi-k)))
    x=2-p
    theta=low(lo*x/2)
    t=sum((-1)**n*theta**(2*n+1)/factorial(2*n+1) for n in range(10))
    if u>0:t=max(t,u*angle(low(theta/u))[0])
    return low(t*b)

def curvature():
    mesh=[F(i,32) for i in range(1,33)]+[F(i,8) for i in range(9,25)]
    mesh+=[F(i,2) for i in range(7,17)]+[F(i) for i in range(10,17,2)]
    need(len(mesh)==62,'mesh')
    levels=[logdown((exponential(2*lo*s)-1)/2) for s in mesh]
    weights=[]
    for n in range(1,25):
        cuts=[angle(s/n) for s in mesh]+[(lo/2,hi/2)]
        w=[low(2*(b[0]-a[1])/hi) for a,b in zip(cuts,cuts[1:])]
        need(min(w)>0,'Poisson integral')
        weights.append(w)
    for i in range(32):
        p=1+F(i,32)
        vals=[curve(t,p,p+F(1,32))for t in levels]
        total=0
        for n,w in enumerate(weights,1):
            d=low(sum(a*b for a,b in zip(w,vals)))
            need(d>0,'zero displacement')
            total+=low(2*(F(1,n*n)-1/(n+d)**2)/(2-p))
        need(total>F(51,50),('curvature',i,total))
        print('C',i,int(10**6*total))
def sharp():
    m=[F(i,96) for i in range(1,97)]
    m.extend(1+F(i,24) for i in range(1,49))
    m.extend(3+F(i,6) for i in range(1,31))
    m.extend(8+F(i,2) for i in range(1,17))
    m.extend(F(i) for i in range(18,65,2))
    m.extend(F(i) for i in [80,100,140,200,400])
    need(len(m)==219 and all(s<t for s,t in zip(m,m[1:])), 'boundary mesh')
    levels=[logdown((exponential(2*lo*s)-1)/2) for s in m]
    weights=[]
    for n in range(1,49):
        # Direct integral, with a separate arctangent at infinity.
        slopes=[(t-s)/(F(n)+s*t/n) for s,t in zip(m,m[1:])]
        row=[low(2*angle(v)[0]/hi) for v in slopes]
        row.append(low(2*angle(n/m[-1])[0]/hi))
        need(min(row)>0,'Poisson weights')
        weights.append(row)
    values=[]
    for j in range(96):
        p=1+F(j,96)
        bounds=[curve(base,p,p+F(1,96),8) for base in levels]
        total=0
        for n,row in enumerate(weights,1):
            rise=low(sum(v*t for v,t in zip(bounds,row)))
            need(rise>0,'positive shifts')
            total+=low(2*(F(1,n*n)-1/(n+rise)**2)/(2-p))
        need(total>F(2613,2500),('fine estimate',j,total))
        values.append(int(10**6*total))
    print('Fine mesh',len(values),'cells. Lower bounds in millionths, in exponent order.')
    for j in range(0,96,8):
        print('F',j,*values[j:j+8])
    print('Minimum',min(values))
def radii():
    last=60
    for i,j,m,n,k,v in TABLE:
        need(last==i and i<j,'coverage')
        last=j
        l,g,y=F(i,1000),F(j,1000),F(n,10**k)
        need(F(6,10**15)<=y<=F(1,1000),'radius')
        x=1-g
        root=F(isqrt((l*10**36)//1),10**18)
        c=high(F(63,10)*(1+hi/2)/root)
        margin=F(51,50)*(1+l)-(120+25/l)*y*y/x-F(1,200)
        if m:
            e=g*(F('3.29')-F(51,50)*x)
            b=F(v,100000)
            u=F(1+isqrt((e*(1+(1-l)/m)*10**36)//1),10**18)
            need(m*c*y<1 and (m*c*y)**i<(b*x/(hi+2*g))**1000,('power',i))
            margin-=e/m+2*u*b+(1-l)*b*b
            need(margin>0 and u+b*(1-l)<4,('slope',i))
        else:
            a=F(v,1000)
            need(1-l<=a<l and c*y<1,'fractional exponent')
            limit=margin*a*(l-a)/(g*g*(hi*hi+2*a*hi))
            need(limit>0 and (c*y)**v<limit**1000,('weighted slope',i))
        print('R',i,j,n,k)
    need(last==963,'upper endpoint')
if __name__=='__main__':
    curvature()
    sharp()
    radii()
