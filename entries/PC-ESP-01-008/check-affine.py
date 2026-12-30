"""Checks of the affine tests note. Use Python 3.11 or later with assertions."""
from itertools import product,combinations
from collections import Counter
from random import Random
from math import prod
assert __debug__
rng=Random(3181469)

def geometry(q,d,r):
    k=d+r
    def add(a,b):
        return a^b if q==4 else (a+b)%q
    def mul(a,b):
        if q!=4:return a*b%q
        y=(a if b&1 else 0)^((a<<1) if b&2 else 0)
        return y^7 if y&4 else y
    def dot(a,b):
        z=0
        for x,y in zip(a,b):z=add(z,mul(x,y))
        return z
    def basis(rows):
        span={tuple(0 for x in rows[0])} if rows else {()}
        for row in rows:
            span={tuple(add(v,mul(c,u)) for v,u in zip(old,row))
                  for c in range(q) for old in span}
        return len(span)==q**len(rows)
    def pick(i,h,s):
        while True:
            rows=[[rng.randrange(q) for _ in range(h-i-1)] for _ in range(s)]
            if basis(rows):return rows,[rng.randrange(q) for _ in range(s)]
    triples=[(i,h,s) for i in range(k) for h in range(i+1,k)
        for s in range(min(d,h-i)) if 1<=h-i-s<=r]
    systems={x:pick(*x) for x in triples}
    def test(v,i,h,s):
        rows,rhs=systems[i,h,s]
        return all(dot(a,v[i+1:h])==y for a,y in zip(rows,rhs))
    def digit(x):return x+(q%2==0 and x>=q//2)
    mean=sum(map(digit,range(q)))//q
    assert mean*q==sum(map(digit,range(q)))
    def matrices():
        for piv in combinations(range(k),d):
            other=[i for i in range(k) if i not in piv]
            free=[(t,h) for t,i in enumerate(piv) for h in other if i<h]
            for values in product(range(q),repeat=len(free)):
                m=[[int(j==piv[t]) for j in range(k)] for t in range(d)]
                for (t,h),x in zip(free,values):m[t][h]=x
                yield piv,m
    checks=Counter()
    for piv,M in matrices():
        checks['spaces']+=1
        direct=expanded=0
        for t,i in enumerate(piv):
            vectors=[]
            for tail in product(range(q),repeat=d-1-t):
                a=(0,)*t+(1,)+tail
                v=[dot(a,col) for col in zip(*M)]
                assert v[i]==1 and not any(v[:i])
                vectors.append(v)
            for i0,h,s in triples:
                if i0!=i:continue
                n=sum(i<j<h for j in piv)
                g=h-i-s
                vals=[digit(v[h]) for v in vectors if test(v,i,h,s)]
                direct+=q**(s+d*(g-1))*sum(vals)
                checks['tests']+=1
                if not vals:
                    checks['empty']+=1
                    if s<=n:checks['bad']+=1
                    continue
                rho=next(a for a in range(min(n,s)+1) if q**(d-t-1-a)==len(vals))
                bad=(s>n or rho!=s)
                if bad:checks['bad']+=1
                if len(set(vals))==1:coef=vals[0]
                else:
                    assert len(set(vals))==q and len(set(Counter(vals).values()))==1
                    coef=mean
                exponent=d*(g-1)+d-1-t+s-rho
                expanded+=q**exponent*coef
                if not bad:
                    assert divmod(exponent,d)==(g-1,d-t-1)
                    if h in piv:assert len(set(vals))==q
                    if h not in piv and s==n:
                        assert len(set(vals))==1
                        assert g==sum(j not in piv for j in range(i+1,h+1))
                        checks['targets']+=1
        assert direct==expanded
    assert checks['spaces']==prod(q**(k-i)-1 for i in range(d))//prod(q**(d-i)-1 for i in range(d))
    print('Incidence',q,d,r,*[checks[c] for c in ('spaces','tests','empty','bad','targets')])

def order(d,r):
    # Independently enumerate pivot lists, including leading zero columns.
    k=d+r
    count=0
    for piv in combinations(range(k),d):
        non=[x for x in range(1,k+1) if x-1 not in piv]
        for t,ii in enumerate(piv,1):
            i=ii+1
            for rank,h in enumerate((v for v in non if v>i),1):
                n=sum(ii<j<h-1 for j in piv)
                assert 0<=n<=min(d-1,h-i-1) and h-i-n==rank<=r
                assert divmod(d*rank-t,d)==(rank-1,d-t)
                count+=1
        # The degree formula orders earlier and later nonpivots by their rank.
        assert all(h-j==sum(i+1<h for i in piv) for j,h in enumerate(non,1))
    print('Recovery positions',d,r,count)

def short():
    for p in (2,3,5,7):
        for v in range(1,5):
            M=p**v
            y=[x+int(M%2==0 and x>=M//2) for x in range(M)]
            assert sum(y)%M==0 and len(set(y))==M and max(y)<=M
    tests=0
    for p in (3,5,7,11,17,29,43,61,101,127,251,509):
        for m in range(1,7):
            D=1
            while D**m<p:D+=2
            def center(x):
                v=x%p
                return v-p if v>p//2 else v
            for j in range(m):
                nums=[center(pow(D,j,p)*x) for x in range(p)]
                f=[(D+1)//2+(2*(D+1)*x+p)//(2*p) for x in nums]
                assert min(f)>=0 and max(f)<=D+1 and sum(f)==p*((D+1)//2)
                for row in (set(i for i,v in enumerate(f) if v==s) for s in set(f)):
                    for i in row:
                        for z in row:
                            assert abs(center((i-z)*pow(D,j,p)))*(D+1)<p
                            tests+=1
            for b in range(p):
                fails=[(D+1)*abs(center(b*pow(D,j,p)))>=p for j in range(m)]
                assert any(fails) or b==0
                for j in range(m-1):
                    if not fails[j] and not fails[j+1]:
                        assert D*center(b*pow(D,j,p))==center(b*pow(D,j+1,p))
    print('Translated equal-symbol pairs',tests)

def carries():
    n=0
    for H in (1,2,7,19,50):
        for A in (1,4,9,24,57,123):
            b=A+2*H+1
            for c in range(-H,H+1):
                for a in range(-H*A,H*A+1):
                    if (a+c)%b:continue
                    new=(a+c)//b
                    assert abs(new)<=H
                    if abs(a)<=A:assert new==0
                    n+=1
    print('Carry transitions',n)

def budgets():
    cases=0
    for d,r in [(7,7),(7,13),(13,7),(8,8),(12,20),(20,12)]:
        k=d+r
        H=1+sum(1 for i in range(1,k+1) for h in range(i+1,k+1)
                for s in range(min(d,h-i)) if 1<=h-i-s<=r)
        for p,e in [(2,32768),(3,16000),(5,16384),(101,8192),(2**61-1,256),(2**127-1,128)]:
            q=p**e
            B=(q-1).bit_length()
            X=B**4
            if p<X:
                u=1
                while p**u<X:u+=1
                caps=[p**min(u,e-i) for i in range(0,e,u)]
            else:
                m=1
                while X**m<p:m+=1
                lo,hi=0,X+2
                while hi-lo>1:
                    c=(hi+lo)//2
                    if c**m>=p:hi=c
                    else:lo=c
                D=hi+int(hi%2==0)
                caps=[D+1]*(e*m)
            rad=[a+2*H+1 for a in caps[:-2]]
            assert rad and H*prod(rad)<q
            cases+=1
    print('Radix budgets',cases)

if __name__=='__main__':
    print('Incidence columns q d r spaces tests empty bad recoverable')
    for args in [(2,2,2),(2,3,2),(2,2,3),(3,2,2),(4,2,2),(5,2,2)]:
        geometry(*args)
    for args in [(7,7),(7,8),(8,7),(8,8)]:
        order(*args)
    short()
    carries()
    budgets()
