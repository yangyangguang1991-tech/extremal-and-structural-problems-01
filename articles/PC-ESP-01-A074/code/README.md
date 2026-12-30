# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Sorting is optimal for three rank-two pairs in arbitrary registers. For any number of pairs an explicit coordinate transposition gives a quantitative strict gain when a suffix inequality fails.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 195-check.cjs
    node 188-orbits.cjs
    python -B pair-blocks.py

- Inputs for 195-check.cjs include [193-L.json](193-L.json), [193-R.json](193-R.json), [195-dual.json](195-dual.json).
- [195-check.cjs](195-check.cjs) must match [195-check.json](195-check.json) as parsed JSON.
- [188-orbits.cjs](188-orbits.cjs) must match [188-orbits.json](188-orbits.json) as parsed JSON.
- [pair-blocks.py](pair-blocks.py) has a [captured transcript](pair-blocks.py.stdout.txt).
- The optional [certificate generator](regenerate.py) uses [these packages](solver-requirements.txt) under Python 3.12.14. Run python -m pip install -r solver-requirements.txt in an isolated environment, then python -B regenerate.py from this directory. The [generation register](regeneration.json) lists the exact programs, inputs, arguments and hashes. Pass one listed JSON filename to select just that calculation. A different basis may give a different certificate. Ordinary integer verification requires no solver.
- Files imported by the target generators may also define other command-line modes. The manifest lists the certificates used here. Run the wrapper to write new results in temporary directories and compare them without changing the supplied data.
- Regeneration targets include [193-L.json](193-L.json), [193-R.json](193-R.json), [195-dual.json](195-dual.json).

For more than three pairs the converse concerns coordinate assignments. A general unrestricted converse would require more information.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
