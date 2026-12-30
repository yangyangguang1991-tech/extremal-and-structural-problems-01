from collections import Counter
from fractions import Fraction as F
from math import comb
# A walk in the logarithms of the adjacent ratios must return to zero.
positions=Counter({0:1})
for m in range(1,13):
    positions=Counter({i:positions[i-1]+positions[i+1] for i in range(-m,m+1,2)})
    if m==1:continue
    assert positions[0]==(comb(m,m//2) if m%2==0 else 0)
    if positions[0]:
        angular=Counter()
        for start in range(2):
            marks=[F(2*(1+(start+j)%2),3) for j in range(m)]
            assert sum(marks)==m
            for i,u in enumerate(marks):
                v=marks[(i+1)%m]
                angular[i,u/(u+v)]+=(u+v)/4
        assert len(angular)==2*m and set(angular.values())=={F(1,2)}
    print(m,positions[0])
law=Counter()
for v in [F(1,3),F(2,3)]:
    mass=v/3+2*(1-v)/3
    law[v/(3*mass)]+=mass
assert law=={F(1,5):F(5,9), F(1,2):F(4,9)}
assert sum(t*x for t,x in law.items())==F(1,3)
for k,p in sorted(law.items()):print(p,k,1-k)
z=[(F(2,3),F(3,2),F(3,4)),(F(1,3),0,F(3,2))]
assert sum(p*max(a-2*b,0) for p,a,b in z)==0
assert sum(p*max(b-2*a,0) for p,a,b in z)==F(1,2)
