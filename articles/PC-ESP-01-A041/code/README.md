# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

An iterative lower-bound certificate shows how four simultaneous plane inequalities give the factor 63/32.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 182-check.cjs

- [182-tree.txt](182-tree.txt) is the complete proof tree read by 182-check.cjs. No separate search phase is required.
- [182-check.cjs](182-check.cjs) must match [182-check.json](182-check.json) as parsed JSON.

This is the numerical argument for the five-projection estimate. Simultaneous updates must use the same previous count.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
