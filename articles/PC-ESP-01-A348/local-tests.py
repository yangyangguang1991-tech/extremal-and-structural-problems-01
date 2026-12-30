"""Enumerate every unsigned orbit directly from its doubling permutation."""
from math import gcd
orbits=vertices=0
passing=[]
lifts=[]
for q in range(7,4097,2):
    remaining={r for r in range(1,q//2+1) if gcd(r,q)==1}
    vertices+=len(remaining)
    while remaining:
        a=next(iter(remaining))
        x=a
        orb=set()
        while x not in orb:
            orb.add(x)
            remaining.remove(x)
            x=min(2*x,q-2*x)
        assert x==a
        orbits+=1
        if sum(orb)>q:continue
        n=len(orb)
        assert q in (2**n-1,2**n+1)
        passing.append((q,n))
        values=[()]
        for r in sorted(orb):
            values=[v+(t,)for v in values for t in (r,q-r) if sum(v)+t<=q]
        assert len(values)==2
        for v in values:
            assert v[:-1]==tuple(1<<i for i in range(n-1))
            assert v[-1] in (2**(n-1),q-2**(n-1))
            lifts.append((q,v))
print('Orbits and vertices',orbits,vertices)
print('Passing periods and lengths',passing)
print('Admissible positive lifts',len(lifts))
assert (orbits,vertices,len(passing),len(lifts))==(11294,1699473,19,38)
