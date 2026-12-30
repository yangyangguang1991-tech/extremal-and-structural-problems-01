"""Periodic completion in products of cyclic groups of odd prime-power order."""

from itertools import accumulate, product
from math import comb, lcm, prod


def build(factors, seed):
    """Supply prime powers in ascending order of their base prime, e.g. (9,3,5)."""
    if not factors or not seed or any(len(t) != len(factors) for t in seed):
        raise ValueError("Give nonempty factors and a nonempty list of tuples.")
    primes = []
    for b in factors:
        if b < 3 or b % 2 == 0:
            raise ValueError("Each order must be an odd prime power.")
        p = next(k for k in range(3, b + 1, 2) if b % k == 0)
        s = b
        while s % p == 0:
            s //= p
        if s != 1 or (primes and primes[-1] > p):
            raise ValueError("Order the prime powers by increasing prime.")
        primes.append(p)
    data = []
    period = 1
    K = 1
    for t, (p, b) in enumerate(zip(primes, factors)):
        if t == 0 or primes[t - 1] != p:
            K = 1
        R = p - 1
        while R <= len(seed) or any(R % q == 0 for q in primes if q > p):
            R = p * (R + 1) - 1
        v = [0] * R
        for j, w in enumerate(seed):
            v[j + 1] = (w[t] - comb(j, K) - v[j]) % b
        data.append(([(v[k] + v[(k + 1) % R]) % b for k in range(R)], K, b))
        K *= b
        period = lcm(period, R * K)
    return [tuple((u[j % len(u)] + comb(j, K)) % b for u, K, b in data)
            for j in range(period)]


def test(factors, target):
    seed = [tuple((i * i + k * i + 2 * k + 1) % b for k, b in enumerate(factors))
            for i in range(3)]
    z = build(factors, seed)
    P = len(z)
    assert z[:len(seed)] == seed and P == target
    # Encode each tuple by its position in the product. No cyclic identification.
    alphabet = list(product(*(range(b) for b in factors)))
    index = {x: j for j, x in enumerate(alphabet)}
    m = len(index)
    add = [[index[tuple((x + y) % b for x, y, b in zip(a, c, factors))]
            for c in alphabet] for a in alphabet]
    rows = [[index[x] for x in z]]
    for _ in range(P):
        a = rows[-1]
        rows.append([add[x][y] for x, y in zip(a, a[1:] + a[:1])])
    assert rows[P] == rows[0]

    def uniform(values):
        h = [0] * m
        for x in values:
            h[x] += 1
        assert h == [P // m] * m

    for j in range(P):
        uniform(rows[j])
        uniform(row[j] for row in rows[:-1])
        uniform(rows[i][(j - i) % P] for i in range(P))
    edge = []
    counts = [0] * m
    saved = []
    for side in range(2 * P + 1):
        if side:
            # Accumulating the old right edge gives the new diagonal.
            edge = list(accumulate([rows[0][(side - 1) % P]] + edge, lambda a, c: add[a][c]))
            for x in edge:
                counts[x] += 1
        delta = tuple(m * n - side * (side + 1) // 2 for n in counts)
        if side < P:
            saved.append(delta)
        else:
            assert saved[side % P] == delta
    assert not any(saved[P - 1])
    print("Orders", factors, "P", P, "multiplicity per line", P // prod(factors))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required.")
    for orders, period in [((3, 3), 72), ((9, 3), 216), ((3, 9), 216),
                           ((3, 3, 3), 216), ((5, 5), 100), ((9, 9), 648),
                           ((3, 3, 5), 360), ((3, 3, 7), 504)]:
        test(orders, period)
