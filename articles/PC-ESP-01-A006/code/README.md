# Reproduction

The test proves two containments of monomial ideals and a strict containment. It does not count six-tuples.

From the root of the extracted package run

    python verify.py --replay PC-ESP-01-006 --program check.py

The runner executes the following programs in order and checks the archived JSON or the normalized output digest.

- [check.py](check.py) with [expected output](expected.json)
