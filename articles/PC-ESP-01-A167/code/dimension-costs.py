"""Rational upper bounds for the degree and height exponents."""
from fractions import Fraction as F
from math import factorial, prod

Q = 10**7


def ceilroot(d, n):
    """Return the ceiling of Q divided by the positive nth root of d."""
    lo, hi, target = 0, Q, Q**n
    while hi-lo>1:
        mid = (lo+hi)//2
        if d*mid**n >= target:
            hi = mid
        else:
            lo = mid
    assert d*(hi-1)**n < target <= d*hi**n
    return hi


def score(r, t):
    h = r//2
    alpha = ceilroot(factorial(r),2*t-1)
    return sum(Q-max(alpha,ceilroot(2**i,t-h+i)) for i in range(1,h))-t*alpha


def check(r, t, lower):
    v = score(r,t)
    assert 100*v > lower*Q
    print('degrees',r,'extra',t,'terms',r+t,'score numerator',v,'denominator',Q)


def up(d,n):
    return F(ceilroot(d,n),Q)


if __name__ == '__main__':
    a, b = up(24,4), up(24,3)
    assert max(1+2*a,F(3,2)+b) < F(39,20)
    assert 3*up(36,3) < F(909,1000)
    assert 2*up(120,3)+F(1,2) < F(906,1000)
    assert 5*up(120,5) < F(192,100)
    b = up(120,4)
    assert max(4*b,3*b+1,2*b+F(4,3)) < F(1938,1000)
    assert up(5040,6) < F(242,1000)
    # e < 2.719 by a geometric tail after 1/6!
    e = sum(F(1,factorial(j)) for j in range(7)) + F(8,7*factorial(7))
    assert e < F(2719,1000)
    assert 3*(1-up(16,3))-4*e/7>F(1,4)
    assert F(3,2)-e/2>F(14,100)
    print('low-dimensional estimates passed',2*b+F(4,3))
    for case in [(12,7,42),(16,10,43),(20,13,53),(40,30,43),(100,87,20),(400,411,33)]:
        check(*case)
    # The two smallest four-degree patterns sorted by product.
    from itertools import combinations
    short = [s for s in combinations(range(1,36),4) if s[0]*s[1]*s[2]*s[3] < 36]
    assert short == [(1,2,3,4),(1,2,3,5)]
    # Four block values. The radical is the space of constant vectors
    # on each block with the sum of their four values equal to zero.
    for nodes in combinations(range(-5,6),4):
        for j in range(3):
            assert sum(F(b**j,prod(b-c for c in nodes if b!=c)) for b in nodes)==0
    print('four-block interpolation checks passed')
