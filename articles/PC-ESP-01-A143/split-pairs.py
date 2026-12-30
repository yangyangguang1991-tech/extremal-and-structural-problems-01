"""Direct modular enumeration of small split pairs. Python 3.11 or later.

After translating one of the roots of the first polynomial to zero,
index products on the other n-1 roots by all nonconstant coefficients.
Do not assume any of the tree recurrences, symmetry, or simplicity.
"""
from itertools import combinations_with_replacement as choices
from math import comb

def coefficients(roots, modulus):
    v = [1]
    for root in roots:
        v = [(b - root*a) % modulus for a, b in zip(v+[0], [0]+v)]
    return tuple(v)

def enumerate_units(p, n, digits, expected):
    q = p**digits
    first = {coefficients(A, q) for A in choices(range(q), n-1)}
    hits = set()
    tested = 0
    # The target is nonzero modulo q, so no second root can be 0.
    for B in choices(range(1, q), n):
        tested += 1
        v = coefficients(B, q)
        if v[0] and v[1:] in first:
            hits.add((-v[0]) % q)
    assert tested == comb(q+n-2, n)
    assert hits == set(expected), (p, n, digits, sorted(hits))
    print("prime",p,"size",n,"modulus",q,"second multisets",tested,"nonzero differences",sorted(hits))
    return tested

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    total = 0
    for n, h in enumerate([0, 0, 2, 2, 4], 1):
        d = 4 if n < 5 else 5
        total += enumerate_units(2,n,d,range(2**h,2**d,2**h))
    total += enumerate_units(3,1,2,range(1,9))
    total += enumerate_units(3,2,2,range(1,9))
    total += enumerate_units(3,3,3,[v for v in range(1,27) if v%9 in (4,5) or v%3 == 0])
    total += enumerate_units(3,4,3,[9,18])
    print("Total",total)
