"""Exact dyadic cut tests. Unnormalized ordered integer spectra."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from random import Random
from itertools import accumulate
import json
if not __debug__:
    raise RuntimeError("Use Python without -O")
assert 128*(2+2*Q(1415,1000))+64<683 and Q(1415,1000)**2>2
assert (1+Q(23,5**7))**6<2
assert Q(128,512)+Q(32,512**2)<1
rng=Random(1103)
tests=0
for n in range(10):
    N=2**n+1
    samples=[[1]*N,[1]+[0]*(N-1),[2**(n+5)//(i+1) for i in range(N)]]
    samples += [sorted([rng.randrange(1,4096) for _ in range(N)],reverse=True) for _ in range(32)]
    if N<=9:
        samples += [list(a[::-1]) for a in combinations_with_replacement(range(4),N) if a[-1]]
    for a in samples:
        A=list(accumulate(a,initial=0))
        H=list(accumulate([v*v for v in a],initial=0))
        total=0
        for j in range(n+1):
            k=2**j
            cost=128*A[k]*a[k]+16*(k+1)*a[k]**2
            total+=cost
            assert 2*(H[k]-H[k//2])>=k*a[k]**2
            assert A[k]**2<=k*H[k]
        assert total<=683*H[-1]
        tests+=1
branches=[0,0]
for n in range(1,12):
    N=2**n+1
    for delta in [Q(1),Q(1,2),Q(1,1000)]:
        eps=(delta/512)**2
        for a in [[1]*N,[1]+[0]*(N-1),[N*N]+[1]*(N-1)]:
            H=list(accumulate([v*v for v in a],initial=0))
            for j in range(n+1):
                k=2**j
                if k*a[k]**2<=eps*H[k]:
                    assert 128*sum(a[:k])*a[k]+16*(k+1)*a[k]**2<=delta*H[k]
                    branches[0]+=1
                    break
            else:
                assert H[1]*(1+eps/2)**n<=H[-1]
                branches[1]+=1
assert min(branches)>0
print(json.dumps(dict(spectra=tests,absorption=branches[0],empty_cut=branches[1]),indent=2))
