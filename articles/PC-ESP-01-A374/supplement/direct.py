"""Independent validation by direct tied-answer equations in Bell coordinates.
Run with Python 3.12 in the distributed article tree.
Only the Python standard library is used. Both contact files and the census are read as data.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from math import gcd, prod
from pathlib import Path
import csv, io
if not __debug__:
    raise SystemExit('Use Python with assertions enabled')
base = Path(__file__).resolve().parents[1] / 'code'

def read(name):
    return (base / name).read_text(encoding='utf-8-sig')

def prim(a):
    d = gcd(*a) or 1
    return tuple((x // d for x in a))

def null(rows, n):
    """Exact integer basis of a rational nullspace by back substitution."""
    base = {}
    for a in rows:
        j = 0
        while j < n:
            if not a[j]:
                j += 1
                continue
            if j not in base:
                base[j] = prim(a)
                break
            b = base[j]
            c, d = (b[j], a[j])
            a = tuple((c * x - d * y for x, y in zip(a, b)))
            j += 1
    solutions = []
    order = sorted(base, reverse=True)
    for j in range(n):
        if j in base:
            continue
        v = [int(i == j) for i in range(n)]
        for i in order:
            row = base[i]
            a = -sum((x * y for x, y in zip(row, v)))
            if a:
                v = [row[i] * x for x in v]
                v[i] = a
        solutions.append(prim(v))
    return tuple(solutions)
grid = range(12)
phi = tuple((tuple(map(int, (1, i == 1, i == 2, j == 1, j == 2, j == 3))) for i in range(3) for j in range(4)))
perms = tuple((tuple((4 * p[x // 4] + q[x % 4] for x in grid)) for p, q in product(permutations(range(3)), permutations(range(4)))))

@lru_cache(None)
def trans(m):
    return tuple((sum((1 << p[x] for x in grid if m >> x & 1)) for p in perms))

@lru_cache(16384)
def orbit(M):
    return tuple((tuple(sorted(t)) for t in zip(*(trans(m) for m in M))))

def key(blocks):
    return min((tuple(sorted(v)) for v in zip(*(orbit(m) for m in blocks))))

def dot(a, b):
    return sum((x * y for x, y in zip(a, b)))

def lin(w, vec):
    return tuple((dot(w, col) for col in zip(*vec)))

def evalblocks(v):
    return ((0,) * 12,) + tuple((tuple((dot(v[i:i + 6], p) for p in phi)) for i in range(0, len(v), 6)))

@lru_cache(32768)
def tied(T, M):
    """Variables are additive Bob coefficients excluding his reference answer.
    Every co-minimum is a linear equality on those variables.
    """
    n = 6 * (len(M) - 1)
    assert sorted(set(M)) == list(M) and all((m and m & T == m for m in M))
    rows = []
    first = []
    for x in grid:
        ties = [i for i, m in enumerate(M) if m >> x & 1]
        assert bool(ties) == bool(T >> x & 1)
        first.append(ties[0] if ties else 0)
        for j in ties[1:]:
            row = [0] * n
            i = ties[0]
            if i:
                row[6 * i - 6:6 * i] = [-v for v in phi[x]]
            row[6 * j - 6:6 * j] = phi[x]
            rows.append(row)
    local = null(rows, n)
    assert local
    answers = []
    for v in local:
        blocks = evalblocks(v)
        answers.append(tuple((blocks[i][x] for x, i in enumerate(first))))
    return (local, answers)

@lru_cache(32768)
def strict(M, coef):
    s = evalblocks(coef)
    assert len(s) == len(M)
    minima = tuple(map(min, zip(*s)))
    signs = set()
    for x in grid:
        winners = [row[x] for row, m in zip(s, M) if m >> x & 1]
        if not winners:
            continue
        assert len(set(winners)) == 1
        vals = {row[x] - winners[0] for row, m in zip(s, M) if not m >> x & 1}
        assert 0 not in vals
        signs.update((c > 0 for c in vals))
    assert len(signs) == 1
    return (signs.pop(), minima, tuple(map(max, zip(*s))))

def verify(T, M, profile):
    results = [tied(T, m) for m in M]
    dims = tuple(sorted((len(local) for local, _ in results)))
    assert dims == profile
    columns = [v for _, data in results for v in data]
    rows = [phi[x] + tuple((col[x] for col in columns)) for x in grid if T >> x & 1]
    w, = null(rows, 6 + len(columns))
    j = 6
    scale = None
    coef = list(w[:6])
    for m, (local, _) in zip(M, results):
        v = lin(w[j:j + len(local)], local)
        j += len(local)
        sig, lo, hi = strict(m, v)
        if scale is None:
            scale = sig
        assert scale == sig
        coef.extend(v)
    coef = prim(coef)
    if not scale:
        coef = tuple((-x for x in coef))
    j = 6
    missing = []
    for x in grid:
        if T >> x & 1:
            continue
        minimum = dot(phi[x], coef[:6])
        j = 6
        for m in M:
            k = j + 6 * (len(m) - 1)
            sig, lo, hi = strict(m, coef[j:k])
            minimum += lo[x]
            j = k
        assert minimum > 0
        missing.append(x)
    tight = sum((prod((sum((m >> x & 1 for m in B)) for B in M)) for x in grid))
    distinct = int(all((any(((m >> a ^ m >> b) & 1 for a, b in pair for B in M for m in B)) for pair in swaps)))
    return ((len(M), len(missing), dims, tuple(sorted(map(len, M))), distinct), tight, coef)
swaps = [[(4 * a + j, 4 * b + j) for j in range(4)] for a in range(3) for b in range(a)] + [[(4 * i + a, 4 * i + b) for i in range(3)] for a in range(4) for b in range(a)]
pairs = read('data/pairs.txt').splitlines()
assert len(pairs) == 5
expected = {}
for label in csv.DictReader(io.StringIO(read('data/arity-dimension-census.csv'))):
    m, h, d, k, c, n = label.values()
    r = (int(m), int(h), tuple(map(int, d)), tuple(map(int, k.split())), int(c))
    assert r not in expected
    expected[r] = int(n)
for count, lines in [(2, pairs), (3, read('data/triples.txt').splitlines())]:
    seen = set()
    rows = Counter()
    words = tight = 0
    for i, line in enumerate(lines):
        numbers = iter(map(int, line.split()))
        T = next(numbers)
        assert 0 < T < 4096
        profile = tuple(map(int, str(next(numbers))))
        M = tuple((tuple((next(numbers) for _ in range(next(numbers)))) for _ in range(count)))
        assert next(numbers, None) is None
        k = key(M)
        assert k not in seen
        seen.add(k)
        r, t, c = verify(T, M, profile)
        rows[r] += 1
        words += 12 * prod(map(len, M))
        tight += t
        if count == 2:
            print(line)
            print('  rank', len(c) - 1, 'tight', t, 'primitive coefficients', c)
    assert rows == {r: v for r, v in expected.items() if r[0] == count}
    print(count, 'settings', len(seen), 'classes', len(rows), 'profiles', words, 'words', tight, 'tight', flush=True)
