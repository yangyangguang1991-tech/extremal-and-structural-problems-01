# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A tail condition involving the 4/3 norm ensures global optimality. A uniform small neighborhood at any higher exponent would settle the full conjecture.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 206-check.cjs
    node 209-check.cjs
    python -B 212-digits.py
    python -B 213-matrices.py
    node fractional.cjs
    python -B fractional.py
    node 214-check.cjs
    python -B 214-cross.py

- [206-check.cjs](206-check.cjs) must match [206-check.json](206-check.json) as parsed JSON.
- Inputs for 209-check.cjs include [206-check.cjs](206-check.cjs).
- [209-check.cjs](209-check.cjs) must match [209-check.json](209-check.json) as parsed JSON.
- [212-digits.py](212-digits.py) must match [212-digits.json](212-digits.json) as parsed JSON.
- [213-matrices.py](213-matrices.py) must match [213-matrices.json](213-matrices.json) as parsed JSON.
- [fractional.cjs](fractional.cjs) has a [captured transcript](fractional.cjs.stdout.txt).
- [fractional.py](fractional.py) has a [captured transcript](fractional.py.stdout.txt).
- Inputs for 214-check.cjs include [206-check.cjs](206-check.cjs).
- [214-check.cjs](214-check.cjs) must match [214-check.json](214-check.json) as parsed JSON.
- Inputs for 214-cross.py include [212-digits.py](212-digits.py), [214-check.json](214-check.json).
- [214-cross.py](214-cross.py) must match [214-cross.json](214-cross.json) as parsed JSON.

The exact-rank upper asymptotic requires a strict source. The bound with constant 1.458 is asymptotic for small Euclidean tails.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
