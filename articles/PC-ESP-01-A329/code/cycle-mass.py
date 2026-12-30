"""Exact majorants for weighted cycles on at most eleven vertices."""
from fractions import Fraction as F
from math import factorial, comb
import json

def bounds():
    D=F(182,10**6)
    E=F(246,10**8)
    R=F(351,10**6)
    assert F(11,7)**500 < 4500**27
    assert D**500 * 9000**473 > 1
    assert E**2 > D**3
    assert R**500 * 4500**473 > 1
    return D,E,R

def budget(n,constants=None):
    D,E,R=constants or bounds()
    costs=[]
    for d in range(2,n+1):
        a=factorial(d-1)
        b=min(a,2**(d-1))
        c=min(a,2**(d-1)+(d-1)*3**(d-2))
        assert 1<=b<=c<=a
        local=D+(b-1)*E+(c-b)*R**2+(a-c)*R**3
        costs.append(comb(n,d)*local)
    return sum(costs)

values=[budget(n) for n in range(1,12)]
assert all(x<1 for x in values)
assert values[-1] < F(94,100)
D,E,R=F(334,10**6),F(611,10**8),F(640,10**6)
assert F(11,7)**50 < 2500**3
assert D**50*5000**47>1 and R**50*2500**47>1 and E**2>D**3
extra=budget(10,(D,E,R))
assert extra<F(74,100)
print(json.dumps({'ten_above_5000':str(extra), 'orders':list(range(1,12)), 'bounds':list(map(str,values))}))
