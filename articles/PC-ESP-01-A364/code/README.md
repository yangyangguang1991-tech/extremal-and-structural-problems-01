# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Under the stated integral-ratio condition, a predecessor is forced up to one in 392. Both successors are forced up to one in 512, or one in 392 for odd representatives.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 176-check.cjs
    node 176-frequencies.cjs
    python -B adjacent.py

- Inputs for 176-check.cjs include [176-fifteen.json](176-fifteen.json).
- [176-check.cjs](176-check.cjs) must match [176-check.json](176-check.json) as parsed JSON.
- [176-frequencies.cjs](176-frequencies.cjs) must match [176-frequencies.json](176-frequencies.json) as parsed JSON.
- [adjacent.py](adjacent.py) has a [captured transcript](adjacent.py.stdout.txt).

The choice of signs in positive normalization matters. The example at thirteen only distinguishes the tests.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
