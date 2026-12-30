"""Exact checks using tight deterministic responses, with no numerical libraries.

The optional --regenerate scan reconstructs every binary threshold plane
and all label multisets. The mixed census is checked as a table of counts.
Only its Alice-copy subcatalogue and the supplied individual mixed witnesses
are reconstructed here.
"""

from argparse import ArgumentParser
from collections import Counter, defaultdict
import csv
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from math import factorial, gcd, isqrt, prod
from pathlib import Path


DATA = Path(__file__).resolve().parent / "data"


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8-sig"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rank(rows):
    """Rational rank by sparse integer elimination with gcd cancellation."""
    pivots = {}
    for row in rows:
        row = {i: v for i, v in row.items() if v}
        while row:
            j = min(row)
            other = pivots.get(j)
            if other is None:
                pivots[j] = row
                break
            d = gcd(row[j], other[j])
            a, b = other[j] // d, row[j] // d
            if a != 1:
                row = {i: a * value for i, value in row.items()}
            for i, v in other.items():
                value = row.get(i, 0) - b * v
                if value:
                    row[i] = value
                else:
                    row.pop(i, None)
    return len(pivots)


def feature(p, q, x):
    i, j = divmod(x, q)
    return (0,) + ((i,) if i else ()) + ((p - 1 + j,) if j else ())


def evaluate(p, q, sizes, coefficients):
    """From Bob-major additive blocks to per-cell base and increments."""
    D = p + q - 1
    H = D * (1 + sum(k - 1 for k in sizes))
    require(len(coefficients) == H and all(type(x) is int for x in coefficients)
            and gcd(*coefficients) == 1, "Bad primitive coefficients")
    data = []
    for x in range(p * q):
        phi = feature(p, q, x)
        blocks = iter(sum(coefficients[t + a] for a in phi) for t in range(0, H, D))
        base = next(blocks)
        parts = tuple((0,) + tuple(next(blocks) for _ in range(k - 1)) for k in sizes)
        data.append((base, parts))
    return data


def table(p, q, data):
    """Independently compute every minimum, all losses and the tight rank."""
    sizes = tuple(map(len, data[0][1]))
    require(len(data) == p * q and min(sizes) >= 2, "Inconsistent shape")
    D = p + q - 1
    S = sum(k - 1 for k in sizes)
    offsets = iter(range(1, 1 + S))
    blocks = [(None,) + tuple(next(offsets) for _ in range(k - 1)) for k in sizes]
    z = []
    loss = [[[0] * (p*q) for _ in range(k)] for k in sizes]
    masks = [[0] * k for k in sizes]
    rows = []
    tight = 0
    for x, (base, parts) in enumerate(data):
        minimum = tuple(map(min, parts))
        z.append(base + sum(minimum))
        require(z[-1] >= 0, "Negative deterministic score")
        choices = []
        for y, vals in enumerate(parts):
            allowed = []
            for a, val in enumerate(vals):
                loss[y][a][x] = val - minimum[y]
                if z[-1] == 0 and val == minimum[y]:
                    masks[y][a] |= 1 << x
                    allowed.append(blocks[y][a])
            choices.append(allowed)
        if z[-1] == 0:
            tight += prod(map(len, choices))
            # The tight rows over this cell form a Cartesian product.
            # A base word and all its one-setting changes span those rows.
            b = [answers[0] for answers in choices]
            phi = feature(p, q, x)

            def emit():
                rows.append({t * D + i: 1 for t in [0] + b if t is not None for i in phi})

            emit()
            for y, answers in enumerate(choices):
                for ans in answers[1:]:
                    b[y] = ans
                    emit()
                b[y] = answers[0]
    require(rank(rows) == D * (S + 1) - 1, "Tight span has wrong dimension")
    require(all(min(m) > 0 and len(set(m)) == len(m) for m in masks), "Inactive or copied response")
    distinct = (len(set(tuple(data[i*q:(i+1)*q]) for i in range(p))) == p
                and len(set(tuple(data[j::q]) for j in range(q))) == q)
    return z, loss, tuple(map(tuple, masks)), tight, distinct


