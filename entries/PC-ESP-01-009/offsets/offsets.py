"""Exact checks for a zero-sum offset extension of the endpoint theorem.

Requires Python 3.11 and SymPy 1.13.1. No local input files.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, factorial, gcd, prod

import sympy as sp

a, b, c, t = sp.symbols("a b c t")


@lru_cache(None)
def histogram(n):
    # A tuple (x, y, z, w) denotes x + y*a + z*b + w*c.
    row = []
    for j in range(n):
        k = n - 1 - j
        u, v, w = ((j-k, 0, -2), (k, 1, 1), (-j, -1, 1))[(j-1) % 3]
        z = int(j == 0) - int(k == 0)
        row.append((u, v, z, w - 2*(n % 2)*abs(z)))
    counts = Counter()
    while row:
        counts.update(row)
        row = [tuple(x+y for x, y in zip(r, s)) for r, s in zip(row, row[1:])]
    return counts


def moment(e, d):
    raw = Counter()
    nodes = range(1, d+4)
    for i in nodes:
        weight = (-1)**(i-1)*comb(d+2, i-1)*prod(6*j+1+e for j in nodes if i != j)
        for term, multiplicity in histogram(6*i+e).items():
            raw[term] += weight*multiplicity
    denom = 6**(d+2)*factorial(d+2)
    terms = {}
    for j in range(d+1):
        for k in range(d-j+1):
            for l in range(d-j-k+1):
                h = d-j-k-l
                value = sum(x**h*y**j*z**k*w**l*s for (x, y, z, w), s in raw.items())
                if value:
                    multinomial = comb(d, j)*comb(d-j, k)*comb(d-j-k, l)
                    terms[j, k, l] = sp.Rational(value*multinomial, denom)
    return sp.Poly.from_dict(terms, a, b, c).as_expr()


def cleared(expr):
    # Pick the least common denominator of the rational coefficients.
    denom, numerator = sp.Poly(expr, a, b, domain=sp.QQ).clear_denoms()
    assert gcd(int(denom), 210**64) == int(denom)
    return numerator.as_expr()


def eliminate(e):
    assert moment(e, 1) == 0
    tested = {}
    for d in (2, 3, 4, 5, 6, 8):
        S = moment(e, d)
        E = sp.cancel(S/c**(d % 2)).subs(c**2, t)
        assert not E.has(c)
        assert sp.expand(S - c**(d % 2)*E.subs(t, c**2)) == 0
        tested[d] = E

    # Nonzero c. Odd moments may now be divided by c.
    ix = 2 if e else 3
    expr = tested[ix]
    coeff = expr.coeff(t)
    assert coeff == (16 if e else 1)
    value = -expr.subs(t, 0)/coeff
    def sub(d):
        return cleared(tested[d].subs(t, value))
    g = sub(5-ix)
    polys = [sp.resultant(g, sub(i), b) for i in (4, 5, 6)]
    divisor = gcd(*(int(sp.resultant(polys[0], p, a)) for p in polys[1:]))
    assert divisor > 0
    for p in (2, 3, 5, 7):
        while divisor % p == 0:
            divisor //= p
    assert divisor == 1
    print(e, "c nonzero", "remaining divisor", divisor)

    # Zero c. Eliminate from the even powers only.
    def zero(i):
        return cleared(tested[i].subs(t, 0))
    x, y = (a, b) if e else (b, a)
    polys = [sp.resultant(zero(2), zero(i), x) for i in (4, 6, 8)]
    if e:
        assert zero(2).subs(b, 0) != 0
        polys = [sp.cancel(p/y**min(mon[0] for mon in sp.Poly(p, y).monoms()))
                 for p in polys]
    divisor = gcd(*(int(sp.resultant(polys[0], p, y)) for p in polys[1:]))
    assert divisor == (2**160*3**46*7 if e else 2**116*3**44*7**5*13)
    print(e, "c zero", "gcd", divisor)


def balanced(m, n, scale, A, B, C):
    row = []
    for j in range(n):
        k = n-1-j
        val = (scale*(j-k)-2*C, scale*k+C+A, -scale*j+C-A)[(k-j) % 3]
        if j == 0:
            val += B-2*C*(n % 2)
        if k == 0:
            val -= B+2*C*(n % 2)
        row.append(val % m)
    count = [0]*m
    quota = n*(n+1)//(2*m)
    while row:
        for v in row:
            count[v] += 1
            if count[v] > quota:
                return False
        row = [(x+y) % m for x, y in zip(row, row[1:])]
    return count == [quota]*m


def census():
    for m, n in ((5, 9), (7, 6)):
        assert not any(balanced(m, n, 0, A, B, 1)
                       for A, B in product(range(m), repeat=2))
        print(m, n, "zero slope", [])
    for m in (5, 7, 13, 49):
        for n in range(3, 6*m, 3):
            if (n+1) % m:
                continue
            hits = []
            for A, B, C in product(range(m), repeat=3):
                if m == 49:
                    if C % 7 or B % 7 != 1 or A % 7 not in ((6,) if n % 2 else (3, 6)):
                        continue
                if balanced(m, n, 1, A, B, C):
                    hits.append((A, B, C))
            expected = [(6, 1, 0)] if m == 7 else []
            if m == 7 and n % 2 == 0:
                expected.insert(0, (3, 1, 0))
            assert hits == expected
            print(m, n, "unit slope", hits)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for parity in (0, 3):
        eliminate(parity)
    census()
