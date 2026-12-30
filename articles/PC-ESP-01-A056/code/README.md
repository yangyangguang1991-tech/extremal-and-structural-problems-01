# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A product ratio through exp(4001/2000) suffices for the sorted matching in arbitrary qubit registers.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 187-check.cjs
    node 187-pairs-check.cjs
    node 187-generate.cjs
    node 187-pairs-generate.cjs
    python -B log-constants.py
    node 187-samples.cjs
    node 186-frames.cjs

- Inputs for 187-check.cjs include [187-dual.json](187-dual.json).
- [187-check.cjs](187-check.cjs) must match [187-check.json](187-check.json) as parsed JSON.
- Inputs for 187-pairs-check.cjs include [187-pairs.json](187-pairs.json).
- [187-pairs-check.cjs](187-pairs-check.cjs) must match [187-pairs-check.json](187-pairs-check.json) as parsed JSON.
- Inputs for 187-generate.cjs include [187-dual.json](187-dual.json).
- [187-generate.cjs](187-generate.cjs) has a [captured transcript](187-generate.cjs.stdout.txt).
- Inputs for 187-pairs-generate.cjs include [187-pairs.json](187-pairs.json).
- [187-pairs-generate.cjs](187-pairs-generate.cjs) has a [captured transcript](187-pairs-generate.cjs.stdout.txt).
- [log-constants.py](log-constants.py) has a [captured transcript](log-constants.py.stdout.txt).
- Inputs for 187-samples.cjs include [186-frames.cjs](186-frames.cjs).
- [187-samples.cjs](187-samples.cjs) must match [187-samples.json](187-samples.json) as parsed JSON.
- [186-frames.cjs](186-frames.cjs) must match [186-frames.json](186-frames.json) as parsed JSON.

Past exp(2) a support-distance estimate is needed in the threshold integral. The quartic condition alone is weaker.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
