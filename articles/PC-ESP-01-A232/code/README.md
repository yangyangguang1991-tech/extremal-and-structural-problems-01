# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

A Gamma trial family and an interval proof give the optimal linear coefficient, Euler's constant minus one half, with a quadratic improvement. A separate argument proves a weighted entropy inequality in every positive real dimension.

Run in a fresh Python 3.11 environment from this directory. Installation requires a package index or a local wheel. The proof calculations run offline.

    python -m pip install -r requirements.txt
    python -B gamma-bound.py
    python -B gamma-bound.py --refine

- [gamma-bound.py](gamma-bound.py) has a [captured transcript](gamma-bound.py.stdout.txt).
- [Environment file](requirements.txt) for the [Arb certificate](gamma-bound.py). The second command changes the interpolation degree, summation cutoff, working precision and recurrence evaluation.

The trial family and its parameter come from Brevig, Chirre, Ortega-Cerda and Seip. The numerical certificate requires python-flint 0.9.0 and does not verify the analytic reduction.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
