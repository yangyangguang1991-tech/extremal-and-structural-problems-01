"""Check the odd-rank coefficient independently on the included table."""
from fractions import Fraction
import json
from pathlib import Path

def verify():
    source = json.loads(Path(__file__).with_name("199-check.json").read_bytes())
    examined = 0
    odd = 0
    for row in source["values"]:
        r = row["rank"]
        s = 2 * (r // 2)
        b = Fraction(row["overlap"])
        m = Fraction(row["pauli"])
        c = Fraction(r * (s-2), s * (r-2))
        if not 0 <= b <= c*m <= m <= 1:
            raise ValueError(row)
        if r % 2:
            odd += 1
            if 1-c != Fraction(2, (r-1)*(r-2)):
                raise ValueError("parity formula")
        examined += 1
    if examined != source["tests"] or odd != 12 or examined != 30:
        raise ValueError("sample coverage")
    print(json.dumps({"records":examined,"odd_rank_records":odd},sort_keys=True))

if __name__ == "__main__":
    verify()
