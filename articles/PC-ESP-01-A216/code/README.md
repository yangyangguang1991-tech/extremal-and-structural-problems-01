# Reproduction

## Additional calculation

The output of [moment-check.py](moment-check.py) is also archived as [independent-output.txt](independent-output.txt). Use the command and dependencies below. The two copies contain identical bytes.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

Explicit interpolation and separation certificates give 2,048 interval optima and 42 residue tests for limited independence.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node verify-127.cjs
    node moment-nodes.cjs
    python -B moment-check.py

- [verify-127.cjs](verify-127.cjs) has a [captured transcript](verify-127.cjs.stdout.txt).
- [moment-nodes.cjs](moment-nodes.cjs) has a [captured transcript](moment-nodes.cjs.stdout.txt).
- The [nodes](nodes.json) are exactly the output of the certificate generator. Python reads this file directly.
- [moment-check.py](moment-check.py) has a [captured transcript](moment-check.py.stdout.txt).

Verify all nodes and the one-degree separation. The finite checks concern arbitrary distributions and do not imply an asymptotic theorem.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
