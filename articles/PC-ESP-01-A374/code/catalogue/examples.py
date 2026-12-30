"""Evaluate sample inequalities by enumerating the actual deterministic words."""
from itertools import product
from math import prod
from read import FILES, blocks, contents, decode, require, summary, inequality


def span_add(basis, row):
    # The proof gives a rational upper bound. Full rank modulo 1009 suffices.
    p = 1009
    row = list(row)
    for j in range(len(row)):
        a = row[j] % p
        if not a:
            continue
        if j not in basis:
            inv = pow(a, -1, p)
            basis[j] = [(b * inv) % p for b in row[j:]]
            return
        for i, value in enumerate(basis[j], j):
            row[i] -= a * value


def evaluate(v, k, theta, rows):
    m = len(theta)
    s = sum(map(len, theta)) - m
    a = [(j, g) for j in range(m) for g in theta[j][1:]]
    coeff = [k, *(-min(rows[0][i], g) for i, g in a),
             -k, *(g for i, g in a)]
    for z in rows[1:]:
        coeff.extend([0, *(min(rows[0][i], g) - min(z[i], g) for i, g in a)])
    basis = {}
    n = tight = 0
    for t in product(*theta):
        bob = [1, *(int(t[i] == g) for i, g in a)]
        for u, j in product((0, 1), range(v)):
            z = rows[j]
            value = sum(max(x-b, 0) for x, b in zip(z, t)) + u*(sum(t) - k)
            alice = [1, u, *(int(j == i) for i in range(1, v))]
            word = [x*y for x in alice for y in bob]
            require(value == sum(x*y for x, y in zip(word, coeff)) >= 0, "Coefficient error")
            if value == 0:
                tight += 1
                span_add(basis, word)
            n += 1
    direct = 0
    for z in rows:
        direct += prod(sum(t <= x for t in ts) for x, ts in zip(z, theta))
        direct += prod(sum(t >= x for t in ts) for x, ts in zip(z, theta))
    require(n == 2*v*prod(map(len, theta)), "Word count")
    require(direct == tight, "Tight count")
    require(len(basis) == (v+1)*(s+1)-1, "Tight rank")
    return n, tight


def main():
    expected = set(summary())
    for v, i, target_counts in [(7, 988, (560, 110)), (8, 81, (432, 98))]:
        record = inequality(v, i)
        k, theta, z = record["level"], record["thresholds"], record["rows"]
        require(evaluate(v, k, theta, z) == target_counts, "Worked example")
        if v == 8:
            require(z == [[0, 0, 3], [0, 0, 3], [0, 1, 2], [0, 2, 1], [1, 1, 1],
                          [1, 2, 0], [2, 0, 1], [2, 1, 0]], "Eight-label example")
    print("PASS worked examples at indices 988 and 81")
    tested = set()
    size = words = tight = 0
    for rec in FILES:
        v = rec["labels"]
        data = contents(rec)
        first = {}
        last = {}
        index = 1
        for k, theta, s, n, width, pos in blocks(data, v):
            key = v, "-".join(str(len(t)) for t in theta)
            first.setdefault(key, index)
            last[key] = index + n - 1
            index += n
        require(index == rec["count"]+1, "Shard length")
        for key in first:
            tested.add(key)
            for idx in sorted({first[key], last[key]}):
                k, theta, rows = decode(data, v, idx)
                n, t = evaluate(v, k, theta, rows)
                size += 1
                words += n
                tight += t
    require(tested == expected, "Sample coverage")
    print(f"PASS {len(tested)} profiles, {size} examples, {words} words, {tight} tight")


if __name__ == "__main__":
    main()
