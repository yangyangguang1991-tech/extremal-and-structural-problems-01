# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Two finite searches and the analytic recurrence exclude a missing double above the proposed exponential threshold.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 168-small.cjs
    node 168-prefix.cjs
    node 168-audit.cjs
    node 168-orbits.cjs

- [168-small.cjs](168-small.cjs) must match [168-small.json](168-small.json) as parsed JSON.
- [168-prefix.cjs](168-prefix.cjs) must match [168-prefix.json](168-prefix.json) as parsed JSON.
- [168-audit.cjs](168-audit.cjs) must match [168-audit.json](168-audit.json) as parsed JSON.
- [168-orbits.cjs](168-orbits.cjs) must match [168-orbits.json](168-orbits.json) as parsed JSON.

The integer programs have different size ranges and share the Fibonacci bound. The orbit count is an ancillary check.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
