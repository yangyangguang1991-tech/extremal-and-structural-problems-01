"""Finite checks for the partial-separation argument. Use Python 3.12."""
from itertools import combinations, product
from collections import Counter

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def spaces(d, k, p):
    for piv in combinations(range(k), d):
        values = [(i, j) for i, col in enumerate(piv)
                  for j in range(col + 1, k) if j not in piv]
        for data in product(range(p), repeat=len(values)):
            a = [[int(j == col) for j in range(k)] for col in piv]
            for (i, j), v in zip(values, data):
                a[i][j] = v
            yield a


def projective(a, p):
    k, d = len(a[0]), len(a)
    for i in range(d):
        for v in product(range(p), repeat=d-i-1):
            yield tuple((a[i][j] + sum(t*z[j] for t, z in zip(v, a[i+1:]))) % p
                        for j in range(k))


def singleton(d, k, p):
    """Enumerate points, then find supporting bases by independent slice tests."""
    n = full = forced = flat = uniform = empty = 0
    for a in spaces(d, k, p):
        n += 1
        pts = list(projective(a, p))
        assert len(set(pts)) == (p**d-1)//(p-1)
        bases = []
        for cols in combinations(range(k), d):
            if all(any(v[c] for c in cols) for v in pts):
                bases.append(cols)
        for cols in combinations(range(k), d):
            for i in cols:
                cut = [v for v in pts if v[i] and all(v[t] == 0 for t in cols if t != i)]
                for h in range(k):
                    if h in cols:
                        continue
                    cnt = Counter(v[h]*pow(v[i], -1, p) % p for v in cut)
                    if not cnt:
                        empty += 1
                    elif len(cnt) == p:
                        assert len(set(cnt.values())) == 1
                        uniform += 1
                    else:
                        assert len(cnt) == 1
                        if len(cut) == 1:
                            assert cols in bases
                            full += 1
                        else:
                            assert len(cut) % p == 0
                            flat += 1
                        for basis in bases:
                            if i not in basis or h in basis:
                                continue
                            sub = [v for v in pts if v[i] and all(
                                v[t] == 0 for t in basis if t != i)]
                            assert len(sub) == 1
                            if sub[0] in cut:
                                v = sub[0]
                                assert v[h]*pow(v[i], -1, p) % p in cnt
                                forced += 1
                                break
                        else:
                            raise AssertionError("No extension to a singleton")
    assert forced == full + flat
    print("Slices", (d, k, p), "spaces", n, "singletons", full,
          "larger constants", flat, "uniform", uniform, "empty", empty)


def degree_tests():
    patterns = cases = rows = 0
    for k in range(2, 12):
        for d in range(1, k):
            r = k-d
            for piv in combinations(range(1, k+1), d):
                patterns += 1
                used = set()
                for t, i in enumerate(piv, 1):
                    for h in range(i+1, k+1):
                        n = sum(i < a < h for a in piv)
                        if h not in piv:
                            g = h-i-n+(i > d)
                            target = d*(g-1)+d-t
                            assert 0 <= target < d*r and target not in used
                            used.add(target)
                        for s in range(min(h-i-1, d-1)+1):
                            if h-i-s > r:
                                continue
                            g = h-i-s+(i > d)
                            assert 1 <= g <= r
                            assert k-i-s+s+d*(g-1)+1 <= (d+1)*r
                            for rho in range(min(s, n)+1):
                                deg = d*(g-1)+d-t+s-rho
                                assert deg > 0 or piv[-1] == d
                                cases += 1
                            rows += 1
                assert (0 in used) == (piv[-1] == d)
    print("Pivot patterns", patterns, "tests", rows, "degree cases", cases)


def angle():
    # Nearest integer to t/p with odd p, including negative t.
    count = 0
    for p in (47, 101, 211, 503, 809, 1009):
        for L in (3, 8, 15):
            for D in (19, 23, 37, 47, 101, 211):
                m = 1
                while D**m < p:
                    m += 1
                possibilities = set(range(p))
                for j in range(m):
                    T = D//L if j == 0 else D+1
                    data = {}
                    for a in range(p):
                        t = (a*D**j + p//2) % p - p//2
                        v = (T+1)//2 + (2*T*t+p)//(2*p)
                        assert 0 <= v <= T+1
                        data.setdefault(v, []).append(a)
                    assert sum(i*len(v) for i, v in data.items()) == p*((T+1)//2)
                    pairs = {(a-b) % p for v in data.values() for a in v for b in v}
                    possibilities &= pairs
                assert len(possibilities) <= 3*(4*L+3)
                for v in possibilities:
                    assert abs((v+p//2) % p-p//2)*(D//L) < p
                count += 1
    print("Angular alphabets with separate translations", count)


def averaging():
    trials = 0
    for R, m, prime in [(2, 3, 11), (3, 2, 11), (3, 3, 29), (4, 3, 67)]:
        assert R**m < prime < 2*R**m
        words = list(product(range(R), repeat=m))
        for C in (1, 3, 5, 11):
            # The same color vector may occur on several graphs.
            labels = words + words[::-1]
            for a in range(1, prime):
                sums = []
                for w, v in enumerate(labels):
                    raw = sum(R**j*x for j, x in enumerate(v))
                    residue = sum((a*R**j*x) % prime for j, x in enumerate(v))
                    assert (residue * pow(a, -1, prime)) % prime == raw
                    sums.append(C*w+residue)
                if a == 1:
                    hits = Counter()
                for i, v in enumerate(sums):
                    for j, u in enumerate(sums[:i]):
                        if u == v:
                            assert labels[i] != labels[j] and (i-j)*C < m*prime
                            hits[i, j] += 1
            assert all(t <= 1 for t in hits.values())
            assert 2*C*sum(hits.values()) <= 4*m*len(labels)*(prime-1)
            trials += 1
    print("Averaging families", trials)


if __name__ == "__main__":
    for params in ((2, 4, 2), (2, 4, 3), (3, 5, 2)):
        singleton(*params)
    degree_tests()
    angle()
    averaging()
