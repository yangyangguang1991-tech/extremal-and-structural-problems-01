# The exact quantum value of the five-setting Bell grid under deletion constraints

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-A373](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/articles/PC-ESP-01-A373) · [Question 061](../../entries/PC-ESP-01-061/README.md)

[Theorem and full proof](article.pdf) · [TeX source](paper.tex) · [Verification](code/README.md) · [References](references.bib)

## Four exact maxima in one normalization

Alice chooses one of two ternary measurements. Bob chooses one of five binary measurements. The deletion condition asks that every restriction to four of Bob's settings admit its own local hidden-variable model. The models may differ. The restriction applies to the final behavior after mixing.

| Model at grid size 2 | Unrestricted | Local after each deletion |
| --- | --- | --- |
| Quantum | $\sqrt{2}-1$ | $\beta=\Phi(t_*)$ |
| Nonsignalling | $1$ | $1/6$ |

[Yang and Qian, Theorems 3.1 and 3.2 and Section 3.3](https://arxiv.org/html/2612.25533v1#S3) give the unrestricted quantum maximum and the constrained nonsignalling maximum, including attainment. Proposition 3.3 of that work bounds the constrained quantum maximum strictly below $4093/24576$. [Theorem 1](article.pdf#page=1) determines its exact value and proves attainment in finite dimension. Section 1.1 gives the direct proof of the unrestricted nonsignalling maximum.

Let $\mathcal D_{\mathrm{NS}}$ denote the deletion-local nonsignalling set and let $\mathcal D_Q=\mathcal D_{\mathrm{NS}}\cap\mathcal Q$ for any of the three quantum models. The exact separation is

$$
\max_{\mathcal D_{\mathrm{NS}}}J-\max_{\mathcal D_Q}J
=\frac16-\beta=0.00200590167032511279\ldots>0 .
$$

The deletion-local quantum result answers the optimization question in [Yang and Qian, Section 9.4](https://arxiv.org/pdf/2612.25533v1#page=50). It holds for finite-dimensional tensor products, normal spatial tensor products and commuting operators.

## The exact number

Let $P_1,P_2$ and $Q_1,Q_2$ denote Alice's active effects, with $R=P_1+P_2$ and $C=Q_1+Q_2$. Bob's yes effects are $B_{ij}$ for $1\leq i,j\leq 2$ and $D$. The score is

$$
J=\langle (R+C-I)D\rangle-\sum_{i,j}\langle P_i(I-B_{ij})+Q_j B_{ij}\rangle.
$$

Sections 1 and 2 give four affine deletion inequalities $F_i\geq0$ and three explicitly parametrized strategies. Their branches optimize Bob's measurements by taking positive spectral projections for the supporting score $L=J+\lambda\cdot F$. Let $f_k$ be the supported value on branch $k$. Write

$$
\Phi(t)=\theta_1 f_1+\theta_2 f_2+(1-\theta_1-\theta_2) f_3.
$$

The vector $t$ consists of eight shape parameters, two weights and four prices in the order given in Section 2. Appendix A identifies a unique solution $t_*$ of $\nabla\Phi=0$ in the closed cube of radius $10^{-27}$ around its printed rational center. The stationary point determines the exact algebraic value. The following strict enclosure has width $10^{-35}$.

$$
0.16466076499634155387586279730499278
< \beta <
0.16466076499634155387586279730499279 .
$$

## The nonsignalling bounds

Without deletion constraints, the first term is at most the yes marginal of $D$ and each loss is nonnegative. Choose Alice uniformly on the two active outputs and set $D=1$. For each $B_{ij}$, Bob answers yes exactly on output $i$ for the first Alice measurement and exactly on outputs different from $j$ for the second. Both grid marginals for Bob are $1/2$, and all four losses vanish.

Under the deletion constraints, the affine identity

$$
1/6-J=(F_7+2F_{10}+\ell)/3+F_{24}/6
$$

gives the upper bound by nonnegativity. The endpoint in [Yang and Qian, Section 3.3](https://arxiv.org/html/2612.25533v1#S3) realizes equality. The four explicit couplings in Lemma 2 also certify the segment used here.

## Why the two quantum bounds meet

1. The weight derivatives equate the three supported values. The price derivatives force the four slacks to vanish in the mixture. Symmetrizing yields a deletion-local behavior, as the printed endpoint couplings and interpolation show.
2. An identity for $\beta-L$ as a sum of Hermitian squares holds for unrestricted commuting measurements. The correction acts on the common annihilator. Stationarity restores 18 dependent equations among 5,222 coefficient coordinates. The interval calculations certify strict margins for the correction.
3. The four positive prices imply $J\leq L\leq\beta$ on the constrained quantum set. Equality puts the behavior in a simplex with nine vertices. The deletion equalities fix all nine weights. There is no symmetry assumption on a competing strategy.
4. The pure-state Schmidt ranks of the nine blocks add to $4\cdot3+4\cdot2+4=24$ for fixed measurements and no external randomization. A mixed realization has minimum Schmidt number 4. Existence of a strategy with a positive score alone is a separate question.

The quantum assumption matters. A nonsignalling endpoint with score $1/6$ can be mixed with a local zero-score behavior to reach the same score $\beta$ with a positive slack. Section 5 shows why that mixture is excluded.

## Further results

Writing $\delta=\beta-J$, the distance to the unique optimizer has sharp order $\sqrt{\delta}$ in the worst case. The five invariant statistics change by at most a constant times $\delta$. Section 6 proves the optimal exponent of every nonconstant affine statistic. Section 7 characterizes the closed region of prices for which the optimum stays at $\beta$. Just beyond a single threshold, the optimal set is a segment for rows 6 and 10 and a point for rows 7 and 24. The transition analysis in Section 8 is local.

## Reading order

| Section | Topic | First page |
| --- | --- | --- |
| 1 | [The constrained maximum](article.pdf#page=1) | 1 |
| 2 | [The algebraic value and a realizing mixture](article.pdf#page=4) | 4 |
| 3 | [Stationary points and the common kernel](article.pdf#page=5) | 5 |
| 4 | [An exact sum of squares](article.pdf#page=8) | 8 |
| 5 | [Equality without symmetry assumptions](article.pdf#page=9) | 9 |
| 6 | [Optimal stability exponents](article.pdf#page=12) | 12 |
| 7 | [The support cone and the first transitions](article.pdf#page=13) | 13 |
| 8 | [Optimizers beyond a threshold](article.pdf#page=16) | 16 |
| 9 | [Conclusions](article.pdf#page=18) | 18 |
| A | [Root isolation and finite rank checks](article.pdf#page=18) | 18 |
| B | [A fixed-point certificate for the right inverse](article.pdf#page=19) | 19 |
| C | [Independent reconstruction and error analysis](article.pdf#page=20) | 20 |
| D | [Reproducibility and scope](article.pdf#page=21) | 21 |
| E | [The unrestricted commuting bound](article.pdf#page=22) | 22 |
