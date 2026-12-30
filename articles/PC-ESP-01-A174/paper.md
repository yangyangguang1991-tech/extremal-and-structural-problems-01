# Nonexistence ranges for resistant qubit states and bounds on local dimension

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A174

For integers $m\ge1$ and $N\ge2m+4$ no pure qubit state remains entangled after every loss of $m$ sites while becoming fully separable after every loss of $m+1$. We derive a dimension bound for unrestricted pure states, refine it by considering several sites at once and determine the minimum dimension for one loss. The central step is to infer a single global product expansion from many unrelated separable decompositions.

## A reduction for pure states

Let $1\le m$, $N\ge 2m+4$ and assume the local dimensions are at most $q$. Ordinary resistance requires entanglement after every loss of $m$ sites and full separability after every loss of $m+1$ sites. Strong resistance retains full separability after $m+1$ losses and requires genuine multipartite entanglement initially and after any $m$ losses. This excludes convex mixtures of pure states that are product across bipartitions, even when the cut varies among terms. We follow [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3).

A row is a tensor product of local unit vectors. Call a site an agreement of two rows when their local inner product is nonzero. This convention permits arbitrary rays. In a fixed orthonormal alphabet it reduces to equality of symbols.

**Claim.** Ordinary resistance of a pure state is equivalent to a normalized sum of rows with nonzero coefficients in which each pair has at most $m$ agreements and every $m$-set occurs as an agreement set. When $N>3m$ these same conditions imply strong resistance.

### Recovering the rows

Put $s=m+1$ and write $P(C)=\operatorname{tr}(\rho_C^2)$. Every marginal of size at most $N-s$ is fully separable. In a finite product decomposition on $B$ with positive probabilities $p_j$ and local factors $u_{ij}$ we have, for $C\subseteq B$,
$$
P(C)=\sum_{j,k}p_jp_k\prod_{i\in C}|\langle u_{ij},u_{ik}\rangle|^2.
$$
Deleting sites cannot decrease this expression. Complementary purities agree by purity of the full state. Disjoint $s$-sets thus have equal purity, since each lies in the complement of the other. Two $s$-sets differing by one exchange admit a common disjoint $s$-set. Exchanges connect all $s$-sets. By inclusion, purity is constant on all sizes from $s$ to $N-s$.

Take $|B|=s+1$. Merge identical rays in a product decomposition of $\rho_B$. Distinct rows must be orthogonal at two or more sites. Indeed, deleting a unique orthogonal site would increase that pair's contribution strictly. If no site were orthogonal, deleting a site with overlap of modulus less than one would do the same. All terms are monotone. Consequently the listed product vectors $b_j$ are orthonormal. Their span contains no further product rays. In a superposition each one-site marginal is a mixture with weights equal to squared coefficient moduli, because deletion of that site leaves orthogonal rows. Two nonzero coefficients force some such marginal to be mixed.

Use the Schmidt expansion $\sum_j\sqrt{p_j}\,b_j\otimes a_j$. Contracting with the $b_j$ gives orthonormal partners even for repeated eigenvalues. For $i\notin B$, the marginal on $B\cup\{i\}$ is fully separable since $s+2\le N-s$. Every positive term of a product decomposition restricts on $B$ to a ray in the support of $\rho_B$, as follows by testing vectors in its kernel. Only the $b_j$ qualify. The enlarged marginal is therefore block diagonal with blocks $p_j\rho_{j,i}$, where $\rho_{j,i}$ is the one-site reduction of $a_j$. Constant purity gives
$$
\sum_j p_j^2\operatorname{tr}(\rho_{j,i}^2)=\sum_jp_j^2.
$$
Every $\rho_{j,i}$ is pure. Factoring off one site at a time makes each $a_j$ a product.

On the complementary side the same deletion test now gives two orthogonal sites for every pair. Exchange one site across the cut. At least one orthogonal site per pair remains on each side, so the new marginals are still the row mixtures. Both sides have size at least $s+1$. Equality on deletion again gives two orthogonal sites on each side. Iteration reaches every $(s+1)$-set. A pair with $s$ agreements would violate the conclusion on a set containing those sites.

### Detecting entanglement

Loss of $s$ sites kills every off-diagonal term. On losing an $m$-set $M$, a pair survives precisely when its agreement set equals $M$. If there is no such pair, the marginal is fully separable. Otherwise the surviving rows of this pair are orthogonal at every retained site and their matrix element is nonzero. All restricted rows remain pairwise orthogonal on at least $N-2m$ sites. As above, their span contains only the listed product rays, so a fully separable mixture cannot have that matrix element.

