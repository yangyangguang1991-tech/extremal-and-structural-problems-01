# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Five projections and a sixth Walsh moment yield a universal purity ratio of at most 63/32.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 182-check.cjs
    node 182-physics.cjs

- [182-tree.txt](182-tree.txt) is the complete proof tree read by 182-check.cjs. No separate search phase is required.
- [182-check.cjs](182-check.cjs) must match [182-check.json](182-check.json) as parsed JSON.
- [182-physics.cjs](182-physics.cjs) must match [182-physics.json](182-physics.json) as parsed JSON.

Check conjugations on the final four legs and the derivative of the scalar projection bound. The entropy loss is the base-two logarithm of the ratio.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
