# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A direct two-variable curvature proof handles one single-qubit register and all orders at least one half.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node verify_pauli.cjs

- [verify_pauli.cjs](verify_pauli.cjs) has a [captured transcript](verify_pauli.cjs.stdout.txt).

For $1/2<\alpha<1$ the norm, Jensen, power and tangent estimates reverse. The endpoints follow by continuity.

From the article directory run the additional integer test with

    python -B local-tests.py

[Source](../local-tests.py) · [Expected output](../local-tests.txt)
