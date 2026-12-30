"""Independent Pascal convolution. Run with assertions enabled."""
from math import comb
from collections import Counter
from pathlib import Path
from functools import lru_cache
import re

if not __debug__:
    raise RuntimeError('Enable assertions')

@lru_cache(None)
def coeff(i):
    return [(k, comb(i, k) % M) for k in range(i+1) if comb(i,k) % M]

def row(x, i, period=False, pad=False):
    def at(j):
        if period:
            return x[j % len(x)]
        if j < len(x):
            return x[j]
        return 0
    n = len(x) if period or pad else len(x)-i
    return [sum(c*at(j+k) for k,c in coeff(i)) % M for j in range(n)]

def check(x):
    n = len(x)
    count = Counter(a for i in range(n) for a in row(x,i))
    assert len(count)==M and len(set(count.values()))==1
    return count[0]

def digits(x):
    return [int(t) for t in x]


seed = [0,0,1,1,2,3,2,2,4,2,0,3,-1,-4,0,-2,-6,0,-1,-6,1,1,-4,2]
def x(j):
    k,r=divmod(j,24)
    return seed[r]+k*(seed[r]+seed[-1-r])

def advance(i,j):
    return sum(comb(i,a)*x(j+a) for a in range(i+1))

for j in range(48):
    assert sum(c*x(j+8*r) for r,c in enumerate([1,2,3,2,1]))==0
for e in (3,4,5,6):
    h=3*2**e
    for j in range(32):
        assert (x(j+h)-x(j)-2**(e-2)*[1,-2,1][j%3])%2**e==0
        assert (advance(h,j)-x(j)-2**(e-2)*[-1,-1,2][j%3])%2**e==0
    print('Displacements',e,h)
for M in (4,2):
    coeff.cache_clear()
    n=12*M
    assert all((x(j+n)-x(j))%M==0 for j in range(48))
    y=[x(j)%M for j in range(n)]
    assert row(y,n,True)==y
    hist=Counter(a for i in range(n) for a in row(y,i,True))
    assert len(hist)==M and len(set(hist.values()))==1
    print('Period, square, short side, full side',n,hist[0],check(y[:-1]),check(y))

L=digits('0011')
assert row(L,12,pad=True)==L
for delta,s,a,b in ((0,'010000100110',[1,1,-2],[0,-1,1]),(1,'000101000101',[-2,1,1],[0,2,-2])):
    s=digits(s)
    assert row(s,12,True)==s
    omit=[]
    changes=Counter()
    for j in range(4):
        for z in range(-j-delta,0):
            bit=row(s,z%12,True)[j]
            sign=row(L,z%12,pad=True)[j]*(1-2*bit)
            if sign:
                r=(j-z)%3
                raw=(-1 if z%2 else 1)*(a[r]*j+b[r]-z*a[r-1])
                assert raw%3==0
                omit.append((z,j,sign,raw//3))
                changes[raw//3]+=sign
    assert not any(changes.values())
    print('Removed',delta,sorted(omit))
    for t in (1,2,3):
        n=12*t-delta
        y=[(s[j%12]+(L[j] if j<4 else 0))%2 for j in range(n)]
        print('Ones',n,check(y))
