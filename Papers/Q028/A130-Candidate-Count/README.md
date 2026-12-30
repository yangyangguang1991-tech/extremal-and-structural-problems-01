# An explicit bound on the number of candidates for Lee's constant in order three

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Extremal and Structural Problems · ESP-01 · A130

[Article](paper.pdf) · [LaTeX](paper.tex) · [Citation](CITATION.cff)

## Result

For two matrices of order three and any real Schatten exponent strictly between one and two, Section 1 gives a scalar test for the sharp quotient. There are at most 22,886,705,699,300,044,800 accepted triples for each exponent. The estimate is deliberately coarse. The proof includes both the matrix reduction and a count valid at degenerate solutions.

The earlier [finite test](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A130/paper.md) gives the context for the explicit bound. No other project files are needed.

## Reproduction

Run `python -B verify.py` with assertions enabled using CPython 3.11 and SymPy 1.13.1. Compare the output to [expected.txt](expected.txt). The script verifies the change of variables, denominator clearing for the supplied logarithmic derivatives, residual and gradient degrees, and arithmetic of the final estimate. It uses no input files and does not enumerate the candidate triples. Sections 4 and 6 contain the arguments for finiteness and for counting singular solutions.

To typeset, run `pdflatex -no-shell-escape -halt-on-error paper.tex` twice with TeX Live and Latin Modern. The [manifest](SHA256SUMS) covers the distributed files other than itself. A local compilation can have different PDF bytes.

## Sources and rights

See [Bourin and Zhang, Problem 5.9](https://arxiv.org/pdf/2610.30538#page=17), [Qiu](https://arxiv.org/pdf/2608.17565#page=11), [Evidence Press on strict growth](https://doi.org/10.5281/zenodo.24732498), [Wilkie on the real exponential field](https://smf.emath.fr/system/files/2017-08/smf_ast_326_131-142.pdf#page=11), and [Grimm, Schlechter and van Vliet on Khovanskii's theorem](https://arxiv.org/pdf/2310.01484#page=12).

The paper uses [CC BY 4.0](LICENSES/CC-BY-4.0.txt). The program uses the [MIT License](LICENSES/MIT.txt). [Problems and Conjectures collection](https://github.com/yangyangguang1991-tech/problems-and-conjectures-mathematics-physics-and-computer-science).
