"""Exact finite checks for the order-4 index divisibility bound."""
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
from fractions import Fraction as F

squares = {i*i % 16 for i in range(16)}
pairs = [(r, s) for r in range(16) for s in range(16) if r % 2 or s % 2]
S = {(2*r**4-7*r*r*s*s+8*s**4) % 16 for r, s in pairs}
T = {(-r**4+14*r*r*s*s+15*s**4) % 16 for r, s in pairs}
assert S == {2, 3, 6, 8, 11, 12} and S.isdisjoint(squares)
assert T == {7, 12, 15} and T.isdisjoint(squares)

def points(p):
    return 1 + sum((y*y-x*(x*x-7*x+16)) % p == 0
                   for x in range(p) for y in range(p))

assert (points(7), points(11)) == (8, 16)

def u(n):
    return 30*(216 - 189*2**n + 56*3**n + (-6)**n)

assert [u(n) for n in range(8)] == [
    2520, 0, 0, 0, 90720, 0, 2268000, -5443200
]

def weight(*terms):
    return sum(F(1, t) for t in terms)

assert weight(1, 2, 3, 5) == F(61, 30)
assert weight(1, 2, 4, 6, 7) == F(173, 84)
assert weight(1, 2, 5, 6, 8) == F(239, 120)
assert (F(173, 84) + F(239, 120))/2 == F(3403, 1680) < F(61, 30)
for terms in [(1, 3, 4, 5, 6), (1, 2, 3, 7), (1, 2, 4, 5),
              (1, 2, 4, 7, 8), (1, 2, 4, 6, 9)]:
    assert weight(*terms) < F(61, 30)
trace=[2,1]
for n in range(2,65):
    trace.append(trace[-1]+8*trace[-2])
values=[30,0,0,0]
for n in range(4,65):
    values.append(51*values[-2]-34*values[-3]-336*values[-4])
for n,x in enumerate(values):
    assert x==-10080*(F(trace[n],-528)+F(6**n,1716)+F((-7)**n,4368))
    assert x%30==0
assert [n for n in range(1,65) if values[n]==0]==[1,2,3,5]
print("OK")
