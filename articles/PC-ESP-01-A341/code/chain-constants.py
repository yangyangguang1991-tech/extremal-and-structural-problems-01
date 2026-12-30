"""Exact bounds for the path and dyadic-density arguments. Python 3.11+."""
from fractions import Fraction as F

assert 4*F(1988,1986)+4 < F(801,100)
assert 3*(F(537,100)+F(15,2))**2 < 497
assert F(536,100)**2 < F(2876,100) < F(537,100)**2
assert F(4478,100) < F(67,10)**2
assert 9*F(142,10) < 10*(F(536,100)+F(15,2))
assert 7*F(100,81)<F(35,4)
assert 4*10**2<497 and (3*11)**2<1988 and 9*497>36*2**2
print("path and pair bounds verified")

def harmonic(n):
    return sum(F(1,j) for j in range(1,n+1))

a=2*harmonic(126)
assert a<11
for density in range(1,10):
    b=a
    for j in (6,7):
        start=2**(j+1)-2
        b+=2*(harmonic(start+(j+3)*density)-harmonic(start))
    b+=F(512,511)*F(24,256)*density
    assert b<F(27,2)
    print(density, "upper bound in millionths", -(-b*10**6//1))
assert (F(37,2)+F(400,127))*21<21*24
assert F(11,10)*F(23,21)<F(3,2)
print("density bounds verified")
