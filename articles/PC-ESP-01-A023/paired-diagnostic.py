"""Independent floating-point diagnostic. The exact decisions use paired-check.py."""
from math import pi, log1p, sqrt, atanh, fsum, sin, cos, log, exp, cosh, expm1, floor, ceil
if not __debug__: raise RuntimeError("Enable assertions.")
def rectangle(i,lower,upper,cap):
    a=i/400
    b=(i+1)/400
    e=b*b
    two=lower>=1
    Q=a*a*(1/6-.11237-a*a*(1/180+2.58/(4*2.63**4)))
    m=sqrt(1+(a/2.64)**2)
    n=sqrt(1+(b/2.63)**2)
    origin=1+(2*2.63-1)*(m-1)-b
    rs=[j*.005 for j in range(1,501)]
    def boundary(x):
        y=sqrt(1-(x/2.63)**2)
        A=y**2/2+log1p(y)+(.594-.073)*y**4/4+.073*y**6/6
        return max(0.,atanh(y/n)-(2-m)*A-1.e-10)
    law=[boundary(x) for x in rs]
    p0=1/(3*lower-e)
    assert Q+lower*law[259]/2>cap
    K=C=R=0.
    M=b*p0
    for _ in range(6):
        for j in range(499,258,-2):
            rr=rs[j]
            if rr<=R:break
            if two and b*p0*rr>=1:continue
            reduced=C-2*rr*law[j]/pi if R else 0.
            if reduced>=0 and Q+a*K*reduced+lower*law[j]*(1 if two else .5)>cap:
                R=rr
                break
        def charge(rho):
            count=min(500,int(282*R+1.e-8))
            return .01/3.14160*fsum(law[j]*(1+rho*(j*.005)**2)/
                (1+(2*M*rs[j])**2-(2-(rs[j]/R)**2)*rho*(j*.005)**2) for j in range(count))
        for v in range(1500,749,-1):
            x=v/10000
            high=exp(-cap-x*e/2-(e/R**2+.021)*e/12)*.57095
            u=max(high,(1-a*x)/2)
            angular=0 if two else e**2*(1/3+x)**2/(4*R**2)
            if 1/3-e/45>x+u*(1-a*x-u)+angular:
                K=max(K,x)
                break
        assert K>0
        C=min(origin,charge(0))
        if Q+a*K*C>cap:return 'cost',Q+a*K*C-cap
        M=min(M,(cap-Q)/(lower*C))
    T=e/R**2
    W=T
    if a and charge(0)<=origin:
        lo=0
        hi=T
        for t in range(18):
            mid=(lo+hi)/2
            if Q+a*K*charge(mid/e)>cap:
                hi=W=mid
            else:lo=mid
    D=min(lower*p0,(cap-Q)/(a*C)) if a else lower*p0
    ell=1/3-a*a/45+2*e*e/945
    span=D*e/lower
    if two:
        for t in range(6):
            T=min(T,max(e*M*M,e*((1+T+K*e/lower)*ell-K)/(2*lower)))
    W=min(T,W)
    c=.43 if two else .35
    r=2*c*sqrt(T)
    theta=2*c*span/(1-r)
    sigma=min(r*r/3,2*(2*c*b*M)**2/3)
    z=span if two else 2*span
    j=T*(1-T/(3*(1+T+z)))
    def proof(x):
        h=x*e/lower
        eta=-expm1(-2*h/(1+W))/2
        odd=x*(-log1p(-upper*eta/(1+upper))/(upper*h)-.5)
        mu=(1+T+2*h)*ell-x
        if two:
            mu=(1+T+h)*ell-x+x*max(0,span-T/(1+span))
        positive=c*x/(1+sigma+2*c*h)
        modulus=c*c*mu/(2*(1-r*r))
        angle=(c*x/(1-r*r))**2*(1 if two else 1+r*r)/(2*lower*(1-theta**2/2))
        tail=c*x/(1+sigma+5*c*span)**2
        extra=c*x*(sigma+2*c*K*e/lower)/(1+sigma+2*c*span)**2+modulus*r*r
        assert positive>modulus+angle
        first,second,third=(1/(1+upper)-.078,.016,.21) if two else (.422,.0229,.20)
        need=(j*(ell-x/(1+W+z))+2*x*W/(1+W)**2)/4
        return odd+first*(positive-modulus-angle)+second*tail+third*extra+.00478*a*a-need
    return 'projection',min(map(proof,(K,D)))

for lo,hi,b in [(.94,1,.0551),(1,1.04,.0594),(1.04,1.06,.0622)]:
    out=[rectangle(i,lo,hi,b) for i in range(340)]
    for group in ('cost','projection'):
        a=[v for k,v in out if k==group]
        print('Band',lo,hi,group,len(a),'minimum %.9f'%min(a))
        assert min(a)>0

# A separate midpoint integration with the two removable factors evaluated directly.
for zero,p,cap in [(1.44,.94,.0522),(1.44,1,.0545),(1.4,1,.0555),(1.4,1.04,.0591),(1.4,1.06,.062)]:
    def term(x):
        return abs(cos(pi*x)*(1-(x/zero)**2)/((1-4*x*x)*(1-4*x*x/9)))**p
    N=4096
    integral=fsum(term((i+.5)/1024)/1024 for i in range(1024*32))
    integral+=fsum(term(32+(j+.5)/64)/64 for j in range(64*(N-32)))
    integral+=(3/(4*zero))**(2*p)*N**(1-2*p)/(2*p-1)
    bound=log(1.14191*p*integral)
    print('Trial',zero,p,'numerical log estimate %.9f'%bound)
    assert bound<cap
