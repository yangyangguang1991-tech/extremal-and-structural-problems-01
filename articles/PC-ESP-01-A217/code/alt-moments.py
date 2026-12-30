"""Rank moments of alternating forms over the binary field."""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
from math import prod

def statistic(m,j,h):
    t=m//2
    return prod((F(1,4**h)-F(1,4**r))/(1-F(1,4**r)) for r in range(t-j+1,t+1))

def moment(m,j):
    return F(1,2**((2*((m+1)//2)-1)*j))

def borders():
    data={0:1}
    for m in range(1,31):
        new=Counter()
        for h,N in data.items():
            new[h]+=N*4**h
            new[h+1]+=N*(2**(m-1)-4**h)
        data=+new
        total=2**(m*(m-1)//2)
        assert sum(data.values())==total
        for j in range(m//2+1):
            assert sum(N*statistic(m,j,h) for h,N in data.items())==total*moment(m,j)
    print("Border recurrence verified through dimension",m)

def enumerate_forms(m,modulus):
    q=1<<m
    s=2
    def mul(x,y):
        z=0
        while y:
            if y&1:
                z^=x
            x<<=1
            if x>=q:
                x^=modulus
            y>>=1
        return z
    assert all(len({mul(i,j) for j in range(q)})==q for i in range(1,q))
    def trace(x):
        r=0
        for _ in range(m):
            r^=x
            x=mul(x,x)
        assert r in (0,1)
        return r
    def frob(x,j):
        for _ in range(j):
            x=mul(x,x)
        return x
    edges=list(combinations(range(m),2))
    units=[(1<<(m*i+j))|(1<<(m*j+i)) for i,j in edges]
    pivots={}
    complement=[]
    sub=[]
    def append(x,where):
        y=x
        while y:
            p=y.bit_length()-1
            if p not in pivots:
                pivots[p]=y
                where.append(x)
                return
            y^=pivots[p]
    for j in range(1,s+1):
        for k in range(m):
            item=0
            for u,(x,y) in zip(units,edges):
                a,b=1<<x,1<<y
                item|=u*trace(mul(1<<k,mul(frob(a,j),b)^mul(a,frob(b,j))))
            append(item,sub)
    assert len(sub)==m*s
    for u in units:
        append(u,complement)
    def span(basis):
        data=[0]
        for v in basis:
            data+=[v^u for u in data]
        return data
    def half_rank(v):
        basis=[0]*m
        rank=0
        for _ in range(m):
            row=v&(q-1)
            v>>=m
            while row:
                p=row.bit_length()-1
                if not basis[p]:
                    basis[p]=row
                    rank+=1
                    break
                row^=basis[p]
        assert rank%2==0
        return rank//2
    U=span(sub)
    hist=Counter()
    for t in span(complement):
        counts=Counter(half_rank(v^t) for v in U)
        for j in range(1,s+1):
            assert sum(N*statistic(m,j,h) for h,N in counts.items())==len(U)*moment(m,j)
        nonzero=min(2*h for h in counts if h)
        hist[nonzero]+=1
        assert nonzero<=m-2*s+(m%2)
        if not t:
            assert nonzero==m-2*s+(m%2)
        if t and m%2:
            assert nonzero<=m-2*s-1
    print("dimension",m,"cosets by minimum positive rank",sorted(hist.items()))
borders()
for m,f in [(5,0b100101),(6,0b1000011),(7,0b10000011)]:
    enumerate_forms(m,f)
