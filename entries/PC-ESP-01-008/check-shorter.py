"""Finite stress tests for A025. CPython 3.12, standard library only."""
from itertools import product,combinations
from math import isqrt, comb
from random import Random
from functools import lru_cache
from collections import Counter
import sys

if not __debug__:
    raise ValueError("Use an interpreter without -O")

def bounds(b,n):
    # Compute directly by summation. The known counting exponent is (b+1)(n+1)
    # when the vector dimension is b.
    L=0
    while sum(range(1,L+2))<=b-2:L+=1
    E=sum(range(1,n-2))-1
    H=sum(range(1,n-1))-max(0,min(n-2,(b-1)//2)-1)
    saving=max(0,(n-4-L)//2,int(H>b-2))
    gap=max(0,n-5-L,int(H>b-2))
    assert saving==(gap+1)//2
    R=b*n+E-1-saving
    return R,gap

def P(b,t):
    return t*b+max(0,(t-2)*(t-3)//2-1) if t>=3 else b*t

def fit_grid():
    count=0
    for b in range(6,46):
        for n in range(5,b):
            R,gap=bounds(b,n)
            assert R-P(b,n-1)>=b and R>=b*n
            assert (R==b*n)==(b==6 and n==5)
            # Test the worst remaining starts for every position after any
            # deletion of at least gap columns of the coefficient matrix.
            for alpha in range(n+1):
                full=[]
                for j in range(1,n+1):
                    shift=P(b,max(0,j-2))
                    full.extend(shift+e for e in range(1,b+j-2+int(alpha==j)))
                # The unused exceptional slot counts toward the deficit.
                full.sort(reverse=True)
                delcnt=max(0,gap-int(alpha==0))
                assert all(v+i<=R for i,v in enumerate(full[:len(full)-delcnt]))
                count+=1
    print('Degree envelopes',count)

def modular_rank(vectors,p=1000000007):
    basis={}
    for v in vectors:
        a=v[:]
        for j in range(len(a)):
            if a[j]%p==0:continue
            if j not in basis:
                inv=pow(a[j],-1,p)
                basis[j]=[t*inv%p for t in a[j:]]
                break
            a[j:]=[(u-v*a[j])%p for u,v in zip(a[j:],basis[j])]
    return len(basis)

def fit_66():
    b,n=6,5
    R,gap=bounds(b,n)
    assert R==30 and gap==1
    rng=Random(60661)
    trials=0
    # Maximal nonterminal pivot positions h_j = 5+j.
    W={j:[0]*P(b,max(0,j-2))+[rng.randrange(1,1000000007) for _ in range(P(b,max(0,j-2)),R+1)] for j in range(1,n+1)}
    for alpha in range(0,6):
        cols=[[0]*(e-1)+W[j][:R-e+1] for j in range(1,6)
              for e in range(1,6+j-2+int(alpha==j))]
        assert len(cols)==R+int(alpha>0)
        for omit in (range(R+1) if alpha else [None]):
            A=[v for i,v in enumerate(cols) if i!=omit]
            assert modular_rank(A)==R
            trials+=1
    print('Square minors with a common coefficient choice',trials)

def possible(prev):
    # A five-row prefix over F_2. For each possible target simultaneously,
    # enumerate the degrees of constant nonzero slices. Test consistency
    # by span membership after projecting out the earlier pivots.
    j=len(prev)+1
    out=[0]*32
    for t in range(5):
        lead=1<<t
        available=list(1<<i for i in range(t+1,5))+[x&-lead for x in prev]
        states={(frozenset([0]),0)}
        for v in available:
            states|={(span|frozenset(y^v for y in span),s+1)
                     for span,s in states if s<5 and (v^lead) not in span}
        for span,s in states:
            assert lead not in span
            deg=5-t+s-(len(span).bit_length()-1)
            for y in span:
                for tail in range(lead):
                    out[y^lead^tail]|=1<<deg
    return out

def full_prefixes():
    # Equality in the elementary envelope requires all five pivots before
    # the first nonpivot and nonzero entries in rows two through five.
    level=[()]
    numbers=[]
    for j in range(1,6):
        nxt=[]
        for prev in level:
            has=any(v&1 for v in prev)
            for y,mask in enumerate(possible(prev)):
                m=6+j-3+int(not has and (y&1))
                target=(1<<(m+1))-2
                assert not mask&~target
                if mask==target:nxt.append(prev+(y,))
        level=nxt
        numbers.append(len(level))
    assert not level
    print('Binary prefixes filling all slots at every step',*numbers)

def terminal(q,seed):
    # Ordinary prime fields and F_4 = F_2[t]/(t^2+t+1), in the basis 1,t.
    p=q if q!=4 else 2
    def plus(a,b):return (a+b)%q if q!=4 else a^b
    def times(a,b):
        if q!=4:return a*b%q
        v=(a if b&1 else 0)^(a<<1 if b&2 else 0)
        return v if v<4 else v^7
    def dot(a,b):
        z=0
        for u,v in zip(a,b):z=plus(z,times(u,v))
        return z
    rng=Random(seed)
    A=[tuple(rng.randrange(q) for _ in range(5)) for _ in range(5)]
    values=[]
    for i in range(6):
        first=i if i<5 else 10
        ss=[(sum(1<<x for x in S),len(S)) for k in range(6) for S in combinations(range(first+1,11),k)]
        for tail in product(range(q),repeat=5-i):
            u=(0,)*i+(1,)+tail
            v=u[:5]+tuple(dot(u[:5],row) for row in A)+(u[5],)
            active=sum(1<<i for i,t in enumerate(v) if t)
            w=sum(p**j*q**size for j,(mask,size) in enumerate(ss) if not mask&active)
            if first==10:
                assert w==1
                w*=q**6
            values.append((u,w))
    assert len(values)==(q**6-1)//(q-1)
    seen=set()
    for x in product(range(q),repeat=6):
        total=sum(w*dot(u,x) for u,w in values)
        seen.add(total)
    print('Last column, q, seed, columns, distinct raw totals',q,seed,q**6,len(seen))
    # These totals deliberately omit all auxiliary rank and digit functions.
    # Raw repeats would not disprove the construction.

if __name__=='__main__':
    fit_grid()
    fit_66()
    full_prefixes()
    for q in (2,3,4):terminal(q,1200+q)
