# One excess cell in a Steinhaus triangle

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Question 009](../README.md) · [Paper](note.pdf) · [Source](note.tex)

The defect is half the sum of the absolute deviations of the residue counts from the common target. A defect of one means that one residue occurs once too often and another once too rarely.

| Modulus | Side | Target | Minimum defect | Ordered top rows at the minimum | Orbits under units |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 15 | 5 | 1 | 1 | 88 | 11 |
| 21 | 6 | 1 | 1 | 24 | 2 |
| 14 | 7 | 2 | 1 | 1,464 | 244 |
| 18 | 8 | 2 | 1 | 1,908 | 318 |

These counts concern four specific pairs. [Chappelon](https://arxiv.org/abs/2508.05159) records the first two exclusions at defect zero. See [Lin, Theorem 8 and the electronic supplement](https://hexagonmath.org/pdf/2612.01894v1#page=74) for the small-parameter classification and the prefix test. This paper counts the nearest rows and determines the distribution of the difference between the two exceptional residues.

## Reproduce both counts

Run the following commands in this directory with Node.js and Python 3.12. No third-party packages are required. The projection calculation is the longer of the two.

```sh
node diagonal.cjs
python -B projections.py
python -B compare.py
```

[Diagonal enumeration](diagonal.cjs) prunes a word at its second excess cell. [Projection enumeration](projections.py) instead works with two coprime factors and combines the surviving projected words. Compare the output lines with [the diagonal counts](diagonal.txt) and [the projection counts](projections.txt). Each line represents one input pair. Histogram index zero is reserved and all other indices are residue differences modulo the indicated modulus.

[The comparison program](compare.py) reads the two text files next to the script. It checks the published counts, all gap classes, the orbit counts and the displayed examples. Its [expected output](compare.txt) lists the example gaps. To check fresh results independently, save the first two outputs in UTF-8 as `diagonal.txt` and `projections.txt` in a separate directory, copy `compare.py` there and run it in that directory.

The [volume verifier](../../../verify.py) compares fresh output with the stored digests. From the root of the volume or of the selection, run the following commands.

```sh
python -B verify.py --replay PC-ESP-01-009 --program diagonal.cjs
python -B verify.py --replay PC-ESP-01-009 --program projections.py
python -B verify.py --replay PC-ESP-01-009 --program compare.py
```

Build the paper with two runs of `pdflatex -no-shell-escape -halt-on-error note.tex`. See the [volume license](../../../LICENSE.md) for the separate terms for text and software.
