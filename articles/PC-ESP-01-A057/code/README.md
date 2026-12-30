# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A quartic occupation inequality holds through product ratio 89. There is a separate cubic estimate.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 187-check.cjs
    node 187-pairs-check.cjs
    node 187-generate.cjs
    node 187-pairs-generate.cjs
    python -B log-constants.py

- Inputs for 187-check.cjs include [187-dual.json](187-dual.json).
- [187-check.cjs](187-check.cjs) must match [187-check.json](187-check.json) as parsed JSON.
- Inputs for 187-pairs-check.cjs include [187-pairs.json](187-pairs.json).
- [187-pairs-check.cjs](187-pairs-check.cjs) must match [187-pairs-check.json](187-pairs-check.json) as parsed JSON.
- Inputs for 187-generate.cjs include [187-dual.json](187-dual.json).
- [187-generate.cjs](187-generate.cjs) has a [captured transcript](187-generate.cjs.stdout.txt).
- Inputs for 187-pairs-generate.cjs include [187-pairs.json](187-pairs.json).
- [187-pairs-generate.cjs](187-pairs-generate.cjs) has a [captured transcript](187-pairs-generate.cjs.stdout.txt).
- [log-constants.py](log-constants.py) has a [captured transcript](log-constants.py.stdout.txt).

The ratio here uses the probabilities. The finite certificates assume scalar rows and do not imply the physical theorem on their own.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
