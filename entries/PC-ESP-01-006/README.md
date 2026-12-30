# Four exponents and six terms on each side

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-006](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-006/README.md) · [Catalog](../../CATALOG.md)

For four distinct positive exponents and ordered six-tuples on both sides, can slicing give a power saving after the diagonal solutions have been removed?

## Scope

Let $E$ consist of four distinct positive integers with product $D$. For ordered six-tuples with entries in $[1,H]$, [A011](../../articles/PC-ESP-01-A011/paper.md) obtains

$$
J_{6,E}(H)=6!\lfloor H\rfloor^6+
O_{E,\varepsilon}\bigl(H^{11/2+D^{-1/3}+\varepsilon}\bigr).
$$

Since $D\ge24$, the exponent is below six for all sufficiently small $\varepsilon>0$. For $E=\{1,2,3,4\}$, [A012](../../articles/PC-ESP-01-A012/paper.md) improves it to $4+4\cdot24^{-1/4}+\varepsilon$. The counterexample in [A006](../../articles/PC-ESP-01-A006/paper.md) explains why a recursive cut needs control of all maximal-dimensional parents.

## Studies

[W006](../../articles/PC-ESP-01-A006/README.md) · [W011](../../articles/PC-ESP-01-A011/README.md) · [W012](../../articles/PC-ESP-01-A012/README.md)

## Articles

- [PC-ESP-01-A006 · When component ordering fails in a recursive slice](../../articles/PC-ESP-01-A006/README.md)  
  The local component-ordering rule fails. A condition on all maximal-dimensional parents suffices for a single cut.
- [PC-ESP-01-A011 · A diagonal asymptotic for six terms and four arbitrary positive powers](../../articles/PC-ESP-01-A011/README.md)  
  For four distinct positive powers with product D and six positive terms on each side, the proposed off-diagonal exponent is 11/2 plus the inverse cube root of D, with an arbitrarily small loss.
- [PC-ESP-01-A012 · Lines on quartic moment varieties and the six-term Vinogradov integral](../../articles/PC-ESP-01-A012/README.md)  
  For six terms and powers one through four the line exclusion gives the proposed error exponent 4 plus four times the inverse fourth root of 24, with an arbitrarily small loss.

## Computations

[Data and reference outputs](evidence.md) · [Instructions](../../REPRODUCING.md)

    python -B verify.py --replay PC-ESP-01-006

## Sources

- [Stacks Project, Dimension](https://stacks.math.columbia.edu/tag/0054)
- [Thomas Brazelton, Stephen McKean and Sabrina Pauli. Bezoutians and the A^1-degree](https://arxiv.org/abs/2103.16614)
- [Wouter Castryck, Raf Cluckers, Philip Dittmann and Kien Huu Nguyen. The dimension growth conjecture, polynomial in the degree and without logarithmic factors](https://arxiv.org/pdf/1904.13109)
- [Gal Binyamini, Raf Cluckers and Fumiharu Kato. Sharp bounds for the number of rational points on algebraic curves and dimension growth, over all global fields](https://arxiv.org/pdf/2401.03982)
- [Trevor D. Wooley. Paucity problems and some relatives of Vinogradov's mean value theorem](https://arxiv.org/pdf/2107.12238#page=1)
- [Morley Davidson and Trevor D. Wooley. Bombieri-Lang and the main conjecture for systems of diagonal equations](https://hexagonmath.org/pdf/2612.01303v1#page=2)
- [Per Salberger and Trevor D. Wooley. Rational points on complete intersections of higher degree, and mean values of Weyl sums](https://www.math.purdue.edu/~twooley/publ/hyperqdb.pdf#page=3)
- [Wouter Castryck, Raf Cluckers, Philip Dittmann and Kien Huu Nguyen. The dimension growth conjecture, polynomial in the degree and without logarithmic factors](https://arxiv.org/pdf/1904.13109#page=17)
- [Marc Chardin and Patrice Philippon. Regularity and interpolation. Section 4](https://webusers.imj-prg.fr/~marc.chardin/publications/textes/11.RI.pdf#page=6)
- [Gal Binyamini, Raf Cluckers and Fumiharu Kato. Sharp bounds for the number of rational points on algebraic curves and dimension growth, over all global fields](https://arxiv.org/pdf/2401.03982#page=5)
- [Luca Dehennin. Improved, sublinear projective Schwartz-Zippel and (sub)quadratic dimension growth bounds in arbitrary codimension](https://arxiv.org/pdf/2602.23942#page=6)
- [Yang-Guang Yang. PC-ESP-01-A012 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A012/paper.md)
- [Jean Bourgain, Ciprian Demeter and Larry Guth. Proof of the main conjecture in Vinogradov's mean value theorem for degrees higher than three](https://arxiv.org/pdf/1512.01565#page=1)
- [Yang-Guang Yang. PC-ESP-01-A011 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A011/paper.md)
- [Trevor D. Wooley. Paucity problems and some relatives of Vinogradov's mean value theorem](https://www.math.purdue.edu/~twooley/publ/20230303svmvt2.pdf)
- [Aurelien Galateau and Cesar Martinez. A bound for the torsion on subvarieties of abelian varieties](https://arxiv.org/pdf/1710.04577#page=6)
