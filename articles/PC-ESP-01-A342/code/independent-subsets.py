"""Extract subset multiplicities by integer evaluation in a cyclic ring."""
import json, math, collections
from pathlib import Path

def multiplicities(q, values):
    radix = 1 << 24
    modulus = radix**q - 1
    a = 1
    for u in values:
        a = (a * (1 + radix**u)) % modulus
    # Each coefficient is at most 2**20. No carries or wrap ambiguity.
    packed = a.to_bytes(q*3, "little")
    counts = [int.from_bytes(packed[3*j:3*j+3],"little") for j in range(q)]
    assert sum(counts) == 2**len(values)
    return counts

data = (Path(__file__).parent/"171-cycles.jsonl").read_text("utf-8-sig")
by_size = collections.Counter()
periods = set()
checks = 0
for raw in data.splitlines():
    row = json.loads(raw)
    q = row["q"]
    for x in row["hits"]:
        assert len(x) in (19,20) and len(x) == len(set(x))
        assert all(0 < 2*u < q and math.gcd(q,u)==1 for u in x)
        v = [pow(u,-1,q) for u in x]
        assert 1 not in multiplicities(q,x)
        y = multiplicities(q,v)
        assert 1 not in y
        assert all((2*j-sum(v))%q for j,c in enumerate(y) if c==2)
        by_size[len(x)] += 1
        periods.add(q)
        checks += 2*q
assert by_size == {19:4003,20:883} and len(periods)==17 and max(periods)==391
print("sizes", sorted(by_size.items()), "moduli", sorted(periods), "residues", checks)
