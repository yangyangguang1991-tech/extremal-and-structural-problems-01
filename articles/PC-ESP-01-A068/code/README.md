# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

For two fixed vectors and a five-plane, the weighted sum of the trace and the trace of the square is bounded by 14. A common direction also controls the cross terms.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 202-check.cjs
    python -B bounds-proof.py

- [202-check.cjs](202-check.cjs) must match [202-check.json](202-check.json) as parsed JSON.
- [bounds-proof.py](bounds-proof.py) has a [captured transcript](bounds-proof.py.stdout.txt).

The bound allows excess over two and does not establish its existence. Check the seven-plane compression theorem for exclusions and the triple rows after rotating the free basis.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
