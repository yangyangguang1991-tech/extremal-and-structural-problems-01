"""A second calculation using finite differences, quadratic norms and integer determinants."""
from collections import Counter
from functools import lru_cache
from math import comb, gcd, prod


@lru_cache(None)
def profile(e, u):
    n = 6*u+e
    h = Counter()
    for j in range(n):
        for k in range(n-j):
            i = -2-j-k  # Reduce n modulo the prime in the polynomial part.
            sign = (-1)**(n-1-j-k)
            x, y, z = ((j-k, 0, -2), (k-i, 1, 1), (i-j, -1, 1))[(k-j) % 3]
            w = int(j == 0) - int(k == 0)
            edge = int(j == 0) + int(k == 0)
            h[sign*x, sign*y, w, sign*z-2*(n % 2)*edge] += 1
    return h


def interpolate(e, d):
    # Newton differences on the integer grid starting at 1.
    # Scale by 6^N N! so all coefficients are integral.
    N = d+2
    table = [profile(e, i) for i in range(1, N+2)]
    tot = Counter()
    factor = prod(6*j for j in range(1, N+1))
    for level in range(N+1):
        for key, count in table[0].items():
            tot[key] += factor*count
        if level != N:
            factor, rem = divmod(-factor*(7+e+6*level), 6*(level+1))
            assert not rem
            new = []
            for p, q in zip(table, table[1:]):
                v = q.copy()
                v.subtract(p)
                new.append(v)
            table = new
    result = Counter()
    for (x, y, z, w), count in tot.items():
        for i in range(d+1 if y else 1):
            for j in range(d-i+1 if z else 1):
                for k in range(d-i-j+1 if w else 1):
                    scalar = x**(d-i-j-k)*y**i*z**j*w**k
                    result[i, j, k] += scalar*count*comb(d, i)*comb(d-i, j)*comb(d-i-j, k)
    assert all(k % 2 == d % 2 for (_, _, k), value in result.items() if value)
    return {(i, j, k//2): value for (i, j, k), value in result.items() if value}


def add(*terms):
    out = Counter()
    for p in terms:
        out.update(p)
    return {i: x for i, x in out.items() if x}


def mul(p, q):
    out = Counter()
    for i, x in p.items():
        for j, y in q.items():
            out[i+j] += x*y
    return out


def scale(p, d):
    return {i: d*x for i, x in p.items()}


def reduce_moment(e, d, nonzero):
    polys = interpolate(e, d)
    if e and not nonzero:
        # a = (1-6b^2)/(12b), b nonzero.
        f = Counter()
        for (i, j, k), v in polys.items():
            if not k:
                for u in range(i+1):
                    f[d-i+j+2*u] += v*12**(d-i)*comb(i, u)*(-6)**u
        if d == 2:
            assert not any(f.values())
            return {}
        f = {i: v for i, v in f.items() if v}
        shift = min(f)
        return {i-shift: v for i, v in f.items()}

    # D*b^2 = P*b + Q. Also c^2 = Z/delta.
    if e == 0:
        D, P, Q = 6, {0: 12}, {0: 1}
        delta, Z = 2, {(2, 0): 2, (1, 0): -14, (0, 0): -5}
    else:
        D, P, Q = 30, {0: 144, 1: -60}, {0: 485, 1: 48, 2: 24}
        delta, Z = 5, {(2, 0): 1, (1, 0): 2, (0, 1): 6, (0, 0): 20}
    if not nonzero:
        Z = {}
    rows = [Counter() for _ in range(d+1)]
    for (i, j, k), t in polys.items():
        current = {(i, j): t*delta**(d-k)}
        for _ in range(k):
            nxt = Counter()
            for (u, v), x in current.items():
                for (s, w), y in Z.items():
                    nxt[u+s, v+w] += x*y
            current = nxt
        for (u, v), x in current.items():
            rows[v][u] += x
    # Integral Horner reduction in the quadratic algebra.
    r, s, denominator = {}, {}, 1
    for row in reversed(rows):
        r, s = add(scale(row, denominator*D), mul(s, Q)), add(scale(r, D), mul(s, P))
        denominator *= D
    if d <= 3:
        assert not r and not s
    return add(scale(mul(r, r), D), mul(mul(r, s), P), scale(mul(mul(s, s), Q), -1))


def compact(f):
    g = gcd(*f.values())
    factor = 1
    for p in (2, 3, 5, 7):
        while g and g % p == 0:
            g //= p
            factor *= p
    return [f.get(i, 0)//factor for i in range(max(f), -1, -1)]


def determinant(f, g):
    m,n = len(f)-1, len(g)-1
    a = [[0]*i+f+[0]*(n-1-i) for i in range(n)]
    a.extend([0]*i+g+[0]*(m-1-i) for i in range(m))
    prev = 1
    for k in range(m+n-1):
        q = next((i for i in range(k, m+n) if a[i][k]), None)
        if q is None:
            return 0
        a[k],a[q] = a[q],a[k]
        u = a[k][k]
        for i in range(k+1,m+n):
            for j in range(k+1,m+n):
                h, z = divmod(a[i][j]*u-a[i][k]*a[k][j], prev)
                assert z == 0
                a[i][j] = h
        prev = u
    return abs(a[-1][-1])


def verify(e, nonzero):
    assert not reduce_moment(e, 2, nonzero)
    if nonzero:
        assert not reduce_moment(e, 3, nonzero)
    data = [compact(reduce_moment(e, d, nonzero))
            for d in ((4, 5, 6) if nonzero else (4, 6, 8))]
    g = gcd(*(determinant(data[0], f) for f in data[1:]))
    assert g
    for p in (2, 3, 5, 7):
        while g % p == 0:
            g //= p
    print("parity", e, "nonzero", nonzero, "residual gcd", g)
    assert g == (13 if not nonzero and not e else 1)


def test(m, n, L, a, b, c):
    occupancy = [-n*(n+1)//(2*m)]*m
    for i in range(n):
        for k in range(n-i):
            j = n-1-k-i
            x = (L*(j-k)-2*c, L*(k-i)+c+a, L*(i-j)+c-a)[(k-j) % 3]
            y = (-x if i % 2 else x)
            if not j:
                y += b-2*c*(n % 2)
            if not k:
                y -= b+2*c*(n % 2)
            occupancy[y % m] += 1
            if occupancy[y % m] > 0:
                return False
    return not any(occupancy)


def census():
    for m, n in ((5, 9), (7, 6)):
        assert not any(test(m, n, 0, a, b, 1) for a in range(m) for b in range(m))
    for m, n in ((5, 9), (5, 24), (7, 6), (7, 27), (13, 12), (13, 51), (49, 48), (49, 195)):
        solutions = []
        for a in range(m):
            if m == 49 and (a % 7 not in (3, 6) or (n % 2 and a % 7 == 3)):
                continue
            for b in (range(1, 49, 7) if m == 49 else range(m)):
                for c in (range(0, 49, 7) if m == 49 else range(m)):
                    if test(m, n, 1, a, b, c):
                        solutions.append((a, b, c))
        assert solutions == {6: [(3, 1, 0), (6, 1, 0)], 27: [(6, 1, 0)]}.get(n, [])
        print(m, n, solutions)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for parity in (0, 3):
        for nonzero in (False, True):
            verify(parity, nonzero)
    census()
