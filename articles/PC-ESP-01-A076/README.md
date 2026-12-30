# Regularity of Wiener minimizers among chemical graphs at 27 orders

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-A076](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A076/README.md) · [Catalog](../../CATALOG.md)

[Text](paper.md) · [PDF](article.pdf) · [TeX](article.tex) · [Body](paper.tex) · [References](references.bib) · [Computations](code/README.md)

At orders 43 through 45 and 69 through 92 every chemical graph minimizing the Wiener index is four-regular. At order 80 the minimum is 9760.

## Questions

- [PC-ESP-01-015 · Regularity of chemical graph minimizers](../../entries/PC-ESP-01-015/README.md) · Main text

## Reproduce all 27 comparisons

Run `python -B local-tests.py` from this directory. The [checker and edge lists](local-tests.py) use the [incidence construction](code/04.cjs) as data. Compare the [complete distance histograms](local-tests.txt).

## Supplementary material

- [Arancibia.md](Arancibia.md)
- [arancibia-log.txt](arancibia-log.txt)
- [check-arancibia.py](check-arancibia.py)
- [check-order-17.py](check-order-17.py)
- [local-tests.py](local-tests.py)
- [local-tests.txt](local-tests.txt)
- [order-17-log.txt](order-17-log.txt)
- [order-17.md](order-17.md)

## Sources

- [Knor, Skrekovski and Tepeh, Conjecture 2.2](https://dirros.openscience.si/Dokument.php?id=29457&lang=slv#page=3)
- [Mark Vladimir Prizmic. A cubic counterexample to the minimum-diameter conjecture for the Wiener index of regular graphs (arXiv 2612.04745)](https://arxiv.org/abs/2612.04745)
- [Tomas Arancibia, Chemical graphs of minimum Wiener index are 4-regular for all orders 5 through 42](https://doi.org/10.26434/chemrxiv.15013683/v1)
- [Knor, Skrekovski and Tepeh, Chemical graphs with the minimum value of Wiener index, Proposition 6 and Table 2](https://match.pmf.kg.ac.rs/electronic_versions/Match81/n1/match81n1_119-132.pdf)
