"""Exact tests for the shortened, integer Plotkin inequality. Python 3.10+."""
from fractions import Fraction
from math import factorial, comb


def pairs(B, q):
    t, s = divmod(B, q)
    return (q-s)*comb(t, 2) + s*comb(t+1, 2)


def at(x, M, t):
    alpha = Fraction(x)
    r = 2*alpha**M/factorial(M)
    assert t*t <= r < (t+1)**2
    # Sign of alpha * t * (2*sqrt(r)-t-1) - M*r.
    d = 4*alpha**2*t*t*r - (M*r + alpha*t*(t+1))**2
    return (d > 0) - (d < 0)


steps = 0
for q in range(2, 202):
    for B in range(2, 502):
        t = B // q
        inc = pairs(B+1, q) - pairs(B, q)
        assert inc == t
        assert B*(B-1)*t-2*B*pairs(B, q) == B*t*(q*(t+1)-B-1) >= 0
        steps += 1
print("Discrete increments checked", steps)
for M, t, left, right in [(3,4,"3.83828504","3.83828505"), (4,6,"4.70818759","4.70818760")]:
    assert at(left, M, t) == -1
    assert at(right, M, t) == 1
    print("m", 2*M-2, "M", M, "floor", t, "bracket", left, right)
