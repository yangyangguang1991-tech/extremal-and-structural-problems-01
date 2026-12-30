# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A five-state count and a dyadic interval certificate bound the flat-spectrum purity ratio by 1.72435161. The proof also quantifies the limit of this particular estimate.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B flat-bound.py
    node 183-scope.cjs
    node 183-flat.cjs

- [flat-bound.py](flat-bound.py) has a [captured transcript](flat-bound.py.stdout.txt).
- [183-scope.cjs](183-scope.cjs) must match [183-scope.json](183-scope.json) as parsed JSON.
- [183-flat.cjs](183-flat.cjs) must match [183-flat.json](183-flat.json) as parsed JSON.

The numerator is a universal upper estimate. A rank obstructing an improvement of that estimate need not witness physical suboptimality.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
