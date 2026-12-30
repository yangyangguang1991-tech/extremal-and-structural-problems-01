# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Commuting and anticommuting branches and a second class of planes yield the ratio 191/100.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 183-check.cjs
    node 183-tests.cjs
    node 182-physics.cjs

- [183-tree.txt](183-tree.txt) is the complete proof tree read by 183-check.cjs. No separate search phase is required.
- [183-check.cjs](183-check.cjs) must match [183-check.json](183-check.json) as parsed JSON.
- [183-tests.cjs](183-tests.cjs) must match [183-tests.json](183-tests.json) as parsed JSON.
- [182-physics.cjs](182-physics.cjs) must match [182-physics.json](182-physics.json) as parsed JSON.

Verify disjointness of the translated high-expectation sets. A pair cutoff requires two separate one-coordinate count tests.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
