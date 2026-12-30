# A cyclic double covering by triples on 42 points and an Armstrong code over 14 symbols

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A198

We give 41 partitions of 42 points into fourteen triples. Each point pair lies in two partitions, and any two partitions share an edge. Hence $f(14,3)=41$. The construction also gives the exact local dimension for pure states at 39, 40 and 41 sites after two losses. The value 14 is among the possible exceptions listed by [Chee, Zhang and Zhang, Theorem 3](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf#page=4). No priority claim is made.

## A cyclic certificate

The points are $\mathbf Z_{41}$ and $\infty$. For column $t$ add $t$ to the finite points of the partition below, leaving $\infty$ fixed. Label the fourteen triples by distinct symbols in each column.
$$
\begin{array}{ccc}
(0,2,\infty)&(3,4,5)&(12,25,22)\\
(29,16,19)&(36,40,10)&(32,28,17)\\
(37,23,18)&(35,8,13)&(15,39,33)\\
(7,24,30)&(31,38,6)&(27,20,11)\\
(1,9,21)&(34,26,14)&
\end{array}
$$

For distance $d$ orient edges as $\{a,a+d\}$. The two possible starts in the base are $a,b$ and their shorter separation is $\delta$. Here is the full finite table.
$$
\begin{array}{rrrr|rrrr}
d&a&b&\delta&d&a&b&\delta\\\hline
1&3&4&1&11&40&17&18\\
2&0&3&3&12&9&14&5\\
3&22&16&6&13&12&16&4\\
4&36&28&8&14&23&35&12\\
5&18&8&10&15&36&17&19\\
6&33&24&9&16&31&11&20\\
7&31&20&11&17&39&7&9\\
8&1&26&16&18&15&30&15\\
9&38&11&14&19&18&35&17\\
10&12&19&7&20&1&14&13
\end{array}
$$
Each entry can be checked against the displayed triples. The table accounts for $13\cdot3+1=40$ finite edges. Thus $\{x,x+d\}$ occurs together exactly in columns $x-a,x-b$. For $\{x,\infty\}$ the columns are $x,x-2$. All twenty positive circular distances occur as gaps once, except nine which occurs twice. Each gap generates all 41 column pairs of its distance. Hence there are 779 column pairs with one witness and 41 with two. The 861 point pairs each agree twice.

The starter can be sought in reflected pairs of triples. In a pair $u+\{a,b,c\}$ and $u-\{a,b,c\}$ corresponding edges have equal lengths and their translation gaps are the circular norms of $a+b,a+c,b+c$. This is a search aid only. All verifications use the actual partition.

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

For $m=2$ we get $R\ge N$ and $q\ge N^2/(3N-2)>N/3$. For a classical array the two agreement requirements define a $(q,3,N)$-Armstrong code. Its maximum length is denoted by $f(q,3)$. Deleting columns while retaining at least three preserves distinct rows and all required witnesses.

## Optimality and check

The strict inequality $N<3q$ gives the upper bound of 41 for fourteen symbols. At $N=39,40,41$ it gives the same lower bound of fourteen on local dimension. Delete respectively two, one or zero columns and use the 42 product basis rows with coefficient $1/\sqrt{42}$. Since $N>6$, the construction meets the strong condition as well.

Run **python triples-design.py**. The lines starting with 42 and 41 give the expanded agreement histogram and the gap list beginning with the edges to infinity. The additional examples in the program are independent checks of related parameters.

The [general classification in PC-ESP-01-A196](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A196/paper.md) also includes this starter. Its large-parameter existence theorem is unnecessary for the two bounds here.
