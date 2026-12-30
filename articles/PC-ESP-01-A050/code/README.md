# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The worst excess divided by the fourth power of the missing leading probability tends to the global supremum. There is a power rate and a separate uniform logarithmic estimate.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 206-check.cjs
    node 209-check.cjs
    node 210-check.cjs
    python -B dyadic-cut.py

- [206-check.cjs](206-check.cjs) must match [206-check.json](206-check.json) as parsed JSON.
- Inputs for 209-check.cjs include [206-check.cjs](206-check.cjs).
- [209-check.cjs](209-check.cjs) must match [209-check.json](209-check.json) as parsed JSON.
- Inputs for 210-check.cjs include [206-check.cjs](206-check.cjs).
- [210-check.cjs](210-check.cjs) must match [210-check.json](210-check.json) as parsed JSON.
- [dyadic-cut.py](dyadic-cut.py) has a [captured transcript](dyadic-cut.py.stdout.txt).

The power exponent in the positive case depends on the unknown supremum. The result does not determine whether the supremum vanishes.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
