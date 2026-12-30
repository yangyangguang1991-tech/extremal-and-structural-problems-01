# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A common perturbation separates multiple roots at prescribed split levels and can preserve reflection. Two programs test 476 centered dyadic pairs through degree forty.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node local-70c.cjs
    python -B dyadic-precision.py

- [local-70c.cjs](local-70c.cjs) has a [captured transcript](local-70c.cjs.stdout.txt).
- [dyadic-precision.py](dyadic-precision.py) has a [captured transcript](dyadic-precision.py.stdout.txt).

The interpolation is shared with A142. The second program checks every coefficient to thirteen bits beyond the target valuation. The finite samples do not prove the lifting theorem.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
