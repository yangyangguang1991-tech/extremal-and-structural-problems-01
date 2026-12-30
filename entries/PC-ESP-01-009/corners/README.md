# Endpoint corrections in antisymmetric Steinhaus triangles

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-009](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/entries/PC-ESP-01-009/corners) · [Collection](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01)

[Paper](corners.md) · [PDF](corners.pdf) · [LaTeX](corners.tex) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

The two end entries are free in a specified antisymmetric family of three arithmetic progressions. The theorem classifies balance under the assumptions in Section 1. The unrestricted existence problem is outside this classification.

## Reproducing the calculations

Run from this folder with assertions enabled. Python 3.11 and SymPy 1.13.1 were used for the first calculation. The second requires only the Python standard library. No input data or other project files are needed.

```sh
python -m pip install sympy==1.13.1
python -B corners.py
python -B independent.py
```

The [first program](corners.py) checks three successive sides in each class by the addition rule and eliminates the two parameters with symbolic resultants. Compare with [its full output](output.txt). The option `--small` runs only the finite census and requires no extra packages.

The [second program](independent.py) handles the large primes by integer interpolation on affine rows, direct substitution, a quadratic norm and fraction-free determinants. It checks two sides in each finite class using a closed formula for the cells. Compare with [its full output](independent.txt). Require zero exit codes and compare text after normalizing line endings. The second program displays each normalized pair without the fixed unit scale and the redundant all-sides flag.

## Typesetting

Use pdfLaTeX with the standard AMS packages, graphicx, geometry, xcolor, fancyhdr and hyperref. Run twice.

```sh
pdflatex -no-shell-escape -halt-on-error corners.tex
```

## Licenses

The text and tables use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Both programs use the [MIT license](LICENSES/MIT.txt).
