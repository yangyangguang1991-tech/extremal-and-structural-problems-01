# Reproduction

The test checks the integral change of basis through degree thirteen and both affine sign identities. The normal fan argument requires a separate geometric check.

From the root of the extracted package run

    python verify.py --replay PC-ESP-01-004 --program check.py

The runner executes the following programs in order and checks the archived JSON or the normalized output digest.

- [check.py](check.py) with [expected output](expected.json)
