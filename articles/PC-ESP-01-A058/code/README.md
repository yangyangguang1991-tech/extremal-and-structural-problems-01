# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

In the three stated regimes all optimal physical states form one orbit under independent Clifford operations on the two whole registers.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 188-orbits.cjs
    node 187-check.cjs
    node 187-pairs-check.cjs
    node 187-generate.cjs
    node 187-pairs-generate.cjs
    python -B log-constants.py
    node 187-samples.cjs
    node 186-frames.cjs

- [188-orbits.cjs](188-orbits.cjs) must match [188-orbits.json](188-orbits.json) as parsed JSON.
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

The orbit classification permits continuous choices of Schmidt frames within equal-amplitude subspaces.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
