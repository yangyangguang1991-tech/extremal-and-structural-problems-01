"""Independent lower bounds from explicit zonal polynomials and rational logs."""
from fractions import Fraction as F
from math import factorial as fac, isqrt
from functools import lru_cache

@lru_cache(None)
def ratio(j):
    r=F(1,2*j+1)
    lo=2*sum(r**(2*k+1)/(2*k+1)for k in range(21))
    return lo,lo+2*r**43/(43*(1-r*r))

def zonal(k,n,t):
    # Terminating hypergeometric representation in (1-t)/2.
    term=total=F(1)
    for j in range(k):
        term*=F((j-k)*(j+k+n-1),(n+2*j)*(j+1))*(1-t)
        total+=term
    assert -1<=total<=1
    return total

def test(m,n,bound):
    a,b=ratio(1)
    N=(2,n+2,2*n+2)[m-1]
    H=lambda i:sum(F(1,j)for j in range(1,i+1))
    M=H(n-1)-H(n//2)-b if n%2 else a+H(n//2-1)-H(n-1)
    pts=[(-1,1,b)]if m==1 else [(-F(1,n+1),n+1,ratio(n+1)[1])]if m==2 else [(-1,1,b),(0,2*n,0)]
    v=sum(ratio(i)[0]for i in range(1,N))+F(n,2)*sum(c*(M-u)for t,c,u in pts)
    lower=[]
    for k in range(1,81):
        w=1+sum(c*zonal(k,n,t)for t,c,u in pts)
        assert 0<=w<=N
        if k<=m:assert w==0
        D=k*(k+n-1)
        # Round only the square root in the denominator, upwards.
        Q=2**90
        q=isqrt(D*Q*Q)
        top=q+(q*q<D*Q*Q)
        g=F(fac(k+n-1),fac(k-1)*D**(n//2))
        if n%2:g*=F(Q,top)
        v+=F(n*(2*k+n-1),2*D)*(g-1)*w
        if k in (30,80):lower.append(v)
    assert lower[1]>=lower[0]>F(bound,1000)
    print(m,n,*(int(x*10**6)for x in lower))

def main():
    print("Moment dimension lower numerators at 30 and 80 in millionths")
    for m,n0,z in [(1,5,[725,2785,6686,13648]),(2,7,[442,2491,5974,11618,20574]),
                  (3,8,[141,2240,5679,11065,19320,31870,50961,80191,125412,196290])]:
        for n,v in enumerate(z,n0):test(m,n,v)
        n=n0+len(z)
        N=(2,n+2,2*n+2)[m-1]
        assert (N*fac(n))**2>((m+1)*(m+n))**n and (n+1)**2>3*(m+1)*(m+n+1)

if __name__=='__main__':
    if not __debug__:raise SystemExit("Enable assertions")
    main()
