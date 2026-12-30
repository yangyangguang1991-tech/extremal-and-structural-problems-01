# Periodic extensions of prescribed words in Steinhaus triangles over abelian groups of odd order

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Extremal and Structural Problems · ESP-01 · 009

[Article](paper.pdf) · [LaTeX source](paper.tex) · [Citation](CITATION.cff)

## Main result

Start with any finite word in an abelian group of odd order greater than one. Each step adds adjacent letters. Theorem 1 constructs one periodic continuation in which the error in every element count, relative to its uniform share, repeats exactly with the side length. This holds at every starting row and column. The period is independent of the prescribed letters. The paper gives a linear bound in the prefix length for a fixed group of prime-power order.

Theorem 2 gives the least possible worst-case period $m(p^a-1)$ when $r=p^a-2$ and $m$ is a power of the odd prime $p$. It covers a wider interval of lengths under the explicit conditions in Section 7. This statement requires a common period in both coordinates from row zero and uniformity in all three directions.

Section 5 trades some uniformity in row zero for a shorter period. The example modulo 3 shows why this trade matters. These extension theorems do not decide existence for all admissible side lengths.

## Reproduce the examples

Use a current Node.js release and CPython 3.11 or later with assertions enabled. No packages, input files, network connections or random seeds are required. Run from this directory and compare standard output to the files linked below. Line endings can differ.

| Command | Reference output | Calculation |
| --- | --- | --- |
| `python -B verify.py` | [expected.txt](expected.txt) | Adjacent sums and direct diagonal counts. Includes all 81 four-letter prefixes modulo 3 and five least-period examples with direct matrix elimination. |
| `node independent.cjs` | [independent.txt](independent.txt) | Binomial convolution, search for a common representative, translated triangles, and direct generation at sides 288 and 15,624. |
| `python -B groups.py` | [groups.txt](groups.txt) | Eight noncyclic products. Each period is checked by direct addition in the product, including all three families of lines. |
| `node lifts.cjs` | [lifts.txt](lifts.txt) | Exact binomial transforms at signed column indices for 432 individual congruences in Section 3. |

The cyclic program exposes `construct(m, w)`. The group program exposes `build(factors, seed)`. Enter prime powers in increasing order of the underlying prime, allowing ties. For example, the following code prints 648.

```python
from groups import build
print(len(build((9, 9), [(2, 1), (0, 0), (1, 7)])))
```

Both routines materialize a full period and are intended for small inputs. The sign convention for a downward diagonal is increasing row and decreasing column. The tests illustrate the argument. The paper proves the general formulas independently of the software.

## Source and rights

The prime-field method and the starting words in the two numerical examples are credited to [Hanfeng Lin, Lemma S1](https://hexagonmath.org/pdf/2612.01894v1#page=71) and [Theorem S1](https://hexagonmath.org/pdf/2612.01894v1#page=66), respectively. See also Jonathan Chappelon's [arithmetic progressions](https://arxiv.org/abs/0801.0395) and [universal sequence](https://arxiv.org/abs/0908.2516). The files are self-contained.

To typeset the article, run `pdflatex -no-shell-escape -halt-on-error paper.tex` twice with TeX Live and Latin Modern. The [SHA-256 file](SHA256SUMS) covers the distributed files other than itself. PDF bytes can vary across installations.

The paper uses [CC BY 4.0](LICENSES/CC-BY-4.0.txt) and the programs use the [MIT License](LICENSES/MIT.txt). The [Problems and Conjectures collection](https://github.com/yangyangguang1991-tech/problems-and-conjectures-mathematics-physics-and-computer-science) supplies the project context.
