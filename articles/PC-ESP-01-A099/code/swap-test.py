"""Exact scalar checks. No matrix diagonalization or floating-point arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import comb

def require(x):
    if not x:
        raise ArithmeticError("Identity failed")

# All polynomial identities in b have degree at most two.
for signs in product((-1, 1), repeat=3):
    j = signs.count(-1)
    s = sum(signs)
    m = sum(signs[i] * signs[(i+1) % 3] for i in range(3))
    r = (-1)**j
    require(m-1 == 2*r + 4*((j == 3)-(j == 2)))
    require(1-s+m-r == 8*(j == 3))
    require(2+r-s == 4*(j >= 2))
    for b in (-1, 0, 1, 2):
        y = s + b*m + b*b*r
        require(2+b+(1+b)**2*r-y == 4*(1+b)*(j == 2)+4*(1-b)*(j == 3))
samples = 0
for d in (2, 3, 4, 5, 11, 31):
    for b in (-F(1,d), -F(1,2*d), F(0), F(1), F(7,4), F(5)):
        levels = [0, 1, 2+b, 3+3*b+b*b]
        counts = [comb(3,i)*(d-1)**(3-i) for i in range(4)]
        require(levels == sorted(levels))
        require(sum(counts) == d**3)
        require(sum(v*n for v,n in zip(levels,counts)) == 3*d*d+3*d*b+b*b)
        require(sum(max(v-1,0)*n for v,n in zip(levels,counts)) == 3*d-1+3*d*b+b*b)
        require(sum(max(v-2-b,0)*n for v,n in zip(levels,counts)) == (1+b)**2)
        samples += 1
for n in range(1,10):
    for t in range(6):
        a = 5+t
        p = [a**(n-j)*(5-t)**j for j in range(n+1)]
        require(max(p[::2]) == a**n)
        require(max(p[1::2]) == a**(n-1)*(5-t))
for i in range(1001):
    x = F(i,1000)
    # Here D = x^2.
    require(x/(2+x) >= x*x/3)
    require(5-x*x <= 4*(2-x*x))
require(16766**2 - 4*8874*7935 == -562004)
for x in (0, F(7,12), F(1)):
    poly = 8874*x*x-16766*x+7935
    require(poly == 5*9*23*((3-F(14,5)*x)*(F(23,9)-F(54,23)*x)-2*x*(1-x)))
require(F(41,1)/(46+9*F(7,12)) == F(4,5))
require(123*F(2,123) == 2)
require(4*F(3,4) == 3)
print("Eight swap sectors. Polynomial identities verified.")
print(samples, "product spectra and 54 parity tests passed.")
print("Scalar bounds checked at 1001 rational points.")
