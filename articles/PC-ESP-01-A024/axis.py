"""Exact scalar checks for the real-axis curvature estimate. Python 3.10+."""
from fractions import Fraction as F
from math import factorial

def check(flag):
    if not flag:
        raise ArithmeticError("inequality failed")

def series(x):
    # The tail after order 40 is bounded by a geometric progression.
    check(0 < x < 7)
    s = sum(x**k / factorial(k) for k in range(41))
    return s, s + 2 * x**41 / factorial(41)

def atan(q, m):
    return sum(F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(m+1))

lo, hi = F(31415, 10000), F(22, 7)
check(lo < 16*atan(5, 5) - 4*atan(239, 2))
check(hi > 16*atan(5, 6) - 4*atan(239, 3))
check(3 < lo and hi**2 < 10)
check(series(lo)[0] > 21)  # coth(pi/2) < 11/10
a = series(lo / 2)[0]
check(a - 1/a > 4)
check(series(F(1, 2))[1] < 2 / F(11, 10))
check(hi / 10 * series(hi / 5)[1] < 1-hi / 10)
check(series(2*hi)[1] < lo * 10 * 101 / 2)
for y in (F(1, 10), F(10)):
    check(y / (2*(1+16*y*y)) > F(1, 400))
check(F(1,400)/3/4 == F(1,4800))
check(9600 * hi < 32000)
check(F(1,2)**2 + F(1,2) < 1)
check(lo**2 / 3 - 2 > F(1,16000))
print("Map bounds and first-zero gap verified.")

check(2 + 1/(1-1/lo) < 4)
for n in (2, 3):
    check(hi**n * series(hi/100)[1] / factorial(n) < 6)
check(2*hi**2 * 36 < (36-6)**2)
check(hi**2/300 < F(1,30))
check(F(182,100)**2 > hi**2 / 3)
check(F(182,200) + 2*hi < 8)
check(16*F(182,100) + F(64,30) < 32)
check(32 + hi**2 + 1 < 43)
check((2*hi)**4/72 < 22)
check(F(43,200) + F(22*4, 144*100**2) < F(1,4))
print("Taylor, clipping and logarithmic bounds verified.")

for l, h, b, u, v in (
    (F('1.06'), F('1.10'), F(5, 10**7), 103, 3),
    (F('1.10'), F('1.963'), F(1, 10**8), 21, 1)
):
    check((2-h)/1600000 > b)
    check(1 + 2/(l-1) == F(u, v))
    check(l-1 > F(12,50)**2)
    check(b**u > F(50, 10**219)**v)
    print("Radius exceeds 10^-219 on", l, "through", h)
