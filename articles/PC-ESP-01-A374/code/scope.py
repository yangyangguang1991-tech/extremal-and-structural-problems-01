"""Reconcile the disjoint parts of each fixed-alphabet catalogue."""
import csv
from collections import Counter
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
YQ = {
    3: (1,),
    4: (0, 3),
    5: (0, 1, 14),
    6: (0, 1, 8, 236),
    7: (0, 0, 7, 317, 15925),
}


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def binary():
    totals = Counter()
    widths = Counter()
    by_m = Counter()
    records = json.loads((ROOT/'data/coefficients.json').read_text('utf8'))
    for x in records:
        profile = tuple(x['arity'])
        v = x['v']
        raw = x['threshold_key']
        m, level = raw[:2]
        offset = 2
        theta = []
        for arity in profile:
            count = raw[offset]
            check(count + 1 == arity, 'Arity')
            theta.append([0] + raw[offset+1:offset+1+count])
            offset += count+1
        check(raw[offset] == v and m == len(profile), 'Array length')
        rows = [tuple(raw[j:j+m]) for j in range(offset+1, len(raw), m)]
        check(len(rows) == v and all(sum(z) == level for z in rows), 'Label vectors')
        dup = len(set(rows)) < v
        check(dup != x['genuine'], 'Multiplicity')
        gap = any(a not in t for z in rows for a, t in zip(z, theta))
        key = v, profile
        for metric, value in [('classes', 1), ('copies', dup), ('gaps', gap), ('both', dup and gap)]:
            totals[key, metric] += int(value)
    with (ROOT/'catalogue/profiles.csv').open(encoding='ascii', newline='') as stream:
        for row in csv.DictReader(stream):
            key = int(row['labels']), tuple(map(int, row['arities'].split('-')))
            for metric in ['classes', 'copies', 'gaps', 'both']:
                field = metric if metric == 'classes' else 'with_' + metric
                totals[key, metric] = int(row[field])
    parts = Counter()
    for v, dims in {key for key, metric in totals}:
        m = len(dims)
        a, c, g, h = [totals[(v, dims), j] for j in ['classes', 'copies', 'gaps', 'both']]
        check(0 <= h <= min(c, g) and a - c - g + h >= 0, 'Inclusion and exclusion')
        parts[v, 'copies'] += c
        if max(dims) > 2:
            parts[v, 'mixed'] += a - c
        else:
            parts[v, 'gaps'] += g - h
            parts[v, 'complete'] += a - c - g + h
            by_m[v, m] += a - c - g + h
        widths[v, 'm'] = max(widths[v, 'm'], m)
        widths[v, 'max'] = max(widths[v, 'max'], *dims)
        widths[v, 'sum'] = max(widths[v, 'sum'], sum(dims))
    rows = []
    for v in range(2, 9):
        counts = [parts[v, k] for k in ['complete', 'gaps', 'mixed', 'copies']]
        if v in YQ:
            check(tuple(by_m[v, m] for m in range(3, v+1)) == YQ[v], 'Yang and Qian, Table 2')
        rows.append((v, *counts, sum(counts)))
        check((widths[v, 'm'], widths[v, 'max'], widths[v, 'sum']) ==
              (v, [2, 2, 3, 3, 4, 5, 5][v-2], 2*v), 'Binary bounds')
        check(by_m[v, 2] == (v == 2), 'Two-setting distinct classes')
        check(totals[(v, (2, 2)), 'classes'] == v//2, 'CHSH multiplicities')
    return rows


def ternary():
    records = json.loads((ROOT/'data/facets.json').read_text('utf8'))
    cross = json.loads((ROOT/'data/crosswalk.json').read_text('utf8'))
    check(len(records) == 114 and len({x['titov_index'] for x in records}) == 114, 'Atlas')
    by_m = Counter(len(x['arity']) for x in records)
    check(by_m == {2: 2, 3: 29, 4: 55, 5: 28}, 'Ternary settings')
    binary_ids = {(x['id'], x['titov_index']) for x in records if max(x['arity']) == 2}
    check(binary_ids == {(i, j) for a, i, j in cross['zg']} and len(binary_ids) == 9, 'Binary subset')
    check([row[0] for row in cross['zg']] == list(range(2, 11)), 'Table 2')
    check(sum(any(x['z']) for x in records) == 1, 'Exceptional projection')
    check(max(max(x['arity']) for x in records) == 4 and
          max(sum(x['arity']) for x in records) == 14, 'Ternary bounds')
    def size(f, axis):
        arrays = [f['z']] + [a for setting in f['r'] for a in setting]
        return len({tuple(a[3*i+k if axis == 0 else 3*k+i] for a in arrays
                          for k in range(3)) for i in range(3)})
    sizes = Counter(tuple(sorted(size(f, axis) for axis in range(2))) for f in records)
    check(sizes == {(2, 2): 1, (2, 3): 2, (3, 3): 111}, 'Ternary copies')
    return len(records), sizes[3, 3], len(records)-sizes[3, 3]


def mixed():
    totals, copies = Counter(), Counter()
    max_arity = max_sum = n = 0
    with (ROOT/'data/arity-dimension-census.csv').open(encoding='ascii', newline='') as stream:
        for row in csv.DictReader(stream):
            n += 1
            m = int(row['active_settings'])
            h = int(row['holes'])
            d = list(map(int, row['local_dimension_multiset']))
            b = list(map(int, row['sorted_Bob_arities'].split()))
            count = int(row['classes'])
            check(m == len(d) == len(b) and m >= 2 and m <= sum(d) <= 7-h, 'Dimension budget')
            check(2 <= min(b) and all(q <= 4+i for q, i in zip(sorted(b), sorted(d))), 'Cell bound')
            max_arity = max(max_arity, *b)
            max_sum = max(max_sum, sum(b))
            totals[m] += count
            if row['Alice_distinct'] == '0':
                copies[m] += count
    check((n, max(totals), max_arity, max_sum) == (1074, 7, 9, 28), 'Mixed bounds')
    check(totals == {2: 5, 3: 70239, 4: 5977583, 5: 46359708, 6: 72439191, 7: 25330809},
          'Mixed counts')
    check(copies == {2: 3, 3: 101, 4: 244, 5: 102}, 'Repeated labels')
    n = sum(totals.values())
    check(n == 150177535, 'Mixed total')
    return n, n-sum(copies.values()), sum(copies.values())


def main():
    rows = binary()
    all_nine = [(2, v, n, n-c, c) for v, complete, gaps, mixed_count, c, n in rows]
    all_nine.extend([(3, 3, *ternary()), (3, 4, *mixed())])
    paper = (ROOT.parent/'paper.tex').read_text(encoding='utf8')
    def check_row(line, title):
        check(line in paper, title + ' ' + line)
    for p, q, n, distinct, c in all_nine:
        if q == 4 and p == 3:
            check_row(r'\(150\,177\,535\) classes', 'Mixed statement')
        else:
            line = rf'\(({p},{q})\) & {n:,} & {distinct:,} & {c:,} &'
            check_row(line, 'Opening table')
    for row in rows:
        check_row(" & ".join(f"{x:,}" for x in row) + r"\\", 'Overlap table')
    print("PASS nine fixed alphabets and the binary circuit overlap")


if __name__ == '__main__':
    main()
