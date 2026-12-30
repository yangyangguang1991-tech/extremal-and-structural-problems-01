# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Four weighted integral enclosures and refined weights give the all-height comparison from exponent 1.985 through 2, with deficit coefficient 0.003.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    python -B 215-integrals.py
    node 215-check.cjs
    python -B sinc-refined.py
    python -B dual-extra.py

- [215-integrals.py](215-integrals.py) must match [215-integrals.json](215-integrals.json) as parsed JSON.
- [215-check.cjs](215-check.cjs) must match [215-check.json](215-check.json) as parsed JSON.
- [sinc-refined.py](sinc-refined.py) has a [captured transcript](sinc-refined.py.stdout.txt).
- The scalar comparisons read the [cubic](215-integrals.json), [sixth-power](215-check.json) and [refined](sinc-refined.py.stdout.txt) sums.
- [dual-extra.py](dual-extra.py) has a [captured transcript](dual-extra.py.stdout.txt).

This argument shares the dual kernel representation and two integral programs with the result starting at 1.99. A third integration changes two weights.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
