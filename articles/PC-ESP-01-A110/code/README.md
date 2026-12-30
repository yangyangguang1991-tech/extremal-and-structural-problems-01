# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The recursive scale gives the log degrees for arbitrary side lengths in fixed dimension and also controls the range of forced full type. The three-dimensional base proof is included.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node dimensions.cjs
    node forests.cjs
    node small-array.cjs
    node equal-lines.cjs
    node unequal-lines.cjs
    node mixed-layers.cjs

- [dimensions.cjs](dimensions.cjs) has a [captured transcript](dimensions.cjs.stdout.txt).
- [forests.cjs](forests.cjs) has a [captured transcript](forests.cjs.stdout.txt).
- [small-array.cjs](small-array.cjs) has a [captured transcript](small-array.cjs.stdout.txt).
- [equal-lines.cjs](equal-lines.cjs) has a [captured transcript](equal-lines.cjs.stdout.txt).
- [unequal-lines.cjs](unequal-lines.cjs) has a [captured transcript](unequal-lines.cjs.stdout.txt).
- [mixed-layers.cjs](mixed-layers.cjs) has a [captured transcript](mixed-layers.cjs.stdout.txt).

The constants can depend on dimension. An axis of length two uses a separate exact reduction.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
