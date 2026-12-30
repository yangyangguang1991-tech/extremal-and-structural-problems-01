# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A mixed Pauli moment bound and a count of binary affine maps give the universal purity ratio 11/5.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 181-check.cjs

- [181-tree.txt](181-tree.txt) is the complete proof tree read by 181-check.cjs. No separate search phase is required.
- [181-check.cjs](181-check.cjs) must match [181-check.json](181-check.json) as parsed JSON.

The coefficient may be complex. The overlap estimate applies only when all eight ranks lie in the prescribed interval.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
