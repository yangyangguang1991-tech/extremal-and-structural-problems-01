# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The scaled budget of three halves yields constant or alternating phase patterns at large moduli. A positive budget leaves only the ordinary pattern.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 174-phase.cjs
    node 174-cross.cjs
    node 174-cyclic.cjs
    node 174-orbit.cjs

- [174-phase.cjs](174-phase.cjs) must match [174-phase.json](174-phase.json) as parsed JSON.
- [174-cross.cjs](174-cross.cjs) must match [174-cross.json](174-cross.json) as parsed JSON.
- [174-cyclic.cjs](174-cyclic.cjs) must match [174-cyclic.json](174-cyclic.json) as parsed JSON.
- [174-orbit.cjs](174-orbit.cjs) must match [174-orbit.json](174-orbit.json) as parsed JSON.

Complementary pairs are excluded. The analytic phase proof starts at length 30 for prescribed cycles.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
