"""Independent checks for 206-208. Python standard library. Run without -O.
Direct affine maps are indexed by the images of 000,100,010,001.
There are no input files, transformed amplitudes or numerical tolerances.
"""
import json
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def cube(x,y,z,t):
    return x,y,z,t,x^y^z,x^y^t,x^z^t,y^z^t

def direct(a):
    support=[k for k,x in enumerate(a) if x]
    ans=0
    for x,y,z,t in product(support,repeat=4):
        ans+=a[x]*a[y]*a[z]*a[t]*a[x^y^z]*a[x^y^t]*a[x^z^t]*a[y^z^t]
    return F(ans,sum(x*x for x in a)**4)

def budgets():
    x=F(1,25)
    lo,w=F(99,100),F(21,100)
    assert 14*lo**4-14*w**4/12-28*w*w>12
    assert 8*(lo**7-w**7)-56*w**3-168*w**5>6
    assert 1-(1+x)**(-4)<4*F(1,20)*F(19,20)*F(9,10)**2<F(1,6)
    assert 4*F(9,10)*(1-8*F(1,20)*F(19,20))>2
    assert (14+x*x)/2<4*(1+F(97,100))
    assert F(97,100)**2<F(19,20)
    assert 1-4*x*x>=lo and F(1,5)+4*x*x<=w
    assert 6-48*w**3>=F(11,2)
    assert 1+8*x<=F(4,3)
    c=F(8,25)
    assert F(1,10)+F(2,3)*x**2<c**2
    C=(14+112*x)/3+F(448,9)*F(1,5)*c+F(224,9)*c*c
    assert C==F(7434,625) and 12-C>=F(1,10)
    assert F(11,2)-6*C*4*x*x>=5
    return str(C)

def off_decomposition():
    # Independent of matrix positivity. The diagonal K consists of 0,5,10,15.
    K={0,5,10,15}
    groups={0:[],1:[],2:[],4:[]}
    for p in product(range(16),repeat=4):
        img=cube(*p)
        if not set(img)<=K:
            assert (sum(z not in K for z in img)>=4)
            groups[img.count(0)].append(img)
    rng=Random(379)
    for n in range(16):
        a=[rng.randrange(0,9) for _ in range(16)]
        if n==0:a=[1]*16
        if n==1:a=[int(i in K) for i in range(16)]
        if n==2:a=[int(i not in K) for i in range(16)]
        s=a[0]
        W=sum(x*x for x in a[1:])
        U=sum(a[i]**2 for i in range(16) if i not in K)
        L=sum(a[i]**4 for i in range(16) if i not in K)
        E={k:sum(prod(a[i] for i in q) for q in sets) for k,sets in groups.items()}
        assert E[4]==14*s**4*L
        assert E[2]<=84*s*s*W*L
        assert E[1]**2<=56**2*s*s*W**3*U**2*L
        assert E[0]<=14*W**2*U**2
    return {str(k):len(v) for k,v in groups.items()}

a=[200,10,10,10,9,8,8,8,7,6,6,6,5,5,5,4,3,2]+14*[0]
b=a.copy()
b[16],b[18]=b[18],b[16]
f=direct(a)
assert f==direct(b)==F(320166152309275163,347534329548848642)
g=direct([60,7,6,5,4,3,2,2,1]+7*[0])
assert g==F(7035375557317,8187138146304)
# Evaluate all affine functions on the unequal-pair representatives.
S=[0,4,8,13,16,17]
masks={tuple(((x&u).bit_count()+v)%2 for x in S) for u in range(32) for v in range(2)}
assert masks=={t for t in product(range(2),repeat=6) if sum(t)%2==0}
print(json.dumps(dict(rank9=str(g),rank18=str(f),offBound=budgets(),
                      mapsByOriginMultiplicity=off_decomposition(),
                      affineRestrictions=len(masks)),indent=2))
