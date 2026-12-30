# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Three is the first copy number giving a strict entropy decrease for each nonmaximally entangled rank-two state. A two-parameter spectrum has an exact certificate.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 192-check.cjs
    node 188-orbits.cjs

- Inputs for 192-check.cjs include [189-check.cjs](189-check.cjs), [189-dual.json](189-dual.json), [189-gap.json](189-gap.json), [192-dual.json](192-dual.json).
- [192-check.cjs](192-check.cjs) must match [192-check.json](192-check.json) as parsed JSON.
- [188-orbits.cjs](188-orbits.cjs) must match [188-orbits.json](188-orbits.json) as parsed JSON.
- The optional [certificate generator](regenerate.py) uses [these packages](solver-requirements.txt) under Python 3.12.14. Run python -m pip install -r solver-requirements.txt in an isolated environment, then python -B regenerate.py from this directory. The [generation register](regeneration.json) lists the exact programs, inputs, arguments and hashes. Pass one listed JSON filename to select just that calculation. A different basis may give a different certificate. Ordinary integer verification requires no solver.
- Files imported by the target generators may also define other command-line modes. The manifest lists the certificates used here. Run the wrapper to write new results in temporary directories and compare them without changing the supplied data.
- Regeneration targets include [189-dual.json](189-dual.json), [189-gap.json](189-gap.json), [192-dual.json](192-dual.json).

The many-copy block argument is an achievable bound. A change of parity is permitted in the qubit model.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
