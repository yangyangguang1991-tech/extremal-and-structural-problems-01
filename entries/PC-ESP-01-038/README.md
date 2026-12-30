# Maximum length of Armstrong codes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-038](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-038/README.md) · [Catalog](../../CATALOG.md)

For given alphabet size q and order k, how many columns can an Armstrong code have, and which design or rank constraints can certify the exact maximum?

## Scope

Three searches for extended double covers give lengths seven and ten for alphabets of size three and four. The proposed dimension consequences cover eight and eleven sites.

[A199](../../articles/PC-ESP-01-A199/paper.md) treats order four. Its infinite family rules out an upper bound of three times the alphabet size plus any fixed constant. The square-root upper estimate remains compatible with the construction. The exact limiting upper excess after division by the square root of the alphabet size remains open in the article.

## Studies

[W197](../../articles/PC-ESP-01-A197/README.md) · [W198](../../articles/PC-ESP-01-A198/README.md) · [W199](../../articles/PC-ESP-01-A199/README.md) · [W200](../../articles/PC-ESP-01-A200/README.md) · [W201](../../articles/PC-ESP-01-A201/README.md) · [W202](../../articles/PC-ESP-01-A202/README.md) · [W203](../../articles/PC-ESP-01-A203/README.md) · [W204](../../articles/PC-ESP-01-A204/README.md) · [W205](../../articles/PC-ESP-01-A205/README.md) · [W206](../../articles/PC-ESP-01-A206/README.md) · [W207](../../articles/PC-ESP-01-A207/README.md)

## Articles

- [PC-ESP-01-A197 · Two small alphabets for order-three Armstrong codes and the loss of two particles](../../articles/PC-ESP-01-A197/README.md)  
  Three searches for extended double covers give lengths seven and ten for alphabets of size three and four. The proposed dimension consequences cover eight and eleven sites.
- [PC-ESP-01-A198 · A cyclic double covering by triples on 42 points and an Armstrong code over 14 symbols](../../articles/PC-ESP-01-A198/README.md)  
  A cyclic starter on 42 points supplies an order-three code on fourteen symbols with 41 columns. The pure-state dimension is fourteen at lengths 39 through 41.
- [PC-ESP-01-A199 · A cubic construction for Armstrong codes of order four with a square-root excess](../../articles/PC-ESP-01-A199/README.md)  
  Projective cubic evaluations give limiting length ratio three at order four. A subspace selection inside a Denniston arc gives a square-root excess on infinitely many alphabets.
- [PC-ESP-01-A200 · Restrictions on row selection and a second enumeration for the cubic construction](../../articles/PC-ESP-01-A200/README.md)  
  An exact ratio test characterizes triple coverage. Complete quadratic levels have a sharp alphabet bound. For subspaces of consecutive powers in odd extension degree we count all witnesses and prove that each row is essential. Short prime intervals give quantitative length bounds.
- [PC-ESP-01-A201 · A projective square construction and logarithmic gains for higher-order Armstrong codes](../../articles/PC-ESP-01-A201/README.md)  
  For each fixed agreement count at least four, random deletion from square-evaluation codes gives a logarithmic gain along a sequence of alphabets and a strong resistance construction.
- [PC-ESP-01-A202 · Local repairs for a ternary obstruction and randomized symbol deletion](../../articles/PC-ESP-01-A202/README.md)  
  A reserve symbol in each column repairs isolated obstructions for triple agreements. The proof treats draws without replacement and the possible dependence on reserves.
- [PC-ESP-01-A203 · Semidefinite bounds for Armstrong codes and local nonorthogonality systems](../../articles/PC-ESP-01-A203/README.md)  
  A positive semidefinite kernel extends integer sign tests to local vectors. A tridiagonal estimate yields a uniform upper ratio of one quarter when both parameters grow.
- [PC-ESP-01-A204 · Integer Plotkin bounds for Armstrong codes after fixing columns](../../articles/PC-ESP-01-A204/README.md)  
  Integer balancing after fixing columns gives sharper classical upper bounds at agreement counts four and six.
- [PC-ESP-01-A205 · A finite argument for length eight in ternary Armstrong codes of order four](../../articles/PC-ESP-01-A205/README.md)  
  A search over two additional symbol classes tests whether any ternary array with nine columns can realize all agreement triples.
- [PC-ESP-01-A206 · A bipartite graph check for ternary Armstrong codes of order four](../../articles/PC-ESP-01-A206/README.md)  
  A bipartite relaxation checks the same length-eight conclusion with a different search tree.
- [PC-ESP-01-A207 · Row bounds for twelve-column quaternary Armstrong codes with cell size at most two](../../articles/PC-ESP-01-A207/README.md)  
  Twelve columns on four symbols with at most two rows per cell of each two-column table require between 24 and 26 rows at order four.

## Computations

[Data and reference outputs](evidence.md) · [Instructions](../../REPRODUCING.md)

    python -B verify.py --replay PC-ESP-01-038

## Sources

