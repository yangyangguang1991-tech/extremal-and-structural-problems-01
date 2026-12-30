"""Rational checks for the bounds on extremizers. Python standard library only."""
from fractions import Fraction as Q
from math import factorial

def check(ok):
    if not ok:
        raise ArithmeticError("Comparison failed")

def exp_bounds(x, n=30):
    check(0 <= x < n+2)
    lo = sum(x**i/factorial(i) for i in range(n+1))
    return lo, lo + (x**(n+1)/factorial(n+1))/(1-x/(n+2))

def atan_unit(q):
    s = sum((-1)**i*Q(1,(2*i+1)*q**(2*i+1)) for i in range(18))
    return s,s+Q(1,37*q**37)

# Machin's identity and elementary radical bounds.
a,b = atan_unit(5)
c,d = atan_unit(239)
lo,hi = 16*a-4*d,16*b-4*c
check(Q(314,100) < lo < hi < Q(22,7))
h,k = Q(15198,1000),Q(14143,10000)
check(h**2 < 231 and k**2 > 2)
check(Q(36,25)*h*(1-2*Q(22,7)**2/(3*640)) > 16+4*k)
print("Degree two. Strict comparison through p=1/640.")

check(exp_bounds(Q(7))[0] > 1001)
check(Q(22,7)*Q(2002,1000)*Q(33,31)*exp_bounds(Q(78,1000))[1] < Q(29,4))
check(exp_bounds(Q(1,2))[1] < Q(48,29))
check((1-1/exp_bounds(Q(1,2))[0])**2 * 22**2 > 72)
check(Q(11481785,10**7)*exp_bounds(Q(500,499))[1] < lo)
check(Q(99,100)**2 > Q(22**2,500))
print("Entire functions. Constants for the disk at p <= 1/(500 r^2).")

for n, l0 in enumerate([177,206,222,231], start=2):
    l,u = Q(l0,100),Q(l0+1,100)
    A = 3-Q(1,n)
    def critical(x):
        return 4*x**2-(6+Q(2*n-2,n)*A)*x+A
    check(A/2 < l < u < n)
    check(critical(l) < 0 < critical(u))
    x = Q(1,4)
    check(u*(1-l/n)**(2*n-3)*(2*u-A)**2 < x)
    check(x*(1-x/n)**(2*n-3)*(A-2*x)**2 > x)
check(4**2 < 17 < Q(43,10)**2)
check(4*Q(31,10)*(Q(31,10)-Q(4,3))**2 < (Q(7,8)*exp_bounds(Q(9,4))[0])**2)
print("Third derivative. Four rational brackets and the uniform tail bound.")
