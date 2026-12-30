# Reproduction

The test reconstructs the twelve displayed counts from planar convex hulls using integer arithmetic and checks the two leading coefficients over the rationals.

From the root of the extracted package run

    python verify.py --replay PC-ESP-01-005 --program check.py

The runner executes the following programs in order and checks the archived JSON or the normalized output digest.

- [check.py](check.py) with [expected output](expected.json)
