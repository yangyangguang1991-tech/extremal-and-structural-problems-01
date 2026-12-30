"""Exact degree and decimal certificate. All coefficient lists are low order first."""
from fractions import Fraction as F
from math import factorial, gcd


def interpolate(values):
    """Recover an integer polynomial from its values at 0,1,... via forward differences."""
    basis = [1]
    coeffs = [0] * len(values)
    for i in range(len(values)):
        t, rem = divmod(values[0], factorial(i))
        assert rem == 0
        for j, a in enumerate(basis):
            coeffs[j] += a * t
        values = [y - x for x, y in zip(values, values[1:])]
        basis = [a - i * b for a, b in zip([0] + basis, basis + [0])]
    return coeffs


def evaluate(a, x):
    y = 0
    for c in reversed(a):
        y = x * y + c
    return y


def elimination(x):
    V, B = x * x + x + 1, (x * x + 1) * (x + 1)
    W = V**2 - x**3
    # Return -(x^9 W^4 B^4) times the cubic/quadratic resultant.
    g, c = V**9, V**3 * (x + 1)**2 * (B + 2 * x**2)
    return (g * c**2 - 16 * x**3 * g**2 - 20 * x**3 * W * B * g * c
            - 8 * x**6 * W**2 * B**2 * g + W * B * c**3
            - 3 * x**3 * W**2 * B**2 * c**2 + 3 * x**6 * W**3 * B**3 * c
            - x**9 * W**4 * B**4)


def first_polynomial():
    M = interpolate([elimination(i) for i in range(41)])
    # Divide by 1+x^2 from the top down.
    n = [0] * 39
    for i in reversed(range(39)):
        n[i] = M[i+2]
        M[i] -= n[i]
    assert M[:2] == [0, 0] and n[-1] == 2
    assert all((v > 0 if i <= 20 or i >= 37 else v < 0) for i, v in enumerate(n))
    assert [evaluate(n, x) > 0 for x in [1, F(3, 2), 7, 11, 12, 13]] == [
        True, False, False, False, True, True]
    return n


def rational_parts(x):
    V = x**2 + x + 1
    B = (x**2 + 1) * (x + 1)
    return (x + 1)**4 * (B + 2 * x**2)**2, 16 * x**3 * V**3


def determinant(rows):
    """Fraction-free elimination with pivoting on integer matrices."""
    s = t = 1
    n = len(rows)
    for k in range(n - 1):
        i = next((i for i in range(k, n) if rows[i][k]), None)
        if i is None:
            return 0
        if i != k:
            rows[k], rows[i] = rows[i], rows[k]
            s = -s
        pivot = rows[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                rows[i][j], r = divmod(pivot * rows[i][j] - rows[i][k] * rows[k][j], t)
                assert not r
        t = pivot
    return s * rows[-1][-1]


def sylvester(n, v):
    a = interpolate([rational_parts(i)[0] - v * rational_parts(i)[1] for i in range(11)])
    rows = [[0] * i + n + [0] * (9 - i) for i in range(10)]
    rows += [[0] * i + a + [0] * (37 - i) for i in range(38)]
    return determinant(rows)


def primitive(n):
    raw = interpolate([sylvester(n, i) for i in range(39)])
    scale = gcd(*raw)
    q = [t // scale for t in raw]
    if q[-1] < 0:
        q = [-t for t in q]
    assert q[-1] == 2**124 and q[0] == (53 * 107)**4
    assert sylvester(n, -1) in (scale * evaluate(q, -1), -scale * evaluate(q, -1))
    return q


def trim(a, p):
    a = [t % p for t in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def remainder(a, b, p):
    a = a[:]
    inv = pow(b[-1], -1, p)
    for k in range(len(a) - len(b), -1, -1):
        c = a[k + len(b) - 1] * inv % p
        if c:
            for j, x in enumerate(b):
                a[k + j] -= c * x
    return trim(a[:len(b)-1], p)


def gcd_degree(a, b, p):
    while b:
        a, b = b, remainder(a, b, p)
    return len(a) - 1


def multiply(a, b, f, p):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                c[i+j] += x * y
    return remainder(c, f, p)


def degrees(q, p, targets):
    f = [0] * 229
    f[::6] = [c % p for c in q]
    assert f[-1]
    # Modular powering uses ordinary polynomial long division.
    z = [0, 1]
    out = {}
    for k in range(1, max(targets) + 1):
        w = z
        for bit in bin(p)[3:]:
            w = multiply(w, w, f, p)
            if bit == '1':
                w = multiply(w, z, f, p)
        z = w
        if k in targets:
            v = z + [0, 0]
            v[1] -= 1
            out[k] = gcd_degree(f, trim(v, p), p)
    return out


def decimals(n):
    lo, hi = F(11), F(12)
    for _ in range(250):
        x = (lo + hi) / 2
        if evaluate(n, x) > 0:
            hi = x
        else:
            lo = x
    assert evaluate(n, lo) < 0 < evaluate(n, hi)
    assert 11626363254958998887 < lo * 10**18 < hi * 10**18 < 11626363254958998888
    # Numerator and denominator separately increase. Do not assume D is monotone.
    a, b = rational_parts(lo)
    c, d = rational_parts(hi)
    K = 1036425091174407662560924871143431636183453825703873004860510
    assert F(K, 10**60)**6 < a/d < c/b < F(K + 1, 10**60)**6
    print("Truncated at 60 places:", K)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    n = first_polynomial()
    decimals(n)
    q = primitive(n)
    print("Degrees of N, Q, Q(Y^6):", len(n)-1, len(q)-1, 6*(len(q)-1))
    s = degrees(q, 157, [6, 38, 57, 114])
    print("157", s)
    assert s == {6: 0, 38: 0, 57: 0, 114: 228}
    t = degrees(q, 5, [2, 4, 6, 12, 26, 52, 78, 156])
    print("5", t)
    assert t[156] - t[78] - t[52] - t[12] + t[26] + t[6] + t[4] - t[2] == 156
    print("A factor of degree 156 modulo 5 rules out a split into two factors of degree 114.")
    return n, q


if __name__ == "__main__":
    main()
