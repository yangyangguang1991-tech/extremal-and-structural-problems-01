"""Compare mixed-alphabet facets with uniform finite scenarios.

Run from the article folder with python -B code/mixed_prior.py.
The comparisons use reduced types, symmetry orbits and counts.
No external data are read. The source lists are specified in the paper.
"""

from collections import Counter
from io import StringIO
from itertools import permutations, product
from math import factorial
from pathlib import Path
import json
import sys

CODE = Path(__file__).resolve().parents[1] / "code"
sys.path.insert(0, str(CODE))
import decode
import independent as checks

DATA = CODE / "data"

# Four binary settings in the order of the rigid, single-plane and
# multiple-plane reconstructions. Each reduced row is revalidated below.
FOUR = """4095 1111 2 2047 3976 2 3071 3908 2 3583 3874 2 3839 3857
4095 1111 2 511 4078 2 767 4061 2 1279 4027 2 2303 3959
4095 1111 2 1279 4027 2 2047 3976 2 2559 3942 2 2815 3925
4095 1111 2 2047 3976 2 3071 3908 2 3279 4083 2 3324 3903
4095 1111 2 831 4092 2 1011 4047 2 1279 4027 2 2303 3959
4095 1111 2 1023 4044 2 1535 4010 2 1791 3993 2 2303 3959
4095 1111 2 2047 3976 2 2559 3942 2 2815 3925 2 3327 3891
4095 1111 2 1023 4044 2 1103 4091 2 1268 4031 2 2303 3959
4095 1111 2 2047 3976 2 3007 4084 2 3067 3919 2 3327 3891
4094 1111 2 1790 3992 2 2038 3982 2 2302 3958 2 2552 3950
4094 1111 2 1524 4014 2 1790 3992 2 2302 3958 2 3066 3918
4092 1111 2 1276 4024 2 2036 3980 2 2300 3956 2 3064 3916
4095 1112 2 831 4092 2 1271 3979 2 2303 3959 2 3067 3919
4095 1112 2 1271 3979 2 1919 4088 2 2559 3942 2 2815 3925
4095 1112 2 287 4094 2 1271 3979 2 2553 3951 2 2815 3925
4095 1112 2 1015 3980 2 1103 4091 2 2303 3959 2 3324 3903
4094 1112 2 2038 3976 2 2552 3950 2 2814 3924 2 3326 3890
4094 1112 2 1010 4046 2 1524 4014 2 1662 3992 2 2302 3958
4095 1122 2 287 4094 2 559 4093 2 1271 3979 2 2299 3911
4095 1122 2 831 4092 2 1271 3979 2 2811 3909 2 3583 3874
4095 1122 2 831 4092 2 1271 3979 2 2559 3942 2 2811 3909
4095 1122 2 287 4094 2 1271 3979 2 2811 3909 2 3581 3887
4095 1122 2 1271 3979 2 1375 4090 2 2553 3951 2 2751 3924
4095 1122 2 1015 3980 2 1647 4089 2 2300 3895 2 3551 4082
4095 1122 2 1015 3980 2 1375 4090 2 1647 4089 2 2300 3895
4095 1122 2 1015 3980 2 1375 4090 2 2557 3878 2 3839 3857
4095 1222 2 287 4094 2 2039 3976 2 2811 3909 2 3325 3875
4095 1222 2 287 4094 2 763 3917 2 1271 3979 2 2301 3879
4095 1222 2 1271 3979 2 1839 3576 2 2463 4086 2 2811 3909
4095 1222 2 815 3580 2 1271 3979 2 2811 3909 2 3551 4082
4095 1222 2 815 3580 2 1271 3979 2 2463 4086 2 2811 3909
4095 1222 2 1271 3979 2 1903 2552 2 2751 3924 2 3551 4082
4095 1222 2 831 4092 2 1271 3979 2 2553 3942 2 2810 3925
4095 1222 2 1015 3980 2 1311 3834 2 2557 3878 2 3823 4081
4095 1222 2 1015 3980 2 1103 4091 2 2557 3878 2 2814 3861
4094 1122 2 638 4056 2 1010 4046 2 1524 4014 2 2302 3890
"""


