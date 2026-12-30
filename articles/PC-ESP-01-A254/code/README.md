# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

The proposed finite proof gives the exact minimum 13 for the three-face condition in dimension four. A facet lift gives 29 vertices in dimension five and two lifts give 60 in dimension six. The general lower bound is quadratic.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node four-minimum.cjs
    node incidence-audit.cjs
    python -B small-faces.py
    node wedge29.cjs
    node 151-verify.cjs

- [four-minimum.cjs](four-minimum.cjs) has a [captured transcript](four-minimum.cjs.stdout.txt).
- [incidence-audit.cjs](incidence-audit.cjs) has a [captured transcript](incidence-audit.cjs.stdout.txt).
- [small-faces.py](small-faces.py) has a [captured transcript](small-faces.py.stdout.txt).
- [wedge29.cjs](wedge29.cjs) has a [captured transcript](wedge29.cjs.stdout.txt).
- [151-verify.cjs](151-verify.cjs) has a [captured transcript](151-verify.cjs.stdout.txt).

The four-dimensional upper example is due to AE Studio. The classification of the singleton is prior work. The new exhaustive lower bound merits independent scrutiny, and the higher minima are not determined.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
