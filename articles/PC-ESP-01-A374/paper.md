# Reading the facet catalogues

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-A374](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/articles/PC-ESP-01-A374) · [Question 062](../../entries/PC-ESP-01-062/README.md)

The [paper](article.pdf) and its [source](paper.tex) contain the full proofs. The code uses deterministic slacks oriented to be nonnegative. No optimization over quantum states is involved.

## How the lists are defined

1. Fix Alice's labels. Keep outcomes with identical scores on her side, since different patterns of copied labels can give different inequalities for the same alphabet.
2. Merge identical Bob outputs and remove inactive Bob settings. Permute outcomes within measurements and exchange Alice's measurements only when their sizes agree. Retain the party roles.
3. Remove joint-event positivity from the count. Recover it separately when working with a particular scenario.

## How to use the paper

- [**Section 1**](article.pdf#page=1) states the classification and credits the prior generating theorems and catalogues.
- [**Section 2**](article.pdf#page=2) derives the contact criterion. For a fixed Alice response, tight Bob words form a Cartesian product. Their contact graphs give linear equations. A single dimension of freedom in the resulting kernel is the facet test.
- [**Section 3**](article.pdf#page=5) treats (2,v). For two through six labels compare both threshold searches with the [coefficient tensors](code/data/coefficients.json). For [seven and eight labels](article.pdf#page=8) see the [profile census](code/catalogue/profiles.csv), [inequality reader](code/catalogue/README.md) and [generation procedure](code/extended/README.md).
- [**Section 4**](article.pdf#page=15) treats (3,3). The [114 representatives](code/data/facets.json) have a [crosswalk](code/data/crosswalk.json) to published comparisons. Titov's atlas enters only after generation.
- [**Section 5**](article.pdf#page=19) treats (3,4). First read the volume and contact bounds, then the cases indexed by local dimensions. The [witnesses](code/data/attainment.json) together with the [two global examples](code/data/sharp-witnesses.json) show how the separate ceilings can be attained.
- [**Section 6**](article.pdf#page=31) translates an explicit seven-setting inequality into conventional probability coefficients. The [appendix](article.pdf#page=33) breaks down the mixed catalogue. The [worked example](article.pdf#page=32) combines a repeated label with a gap. Use eight labels and index 81 in the reader.

## Reading the counts

The [binary comparison](article.pdf#page=14) partitions each list into complete binary classes, binary classes with gaps, mixed profiles and lifts. The [profile checker](code/scope.py) reproduces the counts. The [lift calculation](code/mixed_prior.py) tests the smaller alphabets behind all 450 copies in the mixed grid and compares the induced uniform scenarios with published counts.

## Reproduction

The [calculation guide](code/README.md) gives commands and conventions. The bibliography is embedded in the TeX body. Compile article.tex with pdfLaTeX three times from this directory. No bibliography tool or network connection is required.
