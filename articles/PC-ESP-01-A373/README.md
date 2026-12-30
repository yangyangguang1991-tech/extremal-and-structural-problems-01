# The exact quantum value of the five-setting Bell grid under deletion constraints

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-A373](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/articles/PC-ESP-01-A373) · [Question 061](../../entries/PC-ESP-01-061/README.md)

[Full paper](article.pdf) · [Reading guide](paper.md) · [Proof source](paper.tex) · [Build file](article.tex) · [References](references.bib) · [Computations](code/README.md)

## Result

Let $\mathcal D_{\mathrm{NS}}$ denote all deletion-local nonsignalling behaviors and $\mathcal D_Q=\mathcal D_{\mathrm{NS}}\cap\mathcal Q$ the corresponding quantum set. The maximum over $\mathcal D_{\mathrm{NS}}$ is $1/6$. The maximum over $\mathcal D_Q$ for the two-by-two Bell grid is the algebraic number $\beta=\Phi(t_*)$, where Lemma 3 and Appendix A specify the unique stationary point in a rational box. Its decimal expansion begins **0.16466076499634155387586279730499278**. The unique maximizing behavior is the same for finite-dimensional tensor products, normal spatial tensor products and commuting operators. The strict separation is $1/6-\beta=0.00200590167032511279\ldots$. The bound covers every allowed quantum strategy, regardless of symmetry, state or dimension.

[Yang and Qian, Theorems 3.1 and 3.2](https://arxiv.org/html/2612.25533v1#S3) established the unrestricted quantum maximum and the deletion-local nonsignalling maximum, with constructions. The unrestricted nonsignalling maximum is 1 by Section 1.1. Theorem 1 of this article gives the exact deletion-local quantum maximum.

The minimum pure-state Schmidt rank is 24 with fixed measurements and no external randomness. Its minimum finite-dimensional mixed-state Schmidt number is 4. These statements concern attainment of the maximum.

## Use the article

Read Theorem 1 for the value, Sections 2 through 5 for the proof and Sections 6 through 8 for stability and objective perturbations. The computer-assisted part uses the data and programs under [code](code/README.md). The paper states the arithmetic assumptions. Start in this article directory with Python 3.12 and an isolated environment.

    python -m pip install -r code/requirements.txt
    python -B code/check.py --integrity
    python -B code/check.py

Compare the final output with [results.txt](code/results.txt). To build the paper, run the following command three times from this directory with TeX Live 2026 or a compatible system. The references are embedded in the proof source.

    pdflatex -no-shell-escape -halt-on-error article.tex

## Citation

Yang-Guang Yang. [The exact quantum value of the five-setting Bell grid under deletion constraints](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/articles/PC-ESP-01-A373). Extremal and Structural Problems, Volume I, PC-ESP-01-A373.

[Question 061](../../entries/PC-ESP-01-061/README.md) · [Licenses](../../LICENSE.md)
