# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Four off-diagonal counts give a bound with coefficient 3.20943. The two underlying trace inequalities are sharp.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 206-check.cjs
    node 211-check.cjs
    python -B 212-check.py
    python -B trace-bounds.py

- [206-check.cjs](206-check.cjs) must match [206-check.json](206-check.json) as parsed JSON.
- Inputs for 211-check.cjs include [206-check.cjs](206-check.cjs).
- [211-check.cjs](211-check.cjs) must match [211-check.json](211-check.json) as parsed JSON.
- [212-check.py](212-check.py) must match [212-bounds.json](212-bounds.json) as parsed JSON.
- [trace-bounds.py](trace-bounds.py) has a [captured transcript](trace-bounds.py.stdout.txt).

The reference is the actual diagonal. The coefficient of the purity bound is an upper bound only.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
