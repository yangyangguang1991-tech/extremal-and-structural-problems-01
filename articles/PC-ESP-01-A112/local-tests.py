from math import factorial,comb
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
for n in (1,2,4,8,16,32,64,128):
    shifts=[(-1,-1),(0,-1),(0,0),(-1,1)]
    lam=[1,2,6,9]
    p={}
    rows=defaultdict(lambda:[0]*4)
    radial={}
    for a,b in product(range(n+1),repeat=2):
        D=comb(n,a)*comb(n,b)
        p[a,b]=D*2**a*3**b
        for j,(x,y) in enumerate(shifts):
            q=(a+x,b+y)
            v=lam[j]*2**a*3**b
            assert radial.setdefault(q,v)==v
            rows[q][j]+=D
    assert sum(p.values())==12**n
    err=cmp=0
    for q,m in rows.items():
        total=sum(m)
        for j,l in enumerate(lam):
            err+=radial[q]*abs(18*m[j]-l*total)
            cmp+=abs(m[j]*radial[q]-l*p.get(q,0))
    den=18*12**n
    assert sum(radial[q]*sum(m) for q,m in rows.items())==den
    assert err<=36*cmp and sum(radial.values())*3**n<=den*(n+1)*2**n
    print(n,len(rows),"%.9g"%(err/(18*den)),"%.9g"%(sum(radial.values())/den))
for n in (6,12,24,48,96):
    pairs=defaultdict(int)
    for k in range(n):pairs[k,k+1]+=comb(n-1,k)
    w=[F(n+2*j,6*n) for j in range(n+1)]
    a=[sum((-1)**j*m for pair,m in pairs.items() if j in pair) for j in range(n+1)]
    assert sum(pairs.values())==2**(n-1)
    assert sum(x*y for x,y in zip(a,w) if x>0)==F(2**(n-1),3)
    for k in range(n+1):
        v=sum(x*(n+2*j)**k for j,x in enumerate(a))
        assert v==(0 if k<n else (-2)**n*factorial(n))
    def delta(i):
        u=F(i,16)
        return abs(sum(x*2*z*z*(1-z)**2/(u+(1-2*u)*z)**3 for x,z in zip(a,w)))/2**(n-1)
    gap=max(map(delta,range(17)))
    r=n-4
    assert 0<gap<=108*F(r*r+5*r+8,2**r)
    print(n,F(2,3*n),"%.8e"%float(gap))
