# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Even multiplicities at rank eight imply optimality in arbitrary registers. Adding one Bell pair preserves the optimized entropy through rank four.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 190-check.cjs
    node 190-samples.cjs
    node 188-orbits.cjs

- Inputs for 190-check.cjs include [190-dual.json](190-dual.json).
- [190-check.cjs](190-check.cjs) must match [190-check.json](190-check.json) as parsed JSON.
- Inputs for 190-samples.cjs include [186-frames.cjs](186-frames.cjs).
- [190-samples.cjs](190-samples.cjs) must match [190-samples.json](190-samples.json) as parsed JSON.
- [188-orbits.cjs](188-orbits.cjs) must match [188-orbits.json](188-orbits.json) as parsed JSON.
- The optional [certificate generator](regenerate.py) uses [these packages](solver-requirements.txt) under Python 3.12.14. Run python -m pip install -r solver-requirements.txt in an isolated environment, then python -B regenerate.py from this directory. The [generation register](regeneration.json) lists the exact programs, inputs, arguments and hashes. Pass one listed JSON filename to select just that calculation. A different basis may give a different certificate. Ordinary integer verification requires no solver.
- Files imported by the target generators may also define other command-line modes. The manifest lists the certificates used here. Run the wrapper to write new results in temporary directories and compare them without changing the supplied data.
- Regeneration targets include [190-dual.json](190-dual.json).

The Bell-pair argument applies under a rank bound. Iteration can exceed it.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
