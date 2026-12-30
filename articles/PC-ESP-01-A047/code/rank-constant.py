"""Rational endpoint estimates for the leading-amplitude comparison."""
from fractions import Fraction as F
import json
if not __debug__:
    raise RuntimeError("Use Python without -O")
rho,w=F(99,100),F(21,100)
t=F(1,5)
d=F(61,5)
assert 14*rho**4-F(14,12)*w**4-28*w*w==F(12211275195,10**9)>d
assert 8*(rho**7-w**7)-56*w**3-168*w**5>6
assert 6-4*d*w**3>=F(11,2)
assert 56**2*F(4,3)**3/7 < F(163,5)**2
coef=(14+112*t*t)/7+F(163,5)*t/2+F(224,9)/4
assert d-coef>F(3,40)
assert F(11,2)-14*coef*4*t**4>=F(22,5)
assert (155+F(2,7))*t**4<F(1,4)<(156+F(2,7))*t**4
print(json.dumps(dict(tail=str(d),expense=str(coef),
                      gap=str(d-coef),rank=155),indent=2))