@lru_cache(None)
def actions(p, q):
    """All row and column symmetries, including exchange for square grids."""
    out = []
    for a, b in product(permutations(range(p)), permutations(range(q))):
        out.append(tuple(i*q+j for i in a for j in b))
        if p == q:
            out.append(tuple(j*q+i for i in a for j in b))
    return out


@lru_cache(None)
def images(p, q, mask):
    cells = [i for i in range(p*q) if (mask >> i) & 1]
    return tuple(sum(1 << perm[i] for i in cells) for perm in actions(p, q))


def orbit(p, q, masks):
    """Facet equivalence by the zero set alone. No height coordinates used."""
    families = []
    for m in masks:
        transformed = zip(*(images(p, q, mask) for mask in m))
        families.append(tuple(tuple(sorted(f)) for f in transformed))
    forms = [tuple(sorted(f)) for f in zip(*families)]
    key = min(forms)
    aut = forms.count(key) * prod(factorial(k) for k in Counter(key).values())
    return key, aut


def threshold(data, v, record):
    """Recover the threshold parameters from the deterministic score."""
    k = data[0][0]
    T = tuple(tuple(b-a for a, b in zip(lo, hi))
              for lo, hi in zip(data[0][1], data[v][1]))
    require(all(t[0] == 0 and all(x < y for x, y in zip(t, t[1:])) for t in T),
            "Thresholds are not increasing")
    Z = tuple(tuple(-row[-1] for row in a) for _, a in data[:v])
    for j, z in enumerate(Z):
        require(sum(z) == k and all(0 <= x <= t[-1] for x, t in zip(z, T)),
                "Invalid threshold level")
        require(sum(x not in t for x, t in zip(z, T)) <= 1, "Two strict gaps")
        for u in (0, 1):
            expected = tuple(tuple(max(0, x-a) - x + u*a for a in t)
                             for x, t in zip(z, T))
            require(data[j + u*v] == (k * (1-u), expected), "Threshold evaluation")
    buf = [len(T), k]
    for t in T:
        buf.extend([len(t)-1, *t[1:]])
    buf.append(v)
    for z in Z:
        buf.extend(z)
    require(buf == record["threshold_key"], "Threshold key disagrees with coefficients")
    return k, T, Z


def small_cases():
    binary, cores = [], []
    for p, path, amount, vertices, zeros in [
        (2, "coefficients.json", 768, 418640, 69008),
        (3, "facets.json", 114, 55062, 8611),
    ]:
        known = set()
        profile, genuine, holes = Counter(), Counter(), Counter()
        count, tight = 0, 0
        for i, f in enumerate(load(path), 1):
            q = f["v"] if p == 2 else 3
            sizes = f["arity"]
            width = 1 + sum(k-1 for k in sizes)
            H = (p + q - 1) * width
            if p == 2:
                # The binary file uses Alice-major order, the others Bob-major.
                source = f["coeff"]
                blocks = [a for b in range(width) for a in source[b::width]]
            else:
                blocks = f["coefficients"]
            data = evaluate(p, q, sizes, blocks)
            z, loss, masks, n, distinct = table(p, q, data)
            key, aut = orbit(p, q, masks)
            require((q, key) not in known, "Repeated physical orbit")
            known.add((q, key))
            words = p*q*prod(sizes)
            count += words
            tight += n
            holes[sum(x > 0 for x in z)] += 1
            profile[q, len(sizes)] += 1
            if distinct:
                genuine[q] += 1
                if q <= 4:
                    cores.append((p, q, data))
            if p == 2:
                require((words, n, H-1, distinct) ==
                        (f["words"], f["tight_words"], f["tight_rank"], f["genuine"]),
                        "Binary metadata")
                binary.append(threshold(data, q, f))
            else:
                require((i, z, loss, H-1, n, aut) ==
                        (f["id"], f["z"], f["r"], f["dimension"], f["tight"], f["aut"]),
                        "Ternary metadata")
        require((len(known), count, tight) == (amount, vertices, zeros),
                "Incorrect size or vertex totals")
        if p == 2:
            require([[profile[q, m] for m in range(2, q+1)] for q in range(2, 7)] ==
                    [[1], [1, 1], [2, 2, 3], [2, 5, 14, 14], [3, 15, 128, 341, 236]],
                    "Binary size profile")
            require(genuine == Counter({2: 1, 3: 1, 4: 4, 5: 24, 6: 623})
                    and holes == Counter({0: 768}), "Binary distinctness or holes")
        else:
            require([profile[3, m] for m in range(2, 6)] == [2, 29, 55, 28]
                    and genuine[3] == 111 and holes == Counter({0: 113, 1: 1}),
                    "Ternary profile")
        print(f"PASS {path} with {len(known)} orbits, {count} words, {tight} tight")
    return binary, cores


