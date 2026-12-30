# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Identical single-pair spectra maximize the entropy decrease and the absolute purity increase at distinct parameters.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 195-check.cjs
    node 193-check.cjs
    node unpadded.cjs
    node 193-ratio.cjs
    node 193-samples.cjs
    node 188-orbits.cjs

- Inputs for 195-check.cjs include [193-L.json](193-L.json), [193-R.json](193-R.json), [195-dual.json](195-dual.json).
- [195-check.cjs](195-check.cjs) must match [195-check.json](195-check.json) as parsed JSON.
- Inputs for 193-check.cjs include [189-check.cjs](189-check.cjs), [189-dual.json](189-dual.json), [189-gap.json](189-gap.json), [192-check.cjs](192-check.cjs), [192-dual.json](192-dual.json), [193-A.json](193-A.json), [193-B.json](193-B.json), [193-L.json](193-L.json), [193-R.json](193-R.json).
- [193-check.cjs](193-check.cjs) must match [193-check.json](193-check.json) as parsed JSON.
- The direct cost check uses 189-check.cjs, 193-L.json and 193-R.json without increasing any multiplier.
- [unpadded.cjs](unpadded.cjs) has a [captured transcript](unpadded.cjs.stdout.txt).
- Inputs for 193-ratio.cjs include [189-check.cjs](189-check.cjs), [189-dual.json](189-dual.json), [189-gap.json](189-gap.json), [192-check.cjs](192-check.cjs), [192-dual.json](192-dual.json), [193-L.json](193-L.json), [193-R.json](193-R.json).
- [193-ratio.cjs](193-ratio.cjs) must match [193-ratio.json](193-ratio.json) as parsed JSON.
- Inputs for 193-samples.cjs include [186-frames.cjs](186-frames.cjs).
- [193-samples.cjs](193-samples.cjs) must match [193-samples.json](193-samples.json) as parsed JSON.
- [188-orbits.cjs](188-orbits.cjs) must match [188-orbits.json](188-orbits.json) as parsed JSON.
- The optional [certificate generator](regenerate.py) uses [these packages](solver-requirements.txt) under Python 3.12.14. Run python -m pip install -r solver-requirements.txt in an isolated environment, then python -B regenerate.py from this directory. The [generation register](regeneration.json) lists the exact programs, inputs, arguments and hashes. Pass one listed JSON filename to select just that calculation. A different basis may give a different certificate. Ordinary integer verification requires no solver.
- Files imported by the target generators may also define other command-line modes. The manifest lists the certificates used here. Run the wrapper to write new results in temporary directories and compare them without changing the supplied data.
- Regeneration targets include [189-dual.json](189-dual.json), [189-gap.json](189-gap.json), [192-dual.json](192-dual.json), [193-A.json](193-A.json), [193-B.json](193-B.json), [193-L.json](193-L.json), [193-R.json](193-R.json), [195-dual.json](195-dual.json).

The rotation gives zero gap to the sorted matching. For the unrotated estimate a separate test checks the original unaugmented multipliers.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
