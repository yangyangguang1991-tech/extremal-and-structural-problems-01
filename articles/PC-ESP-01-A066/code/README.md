# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Two large exterior occupations in dimension five share a direction up to a loss of at most (2 + sqrt(3)/2)q for q at most 1/8.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 200-check.cjs
    python -B bounds-proof.py

- [200-check.cjs](200-check.cjs) must match [200-check.json](200-check.json) as parsed JSON.
- [bounds-proof.py](bounds-proof.py) has a [captured transcript](bounds-proof.py.stdout.txt).

Check the swapped block indices and the conjugate-linear Hodge star. The sharper constant uses concavity before averaging over the six directions.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
