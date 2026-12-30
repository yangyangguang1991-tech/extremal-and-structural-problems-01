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
def check(a,b):
    D=max(a+b)-min(a+b)
    n=len(a)
    z=Q((n-1)*prod(D-1-n+2*j for j in range(1,n)),4**(n-2))
    cuts(a,b,z,D)
for t in range(3,200):
    check((0,t+1,2*t-1),(1,t-1,2*t))
    check((1,t,3*t+3,4*t+2),(0,t+2,3*t+1,4*t+3))
L,V=3,1
s,q=2,1
for j in range(1,31):
    L,V=3*L+8*V,L+3*V
    assert L*L-8*V*V==1
    a=((1+L)//2,(1-L)//2,-1+V,-1-V,1)
    check(a,tuple(-i for i in a))
    s,q=9*s+20*q,4*s+9*q
    assert s*s-5*q*q==-1
    w,z=Q(s+q,2),Q(s-q,2)
    a=pm(2*q+Q(1,2),w-1,z+1)
    b=pm(2*q-Q(1,2),w+1,z-1)
    x=2*q+Q(1,2)
    assert all((v+x).denominator==1 for v in a+b)
    check(tuple(int(v+x) for v in a),tuple(int(v+x) for v in b))
print('454 exact lower-bound equalities and the cut identities')
assert Q(1,3)+15-4-Q(35,6)*Q(5,2)==Q(-13,4)
for m,s,t,v in [(8,4,2,Q(7,4)),(10,5,5,Q(131,20)),(12,4,1,Q(25,12))]:
    assert -Q(1,t)+Q(15,16-4*s+t)-Q(m*m-1,12)==v
print('first obstruction and three conjugate comparisons')