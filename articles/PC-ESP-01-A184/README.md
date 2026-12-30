# Nine parties and three losses in local dimensions three and four

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-A184](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A184/README.md) · [Catalog](../../CATALOG.md)

[Text](paper.md) · [PDF](article.pdf) · [TeX](article.tex) · [Body](paper.tex) · [References](references.bib) · [Computations](code/README.md)

Three losses among nine parties require dimension three for ordinary resistance. For strong resistance dimensions three and four bound the answer.

## Questions

- [PC-ESP-01-036 · Particle loss and the minimum local dimension](../../entries/PC-ESP-01-036/README.md) · Main text

[W184 · Majority marginals of odd qubit states and the nine-party problem](../../studies/W184/README.md)

## Supplementary material

- [local-tests.py](local-tests.py)
- [local-tests.txt](local-tests.txt)

## Cofactor calculation

The [independent program](cofactor.py) derives a nullspace basis from signed minors and counts the vanishing cuts. Use Python 3.10 or later. Each line of the [output](cofactor.txt) gives the number of sites, alphabet size, retained size and pairs of cut count and frequency.

    python -B cofactor.py

## Sources

- [Formal Conjectures. Open Quantum Problem 35, construction credited to Moritz Firsching and Goran Zuzic](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/OpenQuantumProblems/35.lean) · [lines 784-797](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/OpenQuantumProblems/35.lean#L784-L797)
- [Lars Eirik Danielsen. On the classification of Hermitian self-dual additive codes over GF(9) (arXiv 1106.2428)](https://arxiv.org/pdf/1106.2428#page=6)
- [Wolfram Helwig. Absolutely Maximally Entangled Qudit Graph States (arXiv 1306.2879)](https://arxiv.org/abs/1306.2879)
- [Wanchen Zhang, Zicheng Han, Fei Shi, Xiande Zhang. New constructions of multipartite entanglement resistant to particle loss (arXiv 2505.06567)](https://arxiv.org/pdf/2505.06567#page=3)
- [Owidiusz Makuta, Błażej Kuzaka, Remigiusz Augusiak. Fully non-positive-partial-transpose genuinely entangled subspaces (arXiv 2203.16902)](https://arxiv.org/pdf/2203.16902#page=4)
- [Zicheng Han, Wanchen Zhang, Xiande Zhang. A five-qubit 1-resistant graph state and stabilizer marginal certificates (arXiv 2606.08561)](https://arxiv.org/pdf/2606.08561#page=8)
- [Gonçalo M. Quinta, Rui André. Genuinely multipartite entangled qudits: one rule to link them all (arXiv 2610.33160)](https://arxiv.org/pdf/2610.33160#page=7)
- [Yang-Guang Yang. PC-ESP-01-A185 (companion article)](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A185/paper.md)
- [Wanchen Zhang, Zicheng Han, Fei Shi, Xiande Zhang. New constructions of multipartite entanglement resistant to particle loss (arXiv 2505.06567)](https://arxiv.org/html/2505.06567v1#S4)
- [Lars Eirik Danielsen. Graph-Based Classification of Self-Dual Additive Codes over Finite Fields (arXiv 0801.3773)](https://arxiv.org/pdf/0801.3773#page=14)
- [Owidiusz Makuta, Błażej Kuzaka, Remigiusz Augusiak. Fully non-positive-partial-transpose genuinely entangled subspaces (arXiv 2203.16902)](https://arxiv.org/abs/2203.16902)
- [Zicheng Han, Wanchen Zhang, Xiande Zhang. A five-qubit 1-resistant graph state and stabilizer marginal certificates (arXiv 2606.08561)](https://arxiv.org/abs/2606.08561)
