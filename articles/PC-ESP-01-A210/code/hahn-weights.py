"""Exact grid recurrences and character tests. No floating-point decisions."""
from fractions import Fraction as F
from math import comb

def hahn(n,h):
    u=[F(1)]
    e=h*(h+1)
    for j in range(n):
        prev=u[-2] if j else F(0)
        u.append(u[-1]+(j*(n-j+1)*(u[-1]-prev)-e*u[-1])/((j+1)*(n-j)))
    assert sum(x*x for x in u)==F(comb(n+h+1,h)*(n+1),comb(n,h)*(2*h+1))
    E=0
    for j in range(n+1):
        a=(j+1)*(n-j)
        following=u[j+1] if j<n else F(0)
        left=a*a*(following-u[j])**2+e*a*u[j]*following
        E+=e*(n-2*j)*u[j]**2
        assert E==left
    return u

def verify(n,h):
    u=hahn(n,h)
    w=[(4*j*(n-j)-h*(h+1))*u[j] for j in range(n+1)]
    M=max(map(abs,w))
    D=[1+(-1)**j*x/M for j,x in enumerate(w)]
    assert min(D)>=0
    k=n-h-3
    for j in range(k+1):
        assert sum(comb(n-k,t)*D[j+t] for t in range(n-k+1))==2**(n-k)
    # z=i. Evaluate the original and modified character sums.
    base=[(-1)**j*comb(n,j)*u[j] for j in range(n+1)]
    mod=[(-1)**j*comb(n,j)*w[j] for j in range(n+1)]
    def evaluate(c):
        return (sum(c[::4])-sum(c[2::4]),sum(c[1::4])-sum(c[3::4]))
    # Differential identity on the unit circle with the central phase removed.
    # Reconstruct the coefficients after z d/dz acts twice.
    assert [(n*n-(2*j-n)**2-h*(h+1))*v for j,v in enumerate(base)]==mod
    x,y=evaluate(base)
    # (1-z)^(n-h) sum binom(h,j)^2 z^j .
    b=[sum((-1)**r*comb(n-h,r)*comb(h,j-r)**2
           for r in range(max(0,j-h),min(j,n-h)+1)) for j in range(n+1)]
    assert base==b and (x or y)
    v,t=evaluate(mod)
    assert v*y==t*x and v*x+t*y>0
    return n,k,h

for n in (12,20,32,50,80,120):
    for h in sorted({n//5,n//3,n//2,2*n//3}):
        print("n, k, h",verify(n,h))
