"""Finite checks of the polynomial separation argument for projective flats.

Python 3.12, standard library only. No network access. Run with assertions enabled.
Use --large for an additional binary case. The rank tests use rational polynomials
reduced modulo a prime, not the characteristic of the projective space.
"""
from itertools import combinations, product
from functools import lru_cache
from math import prod, comb
from random import Random
import sys
if not __debug__:
    raise RuntimeError("Run without -O.")
MOD=1000000007
@lru_cache(None)
def P(d,n):
    return n*d+max(0,sum(min(d-3,j-3) for j in range(4,n+1))-1)
def baseline(d,j):
    return d-1+min(d-2,j-2)
def endpoints(d,j,pure,first):
    if pure and j>=first:
        return d-1,d-2+min(j,d)
    return 1,baseline(d,j)+int(first==j)

def induction():
    cases=0
    for d in range(4,81):
        B=0
        for j in range(1,101):
            b=baseline(d,j)
            for e in (0,1):
                for a in {1,j,j+1}:
                    if e!=int(a<j):
                        continue
                    for pure in (True,False):
                        lo,hi=endpoints(d,j,pure,a)
                        c=max(P(d,max(0,j-2)),B+e+1-lo)
                        limit=B+b+e+int(a==j)
                        assert hi-lo+1<=b+int(a==j)
                        assert c+hi<=limit<P(d,j)
                        cases+=1
            B+=b
    print("Interval induction",cases)

def weights(d,r):
    D=P(d,r-1)
    rnd=Random(34708+d*101+r)
    return {h:[0]*P(d,max(0,h-d-1))+[rnd.randrange(1,MOD) for l in range(P(d,max(0,h-d-1)),D+1)] for h in range(1,d+r+1)}

def full_rank(vectors,length):
    # Each vector is a shifted coefficient list, truncated to the chosen length.
    piv={}
    for v in vectors:
        x=v[:length]
        if len(x)<length:x=x+[0]*(length-len(x))
        for i in range(length):
            if x[i]==0:continue
            if i not in piv:
                t=pow(x[i],-1,MOD)
                piv[i]=[(a*t)%MOD for a in x[i:]]
                break
            a=x[i]
            x[i:]=[(b-a*c)%MOD for b,c in zip(x[i:],piv[i])]
        else:
            return False
    return True

def check(d,r):
    k=d+r
    W=weights(d,r)
    D=P(d,r-1)
    patterns=0
    for h in range(d+1,k+1):
        assert next(i for i,t in enumerate(W[h]) if t)==P(d,h-d-1)
    for H in combinations(range(1,k+1),r):
        prefix=[h for j,h in enumerate(H,1) if h<d+j]
        u=len(prefix)
        assert list(H[u:])==list(range(d+u+1,k+1))
        length=P(d,u) if u<r else D+2*d
        for a in range(1,u+2):
            # For j<a an identically zero pure column uses the ordinary interval.
            for tail in product([False,True],repeat=u+1-a):
                flags=[False]*(a-1)+list(tail)
                vectors=[]
                end=0
                for j,(h,pure) in enumerate(zip(prefix,flags),1):
                    lo,hi=endpoints(d,j,pure,a)
                    shift=D if j==r else max(P(d,max(j-2,0)),end+1-lo)
                    assert P(d,max(0,h-d-1))<=shift<=D
                    assert end<lo+shift
                    end=hi+shift
                    assert end<length
                    vectors.extend([0]*b+W[h] for b in range(lo,hi+1))
                assert full_rank(vectors,length),(d,r,H,a,tail)
                patterns+=1
    print("d r excess pivot patterns rank tests",d,r,P(d,r-1)-d*(r-1),comb(k,d),patterns)
    return W

def binary(d,r,W):
    # Bit i denotes coordinate i+1. There is one nonzero vector on each binary point.
    k=d+r
    val=[sum(a<<i for i,a in enumerate(W[h])) for h in range(1,k+1)]
    weights_v=[0]*(1<<k)
    for x in range(1,1<<k):
        i=(x&-x).bit_length()-1
        for h in range(i+1,k):
            if not (x>>h)&1:continue
            sets=(S for j in range(d) for S in combinations(range(i+1,h),j))
            terms=sum(1<<(m+len(S)) for m,S in enumerate(sets) if all(not ((x>>y)&1) for y in S))
            weights_v[x]+=val[h]*terms
    total=0
    repeats=0
    for piv in combinations(range(k),d):
        # Enumerate each pivot class separately, without rank or digit labels.
        rows=[]
        for i in piv:
            a=[1<<i]
            for h in range(i+1,k):
                if h not in piv:a+=[x|(1<<h) for x in a]
            rows.append(a)
        assert d==4
        seen=set()
        for u,v,w,x in product(*rows):
            uv=u^v
            line=(u,v,w,uv,u^w,v^w,uv^w)
            number=weights_v[x]+sum(weights_v[b]+weights_v[b^x] for b in line)
            if number in seen:repeats+=1
            seen.add(number)
            total+=1
    assert total*prod(2**d-2**j for j in range(d))==prod(2**k-2**j for j in range(d))
    print("Binary spaces, repeats within pivot classes before auxiliary labels",d,r,total,repeats)
    # Repeats without the auxiliary labels would not refute the theorem.
if __name__=="__main__":
    induction()
    for d,r in [(4,4),(4,5),(5,5),(4,6)]:
        W=check(d,r)
        if d==4 and (r==4 or r==5 and "--large" in sys.argv):binary(d,r,W)
