# Regularity of chemical graph minimizers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-015](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-015/README.md) · [Catalog](../../CATALOG.md)

For each integer n at least five, must every minimizer of the Wiener index among connected simple graphs of order n and maximum degree at most four be four-regular? The article treats orders 43 through 45 and 69 through 92.

## Scope

At orders 43 through 45 and 69 through 92 every chemical graph minimizing the Wiener index is four-regular. At order 80 the minimum is 9760.

## Studies

[W076](../../articles/PC-ESP-01-A076/README.md)

## Articles

- [PC-ESP-01-A076 · Regularity of Wiener minimizers among chemical graphs at 27 orders](../../articles/PC-ESP-01-A076/README.md)  
  At orders 43 through 45 and 69 through 92 every chemical graph minimizing the Wiener index is four-regular. At order 80 the minimum is 9760.

## Computations

For all 27 orders run `python -B local-tests.py` from the [article directory](../../articles/PC-ESP-01-A076/README.md). The registered replay below checks the incidence family, including two alternative graphs at 72 and 89.

[Data and reference outputs](evidence.md) · [Instructions](../../REPRODUCING.md)

    python -B verify.py --replay PC-ESP-01-015

## Sources

- [Knor, Skrekovski and Tepeh, Conjecture 2.2](https://dirros.openscience.si/Dokument.php?id=29457&lang=slv#page=3)
- [Mark Vladimir Prizmic. A cubic counterexample to the minimum-diameter conjecture for the Wiener index of regular graphs (arXiv 2612.04745)](https://arxiv.org/abs/2612.04745)
- [Tomas Arancibia, Chemical graphs of minimum Wiener index are 4-regular for all orders 5 through 42](https://doi.org/10.26434/chemrxiv.15013683/v1)
- [Knor, Skrekovski and Tepeh, Chemical graphs with the minimum value of Wiener index, Proposition 6 and Table 2](https://match.pmf.kg.ac.rs/electronic_versions/Match81/n1/match81n1_119-132.pdf)
