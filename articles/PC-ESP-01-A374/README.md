# One-sided Bell facet catalogues and sharp output bounds for two fixed measurements

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-A374](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/articles/PC-ESP-01-A374) · [Question 062](../../entries/PC-ESP-01-062/README.md)

[Paper](article.pdf) · [Reading guide](paper.md) · [LaTeX](article.tex) · [Body](paper.tex) · [References](references.bib) · [Calculations](code/README.md)

Alice has two measurements. Bob may choose any finite collection of measurements, each with its own output alphabet. Which local Bell inequalities are facets after redundant Bob outputs and settings are removed?

| Outcomes for Alice | Classes beyond positivity | With repeated Alice labels |
| --- | ---: | ---: |
| (2,2) | 1 | 0 |
| (2,3) | 2 | 1 |
| (2,4) | 7 | 3 |
| (2,5) | 35 | 11 |
| (2,6) | 723 | 100 |
| (2,7) | 63,704 | 3,321 |
| (2,8) | 22,270,302 | 411,899 |
| (3,3) | 114 | 3 |
| (3,4) | 150,177,535 | 450 |

For (2,7) and (2,8), at most five distinct outputs can occur at one Bob setting. Both lists attain this bound. Browse the [profiles](code/catalogue/profiles.csv) or [recover an individual inequality](code/catalogue/README.md). For (2,7), the 16,249 complete binary classes without copies reproduce [Yang and Qian, Table 2](https://arxiv.org/html/2612.25647v1#S8.SS1). Of these, 15,925 use all seven settings. The [comparison table](article.pdf#page=14) also identifies previously known families outside this sublist.

For (3,3), all 114 reduced directions agree with [Titov's independent catalogue](https://github.com/DTitovAI/physics-commons-research/blob/bda27109042b4fd50c9e2fd9e7630362b4898d39/pc-863-two-ternary-facets/proof.md). The [setting bound](https://arxiv.org/html/2612.25647v1#S4) was known for all nine alphabet pairs.

For (3,4) the largest reduced alphabet has nine outputs. The total number of outputs never exceeds twenty-eight, and the largest number of active settings is seven. Each ceiling is attained. The [joint distribution](code/data/arity-dimension-census.csv) separates the number of settings, missing responses, local dimensions, arities and repeated labels.

The classifications concern the local polytope. They do not assign quantum values or certify quantum violations. For a prescribed Bob alphabet, read Section 2 on lifting before comparing a count with one for a fixed scenario.

## Citation and reuse

Cite Yang-Guang Yang, *One-sided Bell facet catalogues and sharp output bounds for two fixed measurements*, [Extremal and Structural Problems, Volume I, article A374](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/articles/PC-ESP-01-A374). See the [licenses](../../LICENSE.md).

The file [titov-atlas.json](code/ternary/titov-atlas.json) reproduces [Denis Titov’s integer atlas](https://github.com/DTitovAI/physics-commons-research/blob/bda27109042b4fd50c9e2fd9e7630362b4898d39/pc-863-two-ternary-facets/atlas.json) unchanged. Copyright 2026 Denis Titov. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) applies to this file. See the [original license statement](https://github.com/DTitovAI/physics-commons-research/blob/bda27109042b4fd50c9e2fd9e7630362b4898d39/README.md#credit-and-licenses).
