"""Check the extra price inequality for the possible negative representative."""
import json
from fractions import Fraction
from pathlib import Path

def check(value):
    if not value:
        raise ArithmeticError("price or interval check failed")

D = 1009008000
data = json.loads(Path(__file__).with_name("177-joint.json").read_text(encoding="utf-8"))
check(len(data) == 2)
for parity, row in enumerate(data):
    left = 1000
    ratios = []
    for right, p, cutoff in row["cs"]:
        check(0 < left < right <= D//2 and cutoff >= 1024)
        check(p*D >= 8000*right)
        ratios.append(Fraction(p*D, 1000*right))
        left = right
    check(1000*left >= 28*D)
    print("parity", parity, "cells", len(ratios), "minimum price / right endpoint", min(ratios))
check(8*9 >= 64)
check(Fraction(3,100) > Fraction(8*1000,D))
check(Fraction(1,5) > Fraction(8*1000,D))
print("Signed-row check passed.")
