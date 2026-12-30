"""Check the exact integer packing and the cell recovery by an independent direct sum.
Prime fields only. Compute every normalized point, with no use of rank to
generate its weight. Cross-check the integer totals inside every pivot class,
without using the high-digit colours. Large primes exercise the uncoloured case.
"""
from itertools import product,combinations
from random import Random
from math import comb,prod,lcm
from functools import lru_cache
def test(p,k,d,sample=0):
    r=k-d
    E=max(0,min(d,r)-3)
    M=sum(comb(k-2,t) for t in range(d))
    small=p<=M
    @lru_cache(None)
    def terms(i,h):
        sets=[S for t in range(d) for S in combinations(range(i+1,h),t)]
        return [(s,p**j if small else 1) for j,s in enumerate(sets)]
    # Pascal matrix on reversed column indices. Its admissible minors
    # are tested separately by direct determinants for these dimensions.
    A=[[comb(k-1-h,r-1-l) for h in range(k)] for l in range(r)]
    def det(X):
        if not X:return 1
        return sum((-1)**i*c*det([row[:i]+row[i+1:] for row in X[1:]]) for i,c in enumerate(X[0]))
    divisor=1
    for s in range(1,r+1):
        for J in combinations(range(k),s):
            if all(h<d+j+1 for j,h in enumerate(J)):
                m=abs(det([[row[h] for h in J] for row in A[:s]]))
                assert m
                divisor=lcm(divisor,m)
    C=divisor*100*(k+1)**(4*k)*p**(M if small else 0)
    B=C*p**(d+E)
    w=[sum(row[h]*B**l for l,row in enumerate(A)) for h in range(k)]
    @lru_cache(None)
    def point(P):
        i=next(j for j,x in enumerate(P) if x)
        assert P[i]==1
        return sum(w[h]*P[h]*sum(c*p**len(s) for s,c in terms(i,h) if all(not P[x] for x in s)) for h in range(i+1,k) if P[h])
    coeffs=[(0,)*t+(1,)+a for t in range(d) for a in product(range(p),repeat=d-t-1)]
    total=0
    rng=Random(241)
    for I in combinations(range(k),d):
        V=[(t,h) for t,i in enumerate(I) for h in range(i+1,k) if h not in I]
        R=[[int(i==h) for h in range(k)] for i in I]
        seen={}
        grid=product(range(p),repeat=len(V))
        if sample and p**len(V)>sample:grid={tuple(rng.randrange(p) for _ in V) for j in range(sample)}
        if sample and d==3 and r>=4:
            # Include bases with two zero columns and a variable pure column.
            J=[h for h in range(k) if h not in I]
            if J[2]>I[0]:
                grid=set(grid)
                for a in range(p):
                    grid.add(tuple(a if t==0 and h==J[2] else 0 for t,h in V))
        for a in grid:
            for (t,h),x in zip(V,a):R[t][h]=x
            points=[tuple(sum(c*b for c,b in zip(u,col))%p for col in zip(*R)) for u in coeffs]
            z=sum(point(P) for P in points)
            # The coordinate-zero counts are part of the mathematical label.
            zero=[sum(1<<a for a,v in enumerate(col) if not v) for col in zip(*points)]
            def count(S):
                t=zero[S[0]]
                for h in S[1:]:t&=zero[h]
                return t.bit_count()
            key=(z,tuple(count(S) for j in range(1,d+1) for S in combinations(range(k),j)))
            assert key not in seen,(p,k,d,a,I,seen.get(key))
            seen[key]=a
        total+=len(seen)
    if not sample:
        assert total*prod(p**d-p**i for i in range(d))==prod(p**k-p**i for i in range(d))
    print(p,k,d,total,"sampled" if sample else "exhaustive")
for params in [(2,5,3),(3,5,3),(2,6,3),(3,6,3),(2,7,3),(2,7,4),(11,5,3,140),(17,6,3,45),(17,7,3,8)]:
    test(*params)
