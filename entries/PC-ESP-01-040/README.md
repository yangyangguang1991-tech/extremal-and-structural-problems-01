# Residue tests under limited independence

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-040](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-040/README.md) · [Catalog](../../CATALOG.md)

How large can the independence order be if the Hamming weight avoids a prescribed residue class or lies entirely in it? Consider both fixed and growing moduli.

## Scope

For all odd moduli the maximum order omitting a specified class differs from n times one minus the half-angle sine by at most order n^(1/3) log^(2/3)(2n). A polytope describes noncritical limit laws.

## Studies

[W209](../../articles/PC-ESP-01-A209/README.md) · [W210](../../articles/PC-ESP-01-A210/README.md) · [W212](../../studies/W212/README.md) · [W213](../../articles/PC-ESP-01-A213/README.md) · [W214](../../articles/PC-ESP-01-A214/README.md)

## Articles

- [PC-ESP-01-A209 · Exact omission of residue classes under limited independence](../../articles/PC-ESP-01-A209/README.md)  
  For all odd moduli the maximum order omitting a specified class differs from n times one minus the half-angle sine by at most order n^(1/3) log^(2/3)(2n). A polytope describes noncritical limit laws.
- [PC-ESP-01-A210 · Character errors under limited independence through the critical window](../../articles/PC-ESP-01-A210/README.md)  
  For a fixed nontrivial angle strictly below pi the worst character error is comparable to the exponential of a one-sided relative entropy cost uniformly below full order. The transition occurs on a square-root scale.
- [PC-ESP-01-A211 · Exact support on one residue class with a logarithmic error in the order of independence](../../articles/PC-ESP-01-A211/README.md)  
  The optimal order supported on a prescribed class at fixed modulus has a linear coefficient determined by a constrained energy problem and a logarithmic remainder.
- [PC-ESP-01-A212 · Elliptic integrals and forty certified digits for support on one residue class](../../articles/PC-ESP-01-A212/README.md)  
  An elliptic parametrization reaches the critical mass and yields forty certified decimal places for the limiting coefficients at moduli three, four and five.
- [PC-ESP-01-A213 · Positive Gaussian quadrature on a lattice and exact binomial support for growing moduli](../../articles/PC-ESP-01-A213/README.md)  
  A binomial external field gives a logarithmic order error for large moduli and a coefficient within order one over the squared modulus of the Gaussian constant on the rescaled grid.
- [PC-ESP-01-A214 · A 62-digit interval certificate for the critical mass of a constrained equilibrium](../../articles/PC-ESP-01-A214/README.md)  
  An elliptic formula for the difference of two potential levels gives a 62-place enclosure for the critical mass using two interval tests of its saddle.

## Computations

[Data and reference outputs](evidence.md) · [Instructions](../../REPRODUCING.md)

    python -B verify.py --replay PC-ESP-01-040

## Sources

- [Ravi Boppana, Johan Hastad, Chin Ho Lee and Emanuele Viola. Bounded independence versus symmetric tests](https://people.kth.se/~johanh/bhlv.pdf#page=3)
- [Yang-Guang Yang. PC-ESP-01-A210 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A210/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A211 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A211/paper.md)
- [Ravi Boppana, Johan Hastad, Chin Ho Lee and Emanuele Viola. Bounded Independence versus Symmetric Tests. ECCC TR16-102, revision 1](https://eccc.weizmann.ac.il/report/2016/102/revision/1/download/#page=3)
- [Ravi Boppana, Johan Hastad, Chin Ho Lee and Emanuele Viola. Bounded independence versus symmetric tests](https://people.kth.se/~johanh/bhlv.pdf)
- [Holger Dette. New bounds for Hahn and Krawtchouk polynomials](https://arxiv.org/abs/math/9406223)
- [J. H. Pan and Roderick Wong. Asymptotics of discrete Chebyshev polynomials](https://arxiv.org/abs/1302.7118)
- [NIST Digital Library of Mathematical Functions. Section 18.22. Hahn class, recurrence relations and differences](https://dlmf.nist.gov/18.22)
- [Yang-Guang Yang. PC-ESP-01-A209 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A209/paper.md)
- [Ravi Boppana, Johan Hastad, Chin Ho Lee and Emanuele Viola. Bounded Independence vs. Moduli. APPROX/RANDOM, Article 24](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2016.24)
- [Ravi Boppana, Johan Hastad, Chin Ho Lee and Emanuele Viola. Bounded independence versus symmetric tests. ACM Transactions on Computation Theory](https://doi.org/10.1145/3337783)
- [Harm Derksen, Peter Ivanov, Chin Ho Lee and Emanuele Viola. Pseudorandomness, symmetry, smoothing II. ECCC TR25-021](https://eccc.weizmann.ac.il/report/2025/021/download/#page=8)
- [Peter D. Dragnev and Edward B. Saff. Constrained energy problems with applications to orthogonal polynomials of a discrete variable](https://www.math.vanderbilt.edu/saffeb/texts/168.pdf)
- [Ravi Boppana, Johan Hastad, Chin Ho Lee and Emanuele Viola. Bounded independence versus symmetric tests](https://people.kth.se/~johanh/bhlv.pdf#page=2)
- [Yang-Guang Yang. PC-ESP-01-A212 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A212/paper.md)
- [Ravi Boppana, Johan Hastad, Chin Ho Lee and Emanuele Viola. Bounded Independence versus Symmetric Tests. ECCC TR16-102, revision 1](https://eccc.weizmann.ac.il/report/2016/102/revision/1/download/#page=2)
- [Karl Liechty and Dong Wang. Nonintersecting Brownian motions on the unit circle](https://math.depaul.edu/kliechty/Karl_Papers/BM_onCircle.pdf#page=31)
- [Karl Liechty and Dong Wang. Nonintersecting Brownian motions on the unit circle](https://math.depaul.edu/kliechty/Karl_Papers/BM_onCircle.pdf#page=30)
- [Thierry Levy and Mylene Maida. On the Douglas-Kazakov phase transition. Weighted potential theory under constraint for probabilists](https://arxiv.org/pdf/1503.00502#page=18)
- [Joris Pinkse. Positive weight Hermite and Legendre quadrature rules](https://arxiv.org/pdf/2609.26840)
- [Maria Infusino and Luca Onnis. The truncated Z-moment problem](https://arxiv.org/pdf/2611.34748#page=7)
- [Maria Infusino, Tobias Kuna, Joel L. Lebowitz and Eugene R. Speer. The truncated moment problem on N0](https://arxiv.org/pdf/1504.02989)
- [Yang-Guang Yang. PC-ESP-01-A214 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A214/paper.md)
- [Michael R. Douglas and Vladimir A. Kazakov. Large N phase transition in continuum QCD2](https://arxiv.org/abs/hep-th/9305047)
- [Thierry Levy and Mylene Maida. On the Douglas-Kazakov phase transition. Weighted potential theory under constraint for probabilists](https://arxiv.org/pdf/1503.00502#page=26)
- [Thierry Levy and Mylene Maida. On the Douglas-Kazakov phase transition. Weighted potential theory under constraint for probabilists](https://arxiv.org/pdf/1503.00502#page=27)
- [Yang-Guang Yang. PC-ESP-01-A213 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A213/paper.md)
