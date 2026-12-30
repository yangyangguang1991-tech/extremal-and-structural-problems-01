"""Independent ball arithmetic. Quantiles by gamma tails, mixtures by normalized masses.
The remainder bound is all omitted probability, including the outer parameter tail.
For the chain the two counts are independent Poisson variables conditional on a
common gamma variable. Their negative binomial marginals are dependent.
Conditional on their sum, the split is binomial.
"""
from flint import arb as R,ctx
from math import ceil,sqrt
from functools import lru_cache
import sys
ctx.prec=220
pi=R.pi()
@lru_cache(None)
def median(p):
    return quant(R(p),R(1)/2)
def quant(p,a):
    l,u=R(0),8*p
    assert u.gamma_upper(p,regularized=1)<a
    for _ in range(145):
        x=(l+u)/2
        z=x.gamma_upper(p,regularized=1)
        if z>a:l=x
        elif z<a:u=x
        else:break
    return l.union(u)
def data(p,a):
    x=quant(p,a)
    T=p.sqrt()*(-x).exp()*x**p/(p+1).gamma()
    c=x-p
    return T,c/p.sqrt(),(1-c)**2/(2*p+2)
def crossings():
    for k,left,_,speed,_ in [s.split() for s in """1 0.1749846659 0.1749846660 0.0977436155 0.0977436156
2 0.2322744535 0.2322744536 0.1239568920 0.1239568921
3 0.2670710967 0.2670710968 0.1340371455 0.1340371456
4 0.2911308267 0.2911308268 0.1375169578 0.1375169579
5 0.3090344531 0.3090344532 0.1378901824 0.1378901825
6 0.3230211308 0.3230211309 0.1367085922 0.1367085923
7 0.3343348814 0.3343348815 0.1347350748 0.1347350749
8 0.3437294213 0.3437294214 0.1323697900 0.1323697901
9 0.3516913972 0.3516913973 0.1298317963 0.1298317964
10 0.3585507960 0.3585507961 0.1272441668 0.1272441669""".splitlines()]:
        p=R(k)/2
        l=R(left)
        u=l+R("1e-10")
        def gap(x):return data(p,x)[0]-data(p+R(1)/2,x)[0]
        assert gap(l)>0 and gap(u)<0
        for _ in range(42):
            a=(l+u)/2
            if gap(a)>0:l=a
            else:
                assert gap(a)<0
                u=a
        A,V,F=data(p,l.union(u))
        _,W,G=data(p+R(1)/2,l.union(u))
        assert W>V and F>G
        d=A*(F-G)/(2*(W-V))
        assert R(speed)<d<R(speed)+R('1e-10')
        print(k,l.union(u).str(16),d.str(16))
def cdf(p,x,K):
    y=x.gamma_upper(p,regularized=1)
    prob=(-x).exp()*x**p/R(p+1).gamma()
    result=[y]
    for j in range(K):
        y+=prob
        result.append(y)
        prob*=x/(p+j+1)
    return result
def mixture(p,r,s=None):
    a=r/(1-r)
    b=R(0) if s is None else s/(1-s)
    t=1+a+b
    X=median(p)
    K=ceil(float(p*(a+b))+14*sqrt(float(p*(a+b)*t)))+120
    P=cdf(p,X*(1+a),K)
    if s is not None:
        Q=cdf(p,X*(1+b),K)
        Z=cdf(p,X*t,K)
        # Joint count (i,j) has weight (p)_(i+j) a^i b^j / (i! j! t^(p+i+j)).
        # Sum a rectangle to avoid a binomial transform.
        I=ceil(float(p*a)+13*sqrt(float(p*a*(1+a))))+65
        J=ceil(float(p*b)+13*sqrt(float(p*b*(1+b))))+65
        K=max(K,I+J)
        Z=cdf(p,X*t,K)
        U=[2*x-1 for x in P]
        V=[2*x-1 for x in Q]
        W=[2*x-1 for x in Z]
        T=R(0)
        mass=R(0)
        wi=t**(-p)
        y=b/t
        for i in range(I+1):
            w=wi
            line=R(0)
            for j in range(J+1):
                line+=w*V[j]*W[i+j]
                mass+=w
                w*=y*(p+i+j)/(j+1)
            T+=line*U[i]
            wi*=a/t*(p+i)/(i+1)
        err=abs(1-mass)
        assert err<R('1e-20')
        return (T+R(0,err))/4
    w=t**(-p)
    M=R(0)
    total=R(0)
    for j,x in enumerate(P):
        total+=w*x*x
        M+=w
        w*=r*(p+j)/(j+1)
    assert abs(1-M)<R('1e-20')
    return total+R(0,abs(1-M))
def limit(r):return R(1)/4+r.asin()/(2*pi)
def pair():
    for p in (4,16,64,256,1024,4096):
        for a,b in [(80,1601),(20,101),(1,2),(3,5),(4,5)]:
            s=R(a)/b
            y=mixture(p,s)
            assert R(1)/4<y<limit(s)
            ratio=2*p*(limit(s)-y)*18*pi*(1+s)**2/(s*(5-s)*((1-s)/(1+s)).sqrt())
            assert ratio>0 and ratio.rad()<R("1e-13")
            print(2*p,a,b,y.str(17),ratio.str(16))
def chain():
    for p in (1,4,16,64,256,1024):
        for a,b in [(4,4),(5,2),(2,2)]:
            r,s=R(1)/a,R(1)/b
            D=mixture(p,r,s)
            C=4*r*s/(3*(1+r*s))*((1-r)*(1-s)/(p*(1+r)*(1+s))).sqrt()/(2*pi)**R('1.5')
            assert D>0 and (D/C).rad()<R('1e-12')
            print(2*p,a,b,D.str(17),(D/C).str(16))
def gain():
    for b in (4,8,16,32,64):
        p=int((25*pi*b*b/18+R(1)/2).floor().unique_fmpz())
        r=R(1)/b
        L=lambda x:limit(x)-mixture(p,x)
        a,c=L(r),L(r*r)
        G=(mixture(p,r,r)-2*a-c)/2
        ratio=G*10*pi*pi*b**3
        assert min(a,c,G)>0 and ratio.rad()<R('1e-12')
        print(2*p,G.str(17),ratio.str(16))

crossings()
