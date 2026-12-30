"""Exact finite checks for sine coefficients and the measure kernel. Python 3."""
from fractions import Fraction as F
from itertools import product
from math import comb

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def polynomial(n,coef):
    # P(t)/sin(t) = sum c[k] U_(k-1)(cos(t)).
    q=[F(0)]*n
    for k in range(1,n+1):
        for r in range((k-1)//2+1):
            j=k-1-2*r
            q[j]+=coef[k]*(-1)**r*2**j*comb(k-1-r,r)
    return q

def velocity(n,c,C):
    q=polynomial(n,c)
    v=dot(q,[C**j for j in range(n)])
    w=dot(q[1:],[j*C**(j-1)for j in range(1,n)])
    assert v>0
    a=(C*C-1)*w/v
    # Construct the numerator of (C-x) times the root-polynomial derivative.
    num=[F(0)]*(n+1)
    for j,b in enumerate(q):
        if j:num[j-1]+=j*b
        num[j]+=(a-(n-1)*C)*b
        num[j+1]+=(n-1-j)*b
    out=[F(0)]*n
    for k in reversed(range(n)):
        out[k]=-num[k+1]
        num[k]-=C*out[k]
    assert num[0]==0
    ans=[F(0)]*(n+1)
    for k in reversed(range(1,n+1)):
        ans[k]=out[k-1]/(2**(k-1))
        u=polynomial(k,[0]*k+[1])
        for j,t in enumerate(u):out[j]-=ans[k]*t
    assert not any(out) and ans[n]==0
    return ans

def sine():
    count=0
    for n in range(2,11):
        # Sum of the perturbation coefficients is below one. Signs at the
        # successive extrema of sin(nt) alternate, so all n-1 roots are simple.
        for bit in range(1<<(n-1)):
            c=[F(0)]+[F((bit>>j)&1,2*n) for j in range(n-1)]+[F(1)]
            for b in (F(3,2),F(2),F(5)):
                ch=lambda j:(b**j+b**(-j))/2
                sh=lambda j:(b**j-b**(-j))/2
                ans=velocity(n,c,ch(1))
                W=sum(c[k]*sh(k) for k in range(1,n+1))
                L=sh(1)*sum(k*c[k]*ch(k)for k in range(1,n+1))/W
                for j in range(1,n):
                    if c[j]:continue
                    direct=0
                    for k in range(1,n+1):
                        if k==j:continue
                        G=2*b**(-max(j,k))*sh(min(j,k))/sh(1)
                        factor=-ch(k)/sh(k) if k<j else 1
                        direct+=c[k]*G*(L+k*sh(1)*factor)
                    assert direct==ans[j] and direct>0
                    count+=1
    print("Missing coefficients checked",count)

def measure():
    # u_i=2i log(2), v=j log(2). Use positive masses at positive nodes.
    # The ratio L/log(2) and both terms of K(v)/v are rational.
    b=F(2)
    sh=lambda i:(b**i-b**(-i))/2
    ch=lambda i:(b**i+b**(-i))/2
    count=0
    for mass in product(range(3),repeat=4):
        if not any(mass):continue
        nodes=[(2*i,F(v,sum(mass))) for i,v in enumerate(mass,1) if v]
        L=sum(w*ch(i)for i,w in nodes)/sum(w*sh(i)/i for i,w in nodes)
        for j in range(1,11):
            low=b**(-j)*sum(w*(L*sh(i)/i-ch(i))for i,w in nodes if i<=j)
            high=sh(j)*sum(w*b**(-i)*(L/i+1)for i,w in nodes if i>j)
            tail=sum(w for i,w in nodes if i>j)
            assert low>=0 and high>=sh(j)*b**(-8)*tail
            assert (low+high>0)==(tail>0)
            count+=1
    print("Kernel comparisons checked",count)

if __name__=='__main__':
    if not __debug__:raise SystemExit("Assertions must be enabled")
    sine()
    measure()
