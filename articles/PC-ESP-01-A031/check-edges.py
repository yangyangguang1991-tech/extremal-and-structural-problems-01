"""Check every signed boundary entry printed in the two manuscript sources."""
from collections import Counter
from math import comb
from pathlib import Path
import re

def bit(row, i, j, periodic):
    # Direct binomial expansion of i adjacent-sum steps, modulo two.
    total = 0
    for t in range(i+1):
        k = (j+t) % len(row) if periodic else j+t
        if k < len(row):
            total += int(row[k])*comb(i, t)
    return total % 2

def table(delta):
    word, a, b = (("010000100110", (1,1,-2), (0,-1,1)),
                  ("000101000101", (-2,1,1), (0,2,-2)))[delta]
    values = []
    grouped = Counter()
    for z in range(-4, 0):
        for j in range(4):
            if z+j+delta < 0:
                continue
            old = bit(word, z+12, j, True)
            new = (old+bit("0011", z+12, j, False)) % 2
            if new == old:
                continue
            r = (j-z) % 3
            num = (-1 if z % 2 else 1)*(a[r]*j+b[r]-z*a[(r-1) % 3])
            if num % 3:
                raise ArithmeticError((z,j,num))
            values.append((z,j,new-old,num//3))
            grouped[num//3] += new-old
    if any(grouped.values()):
        raise ArithmeticError(grouped)
    return values

def main():
    here = Path(__file__).resolve().parent
    expected = [table(0), table(1)]
    for file in ("paper.md","paper.tex"):
        raw = (here/file).read_text(encoding="utf-8-sig")
        if "corrected bit minus the uncorrected bit" not in raw:
            raise ValueError("Missing sign convention in "+file)
        rows = raw.split("The tuples below give",1)[1].split(r"\end{aligned}",1)[0]
        left, right = rows.split(r"\delta=1:",1)
        data = [[tuple(map(int,x)) for x in re.findall(
            r"\((-?\d+),(-?\d+),(-?\d+),(-?\d+)\)",part)]
                for part in (left,right)]
        if data != expected:
            raise ValueError((file, data, expected))
    for d, rows in enumerate(expected):
        print("Offset",d,rows)
    print("The two tables agree in both sources. All signed group totals vanish.")

if __name__ == "__main__":
    main()
