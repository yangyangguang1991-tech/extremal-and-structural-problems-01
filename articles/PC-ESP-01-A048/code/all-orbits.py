"""Classify all optimal arrangements for the specified rank-eighteen list.
All directions in its affine span are tested. Outside directions are
handled by the injective projection argument in the manuscript.
"""
from itertools import combinations
from functools import reduce
from operator import xor
import json

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")

def rank(rows):
    pivots={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k not in pivots:
                pivots[k]=x
                break
            x ^= pivots[k]
    return len(pivots)

def swap(v,i,j):
    w=list(v)
    w[i],w[j]=w[j],w[i]
    return w

def test(v,h):
    E=[i for i in range(32) if i<(i^h) and v[i]!=v[i^h]]
    n=len(E)
    rows=[sum(1<<j for j in comb) for comb in combinations(range(n),4)
          if reduce(xor,(E[j] for j in comb))==0]
    d=rank([32+x for x in E])
    excess=n-d-rank(rows)
    assert excess>=0
    if excess:
        assert (n,d,excess,len(rows))==(6,5,1,0)
        assert reduce(xor,E)==0
    return excess,E

a=[200,10,10,10,9,8,8,8,7,6,6,6,5,5,5,4,3,2]+[0]*14
b=swap(a,16,18)
extra=[]
for tag,u in [('A',a),('B',b)]:
    for h in range(1,32):
        dim,E=test(u,h)
        if dim:
            extra.append([tag,h,E])
assert [(t,h) for t,h,_ in extra]==[('A',2),('B',1),('B',2)]
c=swap(b,16,17)
def phi(i):
    return (i&28) | ((i&1)<<1) | (((i>>1)&1)^((i>>4)&1))
assert len(set(map(phi,range(32))))==32
assert all(phi(i^j)==phi(i)^phi(j) for i in range(32) for j in range(32))
assert all(c[i]==a[phi(i)] for i in range(32))
def anchor(v):
    return reduce(xor,(i for i,x in enumerate(v) if x and v.count(x)==1))
assert [anchor(u) for u in (a,b)]==[2,0]
print(json.dumps(dict(directions=62,affine_only=59,other=extra,orbits=2),indent=2))
