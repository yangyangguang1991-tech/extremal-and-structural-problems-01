# A qutrit witness for eight parties and three losses under a rectangle condition

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A189

A sixteen-row array on the projective line over the field of seven elements gives a pure state of eight qutrits that is strongly resistant to three losses. A support argument excludes biseparable mixtures even when neither side of a cut is long enough to distinguish all the rows. Under [Zhang et al., Definition 2, p. 3](https://arxiv.org/pdf/2505.06567#page=3), genuine multipartite entanglement is required initially and after any three losses, and full separability after any four losses.

## Missing corners in the support

Suppose $N>2m$ and $N-m\ge2$. Distinct rows of a basis array agree in at most $m$ positions, and each $m$-set $M$ is the agreement set of a pair. Superpose the product basis rows with arbitrary nonzero coefficients and normalize. Loss of $m+1$ sites kills all off-diagonal terms, giving full separability. On losing $M$, the remaining words are distinct as their length $L=N-m$ exceeds $m$. A witnessing pair $x,y$ has a nonzero matrix element between its two restrictions. No other pair can contribute at this position, and these restrictions differ at every retained site.

For a cut $D\mid D^c$ of the retained sites, a product vector with both witness coefficients nonzero must have nonzero coefficients also at
$$
(x_D,y_{D^c}),\qquad (y_D,x_{D^c}).
$$
Indeed the coefficients factor into a row and a column factor across the cut. Every vector in a positive ensemble lies in the support, which here lies in the span of the remaining words. If for every cut at least one crossed word is absent, no pure product term across that cut can contribute the witness matrix element. This excludes even mixtures with a different cut for each term. The witness may depend on $M$ but must work for all cuts of that marginal.

For a cut of the full state, choose $M$ avoiding one site on each side. Crossing a witnessing pair would give a third word agreeing with one of the originals on $M$ and at least one additional site. This is impossible, so the initial pure state is genuinely multipartite entangled.

## A parity test

Let $\mathcal A$ denote the possible numbers of agreements of distinct full words. If the first crossed word is the restriction of $z$, write $u$ for the number of its agreements on $M$ with either witness. These two counts coincide. The full agreement counts with the witnesses are
$$
|D|+u,\qquad L-|D|+u.
$$
Each belongs to $\mathcal A$, each is at most $m$ and therefore each is at least $L-m=N-2m$. Their sum is $L+2u$. If $L$ is odd and all integers in $\mathcal A\cap[N-2m,m]$ have the same parity, no crossed word can occur.

## The eight sites

Use representatives $(t,1)$ for $t\in\mathbf F_7$ and $(1,0)$ for infinity. Evaluate $U^3$ on them for each nonzero linear form $U(X,Y)=aX+bY$ over $\mathbf F_7$, retaining distinct words. The symbols are $0,1,6$. Each of the eight projective directions gives two opposite words since the cubes of nonzero scalars are $1$ and $-1$. Opposite words agree at just the zero of the form.

For distinct directions the quotient $U/V$ is a projectivity, and the two cubed forms agree exactly at the three preimages of $1,2,4$. Every triple occurs because a projectivity sends any ordered triple of distinct points to any other, by mapping both to $0,1,\infty$. Changes of homogeneous representatives multiply a whole column by the same nonzero cube. The projective group therefore preserves the multiplicities up to permutation. Eight of the 120 pairs agree once, leaving 112 pairs distributed equally over 56 triples, hence two per triple.

Here $L=5$ and $\mathcal A=\{1,3\}$. The parity condition holds. Replace the three symbols by orthonormal qutrit basis vectors and give each row amplitude $1/4$.

## Scope and verification

Run **python qutrit.py**. It generates the rows from all 48 forms and checks all 30 nontrivial ordered cuts for each of the 112 witness pairs, giving 3,360 absent crossed words. The projective construction is the small case of the [cubic construction in PC-ESP-01-A199](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A199/paper.md). The extra step here is the support test.

The bound for the strong minimum is $2\le d_{\rm strong}(8,3)\le3$. The graph-state results of [Han and coauthors](https://arxiv.org/abs/2606.08561) concern a restricted class. This argument leaves open a general eight-qubit witness or obstruction.
