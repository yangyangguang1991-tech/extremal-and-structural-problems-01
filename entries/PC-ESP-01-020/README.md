# Three or more colors with repeated summands

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-020](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-020/README.md) · [Catalog](../../CATALOG.md)

For a fixed number of colors, how does the least unavoidable size depend on the total arity and the number of distinct summands?

## Scope

One polynomial hypergraph gives a proposed common threshold k^3 + 3k^2 + 2k - 2 under three restrictions, for every k at least three.

For more colors, [A096](../../articles/PC-ESP-01-A096/paper.md) gives a necessary and sufficient test for the specified recursive coloring. Failure of that test excludes the coloring alone. The three-term asymptotic formula concerns the forcing length.

## Studies

[W094](../../articles/PC-ESP-01-A094/README.md) · [W095](../../articles/PC-ESP-01-A095/README.md) · [W096](../../articles/PC-ESP-01-A096/README.md)

## Articles

- [PC-ESP-01-A094 · A proposed exact formula for three-color restricted Schur numbers](../../articles/PC-ESP-01-A094/README.md)  
  One polynomial hypergraph gives a proposed common threshold k^3 + 3k^2 + 2k - 2 under three restrictions, for every k at least three.
- [PC-ESP-01-A095 · Three colors and a prescribed number of distinct summands](../../articles/PC-ESP-01-A095/README.md)  
  A three-color argument gives the same eventual threshold under three requirements on a fixed number of distinct summands.
- [PC-ESP-01-A096 · A recursive lower bound and a three-term expansion for a fixed number of colors](../../articles/PC-ESP-01-A096/README.md)  
  An exact test determines when a recursive coloring avoids the prescribed sums. A polynomial density argument identifies the first three asymptotic terms of the forcing length for each of three restrictions.

## Computations

[Data and reference outputs](evidence.md) · [Instructions](../../REPRODUCING.md)

    python -B verify.py --replay PC-ESP-01-020

## Sources

- [Collier Gaiser. Restricted generalized Schur numbers (arXiv 2608.08789)](https://arxiv.org/pdf/2608.08789#page=12)
- [trureturing. A seven-block colouring refutes the proposed eventual equality. Restricted Schur numbers, proof blueprint](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Combinatorics/RestrictedSchur/RestrictedSchur.html)
- [trureturing. The three-colour restricted Schur number exceeds the proposed cubic value. Seven-block construction](https://www.trureturing.org/research/gaiser-restricted-schur-three-colours/)
- [Yuan Chang, Jesus A. De Loera and William J. Wesley. Rado Numbers and SAT Computations](https://arxiv.org/pdf/2210.03262#page=12)
- [Amir Khamseh and Mohammad Hassan Safareh. A 33-polynomial proof of a three-color Rado number formula](https://arxiv.org/abs/2611.01714)
- [Folkman's theorem. Western Washington University, finite sums lecture note](https://faculty.sarkara.wwu.edu/Folkman.pdf)
- [Collier Gaiser. Restricted generalized Schur numbers (arXiv 2608.08789)](https://arxiv.org/abs/2608.08789)
- [Yanyan Song, Yaping Mao. On two conjectures for generalized off-diagonal Schur numbers (arXiv 2604.11030)](https://arxiv.org/abs/2604.11030)
