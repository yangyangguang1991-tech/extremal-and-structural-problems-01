# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

An exact ratio test characterizes triple coverage. Complete quadratic levels have a sharp alphabet bound. For subspaces of consecutive powers in odd extension degree we count all witnesses and prove that each row is essential. Short prime intervals give quantitative length bounds.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 101-check-Armstrong-k4.cjs
    node 101-check-Armstrong-k4-independent.cjs

- [101-check-Armstrong-k4.cjs](101-check-Armstrong-k4.cjs) has a [captured transcript](101-check-Armstrong-k4.cjs.stdout.txt).
- [101-check-Armstrong-k4-independent.cjs](101-check-Armstrong-k4-independent.cjs) has a [captured transcript](101-check-Armstrong-k4-independent.cjs.stdout.txt).

The subspace restriction has fixed geometry. The comparison for almost all alphabets is weaker in quantifier than the uniform estimate.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.

## Counting witnesses

Run the following command from the code directory with Python 3.12 and the standard library.

    python -B ../local-tests.py

The [Python program](../local-tests.py) constructs a separate field model for the 65-column words. It lists all agreements and counts the triples for which each row belongs to the only witnessing pair. It then builds four fields independently and counts ratios for the polynomial subspaces. The larger totals follow from the ratio criterion in the paper. The [output](../local-tests.txt) gives the extension polynomials in binary coefficient order, written in hexadecimal with the constant term in the least significant bit.
