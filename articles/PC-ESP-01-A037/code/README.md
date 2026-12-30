# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The full prefix proof gives a criterion for equality in terms of a two-dimensional stabilizer subspace.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node verify_pauli.cjs

- [verify_pauli.cjs](verify_pauli.cjs) has a [captured transcript](verify_pauli.cjs.stdout.txt).

The top D terms alone are insufficient. For equality distinguish the stabilizer endpoint and the case of exactly D/2 unit expectations.

From the article directory run the additional integer test with

    python -B local-tests.py

[Source](../local-tests.py) · [Expected output](../local-tests.txt)
