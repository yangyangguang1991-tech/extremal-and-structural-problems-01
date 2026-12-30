"""Chemical graph certificates. Run with Python 3 (standard library only)."""
from collections import Counter, deque
from itertools import product


def check(test):
    if not test:
        raise ValueError("Certificate verification failed")


def orthogonal(x, y):
    return (x[0]*y[1] - x[1]*y[0] + x[2]*y[3] - x[3]*y[2]) % 3 == 0


def quadrangle():
    # Projective points, with the first nonzero coordinate normalized to 1.
    pts = [x for x in product(range(3), repeat=4) if next((t for t in x if t), 0) == 1]
    lines = set()
    for i, x in enumerate(pts):
        for y in pts[:i]:
            if orthogonal(x, y):
                line = tuple(k for k, z in enumerate(pts) if orthogonal(x, z) and orthogonal(y, z))
                check(len(line) == 4)
                lines.add(line)
    check(len(pts) == len(lines) == 40)
    return {(v, j) for j, line in enumerate(sorted(lines), 40) for v in line}


def alter(E, deleted=(), cut=(), added=()):
    E = {e for e in E if not set(e).intersection(deleted)}
    for pair in cut:
        E.remove(tuple(sorted(pair)))
    for pair in added:
        u, v = sorted(pair)
        check(u != v and (u, v) not in E)
        E.add((u, v))
    return E


def insert(E, v, e1, e2):
    return alter(E, cut=[e1, e2], added=[(u, v) for u in e1+e2])


def verify(n, E, hist):
    V = {v for e in E for v in e}
    check(len(V) == n and len(E) == 2*n)
    adj = {v: set() for v in V}
    for u, v in E:
        check(u < v)
        adj[u].add(v)
        adj[v].add(u)
    check(all(len(a) == 4 for a in adj.values()))
    H = Counter()
    for v in V:
        q = deque([v])
        dist = {v: 0}
        while q:
            a = q.popleft()
            for b in adj[a]:
                if b not in dist:
                    dist[b] = dist[a] + 1
                    q.append(b)
        check(len(dist) == n)
        H.update(d for u, d in dist.items() if v < u)
    check(H == Counter(dict(enumerate(hist, 1))))
    check(sum(H.values()) == n*(n-1)//2)
    W = sum(k * c for k, c in H.items())
    lower = n*(4*n-76)//2
    check(0 <= W-lower < 34)
    print(f"n={n} H={hist} W={W} W0={lower} gap={W-lower} margin={lower+34-W}")


if __name__ == "__main__":
    g80 = quadrangle()
    g78 = alter(g80, deleted=(0,1), cut=[(7,64),(32,63)],
                added=[(40,41),(42,44),(43,45),(46,47),(7,32),(64,63)])
    g79 = alter(g80, deleted=(40,), added=[(0,4),(5,6)])
    g81 = insert(g80, 80, (0,40), (13,41))
    g82 = insert(g81, 81, (4,44), (0,41))
    verify(78, g78, [156,468,1386,981,12])
    verify(79, g79, [158,474,1422,999,24,4])
    verify(80, g80, [160,480,1440,1080])
    verify(81, g81, [162,483,1443,1152])
    verify(82, g82, [164,490,1451,1216])