For $N>3m$, the larger side of every cut after loss has more than $m$ sites. All row restrictions on that side are orthonormal. A pure vector in the support that is product across the cut cannot have both witness coefficients nonzero. Projection on those two larger-side rows would produce collinear nonzero vectors on the smaller side, whereas the two restrictions there are orthogonal. Every positive term of a biseparable mixture lies in the support, so such a mixture would give zero in the witness position. For the full pure state choose an agreement set avoiding a specified smaller-side site and use the same projections. This proves the claim.

## Counting agreements

With $R$ rows, a pair can witness only one $m$-set. At a fixed site join two vertices when their vectors are orthogonal. No clique has more than $q$ vertices. By Turan's theorem the fewest nonedges occur in a balanced complete $q$-partite graph, with equality only for such a graph. The sum of squared part sizes is at least $R^2/q$, so the number of nonedges is at least $R(R-q)/(2q)$. Summing over sites yields
$$
\binom R2\ge\binom Nm,\qquad N(R-q)\le mq(R-1),\qquad
q\ge\frac{NR}{N-m+mR}.
$$
The last fraction increases with $R$. Also $R\le q^{m+1}$, since any $m+1$ columns already give orthogonal rows. These estimates apply directly to classical arrays by using basis vectors.

## Dimension two and a multi-site refinement

Let $r$ be the least integer satisfying $\binom r2\ge\binom Nm$. Then $q\ge\lceil Nr/(N-m+mr)\rceil$. At $q=2$ the upper bound on $R$ becomes
$$
R\le 2+\frac{2m}{N-2m}\le 2+\frac m2 .
$$
For $m=1$ this leaves at most two rows, which cannot cover $N$ sites. For $m\ge2$ the estimate gives $R<N$, although $\binom Nm\ge\binom N2$.

Fix a $t$-set $T$ with $0\le t\le m$. Let $S_T$ be the unweighted sum of the row projectors restricted to $T$, with $S_\varnothing=R$. Summing the diagonal blocks in a partial trace and applying Cauchy-Schwarz gives $\operatorname{tr}(S_{T\cup\{i\}}^2)\ge\operatorname{tr}(S_T^2)/q$. A distinct pair with nonzero overlap on $T$ has at most $m-t$ further agreements, each of squared overlap at most one. Separating the diagonal terms gives
$$
\frac{N-t}{q}\operatorname{tr}(S_T^2)\le
(N-t)R+(m-t)(\operatorname{tr}(S_T^2)-R).
$$
If the coefficient of the trace after rearrangement is positive, use $\operatorname{tr}(S_T^2)\ge R^2/q^t$. Otherwise the next inequality is automatic. In either case
$$
\bigl[N-t-(m-t)q\bigr]R\le(N-m)q^{t+1}.
$$

## The exact dimension for one loss

For $m=1$ and $N\ge6$, let $r$ be the least integer with $\binom r2\ge N$. The minimum common local dimension in either version is
$$
r-1=\left\lceil\frac{\sqrt{8N+1}-1}{2}\right\rceil .
$$
Indeed $Nr/(N-1+r)>r-2$ is equivalent to $2N>(r-1)(r-2)$, true by minimality. This gives the lower bound. Choose $N$ distinct pairs of labels from $r$ labels, assigning one pair to each column. Merge its two labels to one symbol there and use distinct other symbols for all remaining labels. Every column is now an agreement set of exactly one pair, and no pair agrees twice. Use the $r$ resulting product basis rows with coefficients $1/\sqrt r$. The strong conclusion follows from the reduction.

## Scope and sources

[Quinta and coauthors](https://arxiv.org/abs/1908.10390) introduced the resistance problem. [Quinta and Andre](https://arxiv.org/pdf/2610.33160#page=7) discuss existence with unrestricted dimension and the qubit question. Our obstruction uses the purity of the full state and the inequality $s+2\le N-s$. In particular it leaves room for the five-qubit graph state of [Han and coauthors](https://arxiv.org/abs/2606.08561). The elementary one-loss construction gives $3,4,4,4,4$ for $N=6,\ldots,10$. No assumption of permutation symmetry, real amplitudes or stabilizer structure enters the lower bound.
