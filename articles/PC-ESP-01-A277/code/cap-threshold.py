"""Exact scalar checks for PC-ESP-01-A277, antipodal supplement. Python 3.11+."""
from fractions import Fraction as F
from math import factorial


def check(expr, label):
    if not expr:
        raise ArithmeticError(label)


# The difference of the two sides is a polynomial of degree at most three.
for u in map(F, [0, 1, 2, 3]):
    lhs = u*u - (u+2)**2 * (F(7,60)*u - F(1,50))
    rhs = F(4,625) + (u-F(2,5))**2 * (F(23,50)-F(7,60)*u)
    check(lhs == rhs, "polynomial coefficient test")
check(F(23,50) > F(7,60)*F(15,4), "factor on the interval")
mass = F(7,60)*(4-F(5,4))-F(5,50)
check(mass == F(53,240), "negative mass coefficient")
eps = F(1,2000)
for n, B, b, u2, u4, cap in [
    (3, F(5), F(1,4), F(133,500), F(13,250), F(24,5)),
    (4, F(27,4), F(2159,10000), F(6,25), F(3,98), F(67,10)),
]:
    d = n+1
    check(F((d-1)*(d+2),2) <= F(15,4)**2, "quadratic supremum")
    check(F(8*(d-2)**2*(d+2), (d+4)**2*(d-1)) <= F(5,4)**2, "third moment")

    def squared(k):
        return F(factorial(n)**2, (k*(k+n-1))**n)

    check(squared(2) <= u2*u2 and squared(4) <= u4*u4, "even spectrum")
    threshold2 = 1/(4*squared(3))
    check(threshold2 == (F(375,16) if n == 3 else F(27,4)**2), "threshold")
    check(threshold2 <= B*B and 1 < cap < B, "caps")
    check(1/(2*cap) > eps and (1/(2*cap)-eps)**2 > squared(3), "odd margin")
    z = (B-1)/(B+1)
    lower = sum(2*z**(2*j+1)/(2*j+1) for j in range(24))
    check(0 < z < 1 and (B*lower-B+1) > b*(B-1)**2, "entropy coefficient")
    a = b-u4-eps
    c = F(1,2)-b
    check(a > 0 and c > 0, "weighted inequality")
    margin = b-u2-eps+mass*a*c/(a+c)
    check(margin > F(1,10000), "even margin")
    print("dimension", n, "threshold squared", threshold2, "even margin at least", margin)
print("PASS")
