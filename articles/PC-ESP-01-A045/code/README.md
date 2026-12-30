# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Concavity of binary prefix counts, six projections and an exact certificate give a uniform entropy loss below one bit.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 185-check.cjs
    node 185-fibers.cjs
    node 184-physics.cjs
    node refine-185.cjs
    node direct-185.cjs

- [185-tree.txt](185-tree.txt) is the complete proof tree read by 185-check.cjs. No separate search phase is required.
- [185-check.cjs](185-check.cjs) must match [185-check.json](185-check.json) as parsed JSON.
- [185-fibers.cjs](185-fibers.cjs) must match [185-fibers.json](185-fibers.json) as parsed JSON.
- [184-physics.cjs](184-physics.cjs) must match [184-physics.json](184-physics.json) as parsed JSON.
- [185-tree.txt](185-tree.txt) is the complete proof tree read by refine-185.cjs. No separate search phase is required.
- [refine-185.cjs](refine-185.cjs) has a [captured transcript](refine-185.cjs.stdout.txt).
- [185-tree.txt](185-tree.txt) is the complete proof tree read by direct-185.cjs. No separate search phase is required.
- [direct-185.cjs](direct-185.cjs) has a [captured transcript](direct-185.cjs.stdout.txt).

The proof uses upper basis endpoints for the normalized count and lower endpoints for the overlap comparison. The full optimization problem remains outside this estimate.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
