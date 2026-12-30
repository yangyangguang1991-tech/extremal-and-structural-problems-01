"""Independent numerical stress tests. These are diagnostics, not interval bounds."""
import math as m
from math import sin,cos,pi,sqrt,log1p,exp,atanh,log
if not __debug__:
    raise RuntimeError('Enable assertions')
def two_coefficients():
    for j in range(2401):
        t=1.5+j/100
        u=t/(exp(t)-1)
        v=(1-exp(-t))*(1+u*u)
        assert abs(v-(1-exp(-t)+t*t*exp(-t)/(exp(t)-1)))<1e-14
        assert 1.1419*v>1.051 and 1-2*(t-1)*u-u*u>0
    print('Two-coefficient product and derivative diagnostics passed.')

def midpoint():
    two_coefficients()
    largest=-1
    for t in [0.001,0.13,0.46,0.501,0.94,1.1,1.49,2.7,4.93,5.31]:
        for n in [6,12,48,192]:
            def anti(x):return x*(log(abs(x))-1)
            mid=m.fsum(log(abs(i+.5-t)) for i in range(n))
            gap=mid-anti(n-t)+anti(-t)-log(2*abs(cos(pi*t)))
            largest=max(largest,gap)
    assert largest < 0
    for a,b,d in [(1/3,.5,.0232),(.5,.6,.031),(.6,2/3,.0367),(2/3,.7,.0395)]:
        for j in range(17):
            p=a+(b-a)*j/16
            s=0
            for k in range(4096):
                v=(k+.5)*pi/8192
                s+=(2*cos(v))**p*(1-cos(v*p))
                assert log1p(.269*s/(k+1))<d
    print('Finite lattice sign and phase prefix diagnostics passed.')
def geometry():
    # Refine the height partition, use direct logs, and integrate the paired
    # Poisson weight exactly on each cell. No fixed-grid routines are imported.
    for j in range(300):
        L=j/400
        H=L+.0025
        a=H*H
        q=(1/6-.11237)*L**2-(1/180+2.58/(4*2.63**4))*L**4
        def charge(x):
            b=sqrt(1-(x/2.63)**2)
            return max(0,atanh(b/sqrt(1+a/2.63**2))-
                 (2-sqrt(1+(L/2.64)**2))*(b*b/2+log1p(b)+.1485*b**4))
        vals=[charge(i/400) for i in range(1,1001)]
        for l,p,cap in [(1/3,.5,.0232),(.5,.6,.031),(.6,2/3,.0367),(2/3,.7,.0395)]:
            N=max(i+1 for i,x in enumerate(vals) if l*x/2+q>cap)
            assert N>=520
            for trial in range(9):
                R=N/400
                C=min(1+4.26*(sqrt(1+(L/2.64)**2)-1)-H,
                      R*2/pi*m.fsum(vals[i]*(m.atan((i+1)/N)-m.atan(i/N)) for i in range(N)))
                K=0
                for t in range(810,1210):
                    b=t/10000
                    if b+(1-b*L)**2/4+(H**2*(1/3+b)/R)**2/4<1/3-a/45:
                        K=b
                if K*L*C+q>cap:break
                n=max([N]+[i+1 for i in range(N,1000)
                      if C>=R*vals[i]/2 and K*L*(C-R*vals[i]/2)+l*vals[i]/2+q>cap])
                if n==N or trial==8:
                    T=a/R**2
                    zmax=min(1/(3*l-a),(cap-q)/(l*max(L,1e-30)*C))
                    for g in (l,(p+l)/2,p):
                        for x in (K*a/g,zmax*a):
                            E=-m.expm1(-2*x/(1+T))/2
                            cost=(-log1p(-g*E/(1+g))-g*x/2)/a
                            assert cost>(T+.021)/12-.0049*L*L
                    break
                N=n
    print('Refined height diagnostics passed on 1200 rectangles.')
def increment():
    vals=[]
    # Direct midpoint integration with a quadratic substitution at each root.
    for i in range(640):
        for sign in (-1,1):
            center=i+.5+.5*sign
            for j in range(224):
                u=(j+.5)/224
                t=pi*(center-sign*u*u/2)
                k=abs(sin(t)/t)
                J=abs((cos(t)-sin(t)/t)/t)+min(.0068,.054/t)
                z=(sqrt(1+(J/k)**2/11)-1)/2
                vals.append(2*u/224*J*J*(log1p(z)-z/(2*(1+z))))
    assert .044 < m.fsum(vals) < .0485
    for j in range(2001):
        a=.4+j/4000
        h=4*a
        r=exp(-2*a)
        L=.577+log(h)+1/(1+h)
        C=.038 if a<=.5 else -.044
        bound=((1+r*r)*.823-2*r*C+r*r/2)/(1-r*r)-r*r*L-(L/m.expm1(h))**2
        assert bound<.92
    print('Alternative increment quadrature and variance diagnostics passed.')
if __name__=='__main__':
    midpoint()
    geometry()
    increment()
