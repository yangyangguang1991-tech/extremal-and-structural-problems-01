# The algebraic degree of Lee's constant for two matrices of order three at exponent 3/2

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Extremal and Structural Problems · ESP-01 · A129

[Article](paper.pdf) · [LaTeX](paper.tex) · [Citation](CITATION.cff)

## Result

For pairs of 3 by 3 matrices the sharp quotient of the Schatten 3/2 norm of their sum by the Schatten 3/2 norm of the sum of their moduli is algebraic of degree 228. Its sixth power has degree 38. The proof includes attainment, the reduction to one coupled block, selection of a unique root by signs, and an irreducibility certificate. It treats this fixed size and exponent only.

[The original order-three calculation](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A129/paper.md) provides context. This distribution is self-contained. Section 1 gives the problem attribution and distinguishes the previously established dimension and rank properties from the degree calculation.

## Reproduction

Run `python -B verify.py` using CPython 3.11 or later and compare to [expected.txt](expected.txt). The calculation uses only integer and rational arithmetic in the standard library. Use ordinary execution with assertions enabled. The first printed integer is the floor of the optimum times 10 to the power 60.

The separate `python -B symbolic.py` calculation was tested with SymPy 1.13.1. It uses symbolic interpolation identities, Sylvester resultants, Sturm root counts and modular factorization. Compare each output line to [symbolic.txt](symbolic.txt). Some versions of SymPy may report warnings on the diagnostic stream.

The degree-38 coefficient lists [N.txt](N.txt) and [Q.txt](Q.txt) start with the constant term, one integer per line. The primitive polynomial of the sharp quotient is obtained by replacing the variable of Q by its sixth power. The following optional cross-check runs both methods and compares every coefficient.

```python
from pathlib import Path
import verify, symbolic
a, b = verify.main()
u, v = symbolic.main()
for name, values, polynomial in (("N", a, u), ("Q", b, v)):
    data = Path(name + ".txt").read_text(encoding="ascii")
    assert list(map(int, data.splitlines())) == values == polynomial.all_coeffs()[::-1]
```

Typeset with `pdflatex -no-shell-escape -halt-on-error paper.tex` twice using TeX Live and Latin Modern. The [checksum file](SHA256SUMS) covers each distributed file other than itself. Regenerated PDF bytes can depend on the TeX distribution.

## Sources and rights

See [Bourin and Zhang, Problem 5.9](https://arxiv.org/pdf/2610.30538#page=17), [Qiu](https://arxiv.org/pdf/2608.17565#page=11), and the Evidence Press manuscripts on [sharp constants](https://doi.org/10.5281/zenodo.24237738) and [strict dimension growth](https://doi.org/10.5281/zenodo.24732498). The latter two are research manuscripts. The proof here rederives the rank conditions used for pairs.

Text and tables use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Programs use the [MIT License](LICENSES/MIT.txt). [Problems and Conjectures collection](https://github.com/yangyangguang1991-tech/problems-and-conjectures-mathematics-physics-and-computer-science).
