# A sharp quadratic correction for the Gamma trial in Paley-Wiener point evaluation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Extremal and Structural Problems · ESP-01 · A232

[Paper](paper.pdf) · [LaTeX](paper.tex) · [Citation](CITATION.cff) · [Verification program](verify.py) · [Expected output](expected.txt)

## Result

For real exponents from one to two the point-evaluation inequality in Section 1 improves the constant quadratic denominator correction of 1/400. The exact correction for the specified Gamma trial is determined by the endpoint at one. With this value fixed, the best coefficient of the next affine term follows from the limiting residual at two. A convexity estimate gives an additional term at interior exponents.

The statement about optimality for the unrestricted minimum concerns the linear coefficient only. This paper treats real-axis evaluation. Neither the general imaginary-axis comparison nor the optimization of the unrestricted quadratic coefficient is used.

## Reproduction

Use a fresh 64-bit CPython 3.11 or 3.12 environment with assertions enabled. Install the dependency from a package index or a local wheel. The computation itself runs offline and reads no input files.

    python -m pip install -r requirements.txt
    python -B verify.py

The calculation uses [python-flint](https://python-flint.readthedocs.io/en/latest/arb.html) 0.9.0. It encloses the centered Gamma tail, computes two weighted cosine transforms and verifies the Bernstein coefficients of a polynomial and its first two derivatives. Compare all eight output lines to [expected.txt](expected.txt). Sections 3 to 6 give the analytic error estimates. Printing the endpoint values alone would not establish convexity.

To build the typeset file, run the following command twice with a current TeX Live installation and Latin Modern.

    pdflatex -no-shell-escape -halt-on-error paper.tex

The [manifest](SHA256SUMS) covers all other distributed files. Rebuilding with a different TeX distribution can change PDF bytes.

## Sources and rights

The Gamma trial and its parameter appear in [Brevig, Chirre, Ortega-Cerda and Seip, Section 7.1](https://arxiv.org/pdf/2210.13922#page=40). [Ortega-Cerda, Radchenko and Seip, Theorem 1.2](https://arxiv.org/pdf/2612.21879#page=2) supplies differentiability of the minimum. The [companion paper](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A232/paper.md) presents the linear coefficient and a weighted entropy inequality. All definitions and numerical inputs for the present bound are included here.

The text is available under [CC BY 4.0](LICENSES/CC-BY-4.0.txt) and the code under the [MIT License](LICENSES/MIT.txt). The [Problems and Conjectures collection](https://github.com/yangyangguang1991-tech/problems-and-conjectures-mathematics-physics-and-computer-science) provides the project context.
