"""Small exact examples of collective gains for products of rank-two spectra."""
from itertools import combinations_with_replacement, combinations
from math import prod
import json

def purity(a):
    # Unnormalized Walsh moment, including the 1/d factor.
    n = len(a)
    total = 0
    for i in range(n):
        f = [u*a[j^i] for j,u in enumerate(a)]
        h = 1
        while h<n:
            for j in range(0,n,2*h):
                for k in range(j,j+h):
                    u,v = f[k],f[k+h]
                    f[k],f[k+h] = u+v,u-v
            h *= 2
        total += sum(x**4 for x in f)
    assert total%n==0
    return total//n

def amplitudes(r):
    a = [1]
    for u in r:
        a = [x for b in a for x in (b*u,b)]
    return a

def f(x):
    return x**8+14*x**4+1

def check(r):
    a = amplitudes(r)
    sep = prod(map(f,r))
    indices = [i for i in range(len(r)) if r[i]<prod(r[i+1:])]
    assert (a!=sorted(a,reverse=True))==bool(indices)
    assert sep==purity(a)
    target=purity(sorted(a,reverse=True))
    if not indices:
        assert target==sep
        return 0,0
    i=indices[0]
    j=next(j for j in range(i+2,len(r)) if r[i]<prod(r[i+1:j+1]))
    block=r[i:j+1]
    b=amplitudes(block)
    n=len(b)//2
    D=[b[y]**2-b[2*n-1-y]**2 for y in range(n)]
    assert all(x>0 for x in D[:-1]) and D[-1]<0
    planes={tuple(sorted([n-1,u,v,(n-1)^u^v])) for u,v in combinations(range(n-1),2)}
    lower=168*sum(abs(prod(D[y] for y in p)) for p in planes)
    gain=purity(b[:n-1]+[b[n],b[n-1]]+b[n+1:])-purity(b)
    assert gain>=lower>0
    assert target-sep>=gain*prod(map(f,r[:i]+r[j+1:]))
    if len(block)==3:assert gain==lower
    if len(r)==3:
        x,y,z=(t*t for t in r)
        assert target-sep==168*(y*z-x)*(x*z-y)*(x*y-z)*(x*y*z-1)
    return len(block),gain-lower

stats={}
strict_extra=0
for size in (3,4,5):
    for w in combinations_with_replacement((1,2,3,4,5,8),size):
        k,e=check(w[::-1])
        stats[k]=stats.get(k,0)+1
        strict_extra+=int(e>0)
for size in (4,5,6,7):
    k,e=check((2**(size-2),)+(2,)*(size-1))
    assert k==size
    stats[k]=stats.get(k,0)+1
    strict_extra+=int(e>0)
print(json.dumps(dict(instances=sum(stats.values()),by_block_length=stats,strict_extra=strict_extra),sort_keys=True))
