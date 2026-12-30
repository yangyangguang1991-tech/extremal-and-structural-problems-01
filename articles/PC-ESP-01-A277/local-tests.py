"""Exact upper bounds via harmonic homogeneous polynomials. Run with Python 3.10+."""
from fractions import Fraction as F
from math import comb, prod, isqrt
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

def H(n):
    return sum(F(1,k) for k in range(1,n+1))

def Z(n,k,t):
    ans=F(0)
    a=F(1)
    for i in range(k//2+1):
        ans+=comb(k,2*i)*a*t**(k-2*i)
        a*=(t*t-1)*F(2*i+1,n+2*i)
    return ans

def bound(n,m,L):
    pairs=[[(F(-1),1)],[(F(-1,n+1),n+1)],[(F(-1),1),(F(0),2*n)]][m-1]
    N=1+sum(j for _,j in pairs)
    M=H(n-1)-H((n-1)//2)-logpair(2)[0] if n&1 else logpair(2)[1]+H(n//2-1)-H(n-1)
    upper=logpair(N)[1]+F(n,2)*sum(j*(M-logpair((1-t).numerator)[0]+logpair((1-t).denominator)[1]) for t,j in pairs)
    for k in range(1,L+1):
        W=1+sum(j*Z(n,k,t) for t,j in pairs)
        assert 0<=W<=N and (k>m or W==0)
        lam=k*(k+n-1)
        P=prod(range(k,k+n))
        den=F(isqrt((lam**n)<<160),1<<80)
        assert den**2<=lam**n<(den+F(1,1<<80))**2 and den>0
        upper+=F(n*(2*k+n-1),2*lam)*(P/den-1)*W
    a=F(n*(n-1)*(n-2),12)
    assert a<=L**2
    return upper+N*n*a/L**2

if __name__=='__main__':
    for m,cases in enumerate(((306,452,201),(397,800,1062,1036,543),(435,927,1339,1541,1383,673)),1):
        for n,c in enumerate(cases,2):
            u=bound(n,m,80)
            assert u<F(-c,1000),(m,n,float(u))
            print(m,n,'strict upper numerator over 1000000',1+u*10**6//1)

for n,beta,U,B,b,cap in [(3,F(9,20),F(8,5),F(5),F(1,4),F(24,5)),(4,F(29,50),F(177,100),F(27,4),F(2159,10000),F(67,10))]:
    d=n+1
    def g(k):
        lam=k*(k+n-1)
        return F(prod(range(1,n+1))*2**100,isqrt((lam**n)<<200))
    for k in [3,4]:
        ratio=F(k*(k+n-1),(k-1)*(k+n-2))
        w=F(k,2*k+n-1) if k==3 else F(1,2)
        assert ratio**n<(1+(U-1)/w)**2
    high=2*beta*((d+beta+d*U)/(2*n*n)+F(2,d))
    assert high<1
    c3=2*beta*(2+F(d,2))-F(4*d,d+2)
    assert c3>0
    low=d*(d-beta)/(d+2)-2*d*g(2)-c3*g(3)
    assert low>0
    assert 8*(d-2)**2*(d+2)*16<=25*(d+4)**2*(d-1)
    e=F(1,2000)
    logB=logpair(B.numerator)[0]-logpair(B.denominator)[1]
    assert (B*logB-B+1)/(B-1)**2>b
    a=b-g(4)-e
    c=F(1,2)-b
    assert a>0 and c>0 and b-g(2)-e+F(53,240)*a*c/(a+c)>F(1,10000)
    assert 1/(2*cap)-g(3)>=e
    for t in (F(0),F(1),F(2),F(3)):
        assert t**2-(t+2)**2*(7*t/60-F(1,50))==F(4,625)+(t-F(2,5))**2*(F(23,50)-7*t/60)
    print('dimension',n,'beta',beta,'higher ratio',high,'lower surplus floor per million',low*10**6//1,'antipodal bounds verified')
