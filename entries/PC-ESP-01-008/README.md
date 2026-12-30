# Weights separating projective flats

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-008](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-008/README.md) · [Catalog](../../CATALOG.md)

For fixed k at least three and growing field size, how small can the total nonnegative point multiplicity be if it spans the space and separates the sums on distinct flats of a fixed codimension?

## Minimum separating weight

Fix positive integers $d,r$ and write $k=d+r$. Assign a nonnegative integer weight to every projective point over $\mathbb F_q$. The positive points must span. The sum on a vector $d$-space must differ from the sum on every other such space.

The [general argument](sharp.md) gives the order

$$
\nu_r(k,q)=\Theta_k\!\left(q^{(d+1)r}\right).
$$

This is the growing-field regime of [Li, Li and Luo, Problem 5.3](https://arxiv.org/pdf/2610.42006#page=24). The constants depend on the dimensions. The result leaves open the best leading constant and gives no uniform estimate when the dimensions grow.

## Studies

[W025](../../articles/PC-ESP-01-A025/README.md)

## Articles

- [PC-ESP-01-A025 · Separating projective weights in fixed dimension over growing fields](../../articles/PC-ESP-01-A025/README.md)  
  Hyperplanes have $r=1$ and total weight of order $q^k$. Projective lines have $d=2$ and order $q^{3(k-2)}$. The article develops distinct decoders for these cases.

## Proofs by purpose

The two arguments in the first group suffice for the general bound and its deterministic variant. The other sections give independent constructions or intermediate estimates. Each link in the first column opens the mathematical text.

### General bound

| Text | Main step | Files |
|---|---|---|
| [All fixed dimensions](sharp.md) | Compare the columns before the final pivot at common good positions. Read the remaining columns without losing any positions. | [PDF](sharp.pdf) · [TeX](sharp.tex) |
| [Deterministic choice of tests](explicit-tests.md) | Choose the right sides on a polynomial curve over the field. A root count bounds the number of exceptional positions. | [PDF](explicit-tests.pdf) · [TeX](explicit-tests.tex) |

### Integer and polynomial constructions

| Text | Main step | Files |
|---|---|---|
| [Small dimension or codimension](supplement-025.md) | Recover columns modulo a power of the characteristic. The counting bound is attained in order when the smaller parameter is at most three. | [PDF](supplement-025.pdf) · [TeX](supplement-025.tex) |
| [Polynomial separation](polynomial-separation.md) | Encode column differences by powers of an indeterminate. This gives the counting order through codimension five. | [PDF](polynomial-separation.pdf) · [TeX](polynomial-separation.tex) |
| [Orthogonal complements](orthogonal-transfer.md) | Transfer the specific polynomial labels by counting solutions of linear equations. This includes dimensions four and five. | [PDF](orthogonal-transfer.pdf) · [TeX](orthogonal-transfer.tex) |
| [Shorter multipliers](shorter-construction.md) | Compress the degrees visible before the last pivot. This includes dimension and codimension six together. | [PDF](shorter-construction.pdf) · [TeX](shorter-construction.tex) |
| [Paired multipliers](paired-multipliers.md) | Use a common multiplier for two adjacent columns when the smaller parameter is six. | [PDF](paired-multipliers.pdf) · [TeX](paired-multipliers.tex) |
| [A common multiplier](group-multiplier.md) | Treat a block of columns together and track their overlapping ranges of powers. | [PDF](group-multiplier.pdf) · [TeX](group-multiplier.tex) |

### Alternative affine constructions

| Text | Main step | Files |
|---|---|---|
| [Affine tests](affine-tests.md) | Allow a bounded number of unsuccessful slices per space. This gives a polylogarithmic factor above the lower bound. | [PDF](affine-tests.pdf) · [TeX](affine-tests.tex) |
| [Deterministic tests](deterministic.md) | Bound the loss from the previous construction by using polynomial evaluations and short residue labels. | [PDF](deterministic.pdf) · [TeX](deterministic.tex) |
| [Combining labels](strata.md) | Encode constant contributions from several coordinate pairs in a single polynomial. | [PDF](strata.pdf) · [TeX](strata.tex) |
| [A coordinate chart](chart.md) | Separate the complement of the graph chart and isolate most of its members with one assignment. | [PDF](chart.pdf) · [TeX](chart.tex) |

## Computations

The [program index](evidence.md) pairs the scripts with their expected outputs. The general-dimension tests check finite parts of the proof. They do not compute the minimum for every field. The [article programs](../../articles/PC-ESP-01-A025/code/README.md) include direct checks in prime fields and extension fields.

Follow the [reproduction instructions](../../REPRODUCING.md). From the root of the complete repository or an extracted question, run

    python -B verify.py --replay PC-ESP-01-008

## Sources

Shitao Li, Yang Li and Gaojun Luo, [Extremal character spectra of finite projective systems](https://arxiv.org/pdf/2610.42006#page=24), Problem 5.3.
