# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The tail-sum criterion covers every rank through 1475 when the largest probability is at least 25/26. It also yields stability for the two positive matrices and a classification at equality.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 206-check.cjs
    node 211-check.cjs
    python -B 212-check.py
    python -B trace-bounds.py
    python -B 212-digits.py
    node 212-check.cjs
    node rank1475.cjs
    python -B rank1475.py

- [206-check.cjs](206-check.cjs) must match [206-check.json](206-check.json) as parsed JSON.
- Inputs for 211-check.cjs include [206-check.cjs](206-check.cjs).
- [211-check.cjs](211-check.cjs) must match [211-check.json](211-check.json) as parsed JSON.
- [212-check.py](212-check.py) must match [212-bounds.json](212-bounds.json) as parsed JSON.
- [trace-bounds.py](trace-bounds.py) has a [captured transcript](trace-bounds.py.stdout.txt).
- [212-digits.py](212-digits.py) must match [212-digits.json](212-digits.json) as parsed JSON.
- Inputs for 212-check.cjs include [206-check.cjs](206-check.cjs).
- [212-check.cjs](212-check.cjs) must match [212-check.json](212-check.json) as parsed JSON.
- [rank1475.cjs](rank1475.cjs) has a [captured transcript](rank1475.cjs.stdout.txt).
- The rank 1475 digit recursion reads the [Walsh output](rank1475.cjs.stdout.txt) and uses the included 212-digits.py module.
- [rank1475.py](rank1475.py) has a [captured transcript](rank1475.py.stdout.txt).

This gives a sufficient condition. It imposes no universal ceiling on the rank where optimality may hold.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
