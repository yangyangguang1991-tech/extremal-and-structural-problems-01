# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Without a complete doubling cycle the modulus grows subexponentially at threshold one. At error eta the lower and upper exponential rates both have leading term two divided by the base-three logarithm of the reciprocal error.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 172-places.cjs
    node 172-construct.cjs
    node 172-check.cjs
    python -B block-rows.py

- [172-places.cjs](172-places.cjs) must match [172-places.json](172-places.json) as parsed JSON.
- [172-construct.cjs](172-construct.cjs) must match [172-construct.json](172-construct.json) as parsed JSON.
- Inputs for 172-check.cjs include [172-construct.json](172-construct.json).
- [172-check.cjs](172-check.cjs) must match [172-check.json](172-check.json) as parsed JSON.
- [block-rows.py](block-rows.py) has a [captured transcript](block-rows.py.stdout.txt).

The small-error limit is taken after the limits in the number of classes. Existence of a single limiting rate at every positive error remains open in this analysis.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