def lifted(row):
    entries = iter(map(int, row.split()))
    assert next(entries) == 4095
    next(entries)
    masks = sorted((tuple(next(entries) for _ in range(next(entries))) for _ in range(2)), key=len)
    sizes = (3, 4, *(len(m) for m in masks))
    if sizes not in ((3, 4, 3, 4), (3, 4, 4, 4)):
        return
    tight = {(i, j, a, b) for i, j, a, b in product(*(range(n) for n in sizes))
             if masks[0][a] & masks[1][b] & (1 << (4*i+j))}
    # Every party-relabeling maps the first two positions en bloc to one party.
    automorphisms = []
    for order in permutations(range(4)):
        if order[0]//2 != order[1]//2 or tuple(sizes[j] for j in order) != sizes:
            continue
        for op in product(*(permutations(range(n)) for n in sizes)):
            p, q, r, s = op
            x, y, z, t = order
            if all((p[w[x]], q[w[y]], r[w[z]], s[w[t]]) in tight for w in tight):
                automorphisms.append((order, op))
    choices = set(product(*[range(n) if n == 3 else [None] for n in sizes]))
    sizes_orbit = []
    while choices:
        c = next(iter(choices))
        orbit = {tuple(f[i][c[j]] if c[j] is not None else None for i, j in enumerate(order))
                 for order, f in automorphisms}
        assert orbit <= choices
        choices -= orbit
        sizes_orbit.append(len(orbit))
    group = 8 * factorial(4)**4
    stabilizer = len(automorphisms) * 2**sizes.count(3)
    assert group % stabilizer == 0
    return sizes, len(automorphisms), sorted(sizes_orbit), group//stabilizer * sum(sizes_orbit)


def effective(rec):
    c = rec["coefficients"]
    def count(axis):
        return len({tuple(c[i+j] if j else 0 for i in range(0,len(c),6)) for j in axis})
    return count([0,1,2]), count([0,3,4,5])



def binary_layers():
    seen = set()
    for source in ((DATA / "pairs.txt").read_text(encoding="ascii").splitlines(),
                   (DATA / "triples.txt").read_text(encoding="ascii").splitlines(),
                   StringIO(FOUR)):
        for _, grid, blocks, dims in decode.read(source):
            if any(len(pair) != 2 for pair in blocks):
                continue
            score = decode.decode(grid, blocks, dims)
            values = checks.evaluate(3, 4, score["arity"], score["coefficients"])
            _, _, masks, _, _ = checks.table(3, 4, values)
            assert masks == blocks
            key, _ = checks.orbit(3, 4, blocks)
            assert key not in seen
            seen.add(key)
            yield blocks
    assert Counter(map(len, seen)) == {2: 2, 3: 7, 4: 36}


def uniform():
    # Every four-outcome measurement with a repeated label is obtained
    # by duplicating one of three labels. Alice can exchange her two
    # measurements after the duplication. Bob may have inactive settings.
    sizes = {}
    for blocks in binary_layers():
        for duplicate in range(3):
            def lift(mask):
                return mask | (((mask >> (4 * duplicate)) & 15) << 12)
            family = tuple(tuple(lift(v) for v in pair) for pair in blocks)
            key, stabilizer = checks.orbit(4, 4, family)
            if key in sizes:
                assert sizes[key] == stabilizer
            sizes[key] = stabilizer
    assert Counter(map(len, sizes)) == {2: 3, 3: 6, 4: 80}
    for n in (3, 4):
        # Add joint-event positivity, one orbit with 2*n*4*2 facets.
        count = 1
        total = 2*n*4*2
        group = 2 * factorial(4)**2 * factorial(n) * 2**n
        for key, stabilizer in sizes.items():
            unused = n - len(key)
            if unused < 0:
                continue
            divisor = stabilizer * factorial(unused) * 2**unused
            assert group % divisor == 0
            total += group // divisor
            count += 1
        expected = {3: (10, 24840), 4: (275-185, 77044336-66945024)}
        assert (count, total) == expected[n]
        print("Alice copies in (2,%d,4,2), including positivity" % n, count, total)


def main():
    if not __debug__:
        raise RuntimeError("Please enable assertions.")
    copies = json.loads((DATA / "copies.json").read_text(encoding="ascii"))
    counts = Counter(map(effective, copies))
    assert counts == {(2, 2): 2, (2, 3): 2, (3, 2): 3, (2, 4): 6, (3, 3): 437}
    print("Effective alphabets of the 450 lifts", sorted(counts.items()))
    pairs = [lifted(line) for line in (DATA / "pairs.txt").read_text(encoding="ascii").splitlines()]
    selected = sorted(row for row in pairs if row is not None)
    assert selected == [((3, 4, 3, 4), 4, [1, 2, 2, 4], 1492992),
                        ((3, 4, 4, 4), 4, [1, 2], 995328)]
    for scenario, aut, sizes, total in selected:
        print("Core, stabilizer, duplication orbits and labeled facets", scenario, aut, sizes, total)
    uniform()
    print("PASS mixed lift counts")


if __name__ == "__main__":
    main()
