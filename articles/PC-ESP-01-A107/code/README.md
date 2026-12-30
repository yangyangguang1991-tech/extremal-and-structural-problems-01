# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Both log complexities have order ab log a. Intermediate partitions of cycle coefficients force every layer to change throughout an exponential range of prescribed heights.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node bipartite.cjs
    node mixed-layers.cjs
    node forests.cjs

- [bipartite.cjs](bipartite.cjs) has a [captured transcript](bipartite.cjs.stdout.txt).
- [mixed-layers.cjs](mixed-layers.cjs) has a [captured transcript](mixed-layers.cjs.stdout.txt).
- [forests.cjs](forests.cjs) has a [captured transcript](forests.cjs.stdout.txt).

The inverse matrix and induced matching arguments give existence for large sizes. The finite tests exercise individual steps.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
