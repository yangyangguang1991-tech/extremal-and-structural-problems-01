# Reviewing the proof

[Paper](../paper.md)  /  [Article record](../README.md)

Reduced fractions give uniform tails for the rows indexed by denominator exponents.

The argument is analytic. It requires no computer calculation.

The proof assumes a fixed positive row threshold and linear total cost.

To check the examples, run **python -B divisor-tail.py** from the parent article directory. The [integer program](../divisor-tail.py) needs Python 3.11 or later with assertions enabled. Compare [the expected output](../divisor-tail.txt). The examples illustrate the analytic obstruction to a uniform inverse-cutoff bound.
