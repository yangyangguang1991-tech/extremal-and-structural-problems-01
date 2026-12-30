"""Independent arithmetic for the accompanying proof. Standard Python 3.10+."""
from fractions import Fraction as F
from math import comb, gcd, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions.")


def poly_product(x, y):
    out = [0] * (len(x) + len(y) - 1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            out[i+j] += a*b
    return out


def derivative_remainders(j):
    h = [1]
    for a in range(-j, j+1):
        h = poly_product(h, [-a, 1])
    dh = [i*h[i] for i in range(1, len(h))]
    # Evaluate X^i H in the quotient by H' through a companion matrix.
    n = len(dh)-1

    def shift(row):
        return [a - row[-1]*F(b, dh[-1]) for a, b in zip([0] + row[:-1], dh)]

    powers = [[1] + [0]*(n-1)]
    for _ in range(len(h)+1):
        powers.append(shift(powers[-1]))
    return [[sum(c*powers[i+k][m] for i, c in enumerate(h)) for m in range(n)] for k in range(3)]


def derivative_checks():
    for j, scale, numerators, multiplier, square in [
        (2, 5, [[0,16,0,-10],[8,0,-14,0],[0,8,0,-14]], F(7,5), [0,F(72,25),0,0]),
        (3, 7, [[0,-216,0,196,0,-28],[-144,0,372,0,-84,0],[0,-144,0,372,0,-84]], 3, [0,-72,0,F(216,7),0,0])
    ]:
        rows = derivative_remainders(j)
        assert [[c*scale for c in row] for row in rows] == numerators
        assert [multiplier*x-y for x,y in zip(rows[0], rows[2])] == square
    # Independently enumerate by list length. Start at the smallest length
    # for the main interval. For the outer range stop when the linear test fails.
    primes = [True]*10000
    for r in range(2,100):
        if primes[r]:
            for v in range(r*r,10000,r):
                primes[v] = False
    total = extend = more = 0
    for p in range(7,10000):
        if not primes[p]:
            continue
        low = max(4,(9*p-13+10)//11)
        total += max(0,p-1-low)
        extend += max(0,min(p-2,(6*p-9)//7)-low+1)
        for n in range(low-1,3,-1):
            d = p-n-1
            y = 9*p-11*n-13
            if 5*d >= p or d <= 6*y+12:
                break
            if d+2*y-12+y*y < 2*p:
                more += 1
    assert (total+more,extend,more) == (1051758,223542,9145)
    print("W153. Six remainders, both signs and three counts verified.",total+more,extend,more)


if __name__=="__main__":
    derivative_checks()
