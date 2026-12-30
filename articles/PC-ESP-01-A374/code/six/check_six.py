"""Check the optional catalogue digest and test sample facets by direct evaluation."""
import argparse
import hashlib
from itertools import product
from pathlib import Path

from decode_six import parse, decode

DIGEST = "e98f6708474df3f5a0f134413769938e4eeb7ed1dd0ea240ff91d7176d3228a2"


def add_row(basis, row):
    # A modular rank is a lower bound for rational rank.
    p = 1009
    while any(row):
        pivot = next(i for i, x in enumerate(row) if x)
        if pivot not in basis:
            inv = pow(row[pivot], -1, p)
            basis[pivot] = [x*inv % p for x in row]
            return
        c = row[pivot]
        row = [(x-c*y) % p for x,y in zip(row,basis[pivot])]


def check_class(item):
    form = [item["constant"]] + [v for setting in item["increments"] for v in setting]
    if not any(any(v) for v in form):
        raise ArithmeticError("Trivial functional")
    sizes = item["arities"]
    start, blocks = 1, []
    for size in sizes:
        blocks.append([0] + list(range(start, start+size-1)))
        start += size-1
    if start != len(form):
        raise ArithmeticError("Unexpected coefficient shape")
    words, tight = 0, 0
    basis = {}
    for i,j in product(range(3),range(4)):
        alice = [1,i==1,i==2,j==1,j==2,j==3]
        score = [sum(x*y for x,y in zip(alice,v)) for v in form]
        for answers in product(*blocks):
            words += 1
            value = score[0] + sum(score[a] for a in answers if a)
            if value < 0:
                raise ArithmeticError("Negative slack")
            if not value:
                tight += 1
                row = [0]*(6*start)
                for a in (0, *answers):
                    row[6*a:6*a+6] = alice
                add_row(basis,row)
    if len(basis) != 6*start-1 or (words,tight) != (item["words"],item["tight"]):
        raise ArithmeticError("Rank or vertex count failure")
    return words, tight


def samples(f):
    # Record blocks are sorted by the first two bytes (plane number, settings).
    def read(i):
        f.seek(8*i)
        return f.read(8)
    n = f.seek(0,2)//8
    i = 0
    while i < n:
        key = read(i)[:2]
        lo, hi = i+1,n
        while lo < hi:
            j = (lo+hi)//2
            if read(j)[:2] == key:
                lo = j+1
            else:
                hi = j
        for j in sorted({i,(i+lo)//2,lo-1}):
            yield read(j)
        i = lo


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dictionary", type=Path)
    parser.add_argument("stream", type=Path)
    args = parser.parse_args()
    planes = parse(args.dictionary)
    with args.stream.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != DIGEST:
            raise ValueError("Record digest mismatch")
    classes,words,tight = 0,0,0
    with args.stream.open("rb") as f:
        for record in samples(f):
            a,b = check_class(decode(planes,record))
            classes += 1
            words += a
            tight += b
    print("Digest verified. Direct checks on",classes,"sample facets,",words,"words,",tight,"tight.")


if __name__ == "__main__":
    main()
