"""Check four finite cases by projections. Use Python 3.12 with assertions."""
from itertools import product
from math import comb, gcd
import json

def check(a,b,n):
    m=a*b
    assert gcd(a,b)==1
    t,r=divmod(n*(n+1)//2,m)
    assert r==0
    # Cells are ordered by the position of the last input, then by depth.
    def cells(w,d):
        return tuple(sum(comb(i,h)*w[j-h] for h in range(i+1))%d
                     for j in range(len(w)) for i in range(j+1))
    def keep(d,cap):
        # At a prefix, the increment at depth i is a binomial dot product
        # of the reversed suffix. The new digit has coefficient 1.
        C=[[] for _ in range(n)]
        for j in range(n):
            C[j]=[tuple(comb(i,h)%d for h in range(1,i+1)) for i in range(j+1)]
        hist=[0]*d
        tail=[0]*n
        def rec(j,budget):
            if j==n:
                yield tuple(tail)
                return
            shift=[sum(k*tail[j-1-l] for l,k in enumerate(c))%d for c in C[j]]
            for u in range(d):
                tail[j]=u
                remaining=budget
                i=0
                for k in shift:
                    x=(k+u)%d
                    hist[x]+=1
                    i+=1
                    if hist[x]>cap:
                        remaining-=1
                        if remaining<0:break
                if remaining>=0:yield from rec(j+1,remaining)
                for k in shift[:i]:hist[(k+u)%d]-=1
        yield from rec(0,1)

    A=[cells(w,a) for w in product(range(a),repeat=n)]
    A=[v for v in A if sum(max(0,v.count(i)-b*t) for i in range(a))<=1]
    lookup=[next(j for j in range(m) if j%a==x and j%b==y)
            for x in range(a) for y in range(b)]
    hist=[0]*m
    zero=nb=0
    for w in keep(b,a*t):
        v=cells(w,b)
        assert sum(max(0,v.count(i)-a*t) for i in range(b))<=1
        nb+=1
        for u in A:
            f=[0]*m
            extra=-1
            for i,j in zip(u,v):
                k=i*b+j
                f[k]+=1
                if f[k]>t:
                    if extra>=0:break
                    extra=k
            else:
                if extra<0:zero+=1
                else:
                    low=f.index(t-1)
                    hist[(lookup[extra]-lookup[low])%m]+=1
    return dict(m=m,n=n,small=len(A),large=nb,zero=zero,total=sum(hist),histogram=hist)

if __name__=='__main__':
    for a,b,n in [(3,5,5),(3,7,6),(2,7,7),(2,9,8)]:
        print(json.dumps(check(a,b,n),separators=(',',':')),flush=True)
