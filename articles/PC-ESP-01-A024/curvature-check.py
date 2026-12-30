"""Rational certificates for the numerical implications in the curvature note.

This does not prove the conformal mapping or extremal function results.
Run with an ordinary Python 3 interpreter and assertions enabled.
"""
from fractions import Fraction as F
from math import factorial

if not __debug__:
    raise RuntimeError("Keep assertions enabled.")


def atan_unit_inv(n, terms):
    return sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(terms))


# Machin's identity and the alternating series bracket pi.
lo = 16*atan_unit_inv(5, 8) - 4*atan_unit_inv(239, 9)
hi = 16*atan_unit_inv(5, 9) - 4*atan_unit_inv(239, 8)
L, U = F(314, 100), F(22, 7)
assert L < lo < hi < U


def exp_bounds(x, n=18):
    assert 0 < x < n
    partial = sum(x**k / factorial(k) for k in range(n))
    return partial, partial + x**n / factorial(n) / (1-x/(n+1))


a, b = exp_bounds(L)[0], exp_bounds(U)[1]
assert a > 21 and b < 24
assert (a+1)/(a-1) < F(11, 10)
a2 = exp_bounds(L/2)[0]
assert a2-1/a2 > 4 and exp_bounds(F(1, 2))[1] < F(20, 11)
assert (U/10)*exp_bounds(U/5)[1] < 1-U/10
assert 2*L > 4 and 17 > 12
print("Periodic bounds and the two exclusions for Y verified.")


def density(y):
    return y / (3*(1+4*y*y))


assert density(F(1, 10)) > density(F(4)) == F(4, 195)
# Integral from 0 to 3/2 is (53 - 13 sqrt(13))/12.
assert 47**2 > 13**3
assert 195*L > 500
assert 4*160 > 195*U*F(501, 500)**2
assert L**2 / 3 - 2 > F(1, 160)
print("Density, integrated Harnack bound and curvature constant verified.")

# Taylor estimates through degrees one and two and the deficit inequality.
expmax = exp_bounds(U/100)[1]
assert U**2*expmax/2 < 6 and U**3*expmax/6 < 6
assert (36-6)**2 > 2*U**2*36
assert 2 + 1/(1-1/L) < 4
B, Hroot = F(1, 16000), F(11, 6)
assert U**2/3 < Hroot**2 and B/12 < F(1, 100)
assert Hroot/2 + 2*U < 8 and 16*Hroot+64*B < 32
assert 32+U**2+1 < 43 and (2*U)**4/72 < 22
assert F(43, 2)+22*B/144 < 25
print("Extremizer deficit, truncation and Taylor errors verified.")

# Cube the first radius inequality to remove its fractional exponent.
assert F(6, 100)/144 > F(1, 50)**2
assert F(9, 10)*B >= F(5, 10**5)
assert 1+2/F(6, 100) == F(103, 3)
assert F(5, 10**5)**103 / 50**3 > F(1, 10**450)
assert F(37, 1000)*B > F(1, 10**6)
assert 1+2/F(1, 10) == 21
assert F(1, 10**6)**21 / 50 > F(1, 10**150)
print("Common radius 10^(-150) verified for 1.06 <= p <= 1.963.")
