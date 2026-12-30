"""Directed check of the weighted variation with a sixth-moment correction."""
from fractions import Fraction as F
from math import factorial, isqrt

for n,M,w2,v2 in [(3,F(11,25),8,F(27,2)), (4,F(46,125),F(11,4),F(27,4))]:
    d=n+1
    mu=F(1,d)
    P=M/(1-M)
    H=M/(2*(1-M)**3)
    assert P<F(4,5) and H<F(126,100) and P*(n+2)>2
    lo,hi={},{}
    scale=10**18
    for k in range(2,13):
        rad=(factorial(n)*scale)**2
        den=(k*(k+n-1))**n
        l=isqrt(rad//den)
        assert l*l*den<=rad<(l+1)**2*den
        lo[k],hi[k]=F(l,scale),F(l+1,scale)
    R=(1-mu)/(1-M)+mu/(1-(1-M)/(d-1))
    assert R>1-mu and d*lo[2]>F(1,2)
    L=F(2,d+2)*(d*hi[2]-(d*hi[2]-F(1,2))*R/(1-mu))
    S=mu+F(d-2,d-1)*(M-mu)
    A2=(1+F(2*d,d+2)*S)/((d+4)*M)
    w=lambda k:w2 if k==2 else 1
    v=lambda k:v2 if k==2 else 1
    e,h={0:0,1:0},{0:0,1:0}
    for k in range(2,12):
        U=F((k+3)*(2*k+3),2*k*(k+2)**3) if n==3 else F(4*(k+4),k*(k+3)**2)
        a=F(k+n-1,2*k+n-1)
        correction=(2*P-(k+n)*P**2)*U
        weight=a+(A2 if k==2 else a)*correction
        assert weight>0
        D=weight*lo[k+1]+(L if k==2 else (1-a)*lo[k-1])
        e[k]=F(26,100)*(2*P+(k+1)*P**2)*U*hi[k+1]
        h[k]=H*U*hi[k+1]
        margin=(D-(e[k]/w(k)+h[k]/v(k)+w(k-2)*e[k-2]+v(k-1)*h[k-1])/2)/hi[k]
        assert margin>(F(1,400) if k==2 else F(1,100))
        print(n,k,'normalized margin above',int(10**6*margin),'millionths')
assert F(16,25)*14*4/100<1
assert F(26,100)*(F(8,5)+11*F(16,25))*4/100<F(9,100)
assert F(126,100)*4/100<F(51,1000)
assert F(12*15,11*14)**2<F(8,5)
assert F(42,100)>(F(9,100)*F(26,10)+2*F(51,1000))/2
print('PASS')
