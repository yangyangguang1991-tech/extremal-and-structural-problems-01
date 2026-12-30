# An eight-dimensional obstruction to a fixed-frame relaxation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A075

This note gives a counterexample to a fixed-frame relaxation used in bounding a fourth exterior power expression. The exhibited data cannot arise from physical Schmidt frames. Thus they give no counterexample to [the computational-basis conjecture E27](https://openquantumproblems.com/p/E27).

## The relaxation

Let $V=\{0,\ldots,7\}$ and take positive semidefinite matrices $C_A=v_Av_A^\dagger$ of rank at most one for all $70$ four-element subsets of $V$. Write $b_A=\operatorname{Tr}C_A$. The scalar constraints are
$$
\sum_{A\supset T}b_A\le1,\qquad
\sum_{A\subset V\setminus T}b_A\le1\quad(|T|=3),
\qquad
\sum_{i\in A\subset H} b_A\le2\quad(|H|=6,\ i\in H).
$$
There are $112+168=280$ of these. Add the sixteen matrix constraints
$$
\sum_{A\ni i}C_A\preceq I,\qquad \sum_{A\not\ni i}C_A\preceq I
\qquad(i\in V).
$$

Choose an orthonormal basis $e_0,\ldots,e_7$ of an auxiliary space. For the sets in row $j$ below set $v_A=\sqrt{b_A}e_j$ with the indicated common weight. Give unlisted sets weight zero. Strings stand for subsets, and complements are taken in $V$.
$$
\begin{array}{c|l|c}
j&\text{Sets}&b_A\\ \hline
0&0123,\ 0124,\ 3567,\ 4567&1/2\\
1&0135,\ 0246,\ 1237&1/2\\
2&0145,\ 0236,\ 1247&1/2\\
3&\text{complements of row 1}&1/2\\
4&\text{complements of row 2}&1/2\\
5&0167,\ 2345&1\\
6&0257,\ 1346&1\\
7&0347,\ 1256&1
\end{array}
$$

Identify $V$ with the binary three-cube and let $\mathcal A$ be its fourteen affine planes, the four-sets of zero binary sum. Let $\tau$ exchange three and four. Listing sets gives $b=(1_{\mathcal A}+1_{\tau\mathcal A})/2$. Any three labels lie in exactly one plane, whose fourth label is their binary sum. Taking complements gives the second scalar equality. For a six-set missing $j,k$ and a fixed $i$ in it, seven planes contain $i$, three contain each prescribed pair through $i$, and one contains $i,j,k$. Hence $7-3-3+1=2$ planes are counted. The counts seven and three follow by counting triples containing a point or a pair. Both systems and their average saturate the scalar bounds, with $\sum b_A=14$. For the matrix bounds use the displayed diagonal model. Each point appears twice in row zero, once or twice in rows one through four, and once in each remaining row. Both its incidence and its absence have weight at most one in each row.

## Failure with an exact square

Take $s\ge1$ and the unnormalized amplitudes $a=(s^4,s^3,s^3,s^2,s^2,s,s,1)$. Put
$$
x_A=\prod_{i\in A}a_i,\qquad \Delta=\prod_i a_i=s^{16},
\quad X=\sum_A x_AC_A,\quad Y=\sum_A x_A^2 C_A,\quad Z=4\operatorname{Tr}(X^2)+3\operatorname{Tr}Y .
$$
For the reference construction use just $\mathcal A$ with weight one, placing complementary planes on the same unit direction and different pairs on orthogonal directions. Denote the corresponding quantities by subscript zero. Since $a_3=a_4$, swapping these labels leaves all products unchanged, so $\operatorname{Tr}Y=\operatorname{Tr}Y_0$.

The eigenvalues of $X/\sqrt\Delta$ are $s^4+s^{-4}$ once, $s^2+1/2$ twice, $s^{-2}+1/2$ twice and $2$ three times. For $X_0/\sqrt\Delta$ the nonzero list consists of $s^4+s^{-4}$ once, $s^2+s^{-2}$ twice and $2$ four times. These follow by summing the weights times $x_A/\sqrt\Delta$ along each direction. Thus
$$
\frac{\operatorname{Tr}X^2-\operatorname{Tr}X_0^2}{\Delta}
=2(s^2+1/2)^2+2(s^{-2}+1/2)^2-2(s^2+s^{-2})^2-4
=2(s^2+s^{-2})-7.
$$
Consequently $Z>Z_0$ for $s^2>(7+\sqrt{33})/4$. At $s=2$ the excess is $6\Delta=393216$. Refining a piecewise linear estimate of the square alone cannot fix this failure of the relaxation.

## A necessary condition in every physical frame

For the exterior-power approach see [Sierant](https://arxiv.org/abs/2609.13106). The physical construction uses an orthonormal eight-frame $u_i$ in dimension $d$ a power of two. With normalized exterior products in increasing index order, take $v_A=\sqrt{d/4}\,\Pi u_A$, where $\Pi=d^{-2}\sum_R R^{\otimes4}$ on alternating tensors, with $R$ running over Hermitian Pauli representatives. The fourfold Pauli action cancels phases, so its average is an orthogonal projection. It commutes with the antisymmetrizer $P_4$, and its last partial trace on the full tensor space is $I/d$ since only the identity contributes.

In every frame the triple inequality follows directly. For a fixed orthonormal triple with normalized exterior product $w$ and an additional orthogonal unit vector $u$, the normalized fourfold exterior product is $2P_4(w\otimes u)$ up to sign. Summing over the remaining frame vectors and extending to an ambient basis gives
$$
\sum_{A\supset T}b_A
\le d\operatorname{Tr}\left[\Pi(|w\rangle\langle w|\otimes I)\right]=1.
$$
Here commuting projections give $P_4\Pi P_4\preceq\Pi$. In this argument $\Pi$ denotes its full tensor extension before restriction to the alternating space.

Rotating $u_3,u_4$ mixes the vectors indexed by $0123,0124$ through a two-dimensional unitary by multilinearity. They are collinear and their squared norms sum to one. Choose the rotation to give $b'_{0123}=1$. The vectors for $0135,0145$ are orthogonal of equal norm, so the same rotation leaves $b'_{0135}=1/2$. Both sets contain $013$, violating the triple inequality. The contradiction survives any individual phases on the chosen vectors, a common isometry or padding by zeros. Thus every description that is valid in all physical frames must exclude this fixed-frame example.

The attached integer verifier uses doubled weights, checks all scalar constraints and the $128$ diagonal inequalities, and collects exact Laurent coefficients and the specialization at two.
