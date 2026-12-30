# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The proposed asymptotic dimension formula holds along the entire sequence of moduli. The proof includes both the analytic and the prime descent arguments.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 161D-audit.cjs

- [Modulus table](161B.csv) with 8190 rows. This is a consistency check. No matrix elimination is needed for the dimension limit.
- [161D-audit.cjs](161D-audit.cjs) has a [captured transcript](161D-audit.cjs.stdout.txt).

The induction first separates node values using shallower exponents. Sublinear defect allows nonzero relations. The data table is incidental to the proof.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
