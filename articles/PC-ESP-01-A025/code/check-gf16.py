"""A025. Direct all-subspace check of the proposed weights in dimension four over GF(16).

Run python -B check-gf16.py with Python 3.12 and assertions enabled.
No external data or packages are needed. This calculation tests one field
and one parameter pair. It does not establish the asymptotic upper bound.
"""
if not __debug__:
    raise RuntimeError("Enable assertions.")
from itertools import combinations, product
from math import prod, isqrt

q=16
k=4
d=2
r=2
N=3
def mul(a,b):
    # Polynomial basis modulo X^4 + X + 1, low coefficient first.
    result=0
    while b:
        if b&1:
            result^=a
        b >>= 1
        a <<= 1
        if a&16:
            a^=19
    return result
M=[[mul(a,b) for b in range(q)] for a in range(q)]
for a in range(1,q):
    assert set(M[a])==set(range(q))
    for b in range(q):
        assert M[a][b]==M[b][a]
        for c in range(q):
            assert M[a][b^c]==M[a][b]^M[a][c]
            assert M[M[a][b]][c]==M[a][M[b][c]]
masks=range(1<<k)
def primes(n):
    a=11
    while n:
        if all(a%t for t in range(2,isqrt(a)+1)):
            yield a
            n-=1
        a+=2
# One residue for each zero set and each (leading index, zero set, digit coordinate).
P=list(primes(len(masks)*(1+k*k)))
A=prod(P)
CRT=[(A//p)*pow(A//p,-1,p) for p in P]
assert all(0<=t<A and t%p==1 and t%(A//p)==0 for t,p in zip(CRT,P))
# The first row is nonzero through the third position. Every two-column
# determinant is a nonzero difference of integers between zero and three.
C=6*100*5**16*8
B=C*q**d
W=[3-h+B for h in range(k)]
def weight(v):
    i=next(j for j,a in enumerate(v) if a)
    assert v[i]==1
    zeros=sum((x==0)<<h for h,x in enumerate(v))
    aux=0
    for mask in masks:
        if mask & ~zeros:
            continue
        aux+=CRT[mask]
        for h,x in enumerate(v):
            aux+=(x>>1)*CRT[len(masks)+(i*len(masks)+mask)*k+h]
    # For d=2 the admissible sets are the empty set and singletons.
    main=0
    for h in range(i+1,k):
        beta=1+sum(q*2**(u-i) for u in range(i+1,h) if not v[u])
        main+=W[h]*v[h]*beta
    return 1+aux+A*main
points={(0,)*i+(1,)+tail for i in range(k) for tail in product(range(q),repeat=k-i-1)}
values={x:weight(x) for x in points}
assert len(values)==4369 and min(values.values())>0
seen=set()
cells=[]
for i,j in combinations(range(k),d):
    free=[(t,h) for t,a in enumerate([i,j]) for h in range(a+1,k) if h!=j]
    R=[[int(h==t) for h in range(k)] for t in (i,j)]
    count=0
    for word in product(range(q),repeat=len(free)):
        for (t,h),x in zip(free,word):
            R[t][h]=x
        a,b=R
        s=values[tuple(b)]
        for u in range(q):
            s+=values[tuple(x^M[u][y] for x,y in zip(a,b))]
        if s in seen:
            raise ArithmeticError((i,j,word))
        seen.add(s)
        count+=1
    cells.append(count)
assert cells==[65536,4096,256,256,16,1]
assert len(seen)==(q*q+1)*(q*q+q+1)==70161
print("GF(16)",len(points),"points,",len(seen),"distinct subspace sums,",len(P),"auxiliary residues.")
print("Pivot class sizes",cells)
