"""Rational checks for the antipodal entropy estimate."""
from fractions import Fraction as F
from math import factorial

for n, cap, low_log, g2_upper, g3_upper in [
    (3, F(9, 2), F(15040, 10000), F(266, 1000), F(104, 1000)),
    (4, F(11, 2), F(17047, 10000), F(24, 100), F(2, 27)),
]:
    assert cap >= n + 1
    for k, upper in [(2, g2_upper), (3, g3_upper)]:
        square = F(factorial(n)**2, (k * (k + n - 1))**n)
        assert (square < upper**2 if n == 3 else square == upper**2)
    z = (cap - 1) / (cap + 1)
    partial = sum(2 * z**(2*j + 1) / (2*j + 1) for j in range(14))
    assert 0 < z < 1 and partial > low_log
    even = (cap * low_log - cap + 1) / (cap - 1)**2 - g2_upper
    odd = 1 / (2 * cap) - g3_upper
    assert min(even, odd) > F(1, 2000)
    print("dimension", n, "average cap", cap, "lower margins", even, odd)
print("PASS")
