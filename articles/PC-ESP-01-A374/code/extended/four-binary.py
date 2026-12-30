"""Rank-eight bases of the (2,2,2,2,5) profile."""
from itertools import product, combinations, combinations_with_replacement, permutations
from collections import Counter, defaultdict
from math import gcd

def rank(A):
    A = [list(x) for x in A]
    n = len(A)
    r = 0
    m = len(A[0]) if n else 0
    for j in range(m):
        k = next((k for k in range(r, n) if A[k][j]), None)
        if k is None:
            continue
        A[r], A[k] = (A[k], A[r])
        for i in range(r + 1, n):
            if A[i][j]:
                u, v = (A[r][j], A[i][j])
                g = gcd(u, v)
                A[i] = [u // g * x - v // g * y for x, y in zip(A[i], A[r])]
        r += 1
        if r == n:
            break
    return r

def canonplane(a, U):
    W = sum(a)
    V = tuple((W - u for u in U[::-1]))
    return min((a, U), (a, V), key=lambda x: (x[1][-1], tuple((x[1][-1] - u for u in x[1][::-1]))))

def pk(a, U):
    k = U[-1]
    T = tuple((k - u for u in U[::-1]))
    return (5, k, *sum(((1, x) for x in a), ()), len(T) - 1, *T[1:])

def diffs(B, U):
    A = []
    for k in U:
        x = B[k][0]
        for y in B[k][1:]:
            A.append(tuple((v - u for u, v in zip(x, y))))
    return A

def allplanes():
    P = defaultdict(set)
    counts = Counter()
    for a in combinations_with_replacement(range(1, 5), 4):
        if gcd(*a) != 1:
            continue
        B = defaultdict(list)
        for x in product(range(2), repeat=4):
            B[sum((u * v for u, v in zip(a, x)))].append(x)
        S = sorted(B)
        if rank(diffs(B, S)) != 3:
            continue
        counts['weights'] += 1
        for r in (4,):
            for U in combinations(S, r + 1):
                if sum((len(B[u]) for u in U)) < r + 4 or rank(diffs(B, U)) != 3:
                    continue
                P[r].add(canonplane(a, U))
    return (P, counts)
P, c = allplanes()
keys = []
stats = Counter()
for a, U in sorted(P[4], key=lambda x: pk(*x)):
    k = U[-1]
    W = sum(a)
    T = tuple((k - u for u in U[::-1]))
    C = []
    for x in product(range(2), repeat=4):
        S = sum((x[i] * a[i] for i in range(4)))
        if S in U:
            C.append(tuple((x[i] * a[i] for i in range(4))) + (k - S,))
    C.sort()
    ids = {z: i for i, z in enumerate(C)}
    A = [(-1, *[int(z[i] > 0) for i in range(4)], *[int(z[-1] == t) for t in T[1:]]) for z in C]
    assert rank(A) == 8
    ops = []
    for pi in permutations(range(4)):
        if any((a[i] != a[pi[i]] for i in range(4))):
            continue
        for f in range(2):
            if f and (W + T[-1] != 2 * k or tuple((T[-1] - t for t in T[::-1])) != T):
                continue
            op = []
            for z in C:
                zz = tuple((a[i] - z[pi[i]] if f else z[pi[i]] for i in range(4))) + (T[-1] - z[-1] if f else z[-1],)
                op.append(ids[zz])
            ops.append(op)
    out = set()
    stats['planes'] += 1
    for I in combinations(range(len(C)), 8):
        stats['tested'] += 1
        if rank([A[i] for i in I]) != 8:
            continue
        stats['valid'] += 1
        J = min((tuple(sorted((op[i] for i in I))) for op in ops))
        out.add(J)
    for J in out:
        keys.append((*pk(a, U), 8, *sum((C[i] for i in J), ())))
    stats['keys'] += len(out)
keys.sort()
assert len(keys) == len(set(keys))
for key in keys:
    print(' '.join(map(str, key)) + ' ')