def intrinsic(masks):
    """Recover local dimensions on a 3 by 4 grid without choosing a Gale basis.

    Unknowns are one height per tight cell and six affine parameters per
    answer. At contacts the affine value equals the cell height. The affine
    freedom common to all answers has dimension six and is subtracted.
    """
    T = 0
    for m in masks:
        for a in m:
            T |= a
    cells = [x for x in range(12) if (T >> x) & 1]
    sizes = []
    for m in masks:
        rows = []
        for a, mask in enumerate(m):
            for x in cells:
                if (mask >> x) & 1:
                    row = {12 + a*6 + i: 1 for i in feature(3, 4, x)}
                    row[x] = -1
                    rows.append(row)
        sizes.append(len(cells) + 6*(len(m)-1) - rank(rows))
    return 12 - len(cells), tuple(sizes)


def signature(masks, distinct):
    h, dims = intrinsic(masks)
    return len(masks), h, tuple(sorted(dims)), tuple(sorted(map(len, masks))), int(distinct)


def expansions(n, m):
    """Order-preserving surjections from n labels to m labels."""
    for cuts in combinations(range(1, n), m-1):
        yield tuple(sum(i >= c for c in cuts) for i in range(n))


def copy_record(lifted, z, masks, tight, aut):
    """Integral affine expansion in Bob-major blocks, anchored at (0,0)."""
    coefficients = []
    for vals in zip(*([base] + [x for row in parts for x in row[1:]]
                      for base, parts in lifted)):
        coefficients.extend([vals[0]] + [vals[x] - vals[0] for x in (4, 8, 1, 2, 3)])
    arity = list(map(len, masks))
    require(evaluate(3, 4, arity, coefficients) == lifted, "Copy decoding")
    return dict(arity=arity, coefficients=coefficients,
                holes=[i for i, x in enumerate(z) if x],
                dimensions=list(intrinsic(masks)[1]), tight=tight, aut=aut)


def mixed_copies(cores, write_to):
    """All Alice-copy lifts, allowing either assignment of the two settings."""
    known = {}
    records = {}
    for p, q, data in cores:
        for flip in (False, True):
            v, w = ((4, 3) if flip else (3, 4))
            for rows, cols in product(expansions(v, p), expansions(w, q)):
                lifted = [data[rows[j]*q + cols[i] if flip else rows[i]*q + cols[j]]
                          for i in range(3) for j in range(4)]
                z, _, masks, tight, distinct = table(3, 4, lifted)
                require(not distinct, "Expected a copy")
                key, aut = orbit(3, 4, masks)
                if key not in known:
                    known[key] = signature(masks, False)
                    records[key] = copy_record(lifted, z, masks, tight, aut)
    require(len(records) == 450, "Mixed copy class count")
    keys = sorted(known, key=lambda k: (known[k], k))
    catalogue = [dict(id=i, **records[key]) for i, key in enumerate(keys, 1)]
    if (DATA / "copies.json").is_file():
        require(load("copies.json") == catalogue, "Mixed copy coefficients")
    if write_to is not None:
        with write_to.open("x", encoding="ascii", newline="\n") as stream:
            json.dump(catalogue, stream, separators=(",", ":"))
            stream.write("\n")
    return Counter(known.values())


