# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A curve point count and a moment congruence give an endpoint 1 + n times rho/(rho - 1), where rho is the positive root of 8x^2 - 31x - 17. A separate program checks the narrow extra interval.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node local-74c.cjs
    node boundary-check.cjs

- [local-74c.cjs](local-74c.cjs) has a [captured transcript](local-74c.cjs.stdout.txt).
- [boundary-check.cjs](boundary-check.cjs) has a [captured transcript](boundary-check.cjs.stdout.txt).

The multiplicity lemma and the plane curve estimate are prior work. The proof uses exhaustive distribution searches and establishes local divisibility without claiming integral attainment.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
