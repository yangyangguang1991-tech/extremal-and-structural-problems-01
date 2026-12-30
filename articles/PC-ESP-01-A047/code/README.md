# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

For tail to leading amplitude ratio t at most 1/5 in Euclidean norm, the rank condition (r + 2/7)t^4 at most 1/4 suffices for optimality.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 206-check.cjs
    node 207-check.cjs
    python -B 207-independent.py
    python -B rank-constant.py

- [206-check.cjs](206-check.cjs) must match [206-check.json](206-check.json) as parsed JSON.
- Inputs for 207-check.cjs include [206-check.cjs](206-check.cjs).
- [207-check.cjs](207-check.cjs) must match [207-check.json](207-check.json) as parsed JSON.
- [207-independent.py](207-independent.py) must match [207-independent.json](207-independent.json) as parsed JSON.
- [rank-constant.py](rank-constant.py) has a [captured transcript](rank-constant.py.stdout.txt).

This test covers all ranks through 155 at leading probability 25/26. Tail criteria can cover larger ranks.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
