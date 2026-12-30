# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A longest doubling path gives a bound with factor 497 and a discount for separated failures of divisibility.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 170-chain.cjs
    python -B chain-constants.py

- [170-chain.cjs](170-chain.cjs) must match [170-chain.json](170-chain.json) as parsed JSON.
- [chain-constants.py](chain-constants.py) has a [captured transcript](chain-constants.py.stdout.txt).

Requires the row conditions, no full orbit, and a signing in one of two directions. The finite checks only illustrate local estimates.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
