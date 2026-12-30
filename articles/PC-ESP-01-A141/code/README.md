# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Complete finite-field enumerations exclude unit differences in the five symmetric cases proposed in Table 1 of Coppersmith and coauthors. Simple lifting gives the matching local valuation one.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node five-divisors.cjs
    python -B finite-control.py

- [five-divisors.cjs](five-divisors.cjs) has a [captured transcript](five-divisors.cjs.stdout.txt).
- [finite-control.py](finite-control.py) has a [captured transcript](finite-control.py.stdout.txt).

The repeated searches share a mathematical reduction. In even size the generators differ by a sign and give the same ordering of squares. The independent meet-in-the-middle control is for size nine only.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
