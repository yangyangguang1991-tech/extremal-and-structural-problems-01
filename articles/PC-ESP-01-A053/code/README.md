# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The 4/3 spectral moment controls the off-diagonal contribution with coefficient 5.985. A related spectral inequality has sharp constant 243/16.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node fractional.cjs
    python -B fractional.py
    python -B 213-matrices.py

- [fractional.cjs](fractional.cjs) has a [captured transcript](fractional.cjs.stdout.txt).
- [fractional.py](fractional.py) has a [captured transcript](fractional.py.stdout.txt).
- [213-matrices.py](213-matrices.py) must match [213-matrices.json](213-matrices.json) as parsed JSON.

The 5.985 estimate is certified by interval subdivision. Sharpness is asserted only for the separate moment inequality.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
