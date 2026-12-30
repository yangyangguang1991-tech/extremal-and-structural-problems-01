# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Two positive-part inequalities imply all the prefix bounds for two equal blocks. This is another proof of the same optimum.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node verify_pauli.cjs

- [verify_pauli.cjs](verify_pauli.cjs) has a [captured transcript](verify_pauli.cjs.stdout.txt).

Convexity applies between consecutive breakpoints of the comparison function. The case of a repeated breakpoint uses a separate count.

From the article directory run the additional integer test with

    python -B local-tests.py

[Source](../local-tests.py) · [Expected output](../local-tests.txt)
