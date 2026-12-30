"""Exact verification of the unrestricted square identity over Q(sqrt(2)).
All Alice and Bob words are kept in separate alphabets. No like-party
commutation is used. No external data or software dependencies.
"""
from fractions import Fraction as Q
from itertools import product
if not __debug__:
    raise RuntimeError('Run without -O')

class Poly(dict):

    def __init__(self, x=0):
        super().__init__(x if isinstance(x, dict) else {((), (), 0): Q(x)} if x else {})

    def add(self, k, v):
        u = self.get(k, Q(0)) + v
        if u:
            self[k] = u
        elif k in self:
            del self[k]

    def __neg__(self):
        return Poly({k: -v for k, v in self.items()})

    def __add__(self, g):
        p = Poly(self)
        for k, v in Poly(g).items():
            p.add(k, v)
        return p
    __radd__ = __add__

    def __sub__(self, g):
        return self + -Poly(g)

    def __rsub__(self, g):
        return -self + g

    def __mul__(self, g):
        p = Poly()
        for ((a, b, t), x), ((c, d, u), y) in product(self.items(), Poly(g).items()):
            if a and c and (a[-1] // 2 == c[0] // 2):
                if a[-1] != c[0]:
                    continue
                c = c[1:]
            z = list(b)
            for j in d:
                if z and z[-1] == j:
                    if j != 4:
                        z.pop()
                else:
                    z.append(j)
            p.add((a + c, tuple(z), (t + u) % 2), x * y * (2 if t == u == 1 else 1))
        return p
    __rmul__ = __mul__

    def __truediv__(self, v):
        return self * Q(1, v)

    def star(self):
        return Poly({(a[::-1], b[::-1], t): v for (a, b, t), v in self.items()})
rt = Poly({((), (), 1): Q(1)})
s = rt / 2
P = [Poly({((j,), (), 0): Q(1)}) for j in range(4)]
P, Cq = (P[:2], P[2:])
Y = [Poly({((), (j,), 0): Q(1)}) for j in range(5)]
D = Y[-1]
R, C = (sum(P), sum(Cq))
T = R + C - 1
H = 1 - T * T
assert H == (R - C) * (R - C) and R * H == H * R and (C * H == H * C)
assert R * C * R == R * (1 - H) and C * R * C == C * (1 - H)
J = T * D
Sigma = Poly()
Z = sum(((A - R / 2) * H * (A - R / 2) for A in P)) + sum(((B - C / 2) * H * (B - C / 2) for B in Cq))
for i, j in product([0, 1], repeat=2):
    A, B = (P[i], Cq[j])
    y = Y[2 * i + j]
    V = A * B
    e = s * y * A - A + V
    g = s * y * B + B - V.star()
    Sigma += e.star() * e + g.star() * g
    J -= A * (1 - y) / 2 + B * (1 + y) / 2
assert 4 * s * J + Sigma + Z == 4 * s * T * D + (1 + T) * (4 - 2 * rt - 2 * T - H / 2)
assert 2 * (4 * s * (rt - 1) - 4 * s * T - (1 + T) * (4 - 2 * rt - 2 * T - H / 2)) == (1 - T) * (1 - T) * (1 - T)
u = -T
assert 2 * (4 * s * (rt - 1) - (1 + T) * (4 - 2 * rt - 2 * T - H / 2)) == 1 - (4 * rt - 3) * u + 3 * u * u + u * u * u
assert 29 ** 2 < 24 ** 2 * 2
print('PASS noncommuting unrestricted operator identity and both scalar remainders over Q(sqrt(2))')
