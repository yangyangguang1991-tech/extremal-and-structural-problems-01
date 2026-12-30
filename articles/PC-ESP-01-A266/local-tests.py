"""One-pole variational bracket by angular integration. Requires python-flint 0.9.0."""
from flint import arb,acb,ctx
ctx.prec=128
pi=arb.pi()
def bounds(n,c):
    p=n-1
    const=p**n*(arb(n+1)/2).gamma()/(pi.sqrt()*(arb(n)/2).gamma())
    def integrate(j):
        def fun(t,analytic):
            x=t.sin()
            z=t.cos()
            d=z*z
            u=(p-1)*x*x
            r=z**p
            return x**p*(d+u)*r**j/(c*r+u-d)**(p+j)
        w=acb.integral(fun,0,pi/2)
        assert w.is_finite() and w.imag.contains(0)
        return w.real*const
    B,D=integrate(1),integrate(0)
    a=(2**p-D/p)/c
    d=2**p-c*B-D/p
    b=B+max(arb(0),d) if (d>0 or d<0) else B+abs(d)
    return a,b,B,D
for m,k,l,h in [[5,28907903555545,1186385622,1186385623],[6,36271655034597,1857363597,1857363598],[7,42170553513463,3356834343,3356834344],[8,47850740472355,6350255050,6350255051],[9,54182056049627,12014164981,12014164982],[10,61621522904272,22398512390,22398512391],[11,70443103705530,41073508980,41073508981],[12,80870395954606,74257820645,74257820646],[13,93133721742791,132776497045,132776497046]]:
    lo,hi,B,D=bounds(m-1,arb(k)/10**13)
    assert lo*10**9>l and hi*10**9<h and h-l==1,(m,lo,hi)
    print('Ambient dimension',m,'strictly between',l,h,'in billionths')