def census():
    """Consistency checks on the mixed histogram, without extrapolating completeness."""
    path = DATA / "arity-dimension-census.csv"
    rows = {}
    totals = Counter()
    with path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            m, h = int(row["active_settings"]), int(row["holes"])
            dims = tuple(map(int, row["local_dimension_multiset"]))
            arities = tuple(map(int, row["sorted_Bob_arities"].split()))
            distinct, count = int(row["Alice_distinct"]), int(row["classes"])
            require(2 <= m <= 7 and 0 <= h <= 5 and len(dims) == len(arities) == m
                    and sum(dims) <= 7-h and min(dims) > 0 and min(arities) >= 2
                    and dims == tuple(sorted(dims)) and arities == tuple(sorted(arities))
                    and count > 0 and distinct in (0, 1), "Bad census row")
            key = m, h, dims, arities, distinct
            require(key not in rows, "Duplicate census row")
            rows[key] = count
            totals[m] += count
    require(len(rows) == 1074 and sum(totals.values()) == 150177535 and
            [totals[m] for m in range(2, 8)] ==
            [5, 70239, 5977583, 46359708, 72439191, 25330809], "Bad census totals")
    print("PASS mixed census arithmetic only (1074 rows)")
    return rows


def mixed_examples(rows):
    examples = []
    for name, pair in [("example0.json", (147456, 2704)), ("example_last.json", (1536, 162))]:
        f = load(name)
        blocks = list(f["coefficient_base"])
        for family in f["coefficient_increment_by_Bob_setting_and_nonzero_output"]:
            for a in family:
                blocks.extend(a)
        examples.append((f, f["Bob_arities"], blocks, f["slack_tables"], pair))
    for f in load("sharp-witnesses.json").values():
        examples.append((f, f["arities"], f["primitive_coefficients"],
                         f["tables"], (f["words"], f["tight_words"])))
    keys = set()
    for f, sizes, blocks, expected, counts in examples:
        data = evaluate(3, 4, sizes, blocks)
        z, loss, masks, tight, distinct = table(3, 4, data)
        require(not any(z) and expected == loss and distinct
                and (12*prod(sizes), tight) == counts
                and len(blocks) == f["homogeneous_dimension"] == f["tight_rank"] + 1,
                "Mixed witness")
        require(signature(masks, True) in rows, "Missing profile")
        keys.add(orbit(3, 4, masks)[0])
    require(len(keys) == 4, "Four distinct witnesses expected")
    print("PASS four mixed witnesses including arity 9 and total arity 28")


def partitions(s, lower=1):
    if s == 0:
        yield ()
    for first in range(lower, s + 1):
        for tail in partitions(s - first, first):
            yield (first,) + tail


def reflection(T):
    return tuple(tuple(t[-1] - x for x in reversed(t)) for t in T)


def plane_key(k, T):
    return k, tuple(sorted(T, key=lambda t: (len(t), t)))


def complete_rank(labels):
    # All one-hot indicators, including references. Their span on each set
    # of rows equals that of the intercept and all nonreference indicators.
    return rank({(i, a): 1 for i, a in enumerate(z)} for z in labels)


