"""Rational comparisons in the degree-two Taylor sign theorem."""
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError('Enable assertions.')
a = F(22, 7)**2/6
v = F(1414,1000)
assert v**2 < 2 < F(3,2)**2
assert a < 4*v-4
s = F(15198,1000)
assert s*s < 231
u = F(4,71)*(a-F(4,75))
assert 0 < u < 1
z = 36*s/25*(1-u+u**2/2-u**3/6)
assert z > F(20006,1000)
print("Cubic lower bound",z)
print("Higher-order margin lower bound",4*v-4-a)
