# A sharp midpoint bound for four-qubit phase paths

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Extremal and Structural Problems · ESP-01 · A248

[Paper](paper.pdf) · [LaTeX source](paper.tex) · [Citation](CITATION.cff)

## Result

Fix the two quarter-turn phase tables V and U in Section 1 and use fixed Pauli axes. A regular table has equal absolute values for all twelve one-site Pauli expectations, possibly zero.

- At the midpoint of every straight segment between the two endpoints, at least one component has absolute value 1/4. The proof needs only three component parities.
- Of the 32,768 possible midpoints after removing global phase, exactly 1,024 are regular. They are indexed by Boolean polynomials in four bits of degree at most two with zero constant term.
- The least possible maximum Bloch radius along an everywhere regular straight segment is √3/4. The smallest number of straight segments needed when the radius must stay zero is two.

The classification concerns midpoints. A regular midpoint alone does not establish regularity of the full segment. The paper includes all definitions and the endpoint and path tables.

## Reproduce the finite calculations

Run the following command in this directory under 64-bit CPython 3.11 or newer with assertions enabled.

    python -B verify.py

The program uses the standard library. It checks all twelve supports and three segment identities by grouping exact Gaussian integer coefficients. A separate computation starts from circuit amplitudes and checks every midpoint against Boolean polynomial degree. Compare the output to [expected.txt](expected.txt). All real and imaginary coordinates used in the arithmetic are small integers represented exactly. No tolerance parameter is used.

For the typeset article, run the following command twice with a current TeX Live installation containing Latin Modern.

    pdflatex -no-shell-escape -halt-on-error paper.tex

The [SHA-256 manifest](SHA256SUMS) covers the distributed bytes of every other file. TeX installations may produce different PDF bytes.

## Source and rights

The measurement circuit and the published phase tables are described by [Jef Pauwels and Nicolas Gisin, Appendix D](https://arxiv.org/pdf/2607.16020v2#page=9). Section 5 identifies the modification of the published table used here. The parity obstruction and midpoint classification concern the specified pair only.

The text uses [CC BY 4.0](LICENSES/CC-BY-4.0.txt) and the program uses the [MIT License](LICENSES/MIT.txt). The [Problems and Conjectures collection](https://github.com/yangyangguang1991-tech/problems-and-conjectures-mathematics-physics-and-computer-science) provides the project context.
