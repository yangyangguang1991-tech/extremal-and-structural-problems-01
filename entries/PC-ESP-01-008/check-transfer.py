"""Independent incidence tests for the orthogonal transfer. Python 3.12."""
from itertools import combinations,product
from random import Random
from math import prod
from collections import Counter
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")

def check(q,d,r,limit=0):
    k=d+r
    # In F_4 the binary bits are coefficients in the basis 1,t with t^2=t+1.
    def add(x,y):
        return x^y if q==4 else (x+y)%q
    def neg(x):
        return x if q==4 else (-x)%q
    def mul(x,y):
        if q!=4:return x*y%q
        u=(y if x&1 else 0)^(y<<1 if x&2 else 0)
        return u^7 if u&4 else u
    def dot(v,w):
        a=0
        for x,y in zip(v,w):a=add(a,mul(x,y))
        return a
    inv={u:next(v for v in range(1,q) if mul(u,v)==1) for u in range(1,q)}
    assert all(mul(x,add(y,z))==add(mul(x,y),mul(x,z)) for x,y,z in product(range(q),repeat=3))
    def pv(rows):
        ans=[]
        for j in range(len(rows)):
            for tail in product(range(q),repeat=len(rows)-j-1):
                co=(0,)*j+(1,)+tail
                ans.append(tuple(dot(co,c) for c in zip(*rows)))
        return ans
    def matrices():
        pivots=list(combinations(range(k),r))
        rng=Random(8008+q*100+d*10+r)
        choices=pivots if not limit else [rng.choice(pivots) for _ in range(limit)]
        for pp in choices:
            cols=sorted(set(range(k))-set(pp))
            free=[(a,b) for a,i in enumerate(pp) for b in cols if b>i]
            if not limit:vals=product(range(q),repeat=len(free))
            else:vals=[[rng.randrange(q) for _ in free]]
            for values in vals:
                M=[[int(z==i) for z in range(k)] for i in pp]
                for (a,b),v in zip(free,values):M[a][b]=v
                N=[[int(z==b) if z not in pp else neg(M[pp.index(z)][b]) for z in range(k)] for b in cols]
                assert all(dot(x,y)==0 for x in M for y in N)
                yield pv(M),pv(N)
    def mask(v):return sum(1<<i for i,x in enumerate(v) if x)
    terms=[]
    for i in range(k):
        for h in range(i+1,k):
            shift=max(0,h-r)*r
            assert shift+r-1-i>=0
            for s in range(min(h-i-1,r-1)+1):
                for S in combinations(range(i+1,h),s):
                    B=(1<<i)-1+sum(1<<a for a in S)
                    terms.append((i,h,s,B,~(B|(1<<i)|(1<<h)),shift))
    cnt=Counter()
    total=0
    for V,U in matrices():
        a=[(mask(v),v) for v in V]
        b=[(mask(x),x) for x in U]
        for i,h,s,B,C,shift in terms:
            # The first i entries of v vanish, so v_i is already normalized.
            dual=Counter(v[h] for m,v in a if m&B==0 and v[i])
            original=Counter(neg(mul(x[i],inv[x[h]])) for m,x in b if m&C==0 and x[h])
            if len(dual)==1:
                assert original.keys()==dual.keys()
                c=next(iter(dual))
                assert original[c]*q**(shift+r-1-i)==dual[c]*q**(shift+s)
                cnt['constant']+=1
            elif dual:
                assert len(dual)==q and len(set(dual.values()))==1 and not original
                cnt['uniform dual']+=1
            elif original:
                assert len(original)==q and len(set(original.values()))==1
                cnt['uniform primal']+=1
            else:cnt['both empty']+=1
        total+=1
    assert sum(cnt.values())==len(terms)*total
    if limit:assert total==limit
    else:assert total*prod(q**r-q**j for j in range(r))==prod(q**k-q**j for j in range(r))
    print(q,d,r,'sample' if limit else 'all',total,len(terms),*(cnt[s] for s in ['constant','uniform dual','uniform primal','both empty']))

if __name__=='__main__':
    print("q d r coverage spaces terms-per-space constant uniform-dual uniform-primal both-empty")
    for v in [(2,2,3),(3,2,2),(4,2,2),(2,3,3),(2,6,4,160),(2,6,5,120),(3,6,4,24),(4,4,4,12),(5,4,4,5)]:
        check(*v)
