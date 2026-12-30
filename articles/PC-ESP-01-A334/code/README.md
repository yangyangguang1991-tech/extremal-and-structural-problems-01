# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A maximal period with at most ten occurrences suffices for the binary conclusion, subject to the finite enumerations.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 167-family.cjs
    node 167-audit.cjs
    node 167-verify.cjs
    node 167-check.cjs
    python -B orbit-check.py

- [167-family.cjs](167-family.cjs) must match [167-family.json](167-family.json) as parsed JSON.
- [167-audit.cjs](167-audit.cjs) must match [167-audit.json](167-audit.json) as parsed JSON.
- [167-verify.cjs](167-verify.cjs) must match [167-results.json](167-results.json) as parsed JSON.
- [167-check.cjs](167-check.cjs) must match [167-check.json](167-check.json) as parsed JSON.
- [orbit-check.py](orbit-check.py) has a [captured transcript](orbit-check.py.stdout.txt).

Check the enumeration of cycles, the treatment of nonunits and the final shift tests. The multiplicity condition is existential.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
