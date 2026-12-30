"""Two-sector angular data on cyclic orbits. Exact integer and rational tests."""
from fractions import Fraction as Q
from itertools import product
for m in range(2,13):
    balanced=[word for word in product([-1,1],repeat=m) if sum(word)==0]
    assert bool(balanced)==(m%2==0)
    if balanced:
        v=[Q(2 if j%2 else 1,3) for j in range(m)]
        assert sum(v)==m*Q(1,2)
        for i in range(m):
            a,b=v[i],v[(i+1)%m]
            assert a+b==1 and b/a in (Q(2),Q(1,2))
    print(m,len(balanced),"feasible" if balanced else "infeasible")
s=[Q(1,3),Q(2,3)]
z=[[Q(1,3),Q(2,3)],[Q(2,3),Q(1,3)]]
expected=[0,0]
for a in z:
    mass=sum(x*y for x,y in zip(s,a))
    weights=[x*y/mass for x,y in zip(s,a)]
    assert sum(weights)==1
    expected=[x+mass*y for x,y in zip(expected,weights)]
    print(str(mass),*(str(x) for x in weights))
assert expected==s
