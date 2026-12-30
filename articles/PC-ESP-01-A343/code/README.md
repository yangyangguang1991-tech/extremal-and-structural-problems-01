# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Under the original large-modulus and sum assumptions only the usual binary set and the known signed counterexample occur. Without the sum condition a missing double imposes two modulus bounds.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 168-small.cjs
    node 168-prefix.cjs
    node 168-audit.cjs
    node 168-orbits.cjs
    python -B orbit-check.py

- [168-small.cjs](168-small.cjs) must match [168-small.json](168-small.json) as parsed JSON.
- [168-prefix.cjs](168-prefix.cjs) must match [168-prefix.json](168-prefix.json) as parsed JSON.
- [168-audit.cjs](168-audit.cjs) must match [168-audit.json](168-audit.json) as parsed JSON.
- [168-orbits.cjs](168-orbits.cjs) must match [168-orbits.json](168-orbits.json) as parsed JSON.
- [orbit-check.py](orbit-check.py) has a [captured transcript](orbit-check.py.stdout.txt).

The counterexample belongs to prior work. The extension to a covering needs the full-orbit proof supplied here. The modulus threshold does not exclude smaller counterexamples to the covering conjecture.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
