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

M = 6
assert [n for n in range(12) if n*(n+1)%12==0]==[0,3,8,11]
for p, r, proof, bases in [
 ('4553','311250','3243210540210540',[8,12,20,24]),
 ('2342','045012042342','4534501231204534',[3,15,27]),
 ('0412','155442152445','1540510540543513',[11,23])]:
    x = digits(p+r*6)
    assert row(x,4)[:16]==row(x,16)[:16]==digits(proof)
    square = Counter(a for i in range(4,16) for a in row(x,i)[4:16])
    assert list(sorted(square.values())) == [24]*6
    print(p,[(n,check(x[:n])) for n in bases])
