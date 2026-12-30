# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

For two larger amplitudes and one smaller amplitude the minimum of the three ratios can be at most 11/8 or at least 5 in the analytic proof.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 202-check.cjs
    node 203-check.cjs
    node 204-check.cjs
    python -B outer.py

- [202-check.cjs](202-check.cjs) must match [202-check.json](202-check.json) as parsed JSON.
- Inputs for 203-check.cjs include [186-frames.cjs](186-frames.cjs).
- [203-check.cjs](203-check.cjs) must match [203-check.json](203-check.json) as parsed JSON.
- Inputs for 204-check.cjs include [186-frames.cjs](186-frames.cjs).
- [204-check.cjs](204-check.cjs) must match [204-check.json](204-check.json) as parsed JSON.
- [outer.py](outer.py) has a [captured transcript](outer.py.stdout.txt).

The proof allows a triple trace above two. Exact expansions use the corrected cross term and a factor of four in the threshold cost.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
