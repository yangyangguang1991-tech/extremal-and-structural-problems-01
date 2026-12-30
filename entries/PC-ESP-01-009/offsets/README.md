# Offset rigidity for Steinhaus triangles with two free endpoints

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-009](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/entries/PC-ESP-01-009/offsets) · [Collection](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01)

[Paper](offsets.md) · [PDF](offsets.pdf) · [LaTeX](offsets.tex) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

The starting row has three interlaced arithmetic progressions with slopes proportional to $(2,-1,-1)$. The three offsets can be any zero-sum triple. Both endpoint changes are independent. Under the divisibility and parity assumptions in Section 1, balance forces reflection antisymmetry and leaves exactly three normalized configurations at modulus seven.

This extends the [endpoint classification for antisymmetric rows](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/entries/PC-ESP-01-009/corners). The paper includes the entire argument and the finite computations. It does not exclude other slope triples or unrestricted rows.

## Reproducing the calculations

Run from this folder with assertions enabled. The first program uses Python 3.11 and SymPy 1.13.1. The second requires only the Python standard library. Neither program reads any other file.

```sh
python -m pip install sympy==1.13.1
python -B offsets.py
python -B independent.py
```

The [first program](offsets.py) adds integer affine forms, interpolates power sums by Lagrange weights, eliminates variables by symbolic resultants and enumerates the finite cases by the adjacent-sum rule. Compare the output with [offsets.txt](offsets.txt). Each nonzero branch reports the residual greatest common divisor after removing small prime factors. The zero branch reports the full greatest common divisor.

The [second program](independent.py) evaluates the closed cell formula, computes Newton differences, reduces powers in quadratic algebras and takes integer determinants. The determinant routine follows the companion paper's fraction-free implementation. Compare the output with [independent.txt](independent.txt). This program reports the residual divisor in both branches and checks the two zero-slope cases by assertions.

Require both exit codes to be zero. Compare the full text after normalizing line endings. The parity parameter in a prime calculation is the side length modulo six. The tables list the modulus, the least positive side in each class and the normalized triples.

## Typesetting

Run pdfLaTeX twice with the standard AMS packages, graphicx, geometry, xcolor, fancyhdr and hyperref.

```sh
pdflatex -no-shell-escape -halt-on-error offsets.tex
```

## Licenses

The text and tables use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Both programs use the [MIT license](LICENSES/MIT.txt).
