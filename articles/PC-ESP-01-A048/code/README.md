# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

An initial segment gives the optimal support up to affine equivalence. The specified rank-eighteen spectrum has exactly two physical optimizer orbits.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 206-check.cjs
    node 207-check.cjs
    python -B 207-independent.py
    python -B rank-constant.py
    node 208-check.cjs
    python -B all-orbits.py

- [206-check.cjs](206-check.cjs) must match [206-check.json](206-check.json) as parsed JSON.
- Inputs for 207-check.cjs include [206-check.cjs](206-check.cjs).
- [207-check.cjs](207-check.cjs) must match [207-check.json](207-check.json) as parsed JSON.
- [207-independent.py](207-independent.py) must match [207-independent.json](207-independent.json) as parsed JSON.
- [rank-constant.py](rank-constant.py) has a [captured transcript](rank-constant.py.stdout.txt).
- Inputs for 208-check.cjs include [206-check.cjs](206-check.cjs).
- [208-check.cjs](208-check.cjs) must match [208-check.json](208-check.json) as parsed JSON.
- [all-orbits.py](all-orbits.py) has a [captured transcript](all-orbits.py.stdout.txt).

The rank-eighteen exhaustion uses all directions inside the span and an analytic argument in exterior directions. The [appendix](../rank-eighteen.md) classifies every tie pattern at rank eighteen for matched states. Its four-block test does not by itself optimize over all local unitaries.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
