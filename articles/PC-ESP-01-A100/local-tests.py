"""Local power substitution and rational Bernstein enclosures."""
from fractions import Fraction as Q
from math import comb,lcm
def check(num,den,N,steps):
    # (den^2 U, den^2 V) with e=1-s
    a=[(den+num)**2,-2*num*(den+num),num*num,0]
    b=[(den-num)**2,2*num*(den-num),num*num,0]
    w=[a[j]+b[j]-(b[j-1] if j else 0) for j in range(4)]
    D=lcm(*range(1,2*N+2,2))
    P=[sum(c*(D//(2*(k-j)+1)) for j,c in enumerate(w) if 0<=k-j<=N)-
       (D*(a[k]+b[k]) if k<4 else 0)for k in range(N+4)]
    assert P.pop(0)==0
    n=len(P)-1;u=lcm(*(comb(n,j) for j in range(n+1)))
    low=None
    for l in range(steps):
        # Horner substitution for (l+x)/steps, globally scaled by steps^n.
        coeff=[P[-1]]
        for j in reversed(range(n)):
            coeff=[l*r+t for r,t in zip(coeff+[0],[0]+coeff)]
            coeff[0]+=P[j]*steps**(n-j)
        c=[v*(u//comb(n,j)) for j,v in enumerate(coeff)]
        for i in range(n+1):
            z=sum(comb(i,j)*c[j] for j in range(i+1))
            assert z>0,(l,i)
            low=z if low is None else min(low,z)
    b=Q(low,D*den**2*steps**n*u)
    print('curvature',Q(num,den),'intervals',steps,'coefficients',n+1,'floor at scale 10^10',int(b*10**10))
    return b
assert int(check(3,14,20,16)*10**8)==74338
assert check(267,1250,32,128)>0
print('Improved gap constant',Q(1,6)-Q(267,2500))
