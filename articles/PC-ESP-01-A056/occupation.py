"""Verify the two occupation certificate files by adjacent transpositions."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import factorial, prod
from pathlib import Path
import json

def require(test, label):
    if not test:
        raise ValueError(label)

def read(name):
    return json.loads((Path(__file__).parent / 'code' / name).read_bytes())

def orbit(tag, cuts):
    name, _, mark = tag.partition('.')
    mask = int(name[1:])
    require(0 < mask < 256, tag)
    a = frozenset(i for i in range(8) if mask >> i & 1)
    i = int(mark) if mark else -1
    require(len(a) == {'T': 3, 'F': 5, 'H': 6}[name[0]], tag)
    require((i in a) if len(a) == 6 else (i == -1), tag)
    queue = [(a, i)]
    found = set(queue)
    for b, k in queue:
        for j in range(1, 8):
            if str(j) in cuts:
                continue
            def swap(v):
                return 2 * j - 1 - v if v in (j - 1, j) else v
            new = frozenset(map(swap, b)), swap(k)
            if new not in found:
                found.add(new)
                queue.append(new)
    return queue

cols = [frozenset(c) for c in combinations(range(8), 4)]
planes = {a for a in cols if all(sum((i >> j) & 1 for i in a) % 2 == 0 for j in range(3))}
require(len(planes) == 14, 'plane count')
def check(key, data, objective):
    den, weights = data
    require(int(den) > 0, key)
    coefs = Counter()
    cost = 0
    for tag, numerator in weights:
        images = orbit(tag, key)
        w = Fraction(int(numerator), int(den) * len(images))
        require(w > 0, key)
        for row, mark in images:
            cost += w * (2 if len(row) == 6 else 1)
            for a in cols:
                if row < a or (a < row and (mark < 0 or mark in a)):
                    coefs[a] += w
    require(cost == sum(objective(a) for a in planes), key)
    for a in cols:
        excess = coefs[a] - objective(a)
        require(excess >= 0 and (a not in planes or excess == 0), (key, a))

def labeled(a, key):
    return prod(max(0, sum(i < int(k) for i in a) - j) for j, k in enumerate(key))

def coefficient(a, key):
    num = labeled(a, key)
    d = prod(factorial(k) for k in Counter(key).values())
    require(num % d == 0, key)
    return num // d

dual, pairs = read('187-dual.json'), read('187-pairs.json')
extra = {'1277': 2, '1367': 1, '1377': 2, '2277': 4, '2377': 2}
for t in combinations_with_replacement('12345678', 4):
    key = ''.join(t)
    check(key, dual['quartic'].pop(key),
          lambda a: 2 * labeled(a, key) + extra.get(key, 0))
for t in combinations_with_replacement(range(1, 8), 3):
    key = ''.join(map(str, t))
    alpha = 9 if key in ('166', '167') else 7
    size = prod(min(k, 8-k) for k in t)
    check(key, dual['cubic'].pop(key),
          lambda a: size * alpha - 7 * prod(2 * sum(i < k for i in a) - k for k in t))
require(not dual['cubic'] and not dual['quartic'], 'unused dual rows')
# Repeated digits encode the integer coefficients of the linear factors of 2R.
totals = Counter()
for factors in [('7777888888', '678', '678', '678'), ('12233', '7888', '678', '678')]:
    for term in product(*factors):
        totals[''.join(sorted(term))] += 1
require(len(totals) == 41 and not totals.keys() & extra.keys(), 'monomials')
for a in cols:
    require(coefficient(a, '1277') == coefficient(a, '2277'), a)
for j in ['1277', '1367', '1377', '2377']:
    for g, m in totals.items():
        key = j + '_' + g
        check(key, pairs.pop(key), lambda a: 2 * coefficient(a, g) + m * coefficient(a, j))
require(not pairs, 'unused pair rows')
print('Verified 330 quartic, 84 cubic and 164 paired certificates.')
print('Checked 40460 coefficient inequalities and 8092 plane equalities.')