- [Y. M. Chee, H. Zhang and X. Zhang. Complexity of Dependences in Bounded Domains, Armstrong Codes, and Generalizations, Theorem 3 and Proposition 6](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf#page=4)
- [Wanchen Zhang, Zicheng Han, Fei Shi, Xiande Zhang. New constructions of multipartite entanglement resistant to particle loss (arXiv 2505.06567)](https://arxiv.org/pdf/2505.06567#page=3)
- [Yang-Guang Yang. PC-ESP-01-A196 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A196/paper.md)
- [Y. M. Chee, H. Zhang and X. Zhang. Complexity of Dependences in Bounded Domains, Armstrong Codes, and Generalizations, Theorem 3 and Proposition 6](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf)
- [Gyorgy Moskat. Armstrong Codes, thesis abstract, Budapest University of Technology and Economics](https://math.bme.hu/~zv/kivonatok/2017/moskat_gyorgy_diplkiv.pdf)
- [Alexandrova, Boyvalenkov and Sali. New lower and upper bounds on Armstrong codes](https://doi.org/10.1109/ACCT51235.2020.9383381)
- [Alexandrova, Boyvalenkov and Sali. New lower and upper bounds on Armstrong codes, text rendering](https://www.researchgate.net/publication/350091029_New_lower_and_upper_bounds_on_Armstrong_codes)
- [Zeev Rudnick. Lecture notes on primes in fixed progressions](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf#page=2)
- [Thomas Maes. A geometric approach to Mathon maximal arcs, Ghent University, Section 2.1](https://cage.ugent.be/geometry/Theses/51/MaesPhD.pdf#page=31)
- [Yang-Guang Yang. PC-ESP-01-A200 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A200/paper.md)
- [Robert C. Vaughan. Primes in arithmetic progressions. Math 568, Chapter 11](https://personal.science.psu.edu/rcv4/568s20/568chapter11.pdf)
- [A. V. Kumchev. Short interval estimates, equations (1.7) through (1.10)](https://tigerweb.towson.edu/akumchev/a12.pdf)
- [Dimitris Koukoulopoulos. Primes in short arithmetic progressions, Theorem 1.3](https://arxiv.org/pdf/1405.6592)
- [A. V. Kumchev. Short interval estimates, equations (1.7) through (1.10)](https://tigerweb.towson.edu/akumchev/a12.pdf#page=2)
- [Dimitris Koukoulopoulos. Primes in short arithmetic progressions, Theorem 1.3](https://arxiv.org/pdf/1405.6592#page=3)
- [Yang-Guang Yang. PC-ESP-01-A199 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A199/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A202 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A202/paper.md)
- [Yeow Meng Chee, Hui Zhang, Xiande Zhang. Complexity of Dependencies in Bounded Domains, Armstrong Codes, and Generalizations (arXiv 1906.06070)](https://arxiv.org/abs/1906.06070)
- [Wanchen Zhang, Zicheng Han, Fei Shi, Xiande Zhang. New constructions of multipartite entanglement resistant to particle loss (arXiv 2505.06567)](https://arxiv.org/html/2505.06567v1)
- [Yang-Guang Yang. PC-ESP-01-A201 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A201/paper.md)
- [Alexander Barg and Dmitry Nogin. A functional view of upper bounds on codes](https://arxiv.org/abs/0809.0091)
- [Yang-Guang Yang. PC-ESP-01-A204 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A204/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A197 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A197/paper.md)
- [Yang-Guang Yang. PC-ESP-01-A203 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A203/paper.md)
- [Wanchen Zhang, Zicheng Han, Fei Shi, Xiande Zhang. New constructions of multipartite entanglement resistant to particle loss (arXiv 2505.06567)](https://arxiv.org/abs/2505.06567)
- [Wanchen Zhang, Zicheng Han, Fei Shi, Xiande Zhang. New constructions of multipartite entanglement resistant to particle loss (arXiv 2505.06567)](https://arxiv.org/html/2505.06567v1#S4)
- [Attila Sali. Recent developments in Armstrong codes. Publisher contents, listed at p. 311](https://collegepublications.co.uk/contents/tbt00034.pdf#page=2)
- [Attila Sali. Recent developments in Armstrong codes. Zbl 1446.68058, abstract and chapter record, pp. 313-331](https://zbmath.org/7272369)
- [Attila Sali. Recent developments in Armstrong codes. Hungarian Scientific Bibliography, chapter record and abstract, pp. 313-331](https://m2.mtmt.hu/api/publication/30388108?format=json)
- [Ryan Alweiss and Sammy Luo. Bounded gaps between primes in short intervals, Theorem 2.3](https://arxiv.org/pdf/1707.05437#page=8)
- [Y. M. Chee, H. Zhang and X. Zhang. Complexity of Dependences in Bounded Domains, Armstrong Codes, and Generalizations, Proposition 2](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf#page=3)
- [Dibyayoti Jena and Geertrui Van de Voorde. On linear sets of minimum size, Theorem 2.7](https://arxiv.org/pdf/2005.10931#page=7)
- [Sudhir R. Ghorpade and Samrith Ram. Block companion Singer cycles, primitive recursive vector sequences, and coprime polynomial pairs over finite fields, Corollary 3.3](https://arxiv.org/pdf/1102.5335#page=4)