def planes():
    """Bounded threshold scan using exact generating polynomials.

    A reflected plane has primitive level W-k. The transformation on
    thresholds and level is an integral involution, preserving primitivity.
    Therefore k and W-k both satisfy the binary determinant bound H.
    Every threshold (including zero) must occur in the complete rows. If
    one were absent, the corresponding indicator would give an additional
    vanishing affine functional independent of the positive plane normal.
    In particular every individual maximum is at most k and W-k.
    """
    for s in range(2, 7):
        H = isqrt((s+1) ** (s+1)) // (2 ** s)
        choices = {}
        for r in range(1, s):
            if r > H:
                continue
            terms = []
            for a in range(r, H + 1):
                for inner in combinations(range(1, a), r-1):
                    t = (0,) + inner + (a,)
                    terms.append((t, sum(1 << (7*x) for x in t)))
            choices[r] = terms

        def scan(rs, T, W, poly, lower=0):
            if rs:
                terms = choices.get(rs[0], ())
                for index in range(lower, len(terms)):
                    t, code = terms[index]
                    if W + t[-1] + sum(rs[1:]) > 2*H:
                        break
                    same = len(rs) > 1 and rs[1] == rs[0]
                    yield from scan(rs[1:], T + (t,), W + t[-1], poly*code,
                                    index if same else 0)
                return
            # The coefficient of X^k in the product counts all complete
            # rows at level k. Digits in base 128 cannot carry (at most 64).
            for k in range(max(W-H, max(t[-1] for t in T)), W//2 + 1):
                if ((poly >> (7*k)) & 127) < s:
                    continue
                if gcd(k, *(x for t in T for x in t)) != 1:
                    continue
                key = plane_key(k, T)
                if k*2 == W and key > plane_key(k, reflection(T)):
                    continue
                C = [z for z in product(*T) if sum(z) == k]
                if not all(len(set(col)) == len(t) for t, col in zip(T, zip(*C))):
                    continue
                if complete_rank(C) == s:
                    yield key

        for rs in partitions(s):
            if len(rs) > 1:
                yield from scan(rs, (), 0, 1)


def labels(k, T):
    """All complete and one-gap labels at a fixed level."""
    complete = [z for z in product(*T) if sum(z) == k]
    gaps = []
    for i, t in enumerate(T):
        for z in product(*(T[:i] + T[i+1:])):
            value = k - sum(z)
            if 0 < value < t[-1] and value not in t:
                gaps.append(z[:i] + (value,) + z[i:])
    return complete, gaps


def expand(k, T, Z):
    """Forward orbit expansion into a single selected plane orientation."""
    W = sum(t[-1] for t in T)
    R = reflection(T)
    key = min(plane_key(k, T), plane_key(W-k, R))
    reflected = tuple(tuple(t[-1]-x for t, x in zip(T, z)) for z in Z)
    for level, ts, zs in ((k, T, Z), (W-k, R, reflected)):
        if level != key[0]:
            continue
        for perm in permutations(range(len(T))):
            if tuple(ts[i] for i in perm) == key[1]:
                yield key, tuple(sorted(tuple(z[i] for i in perm) for z in zs))


def regenerate(binary):
    """Check coverage by literal set comparison, including multiplicities."""
    remaining = defaultdict(set)
    for k, T, Z in binary:
        for key, label in expand(k, T, Z):
            remaining[key].add(label)
    recovered = list(planes())
    require(len(recovered) == len(set(recovered)) == 153
            and set(recovered) == set(remaining), "Plane scan differs")
    print("PASS 153 independently reconstructed threshold planes")
    total = 0
    for key in recovered:
        k, T = key
        s = sum(len(t)-1 for t in T)
        C, gaps = labels(k, T)
        for n in range(s, min(6, len(C)) + 1):
            for chosen in combinations(C, n):
                if complete_rank(chosen) != s:
                    continue
                for extra in range(7-n):
                    for added in combinations_with_replacement(chosen + tuple(gaps), extra):
                        value = tuple(sorted(chosen + added))
                        require(value in remaining[key], "Missing or repeated multiset")
                        remaining[key].remove(value)
                        total += 1
        require(not remaining[key], "Catalogue contains extra multisets")
    print(f"PASS {total} label multisets in the selected plane orientations")


def main():
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("--regenerate", action="store_true",
                    help="also reconstruct all binary threshold classes")
    ap.add_argument("--write-copies", type=Path, metavar="FILE",
                    help="write the 450 mixed Alice-copy records to a new JSON file")
    args = ap.parse_args()
    binary, cores = small_cases()
    rows = census()
    mixed_examples(rows)
    copies = mixed_copies(cores, args.write_copies)
    require(sum(copies.values()) == 450 and copies ==
            {k: v for k, v in rows.items() if k[-1] == 0}, "Alice-copy census")
    print("PASS 450 reconstructed mixed Alice-copy classes across", len(copies), "profiles")
    if args.regenerate:
        regenerate(binary)


if __name__ == "__main__":
    main()
