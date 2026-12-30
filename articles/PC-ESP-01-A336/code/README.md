# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Two enumerations force a complete doubling cycle for eleven to fifteen classes satisfying the row and inverse subset conditions.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 169-gap.cjs
    node 169-audit.cjs
    node 169B-gap.cjs
    node 169B-scan.cjs
    node 169C-gap.cjs
    node 169C-audit.cjs
    node 169C-check.cjs
    node 169-scan.cjs

- [169-gap.cjs](169-gap.cjs) must match [169-gap.json](169-gap.json) as parsed JSON.
- [169-audit.cjs](169-audit.cjs) must match [169-audit.json](169-audit.json) as parsed JSON.
- [169B-gap.cjs](169B-gap.cjs) must match [169B-gap.json](169B-gap.json) as parsed JSON.
- [169B-scan.cjs](169B-scan.cjs) must match [169B-scan.json](169B-scan.json) as parsed JSON.
- [169C-gap.cjs](169C-gap.cjs) must match [169C-gap.json](169C-gap.json) as parsed JSON.
- [169C-audit.cjs](169C-audit.cjs) must match [169C-audit.json](169C-audit.json) as parsed JSON.
- Inputs for 169C-check.cjs include [169C-audit.cjs](169C-audit.cjs), [169C-audit.json](169C-audit.json).
- [169C-check.cjs](169C-check.cjs) must match [169C-check.json](169C-check.json) as parsed JSON.
- [169-scan.cjs](169-scan.cjs) must match [169-scan.json](169-scan.json) as parsed JSON.

The second search permits doubling cycles. Its 4101 output rows are signed records before identification and require the orbit check. They are not solutions of the shift problem.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
