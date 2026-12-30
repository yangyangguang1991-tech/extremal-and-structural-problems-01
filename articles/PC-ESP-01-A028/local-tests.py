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

M = 8
s = digits('730057154673')
L,R,T = [[(packed >> (3*j)) & 7 for j in range(4)] for packed in (4007,1479,2487)]
assert (L,R,T)==([7,4,6,7],[7,0,7,2],[7,6,6,4])
assert row(s,48,True)==s and all(comb(48,j)%8==0 for j in range(1,4))
tile = [row(s,i,True) for i in range(48)]
assert sorted(Counter(a for v in tile for a in v).values())==[72]*8

def edge(j,i):
    return sum((-1)**(j-k)*comb(j,k)*T[i+k] for k in range(min(4-i,j+1)))%8

def strip(x,i,j):
    return row(x,i,pad=True)[j] if j<4 else 0

for n in [32,80,128,176]:
    x = [(s[j%12]+strip(L,0,j)+strip(R,0,n-1-j)+edge(j,0))%8 for j in range(n)]
    for i in range(n):
        assert row(x,i)==[(tile[i%48][j%12]+strip(L,i,j)+strip(R,i,n-1-i-j)+edge(j,i))%8
                          for j in range(n-i)]
    print(n,check(x))
