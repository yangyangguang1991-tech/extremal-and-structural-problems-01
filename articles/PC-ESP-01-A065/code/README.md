# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Pauli fourth moments bound a normalized exterior occupation, with an improved odd-rank coefficient. A local estimate for distance to a stabilizer code has a continuous equality family.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 199-check.cjs
    python -B odd-rank.py

- [199-check.cjs](199-check.cjs) must match [199-check.json](199-check.json) as parsed JSON.
- [Odd-rank calculation](odd-rank.py) checks the stronger inequality on all 30 [recorded frames](199-check.json), including twelve odd ranks.
- [odd-rank.py](odd-rank.py) has a [captured transcript](odd-rank.py.stdout.txt).

The nearest-code estimate assumes rank a power of two and a deficit below 1/16. It controls subspaces and requires independent deficit estimates in applications.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
