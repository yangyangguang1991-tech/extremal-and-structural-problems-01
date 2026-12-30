"""Binary-grid spectral enclosure with the original and the stronger entropy chords."""
from fractions import Fraction as F
from math import isqrt
from functools import cache

@cache
def logpair(n):
    assert n>=1
    power=n.bit_length()-1
    s=F(n,2**power)
    def core(x,upper):
        y=(x-1)/(x+1)
        return 2*sum(y**k/k for k in range(1,50,2)) + upper*2*y**51/(51*(1-y*y))
    return tuple(power*core(F(2),b)+core(s,b) for b in (0,1))

def logends(x):
    a,b=logpair(x.numerator)
    c,d=logpair(x.denominator)
    return a-d,b-c

def endpoint(n,x,a,improved,L):
    assert 0<x<=F(1,20) and a*a>=4*x/(1-x) and 2*a*a<=F(3,5)
    log2=logpair(2)
    J=log2[1]+F(n,2)*(F(1,2)-2*log2[0] if n==3 else F(-5,6))
    Z=1
    gain=0
    for k in range(2,L+1,2):
        lam=k*(k+n-1)
        Z*=-F(k-1,k+n-2)
        a0=F(n*(2*k+n-1),lam)
        if n==3:
            grid=1<<84
            left=F(isqrt((lam+1)*grid**2//lam),grid)
            right=left+F(1,grid)
            assert left**2<=1+F(1,lam)<right**2
        else:
            left=right=1+F(2,lam)
        J+=a0*(right-1)
        if improved:gain+=a0*(left-1)*(1-Z)
        elif k==2:gain+=a0*(left-1)*(1+F(1,n+1))
    J+=F(2*n*n*(n-1)*(n-2),12*L**2)
    assert 0<gain<1
    lo,hi=logends(2/(1-a))
    C=hi/(1+a)
    assert C<1
    cost=(1-a)*(lo/(2*(1+a)) if improved else F(1,4))
    E=F(n,2)*C*(6-4*x)*x+F(n-1,2)*x*logends((1+x)/x)[1]-(cost+gain)*x
    return J,E,gain

for n,u,v,Y,W in [(3,42,420,432,425),(4,13,230,136,235)]:
    for flag in (False,True):
        d=F(Y,10000) if flag else F(u,1000)
        a=F(W if flag else v,1000)
        J,E,g=endpoint(n,d,a,flag,400 if flag else 80)
        if not flag:
            assert J<F(-452 if n==3 else -201,1000)
            assert E<F(441909 if n==3 else 193709,10**6)
        assert J+E<F(-5 if n==3 else -6,1000)
        print(n,flag,'A >=',1-d,'upper numerators over 1000000',*[1+y*10**6//1 for y in (J,E,J+E)],'gain floor',g*10**6//1)
