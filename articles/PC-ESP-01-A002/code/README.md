# Reproduction

## Additional calculation

Run [verify-profiles.py](verify-profiles.py) in this directory with Python assertions enabled.

    python -B verify-profiles.py

The program should find 14 profiles. Exactly one pair passes the square test, and no pair passes the cube test.

## Main calculation

Check the two product constants, the equal power sums, and the residue profiles. The prime witness is credited to Chen Shuwen and the other example to Tarry.

From the root of the extracted package run

    python verify.py --replay PC-ESP-01-002 --program check.py

The runner executes the following programs in order and checks the archived JSON or the normalized output digest.

- [check.py](check.py) with [expected output](expected.json)
