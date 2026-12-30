# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A tilted analytic moment gives the real trial coefficient 0.1502 and the exterior comparison yields a unique maximizing height zero for all exponents up to 2/9.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 139A-verify-short.cjs
    node spectral-precision.cjs
    node 149K-verify.cjs
    python -B slope-check.py

- [139A-verify-short.cjs](139A-verify-short.cjs) has a [captured transcript](139A-verify-short.cjs.stdout.txt).
- [spectral-precision.cjs](spectral-precision.cjs) has a [captured transcript](spectral-precision.cjs.stdout.txt).
- [149K-verify.cjs](149K-verify.cjs) has a [captured transcript](149K-verify.cjs.stdout.txt).
- [slope-check.py](slope-check.py) has a [captured transcript](slope-check.py.stdout.txt).

This leaves an intermediate range of exponents below two. The three exterior rows use the full angle estimate and the improved mass polynomial.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
