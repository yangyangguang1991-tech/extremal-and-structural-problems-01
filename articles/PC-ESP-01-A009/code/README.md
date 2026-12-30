# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The two smallest valuations at size eight have exact residue profiles. Requiring an integral common mean gives gcd 1210809600 without a symmetry assumption. The unrestricted gcd is 302702400.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node gaussian-collisions.cjs
    python -B valuation-eight.py

- [gaussian-collisions.cjs](gaussian-collisions.cjs) has a [captured transcript](gaussian-collisions.cjs.stdout.txt).
- [valuation-eight.py](valuation-eight.py) has a [captured transcript](valuation-eight.py.stdout.txt).

The first witness is derived from Chen Shuwen's prime data. The unrestricted gcd also appears in the companion article. Tarry supplies the integral-mean witness.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
