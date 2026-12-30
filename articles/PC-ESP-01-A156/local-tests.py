from fractions import Fraction as Q
from math import prod
def cuts(A,B,c,D):
    n=len(A)
    a,b=sorted(A),sorted(B)
    assert D==max(a[-1],b[-1])-min(a[0],b[0])
    assert len(b)==n and c==abs(prod(a)-prod(b))
    assert all(sum(x**k for x in a)==sum(x**k for x in b) for k in range(1,n))
    if (-1)**n*(prod(a)-prod(b))<0:a,b=b,a
    for i in range(1,n):
        if max(a[i-1],b[i-1])>=min(a[i],b[i]):continue
        s=sum(b[:i])-sum(a[:i])
        # Recompute the divided difference by weighting all last steps.
        M={}
        for j in range(i):
            for k in range(n-i):
                w=Q(1,a[i+k]-b[j])
                M[j,k]=w*(1 if j==k==0 else M.get((j-1,k),0)+M.get((j,k-1),0))
        assert (-1)**(n-i)*s==c*M[i-1,n-i-1]>=1
    assert (c*4**(n-1))**2*(D**2+4)>=4*D**(2*n)
def pm(*t):
    return tuple(y for x in t for y in (-x,x))
for t in range(6,200):
    cuts((0,t+1,2*t-1),(1,t-1,2*t),2*t*(t-1),2*t)
    cuts((1,t,3*t+3,4*t+2),(0,t+2,3*t+1,4*t+3),6*t*(t+1)*(2*t+1),4*t+3)
    cuts(pm(t-5,2*t+4,3*t-1),pm(t+5,2*t-4,3*t+1),480*t*(t*t-1)*(t*t-9),6*t+2)
U,V=3,2
for j in range(2,52):
    U,V=3*U+4*V,2*U+3*V
    a=(1+U,1-U,-2+V,-2-V,2)
    cuts(a,[-x for x in a],8*V*V*(V*V-4),2*(1+U))
print('632 parameter instances in four families, including every positive paired gap')