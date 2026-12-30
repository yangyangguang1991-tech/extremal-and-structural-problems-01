from fractions import Fraction as Q
from math import comb
# The example tests the normalized jet action in each degree.
for e in range(1,22):
    for z in range(1,7):
        for v in range(-2,3):
            for w in range(-2,3):
                E=Q(comb(e,2)*z**(e-2)*v**2,e) if e>1 else 0
                d=(e-1)*z**(e-2)*v*w if e>1 else 0
                for t in (-3,-1,1,3):
                    b=(e-1)*z**(e-2)*v*(w+t*v) if e>1 else 0
                    assert b-d==2*t*E
for r in range(3,120):
    for t in range(1,r):
        for h in range(1,r):
            m=t+h
            if m+h>r:break
            d=(r-h)//m
            assert r-h+1>=m*d+1
            assert max(j*m-m*d-1 for j in range(1,d+1))==-1
print('jet action for exponents through 21 and incidence bounds for r < 120')