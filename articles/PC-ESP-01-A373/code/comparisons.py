"""Exact checks for three comparisons in the four-value table."""
from fractions import Fraction as F
from itertools import product

ACTIVE = (1, 2)
GRID = list(product(ACTIVE, repeat=2))


def nonsignalling():
    # Tables are indexed by Alice's setting, Bob's setting, and their outputs.
    tables = {}
    for x, y in product(range(2), GRID + [None]):
        def yes(a):
            if y is None:
                return True
            i, j = y
            return a == i if x == 0 else a != j
        t = {(a, b): F(int(a in ACTIVE and b == yes(a)), 2)
             for a, b in product(range(3), range(2))}
        assert sum(t.values()) == 1 and min(t.values()) >= 0
        assert [t[a, 0] + t[a, 1] for a in range(3)] == [0, F(1, 2), F(1, 2)]
        assert sum(t[a, 1] for a in range(3)) == (1 if y is None else F(1, 2))
        tables[x, y] = t
    positive = sum(tables[x, None][a, 1] for a in ACTIVE for x in range(2)) - 1
    loss = sum(tables[0, y][y[0], 0] + tables[1, y][y[1], 1] for y in GRID)
    assert positive == 1 and loss == 0


def deletion_identity():
    # Constant, p, ell, r, d, x. Test the affine identity on a spanning set.
    for k in range(6):
        u, p, ell, r, d, x = [F(k == j) for j in range(6)]
        f7 = 3 * ell + 2 * r + d - 4 * x
        f10 = p + 3 * ell - r + d - 4 * x
        f24 = u - 4 * p + 4 * ell
        score = 4 * x - d - 4 * ell
        assert u / 6 - score == (f7 + 2 * f10 + ell) / 3 + f24 / 6


def pauli():
    # Four real symmetric projectors. For A=P-Q, tr(A)=0 and A^2=I/2,
    # hence the two eigenvalues are +/-1/sqrt(2).
    def mul(a, b):
        return tuple(sum(a[2*i+k] * b[2*k+j] for k in range(2))
                     for i, j in product(range(2), repeat=2))
    ps = [(1, 0, 0, 0), (0, 0, 0, 1)]
    qs = [tuple(F(k, 2) for k in (1, s, s, 1)) for s in (1, -1)]
    for p, q in product(ps, qs):
        assert mul(p, p) == p and mul(q, q) == q
        a = tuple(x - y for x, y in zip(p, q))
        assert a[0] + a[3] == 0 and a[1] == a[2]
        assert mul(a, a) == (F(1, 2), 0, 0, F(1, 2))
    # Coefficients in the basis 1, sqrt(2) for 1 - 4(1-1/sqrt(2))/2.
    loss = (F(1, 2), -F(1, 4))
    assert (1 - 4 * loss[0], -4 * loss[1]) == (-1, 1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    nonsignalling()
    deletion_identity()
    pauli()
    print("Verified the nonsignalling construction, deletion identity and Pauli witness.")
