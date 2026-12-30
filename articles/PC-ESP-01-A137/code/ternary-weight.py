"""Exact finite checks for the order-3 index divisibility bound."""
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
from fractions import Fraction
from math import comb, isqrt

def add(f, g):
    h = [0] * max(len(f), len(g))
    for v in (f, g):
        for i, c in enumerate(v):
            h[i] += c
    return h

def mul(f, g):
    h = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            h[i + j] += a * b
    return h

def sc(c, f):
    return [c * a for a in f]

def divisors(n):
    n = abs(n)
    return {d for j in range(1, isqrt(n)+1) if n % j == 0
            for d in (j, n // j)}

def nonzero_roots(f):
    f = list(f)
    while f and f[0] == 0:
        f.pop(0)
    while f and f[-1] == 0:
        f.pop()
    assert f
    out = set()
    for a in divisors(f[0]):
        for b in divisors(f[-1]):
            for s in (-1, 1):
                x = Fraction(s*a, b)
                if sum(c*x**i for i, c in enumerate(f)) == 0:
                    out.add(x)
    return out

S = [2, -2]
for n in range(2, 61):
    S.append(-2*S[-1] - 3*S[-2])
assert [n for n in range(1, 61) if S[n] == -2] == [1, 2, 5]

X = [0, 1]
R = [[2], [0, 3]]
for n in range(2, 9):
    R.append(add(sc(3, mul(X, R[-1])),
                 sc(-3, mul([-1, 0, 1], R[-2]))))
for n in (4, 6, 7, 8):
    f = add(R[n], sc(-(3**n), X))
    assert nonzero_roots(f) == ({-2, -1, 1, 2} if n == 7 else {1, 2})

for f, g, wanted in [
    ([2, -5, 0, 0, 3], [0, 0, 10], {-1, 1, 2}),
    ([2, 0, -5, 0, 0, 3], [-2, 0, 0, 10], {1, 2})
]:
    h = add(sc(2, mul(f, f)), sc(-4, mul([0, 0, 1], mul(f, g))))
    h = add(h, mul([0, -1, 0, 0, 1], mul(g, g)))
    assert nonzero_roots(h) == wanted

def u(n):
    return 15 - 6*2**n + (-3)**n

assert [n for n in range(1, 101) if u(n) == 0] == [1, 2, 4]
for n in range(101):
    v = sum(comb(i+j, j)*7**i*(-6)**j
            for i in range(n//2+1) for j in range(n//3+1)
            if 2*i+3*j == n)
    assert u(n+3) == -60*v
for n in range(1, 101):
    assert u(2*n) % 2 == 0
    assert u(4*n) % 4 == 0
print("OK")
