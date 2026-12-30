# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A fidelity bound on every Pauli prefix proves matched-basis optimality for two equal multiplicities that are powers of two.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node verify_pauli.cjs

- [verify_pauli.cjs](verify_pauli.cjs) has a [captured transcript](verify_pauli.cjs.stdout.txt).

The commuting family must include every expectation square above one half. Check both middle intervals of the majorization curve.

From the article directory run the additional integer test with

    python -B local-tests.py

[Source](../local-tests.py) · [Expected output](../local-tests.txt)
