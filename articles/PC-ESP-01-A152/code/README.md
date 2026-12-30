# Reproduction

[Independent check of the cubic values](../check-cubic.py)  /  [Output](../check-cubic.txt)

Use **python -B ../check-cubic.py** from this directory for an optional finite check of both the product parametrization and the two local residue conditions.

[Paper](../paper.md)  /  [Article record](../README.md)

The table gives the all-prime conditions and first integral failures in sizes three through eight. In size seven the search covers 1547 multipliers and leaves 74169 factorizations for the final division test.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node local-73b.cjs
    node local-73c.cjs
    node seven-exact.cjs

- [local-73b.cjs](local-73b.cjs) has a [captured transcript](local-73b.cjs.stdout.txt).
- [local-73c.cjs](local-73c.cjs) has a [captured transcript](local-73c.cjs.stdout.txt).
- [seven-exact.cjs](seven-exact.cjs) has a [captured transcript](seven-exact.cjs.stdout.txt).

The known minima at seven and eight are due to earlier work reported by Caley. The octic gcd uses the Tarry and Chen witnesses. Proofs and computations for three and six overlap A150 and A151.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
