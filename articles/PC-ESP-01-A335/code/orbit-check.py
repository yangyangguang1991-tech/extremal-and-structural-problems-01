"""Small exact checks in the proof for a complete doubling orbit."""
from fractions import Fraction as F
from math import gcd
import json
def require(v):
    if not v:raise ArithmeticError("failed orbit certificate")
def U(d,r):
    return F(3*d*d,r*(3*d*d-5*r*r))
def orbit(d,r):
    a=[]
    while r not in a:
        a.append(r)
        r=2*r%d
        r=min(r,d-r)
    require(r==a[0])
    return a
bounds={(17,3):995,(31,3):892,(31,5):684,(33,5):687}
have={}
for d in (7,9,15,17,31,33):
    rest={r for r in range(1,(d+1)//2) if gcd(d,r)==1}
    rest.difference_update(orbit(d,1))
    while rest:
        r=min(rest)
        row=orbit(d,r)
        require(set(row)<=rest)
        rest.difference_update(row)
        limit=bounds[d,r]
        val=sum(U(d,t) for t in row)
        require(val<F(limit,1000))
        have[str((d,r))]=str(val)
require(len(have)==len(bounds))
x=F(6,5)
require(x*x/2-x**4/24>4*F(11,72))
require(F(1,2)-x*x/24==F(11,25))
require(F(175,18)<F(314,100)**2)
require(F(2,3)+F(10,60)+F(1,7)<1)
require(F(1,4)+F(32,55)+F(1,7)<1)
require(2*F(22,7)/43<F(11,72))
def block(a,r):
    return {(j*11//a+r)%11 for j in range(a)}
def gap(x,y):return min((x-y)%11,(y-x)%11)
require(gap(*(set(range(11))-block(9,0)))==5)
cases=[]
for r in range(11):
    for h in range(11):
        blocks=block(4,0),block(5,r),block(3,h)
        counts=[sum(x in b for b in blocks) for x in range(11)]
        twice=[x for x,v in enumerate(counts) if v==2]
        if max(counts)>2 or len(twice)>2:continue
        require(len(twice)==2 and gap(*twice)!=5)
        cases.append([r,h,gap(*twice)])
require(cases==[[1,3,2],[1,10,3],[4,0,3],[4,7,2],[6,4,3],[7,3,2],[9,7,2],[10,6,3]])
print(json.dumps(dict(bounds=have,cases=cases),sort_keys=True))
