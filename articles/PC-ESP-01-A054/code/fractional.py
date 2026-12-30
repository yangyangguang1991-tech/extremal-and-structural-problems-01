"""Alternative enclosure. Subdivide v=(10u/39)^(2/3), use exact fractions
between square roots, and bisect only where a bound is inconclusive.
"""
from fractions import Fraction as F
from math import isqrt
import json
if not __debug__:
    raise RuntimeError("Use assertions")
def root(x):
    assert x>=0
    y=isqrt((x.numerator<<96)//x.denominator)+1
    b=F(y,2**48)
    assert b*b>=x
    return b
def terms(a,b):
    # 0<=v<=1 and u<=1. If the left endpoint forces u>1, no state lies here.
    c=F(39,10)
    if c*c*a**3>1:
        return None
    h=root(min(F(1,7),(1-c*c*a**3)/6))
    u=min(1,c*root(b**3))
    x=root(root((1-a)**3))
    g=14*x**4*h**2+28*x**2*h*u+8*x*root(h*u**3)+u**2
    coeff=56*root(h**4*x**4+h**3*x**2*u)+8*h*u
    assert coeff*F(5001,5000)*F(29,25)<F(141,5)
    def val(t):
        w,z=F(5001,5000)*t,F(1453,1000)-F(29,25)*t
        return 14*(1+6*w*w)*h*h+coeff*w*z+z*z*g
    return (g,val(F(0)),val(F(1,5)),14*h*h+F(729,500)**2*g)
bounds=[F(5985,1000),F(14)-F(1,12),F(1609,125)-F(1,12),F(13999,1000)]
assert F(243,16)<F(39,10)**2
assert F(3,5**8)<F(1,125000)
assert 2*F(3,5**8)**2<F(1,2000)**3
assert 3*(2*F(1,125000)+F(1,2000))<F(2,1000)
boxes=[(F(0),F(1),0)]
passed=empty=0
width=F(0)
depth=0
worst=[F(0)]*4
while boxes:
    a,b,k=boxes.pop()
    upper=terms(a,b)
    if upper is None:
        empty+=1
    elif all(x<y for x,y in zip(upper,bounds)):
        passed+=1
        worst=[max(x,y) for x,y in zip(worst,upper)]
    else:
        m=(a+b)/2
        assert k<24
        boxes.extend(((a,m,k+1),(m,b,k+1)))
        continue
    width+=b-a
    depth=max(depth,k)
assert width==1
print(json.dumps(dict(variable='v',leaves=passed,empty=empty,maxDepth=depth,
  covered=str(width),roundedUpMillionths=[-(-x*10**6//1) for x in worst]),indent=2))
