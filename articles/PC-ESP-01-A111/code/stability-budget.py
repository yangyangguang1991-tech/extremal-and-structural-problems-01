"""Integer tests for two analytic error bounds."""
from fractions import Fraction as F
from math import comb,isqrt

cases=[[1],[1,1],[1,3],[1,2,6,9],[1,1,1,99,17],[1,1,2,3,5,8,13,21]]
for weights in cases:
    d=len(weights)
    alpha=[F(t,sum(weights)) for t in weights]
    c=F(1,d)
    for n in [2,3,10,33,100]:
        upper=sum(min(2*x,(1-x)/n) for x in alpha)
        assert upper<=F(d-1,n)
        # Bound the exact expected squared Hellinger distance from above.
        # Bound 2 sqrt(x k/n) below by integer arithmetic.
        h=0
        for x in alpha:
            for k in range(n+1):
                z=x*k/n
                root=F(isqrt((z.numerator*10**50)//z.denominator),10**25)
                h+=comb(n,k)*x**k*(1-x)**(n-k)*(F(k,n)+x-2*root)
        assert h<=upper+F(2*d,10**25)
    for N in range(1,401):
        ni=[int(N*(x+c)/2) for x in alpha]
        assert sum(ni)<=N
        B=2*sum(min(2*x,(x+c)**2/(c*(k+1))) for x,k in zip(alpha,ni))
        assert B<=F(8*d,N)
        s=0
        while (1<<s)*d<N:s+=1
        assert s<=N and F(1,2**s)<=F(d,N)
    print(d,sum(weights),5,400)
