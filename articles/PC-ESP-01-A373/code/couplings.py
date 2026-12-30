"""Check the printed integer couplings for every deletion at both endpoints."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import re

LABELS = range(3)  # The default label is zero.
PAIRS = tuple(product(LABELS, repeat=2))
GRID = tuple(product((1, 2), repeat=2))
SETTINGS = GRID + ("D",)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_table(tex):
    rows = []
    for line in tex.splitlines():
        words = re.findall(r"(?<!\d)\d{9}(?!\d)", line)
        if len(words) == 5 and line.count("&") >= 4:
            rows.append([dict(zip(PAIRS, map(int, w), strict=True)) for w in words])
    require(len(rows) == 4, "Expected four rows of five nine-digit matrices")
    return rows


def relabel(row, drop):
    """Move the omitted cell (1,1) to drop by flipping both sets of labels as needed."""
    i, j = (1, 1) if drop == "D" else drop

    def flip(a, b):
        return (3 - a if a and i == 2 else a, 3 - b if b and j == 2 else b)

    def permute(table):
        return {flip(*pair): count for pair, count in table.items()}

    omitted = "D" if drop == "D" else (1, 1)
    kept = [s for s in SETTINGS if s != omitted]
    yes = {s if s == "D" else flip(*s): permute(table)
           for s, table in zip(kept, row[1:], strict=True)}
    require(set(yes) == set(SETTINGS) - {drop}, "Incorrect retained settings")
    return permute(row[0]), yes


def check_endpoint(score, mass, grid_row, special_row):
    p = Fraction(3, 4) - 3 * score
    loss = Fraction(1, 2) - 3 * score
    r = Fraction(1, 4) - score
    d, x = 2 - 9 * score, 1 - 5 * score
    require(4 * x - d - 4 * loss == score, "Incorrect score")
    require(2 * loss + d - 3 * x == 3 * loss + 2 * r + d - 4 * x
            == p + 3 * loss - r + d - 4 * x == 1 - 4 * p + 4 * loss == 0,
            "Nonzero supporting row")
    marginal = (1 - 2 * p, p, p)
    cells = 0
    for drop in SETTINGS:
        joint, yes = relabel(special_row if drop == "D" else grid_row, drop)
        require(sum(joint.values()) == mass, f"Wrong mass for deletion {drop}")
        for s, table in yes.items():
            require(all(0 <= table[t] <= joint[t] for t in PAIRS),
                    f"Invalid conditional probabilities at {s} after deleting {drop}")
            for side in range(2):
                if s == "D":
                    target = (d - 2 * x, x, x)
                else:
                    match, other = (p - loss / 2, r) if side == 0 else (loss / 2, p - r)
                    target = [Fraction(1, 2) - match - other, 0, 0]
                    target[s[side]], target[3 - s[side]] = match, other
                for a in LABELS:
                    pairs = [t for t in PAIRS if t[side] == a]
                    on = sum(table[t] for t in pairs)
                    off = sum(joint[t] - table[t] for t in pairs)
                    require(on == mass * target[a] and off == mass * (marginal[a] - target[a]),
                            f"Mismatch at score {score}, deletion {drop}, setting {s}, side {side}, label {a}")
                    cells += 2
    require(cells == 240, "Incomplete coverage")
    return cells


def verify(tex):
    first, second, third, fourth = read_table(tex)
    cells = check_endpoint(Fraction(1, 6), 24, first, second)
    cells += check_endpoint(Fraction(1, 8), 16, third, fourth)
    print(f"Verified 4 printed couplings, 10 deletion models and {cells} retained cells.")


if __name__ == "__main__":
    verify((Path(__file__).resolve().parent.parent / "paper.tex").read_text(encoding="utf-8"))
