"""Exact rank-one sign test by alternating expansions. Python 3, standard library."""
from fractions import Fraction as F
from math import isqrt

def root(x):
    scale = 10**25
    j = isqrt(x.numerator*scale**2//x.denominator)
    return F(j,scale), F(j+1,scale)

def atan(q,n):
    return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n+1))

pi0,pi1 = 16*atan(5,19)-4*atan(239,6),16*atan(5,20)-4*atan(239,7)
assert 3 < pi0 < pi1 < F(22,7)

def series(x,n,gamma=False):
    # Partial sums for exp(-x) or the integral with x replaced by x*t^2, t in [0,1].
    s = a = F(1)
    assert x >= 0 and x < n-1
    for k in range(1,n+1):
        a *= -x/k
        s += a/(2*k+1) if gamma else a
    return s

def cdf(x):
    return (2*root(x/pi1)[0]*series(x,33,True),
            2*root(x/pi0)[1]*series(x,34,True))

def neg(x):
    return series(x,151), series(x,152)

def gap(z,X,b,r):
    # exp(-r*(b-X))*(1-exp(-2*z*b)) - (1-exp(-2*z*X)).
    lo = neg(r*(b-X))[0]
    assert lo > 0
    return lo*(1-neg(2*z*b)[1]) - 1 + neg(2*z*X)[0]

assert cdf(F(1,5))[1] < F(1,2) < cdf(F(23,100))[0]
assert root(F(3))[0]*(1-neg(F(9,2))[1])*neg(F(1,2))[0] > 1
ns = (23000,16862,11677,8355,6109,4535,3405,2580,1968,1511,1165,902,701,546)
gaps = []
for j in range(3,16):
    b = F(j,10)
    lo,X = F(ns[j-2],100000), F(ns[j-3]+1,100000)
    a,c = cdf(b)
    assert c + cdf(lo)[1] < 1 < a + cdf(lo+F(1,100000))[0]
    assert 0 < lo < X < b
    gaps.extend((gap(F(2),X,b,F(2)),gap(root(1/(2*lo))[1],X,b,F(5,4))))
assert min(gaps)>0
print("Median bracket, large-tail constant, 13 quantile brackets and",len(gaps),"strict signs verified.")
print("Minimum exponential difference, rounded down in trillionths:",min(gaps)*10**12//1)
