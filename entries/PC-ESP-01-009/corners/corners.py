"""Run with Python 3.11 or newer. Only the large-prime calculation needs SymPy.
Use --small to run the finite census with the standard library alone.
"""
import math
import sys


def large():
    import sympy as sp
    from math import comb
    a, b = sp.symbols('a b')

    def sample(n, d):
        # n is an interpolation node. Only the boundary already uses n = -1.
        total = 0
        for j in range(n):
            for k in range(j % 3, n - j, 3):
                total += sum(comb(d, r) * (j - k)**(d - r)
                             * (3 if r == 0 else 2 * a**r)
                             for r in range(0, d + 1, 2))
        for t in range(1, n):
            v = (-1)**(n - 1 - t) * (-t, 2*t + 2 + a, -2 - t - a)[t % 3]
            total += 2 * ((v + b)**d - v**d)
        return total

    for e in (0, 3):
        numerators = []
        for d in (2, 4, 6, 8):
            m = d + 2
            x = -sp.Rational(1 + e, 6)
            nodes = range(1, m + 2)
            moment = sp.expand(sum(sample(6*j + e, d) *
                              sp.prod((x-k)/(j-k) for k in nodes if k != j)
                              for j in nodes))
            num, den = sp.together(moment).as_numer_denom()
            assert den.is_Integer and math.gcd(int(den), 210**20) == int(den)
            numerators.append(sp.expand(num))
            if d == 2:
                expected = 2*(1 - 6*b*b + (12*b if not e else -12*a*b))/3
                assert sp.expand(moment - expected) == 0
        eliminate, keep = (b, a) if not e else (a, b)
        polys = [sp.resultant(numerators[0], num, eliminate)
                 for num in numerators[1:]]
        if e:
            # b is nonzero by the second moment.
            polys = [sp.expand(g / b**min(row[0] for row in sp.Poly(g, b).monoms()))
                     for g in polys]
        r1, r2 = (sp.resultant(polys[0], g, keep) for g in polys[1:])
        val = math.gcd(int(r1), int(r2))
        expected = 2**116*3**44*7**5*13 if not e else 2**160*3**46*7
        print("Parity class", e, "first elimination", sp.factor(polys[0]))
        print("Integer gcd", val)
        assert val == expected


def first(m, n, scale, a):
    row = []
    for j in range(n):
        k = n - j - 1
        c = (k - j) % 3
        row.append((scale * (j - k, k, -j)[c] + (0, a, -a)[c]) % m)
    return row


def histogram(m, row):
    n = len(row)
    total = [0]*m
    edge = [0]*m
    for size in range(n, 0, -1):
        assert (row[0] + row[size-1]) % m == 0
        if size > 1:
            edge[row[0]] += 1
        for j in range(size):
            total[row[j]] += 1
        for j in range(size-1):
            row[j] = (row[j] + row[j+1]) % m
    return total, edge


def error(m, n, data, b):
    total, edge = data
    avg = n*(n+1)//(2*m)
    return [total[i] - avg + edge[(i-b) % m] + edge[(-i-b) % m]
            - edge[i] - edge[-i] for i in range(m)]


def zeros(initial, step):
    for x, y in zip(initial, step):
        if y:
            q, rem = divmod(-x, y)
            return q if not rem and q >= 0 and all(z+q*w == 0 for z, w in
                                                   zip(initial, step)) else None
    return "all" if not any(initial) else None


def small():
    for m in (5, 7, 13, 49):
        period = 6*m
        for n in range(3, period, 3):
            if (n + 1) % m:
                continue
            result = []
            for scale in (1,):
                for a in range(m):
                    if m == 49 and a % 7 not in ((3, 6) if n % 6 == 0 else (6,)):
                        continue
                    tables = [histogram(m, first(m, n+i*period, scale, a))
                              for i in range(3)]
                    for b in range(m):
                        if m == 49 and b % 7 != 1:
                            continue
                        c, d, e = [error(m, n+i*period, z, b)
                                   for i, z in enumerate(tables)]
                        step = [y-x for x, y in zip(c, d)]
                        assert all(x+2*w == y for x, w, y in zip(c, step, e))
                        z = zeros(c, step)
                        if z is not None:
                            result.append((scale, a, b, z))
                            row = first(m, n, scale, a)
                            row[0] = (row[0] + b) % m
                            row[-1] = (row[-1] - b) % m
                            assert histogram(m, row)[0] == [n*(n+1)//(2*m)]*m
            print("Order", m, "side", n, "solutions", result, flush=True)
            expected = [] if m != 7 else ([(1, 3, 1, "all")] if n == 6 else []) + [(1, 6, 1, "all")]
            assert result == expected


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    small()
    if "--small" not in sys.argv:
        large()
